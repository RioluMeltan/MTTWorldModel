"""R-42/R-62 tests for the EPA probe-cost table and expected-cost rows."""

from __future__ import annotations

import numpy as np
import pytest

from bbx.contracts import Probe, ProbeCostTable, ProbeSpace
from bbx.costs import EPA_COST_TABLE, EPA_METHODS, EPA_UNIT_COSTS_USD, epa_probe_cost_table
from bbx.evals import run_eval


def test_epa_cost_table_maps_entries_to_one_source_of_truth():
    space = ProbeSpace()
    assert EPA_UNIT_COSTS_USD == (40.50, 371.81, 1490.0)
    assert EPA_METHODS == ("visual", "vacuum", "mechanical")
    assert EPA_COST_TABLE.currency == "USD"
    assert len(EPA_COST_TABLE.costs) == len(space)
    probes = space.probes()
    assert EPA_COST_TABLE.cost(Probe(0, 0.0, 2.0)) == 40.50
    assert EPA_COST_TABLE.cost(Probe(1, 0.0, 2.0)) == 371.81
    assert EPA_COST_TABLE.cost(Probe(2, 0.0, 2.0)) == 1490.0
    costs = EPA_COST_TABLE.costs_for(probes)
    assert costs.shape == (27,)
    assert costs[0] == 40.50 and costs[9] == 371.81 and costs[18] == 1490.0
    assert epa_probe_cost_table() == EPA_COST_TABLE


def test_uniform_and_invalid_cost_tables():
    empty = ProbeCostTable()
    assert empty.cost(Probe(0, 0.0, 2.0)) == 1.0
    assert np.all(empty.costs_for(ProbeSpace().probes()[:3]) == 1.0)
    with pytest.raises(ValueError, match="positive finite"):
        ProbeCostTable(costs=(1.0, 0.0))
    with pytest.raises(ValueError, match="cost table length"):
        ProbeCostTable(costs=(1.0, 2.0)).cost(Probe(0, 0.0, 2.0))


def test_eval_report_contains_cost_rows_and_is_reproducible(tmp_path, monkeypatch):
    from bbx.family import enumerate_family

    family = enumerate_family()[:12]
    monkeypatch.setattr("bbx.evals.enumerate_family", lambda: family)
    monkeypatch.setattr("bbx.evals.sample_family", lambda n, rng: family[:n])
    out = tmp_path / "results.md"
    table = run_eval(3, 2, 0, out)
    assert table == out.read_text(encoding="utf8")
    assert "| cost/eig_per_cost |" in table
    assert "| cost/random |" in table
    assert "expected_cost_to_decision_usd" in table
    assert "right_decision_rate" in table
    assert "40.50" in table and "371.81" in table and "1,490" in table
