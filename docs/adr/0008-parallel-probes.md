# 0008 · Commit a pair of independent probes before observing either result

**Status:** **accepted 2026-12-21 (integrator)** — the contract is landed: `ParallelSimulator` protocol +
`check_parallel_batches(trace)` in `bbx/contracts.py`, tests in `tests/test_contracts.py`. B (sim)
and G (loop/CLI/UI) may now implement against it; the rest of this document is the accepted spec.
**Date:** 2026-12-20
**Owner:** integrator (accepts and lands the contract) · requested by: B

## Context

The leader cut R-22 and directed B to the next task, R-25. Its acceptance explicitly
requires a contract decision before implementation, while keeping the same trace.
`Simulator.run`, `Selection`, and `StepRecord` currently describe one launch.
Simply running the existing adaptive loop twice would let the second choice see
the first result and would not constitute simultaneous probing.

This document is a reviewable proposal published under the leader's main-commit
instruction. Publishing it does not mark the decision accepted. No executable
contracts, simulator methods, or loop behavior change in this proposal.

## Proposed decision

### Physics and interface

- A parallel round contains exactly two independent point-ball launches at the
  same simulated start time against the same immutable `WorldSpec`. There are no
  ball-to-ball collisions or world mutations. This is a software-only experiment.
- Add an optional, runtime-checkable `ParallelSimulator(Simulator, Protocol)` in
  `bbx/contracts.py` with
  `run_parallel(world: WorldSpec, probes: tuple[Probe, Probe]) -> tuple[Observation, Observation]`.
  Existing `Simulator` and `Predictor` signatures remain valid and unchanged.
- B implements this capability on `BoardSimulator` in `bbx/sim.py`. Each result
  must equal the corresponding scalar `run` result exactly, including the timeout
  flag and `[-1, 0, flight_time]` encoding. Order is input order, not exit order.
  Inputs of any arity other than two raise `ValueError` before simulation.
- Duplicate probes are allowed at the physics boundary: their noiseless results
  are equal. The default pair-selection policy chooses distinct probes.
- `simulate_grid(worlds, probes)` keeps its existing world/probe/channel axes.
  The two selected columns already supply both predictions; no flattened
  six-channel observation or additional predictor is introduced.
- Parallel means simultaneous simulated starts and a shared decision boundary.
  It does not promise concurrent CPU execution or a wall-clock speedup.

### Agent and judge boundary

- G adds an opt-in parallel episode path. The existing single-probe path is the
  default. Both `Selection`s are committed before the judge runs either probe.
- For the initial policy, call the existing selector on the unchanged prior
  belief, then again on the same belief with the first probe excluded. Do not
  update the belief, inspect the hidden world, or observe a result between choices.
  Require an allowed probe space with at least two distinct actions.
- This is a pair selected using marginal scores, not a joint-EIG optimizer.
  Keep the two original rationales; never present their sum as joint information.
- After the judge receives the noiseless pair, call `SensorConfig.corrupt` in
  member order using the episode RNG. Noise remains exclusively in that method;
  preserve the existing loop's timeout RNG-alignment convention.
- Apply both posterior updates in member order. The intermediate posterior is a
  serialization detail, not an opportunity to select or launch a new probe.
- Budget counts individual launches. Initially require an even, nonnegative
  launch budget in parallel mode; reject odd budgets rather than inventing a
  hidden final scalar round. A change may occur only between completed rounds:
  reject a `ChangeEvent` whose `at_step` splits a pair before running the episode.

### Trace compatibility

Keep the frozen fields of `Probe`, `Observation`, `Selection`, `StepRecord`, and
`EpisodeTrace`. Store both launches as ordinary adjacent `StepRecord`s and keep
one posterior per record. Add public metadata for the opt-in mode:

```json
{
  "probe_mode": "parallel",
  "probe_batches": [
    {"steps": [1, 2], "selection_after_step": 0},
    {"steps": [3, 4], "selection_after_step": 2}
  ]
}
```

These are schema examples, not measurement results. Every batch has two ordered,
contiguous, existing step IDs, and every parallel step belongs to exactly one
batch. `selection_after_step` names the last observation available when both
choices were made. Empty-budget episodes have empty steps, posteriors and batches.

The UI must animate the two launches together and label the shared selection
boundary. Flight times remain measured from each ball's common launch instant;
do not add one member's flight time to the other. Old scalar replays need no batch
metadata. Existing probe-count and change-latency metrics still count launches,
not parallel rounds. If reporting rounds, add a separately named metric.

## Acceptance to land with the implementation

- I accepts this ADR and lands the optional protocol plus contract tests before
  B or G implement against it. The integrator coordinates executable contract
  changes under the repository's ownership rules; this proposal does not grant B
  permission to edit `bbx/contracts.py`.
- B: `uv run pytest tests/test_sim.py -k parallel -q` covers exact scalar/grid
  agreement for both members, deterministic repetition, swapping pair order,
  duplicate probes, mixed exit/timeout pairs, and invalid arity.
- G: `uv run pytest tests/test_loop.py -k parallel -q` uses spies to prove both
  choices see the same pre-round belief, neither sees hidden features, neither
  result is observed before both choices are fixed, budgets count launches,
  split-batch changes are rejected, and scalar episodes are unchanged.
- Contract/trace tests round-trip `EpisodeTrace` JSON and check batch membership,
  ordering, matching posterior history and the empty-budget case.
- G's proposed integration command is
  `uv run bbx demo --scenario parallel --budget 6 --seed 0`. It must produce a
  trace satisfying the above checks and a replay showing simultaneous launches.
  This command is proposed and does not exist yet.
- Run `uv run pytest -q`, then the existing demo rehearsal after UI integration.
  R-25 remains incomplete until physics, loop, trace and visual acceptance pass.

## Alternatives rejected

| alternative | why |
|---|---|
| Select the second probe after the first result | That is adaptive sequential probing, not a simultaneous pair. |
| Add colliding balls | Changes single-ball physics and requires new coupled predictions and collision rules. |
| Replace `Probe` with a batch or expand `Observation.vector()` | Breaks the existing inference, likelihood and replay seam. |
| Count one pair as one probe | Gives parallel policies twice the measurements at the same reported budget. |
| Claim doubled information or runtime speedup | Neither follows from simultaneous simulated starts. |

## Consequences

- B owns the physics implementation/tests; G owns episode, CLI and UI integration;
  O's belief and selector interfaces remain unchanged.
- Batch metadata adds an invariant that contract/loop tests must enforce even
  though `EpisodeTrace.meta` itself is extensible.
- **Which earlier claims die:** none for the unchanged scalar protocol. Existing
  RESULTS rows do not establish the performance of a parallel policy. Any new
  comparison must be separately generated with the same launch budget, worlds,
  prior and sensor configuration; no numbers are changed by this ADR.
- World grammar, probe space, scalar encoding, non-leak boundary and existing
  published artifacts survive unchanged. R-22 remains cut.
- Still open: integrator acceptance and the allocation of G's integration work.
  No implementation or performance evidence is claimed here.

## Supersedes

Nothing. Adds an optional capability and metadata convention to the frozen seam.
