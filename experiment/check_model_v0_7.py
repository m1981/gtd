#!/usr/bin/env python3
"""GTD v0.7: suspension records, due reviews and paid same-goal resumption.

This is a bounded verification model, not an application or a TLC run.
The v0.6 engine remains unchanged and supplies the shared slot transaction.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path

from check_model_v0_6 import Model as PreviousModel, answer_for, advance_to_admin
from check_model import ADMIN, FREE
from check_integrated_model import Job


@dataclass
class Suspension:
    goal: int
    started: int
    review_at: int
    dependency_pending: bool
    ended: int | None = None
    outcome: str | None = None


class Model(PreviousModel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.suspensions: list[Suspension] = []

    def suspended(self, g):
        return next((i for i, s in enumerate(self.suspensions) if s.goal == g and s.ended is None), None)

    def monitor(self):
        # Add review causes before the inherited queue-capacity/breach monitor.
        for i, s in enumerate(self.suspensions):
            if s.ended is None and self.now >= s.review_at and self.mutation != "omit_review":
                self.open_decision(f"suspension:{i}", "suspension_review", s.goal,
                                   due=s.review_at + self.response_limit)
        super().monitor()

    def review(self):
        result = super().review()
        result["suspended_goals"] = [{"goal": s.goal, "suspension": i, "review_at": s.review_at,
                                      "review_due": self.now >= s.review_at}
                                     for i, s in enumerate(self.suspensions) if s.ended is None]
        return result

    def resolve(self, i, answer):
        case = self.decisions[i]
        g = case.goal
        previous = self.suspended(g) if g is not None else None
        if previous is not None and answer.get("outcome") == "continue":
            return self.resume(i, answer)
        pending_dependency = (self.suspensions[previous].dependency_pending if previous is not None
                              else g is not None and self.goals[g].status == "blocked")
        if not super().resolve(i, answer):
            return False
        if previous is not None:
            self.suspensions[previous].ended = self.now
            self.suspensions[previous].outcome = answer["outcome"]
        if g is not None and answer["outcome"] == "pause":
            self.suspensions.append(Suspension(g, self.now, self.now + answer["review_in"], pending_dependency))
            self.record("suspension_started", suspension=len(self.suspensions) - 1,
                        goal=g, review_at=self.suspensions[-1].review_at)
        return True

    def resume(self, i, answer):
        """Continuation of a paused goal is an atomic new commitment.

        The old cancelled job is not reopened. The current answer is excluded
        from future administrative demand because this slot pays for it.
        An unresolved global conflict still prevents resumption.
        """
        case = self.decisions[i]
        g, goal = case.goal, self.goals[case.goal]
        suspension = self.suspensions[self.suspended(g)]
        if (set(answer.get("covers", [])) != {c.key for c in case.causes}
                or not answer.get("action") or answer.get("version") != goal.version):
            return False
        if suspension.dependency_pending and not answer.get("dependency_ready"):
            return False
        if self.mutation != "ignore_resume_capacity":
            if self.case_for(None) is not None or not all(self.available) or not self.admin_feasible(exclude=i):
                return False
        free = [k for k, owner in enumerate(self.plan) if owner == FREE and self.available[k]]
        needed = self.quotas[g]
        if len(free) < needed:
            if self.mutation == "steal_resume_slots":
                free += [k for k, owner in enumerate(self.plan) if owner >= 0 and owner != g]
            else:
                return False
        expired_strategy = goal.strategy_due <= self.now
        if expired_strategy and not (answer.get("basis") and answer.get("stop_condition")
                                     and 0 < answer.get("review_in", 0) <= self.effect_limit):
            return False
        for k in free[:needed]:
            self.plan[k] = g
        if self.mutation == "reopen_cancelled_job":
            old = next(j for j in reversed(self.jobs) if j.goal == g)
            old.status, old.ended = "open", None
        else:
            self.jobs.append(Job(g, goal.version, self.now, self.now + self.period, needed))
        goal.status, goal.action, goal.block_until = "ready", True, None
        if expired_strategy:
            goal.strategy_due = self.now + answer["review_in"]
            self.record("bounded_trial", goal=g, until=goal.strategy_due,
                        basis=answer["basis"], stop_condition=answer["stop_condition"])
        if self.mutation == "reset_work_history":
            goal.last_work, goal.last_progress = None, None
        suspension.ended, suspension.outcome = self.now, "continue"
        case.closed, case.answer = self.now, deepcopy(answer)
        self.record("resumed", goal=g, job=len(self.jobs) - 1, slots=free[:needed],
                    action=answer["action"], dependency_ready=bool(answer.get("dependency_ready")))
        self.record("case_closed", case=i, answer=deepcopy(answer))
        return True

    def check_transition(self, old, start, owner, served, handled, chosen, answer, skip_work):
        super().check_transition(old, start, owner, served, handled, chosen, answer, skip_work)
        for i, s in enumerate(old.suspensions):
            new = self.suspensions[i]
            assert (new.goal, new.started, new.review_at, new.dependency_pending) == (
                s.goal, s.started, s.review_at, s.dependency_pending), "immutable_suspension_record"
            if s.ended is not None:
                assert new == s, "closed_suspension_immutable"
        for g, goal in enumerate(self.goals):
            assert sum(s.goal == g and s.ended is None for s in self.suspensions) == (
                1 if goal.status == "paused" else 0), "suspension_matches_status"
        for i, s in enumerate(self.suspensions):
            if s.ended is None:
                assert s.goal in self.review()["goals"]["paused"], "paused_goal_visible"
                assert not any(j.goal == s.goal and j.status == "open" for j in self.jobs), "no_quota_while_paused"
                if self.now >= s.review_at:
                    assert any(c.key == f"suspension:{i}" for case in self.decisions for c in case.causes), "due_review_created"
        for g, goal in enumerate(self.goals[:len(old.goals)]):
            if old.goals[g].status == "paused" and goal.status == "ready":
                assert len(self.goals) == len(old.goals), "same_goal_identity"
                assert goal.version == old.goals[g].version, "same_criterion_version"
                assert goal.last_work == old.goals[g].last_work and goal.last_progress == old.goals[g].last_progress, "resume_preserves_work_dates"
                assert handled is not None and owner == ADMIN, "paid_explicit_resumption"
                assert start.case_for(None) is None and all(start.available), "resume_requires_resolved_capacity"
                assert all(start.plan[k] == FREE for k, x in enumerate(self.plan)
                           if x == g), "resume_only_uses_free_slots"
                current = self.current(g)
                assert current.created == self.now and current.due == self.now + self.period
                assert current.partial == 0, "fresh_quota_without_old_work_credit"
                assert len(self.jobs) == len(old.jobs) + 1, "new_job_for_resumption"

    def summary(self):
        return {**super().summary(), "suspensions": [asdict(s) for s in self.suspensions]}


def answer(m, i, outcome="continue", **changes):
    result = answer_for(m, i, outcome)
    result.update(dependency_ready=True)
    result.update(changes)
    return result


def handle(m, g, outcome="continue", **changes):
    advance_to_admin(m)
    i = m.case_for(g)
    assert i is not None
    m.step(selected=i, answer=answer(m, i, outcome, **changes))
    return i


def wait_for_review(m, g=0):
    s = m.suspensions[m.suspended(g)]
    while m.now < s.review_at:
        m.step()
    assert m.case_for(g) is not None


def setup(phase=0, quotas=(1, 1, 1), mutation="none", blocked=False, review_in=3):
    m = Model(phase=phase, quotas=quotas, mutation=mutation)
    m.step("progress")
    if blocked:
        m.step("block")
    if m.plan[m.phase] == ADMIN:
        # A request and its explicit answer can arrive together at slot start.
        m.step("request_decision", selected=len(m.decisions), answer={
            "covers": [f"request:0:{len(m.history)}"], "outcome": "pause",
            "reason": "explicit_user_choice", "review_in": review_in})
    else:
        m.step("request_decision")
        handle(m, 0, "pause", review_in=review_in)
    assert m.goals[0].status == "paused"
    return m


def scenario_body(m, name):
    old_jobs = deepcopy(m.jobs)
    goal_count = len(m.goals)
    if name in {"resume", "repeat_cycle", "blocked_resume", "invalid_resume", "abandon", "achieve"}:
        wait_for_review(m)
        if name == "blocked_resume":
            handle(m, 0, dependency_ready=False)
            assert m.goals[0].status == "paused"
            # If retrying no longer fits the original response deadline, keep
            # the conflict and explicitly renew suspension before repairing it.
            if m.case_for(None) is not None:
                handle(m, 0, "pause", review_in=2 * m.period)
                handle(m, None, "restore")
                wait_for_review(m)
        if name == "invalid_resume":
            handle(m, 0, action="")
            assert m.goals[0].status == "paused"
            return m
        outcome = name if name in {"abandon", "achieve"} else "continue"
        handle(m, 0, outcome)
        if outcome == "continue":
            assert m.goals[0].status == "ready", "resumption_reached"
            assert len(m.goals) == goal_count
            first_new = m.current(0)
            for _ in range(m.period):
                m.step()
            assert first_new.status == "done" and first_new.ended <= first_new.due
            if name == "repeat_cycle":
                m.step("request_decision")
                handle(m, 0, "pause", review_in=3)
                wait_for_review(m)
                handle(m, 0)
                assert m.goals[0].status == "ready" and len(m.suspensions) == 2
        else:
            assert m.goals[0].status == {"abandon": "abandoned", "achieve": "achieved"}[name]
            assert m.suspended(0) is None
    elif name in {"missed_review", "renew_pause", "history_recovery"}:
        wait_for_review(m)
        for k in range(m.response_limit + m.period):
            m.step("reminder" if k % 2 else "wait_for_information")
        original = deepcopy(m.suspensions[0])
        i = m.case_for(0)
        assert m.goals[0].status == "paused" and i in m.review()["overdue_cases"]
        assert any(b[0] == "cause" and b[1] == "suspension:0" for b in m.breaches)
        if name != "missed_review":
            handle(m, 0, "pause", review_in=2 * m.period)
            assert len(m.suspensions) == 2 and m.suspensions[0].review_at == original.review_at
            assert m.decisions[i].closed is not None
        if name == "history_recovery":
            handle(m, None, "restore")
            wait_for_review(m)
            handle(m, 0)
            assert m.goals[0].status == "ready"
    elif name == "capacity_taken":
        # Fill every released goal slot with new commitments before review.
        for _ in range(m.quotas[0]):
            m.step("admit")
        assert FREE not in m.plan
        wait_for_review(m)
        handle(m, 0)
        assert m.goals[0].status == "paused" and m.case_for(0) is not None
    elif name == "global_conflict":
        m.step("lose_goal_capacity", 1)
        wait_for_review(m)
        handle(m, 0)
        assert m.goals[0].status == "paused"
    elif name == "lost_admin":
        m.step("lose_admin_capacity")
        wait_for_review(m)
        i = m.case_for(0)
        for _ in range(m.response_limit + m.period):
            m.step(selected=i, answer=answer(m, i))
        assert m.goals[0].status == "paused" and m.decisions[i].closed is None
    elif name == "early_review":
        assert m.now < m.suspensions[0].review_at
        m.step("request_decision")
        handle(m, 0)
        assert m.goals[0].status == "ready" and m.now < m.suspensions[0].review_at
    else:
        raise ValueError(name)
    for i, job in enumerate(old_jobs):
        if job.goal == 0:
            assert m.jobs[i] == job, "old_goal_jobs_unchanged"
    assert not any(k == "job" and m.jobs[i].goal == 2 for k, i, _ in m.breaches), "unaffected_goal_deadline"
    return m


SCENARIOS = ("resume", "repeat_cycle", "blocked_resume", "invalid_resume", "abandon", "achieve",
             "missed_review", "renew_pause", "history_recovery", "capacity_taken", "global_conflict",
             "lost_admin", "early_review")


def run_scenario(name, phase=0, quotas=(1, 1, 1), mutation="none"):
    m = None
    try:
        m = setup(phase, quotas, mutation, blocked=name == "blocked_resume",
                  review_in=3 * (sum(quotas) + 2) if name in {"early_review", "capacity_taken"} else 3)
        return scenario_body(m, name)
    except AssertionError as error:
        if not hasattr(error, "counterexample") and m is not None:
            error.counterexample = m.summary()
        raise


def choices(horizon=12):
    leaves = steps = resumed = ignored = 0
    for phase in range(5):
        frontier = [setup(phase)]
        for _ in range(horizon):
            following = []
            for m in frontier:
                options = [(None, None)]
                if m.plan[m.phase] == ADMIN and m.available[m.phase]:
                    for i in m.pending():
                        outcomes = ("restore",) if m.decisions[i].goal is None else ("continue", "pause", "abandon", "achieve")
                        for outcome in outcomes:
                            options.append((i, answer(m, i, outcome, review_in=3)))
                        options.append((i, answer(m, i, action="")))
                for i, a in options:
                    nxt = deepcopy(m)
                    was_paused = m.goals[0].status == "paused"
                    nxt.step(selected=i, answer=a)
                    steps += 1
                    resumed += was_paused and nxt.goals[0].status == "ready"
                    assert not any(k == "job" and nxt.jobs[j].goal == 2 for k, j, _ in nxt.breaches)
                    following.append(nxt)
            frontier = following
        leaves += len(frontier)
        ignored += sum(m.goals[0].status == "paused" and m.case_for(0) in m.review()["overdue_cases"] for m in frontier)
    assert resumed and ignored
    return {"result": "pass", "kind": "all_declared_answers_after_fixed_suspension",
            "initial_phases": 5, "horizon": horizon, "leaves": leaves, "transitions": steps,
            "resumptions": resumed, "overdue_paused_leaves": ignored}


def history_boundaries():
    # Suspend a partially executed quota without crediting it to the new one.
    m = Model(phase=0, quotas=(2, 1, 1))
    m.step("progress")
    m.step("block")
    m.step("request_decision")
    handle(m, 0, "pause", review_in=3)
    assert m.jobs[0].partial == 1 and m.jobs[0].status == "cancelled"
    previous = deepcopy(m.jobs[0])
    wait_for_review(m)
    handle(m, 0)
    assert m.goals[0].status == "ready" and m.current(0).partial == 0
    assert m.jobs[0] == previous
    partial_trace = m.summary()
    # An already missed work promise remains missed after suspension/resume.
    m = Model()
    m.step("block")
    for _ in range(m.period + 1):
        m.step()
    handle(m, 0, "pause", review_in=2 * m.period)
    assert ("job", 0, 5) in m.breaches
    if m.case_for(None) is not None:
        handle(m, None, "restore")
    wait_for_review(m)
    handle(m, 0)
    assert m.goals[0].status == "ready" and ("job", 0, 5) in m.breaches
    assert m.jobs[0].status == "cancelled" and m.jobs[0].due == 5
    missed_trace = m.summary()
    # Expired strategy evaluation must not be silently renewed at resumption.
    m = Model(effect_limit=8)
    m.goals[1].strategy_due = m.goals[2].strategy_due = 100
    m.step("request_decision")
    handle(m, 0, "pause", review_in=10)
    wait_for_review(m)
    assert m.case_for(None) is None
    handle(m, 0, basis="")
    assert m.goals[0].status == "paused"
    # Inspect the rejection itself; later recovery has separate scenarios.
    assert not m.trace[-1]["accepted"]
    strategy_trace = m.summary()
    # A paid resumption completed exactly at the response deadline is timely.
    m = Model()
    m.step("request_decision")
    handle(m, 0, "pause", review_in=4)
    wait_for_review(m)
    i = m.case_for(0)
    due = m.decisions[i].due
    while m.now < due - 1:
        m.step()
    assert m.plan[m.phase] == ADMIN
    m.step(selected=i, answer=answer(m, i))
    assert m.decisions[i].closed == due and m.goals[0].status == "ready"
    assert not any(b[0] == "cause" and b[1] == "suspension:0" for b in m.breaches)
    return {"result": "pass", "partial_quota_trace": partial_trace,
            "missed_work_trace": missed_trace, "expired_strategy_rejection": strategy_trace,
            "exact_response_deadline": m.summary()}


def inherited_regression():
    from check_model_v0_6 import SCENARIOS as old_scenarios, scenario_body as old_scenario
    count = 0
    for quotas in ((1, 1, 1), (2, 1, 1)):
        for name in old_scenarios:
            spare = int(name in {"positive_admission", "capacity_and_admission"})
            for phase in range(sum(quotas) + 2 + spare):
                m = Model(phase, quotas, spare=spare, effect_limit=4 if name == "strategy" else 100)
                old_scenario(m, name)
                count += 1
    return {"result": "pass", "scenarios": count,
            "scope": "All v0.6 scenario bodies executed using the v0.7 Model class."}


def main():
    if not __debug__:
        raise SystemExit("Verification requires assertions; do not use Python -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="results-v0-7.json")
    args = parser.parse_args()
    scenarios = []
    for quotas in ((1, 1, 1), (2, 1, 1)):
        for name in SCENARIOS:
            for phase in range(sum(quotas) + 2):
                m = run_scenario(name, phase, quotas)
                scenarios.append({"name": name, "initial_quotas": quotas, **m.summary()})
    print("SCENARIOS", len(scenarios), "passed", flush=True)
    boundaries = history_boundaries()
    regression = inherited_regression()
    print("REGRESSION", regression["scenarios"], "passed", flush=True)
    tree = choices()
    print("CHOICE TREE", tree["leaves"], "passed", flush=True)
    mutants = []
    for mutation, name in (("omit_review", "resume"), ("ignore_resume_capacity", "global_conflict"),
                           ("steal_resume_slots", "capacity_taken"), ("reopen_cancelled_job", "resume"),
                           ("reset_work_history", "resume")):
        try:
            run_scenario(name, mutation=mutation)
        except AssertionError as error:
            mutants.append({"mutation": mutation, "scenario": name, "phase": 0,
                            "initial_quotas": [1, 1, 1], "detected": True,
                            "assertion": str(error), "counterexample": getattr(error, "counterexample", None)})
        else:
            raise AssertionError(f"Undetected mutation: {mutation}")
    result = {"schema_version": 4, "engine": "custom bounded Python model; not TLC",
              "scenario_count": len(scenarios), "scenarios": scenarios, "choices": tree, "mutations": mutants,
              "history_boundaries": boundaries, "inherited_regression": regression,
              "source_sha256": {p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in (
                  "check_model.py", "check_integrated_model.py", "check_model_v0_6.py", "check_model_v0_7.py")},
              "limitations": ["Bounded scenarios and one fixed-setup answer tree, not a complete state graph.",
                              "Review opens at review_at with response deadline review_at+R: trial interpretation.",
                              "Same-goal resumption uses FREE slots only and rejects unresolved global conflicts.",
                              "No full scope edits, persistence, late corrections or production-parameter proof.",
                              "No independent checker run. Human evidence and readiness are symbolic declarations."]}
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    print("MUTATIONS", len(mutants), "detected; RESULTS", args.output)


if __name__ == "__main__":
    main()
