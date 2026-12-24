"""Heterogeneous probe-cost tables. R-42 (ADR-0010)."""

from __future__ import annotations

from .contracts import ProbeCostTable, ProbeSpace

# EPA 2024, Exhibit 4-77 (printed p. 427; PDF p. 428) [K11].
# These are field-survey unit costs, used only as a labelled analogue.
EPA_UNIT_COSTS_USD = (40.50, 371.81, 1490.0)
EPA_UNIT_COSTS = EPA_UNIT_COSTS_USD
EPA_METHODS = ("visual", "vacuum", "mechanical")
EPA_SOURCE = "EPA 2024 [K11] Exhibit 4-77 (printed p. 427; PDF p. 428)"


def epa_probe_cost_table(space: ProbeSpace | None = None) -> ProbeCostTable:
    """Map probe entries 0/1/2 to visual/vacuum/mechanical EPA survey costs."""
    space = space or ProbeSpace()
    if not 0 < space.n_entries <= len(EPA_UNIT_COSTS_USD):
        raise ValueError("EPA cost table supports at most three entries")
    costs = []
    for probe in space.probes():
        if not 0 <= probe.entry < len(EPA_UNIT_COSTS_USD):
            raise ValueError(f"entry {probe.entry} has no EPA cost tier")
        costs.append(EPA_UNIT_COSTS_USD[probe.entry])
    return ProbeCostTable(costs=tuple(costs), currency="USD", source=EPA_SOURCE)


EPA_COST_TABLE = epa_probe_cost_table()
