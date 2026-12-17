"""Closed-loop experiments. Only the judge runs the sealed world."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np

from .belief import ExactBelief, complete_counterfactual, is_model_invalid, predict_counterfactual
from .selectors import ExpectedInfoGainSelector
from .contracts import (
    ChangeEvent, EpisodeTrace, Probe, ProbeSpace, Selector, SensorConfig,
    Simulator, StepRecord, WorldSpec,
)


def _candidate_belief(grid: np.ndarray, probes: Sequence[Probe]) -> ExactBelief:
    """Expose public predictions by opaque ID, without simulator or world features."""
    ids = tuple(WorldSpec(label=f"candidate-{i}") for i in range(len(grid)))
    rows = {world: i for i, world in enumerate(ids)}
    cols = {probe: i for i, probe in enumerate(probes)}

    def predict(worlds, actions):
        return grid[np.ix_([rows[w] for w in worlds], [cols[a] for a in actions])]

    return ExactBelief(ids, predict)


class SharedEIG:
    """Reuse the identical first decision and omit zero-mass rows only for scoring."""

    name = "eig"

    def __init__(self, prior):
        self.prior = prior
        self.first = None
        self.selector = ExpectedInfoGainSelector()

    def select(self, belief, probes, sensor, predictor):
        if belief is self.prior:
            if self.first is None:
                self.first = self.selector.select(belief, probes, sensor, predictor)
            return self.first
        weights = belief.posterior()
        active = np.flatnonzero(weights)
        view = ExactBelief([belief.worlds[i] for i in active], predictor, np.log(weights[active]))
        return self.selector.select(view, probes, sensor, predictor)


def run_episode(
    hidden: WorldSpec,
    simulator: Simulator,
    selector: Selector,
    *,
    family: Sequence[WorldSpec],
    probe_space: ProbeSpace | None = None,
    sensor: SensorConfig | None = None,
    budget: int = 8,
    seed: int = 0,
    change: ChangeEvent | None = None,
    scenario: str = "mini",
    episode_index: int | None = None,
    prior: ExactBelief | None = None,
    map_only: bool = False,
) -> EpisodeTrace:
    """Record each decision, noisy observation and posterior in public family order."""
    if change is not None and not 0 <= change.at_step < budget:
        raise ValueError("change must leave at least one probe after the switch")
    if budget < 0:
        raise ValueError("budget must be nonnegative")
    probes = (probe_space or ProbeSpace()).probes()
    sensor = sensor or SensorConfig()
    rng = np.random.default_rng(seed if episode_index is None else (seed, episode_index))
    # Evaluation shares the immutable uniform prior and its public grid across episodes.
    belief = prior if prior is not None else _candidate_belief(
        simulator.simulate_grid(family, probes), probes
    )
    if len(belief.worlds) != len(family):
        raise ValueError("prior and family must be aligned")
    initial = belief
    invalid_steps = []
    steps = []
    posteriors = []
    for step in range(1, budget + 1):
        selection = selector.select(belief, probes, sensor, belief.predictor)
        probe = selection.probe
        if probe not in probes:
            raise ValueError("selector chose a probe outside the allowed space")

        # Judge boundary. Only the sensor reading goes back to the agent.
        if change is not None and step == change.at_step + 1:
            hidden = change.world_after
        observation = sensor.corrupt(simulator.run(hidden, probe), simulator.board, rng)
        if observation.timeout:
            # corrupt() skips noise on timeout. Keep subsequent paired draws aligned.
            rng.normal(size=3)
        # Score against the old posterior. The stationary benchmark keeps its
        # original update protocol. Both change and control demos use this monitor.
        if scenario != "eval" and is_model_invalid(belief, probe, observation, sensor):
            invalid_steps.append(step)
            belief = initial
        belief = belief.update(probe, observation, sensor)
        if map_only:
            point = np.full(len(family), -np.inf)
            point[belief.map_index()] = 0.0
            belief = ExactBelief(belief.worlds, belief.predictor, point)
        steps.append(StepRecord(
            step, probe, observation, selector.name, selection.rationale, belief.entropy()
        ))
        weights = belief.posterior()
        posteriors.append({str(i): float(weights[i]) for i in np.flatnonzero(weights)})

    executed = {step.probe for step in steps}
    unexecuted = [probe for probe in probes if probe not in executed]
    selected = unexecuted[:3]
    # Commit posterior-predictive predictions before the judge runs the simulator.
    predictions = [
        predict_counterfactual(belief, probe, belief.predictor, sensor)
        for probe in selected
    ]
    counterfactuals = [
        complete_counterfactual(prediction, simulator.run(hidden, probe))
        for prediction, probe in zip(predictions, selected, strict=True)
    ]

    # Judge-only scoring after the agent has finished. Earlier flags are false alarms.
    detected = recovered = None
    if change is not None:
        detected = next((k for k in invalid_steps if k > change.at_step), None)
        if detected is not None:
            grid = initial.predictor(initial.worlds, probes)
            target = simulator.simulate_grid([hidden], probes)
            matches = np.all(np.abs(grid - target) <= 1e-6, axis=(1, 2))
            indices = [str(i) for i in np.flatnonzero(matches)]
            for k in range(detected, budget + 1):
                if sum(posteriors[k-1].get(i, 0.) for i in indices) >= .9:
                    recovered = k
                    break
    return EpisodeTrace(
        scenario=scenario, seed=seed, steps=tuple(steps),
        changed_at=change.at_step if change is not None else None,
        detected_at=detected, recovered_at=recovered,
        meta={
            "invalid_steps": invalid_steps,
            "n_worlds": len(family),
            "posteriors": posteriors,
            "episode_index": episode_index,
            "counterfactuals": counterfactuals,
        },
    )
