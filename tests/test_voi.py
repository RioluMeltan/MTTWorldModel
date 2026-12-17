"""R-19 tests for the cost-aware EIG selector and probes_to_decision metric."""

from __future__ import annotations

import numpy as np
import pytest

from bbx.belief import ExactBelief
from bbx.contracts import EpisodeTrace, Probe, SensorConfig, WorldSpec
from bbx.metrics import probes_to_decision
from bbx.selectors import ExpectedInfoGainPerCostSelector, ExpectedInfoGainSelector

A = Probe(entry=0, angle=0.0, speed=2.0)
B = Probe(entry=1, angle=0.0, speed=2.0)


class Stub:
    def __init__(self):
        self.table = {
            ("W0", A): [2.0, 2.0, 1.0],
            ("W1", A): [3.0, 2.0, 1.0],
            ("W0", B): [1.0, 2.0, 1.0],
            ("W1", B): [8.0, 2.0, 1.0],
        }

    def __call__(self, worlds, probes):
        return np.asarray([[self.table[(w.label, p)] for p in probes] for w in worlds])


def test_eig_per_cost_matches_eig_at_unit_cost_and_rejects_bad_cost():
    worlds = [WorldSpec(label="W0"), WorldSpec(label="W1")]
    predictor = Stub()
    belief = ExactBelief(worlds, predictor)
    sensor = SensorConfig(sigma_x=1.0, sigma_speed=1.0, sigma_time=1.0)

    expected = ExpectedInfoGainSelector().select(belief, [A, B], sensor, predictor)
    costly = ExpectedInfoGainPerCostSelector().select(belief, [A, B], sensor, predictor)
    assert costly.probe == expected.probe == B
    assert costly.rationale["criterion"] == "eig_per_cost"
    assert costly.rationale["cost"] == pytest.approx(1.0)
    assert costly.rationale["info_per_cost"] == pytest.approx(
        costly.rationale["expected_info_bits"] / 1.0
    )
    tuned = ExpectedInfoGainPerCostSelector(cost=lambda p: 10.0 if p == B else 0.01)
    assert tuned.select(belief, [A, B], sensor, predictor).probe == A
    with pytest.raises(ValueError, match="positive"):
        ExpectedInfoGainPerCostSelector(cost=0.0).select(belief, [A, B], sensor, predictor)


def test_probes_to_decision_uses_map_confidence():
    trace = EpisodeTrace("eval", 0, meta={
        "posteriors": [{"0": 0.6, "1": 0.4}, {"0": 0.95, "1": 0.05}],
    })
    assert probes_to_decision(trace) == 2
    assert probes_to_decision(trace, threshold=0.99) == 3
