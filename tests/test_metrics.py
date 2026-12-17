from pathlib import Path
import re

import numpy as np
import pytest

from bbx.contracts import EpisodeTrace, ProbeSpace
from bbx.cli import main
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
    expanded = run_eval(3, 2, 1, out, all_models=True)
    rows = {r.split("|")[1].strip(): r.split("|")[2:-1]
            for r in expanded.splitlines() if r.startswith("| ")}
    for name in ("eig", "random"):
        point = rows[name + "_map_forecast"]
        assert point[:3] == rows[name][:3]
        assert point[-1] == rows[name][-1]
    assert expanded == run_eval(3, 2, 1, out, all_models=True)


def test_report_check_rejects_edited_evidence_and_results(tmp_path, capsys):
    docs = Path(__file__).resolve().parents[1] / "docs"
    brief = tmp_path / "brief.md"
    report = tmp_path / "results.md"
    original = (docs / "00-BRIEF.md").read_text(encoding="utf8")
    report.write_text((docs / "RESULTS.md").read_text(encoding="utf8"), encoding="utf8")
    args = ["report-check", "--brief", str(brief), "--results", str(report)]
    brief.write_text(original, encoding="utf8")
    assert main(args) == 0
    head, evidence = original.split("## Evidence", 1)
    for label in ("Source:", "| C1 |", "| C2 |", "| C3 |"):
        line = next(s for s in evidence.splitlines() if s.startswith(label))
        changed = re.sub(r"(?<!\w)\d+(?:\.\d+)?", "999", line, count=1)
        brief.write_text(head + "## Evidence" + evidence.replace(line, changed), encoding="utf8")
        assert main(args) == 1
        assert "failed" in capsys.readouterr().err
    brief.write_text(original, encoding="utf8")
    edited = report.read_text(encoding="utf8").replace("seed=", "seed=9", 1)
    report.write_text(edited, encoding="utf8")
    assert main(args) == 1
    assert "changed" in capsys.readouterr().err
