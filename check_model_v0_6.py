#!/usr/bin/env python3
"""GTD v0.6: grouped cases, atomic paid answers and user-selected queue order.

The v0.5 module is preserved as a reusable goal/job/planner component. This
module replaces its case state, queue, monitor, service and verification logic.
Use ordinary Python (not -O); no third-party dependencies are required.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import asdict, dataclass, field
import hashlib
import json
from pathlib import Path

from check_integrated_model import ACTIVE, Goal, Job, Model as PreviousModel
from check_model import ADMIN, BUFFER, FREE, plans_for


@dataclass(frozen=True)
class Cause:
    key: str
    reason: str
    created: int
    due: int


@dataclass
class Case:
    goal: int | None
    created: int
    causes: list[Cause] = field(default_factory=list)
    reminder_at: int | None = None
    closed: int | None = None
    answer: dict | None = None

    @property
    def due(self):
        return min(c.due for c in self.causes)


class Model(PreviousModel):
    def __init__(self, phase=0, quotas=(1, 1, 1), effect_limit=100, spare=0,
                 mutation="none"):
        super().__init__(phase=phase, quotas=quotas, effect_limit=effect_limit,
                         mutation=mutation)
        self.decisions: list[Case] = []
        if spare:
            self.plan[-2:-2] = [FREE] * spare
            self.period = len(self.plan)
            self.available = [True] * self.period
            for job in self.jobs:
                job.due = self.period

    def case_for(self, goal):
        return next((i for i, c in enumerate(self.decisions)
                     if c.goal == goal and c.closed is None), None)

    def open_decision(self, key, reason, g=None, cost=None, due=None):
        if any(c.key == key for case in self.decisions for c in case.causes):
            return
        i = self.case_for(g)
        if i is None or self.mutation == "split_cases":
            i = len(self.decisions)
            self.decisions.append(Case(g, self.now))
        case = self.decisions[i]
        if self.mutation == "merge_resets_deadlines":
            case.causes = [Cause(c.key, c.reason, c.created, self.now + self.response_limit)
                           for c in case.causes]
        cause = Cause(key, reason, self.now, self.now + self.response_limit if due is None else due)
        case.causes.append(cause)
        self.record("cause_added", case=i, **asdict(cause))

    def pending(self):
        return sorted((i for i, c in enumerate(self.decisions) if c.closed is None),
                      key=lambda i: (self.decisions[i].due, self.decisions[i].created, i))

    def admin_feasible(self, exclude=None):
        demand = 0
        for i in self.pending():
            if i == exclude:
                continue
            demand += 1
            due = self.decisions[i].due
            slots = sum(self.plan[(self.phase + k) % self.period] == ADMIN
                        and self.available[(self.phase + k) % self.period]
                        for k in range(max(0, due - self.now)))
            if demand > slots:
                return False
        return True

    def conflicts(self):
        return (not all(self.available) or not self.admin_feasible()
                or self.case_for(None) is not None)

    def monitor(self):
        for i, job in enumerate(self.jobs):
            if job.status == "open" and self.now >= job.due:
                breach = ("job", i, job.due)
                if breach not in self.breaches:
                    self.breaches.append(breach)
                    self.open_decision(f"job:{i}", "backlog", job.goal)
        for g, goal in enumerate(self.goals):
            if goal.status == "blocked" and self.now >= goal.block_until:
                self.open_decision(f"block:{g}:{goal.block_until}", "block_limit", g)
            if goal.status in ACTIVE and self.now >= goal.strategy_due:
                self.open_decision(f"effect:{g}:{goal.strategy_due}", "strategy", g)
                if goal.status == "ready":
                    goal.status, goal.action = "needs_update", False
        if not all(self.available) or not self.admin_feasible():
            if self.case_for(None) is None:
                self.open_decision(f"capacity:{len(self.decisions)}", "capacity")
        for i in self.pending():
            # Per-cause misses retain their own deadlines even after aggregation.
            for cause in self.decisions[i].causes:
                breach = ("cause", cause.key, cause.due)
                if self.now >= cause.due and breach not in self.breaches:
                    self.breaches.append(breach)

    def review(self):
        # Reminder suppression is not removal from the review.
        return {"open_cases": self.pending(),
                "overdue_cases": [i for i in self.pending() if self.decisions[i].due <= self.now],
                "goals": {state: [g for g, goal in enumerate(self.goals) if goal.status == state]
                          for state in sorted({x.status for x in self.goals})}}

    def event(self, name, g=0):
        if name in {"reminder", "wait_for_information"}:
            i = self.case_for(g)
            if i is None:
                raise ValueError("A reminder requires an open case")
            self.decisions[i].reminder_at = self.now + self.period
            self.record(name, case=i, reminder_at=self.decisions[i].reminder_at)
            if self.mutation == "reminder_resets_deadlines":
                case = self.decisions[i]
                case.causes = [Cause(c.key, c.reason, c.created, self.now + self.response_limit)
                               for c in case.causes]
            return
        if name == "review":
            self.record("review", **self.review())
            return
        if name == "request_decision":
            self.open_decision(f"request:{g}:{len(self.history)}", "user_request", g)
            return
        if name == "earlier_cause":
            self.open_decision(f"urgent:{g}:{len(self.history)}", "path_review", g, due=self.now + 1)
            return
        if name == "admit":
            self.admit()
            return
        if name == "restore_availability":
            self.available = [True] * self.period
            self.record(name)
            return
        super().event(name, g)

    def admit(self):
        # A narrow executable admission, not a complete activation UI/lifecycle.
        if (self.conflicts() and self.mutation != "admit_during_conflict") or FREE not in self.plan:
            self.record("admission_rejected")
            return False
        g = len(self.goals)
        self.goals.append(Goal(strategy_due=self.now + self.effect_limit))
        self.quotas += (1,)
        self.plan[self.plan.index(FREE)] = g
        self.jobs.append(Job(g, 1, self.now, self.now + self.period, 1))
        self.record("admitted", goal=g)
        return True

    def resolve(self, i, answer):
        """Validate the entire answer before applying any commitment changes."""
        case = self.decisions[i]
        required = {c.key for c in case.causes}
        if set(answer.get("covers", [])) != required and self.mutation != "close_partial_case":
            return False
        outcome = answer.get("outcome")
        if case.goal is None:
            if outcome != "restore" or not answer.get("confirm_capacity"):
                return False
            trial = deepcopy(self)
            trial.available = [True] * self.period
            trial.plan = [ADMIN if x == BUFFER else x for x in self.plan]
            if not trial.admin_feasible(exclude=i):
                return False
            self.available, self.plan = trial.available, trial.plan
            self.record("capacity_response", case=i, basis="explicit_buffer_and_availability_consent")
        else:
            g, goal = case.goal, self.goals[case.goal]
            if outcome == "continue":
                if goal.status not in ACTIVE or goal.status == "blocked" or not answer.get("action"):
                    return False
                if any(x == g and not self.available[k] for k, x in enumerate(self.plan)):
                    return False
                job = self.current(g)
                slots = [self.now + k + 1 for k in range(self.period)
                         if self.plan[(self.phase + k) % self.period] == g]
                needed = job.quota - job.partial
                if len(slots) < needed:
                    return False
                finish = slots[needed - 1]
                if finish > job.due and (self.now < job.due or not answer.get("late_recovery")):
                    return False
                strategy = any(c.reason == "strategy" for c in case.causes)
                if strategy and not (answer.get("basis") and answer.get("stop_condition")
                                     and 0 < answer.get("review_in", 0) <= self.effect_limit):
                    return False
                goal.status, goal.action = "ready", True
                if strategy:
                    goal.strategy_due = self.now + answer["review_in"]
                    self.record("bounded_trial", goal=g, until=goal.strategy_due,
                                basis=answer["basis"], stop_condition=answer["stop_condition"])
                self.record("next_action", goal=g, action=answer["action"], planned_finish=finish,
                            late_recovery=bool(answer.get("late_recovery")), original_due=job.due)
            elif outcome in {"pause", "abandon", "achieve"}:
                if outcome in {"pause", "abandon"} and not answer.get("reason"):
                    return False
                if outcome == "pause" and answer.get("review_in", 0) <= 0:
                    return False
                if outcome == "achieve":
                    if not answer.get("evidence") or (answer.get("version") != goal.version
                                                       and self.mutation != "wrong_version_success"):
                        return False
                    self.record("success_evidence", goal=g, version=answer.get("version"),
                                evidence=answer["evidence"])
                for job in self.jobs:
                    if job.goal == g and job.status == "open":
                        job.status, job.ended = "cancelled", self.now
                goal.status = {"pause": "paused", "abandon": "abandoned", "achieve": "achieved"}[outcome]
                goal.action = False
                self.plan = [FREE if x == g else x for x in self.plan]
                self.record("commitment_ended", goal=g, outcome=outcome, reason=answer.get("reason"),
                            review_at=self.now + answer["review_in"] if outcome == "pause" else None)
                if self.mutation == "erase_breaches":
                    self.breaches.clear()
            else:
                return False
        case.closed, case.answer = self.now, deepcopy(answer)
        self.record("case_closed", case=i, answer=deepcopy(answer))
        return True

    def step(self, event="none", g=0, selected=None, answer=None, skip_work=False):
        before = deepcopy(self)
        self.event(event, g)
        self.monitor()
        at_start = deepcopy(self)
        pending = self.pending()
        recommended = pending[0] if pending else None
        chosen = recommended if selected is None else selected
        owner = self.plan[self.phase]
        available = self.available[self.phase]
        served, handled, accepted = None, None, False
        if available and not skip_work and owner >= 0:
            if self.goals[owner].status == "ready":
                served = owner
            elif self.goals[owner].status == "blocked":
                served = next((g for g, goal in enumerate(self.goals) if goal.status == "ready"), None)
        if self.mutation == "global_queue_blocks_work" and pending:
            served = None
        if available and (owner == ADMIN or self.mutation == "free_administration") and answer is not None:
            if chosen in pending:
                handled = recommended if self.mutation == "force_edf" else chosen
        self.now += 1
        if served is not None:
            job = self.current(served)
            job.partial += 1
            self.goals[served].last_work = self.now
            self.record("work", goal=served, job=self.jobs.index(job), result="attempt_recorded")
            if job.partial == job.quota:
                job.status, job.ended = "done", self.now
                self.jobs.append(Job(served, self.goals[served].version, self.now,
                                     self.now + self.period, self.quotas[served]))
        if handled is not None:
            self.record("administration", case=handled, units=1)
            accepted = self.resolve(handled, answer)
            if not accepted:
                self.record("answer_rejected", case=handled)
        self.monitor()
        self.trace.append({"time": self.now, "event": event, "goal": g, "selected": selected,
                           "answer": deepcopy(answer), "skip_work": skip_work, "recommended": recommended,
                           "handled": handled, "accepted": accepted, "served": served})
        try:
            self.check_transition(before, at_start, owner, served, handled, chosen, answer, skip_work)
        except AssertionError as error:
            error.counterexample = self.summary()
            raise

    def check_transition(self, old, start, owner, served, handled, chosen, answer, skip_work):
        assert self.now == old.now + 1, "time_advances"
        assert self.history[:len(old.history)] == old.history, "append_only_history"
        assert self.breaches[:len(old.breaches)] == old.breaches, "append_only_breaches"
        for i, case in enumerate(old.decisions):
            new = self.decisions[i]
            assert (new.goal, new.created) == (case.goal, case.created), "stable_case_identity"
            assert new.causes[:len(case.causes)] == case.causes, "immutable_cause_deadlines"
            if case.closed is not None:
                assert new == case, "closed_case_immutable"
        for target in [None, *range(len(self.goals))]:
            assert sum(c.goal == target and c.closed is None for c in self.decisions) <= 1, "one_open_case"
        for i, case in enumerate(self.decisions):
            if case.closed is not None:
                assert set(case.answer["covers"]) == {c.key for c in case.causes}, "answer_covers_all_causes"
                service = [h for h in self.history if h["kind"] == "administration"
                           and h["case"] == i and h["time"] == case.closed]
                assert len(service) == 1 and service[0]["units"] == 1, "one_slot_resolution"
            else:
                for cause in case.causes:
                    if self.now >= cause.due:
                        assert ("cause", cause.key, cause.due) in self.breaches, "overdue_cause_visible"
        for i, job in enumerate(old.jobs):
            new = self.jobs[i]
            assert (job.goal, job.version, job.created, job.due, job.quota) == (
                new.goal, new.version, new.created, new.due, new.quota), "immutable_job_identity"
            if job.status != "open":
                assert new == job, "closed_job_immutable"
        for i, job in enumerate(self.jobs):
            assert job.partial == sum(h["kind"] == "work" and h.get("job") == i
                                      for h in self.history), "one_unit_one_job"
            assert 0 <= job.partial <= job.quota
            if job.status == "open" and self.now >= job.due:
                assert ("job", i, job.due) in self.breaches, "overdue_job_visible"
        for g, goal in enumerate(self.goals):
            assert sum(j.goal == g and j.status == "open" for j in self.jobs) == (
                1 if goal.status in ACTIVE else 0), "active_goal_accounted"
            if goal.status in ACTIVE:
                assert self.plan.count(g) >= self.quotas[g], "protected_quota"
                assert all(self.plan[k] == g for k, x in enumerate(old.plan) if x == g), "protected_ownership"
            if goal.status == "needs_update":
                assert self.case_for(g) is not None and not goal.action, "visible_update"
            if goal.status == "ready":
                assert goal.action, "ready_requires_action"
            if g < len(old.goals):
                previous = old.goals[g]
                assert goal.criterion_history[:len(previous.criterion_history)] == previous.criterion_history
                new_facts = self.history[len(old.history):]
                if not any(h["kind"] == "progress" and h.get("goal") == g for h in new_facts):
                    assert goal.last_progress == previous.last_progress, "work_is_not_progress"
                if not any(h["kind"] == "block_started" and h.get("goal") == g for h in new_facts):
                    assert goal.blocked_since == previous.blocked_since, "block_start_preserved"
            if goal.status == "achieved":
                assert any(h["kind"] == "success_evidence" and h["goal"] == g
                           and h["version"] == goal.version for h in self.history), "versioned_success"
        if owner >= 0 and start.available[start.phase] and start.goals[owner].status == "ready" and not skip_work:
            assert served == owner, "independent_ready_work_continues"
        if handled is not None:
            assert owner == ADMIN and served is None, "administration_uses_reserved_slot"
            assert handled == chosen, "user_selection_respected"
        else:
            assert not any(c.closed == self.now for c in self.decisions), "no_free_closure"
        if len(self.goals) > len(old.goals):
            assert not old.conflicts(), "admission_requires_resolved_capacity"
        if not all(self.available) or not self.admin_feasible():
            assert self.case_for(None) is not None, "capacity_conflict_visible"

    def summary(self):
        return {"time": self.now, "initial_phase": self.phase_offset,
                "goals": [asdict(g) for g in self.goals], "jobs": [asdict(j) for j in self.jobs],
                "cases": [{**asdict(c), "due": c.due} for c in self.decisions],
                "plan": self.plan, "availability": self.available, "breaches": self.breaches,
                "history": self.history, "trace": self.trace, "review": self.review()}

    def replan(self, candidate):
        if any(g.status != "ready" for g in self.goals):
            return False
        return super().replan(candidate)


def answer_for(m, i, outcome="continue"):
    case = m.decisions[i]
    return {"covers": [c.key for c in case.causes], "outcome": outcome,
            "action": "execute_confirmed_next_step", "late_recovery": True,
            "basis": "new_testable_hypothesis", "stop_condition": "no_effect_at_review",
            "review_in": m.effect_limit, "reason": "explicit_user_choice",
            "evidence": "confirmed_criterion", "version": m.goals[case.goal].version if case.goal is not None else None,
            "confirm_capacity": True}


def advance_to_admin(m):
    for _ in range(m.period):
        if m.plan[m.phase] == ADMIN and m.available[m.phase]:
            return
        m.step()
    raise AssertionError("No available administration slot")


def handle(m, goal, outcome="continue", change=None):
    advance_to_admin(m)
    i = m.case_for(goal)
    assert i is not None
    answer = answer_for(m, i, outcome)
    if change:
        answer.update(change)
    m.step(selected=i, answer=answer)
    return i


def scenario_body(m, name):
    if name in {"merged_recovery", "partial_answer", "pause", "abandon", "achieve", "wrong_version"}:
        m.step("finish_project")
        m.step("block")
        for _ in range(7):
            m.step()
        i = m.case_for(0)
        assert {"project_end", "block_limit", "backlog"} <= {c.reason for c in m.decisions[i].causes}
        original_due = m.jobs[0].due
        if name in {"merged_recovery", "partial_answer"}:
            m.step("unblock")
        if name == "merged_recovery":
            handle(m, 0)
            assert m.decisions[i].closed is not None and m.case_for(0) is None
            for _ in range(m.period):
                m.step()
            assert m.jobs[0].status == "done" and m.jobs[0].ended > original_due
        elif name == "partial_answer":
            handle(m, 0, change={"covers": [m.decisions[i].causes[0].key]})
            assert m.decisions[i].closed is None and m.goals[0].status == "needs_update"
            handle(m, 0)
            assert m.decisions[i].closed is not None
        elif name == "wrong_version":
            handle(m, 0, "achieve", {"version": 0})
            assert m.decisions[i].closed is None and m.goals[0].status == "blocked"
            handle(m, 0, "achieve")
            assert m.goals[0].status == "achieved"
        else:
            handle(m, 0, name)
            assert m.decisions[i].closed is not None and m.case_for(0) is None
            assert m.jobs[0].status == "cancelled"
            assert m.goals[0].status == {"pause": "paused", "abandon": "abandoned", "achieve": "achieved"}[name]
        assert m.jobs[0].due == original_due and ("job", 0, original_due) in m.breaches
    elif name == "later_selection":
        m.step("block")
        for _ in range(8):
            m.step()
        oldest = m.case_for(0)
        due = m.decisions[oldest].due
        for _ in range(4):
            m.step("request_decision", 1)
            later = handle(m, 1)
            assert m.decisions[later].closed is not None
            assert m.decisions[oldest].closed is None and m.decisions[oldest].due == due
            assert oldest in m.review()["overdue_cases"]
        assert any(t["handled"] != t["recommended"] and t["accepted"] for t in m.trace)
    elif name == "earlier_deadline":
        m.step("request_decision")
        i = m.case_for(0)
        first = m.decisions[i].causes[0]
        m.step("earlier_cause")
        assert m.decisions[i].due == 2 and m.decisions[i].causes[0] == first
        for _ in range(7):
            m.step()
        assert ("cause", first.key, first.due) in m.breaches
    elif name == "reminders_and_waiting":
        m.step("request_decision")
        i = m.case_for(0)
        initial_causes = deepcopy(m.decisions[i].causes)
        for k in range(12):
            m.step("reminder" if k % 2 else "wait_for_information")
        m.step("review")
        assert m.decisions[i].closed is None and m.decisions[i].causes == initial_causes
        assert i in m.history[-1].get("overdue_cases", []) or i in m.review()["overdue_cases"]
    elif name == "paid_atomic_service":
        m.step("request_decision")
        advance_to_admin(m)
        i = m.case_for(0)
        m.step(selected=i, answer={"outcome": "later", "covers": [c.key for c in m.decisions[i].causes]})
        assert m.decisions[i].closed is None
        # A prior failed attempt cannot subsidize a later answer outside ADMIN.
        m.step(selected=i, answer=answer_for(m, i))
        assert m.decisions[i].closed is None
        handle(m, 0)
        assert m.decisions[i].closed is not None
    elif name in {"lost_admin_capacity", "lost_admin_recovery"}:
        m.step("request_decision")
        m.step("lose_admin_capacity")
        i = m.case_for(0)
        for _ in range(2 * m.period):
            m.step(selected=i, answer=answer_for(m, i))
        assert m.decisions[i].closed is None and m.case_for(None) is not None
        assert not any(h["kind"] == "administration" for h in m.history)
        if name == "lost_admin_recovery":
            m.step("restore_availability")
            assert m.case_for(None) is not None
            handle(m, 0)
            handle(m, None, "restore")
            assert not m.conflicts()
    elif name == "capacity_and_admission":
        m.step("lose_goal_capacity")
        before = len(m.goals)
        m.step("admit")
        assert len(m.goals) == before
        for _ in range(m.period):
            m.step()
        handle(m, 0, "pause")
        # Explicit global capacity response remains necessary after local relief.
        m.step("admit")
        assert len(m.goals) == before
        handle(m, None, "restore")
        assert not m.conflicts()
        m.step("admit")
        assert len(m.goals) == before + 1
        for _ in range(2 * m.period):
            m.step()
        assert not any(k == "job" and m.jobs[i].goal == before for k, i, _ in m.breaches)
    elif name == "strategy":
        for _ in range(5):
            m.step()
        i = m.case_for(0)
        handle(m, 0, change={"basis": ""})
        assert m.decisions[i].closed is None
        handle(m, 0)
        assert m.decisions[i].closed is not None and m.goals[0].last_progress is None
        assert any(h["kind"] == "bounded_trial" and h["goal"] == 0 for h in m.history)
        for _ in range(m.effect_limit + 1):
            m.step()
        assert m.case_for(0) is not None and m.case_for(0) != i
    elif name == "positive_admission":
        old_plan = m.plan[:]
        m.step("admit")
        assert len(m.goals) == 4
        assert all(m.plan[k] == x for k, x in enumerate(old_plan) if x != FREE)
        for _ in range(2 * m.period):
            m.step()
        assert not m.breaches
    else:
        raise ValueError(name)
    if name != "strategy":
        assert not any(k == "job" and m.jobs[i].goal == 2 for k, i, _ in m.breaches), "unaffected_goal_meets_deadlines"
    return m


def run_scenario(name, phase=0, quotas=(1, 1, 1), mutation="none"):
    m = Model(phase, quotas, effect_limit=4 if name == "strategy" else 100,
              spare=1 if name in {"positive_admission", "capacity_and_admission"} else 0,
              mutation=mutation)
    try:
        return scenario_body(m, name)
    except AssertionError as error:
        if not hasattr(error, "counterexample"):
            error.counterexample = m.summary()
        raise


SCENARIOS = ("merged_recovery", "partial_answer", "pause", "abandon", "achieve", "wrong_version",
             "later_selection", "earlier_deadline", "reminders_and_waiting", "paid_atomic_service",
             "lost_admin_capacity", "lost_admin_recovery", "capacity_and_admission", "strategy", "positive_admission")


def event_prefixes(depth=3):
    leaves = transitions = 0
    coverage = set()
    for phase in range(5):
        frontier = [Model(phase)]
        for _ in range(depth):
            following = []
            for m in frontier:
                choices = [("none", 0), ("lose_goal_capacity", 0), ("lose_admin_capacity", 0)]
                for g in (0, 1):
                    if m.goals[g].status == "ready" and m.goals[g].projects:
                        choices.append(("finish_project", g))
                    if m.goals[g].status in {"ready", "needs_update"}:
                        choices.append(("block", g))
                    if m.goals[g].status == "blocked":
                        choices.append(("unblock", g))
                    if m.case_for(g) is not None:
                        choices.append(("reminder", g))
                for event, g in choices:
                    nxt = deepcopy(m)
                    nxt.step(event, g)
                    following.append(nxt)
                    coverage.add(event)
                    transitions += 1
            frontier = following
        for m in frontier:
            for _ in range(12):
                m.step()
                transitions += 1
            assert not any(k == "job" and m.jobs[i].goal == 2 for k, i, _ in m.breaches)
            leaves += 1
    return {"kind": "all_enabled_three_event_prefixes_then_twelve_no_answer_slots",
            "result": "pass", "leaves": leaves, "transitions": transitions,
            "initial_phases": 5, "event_coverage": sorted(coverage)}


def decision_tree(horizon=11):
    """Every available case and all four goal answers at each ADMIN slot.

    One fixed two-event setup per phase; no new external events during the tree.
    Waiting and incomplete answers are also branches. No fairness is imposed.
    """
    nodes = leaves = non_head = 0
    for phase in range(5):
        seed = Model(phase)
        seed.step("finish_project", 0)
        seed.step("request_decision", 1)
        frontier = [seed]
        for _ in range(horizon):
            following = []
            for m in frontier:
                choices = [(None, None)]
                if m.plan[m.phase] == ADMIN and m.available[m.phase]:
                    for i in m.pending():
                        outcomes = ("restore",) if m.decisions[i].goal is None else ("continue", "pause", "abandon", "achieve")
                        choices += [(i, answer_for(m, i, outcome)) for outcome in outcomes]
                        choices.append((i, {"outcome": "continue", "covers": []}))
                for selected, answer in choices:
                    nxt = deepcopy(m)
                    nxt.step(selected=selected, answer=answer)
                    nodes += 1
                    non_head += bool(nxt.trace[-1]["accepted"] and selected != nxt.trace[-1]["recommended"])
                    assert not any(k == "job" and nxt.jobs[i].goal == 2 for k, i, _ in nxt.breaches)
                    following.append(nxt)
            frontier = following
        leaves += len(frontier)
    assert non_head
    return {"kind": "all_declared_answer_choices_after_fixed_setup", "result": "pass",
            "horizon_after_two_setup_slots": horizon, "initial_phases": 5,
            "transitions": nodes, "leaves": leaves, "accepted_non_head_choices": non_head}


def planner_checks():
    steps = accepted = rejected = 0
    partial = exact = False
    for quotas in ((1, 1, 1), (2, 1, 1)):
        for phase in range(sum(quotas) + 2):
            m = Model(phase, quotas)
            for _ in range(3 * m.period):
                permitted = []
                for plan in plans_for(quotas):
                    probe = deepcopy(m)
                    before = probe.summary()
                    if probe.replan(plan):
                        accepted += 1
                        permitted.append(plan)
                    else:
                        rejected += 1
                        assert probe.summary() == before
                m.replan(permitted[(m.now + phase) % len(permitted)])
                m.step()
                steps += 1
                assert not m.breaches
                partial |= any(0 < j.partial < j.quota for j in m.jobs)
                exact |= any(j.status == "done" and j.ended == j.due for j in m.jobs)
            m = Model(phase, quotas)
            for _ in range(m.period):
                m.step(skip_work=True)
            assert len([b for b in m.breaches if b[0] == "job"]) == 3
            for _ in range(2 * m.period):
                m.step()
            assert all(j.status == "done" and j.ended > j.due for j in m.jobs[:3])
    # Completion at a case deadline is timely. Reopening gets a fresh case ID.
    m = Model(phase=3)
    m.step("request_decision")
    while m.now < 5:
        m.step()
    i = m.case_for(0)
    m.step(selected=i, answer=answer_for(m, i))
    assert m.decisions[i].closed == m.decisions[i].due == 6
    assert not any(b[0] == "cause" for b in m.breaches)
    m.step("request_decision")
    assert m.case_for(0) != i
    assert partial and exact and rejected
    return {"result": "pass", "ready_steps": steps, "accepted_proposals": accepted,
            "rejected_proposals": rejected, "skip_work_recovery_runs": 11,
            "partial_quota": partial, "work_at_due": exact, "case_at_due": True,
            "new_case_after_closure": True}


def boundary_checks():
    # A new cause arriving at the start of service invalidates a stale answer.
    m = Model(phase=2)
    m.step("request_decision")
    i = m.case_for(0)
    stale = answer_for(m, i, "pause")
    m.step("earlier_cause", selected=i, answer=stale)
    assert m.decisions[i].closed is None and m.goals[0].status == "ready"
    assert len(m.decisions[i].causes) == 2 and not m.trace[-1]["accepted"]
    # A cause generated after a completed answer belongs to a fresh case.
    m = Model(phase=3, effect_limit=1)
    m.step("request_decision", selected=0, answer={
        "outcome": "continue", "covers": ["request:0:0"], "action": "next_step"})
    assert m.decisions[0].closed == 1 and m.case_for(0) != 0
    assert any(c.reason == "strategy" for c in m.decisions[m.case_for(0)].causes)
    # Evidence of progress is separate from both work and an open decision.
    m = Model()
    m.step("request_decision")
    m.step("progress")
    assert m.goals[0].last_progress == 1 and m.case_for(0) is not None
    # Without an available ADMIN slot, even a global repair answer cannot run.
    m = Model()
    m.step("lose_admin_capacity")
    i = m.case_for(None)
    m.step(selected=i, answer=answer_for(m, i, "restore"))
    assert m.decisions[i].closed is None and not all(m.available)
    return {"result": "pass", "stale_answer_rejected": True,
            "end_boundary_cause_reopens": True, "progress_separate_from_decision": True,
            "capacity_response_needs_admin": True}


def main():
    if not __debug__:
        raise SystemExit("Verification requires assertions; do not use Python -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="results-v0-6.json")
    args = parser.parse_args()
    scenarios = []
    for quotas in ((1, 1, 1), (2, 1, 1)):
        for name in SCENARIOS:
            period = sum(quotas) + 2 + (name in {"positive_admission", "capacity_and_admission"})
            for phase in range(period):
                m = run_scenario(name, phase, quotas)
                scenarios.append({"name": name, "initial_quotas": quotas, **m.summary()})
    print("SCENARIOS", len(scenarios), "passed", flush=True)
    planner = planner_checks()
    boundaries = boundary_checks()
    print("PLANNER passed", flush=True)
    prefixes = event_prefixes()
    print("EVENT PREFIXES", prefixes["leaves"], "passed", flush=True)
    decisions = decision_tree()
    print("DECISION TREE", decisions["leaves"], "passed", flush=True)
    mutants = []
    for mutation, scenario in [("split_cases", "merged_recovery"),
                               ("merge_resets_deadlines", "merged_recovery"),
                               ("reminder_resets_deadlines", "reminders_and_waiting"),
                               ("close_partial_case", "partial_answer"),
                               ("force_edf", "later_selection"),
                               ("free_administration", "paid_atomic_service"),
                               ("global_queue_blocks_work", "later_selection"),
                               ("erase_breaches", "pause"),
                               ("wrong_version_success", "wrong_version"),
                               ("admit_during_conflict", "capacity_and_admission")]:
        try:
            run_scenario(scenario, mutation=mutation)
        except AssertionError as error:
            mutants.append({"mutation": mutation, "scenario": scenario, "phase": 0,
                            "initial_quotas": [1, 1, 1], "detected": True,
                            "assertion": str(error), "counterexample": error.counterexample})
        else:
            raise AssertionError(f"Undetected mutation: {mutation}")
    result = {"schema_version": 3, "engine": "custom Python bounded verification; not TLC",
              "policy": "U1-U7 accepted 2026-09-15", "scenario_count": len(scenarios),
              "scenarios": scenarios, "planner": planner, "event_prefixes": prefixes,
              "boundaries": boundaries,
              "decision_tree": decisions, "mutations": mutants,
              "source_sha256": {name: hashlib.sha256(Path(name).read_bytes()).hexdigest()
                                for name in ("check_model.py", "check_integrated_model.py", "check_model_v0_6.py")},
              "limitations": ["No complete combined graph or unbounded liveness proof.",
                              "Event prefixes and decision choices are separate bounded experiments.",
                              "Cases use symbolic answers and evidence; external truth is not verified.",
                              "Five/six-slot core and six/seven-slot admission cases; no production 336-slot proof.",
                              "One-slot failed-attempt charging and atomic event ordering are trial assumptions.",
                              "No full resume/scope-change lifecycle, persistence, late facts or independent checker."]}
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    print("MUTATIONS", len(mutants), "detected; RESULTS", args.output)


if __name__ == "__main__":
    main()
