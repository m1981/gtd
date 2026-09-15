#!/usr/bin/env python3
"""GTD v0.8: immutable criterion versions and explicitly paid scope revisions.

A revision is an edit operation, not a fifth case-resolution outcome. Its
acceptance does not close the case or assert that any criterion was achieved.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path

from check_model_v0_7 import Model as PreviousModel, answer, handle, wait_for_review
from check_model_v0_6 import advance_to_admin
from check_integrated_model import ACTIVE, Job
from check_model import ADMIN


@dataclass(frozen=True)
class Criterion:
    goal: int
    version: int
    description: str
    target: int
    created: int


class Model(PreviousModel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.criteria = [Criterion(g, 1, "Confirm the declared goal result", 10, self.now)
                         for g in range(len(self.goals))]

    def admit(self):
        accepted = super().admit()
        if accepted:
            self.criteria.append(Criterion(len(self.goals) - 1, 1,
                                           "Confirm the declared goal result", 10, self.now))
        return accepted

    def resolve(self, i, response):
        if response.get("operation") == "revise_scope":
            return self.revise(i, response)
        case = self.decisions[i]
        if case.goal is not None and "version" in response:
            if response["version"] != self.goals[case.goal].version:
                return False
        return super().resolve(i, response)

    def revise(self, i, response):
        case = self.decisions[i]
        if case.goal is None:
            return False
        g, goal = case.goal, self.goals[case.goal]
        if (goal.status not in ACTIVE | {"paused"}
                or response.get("source_version") != goal.version
                or set(response.get("covers", [])) != {c.key for c in case.causes}
                or not response.get("reason") or not response.get("criterion")
                or type(response.get("target")) is not int or response["target"] <= 0):
            return False
        active = goal.status in ACTIVE
        if active and self.mutation != "revision_ignores_capacity":
            if self.case_for(None) is not None or not all(self.available):
                return False
        previous_version = goal.version
        if active:
            old = self.current(g)
            old.status, old.ended = "cancelled", self.now
        goal.version += 1
        goal.criterion_history.append(goal.version)
        self.criteria.append(Criterion(g, goal.version, response["criterion"], response["target"], self.now))
        if self.mutation == "overwrite_criterion":
            self.criteria = [c for c in self.criteria if not (c.goal == g and c.version == previous_version)]
        if active:
            self.jobs.append(Job(g, goal.version, self.now, self.now + self.period, self.quotas[g]))
            goal.action = False
            if goal.status != "blocked":
                goal.status = "needs_update"
        self.open_decision(f"scope:{g}:{goal.version}", "scope_changed", g)
        self.record("scope_changed", goal=g, previous_version=previous_version, version=goal.version,
                    reason=response["reason"], target=response["target"], status=goal.status,
                    old_job_disposition="cancelled" if active else "unchanged")
        if self.mutation == "revision_erases_breaches":
            self.breaches.clear()
        if self.mutation == "revision_resets_progress":
            goal.last_progress = self.now
        if self.mutation == "revision_closes_case":
            case.closed, case.answer = self.now, {"covers": [c.key for c in case.causes], "outcome": "scope"}
        return True

    def success_report(self):
        rows = []
        for c in self.criteria:
            evidence = [deepcopy(h) for h in self.history if h["kind"] == "success_evidence"
                        and h["goal"] == c.goal and (h["version"] == c.version
                                                     or self.mutation == "success_for_all_versions")]
            progress = [deepcopy(h) for h in self.history if h["kind"] == "progress"
                        and "evidence" in h and h["goal"] == c.goal and h["version"] == c.version]
            rows.append({**asdict(c), "current": self.goals[c.goal].version == c.version,
                         "result": "achieved" if evidence else
                         "superseded" if self.goals[c.goal].version != c.version else "not_achieved",
                         "success_evidence": evidence, "progress_evidence": progress})
        return rows

    def check_transition(self, old, start, owner, served, handled, chosen, response, skip_work):
        super().check_transition(old, start, owner, served, handled, chosen, response, skip_work)
        assert self.criteria[:len(old.criteria)] == old.criteria, "immutable_criterion_versions"
        for g, goal in enumerate(self.goals):
            versions = [c.version for c in self.criteria if c.goal == g]
            assert versions == goal.criterion_history == list(range(1, goal.version + 1)), "complete_version_chain"
        for g, goal in enumerate(self.goals[:len(old.goals)]):
            if goal.version != old.goals[g].version:
                assert handled is not None and owner == ADMIN, "paid_scope_revision"
                assert len(self.goals) == len(old.goals), "same_goal_after_revision"
                assert self.decisions[handled].closed is None, "revision_is_not_case_resolution"
                assert self.plan == old.plan, "revision_preserves_reservations"
                assert goal.last_progress == old.goals[g].last_progress, "scope_is_not_progress"
                if old.goals[g].status == "paused":
                    assert self.suspensions == old.suspensions and len(self.jobs) == len(old.jobs), "paused_revision_keeps_schedule"
                    assert goal.status == "paused", "scope_is_not_resumption"
                else:
                    assert start.case_for(None) is None and all(start.available), "revision_requires_resolved_capacity"
                    assert goal.status == ("blocked" if old.goals[g].status == "blocked" else "needs_update")
                    assert self.current(g).version == goal.version and self.current(g).partial == 0
        for row in self.success_report():
            facts = [h for h in self.history if h["kind"] == "success_evidence"
                     and h["goal"] == row["goal"] and h["version"] == row["version"]]
            assert row["success_evidence"] == facts, "success_attributed_to_exact_version"
            assert (row["result"] == "achieved") == bool(facts), "success_requires_version_evidence"

    def summary(self):
        return {**super().summary(), "criteria": [asdict(c) for c in self.criteria],
                "success_report": self.success_report()}


def revision(m, i, target=5, **changes):
    case = m.decisions[i]
    result = {"operation": "revise_scope", "source_version": m.goals[case.goal].version,
              "criterion": f"Confirm a result of {target} declared units", "target": target,
              "reason": "explicit_change_of_commitment", "covers": [c.key for c in case.causes]}
    result.update(changes)
    return result


def edit(m, g=0, target=5, **changes):
    advance_to_admin(m)
    i = m.case_for(g)
    assert i is not None
    m.step(selected=i, answer=revision(m, i, target, **changes))
    return i


def open_request(m, g=0):
    # Open after an idle ADMIN rather than consume the request's only timely
    # service opportunity without an answer in positive scenario setup.
    if m.plan[m.phase] == ADMIN:
        m.step()
    m.step("request_decision", g)


def scenario_body(m, name):
    if name in {"paused_revision", "paused_success", "paused_resume"}:
        open_request(m)
        handle(m, 0, "pause", review_in=3 * m.period)
        old_suspension = deepcopy(m.suspensions)
        old_jobs = deepcopy([j for j in m.jobs if j.goal == 0])
        open_request(m)
        edit(m)
        assert m.goals[0].version == 2 and m.goals[0].status == "paused"
        assert m.suspensions == old_suspension and [j for j in m.jobs if j.goal == 0] == old_jobs
        if name == "paused_success":
            handle(m, 0, "achieve")
            assert m.goals[0].status == "achieved"
        elif name == "paused_resume":
            # A revision leaves the old case deadline in force. Repair any
            # resulting conflict explicitly rather than silently resetting it.
            if m.case_for(None) is not None:
                handle(m, 0, "pause", review_in=2 * m.period)
                handle(m, None, "restore")
                wait_for_review(m)
            handle(m, 0)
            assert m.goals[0].status == "ready" and m.current(0).version == 2
    else:
        if name == "backlog_revision":
            while m.now < m.period:
                m.step(skip_work=m.plan[m.phase] == 0)
        elif name == "blocked_revision":
            m.step("block")
            while m.case_for(0) is None:
                m.step()
        else:
            if name == "progress_history":
                m.step("progress")
            open_request(m)
        if name == "conflict_rejection":
            m.step("lose_goal_capacity", 1)
        if name == "backlog_revision":
            while m.plan[m.phase] != ADMIN:
                m.step(skip_work=m.plan[m.phase] == 0)
        old_breaches = deepcopy(m.breaches)
        if name == "stale_revision":
            edit(m, source_version=0)
            assert m.goals[0].version == 1
        elif name == "invalid_revision":
            edit(m, target=0)
            assert m.goals[0].version == 1
        elif name == "conflict_rejection":
            edit(m)
            assert m.goals[0].version == 1
        else:
            edit(m, target=20 if name == "expanded_scope" else 5)
            assert m.goals[0].version == 2, "scope_change_reached"
            assert m.breaches[:len(old_breaches)] == old_breaches
            if name == "blocked_revision":
                assert m.goals[0].status == "blocked"
            elif name == "success_after_reduction":
                handle(m, 0, "achieve")
                assert m.goals[0].status == "achieved"
            elif name == "stale_success":
                handle(m, 0, "achieve", version=1)
                assert m.goals[0].status != "achieved"
                handle(m, 0, "achieve")
                assert m.goals[0].status == "achieved"
            elif name == "repeat_revision":
                # Repeated edits cannot extend the open case's old deadlines.
                # Pause first if the global queue no longer fits those dates.
                handle(m, 0, "pause", review_in=3 * m.period)
                open_request(m)
                edit(m, target=3)
                assert m.goals[0].version == 3
                handle(m, 0, "achieve")
            elif name == "progress_history":
                rows = [r for r in m.success_report() if r["goal"] == 0]
                assert rows[0]["progress_evidence"] and not rows[1]["progress_evidence"]
        if name == "backlog_revision":
            assert ("job", 0, m.period) in m.breaches
            assert m.jobs[0].status == "cancelled" and m.jobs[0].due == m.period
    rows = [r for r in m.success_report() if r["goal"] == 0]
    if len(rows) > 1:
        assert rows[0]["result"] == "superseded" and not rows[0]["success_evidence"]
    assert not any(k == "job" and m.jobs[i].goal == 2 for k, i, _ in m.breaches), "unaffected_goal_deadline"
    return m


SCENARIOS = ("success_after_reduction", "expanded_scope", "stale_success", "repeat_revision",
             "stale_revision", "invalid_revision", "conflict_rejection", "progress_history",
             "backlog_revision", "blocked_revision", "paused_revision", "paused_success", "paused_resume")


def run_scenario(name, phase=0, quotas=(1, 1, 1), mutation="none"):
    m = Model(phase=phase, quotas=quotas, mutation=mutation)
    try:
        return scenario_body(m, name)
    except AssertionError as error:
        if not hasattr(error, "counterexample"):
            error.counterexample = m.summary()
        raise


def regression():
    from check_model_v0_6 import SCENARIOS as previous_scenarios, scenario_body as previous_body
    count = 0
    for quotas in ((1, 1, 1), (2, 1, 1)):
        for name in previous_scenarios:
            spare = int(name in {"positive_admission", "capacity_and_admission"})
            for phase in range(sum(quotas) + 2 + spare):
                m = Model(phase, quotas, spare=spare, effect_limit=4 if name == "strategy" else 100)
                previous_body(m, name)
                count += 1
    from check_model_v0_7 import SCENARIOS as suspension_scenarios, scenario_body as suspension_body
    suspension_count = 0
    for quotas in ((1, 1, 1), (2, 1, 1)):
        for name in suspension_scenarios:
            for phase in range(sum(quotas) + 2):
                period = sum(quotas) + 2
                review_in = 3 * period if name in {"early_review", "capacity_taken"} else 3
                m = suspension_setup(phase, quotas, review_in, blocked=name == "blocked_resume")
                suspension_body(m, name)
                suspension_count += 1
    return {"result": "pass", "v0_6_scenario_bodies_on_v0_8": count,
            "v0_7_scenario_bodies_on_v0_8": suspension_count}


def suspension_setup(phase=0, quotas=(1, 1, 1), review_in=3, blocked=False):
    # Same inputs as the v0.7 fixture, using the new Model class.
    m = Model(phase=phase, quotas=quotas)
    m.step("progress")
    if blocked:
        m.step("block")
    if m.plan[m.phase] == ADMIN:
        m.step("request_decision", selected=len(m.decisions), answer={
            "covers": [f"request:0:{len(m.history)}"], "outcome": "pause",
            "reason": "explicit_user_choice", "review_in": review_in})
    else:
        m.step("request_decision")
        handle(m, 0, "pause", review_in=review_in)
    assert m.goals[0].status == "paused"
    return m


def revision_tree(horizon=12):
    leaves = transitions = edits = successes = 0
    for phase in range(5):
        seed = suspension_setup(phase)
        wait_for_review(seed)
        frontier = [seed]
        for _ in range(horizon):
            following = []
            for m in frontier:
                options = [(None, None)]
                if m.plan[m.phase] == ADMIN and m.available[m.phase]:
                    for i in m.pending():
                        case = m.decisions[i]
                        if case.goal is None:
                            options.append((i, answer(m, i, "restore")))
                        else:
                            options.extend((i, revision(m, i, target)) for target in (5, 20))
                            options.append((i, revision(m, i, source_version=0)))
                            for outcome in ("continue", "pause", "abandon", "achieve"):
                                options.append((i, answer(m, i, outcome, review_in=3)))
                            options.append((i, answer(m, i, "achieve", version=m.goals[case.goal].version - 1)))
                for selected, response in options:
                    nxt = deepcopy(m)
                    nxt.step(selected=selected, answer=response)
                    transitions += 1
                    edits += sum(g.version for g in nxt.goals) > sum(g.version for g in m.goals)
                    successes += nxt.goals[0].status == "achieved" and m.goals[0].status != "achieved"
                    assert not any(k == "job" and nxt.jobs[j].goal == 2 for k, j, _ in nxt.breaches)
                    following.append(nxt)
            frontier = following
        leaves += len(frontier)
    assert edits and successes
    return {"result": "pass", "kind": "all_declared_revision_and_answer_choices_after_suspension_review",
            "initial_phases": 5, "horizon": horizon, "leaves": leaves, "transitions": transitions,
            "accepted_revisions": edits, "success_transitions": successes}


def boundary_checks():
    m = Model(quotas=(2, 1, 1))
    m.step("progress")
    m.step("block")
    m.step("request_decision")
    edit(m)
    assert m.jobs[0].partial == 1 and m.jobs[0].status == "cancelled"
    assert m.current(0).partial == 0 and m.current(0).version == 2
    partial = m.summary()
    # The same closure rules apply if a ready-action reply was prepared for v1.
    m = Model()
    open_request(m)
    edit(m)
    handle(m, 0, "continue", version=1)
    assert m.goals[0].status == "needs_update" and not m.trace[-1]["accepted"]
    stale = m.summary()
    # A terminal criterion must not be rewritten after success.
    m = Model()
    open_request(m)
    handle(m, 0, "achieve")
    open_request(m)
    edit(m)
    assert m.goals[0].version == 1 and m.goals[0].status == "achieved"
    return {"result": "pass", "partial_work": partial,
            "stale_continuation": stale, "terminal_revision_rejected": m.summary()}


def main():
    if not __debug__:
        raise SystemExit("Verification requires assertions; do not use Python -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="results-v0-8.json")
    args = parser.parse_args()
    scenarios = []
    for quotas in ((1, 1, 1), (2, 1, 1)):
        for name in SCENARIOS:
            for phase in range(sum(quotas) + 2):
                m = run_scenario(name, phase, quotas)
                scenarios.append({"name": name, "initial_quotas": quotas, **m.summary()})
    print("SCENARIOS", len(scenarios), "passed", flush=True)
    previous = regression()
    print("REGRESSION", previous, flush=True)
    boundaries = boundary_checks()
    tree = revision_tree()
    print("REVISION TREE", tree["leaves"], "passed", flush=True)
    mutants = []
    for mutation, name in (("overwrite_criterion", "success_after_reduction"),
                           ("revision_erases_breaches", "backlog_revision"),
                           ("revision_resets_progress", "progress_history"),
                           ("revision_closes_case", "paused_revision"),
                           ("success_for_all_versions", "success_after_reduction"),
                           ("revision_ignores_capacity", "conflict_rejection")):
        try:
            run_scenario(name, mutation=mutation)
        except AssertionError as error:
            mutants.append({"mutation": mutation, "scenario": name, "phase": 0,
                            "initial_quotas": [1, 1, 1], "detected": True, "assertion": str(error),
                            "counterexample": error.counterexample})
        else:
            raise AssertionError(f"Undetected mutation: {mutation}")
    result = {"schema_version": 5, "engine": "custom Python bounded verification; not TLC",
              "scenario_count": len(scenarios), "scenarios": scenarios, "regression": previous,
              "boundaries": boundaries, "revision_tree": tree,
              "mutations": mutants, "source_sha256": {
                  p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in (
                      "check_model.py", "check_integrated_model.py", "check_model_v0_6.py",
                      "check_model_v0_7.py", "check_model_v0_8.py")},
              "limitations": ["Scope revision is a separate paid edit, not a fifth resolution outcome: trial protocol.",
                              "Active revision explicitly cancels the old job and creates a new one with unchanged Q.",
                              "No complete state graph, independent checker or production-parameter proof.",
                              "Criterion targets are illustrative labels; evidence truth is not externally checked.",
                              "No persistence, late fact corrections or general quota/plan changes."]}
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    print("MUTATIONS", len(mutants), "detected; RESULTS", args.output)


if __name__ == "__main__":
    main()
