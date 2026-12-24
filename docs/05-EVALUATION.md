# 05 · Evaluation — what we measure and what would kill a claim

Everything here is a definition. Definitions are frozen: changing one is a contract change (ADR).

## Protocol (identical for every baseline)
- Hidden worlds: `N` worlds drawn by `sample_family(N, rng=default_rng((seed, 0)))`; the **same**
  worlds are used for every baseline (paired comparison).
- Episode seed: `default_rng((seed, i))` for world `i`.
- Budget `B` probes (default 8), the same `ProbeSpace` (27), the same `SensorConfig`, the same
  uniform prior over the family, the same predictor (`BoardSimulator.simulate_grid`).
- Reported as mean over N with a 95 % CI; N ≥ 30 for a quick run; the published RESULTS.md is the
  `--n-worlds 1000` run (R-50; seed 0). The board table carries paired bootstrap 95 % CIs; the
  change table and the counts below it are point estimates (no CI).
- No baseline may use information another does not have. The hidden world is never shown to any of them.
- The change benchmark keeps every injected event in the detected-rate denominator, including 65/1000 seeded changes whose noiseless public response is identical on all allowed probes. Change latency is averaged over detected episodes; recovery probes over episodes that recovered within budget. These are conditional means, not population-wide rates.

## Baselines
| name | rule |
|---|---|
| `random` | a uniform random probe from the probe space (seeded per episode) |
| `fixed` | a fixed cyclic sequence over the 27 probes — no adaptation |
| `map_only` | commits to the single MAP world after each update; the posterior collapses to that world |
| `disagreement` | argmax over probes of the predictive spread of `exit_x` under the posterior |
| `eig` | ours: argmax expected entropy reduction of the posterior (`log2` bits) |

## Metrics
| metric | definition |
|---|---|
| `probes_to_identify` ↓ | first step `k` at which posterior mass on the **true world's equivalence class** ≥ 0.9; if never, `B + 1`. Mean over worlds. Use the class, not the single world — an unidentifiable world can never get 0.9 on its exact index, and that is the correct behaviour |
| `solved@B` ↑ | fraction of worlds reaching that 0.9 mass within the budget |
| `top1_acc` ↑ | fraction where the MAP index lies in the true equivalence class |
| `cf_rmse_x` ↓ | 20 held-out probes (never run in the episode): RMSE of `exit_x / board.width` between the posterior-predictive mean and the noiseless truth |
| `cf_rmse_speed` ↓ | same, for `exit_speed / probe.speed` |
| `cf_coverage` (target 0.90) | fraction of held-out probes whose true value falls in the posterior-predictive 90 % interval |
| `ece` ↓ | expected calibration error (10 bins) of MAP confidence `max_i w_i` against whether MAP ∈ true class |
| `identifiability_rate` | fraction of sampled worlds whose equivalence class (27 probes, noiseless, `atol=1e-6`) has size > 1 — how often the allowed probes *cannot* pin the world down |
| `change_latency` ↓ | probes after the change until the agent flags "model invalid" (scenario `change`) |
| `recovery_probes` ↓ | probes after the flag until posterior mass on the new class ≥ 0.9 |
| `false_alarm_rate` ↓ | fraction of control episodes (no change) where the agent flags invalid |
| `probes_to_decision` | R-52: first step when every mathematically possible observational equivalence class favors the same launch by expected exit-speed utility (timeout = 0). A rounded floating-point posterior zero does not exclude a class. This certifies that no allowed probe can change the action; prior stop = 0, unresolved = B + 1. It replaces R-19's MAP-confidence proxy. |
| `expected_cost_to_decision_usd` | R-62: mean cumulative R-42 EPA-analogue probe cost to reach posterior mass >= 0.90 on the true equivalence class over N<=30 worlds, B probes, seed 0; unresolved episodes are charged the cost actually spent. Entry 0/1/2 map to $40.50/$371.81/$1,490 per pipe [K11]. |

`cf_rmse_*` and `cf_coverage` are the operational meaning of "predicts an unseen intervention". They
are what makes claim C2 more than a posterior-matching exercise.

`bbx demo --scenario ambig` uses a constructed prior restricted to an observationally
equivalent pair from the default family. The loop checks its public predictions and stops
before probing because every allowed launch has the same noiseless response. This demo
does not claim that a full-family Gaussian posterior collapses to that pair exactly.

**Estimand notes (audit A10–A12).** `cf_coverage` is marginal: each of the three channels is scored
separately and the interval is the posterior predictive one, which includes sensor noise while the
held-out target is noiseless (`bbx/belief.py` — the predictive mean and the 90 % interval). `ece`
compares one world's MAP confidence — `max_i w_i`, a single-world quantity — with the binary event
"MAP lies in the true equivalence class"; a correct two-way tie with confidence 0.5 and hit 1 therefore looks underconfident by 0.5. The
column names are `cf_rmse_x` and `cf_rmse_speed` (not `counterfactual_rmse`), and change metrics are
`detected_rate / change_latency / recovery_probes / false_alarm_rate`.

**Learned-row provenance (audit A22).** `bbx eval` reads the saved surrogate and amortised model
metadata for their rows; it does not retrain or time them on the evaluation machine. The surrogate
training draws world–probe pairs with replacement, and its saved speed ratio belongs to the machine
that produced the weights. The SMC evaluator uses a particle count equal to the full candidate
family and the default zero jitter. These rows compare the stated saved models and settings; they
are not fresh training benchmarks or evidence of scaling to a smaller particle budget.

**Amortised holdout distribution (audit A28).** R-18 reserves every tenth world in
canonical family order. That index split is strongly structured: none of the 1,188
training worlds has friction in slot 11, while 110 of 132 holdout worlds do. The
seed-0 evaluation sample has 87 slot-11 worlds among 100 cases. The reported
amortised score measures this shifted holdout and should not be read as a
random-world generalisation estimate.

## RESULTS.md table (generated — never edited by hand)
```
| baseline      | probes_to_identify ↓ | solved@B | top1_acc | cf_rmse_x ↓ | cf_rmse_speed ↓ | cf_coverage | ece ↓ |
|---------------|----------------------|----------|----------|-------------|-----------------|-------------|-------|
| random        |                      |          |          |             |                 |             |       |
| fixed         |                      |          |          |             |                 |             |       |
| map_only      |                      |          |          |             |                 |             |       |
| disagreement  |                      |          |          |             |                 |             |       |
| eig (ours)    |                      |          |          |             |                 |             |       |
```
Plus: `identifiability_rate` line, a `change` table (latency / recovery / false alarms), and the
`--all` ablation table (R-20). The header of RESULTS.md records `seed`, `N`, `B`, the family
config, and the bbx version, so a reader can tell two runs apart.

## Kill criteria — what falsifies a claim (write it down, then accept it)
| # | Observation | What we do |
|---|---|---|
| K1 | `eig` ≈ `random` on `probes_to_identify` (95 % CIs overlap) | drop the "fewer probes" wording from the claim; the demo becomes the identifiability + change story; the write-up reports the negative result |
| K2 | `identifiability_rate` ≈ 0 — every world is a singleton under the 27 probes | the C3 beat is vacuous. Find a probe space / sensor mask that *does* create ambiguity (this is a legitimate design parameter, not cheating — state it) or cut C3 from the demo |
| K3 | posterior and `map_only` have the same `cf_rmse_x` and `cf_rmse_speed` within CI | "keeping multiple worlds buys nothing here" — say it, and re-scope C2 to identifiability only |
| K4 | `false_alarm_rate` high or latency > 3 probes | change detection is noise, not signal — tune the threshold or cut the beat from the 90-second script (never fake it) |

The point of K1–K4 is that each claim has an experiment that could kill it *before* a judge sees it.
A claim whose kill criterion never fired is reported with the criterion beside it.

## Commands
```
uv run bbx eval --n-worlds 50 --budget 8 --seed 0 --out $TMP/results.md   # quick check — scratch --out, never the published file (A16)
uv run bbx eval --n-worlds 1000 --budget 8 --seed 0 --all --out docs/RESULTS.md   # published R-50 protocol
uv run bbx eval --domain resistors --all --out $TMP/results.md   # R-21 section only — keep --all and a scratch --out (A16)
uv run bbx advise --scenario ambig                           # R-12
uv run bbx demo --scenario {mini,ambig,change,all} --seed 0  # R-06 … R-15
```

`bbx report-check` is the release integrity gate for a complete `--all` report: it
checks the signed file, the Brief's quoted metrics (including all four C4 fields),
the board, resistor, forecast-ablation and oracle sections, and matching seed,
episode count and budget across domains. `bbx reproduce` is the separate byte-for-byte
regeneration check.
