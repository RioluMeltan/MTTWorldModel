import numpy as np
import pytest

from bbx.contracts import EpisodeTrace, ProbeSpace
from bbx.evals import BASELINES, held_out, run_eval
from bbx.family import enumerate_family
from bbx.loop import run_episode
from bbx.metrics import change_latency, counterfactual_error, expected_calibration_error, probes_to_identify
from bbx.selectors import RandomSelector
from bbx.sim import BoardSimulator


def test_identification_uses_class_mass_and_budget_penalty():
    trace = EpisodeTrace("eval", 0, meta={
        "true_class": [0, 1],
        "posteriors": [{"2": .95, "1": .05}, {"0": .5, "1": .4, "2": .1}],
    })
    assert probes_to_identify(trace) == 2
    assert probes_to_identify(trace, .91) == 3


def test_rmse_and_ece_include_unit_confidence():
    assert counterfactual_error(np.array([0, 3]), np.array([0, 1])) == pytest.approx(2**.5)
    assert expected_calibration_error(
        np.array([.1, .1, .9, 1.]), np.array([0, 1, 1, 0])
    ) == pytest.approx(.425)


def test_paired_probes_and_map_only():
    family = enumerate_family()[:10]
    args = dict(family=family, budget=8, seed=4, episode_index=2)
    sim = BoardSimulator()
    traces = [run_episode(family[0], sim, RandomSelector(0), map_only=flag, **args)
              for flag in (False, True)]
    assert traces[0].steps[0].observation == traces[1].steps[0].observation
    assert all(len(row) == 1 for row in traces[1].meta["posteriors"])
    probes = held_out(traces, ProbeSpace().probes(), np.random.default_rng(0))
    assert len(probes) == 20
    assert not set(probes).intersection(step.probe for t in traces for step in t.steps)


def test_latency_uses_detection_as_recovery_origin():
    trace = EpisodeTrace("eval", 0, changed_at=4, detected_at=6, recovered_at=9)
    assert change_latency(trace) == {"detected_after": 2, "recovered_after": 3}
    assert change_latency(EpisodeTrace("eval", 0)) == {
        "detected_after": None, "recovered_after": None,
    }


def test_small_eval_repeats(tmp_path, monkeypatch):
    family = enumerate_family()[:12]
    monkeypatch.setattr("bbx.evals.enumerate_family", lambda: family)
    monkeypatch.setattr("bbx.evals.sample_family", lambda n, rng: family[:n])
    out = tmp_path / "results.md"
    table = run_eval(3, 2, 1, out)
    assert table == out.read_text(encoding="utf8") == run_eval(3, 2, 1, out)
    for name in BASELINES:
        assert f"| {name} |" in table
    assert "nan" not in table.lower()
