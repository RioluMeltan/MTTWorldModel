# 0010 — Add an optional heterogeneous probe-cost table

**Status:** accepted 2026-12-24 (leader authorized O to open R-42/R-62)
**Date:** 2026-12-24
**Owner:** integrator — requested by: O

## Context

R-19 and R-60 can display an EPA service-line cost ladder only as an analogue
because the probe contract has no way to attach different costs to probes.
R-62 needs a cost table so the cost-aware selector and the decision evaluation
can use the same numbers in dollars.

## Decision

Add one frozen support object to `bbx/contracts.py`:

```python
ProbeCostTable(costs: tuple[float, ...] = (), currency: str = "unit", source: str = "")
```

`costs` is aligned with `ProbeSpace().probes()`; an empty tuple means uniform
cost 1.0. Costs must be positive finite numbers. `ProbeCostTable.cost(probe)`
and `costs_for(probes)` expose the lookup. The `Probe` fields stay frozen.

`bbx/costs.py` owns the EPA analogue table: probe entry 0/1/2 maps to the
visual/vacuum/mechanical EPA 2024 unit costs `$40.50 / $371.81 / $1,490`
[K11]. The mapping is a labelled analogue, not a claim that a probe is a
service-line excavation. Uniform default behaviour is unchanged.

## Alternatives rejected

| alternative | why not |
|---|---|
| Add `Probe.cost` field | Changes every Probe equality/JSON payload and the frozen `entry/angle/speed` contract. |
| Hard-code costs inside selectors | Duplicates the EPA numbers and makes the evaluation and UI disagree. |
| Leave costs in UI JS only | The evaluation cannot read the same table; R-62 cannot be generated reproducibly. |

## Consequences

- Existing uniform-cost selectors and all earlier RESULTS rows are unchanged.
- Cost-aware EIG can consume `ProbeCostTable.cost`; the UI ladder and the
  generated `expected_cost_to_decision` rows share one source of truth.
- R-42 is resolved as a contract support object; no existing claim dies.

## Supersedes

Nothing.
