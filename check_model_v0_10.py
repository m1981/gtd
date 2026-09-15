#!/usr/bin/env python3
"""Atomic linked-case repair, paid in two distinct ADMIN slots.

Preparing a repair reserves an answer, not capacity or a new commitment.
Committed receipts reference real earlier payments; they are not extra slots.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path

from check_model_v0_9 import Model as PreviousModel
from check_model_v0_7 import answer, handle
from check_model_v0_6 import advance_to_admin
from check_model import ADMIN, BUFFER


@dataclass
class Repair:
    global_case: int
    goal_case: int
    prepared: int
    response: dict
    snapshot: dict
    state: str = "prepared"
    finished: int | None = None
    reason: str | None = None


class Model(PreviousModel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.repairs: list[Repair] = []

    def repair_snapshot(self, global_case, goal_case):
        g = self.decisions[goal_case].goal
        return {"global": {k: v for k, v in asdict(self.decisions[global_case]).items() if k != "reminder_at"},
                "local": {k: v for k, v in asdict(self.decisions[goal_case]).items() if k != "reminder_at"},
                "goal": asdict(self.goals[g]), "jobs": [asdict(j) for j in self.jobs if j.goal == g],
                "plan": self.plan[:], "availability": self.available[:],
                "suspensions": [asdict(s) for s in self.suspensions if s.goal == g],
                "waiting_trials": [asdict(t) for t in self.waiting_trials if t.goal == g]}

    def abort(self, repair, reason):
        repair.state, repair.finished, repair.reason = "aborted", self.now, reason
        self.record("repair_aborted", repair=self.repairs.index(repair), reason=reason)

    def monitor(self):
        super().monitor()
        for repair in self.repairs:
            if self.mutation != "ignore_repair_staleness" and repair.state == "prepared" and repair.snapshot != self.repair_snapshot(repair.global_case, repair.goal_case):
                self.abort(repair, "relevant_state_changed")

    def event(self, name, g=0):
        if name == "cancel_repair":
            for repair in self.repairs:
                if repair.state == "prepared":
                    self.abort(repair, "user_cancelled")
            return
        super().event(name, g)

    def resolve(self, i, response):
        if response.get("operation") == "prepare_repair":
            return self.prepare_repair(i, response)
        if response.get("operation") == "commit_repair":
            return self.commit_repair(i, response)
        return super().resolve(i, response)

    def prepare_repair(self, i, response):
        local = response.get("goal_case")
        if (self.decisions[i].goal is not None or type(local) is not int
                or not 0 <= local < len(self.decisions) or self.decisions[local].closed is not None
                or self.decisions[local].goal is None or any(r.state == "prepared" for r in self.repairs)):
            return False
        nested = response.get("goal_answer")
        if (not isinstance(nested, dict) or nested.get("operation") is not None
                or "waiting_trial" in nested or nested.get("outcome") not in {"continue", "pause", "abandon", "achieve"}
                or set(response.get("covers", [])) != {c.key for c in self.decisions[i].causes}
                or set(nested.get("covers", [])) != {c.key for c in self.decisions[local].causes}
                or not response.get("confirm_capacity")):
            return False
        r = Repair(i, local, self.now, deepcopy(response), self.repair_snapshot(i, local))
        self.repairs.append(r)
        self.record("repair_prepared", repair=len(self.repairs) - 1, cases=[i, local], cost=2)
        if self.mutation == "partial_repair_commit":
            self.available = [True] * self.period
        return True

    def candidate(self, repair):
        trial = deepcopy(self)
        global_case = trial.decisions[repair.global_case]
        global_case.closed = self.now
        global_case.answer = {"covers": repair.response["covers"], "outcome": "restore"}
        trial.available = [True] * self.period
        trial.plan = [ADMIN if owner == BUFFER else owner for owner in trial.plan]
        # Both linked answers have been paid by commit; only unrelated open cases
        # contribute to the prospective queue demand during local validation.
        local_response = repair.response["goal_answer"]
        if not PreviousModel.resolve(trial, repair.goal_case, local_response):
            return None
        if not trial.admin_feasible():
            return None
        return trial

    def commit_repair(self, i, response):
        token = response.get("repair")
        if type(token) is not int or not 0 <= token < len(self.repairs):
            return False
        repair = self.repairs[token]
        if repair.state != "prepared" or repair.goal_case != i:
            return False
        if self.mutation != "ignore_repair_staleness" and repair.snapshot != self.repair_snapshot(repair.global_case, repair.goal_case):
            self.abort(repair, "stale_proposal")
            return False
        trial = self.candidate(repair)
        if trial is None:
            self.abort(repair, "infeasible_or_invalid_answer")
            if self.mutation == "failure_changes_capacity":
                self.available = [True] * self.period
            return False
        trial.repairs[token].state, trial.repairs[token].finished = "committed", self.now
        # The receipt attributes the FIRST payment to the global closure.
        # The local payment was already recorded by the inherited slot engine.
        trial.record("administration", case=repair.global_case, units=1,
                     receipt=True, paid_at=repair.prepared, repair=token)
        trial.record("case_closed", case=repair.global_case, answer=deepcopy(trial.decisions[repair.global_case].answer))
        trial.record("repair_committed", repair=token, cost=2,
                     payments=[repair.prepared, self.now], cases=[repair.global_case, repair.goal_case])
        if self.mutation == "erase_repair_breaches":
            trial.breaches.clear()
        if self.mutation == "repair_resets_deadlines":
            from check_model_v0_6 import Cause
            c = trial.decisions[repair.global_case]
            c.causes = [Cause(x.key, x.reason, x.created, self.now) for x in c.causes]
        self.__dict__.update(trial.__dict__)
        return True

    def check_transition(self, old, start, owner, served, handled, chosen, response, skip_work):
        committed = [r for r in self.repairs if r.state == "committed" and r.finished == self.now]
        validation_start = start
        if committed:
            # v0.7 validates resumption AFTER an authorized capacity change in
            # this atomic transaction. Actual pre-state is retained and audited
            # below; no real conflict or history is removed before commit.
            validation_start = deepcopy(start)
            for r in committed:
                validation_start.decisions[r.global_case].closed = self.now
            validation_start.available = [True] * self.period
            validation_start.plan = [ADMIN if x == BUFFER else x for x in start.plan]
        super().check_transition(old, validation_start, owner, served, handled, chosen, response, skip_work)
        for i, r in enumerate(old.repairs):
            new = self.repairs[i]
            assert (new.global_case, new.goal_case, new.prepared, new.response, new.snapshot) == (
                r.global_case, r.goal_case, r.prepared, r.response, r.snapshot), "immutable_repair_proposal"
            if r.state != "prepared":
                assert new == r, "finished_repair_immutable"
        for i, r in enumerate(self.repairs):
            if r.state == "prepared":
                assert r.snapshot == self.repair_snapshot(r.global_case, r.goal_case), "prepared_snapshot_is_current"
            if r.state == "committed":
                assert r.finished > r.prepared, "two_distinct_admin_slots"
                for case, paid_at in ((r.global_case, r.prepared), (r.goal_case, r.finished)):
                    payments = [h for h in self.history if h["kind"] == "administration"
                                and not h.get("receipt") and h["case"] == case and h["time"] == paid_at]
                    assert len(payments) == 1 and payments[0]["units"] == 1, "two_real_payments"
                    assert self.decisions[case].closed == r.finished, "linked_cases_close_together"
                assert any(h["kind"] == "administration" and h.get("receipt") and h.get("repair") == i
                           and h["paid_at"] == r.prepared for h in self.history), "receipt_references_payment"
        if handled is not None and response and response.get("operation") in {"prepare_repair", "commit_repair"} and not committed:
            assert self.goals == start.goals and self.jobs == start.jobs and self.plan == start.plan and self.available == start.available, "no_partial_repair_effects"
        for r in committed:
            assert r.snapshot == start.repair_snapshot(r.global_case, r.goal_case), "committed_snapshot_is_current"
            assert start.case_for(None) == r.global_case and owner == ADMIN, "repair_requires_global_case_and_admin"
            assert all(self.available) and self.admin_feasible(), "repair_really_restores_capacity"

    def summary(self):
        return {**super().summary(), "repairs": [asdict(r) for r in self.repairs]}


def prepare(m, goal=0, outcome="continue", **changes):
    advance_to_admin(m)
    global_case, local = m.case_for(None), m.case_for(goal)
    assert global_case is not None and local is not None
    payload = {"operation": "prepare_repair", "goal_case": local,
               "goal_answer": answer(m, local, outcome), "confirm_capacity": True,
               "covers": [c.key for c in m.decisions[global_case].causes]}
    payload.update(changes)
    m.step(selected=global_case, answer=payload)
    return len(m.repairs) - 1


def commit(m, token):
    advance_to_admin(m)
    m.step(selected=m.repairs[token].goal_case, answer={"operation": "commit_repair", "repair": token})


def setup(phase=0, quotas=(1, 1, 1), paused=False):
    m = Model(phase, quotas)
    if paused:
        m.step("request_decision")
        handle(m, 0, "pause", review_in=3)
        while m.case_for(0) is None:
            m.step()
    else:
        m.step("lose_goal_capacity")
        m.step("block")
    for _ in range(2 * m.period + m.response_limit):
        m.step()
    assert m.case_for(0) is not None and m.case_for(None) is not None
    return m


def scenario_body(m, name):
    before = deepcopy(m)
    outcome = name if name in {"pause", "abandon", "achieve"} else "continue"
    if name == "invalid_answer":
        advance_to_admin(m)
        a = answer(m, m.case_for(0), "continue", action="")
        token = prepare(m, goal_answer=a)
    elif name == "bad_coverage":
        prepare(m, covers=[])
        assert not m.repairs
        return m
    else:
        token = prepare(m, outcome=outcome)
    assert m.repairs[token].state == "prepared"
    assert m.goals[0].status == before.goals[0].status
    if name == "cancel":
        m.step("cancel_repair")
    elif name == "stale_case":
        m.step("earlier_cause")
    elif name == "stale_availability":
        m.step("lose_goal_capacity", 1)
    elif name == "waiting":
        for _ in range(2 * m.period):
            m.step()
        assert m.repairs[token].state == "prepared"
        assert m.decisions[m.repairs[token].global_case].closed is None
        return m
    commit(m, token)
    if name in {"cancel", "stale_case", "stale_availability", "invalid_answer", "blocked_continue"}:
        assert m.repairs[token].state == "aborted"
        assert m.goals[0].status == before.goals[0].status
        assert m.case_for(None) is not None
    else:
        assert m.repairs[token].state == "committed", "linked_repair_reached"
        assert m.case_for(None) is None and m.case_for(0) is None
        if name == "resume":
            assert m.goals[0].status == "ready" and len(m.suspensions) == len(before.suspensions)
            for _ in range(m.period):
                m.step()
        if name in {"pause", "abandon", "achieve"}:
            assert m.goals[0].status == {"pause": "paused", "abandon": "abandoned", "achieve": "achieved"}[name]
    assert m.breaches[:len(before.breaches)] == before.breaches
    assert not any(k == "job" and m.jobs[i].goal == 2 for k, i, _ in m.breaches)
    return m


SCENARIOS = ("resume", "pause", "abandon", "achieve", "invalid_answer", "blocked_continue",
             "cancel", "stale_case", "stale_availability", "waiting", "bad_coverage")


def run_scenario(name, phase=0, quotas=(1, 1, 1), mutation="none"):
    m = setup(phase, quotas, paused=name in {"resume", "invalid_answer", "waiting"})
    m.mutation = mutation
    try:
        return scenario_body(m, name)
    except AssertionError as error:
        if not hasattr(error, "counterexample"):
            error.counterexample = m.summary()
        raise


def regression():
    # Reuse earlier scenario bodies with this engine, restoring module globals
    # afterwards. This is regression coverage, not independent verification.
    from unittest.mock import patch
    import check_model_v0_9 as previous
    with patch.object(previous, "Model", Model):
        result = {k.replace("on_v0_9", "on_v0_10"): v for k, v in previous.regression().items()}
        count = 0
        for quotas in ((1, 1, 1), (2, 1, 1)):
            for name in previous.SCENARIOS:
                for phase in range(sum(quotas) + 2):
                    m = previous.run_scenario(name, phase, quotas)
                    assert type(m) is Model
                    count += 1
        result["v0_9_scenario_bodies_on_v0_10"] = count
    return result


def boundaries():
    results = {"result": "pass"}
    m = setup(paused=True)
    token = prepare(m)
    m.step("reminder")
    assert m.repairs[token].state == "prepared"
    commit(m, token)
    assert m.repairs[token].state == "committed"
    results["reminder_preserves_proposal"] = m.summary()
    old = deepcopy(m)
    commit(m, token)
    assert m.repairs == old.repairs and len(m.jobs) >= len(old.jobs)
    assert sum(h["kind"] == "repair_committed" for h in m.history) == 1
    assert not m.trace[-1]["accepted"]
    results["repeated_commit_rejected"] = m.summary()

    m = setup(paused=True)
    token = prepare(m)
    m.step("lose_admin_capacity")
    count = sum(h["kind"] == "administration" for h in m.history)
    for _ in range(2 * m.period):
        m.step(selected=m.repairs[token].goal_case,
               answer={"operation": "commit_repair", "repair": token})
    assert m.repairs[token].state == "aborted" and m.case_for(None) is not None
    assert sum(h["kind"] == "administration" for h in m.history) == count
    results["no_admin_no_second_payment"] = m.summary()

    m = setup(paused=True)
    first = prepare(m)
    m.step("cancel_repair")
    second = prepare(m)
    commit(m, second)
    assert m.repairs[first].state == "aborted" and m.repairs[second].state == "committed"
    payment_times = [h["time"] for h in m.history if h["kind"] == "administration"
                     and not h.get("receipt") and h["time"] >= m.repairs[first].prepared]
    assert payment_times == [m.repairs[first].prepared, m.repairs[second].prepared, m.repairs[second].finished]
    results["cancelled_payment_not_reused"] = m.summary()

    m = setup(paused=True)
    m.step("request_decision", 1)
    for _ in range(m.response_limit + m.period):
        m.step()
    other = m.case_for(1)
    token = prepare(m)
    commit(m, token)
    assert m.repairs[token].state == "aborted" and m.decisions[other].closed is None
    assert m.goals[0].status == "paused" and m.case_for(None) is not None
    results["unrelated_overdue_case_prevents_false_repair"] = m.summary()
    return results


def tree(rounds=3):
    steps = leaves = committed = aborted = 0
    for phase in range(5):
        frontier = [setup(phase, paused=True)]
        for _ in range(rounds):
            following = []
            for m in frontier:
                pending = next((i for i, r in enumerate(m.repairs) if r.state == "prepared"), None)
                options = ["idle"]
                if pending is not None:
                    options += ["commit", "cancel", "stale"]
                elif m.case_for(None) is not None and m.case_for(0) is not None:
                    options += ["continue", "pause", "abandon", "achieve"]
                for option in options:
                    nxt = deepcopy(m)
                    if option == "idle":
                        advance_to_admin(nxt)
                        nxt.step()
                    elif option == "commit":
                        commit(nxt, pending)
                    elif option in {"cancel", "stale"}:
                        nxt.step("cancel_repair" if option == "cancel" else "earlier_cause")
                    else:
                        prepare(nxt, outcome=option)
                    steps += len(nxt.trace) - len(m.trace)
                    committed += sum(r.state == "committed" for r in nxt.repairs) - sum(r.state == "committed" for r in m.repairs)
                    aborted += sum(r.state == "aborted" for r in nxt.repairs) - sum(r.state == "aborted" for r in m.repairs)
                    following.append(nxt)
            frontier = following
        leaves += len(frontier)
    assert committed and aborted
    return {"result": "pass", "kind": "declared_repair_choices_after_fixed_paused_setup",
            "decision_rounds": rounds, "initial_phases": 5, "slot_transitions": steps,
            "leaves": leaves, "committed_edges": committed, "aborted_edges": aborted}


def main():
    if not __debug__:
        raise SystemExit("Verification requires assertions; do not use Python -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="results-v0-10.json")
    args = parser.parse_args()
    scenarios = []
    for quotas in ((1, 1, 1), (2, 1, 1)):
        for name in SCENARIOS:
            for phase in range(sum(quotas) + 2):
                m = run_scenario(name, phase, quotas)
                scenarios.append({"name": name, "initial_quotas": quotas, **m.summary()})
    print("SCENARIOS", len(scenarios), "passed", flush=True)
    previous = regression()
    boundary_results = boundaries()
    branches = tree()
    print("REGRESSION", previous, "TREE", branches, flush=True)
    mutations = []
    for mutation, name in (("partial_repair_commit", "pause"), ("failure_changes_capacity", "blocked_continue"),
                           ("erase_repair_breaches", "pause"), ("repair_resets_deadlines", "pause"), ("ignore_repair_staleness", "stale_case")):
        try:
            run_scenario(name, mutation=mutation)
        except AssertionError as error:
            mutations.append({"mutation": mutation, "scenario": name, "phase": 0,
                              "initial_quotas": [1, 1, 1], "detected": True, "assertion": str(error),
                              "counterexample": error.counterexample})
        else:
            raise AssertionError(f"Undetected mutation: {mutation}")
    result = {"schema_version": 7, "engine": "custom bounded Python model; not TLC",
              "scenario_count": len(scenarios), "scenarios": scenarios, "mutations": mutations,
              "regression": previous, "boundaries": boundary_results, "tree": branches,
              "source_sha256": {p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in (
                  "check_model.py", "check_integrated_model.py", "check_model_v0_6.py", "check_model_v0_7.py",
                  "check_model_v0_8.py", "check_model_v0_9.py", "check_model_v0_10.py")},
              "limitations": ["One global case and one linked goal case; exactly two ADMIN payments.",
                              "Preparation and atomic commit protocol is a trial implementation, not product persistence.",
                              "No arbitrary multi-goal repair, full graph, independent checker or production-parameter proof."]}
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    print("MUTATIONS", len(mutations), "detected; RESULTS", args.output)


if __name__ == "__main__":
    main()
