import numpy as np
import pytest

from bbx.cli import main
from bbx.contracts import EpisodeTrace, ProbeSpace, Selection, SensorConfig
from bbx.family import enumerate_family, sample_family
from bbx.identify import equivalence_classes
from bbx.loop import run_episode
from bbx.sim import BoardSimulator


def test_selector_only_sees_opaque_candidates():
    family = enumerate_family()[:4]
    hidden = family[2]
    sim = BoardSimulator()
    probes = ProbeSpace().probes()
    sensor = SensorConfig()
    expected = sim.simulate_grid(family, probes)
    calls = []

    class Spy:
        name = "spy"

        def select(self, belief, probes, sensor, predictor):
            assert hidden not in belief.worlds
            assert all(not world.features for world in belief.worlds)
            assert all(arg != hidden for arg in (belief, probes, sensor, predictor))
            np.testing.assert_allclose(predictor(belief.worlds[::-1], probes[:2]), expected[::-1, :2])
            calls.append(belief.posterior())
            return Selection(probes[0], {"call": len(calls)})

    trace = run_episode(hidden, sim, Spy(), family=family, budget=2, sensor=sensor)
    assert len(calls) == len(trace.steps) == 2
    assert trace.steps[0].observation == sensor.corrupt(
        sim.run(hidden, probes[0]), sim.board, np.random.default_rng(0)
    )
    assert trace.steps[-1].rationale == {"call": 2}
    assert "features" not in trace.to_json()
    assert EpisodeTrace.from_json(trace.to_json()) == trace


def test_mini_demo(capsys):
    assert main(["demo", "--scenario", "mini", "--budget", "6"]) == 0
    trace = EpisodeTrace.from_json(capsys.readouterr().out)
    assert trace.seed == 0 and trace.scenario == "mini"
    assert len(trace.steps) == 6
    family = enumerate_family()
    assert trace.meta["n_worlds"] == len(family)
    for step, row in zip(trace.steps, trace.meta["posteriors"], strict=True):
        p = np.array(list(row.values()))
        assert p.sum() == pytest.approx(1)
        assert -p @ np.log2(p) == pytest.approx(step.entropy_after, abs=1e-10)
    hidden = sample_family(1, rng=np.random.default_rng(0))[0]
    inferred = family[int(max(row, key=row.get))]
    assert equivalence_classes(
        [hidden, inferred], ProbeSpace().probes(), BoardSimulator().simulate_grid
    ) == [[0, 1]]
