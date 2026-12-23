# Glossary — the words this repo uses, defined once

| term | meaning here |
|---|---|
| **world** | `WorldSpec`: the hidden features inside the box. The judge's secret. |
| **family** | the set of allowed worlds (the grammar, `bbx/family.py`); default 1 320 |
| **slot** | one cell of the 4 × 3 lattice a feature can occupy |
| **feature** | `peg` (circle), `wall` (square block), `friction` (speed decay cell) |
| **probe** | `Probe`: entry, angle, speed. One ball. One unit of budget. |
| **probe space** | the 27 probes the judge allows; it is what "available to me" means |
| **observation** | 3-vector `[exit_x, exit_speed, flight_time]` + `timeout`; the only thing the agent sees |
| **noiseless prediction** | the `(W, P, 3)` array from `simulate_grid`; the same encoding, no noise |
| **belief** | posterior distribution over candidate worlds plus the candidate set |
| **entropy** | Shannon entropy of the posterior, in bits (`log2`); the selector's objective is to reduce it |
| **EIG** | expected information gain: `E_w[ H(belief) − H(belief \| y_a) ]` for a candidate probe `a` |
| **equivalence class** | worlds that produce identical noiseless answers on every probe in the space (`atol=1e-6`) |
| **identifiability** | whether the observations + allowed probes can pin the world down; a class of size > 1 means it cannot |
| **"no probe separates them"** | the agent's public statement that its remaining class is an equivalence class, not ignorance |
| **sensor advice** | a ranked added observation (sensor position / probe type) that would split the class |
| **counterfactual** | the prediction for a probe **not yet executed**, made before the simulator runs it |
| **MAP** | maximum a posteriori: the single most likely world index |
| **map_only baseline** | an agent that collapses to the MAP world after every update (the "parallel worlds don't help" control) |
| **calibration / ECE** | whether confidence `max_i w_i` matches accuracy across 10 bins |
| **probes_to_identify** | first step where posterior mass on the true equivalence class ≥ 0.9 (else B+1) |
| **change event** | `ChangeEvent`: a secret edit of the hidden world after step `at_step` |
| **detection latency** | probes between the change and the "model invalid" flag |
| **false alarm** | a "model invalid" flag in a control episode with no change |
| **SMC / ESS** | sequential Monte Carlo over worlds; effective sample size for resampling (R-16) |
| **S1 / S2 / S3** | ship lines: core loop / the 90 s demo / claims backed by rows in RESULTS.md |
| **rung** | one unit of work in `docs/03-LADDER.md`: id, owner, deps, acceptance test |
