#!/usr/bin/env python3
"""GTD v0.9: paid, bounded waiting trials without resetting goal history."""
from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import asdict, dataclass
import hashlib
import json
from pathlib import Path

from check_model_v0_8 import Model as PreviousModel
from check_model_v0_7 import answer, handle
from check_model_v0_6 import advance_to_admin
from check_model import ADMIN


@dataclass
class WaitingTrial:
    goal: int
    version: int
    blocked_since: int
    started: int
    until: int
    reaction_at: int
    basis: str
    exit_condition: str
    stop_condition: str
    ended: int | None = None
    outcome: str | None = None


class Model(PreviousModel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.waiting_trials: list[WaitingTrial] = []

    def waiting(self, g):
        return next((i for i, t in enumerate(self.waiting_trials) if t.goal == g and t.ended is None), None)

    def finish_trial(self, g, outcome):
        i = self.waiting(g)
        if i is not None:
            self.waiting_trials[i].ended, self.waiting_trials[i].outcome = self.now, outcome
            self.record("waiting_trial_ended", trial=i, outcome=outcome)

    def event(self, name, g=0):
        super().event(name, g)
        if name == "unblock":
            self.finish_trial(g, "unblocked")

    def monitor(self):
        for i, trial in enumerate(self.waiting_trials):
            if trial.ended is None and self.now >= trial.reaction_at:
                self.open_decision(f"wait_reaction:{i}", "waiting_reaction", trial.goal,
                                   due=min(trial.until, trial.reaction_at + self.response_limit))
        super().monitor()

    def resolve(self, i, response):
        if response.get("outcome") == "continue" and "waiting_trial" in response:
            return self.renew_wait(i, response)
        g = self.decisions[i].goal
        accepted = super().resolve(i, response)
        if accepted and g is not None and self.goals[g].status != "blocked":
            self.finish_trial(g, self.goals[g].status)
        return accepted

    def renew_wait(self, i, response):
        case = self.decisions[i]
        if case.goal is None:
            return False
        g, goal = case.goal, self.goals[case.goal]
        data = response.get("waiting_trial")
        if (goal.status != "blocked" or not isinstance(data, dict)
                or response.get("version") != goal.version
                or set(response.get("covers", [])) != {c.key for c in case.causes}):
            return False
        duration, reaction = data.get("duration"), data.get("react_in")
        if (type(duration) is not int or type(reaction) is not int
                or not 0 < reaction < duration <= 2 * self.period):
            return False
        if self.mutation != "unsupported_trial":
            if not all(isinstance(data.get(k), str) and data[k].strip()
                       for k in ("basis", "exit_condition", "stop_condition")):
                return False
        job = self.current(g)
        if self.now >= job.due and not response.get("acknowledge_backlog"):
            return False
        strategy = goal.strategy_due <= self.now or any(c.reason == "strategy" for c in case.causes)
        if strategy and self.mutation != "ignore_strategy_review":
            if not (response.get("basis") and response.get("stop_condition")
                    and 0 < response.get("review_in", 0) <= self.effect_limit):
                return False
        self.finish_trial(g, "renewed")
        trial = WaitingTrial(g, goal.version, goal.blocked_since, self.now, self.now + duration,
                             self.now + reaction, data.get("basis", ""), data.get("exit_condition", ""),
                             data.get("stop_condition", ""))
        self.waiting_trials.append(trial)
        goal.block_until = trial.until
        if self.mutation == "renewal_resets_block_start":
            goal.blocked_since = self.now
        if self.mutation == "renewal_resets_job_due":
            job.due = self.now + self.period
        if self.mutation == "renewal_erases_breaches":
            self.breaches.clear()
        if self.mutation == "renewal_makes_ready":
            goal.status, goal.action = "ready", True
        if strategy:
            goal.strategy_due = self.now + response.get("review_in", self.effect_limit)
            self.record("bounded_trial", goal=g, until=goal.strategy_due,
                        basis=response.get("basis"), stop_condition=response.get("stop_condition"))
        case.closed, case.answer = self.now, deepcopy(response)
        self.record("waiting_trial_started", trial=len(self.waiting_trials) - 1,
                    goal=g, **{k: v for k, v in asdict(trial).items() if k != "goal"})
        self.record("case_closed", case=i, answer=deepcopy(response))
        return True

    def check_transition(self, old, start, owner, served, handled, chosen, response, skip_work):
        super().check_transition(old, start, owner, served, handled, chosen, response, skip_work)
        immutable = ("goal", "version", "blocked_since", "started", "until", "reaction_at",
                     "basis", "exit_condition", "stop_condition")
        for i, trial in enumerate(old.waiting_trials):
            new = self.waiting_trials[i]
            assert all(getattr(new, k) == getattr(trial, k) for k in immutable), "immutable_waiting_trial"
            if trial.ended is not None:
                assert new == trial, "closed_waiting_trial_immutable"
        for g in range(len(self.goals)):
            assert sum(t.goal == g and t.ended is None for t in self.waiting_trials) <= 1, "one_current_waiting_trial"
        for trial in self.waiting_trials:
            assert trial.started < trial.reaction_at < trial.until <= trial.started + 2 * self.period
            assert all(getattr(trial, k).strip() for k in ("basis", "exit_condition", "stop_condition")), "waiting_requires_basis_and_exit"
            if trial.ended is None:
                goal = self.goals[trial.goal]
                assert goal.status == "blocked" and not goal.action, "renewal_preserves_blocked_status"
                assert goal.block_until == trial.until and goal.blocked_since == trial.blocked_since
        if len(self.waiting_trials) > len(old.waiting_trials):
            trial = self.waiting_trials[-1]
            assert owner == ADMIN and handled is not None and served is None, "paid_waiting_renewal"
            assert self.plan == start.plan and self.jobs == start.jobs, "waiting_does_not_change_work_commitments"
            assert self.goals[trial.goal].last_progress == start.goals[trial.goal].last_progress
            if start.goals[trial.goal].strategy_due <= self.now or any(
                    c.reason == "strategy" for c in start.decisions[handled].causes):
                assert response.get("basis") and response.get("stop_condition"), "strategy_requires_separate_basis"
        for i, trial in enumerate(self.waiting_trials):
            if trial.ended is None and self.now >= trial.reaction_at:
                assert any(c.key == f"wait_reaction:{i}" for case in self.decisions for c in case.causes), "reaction_remains_visible"

    def summary(self):
        return {**super().summary(), "waiting_trials": [asdict(t) for t in self.waiting_trials]}


def renewal(m, i, **changes):
    result = answer(m, i, "continue")
    result.update(acknowledge_backlog=True, waiting_trial={
        "duration": 2 * m.period, "react_in": 3, "basis": "confirmed_supplier_estimate",
        "exit_condition": "required_material_received", "stop_condition": "no_delivery_by_trial_end"})
    result.update(changes)
    return result


def renew(m, **changes):
    advance_to_admin(m)
    i = m.case_for(0)
    assert i is not None
    m.step(selected=i, answer=renewal(m, i, **changes))
    return i


def setup(phase=0, quotas=(1, 1, 1), mutation="none", strategy=False):
    m = Model(phase=phase, quotas=quotas, mutation=mutation)
    if strategy:
        m.goals[0].strategy_due = 2
    m.step("block")
    while m.case_for(0) is None:
        m.step()
    return m


def scenario_body(m, name):
    if name.startswith("invalid_"):
        if name == "invalid_basis":
            data = renewal(m, m.case_for(0))["waiting_trial"]
            data["basis"] = ""
            renew(m, waiting_trial=data)
        elif name == "invalid_duration":
            data = renewal(m, m.case_for(0))["waiting_trial"]
            data["duration"] = 0
            renew(m, waiting_trial=data)
        elif name == "invalid_strategy":
            renew(m, basis="")
        elif name == "invalid_backlog":
            while m.now < m.period:
                m.step()
            renew(m, acknowledge_backlog=False)
        assert not m.waiting_trials, "invalid_trial_rejected"
    else:
        if name == "renew_overdue":
            for _ in range(m.response_limit + m.period):
                m.step()
        renew(m)
        assert len(m.waiting_trials) == 1 and m.goals[0].status == "blocked"
        if name in {"repeated_renewal", "strategy_renewal"}:
            for _ in range(3):
                while m.case_for(0) is None:
                    m.step()
                renew(m)
            assert len(m.waiting_trials) == 4 and m.goals[0].blocked_since == 0
        elif name == "ignored_trial":
            for _ in range(3 * m.period + m.response_limit):
                m.step("remind")
            assert m.waiting_trials[0].ended is None and m.case_for(0) is not None
            assert any(b[0] == "cause" and b[1] == "wait_reaction:0" for b in m.breaches)
        elif name == "unblock":
            m.step("unblock")
            assert m.waiting_trials[0].outcome == "unblocked" and m.goals[0].status == "needs_update"
            handle(m, 0)
            assert m.goals[0].status == "ready"
        elif name in {"pause", "abandon", "achieve"}:
            while m.case_for(0) is None:
                m.step()
            handle(m, 0, name, review_in=3 * m.period)
            assert m.waiting_trials[0].ended is not None and m.waiting(0) is None
        elif name == "global_conflict":
            m.step("lose_goal_capacity", 1)
            while m.case_for(0) is None:
                m.step()
            renew(m)
            assert m.case_for(None) is not None and m.goals[0].status == "blocked"
        elif name == "missing_admin":
            m.step("lose_admin_capacity")
            for _ in range(m.period + m.response_limit):
                i = m.case_for(0)
                m.step(selected=i, answer=renewal(m, i) if i is not None else None)
            assert len(m.waiting_trials) == 1 and m.waiting_trials[0].ended is None
        elif name == "scope_revision":
            from check_model_v0_8 import edit
            while m.case_for(0) is None:
                m.step()
            # Pausing is not required for a scope edit unless a global conflict exists.
            before = deepcopy(m.waiting_trials)
            edit(m)
            assert m.waiting_trials == before and m.goals[0].status == "blocked"
            assert m.goals[0].version == 2, "scope_change_during_wait_reached"
    assert not any(k == "job" and m.jobs[i].goal == 2 for k, i, _ in m.breaches), "unaffected_goal_deadline"
    return m


SCENARIOS = ("renew_overdue", "repeated_renewal", "strategy_renewal", "ignored_trial", "unblock",
             "pause", "abandon", "achieve", "global_conflict", "missing_admin", "scope_revision",
             "invalid_basis", "invalid_duration", "invalid_strategy", "invalid_backlog")


def run_scenario(name, phase=0, quotas=(1, 1, 1), mutation="none"):
    m = None
    try:
        m = setup(phase, quotas, mutation, strategy=name in {"strategy_renewal", "invalid_strategy"})
        return scenario_body(m, name)
    except AssertionError as error:
        if not hasattr(error, "counterexample") and m is not None:
            error.counterexample = m.summary()
        raise


def tree(horizon=12):
    steps = leaves = renewed = 0
    for phase in range(5):
        frontier = [setup(phase)]
        for _ in range(horizon):
            following = []
            for m in frontier:
                options = [(None, None)]
                if m.plan[m.phase] == ADMIN and m.available[m.phase]:
                    for i in m.pending():
                        if m.decisions[i].goal is None:
                            options.append((i, answer(m, i, "restore")))
                        else:
                            options.extend((i, answer(m, i, outcome)) for outcome in ("continue", "pause", "abandon", "achieve"))
                            options.append((i, renewal(m, i)))
                            options.append((i, renewal(m, i, waiting_trial={})))
                for i, response in options:
                    nxt = deepcopy(m)
                    nxt.step(selected=i, answer=response)
                    steps += 1
                    renewed += len(nxt.waiting_trials) > len(m.waiting_trials)
                    assert not any(k == "job" and nxt.jobs[j].goal == 2 for k, j, _ in nxt.breaches)
                    following.append(nxt)
            frontier = following
        leaves += len(frontier)
    assert renewed
    return {"result": "pass", "kind": "all_declared_answers_after_fixed_block_setup",
            "horizon": horizon, "initial_phases": 5, "transitions": steps,
            "leaves": leaves, "accepted_renewals": renewed}


def regression():
    from check_model_v0_8 import SCENARIOS as old_scenarios, scenario_body as old_body
    from check_model_v0_6 import SCENARIOS as queue_scenarios, scenario_body as queue_body
    from check_model_v0_7 import SCENARIOS as pause_scenarios, scenario_body as pause_body
    count = 0
    for quotas in ((1, 1, 1), (2, 1, 1)):
        for name in old_scenarios:
            for phase in range(sum(quotas) + 2):
                old_body(Model(phase, quotas), name)
                count += 1
    queue_count = pause_count = 0
    for quotas in ((1, 1, 1), (2, 1, 1)):
        for name in queue_scenarios:
            spare = int(name in {"positive_admission", "capacity_and_admission"})
            for phase in range(sum(quotas) + 2 + spare):
                queue_body(Model(phase, quotas, spare=spare, effect_limit=4 if name == "strategy" else 100), name)
                queue_count += 1
        for name in pause_scenarios:
            for phase in range(sum(quotas) + 2):
                m = Model(phase, quotas)
                review_in = 3 * m.period if name in {"early_review", "capacity_taken"} else 3
                m.step("progress")
                if name == "blocked_resume":
                    m.step("block")
                if m.plan[m.phase] == ADMIN:
                    m.step("request_decision", selected=len(m.decisions), answer={
                        "covers": [f"request:0:{len(m.history)}"], "outcome": "pause",
                        "reason": "explicit_user_choice", "review_in": review_in})
                else:
                    m.step("request_decision")
                    handle(m, 0, "pause", review_in=review_in)
                pause_body(m, name)
                pause_count += 1
    return {"result": "pass", "v0_8_scenario_bodies_on_v0_9": count,
            "v0_6_scenario_bodies_on_v0_9": queue_count, "v0_7_scenario_bodies_on_v0_9": pause_count}


def boundaries():
    m = setup()
    data = renewal(m, m.case_for(0))["waiting_trial"]
    data.update(duration=5, react_in=1)
    renew(m, waiting_trial=data)
    until = m.waiting_trials[0].until
    while m.now < until - 1:
        m.step()
    assert m.plan[m.phase] == ADMIN
    i = m.case_for(0)
    m.step(selected=i, answer=renewal(m, i))
    assert m.waiting_trials[0].ended == until == 9
    assert not any(b[0] == "cause" and b[1] == "wait_reaction:0" for b in m.breaches)
    exact = m.summary()
    m = setup()
    renew(m)
    while m.case_for(0) is None:
        m.step()
    old = deepcopy(m.waiting_trials)
    renew(m, version=0)
    assert m.waiting_trials == old and not m.trace[-1]["accepted"]
    stale = m.summary()
    m = setup()
    data = renewal(m, m.case_for(0))["waiting_trial"]
    data["react_in"] = data["duration"]
    renew(m, waiting_trial=data)
    assert not m.waiting_trials and not m.trace[-1]["accepted"]
    return {"result": "pass", "renewal_at_reaction_deadline": exact,
            "stale_version_rejected": stale, "zero_reaction_window_rejected": m.summary()}


def main():
    if not __debug__:
        raise SystemExit("Verification requires assertions; do not use Python -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="results-v0-9.json")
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
    print("REGRESSION", previous, "TREE", branches["leaves"], flush=True)
    mutations = []
    for mutation, name in (("renewal_resets_block_start", "repeated_renewal"),
                           ("renewal_resets_job_due", "renew_overdue"),
                           ("renewal_erases_breaches", "renew_overdue"),
                           ("renewal_makes_ready", "repeated_renewal"),
                           ("unsupported_trial", "invalid_basis"),
                           ("ignore_strategy_review", "invalid_strategy")):
        try:
            run_scenario(name, mutation=mutation)
        except AssertionError as error:
            mutations.append({"mutation": mutation, "scenario": name, "phase": 0,
                              "initial_quotas": [1, 1, 1], "detected": True, "assertion": str(error),
                              "counterexample": error.counterexample})
        else:
            raise AssertionError(f"Undetected mutation: {mutation}")
    result = {"schema_version": 6, "engine": "custom bounded Python model; not TLC",
              "scenario_count": len(scenarios), "scenarios": scenarios, "regression": previous,
              "tree": branches, "mutations": mutations,
              "boundaries": boundary_results,
              "source_sha256": {p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in (
                  "check_model.py", "check_integrated_model.py", "check_model_v0_6.py", "check_model_v0_7.py",
                  "check_model_v0_8.py", "check_model_v0_9.py")},
              "limitations": ["Bounded scenarios and fixed-setup tree; no complete graph or independent checker.",
                              "Finite trial limit of 2*T and reaction scheduling are explicit trial assumptions.",
                              "Renewal retains old work obligations; cumulative waiting can still be unbounded.",
                              "External conditions, waiting basis and strategy evidence are symbolic declarations.",
                              "No production-parameter proof, persistence or late corrections."]}
    Path(args.output).write_text(json.dumps(result, indent=2) + "\n")
    print("MUTATIONS", len(mutations), "detected; RESULTS", args.output)


if __name__ == "__main__":
    main()
