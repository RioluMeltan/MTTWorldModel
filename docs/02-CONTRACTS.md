# 02 · Contracts — ownership and the seam

`bbx/contracts.py` is the executable contract (its tests are `tests/test_contracts.py`). This file
explains it and says who owns what.

## Ownership map

Seats (renamed 17 Dec, ADR-0005): `O` opencode · `G` generalist (`codex-a`) · `B` physics (`codex-b`) · `I` integrator (docs only, no code).

| Path | Owner | Rungs |
|---|---|---|
| `bbx/loop.py` `bbx/metrics.py` `bbx/evals.py` `bbx/cli.py` `bbx/ui/**` `tests/test_loop.py` `tests/test_metrics.py` `tests/fixtures/**` | **G** (generalist, codex-a) | R-06, R-07, R-08, R-09, R-14, R-15, R-20, R-24, R-27, R-28…37 · also `tests/test_ui.py` |
| `bbx/belief.py` `bbx/selectors.py` `bbx/identify.py` `bbx/smc.py` `bbx/surrogate.py` `bbx/amortized.py` `tests/test_belief.py` `tests/test_selectors.py` `tests/test_identify.py` | **O** (opencode seat, the user's machine) | R-03, R-05, R-10\*, R-11, R-12, R-16, R-17, R-18, R-19, R-26, R-39 · also `tests/test_smc.py` `tests/test_surrogate.py` `tests/test_amortized.py` `tests/test_voi.py` `bbx/surrogate_weights.npz` `bbx/amortized_weights.npz` |
| `bbx/sim.py` `bbx/family.py` `bbx/changes.py` `bbx/resistors.py` `tests/test_sim.py` `tests/test_family.py` `tests/test_changes.py` | **B** (physics, codex-b) | R-01, R-02, R-04, R-13\*, R-21, R-23, R-25 |
| `bbx/contracts.py` `bbx/verify.py` `tests/test_contracts.py` `tests/test_boot.py` `docs/**` `prompts/**` `.agents/skills/**` `knowledge/**` | **I** integrator — writes no code; contract edits land only through an ADR | R-00 |
| `docs/AUDIT.md` `progress/auditor.md` + docs text edits (typos, wording, broken links, small clarifications) | **A** auditor (added 21 Dec) — independent check, links, small details | R-45 |
| `progress/<each own>` | each seat appends to its own | — |
| `docs/03-LADDER.md` | each seat edits **only the Status cell of its own row** (and the STATE line when closing a stage) | — |
| `docs/RESULTS.md` (generated) | the seat that runs `uv run bbx eval` — the one carve-out from `docs/**`; regenerated, never hand-edited | R-07, R-20 |

\* shared rungs: the owner column names who writes the code; G wires the loop/UI side. I maintains integration docs and merges; only the leader calls cuts.
**Nobody** but its owner edits a file; readers may import anything. If you need a change in
something you do not own, write an ADR (template in `docs/adr/`) and message the integrator; the
integrator lands it on `main` first, then you rebase.

## The seam — five objects, four protocols

| Object | Meaning | Frozen fields |
|---|---|---|
| `Board` | geometry: 12 × 8, 4 × 3 slots, y grows downward | `width height cols rows margin` |
| `Feature` | one hidden object: `peg` / `wall` / `friction`, slot, kind-specific `param` | `kind slot param` |
| `WorldSpec` | the hidden world: a tuple of features (+ a label for display) | `features label` |
| `Probe` | one allowed action: entry, angle (deg from straight down, + = right), speed | `entry angle speed` |
| `Observation` | what the sensor returns: exit_x, exit_speed, flight_time, timeout | `exit_x exit_speed flight_time timeout` |

And the support objects: `ProbeSpace` (the 27 allowed probes, defines what the judge can ask),
`ProbeCostTable` (optional R-42 heterogeneous probe-cost map aligned with `ProbeSpace().probes()`;
empty = uniform cost 1.0), `SensorConfig` (noise σ per channel + which channels are observed;
`corrupt()` is the only noise model), `Selection` (chosen probe + rationale dict), `StepRecord`, `EpisodeTrace` (the only thing
the UI/evaluator reads), `ChangeEvent`, and `GridSpec` (documents the predictor array shape).

| Protocol | Method(s) | Implemented by |
|---|---|---|
| `Predictor` | `__call__(worlds, probes) -> ndarray (W, P, 3)` | `BoardSimulator.simulate_grid` (bound method) |
| `Simulator` | `run(world, probe) -> Observation`; `simulate_grid(...)` | `bbx/sim.py` (B) |
| `Belief` | `worlds`, `posterior()`, `entropy()`, `update(probe, obs, sensor)`, `map_index()` | `bbx/belief.py` (O) |
| `Selector` | `name`, `select(belief, probes, sensor, predictor) -> Selection` | `bbx/selectors.py` (O) |
| `ParallelSimulator` | **optional** (ADR-0008, R-25): `run_parallel(world, (probe, probe)) -> (Observation, Observation)` — input order, exactly the scalar `run` results; a `Simulator` without it stays valid | `BoardSimulator` once B lands R-25 |

Parallel mode (ADR-0008) adds no new trace object: `EpisodeTrace.meta` carries `probe_mode: "parallel"`
and `probe_batches: [{steps: [a, a+1], selection_after_step: a-1}, ...]`; `check_parallel_batches(trace)`
in `bbx/contracts.py` enforces the invariant (every step exactly once, ordered contiguous pairs,
`selection_after_step` = last observation before the pair, one posterior per step). A scalar trace
carries none of this.

`Predictor` is what makes the seam cheap: the same array drives the likelihood (for a given world,
the predicted vector of a probe), and the learned-surrogate rung later swaps the implementation
without touching the selectors.

## Encoding rules (the part agents get wrong)
- `y` grows **downward**: top edge `y=0` is the entry, bottom edge `y=height` is the exit.
- `Probe.angle` is degrees from straight down, **positive steers right**;
  `Probe.launch_velocity()` = `(speed·sin, speed·cos)` — use it, do not re-derive.
- Observation 3-vector = `[exit_x, exit_speed, flight_time]`.
  A **timeout** (ball stuck) is encoded `exit_x = -1.0, exit_speed = 0.0, flight_time = last t`.
  The same encoding is used inside the `(W, P, 3)` predictor array.
- Likelihood = independent normals on the **masked** channels using `SensorConfig.sigma()`.
  A channel with `observe=False` contributes nothing to the likelihood.
- `exit_bin()` is for display only; it is not part of the observation.
- Determinism: same `(world, probe)` → same `Observation`. Noise enters only through
  `SensorConfig.corrupt(obs, board, rng)`.

## World grammar (owned by B, read by everyone)
`FamilyConfig` (board, `n_pegs=1`, `n_walls=1`, `n_friction=1`, `peg_radius=0.45`, `wall_half=0.9`,
`friction_mu=0.35`) → `enumerate_family(cfg)` (1 320 canonical worlds for the default),
`sample_family(n, cfg, rng)`, `log_prior(worlds)`. A world is a tuple of features on **distinct**
slots. Changing the grammar changes the hypothesis space and therefore every number — it is a
contract change and needs an ADR.

## How to change a contract
1. Copy `docs/adr/0000-template.md` to `docs/adr/NNNN-<slug>.md`; fill Decision / Alternatives /
   Consequences; name which earlier claims die.
2. Open a PR that contains only the ADR + `bbx/contracts.py` + `tests/test_contracts.py` edits.
3. The integrator merges; everyone `git pull --rebase` before continuing.
4. If the change touches the world grammar or the probe space, add a line to
   `docs/08-OPEN-QUESTIONS.md` and expect the numbers in RESULTS.md to move — re-run `bbx eval`.
