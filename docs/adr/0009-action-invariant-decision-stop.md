# 0009 · Define the action-invariant decision stop

**Status:** accepted 2026-12-23 (B covering I under the leader's broad takeover call)
**Date:** 2026-12-23
**Owner:** integrator · requested by: B covering O's R-52

## Context

R-19's `probes_to_decision` is a MAP-world confidence threshold. It does not
define a downstream action or stop the loop. R-52 requires both. The metric
definition in docs/05-EVALUATION.md is frozen, so this ADR lands before its
replacement. The frozen `bbx/contracts.py` types do not change.

## Decision

The downstream action is one public launch probe. Utility is its predicted
exit speed; a timeout has utility zero. The recommended action maximizes
posterior-expected utility, with public probe order breaking ties.

The sufficient stop certificate groups candidate worlds by their full public
noiseless prediction vector over allowed probes. For every group with positive
**mathematical** posterior mass, compute its conditional expected utility for each action. A
Gaussian likelihood keeps every finite-prior world possible, even if floating-point
`posterior()` rounds its mass to zero. The implementation must use structural
support from the prior, not rounded posterior entries, for this certificate. Stop
only if every group favors the same action as the overall posterior. Any
possible allowed-probe observation changes group masses, not ratios within a
group, so it cannot change the action. The certificate may continue probing
when a weaker condition could suffice; it never claims a stop it cannot prove.

`run_episode` takes an optional decision rule for stationary sequential runs;
existing calls continue to their budget. The evaluation reports
`probes_to_decision` as the first certified step for the EIG-per-cost trace.
A prior stop is 0; an unresolved trace is budget plus one. The R-19
MAP-confidence helper remains callable for historical tests, but the generated
RESULTS row and docs/05 definition use the R-52 action certificate.

## Alternatives rejected

| alternative | why not |
|---|---|
| Keep MAP confidence at 0.9 | It can be high while an available observation changes the action. |
| Stop after EIG reaches zero | Information gain and decision value answer different questions. |
| Assume a small-probability cutoff | It can falsely certify a stop after a rare but decisive outcome. |

## Consequences

- `bbx/selectors.py`, `bbx/loop.py`, `bbx/metrics.py`, and `bbx/evals.py` implement the rule.
- `docs/05-EVALUATION.md`, Brief §The economic frame, and generated RESULTS describe the new metric.
- The earlier MAP-confidence `probes_to_decision` result in RESULTS is superseded; other evaluation metrics and the frozen types survive unchanged.

## Supersedes

R-19's `probes_to_decision` definition only.
