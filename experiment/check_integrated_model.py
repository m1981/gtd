#!/usr/bin/env python3
"""Concrete-time GTD verification model; bounded exploration, not a product.

All transitions share the same ledger, recurring plan, clock and decision queue.
Run without dependencies: python3 check_integrated_model.py --output results-v0-5.json
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import asdict, dataclass, field
import hashlib
import json
from pathlib import Path

from check_model import ADMIN, BUFFER, FREE, State, plans_for, preserves_deadlines

ACTIVE = {"ready", "needs_update", "blocked"}


@dataclass
class Goal:
    status: str = "ready"
    version: int = 1
    projects: int = 1
    action: bool = True
    last_work: int | None = None
    last_progress: int | None = None
    blocked_since: int | None = None
    block_until: int | None = None
    strategy_due: int = 100
    criterion_history: list[int] = field(default_factory=lambda: [1])


@dataclass
class Job:
    goal: int
    version: int
    created: int
    due: int
    quota: int
    partial: int = 0
    status: str = "open"
    ended: int | None = None


@dataclass
class Decision:
    key: str
    reason: str
    goal: int | None
    created: int
    due: int
    cost: int
    spent: int = 0
    closed: int | None = None
    outcome: str | None = None


class Model:
    """One slot executes either goal work or one unit of administration.

    The environment supplies events and consent. No fairness of consent is
    assumed. Goal work follows the available protected plan unless skipped.
    Detection and fact capture are abstracted as automatic, zero-duration work.
    """

    def __init__(self, phase=0, quotas=(1, 1, 1), cost=1, effect_limit=100,
                 mutation="none"):
        self.plan = [g for g, q in enumerate(quotas) for _ in range(q)] + [ADMIN, BUFFER]
        self.period = len(self.plan)
        self.phase_offset = phase
        self.now = 0
        self.quotas = quotas
        self.cost = cost
        self.effect_limit = effect_limit
        self.response_limit = 6
        self.block_limit = 3
        self.goals = [Goal(strategy_due=effect_limit) for _ in quotas]
        self.jobs = [Job(g, 1, 0, self.period, q) for g, q in enumerate(quotas)]
        self.decisions: list[Decision] = []
        self.breaches: list[tuple[str, int, int]] = []
        self.history: list[dict] = []
        self.available = [True] * self.period
        self.mutation = mutation
        self.trace: list[dict] = []

    @property
    def phase(self):
        return (self.phase_offset + self.now) % self.period

    def record(self, kind, **data):
        self.history.append({"time": self.now, "kind": kind, **data})

    def current(self, g):
        return next(j for j in reversed(self.jobs) if j.goal == g and j.status == "open")

    def open_decision(self, key, reason, g=None, cost=None):
        if not any(d.key == key for d in self.decisions):
            self.decisions.append(Decision(key, reason, g, self.now,
                                           self.now + self.response_limit,
                                           self.cost if cost is None else cost))
            self.record("decision_created", key=key)

    def pending(self):
        return sorted((i for i, d in enumerate(self.decisions) if d.closed is None),
                      key=lambda i: (self.decisions[i].due, self.decisions[i].created, i))

    def needs_update(self, g, reason):
        goal = self.goals[g]
        goal.status, goal.action = "needs_update", False
        self.open_decision(f"update:{g}:{len(self.history)}", reason, g)

    def admin_feasible(self):
        """EDF prefix demand, including the cost of a capacity incident itself."""
        demand = 0
        for i in self.pending():
            d = self.decisions[i]
            demand += d.cost - d.spent
            slots = sum(self.available[(self.phase + k) % self.period]
                        and self.plan[(self.phase + k) % self.period] == ADMIN
                        for k in range(max(0, d.due - self.now)))
            if demand > slots:
                return False
        return True

    def conflicts(self):
        return (not all(self.available) or not self.admin_feasible()
                or any(d.closed is None and d.reason == "capacity" for d in self.decisions))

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
            if not any(d.reason == "capacity" and d.closed is None for d in self.decisions):
                self.open_decision(f"capacity:{len(self.decisions)}", "capacity", cost=1)
        for i, d in enumerate(self.decisions):
            if d.closed is None and self.now >= d.due:
                breach = ("decision", i, d.due)
                if breach not in self.breaches:
                    self.breaches.append(breach)

    def event(self, name, g=0):
        goal = self.goals[g]
        if name == "none":
            return
        if name == "finish_project" and goal.status == "ready" and goal.projects:
            goal.projects -= 1
            self.record("project_result", goal=g, result="project_finished_without_goal_evidence")
            self.needs_update(g, "project_end")
            if self.mutation == "project_implies_success":
                goal.status = "achieved"
        elif name == "block" and goal.status in {"ready", "needs_update"}:
            goal.status, goal.action = "blocked", False
            goal.blocked_since = self.now
            goal.block_until = self.now + self.block_limit
            self.record("block_started", goal=g, exit_condition="dependency_available")
        elif name == "unblock" and goal.status == "blocked":
            self.needs_update(g, "unblocked")
            goal.block_until = None
            if self.mutation == "unblock_skips_update":
                goal.status, goal.action = "ready", True
            if self.mutation == "unblock_resets_deadline":
                self.current(g).due = self.now + self.period
        elif name == "remind" and goal.status == "blocked":
            # Notification is automatic; a human response belongs in the queue.
            self.record("reminder", goal=g)
        elif name == "lose_goal_capacity":
            self.available[self.plan.index(g)] = False
        elif name == "lose_admin_capacity":
            self.available[self.plan.index(ADMIN)] = False
        elif name == "progress" and goal.status in ACTIVE:
            goal.last_progress = self.now
            goal.strategy_due = self.now + self.effect_limit
            self.record("progress", goal=g, version=goal.version, evidence="observation")
        else:
            raise ValueError(f"Disabled event: {name}, goal {g}")
        self.record(name, goal=g)

    def close(self, d, outcome):
        d.closed, d.outcome = self.now, outcome
        self.record("decision_closed", key=d.key, outcome=outcome)

    def resolve(self, d, outcome):
        """Called only after paid service; each answer carries explicit consent."""
        if d.goal is None:
            if outcome != "restore":
                return False
            self.available = [True] * self.period
            # Explicitly allocate the buffer to administration. No goal slot is taken.
            self.plan = [ADMIN if x == BUFFER else x for x in self.plan]
            self.record("capacity_response", basis="user_confirmed_availability_and_buffer_use")
            if not self.admin_feasible():
                return False
        else:
            g, goal = d.goal, self.goals[d.goal]
            if outcome in {"pause", "scope", "achieve"}:
                if outcome == "achieve":
                    self.record("success_evidence", goal=g, version=goal.version,
                                evidence="criterion_confirmed_by_user")
                for job in self.jobs:
                    if job.goal == g and job.status == "open":
                        job.status, job.ended = "cancelled", self.now
                if outcome == "scope":
                    goal.version += 1
                    goal.criterion_history.append(goal.version)
                    self.jobs.append(Job(g, goal.version, self.now,
                                         self.now + self.period, self.quotas[g]))
                    self.needs_update(g, "scope_changed")
                else:
                    goal.status = "paused" if outcome == "pause" else "achieved"
                    goal.action = False
                    self.plan = [FREE if x == g else x for x in self.plan]
                    self.record("return_condition", goal=g, condition="explicit_review")
                if self.mutation == "pause_erases_history":
                    self.breaches.clear()
            elif outcome in {"continue", "recover_late"}:
                if goal.status not in ACTIVE or goal.status == "blocked":
                    return False
                if any(self.plan[k] == g and not self.available[k]
                       for k in range(self.period)):
                    return False
                job = self.current(g)
                remaining = sum(self.plan[(self.phase + k) % self.period] == g
                                for k in range(max(0, job.due - self.now)))
                if remaining < job.quota - job.partial:
                    if outcome != "recover_late" or job.due > self.now:
                        return False
                    self.record("late_recovery_authorized", goal=g, due=job.due,
                                basis="explicit_user_choice_to_finish_existing_backlog")
                goal.status, goal.action = "ready", True
                self.record("next_action", goal=g, action="execute_confirmed_next_step")
                if d.reason == "strategy":
                    goal.strategy_due = self.now + self.effect_limit
                    self.record("bounded_trial", goal=g, basis="new_testable_hypothesis",
                                stop_condition="no_effect_at_trial_end", until=goal.strategy_due)
                # An explicit late-recovery answer keeps the old job and its due date.
            elif outcome == "renew_block" and goal.status == "blocked":
                goal.block_until = self.now + self.block_limit
                self.record("bounded_block_trial", goal=g, basis="confirmed_external_eta",
                            until=goal.block_until)
            else:
                return False
        self.close(d, outcome)
        return True

    def replan(self, candidate):
        if len(candidate) != self.period or self.conflicts():
            return False
        if any(x not in {ADMIN, BUFFER, FREE, *range(len(self.goals))} for x in candidate):
            return False
        for k, owner in enumerate(self.plan):
            if owner in {ADMIN, BUFFER} and candidate[k] != owner:
                return False
        if any(candidate.count(g) < q for g, q in enumerate(self.quotas)):
            return False
        jobs = [self.current(g) for g in range(len(self.goals))]
        if any(g.status != "ready" for g in self.goals) or any(j.due <= self.now for j in jobs):
            return False
        state = State(tuple(self.plan), self.phase,
                      tuple(self.period - (j.due - self.now) for j in jobs),
                      tuple(j.partial for j in jobs))
        if not preserves_deadlines(state, tuple(candidate), self.quotas):
            return False
        self.plan = list(candidate)
        self.record("replan", plan=self.plan[:])
        return True

    def step(self, event="none", g=0, consent="none", skip_work=False):
        before = deepcopy(self)
        self.event(event, g)
        self.monitor()
        owner = self.plan[self.phase]
        served, decision = None, None
        expected_head = self.pending()[0] if self.pending() else None
        if self.available[self.phase]:
            if owner >= 0 and self.goals[owner].status == "ready" and not skip_work:
                served = owner
            elif owner >= 0 and self.goals[owner].status == "blocked" and not skip_work:
                served = next((i for i, goal in enumerate(self.goals)
                               if goal.status == "ready"), None)
            if ((owner == ADMIN or self.mutation == "free_administration")
                    and consent != "none" and self.pending()):
                decision = self.pending()[-1] if self.mutation == "reverse_edf" else self.pending()[0]
                self.decisions[decision].spent = min(self.decisions[decision].cost,
                                                    self.decisions[decision].spent + 1)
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
        if decision is not None:
            d = self.decisions[decision]
            self.record("administration", decision=decision)
            if d.spent == d.cost:
                self.resolve(d, consent)
        self.monitor()
        if self.mutation == "overdue_closes_decision":
            for d in self.decisions:
                if d.closed is None and self.now >= d.due:
                    self.close(d, "timeout")
        self.trace.append({"event": event, "goal": g, "consent": consent,
                           "skip_work": skip_work, "time": self.now,
                           "served": served, "decision": decision,
                           "statuses": [x.status for x in self.goals]})
        try:
            self.check(before, owner, served, decision, expected_head, event, g)
        except AssertionError as error:
            error.counterexample = self.summary()
            raise

    def check(self, old, owner, served, decision, expected_head, event, g):
        """Assertions audit transitions and independent ledger consistency."""
        assert self.now == old.now + 1, "time_must_advance"
        assert self.history[:len(old.history)] == old.history, "append_only_facts"
        assert self.breaches[:len(old.breaches)] == old.breaches, "append_only_breaches"
        for i, job in enumerate(old.jobs):
            new = self.jobs[i]
            assert (job.goal, job.version, job.created, job.due, job.quota) == (
                new.goal, new.version, new.created, new.due, new.quota), "immutable_job_identity"
            assert new.partial >= job.partial, "work_not_erased"
            if job.status != "open":
                assert new == job, "closed_job_immutable"
        for i, d in enumerate(old.decisions):
            new = self.decisions[i]
            assert (d.key, d.reason, d.goal, d.created, d.due, d.cost) == (
                new.key, new.reason, new.goal, new.created, new.due, new.cost), "decision_identity_preserved"
            if d.closed is not None:
                assert new == d, "closed_decision_immutable"
        for i, job in enumerate(self.jobs):
            work = sum(h["kind"] == "work" and h.get("job") == i for h in self.history)
            assert work == job.partial <= job.quota, "one_unit_one_job"
            if job.status == "open" and self.now >= job.due:
                assert ("job", i, job.due) in self.breaches, "miss_recorded"
        for i, goal in enumerate(self.goals):
            assert goal.criterion_history[:len(old.goals[i].criterion_history)] == old.goals[i].criterion_history
            opened = [j for j in self.jobs if j.goal == i and j.status == "open"]
            assert len(opened) == (1 if goal.status in ACTIVE else 0), "active_goal_accounted"
            if goal.status == "ready":
                assert goal.action, "ready_requires_action"
            if goal.status == "needs_update":
                assert any(d.goal == i and d.closed is None for d in self.decisions), "visible_update"
            if goal.status == "achieved":
                assert any(h["kind"] == "success_evidence" and h["goal"] == i
                           and h["version"] == goal.version for h in self.history), "versioned_success"
            if goal.status in ACTIVE:
                assert self.plan.count(i) >= self.quotas[i], "protected_reservations"
                assert all(self.plan[k] == i for k, owner in enumerate(old.plan)
                           if owner == i), "existing_slot_ownership"
            if event != "progress" or g != i:
                assert goal.last_progress == old.goals[i].last_progress, "work_is_not_progress"
            if event != "block" or g != i:
                assert goal.blocked_since == old.goals[i].blocked_since, "block_history_preserved"
            if goal.status == "blocked" and self.now >= goal.block_until:
                assert any(d.key == f"block:{i}:{goal.block_until}" for d in self.decisions), "block_escalation"
        if event == "unblock" and decision is None:
            assert self.goals[g].status == "needs_update", "unblock_requires_update"
        if event == "finish_project" and decision is None:
            assert self.goals[g].status == "needs_update", "project_is_not_goal"
        if decision is not None:
            assert owner == ADMIN and served is None, "administration_has_cost"
            assert decision == expected_head, "earliest_deadline_first"
        for i, d in enumerate(self.decisions):
            assert 0 <= d.spent <= d.cost, "bounded_service"
            if d.closed is not None:
                assert d.spent == d.cost and d.outcome != "timeout", "decision_requires_paid_answer"
            elif self.now >= d.due:
                assert ("decision", i, d.due) in self.breaches, "overdue_decision_visible"
        if not all(self.available) or not self.admin_feasible():
            assert any(d.reason == "capacity" and d.closed is None for d in self.decisions), "capacity_escalation"

    def summary(self):
        return {"phase_offset": self.phase_offset, "time": self.now,
                "goals": [asdict(g) for g in self.goals],
                "jobs": [asdict(j) for j in self.jobs],
                "decisions": [asdict(d) for d in self.decisions],
                "breaches": self.breaches, "plan": self.plan,
                "availability": self.available, "history": self.history, "trace": self.trace}


def enabled(model):
    events = [("none", 0), ("lose_goal_capacity", 0), ("lose_admin_capacity", 0)]
    for g in (0, 1):
        goal = model.goals[g]
        if goal.status == "ready" and goal.projects:
            events.append(("finish_project", g))
        if goal.status in {"ready", "needs_update"}:
            events.append(("block", g))
        if goal.status == "blocked":
            events += [("unblock", g), ("remind", g)]
    return events


def bounded_prefixes(depth=3):
    """Enumerate every enabled event prefix, then deterministic no-consent tails.

    This is intentionally NOT an exhaustive graph or an unbounded liveness test.
    Histories are retained; no quotient silently drops deadlines or evidence.
    """
    runs, transitions = 0, 0
    coverage = set()
    for phase in range(5):
        frontier = [Model(phase=phase)]
        for _ in range(depth):
            following = []
            for state in frontier:
                for event, g in enabled(state):
                    nxt = deepcopy(state)
                    nxt.step(event, g)
                    coverage.add(event)
                    transitions += 1
                    following.append(nxt)
            frontier = following
        for state in frontier:
            for _ in range(12):
                state.step()
                transitions += 1
            assert not any(kind == "job" and state.jobs[i].goal == 2
                           for kind, i, _ in state.breaches), "unaffected_goal_deadline"
            runs += 1
    return {"result": "pass", "kind": "exhaustive_enabled_event_prefixes_with_fixed_tails",
            "prefix_depth": depth, "tail_slots": 12, "initial_phases": 5,
            "leaf_runs": runs, "executed_transitions": transitions,
            "event_coverage": sorted(coverage),
            "environment": "Goals 0/1 receive events; only goal 0 loses work capacity; no consent; goal 2 follows plan."}


def run_case(name, phase=0, mutation="none"):
    m = Model(phase=phase, cost=2 if name == "queue_cost" else 1,
              effect_limit=4 if name == "strategy" else 100, mutation=mutation)
    if name == "last_project":
        m.step("finish_project")
        assert m.goals[0].projects == 0 and m.goals[0].status == "needs_update"
        for _ in range(12):
            m.step(consent="recover_late")
        assert m.goals[0].status == "ready"
    elif name in {"unblock_backlog", "pause_history", "queue_cost", "overdue", "edf"}:
        m.step("block")
        for _ in range(7):
            m.step("remind")
        old_job = next(i for i, j in enumerate(m.jobs) if j.goal == 0)
        assert ("job", old_job, m.jobs[old_job].due) in m.breaches
        if name == "unblock_backlog":
            m.step("unblock")
            for _ in range(15):
                m.step(consent="recover_late")
            assert m.jobs[old_job].status == "done" and m.jobs[old_job].ended > m.jobs[old_job].due
        else:
            for _ in range(15):
                m.step(consent="pause" if name == "pause_history" else
                       "renew_block" if name in {"queue_cost", "edf"} else "none")
            if name == "pause_history":
                assert m.jobs[old_job].status == "cancelled"
            if name == "queue_cost":
                assert any(d.spent > 0 for d in m.decisions)
            assert any(d.reason == "capacity" for d in m.decisions)
    elif name == "capacity":
        m.step("lose_goal_capacity")
        for _ in range(10):
            m.step()
        assert m.conflicts()
        assert any(k == "job" and m.jobs[i].goal == 0 for k, i, _ in m.breaches)
        for _ in range(15):
            m.step(consent="restore")
        assert all(m.available)
    elif name == "strategy":
        for _ in range(5):
            m.step()
        assert any(d.reason == "strategy" for d in m.decisions)
        assert all(g.last_progress is None for g in m.goals)
        for _ in range(15):
            m.step(consent="recover_late")
        assert any(h["kind"] == "bounded_trial" for h in m.history)
    elif name == "scope_success":
        m.step("finish_project")
        while not any(d.closed is not None for d in m.decisions):
            m.step(consent="scope")
        assert m.goals[0].version == 2
        for _ in range(12):
            m.step(consent="achieve")
        assert m.goals[0].status == "achieved"
        assert all(j.status != "done" for j in m.jobs if j.goal == 0 and j.version == 1)
    elif name == "free_admin":
        m.step("finish_project", consent="continue")
        for _ in range(10):
            m.step(consent="continue")
    else:
        raise ValueError(name)
    if name != "strategy":
        assert not any(k == "job" and m.jobs[i].goal == 2 for k, i, _ in m.breaches)
    return m


def scheduler_integration_checks():
    accepted, rejected, steps, misses = 0, 0, 0, 0
    partial_seen = exact_seen = False
    for quotas in ((1, 1, 1), (2, 1, 1)):
        candidates = plans_for(quotas)
        for phase in range(len(candidates[0])):
            m = Model(phase=phase, quotas=quotas)
            for _ in range(3 * m.period):
                # Probe every proposal at each visited state, without assuming
                # that a rejected proposal pauses time or excuses a deadline.
                permitted = []
                for candidate in candidates:
                    probe = deepcopy(m)
                    before = probe.summary()
                    if probe.replan(candidate):
                        accepted += 1
                        permitted.append(candidate)
                        for k, owner in enumerate(m.plan):
                            if owner in {ADMIN, BUFFER}:
                                assert probe.plan[k] == owner
                    else:
                        rejected += 1
                        assert probe.summary() == before
                if permitted:
                    m.replan(permitted[(m.now + phase) % len(permitted)])
                m.step()
                steps += 1
                assert not m.breaches, "ready_goals_meet_deadlines"
                partial_seen |= any(0 < j.partial < j.quota for j in m.jobs)
                exact_seen |= any(j.status == "done" and j.ended == j.due for j in m.jobs)
            disturbed = Model(phase=phase, quotas=quotas)
            for _ in range(disturbed.period):
                disturbed.step(skip_work=True)
            assert len([b for b in disturbed.breaches if b[0] == "job"]) == 3
            for _ in range(2 * disturbed.period):
                disturbed.step()
            assert all(j.status == "done" and j.ended > j.due for j in disturbed.jobs[:3])
            misses += 1
    assert partial_seen and exact_seen and accepted and rejected
    # One administrative unit finishing precisely at R is timely.
    boundary = Model(phase=3)
    boundary.step("finish_project")
    while boundary.now < 5:
        boundary.step()
    boundary.step(consent="recover_late")
    assert boundary.decisions[0].closed == boundary.decisions[0].due == 6
    assert ("decision", 0, 6) not in boundary.breaches
    return {"result": "pass", "ready_steps": steps, "accepted_proposals": accepted,
            "rejected_proposals": rejected, "skip_and_late_recovery_runs": misses,
            "partial_work_reached": partial_seen, "work_exactly_at_due_reached": exact_seen,
            "decision_exactly_at_due_reached": True,
            "kind": "deterministic_scenarios_and_all_proposals_at_visited_states"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="results-v0-5.json")
    args = parser.parse_args()
    baseline = json.loads(Path("results.json").read_text())
    reproduced = json.loads(Path("results-reproduced.json").read_text())
    assert baseline == reproduced, "Reproduce and compare baseline before extending it."
    cases = ["last_project", "unblock_backlog", "pause_history", "queue_cost", "overdue",
             "edf", "capacity", "strategy", "scope_success", "free_admin"]
    scenarios = []
    for name in cases:
        for phase in range(5):
            m = run_case(name, phase)
            scenarios.append({"name": name, **m.summary()})
    print("SCENARIOS", len(scenarios), "passed", flush=True)
    scheduler_checks = scheduler_integration_checks()
    exploration = bounded_prefixes()
    print("PREFIX EXPLORATION", exploration["leaf_runs"], "passed", flush=True)
    mutants = []
    for mutation, case in [("project_implies_success", "last_project"),
                           ("unblock_skips_update", "unblock_backlog"),
                           ("unblock_resets_deadline", "unblock_backlog"),
                           ("pause_erases_history", "pause_history"),
                           ("free_administration", "free_admin"),
                           ("reverse_edf", "edf"),
                           ("overdue_closes_decision", "overdue")]:
        try:
            run_case(case, mutation=mutation)
        except AssertionError as error:
            # The same deterministic case and phase are executable reproduction inputs.
            mutants.append({"mutation": mutation, "case": case, "phase": 0,
                            "detected": True, "assertion": str(error),
                            "counterexample": getattr(error, "counterexample", None)})
        else:
            raise AssertionError(f"Undetected mutation: {mutation}")
    output = {"schema_version": 2, "engine": "custom Python concrete-time model; not TLC",
              "baseline_equal": True,
              "baseline_sha256": hashlib.sha256(Path("results.json").read_bytes()).hexdigest(),
              "bounded_exploration": exploration, "scenario_count": len(scenarios),
              "scheduler_integration": scheduler_checks,
              "scenarios": scenarios, "mutations": mutants,
              "limitations": ["No exhaustive combined reachable-state graph or unbounded liveness proof.",
                              "Prefix inputs have no consent and no plan changes; tails are fixed.",
                              "Three goals; only abstract five/six-slot cycles; not production 336 slots.",
                              "Human claims are symbolic evidence, not verification of external truth.",
                              "No persistence, late corrections, admission/resumption lifecycle or DST.",
                              "TLC unavailable: java -version reports no Java Runtime."]}
    Path(args.output).write_text(json.dumps(output, indent=2) + "\n")
    print("MUTATIONS", len(mutants), "detected; RESULTS", args.output)


if __name__ == "__main__":
    main()
