#!/usr/bin/env python3
"""Finite-state scheduler exploration and bounded disturbance scenarios.

Standard library only. This is an executable verification model, not app code
and not TLC. Run: python3 check_model.py --output results.json
"""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
from itertools import permutations
import json
from pathlib import Path

ADMIN, BUFFER, FREE = -2, -1, -3


@dataclass(frozen=True)
class State:
    plan: tuple[int, ...]
    phase: int
    ages: tuple[int, ...]
    partial: tuple[int, ...]


def plans_for(quotas: tuple[int, ...], spare: int = 0):
    pool = tuple(g for g, q in enumerate(quotas) for _ in range(q))
    pool += (FREE,) * spare
    return tuple(sorted(p + (ADMIN, BUFFER) for p in set(permutations(pool))))


def preserves_deadlines(state: State, plan: tuple[int, ...], quotas,
                        mutation: str = "none") -> bool:
    """Admission guard for an already structurally valid recurring plan.

    For each currently open quota, count actual protected reservations before
    its unchanged deadline. No urgent/opportunistic work is assumed here.
    Structural candidates separately have >=Q reservations per recurring T.
    """
    period = len(plan)
    for g, quota in enumerate(quotas):
        age = state.ages[g]
        if mutation == "weekly_totals_only":
            age = 0
        if mutation == "partial_work_resets_clock" and state.partial[g]:
            age = 0
        remaining = period - age
        offered = sum(plan[(state.phase + k) % period] == g
                      for k in range(max(0, remaining)))
        if offered < quota - state.partial[g]:
            return False
    return True


def tick(state: State, plan, urgent: int, quotas, mutation="none"):
    owner = plan[state.phase]
    served = owner if owner >= 0 else -1
    if owner in (FREE, BUFFER) and urgent >= 0:
        served = urgent
    if mutation == "urgent_steals_reservation" and owner >= 0 and urgent >= 0:
        served = urgent
    ages = [x + 1 for x in state.ages]
    partial = list(state.partial)
    completed = -1
    if served >= 0:
        partial[served] += 1
        if partial[served] == quotas[served]:
            partial[served] = 0
            ages[served] = 0
            completed = served
    result = State(plan, (state.phase + 1) % len(plan), tuple(ages), tuple(partial))
    event = {"slot_phase": state.phase, "plan": list(plan),
             "urgent": urgent, "reserved_owner": owner, "served": served,
             "quota_completed": completed, "ages_after": ages,
             "partial_after": partial}
    return result, event


def counterexample(parents, before, event, after):
    events = [event]
    cursor = before
    while parents[cursor] is not None:
        previous, previous_event = parents[cursor]
        events.append(previous_event)
        cursor = previous
    events.reverse()
    return {"initial_phase": cursor.phase, "initial_plan": list(cursor.plan),
            "initial_ages": list(cursor.ages), "events": events,
            "violating_ages": list(after.ages)}


def no_cycle_without_completion(graph, goal):
    """Kahn elimination: a remaining cycle can omit goal's full quota forever.

    Every edge represents one elapsed slot. There are no zero-time/stuttering
    edges in this abstraction; no fairness of individual goals is assumed.
    """
    indegrees = {s: 0 for s in graph}
    for edges in graph.values():
        for dest, completed in edges:
            if completed != goal:
                indegrees[dest] += 1
    queue = deque(s for s, degree in indegrees.items() if degree == 0)
    removed = 0
    while queue:
        src = queue.popleft()
        removed += 1
        for dest, completed in graph[src]:
            if completed != goal:
                indegrees[dest] -= 1
                if indegrees[dest] == 0:
                    queue.append(dest)
    return removed == len(graph)


def explore(quotas=(1, 1, 1), spare=0, mutation="none", state_limit=100_000):
    candidates = plans_for(quotas, spare)
    period = len(candidates[0])
    initial = [State(candidates[0], p, (0,) * len(quotas), (0,) * len(quotas))
               for p in range(period)]
    parents = dict.fromkeys(initial)
    queue = deque(initial)
    graph = {}
    transitions, rejected = 0, 0
    witnesses = {"completed_goals": set(), "replanned": False,
                 "buffer_used": False, "partial_work": False,
                 "exact_deadline": False, "activation_phases": list(range(period))}
    while queue:
        state = queue.popleft()
        edges = set()
        for plan in candidates:
            # Reject unsafe *changes*. Time must still advance on an existing
            # infeasible plan so missed obligations can be observed, not hidden
            # behind an artificial deadlock of the verification model.
            if plan != state.plan and not preserves_deadlines(state, plan, quotas, mutation):
                rejected += 1
                continue
            for urgent in range(-1, len(quotas)):
                nxt, event = tick(state, plan, urgent, quotas, mutation)
                transitions += 1
                completed = event["quota_completed"]
                witnesses["replanned"] |= plan != state.plan
                witnesses["buffer_used"] |= plan[state.phase] == BUFFER and urgent >= 0
                witnesses["partial_work"] |= any(nxt.partial)
                if completed >= 0:
                    witnesses["completed_goals"].add(completed)
                    witnesses["exact_deadline"] |= state.ages[completed] == period - 1
                if any(age >= period for age in nxt.ages):
                    return {"result": "counterexample", "mutation": mutation,
                            "quotas": quotas, "period": period,
                            "states_visited": len(parents), "transitions": transitions,
                            "property": "full_quota_before_unchanged_deadline",
                            "trace": counterexample(parents, state, event, nxt)}
                if not all(0 <= nxt.partial[g] < quotas[g] for g in range(len(quotas))):
                    raise AssertionError("invalid quota accounting")
                edges.add((nxt, completed))
                if nxt not in parents:
                    if len(parents) >= state_limit:
                        return {"result": "incomplete", "states_visited": len(parents)}
                    parents[nxt] = (state, event)
                    queue.append(nxt)
        if not edges:
            return {"result": "deadlock", "states_visited": len(parents)}
        graph[state] = edges
    cycles = {str(g): no_cycle_without_completion(graph, g)
              for g in range(len(quotas))}
    witnesses["completed_goals"] = sorted(witnesses["completed_goals"])
    assert all(cycles.values())
    assert witnesses["completed_goals"] == list(range(len(quotas)))
    assert witnesses["replanned"] and witnesses["buffer_used"]
    assert witnesses["exact_deadline"]
    if any(q > 1 for q in quotas):
        assert witnesses["partial_work"]
    return {"result": "complete_pass", "quotas": quotas, "period": period,
            "plan_candidates": len(candidates), "states": len(graph),
            "labelled_transitions": transitions,
            "unique_edges": sum(map(len, graph.values())),
            "rejected_replan_proposals": rejected,
            "no_deadlocks": True, "no_cycle_omitting_quota": cycles,
            "witnesses": witnesses}


class DisturbanceModel:
    """Separate concrete-time model for parametrized event scenarios.

    These runs do not exhaust the full goal lifecycle. A cancelled job stays
    in the job ledger. Each job has a distinct deadline; missed deadlines are
    append-only. Only goal 0 is disturbed in the scenario sweep.
    """
    def __init__(self, mutation="none"):
        self.plan = [0, 1, 2, ADMIN, BUFFER]
        self.original_plan = tuple(self.plan)
        self.period = len(self.plan)
        self.status = ["ready"] * 3
        self.now = 0
        self.jobs = [{"goal": g, "deadline": self.period, "state": "open"}
                     for g in range(3)]
        self.current = [0, 1, 2]
        self.breaches = []
        self.blocked_since = [None] * 3
        self.decisions = []
        self.block_limit, self.response_limit = 3, 2
        self.availability = [True] * self.period
        self.capacity_conflict = False
        self.mutation = mutation
        self.facts = []

    def block(self, g):
        self.status[g] = "blocked"
        self.blocked_since[g] = self.now

    def unblock(self, g):
        # Path revalidation is immediate in this narrow model: one known action.
        self.status[g] = "ready"
        self.blocked_since[g] = None

    def remind(self, g):
        self.facts.append(("reminder", g, self.now))
        if self.mutation == "reminder_resets_block_clock":
            self.blocked_since[g] = self.now

    def pause(self, g):
        self.status[g] = "paused"
        self.jobs[self.current[g]]["state"] = "cancelled"
        if self.mutation == "pause_erases_breaches":
            self.breaches = [b for b in self.breaches if b[0] != g]

    def resume(self, g):
        self.status[g] = "ready"
        self.blocked_since[g] = None
        self.current[g] = len(self.jobs)
        self.jobs.append({"goal": g, "deadline": self.now + self.period, "state": "open"})

    def drop_capacity(self, phase):
        self.availability[phase] = False
        self.capacity_conflict = True

    def can_admit(self):
        return not self.capacity_conflict

    def step(self):
        phase = self.now % self.period
        owner = self.plan[phase]
        served = owner if owner >= 0 and self.status[owner] == "ready" else -1
        if owner >= 0 and self.status[owner] != "ready":
            served = next((g for g in range(3) if self.status[g] == "ready"), -1)
            if self.mutation == "borrow_transfers_ownership" and served >= 0:
                self.plan[phase] = served
        if not self.availability[phase]:
            served = -1
        self.now += 1
        if served >= 0:
            job = self.jobs[self.current[served]]
            job["state"] = "done"
            job["completed_at"] = self.now
            self.current[served] = len(self.jobs)
            self.jobs.append({"goal": served, "deadline": self.now + self.period, "state": "open"})
            self.facts.append(("work", served, self.now))
        for job_id, job in enumerate(self.jobs):
            if job["state"] == "open" and self.now >= job["deadline"]:
                breach = (job["goal"], job_id, job["deadline"])
                if breach not in self.breaches:
                    self.breaches.append(breach)
        for g, since in enumerate(self.blocked_since):
            if self.status[g] != "blocked" or since is None:
                continue
            key = (g, since)
            if self.now >= since + self.block_limit and not any(d["key"] == key for d in self.decisions):
                self.decisions.append({"key": key, "due": since + self.block_limit + self.response_limit,
                                       "overdue": False})
        for decision in self.decisions:
            if self.now >= decision["due"]:
                decision["overdue"] = True
        self.facts.append(("tick", phase, self.now))


def disturbance_sweep():
    count = 0
    for block_time in range(5):
        for duration in range(1, 9):
            for reminders in (False, True):
                m = DisturbanceModel()
                for t in range(block_time + duration + 10):
                    old_breaches = tuple(m.breaches)
                    if t == block_time:
                        m.block(0)
                    if t == block_time + duration:
                        m.unblock(0)
                    if reminders and m.status[0] == "blocked":
                        since = m.blocked_since[0]
                        m.remind(0)
                        assert m.blocked_since[0] == since
                    m.step()
                    assert tuple(m.plan) == m.original_plan
                    assert m.breaches[:len(old_breaches)] == list(old_breaches)
                    assert not any(b[0] in (1, 2) for b in m.breaches)
                    if m.status[0] == "blocked" and m.now >= block_time + m.block_limit:
                        assert any(d["key"] == (0, block_time) for d in m.decisions)
                    for decision in m.decisions:
                        if m.now >= decision["due"]:
                            assert decision["overdue"]
                    for g in range(3):
                        current = m.jobs[m.current[g]]
                        if current["state"] == "open" and m.now >= current["deadline"]:
                            assert (g, m.current[g], current["deadline"]) in m.breaches
                count += 1
    # Real misses persist through explicit pause/resume, with a distinct new job.
    for pause_time in range(6, 11):
        m = DisturbanceModel()
        m.block(0)
        for _ in range(pause_time):
            m.step()
        before = tuple(m.breaches)
        old_job = m.current[0]
        m.pause(0)
        m.step()
        m.resume(0)
        assert before and m.breaches[:len(before)] == list(before)
        assert m.current[0] != old_job and m.jobs[old_job]["state"] == "cancelled"
        count += 1
    # Every reservation phase can lose capacity at every initial phase.
    for drop_time in range(5):
        for lost_phase in range(3):
            m = DisturbanceModel()
            for _ in range(drop_time):
                m.step()
            m.drop_capacity(lost_phase)
            assert not m.can_admit()
            for _ in range(11):
                m.step()
            assert any(b[0] == lost_phase for b in m.breaches)
            assert not any(b[0] != lost_phase for b in m.breaches)
            count += 1
    return {"result": "pass", "scenarios": count,
            "coverage": ["block/unblock", "reminders", "temporary_borrowing",
                         "unchanged_goals_serviced", "pause/resume_history",
                         "capacity_loss", "missed_deadlines_recorded", "blocked_admission"]}


def disturbance_mutants():
    results = []
    m = DisturbanceModel("borrow_transfers_ownership")
    m.block(0)
    m.step()
    results.append({"mutation": m.mutation, "detected": tuple(m.plan) != m.original_plan,
                    "counterexample": "Block goal 0; lend its slot; future plan owner changes."})
    m = DisturbanceModel("pause_erases_breaches")
    m.block(0)
    for _ in range(6):
        m.step()
    before = list(m.breaches)
    m.pause(0)
    results.append({"mutation": m.mutation,
                    "detected": bool(before) and m.breaches[:len(before)] != before,
                    "counterexample": "Miss goal 0's deadline while blocked; pause; its breach disappears."})
    m = DisturbanceModel("reminder_resets_block_clock")
    m.block(0)
    for _ in range(8):
        m.remind(0)
        m.step()
    results.append({"mutation": m.mutation, "detected": not m.decisions,
                    "counterexample": "Remind each slot; block lasts 8 slots, B=3; no decision is created."})
    assert all(x["detected"] for x in results)
    return results


def admission_checks():
    # Two goals keep their exact slots. A third can use only unreserved time.
    current = (0, 1, FREE, ADMIN, BUFFER)
    accepted = []
    for candidate in permutations((0, 1, 2)):
        plan = candidate + (ADMIN, BUFFER)
        unchanged = all(plan[i] == owner for i, owner in enumerate(current) if owner >= 0)
        if unchanged:
            accepted.append(plan)
    assert accepted == [(0, 1, 2, ADMIN, BUFFER)]
    # With no free goal slots, no fourth standing reservation is admissible.
    full = accepted[0]
    assert FREE not in full
    return {"result": "pass", "candidate_plans": 6, "accepted": 1,
            "rejected": 5, "existing_reservations_unchanged": True,
            "extra_goal_rejected_without_capacity": True}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="results.json")
    args = parser.parse_args()
    normal = []
    for quota, spare in (((1, 1, 1), 0), ((2, 1, 1), 0), ((1, 1, 1), 1)):
        result = explore(quota, spare)
        normal.append(result)
        print("BASE", quota, spare, result["result"], result.get("states"), flush=True)
    mutants = []
    for name, quota in (("urgent_steals_reservation", (1, 1, 1)),
                        ("weekly_totals_only", (1, 1, 1)),
                        ("partial_work_resets_clock", (2, 1, 1))):
        result = explore(quota, mutation=name)
        assert result["result"] == "counterexample", result
        mutants.append(result)
        print("MUTANT", name, "detected in", len(result["trace"]["events"]), "slots", flush=True)
    output = {"engine": "custom Python finite-state explorer; not TLC",
              "schema_version": 1, "scheduler": normal,
              "scheduler_mutations": mutants,
              "disturbances": disturbance_sweep(),
              "disturbance_mutations": disturbance_mutants(),
              "admission": admission_checks(),
              "limitations": ["Three goals, Q in {1,2}, periods of 5 or 6 abstract slots.",
                  "Scheduler graph assumes goals continuously ready and declared capacity available.",
                  "Every graph transition advances one slot; at most one plan change per slot.",
                  "Blockage and availability loss tested in bounded scenarios, not one exhaustive combined graph.",
                  "No full project lifecycle, E/strategy revisions, late fact corrections, DST or app persistence.",
                  "Custom checker is not independently certified; mutation checks are sensitivity checks.",
                  "No theorem for the production 336-slot cycle or arbitrary quotas/goals."]}
    assert all(x["result"] == "complete_pass" for x in normal)
    Path(args.output).write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("RESULTS", args.output, "disturbance scenarios:", output["disturbances"]["scenarios"], flush=True)


if __name__ == "__main__":
    main()
