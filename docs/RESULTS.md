# BLACK BOX evaluation

seed=0  N=100  B=8  bbx=0.0.1  worlds=1320

Family configuration `FamilyConfig(board=Board(width=12.0, height=8.0, cols=4, rows=3, margin=0.0), n_pegs=1, n_walls=1, n_friction=1, peg_radius=0.45, wall_half=0.9, friction_mu=0.35)`

Means over worlds with paired 95% bootstrap intervals (1,000 resamples). ECE uses all worlds and is recomputed per resample.

| baseline | probes_to_identify | solved@B | top1_acc | cf_rmse_x | cf_rmse_speed | cf_coverage | ece |
|---|---|---|---|---|---|---|---|
| random | 8.12000 [7.77000, 8.43000] | 0.28000 [0.19000, 0.37000] | 0.52000 [0.42000, 0.62000] | 0.05170 [0.03589, 0.06785] | 0.06652 [0.04799, 0.08767] | 0.98933 [0.98083, 0.99600] | 0.18116 [0.11960, 0.27567] |
| fixed | 8.88000 [8.78000, 8.96000] | 0.07000 [0.02975, 0.13000] | 0.27000 [0.19000, 0.36025] | 0.16134 [0.13873, 0.18442] | 0.19555 [0.17188, 0.21790] | 0.95317 [0.93916, 0.96683] | 0.15477 [0.08826, 0.22796] |
| map_only | 8.36000 [7.88000, 8.76000] | 0.08000 [0.03000, 0.14000] | 0.08000 [0.03000, 0.14000] | 0.25226 [0.21569, 0.28893] | 0.29403 [0.25764, 0.33083] | 0.65917 [0.61333, 0.70417] | 0.92000 [0.86000, 0.97000] |
| disagreement | 5.16000 [4.96000, 5.36000] | 0.98000 [0.95000, 1.00000] | 0.98000 [0.95000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00287 [0.00000, 0.00726] | 1.00000 [1.00000, 1.00000] | 0.36671 [0.29010, 0.44817] |
| eig | 3.66000 [3.48000, 3.83000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.37755 [0.30145, 0.45919] |
| eig_per_cost | 3.66000 [3.48000, 3.83000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.37755 [0.30145, 0.45919] |
| smc | 3.68000 [3.50000, 3.85025] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.36921 [0.29482, 0.44898] |
| random_map_forecast | 8.12000 [7.77000, 8.43000] | 0.28000 [0.19000, 0.37000] | 0.52000 [0.42000, 0.62000] | 0.05008 [0.02806, 0.07294] | 0.06452 [0.03815, 0.09303] | 0.93633 [0.91466, 0.95750] | 0.18116 [0.11960, 0.27567] |
| eig_map_forecast | 3.66000 [3.48000, 3.83000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.37755 [0.30145, 0.45919] |

identifiability_rate = 0.48000 [0.38000, 0.58000]

MAP-only uses EIG and collapses to its MAP after each observation. Fixed cycles through the public probe order.

Each world uses 20 shared unseen probes, repeating shuffled cycles when necessary. RMSE is normalized by board width or launch speed. Coverage averages the marginal 90% intervals across all three noiseless channels.

## change

Change at step 4; control is the same episode without a change event.

| change scenario | detected_rate | change_latency | recovery_probes | false_alarm_rate |
|---|---|---|---|---|
| change vs control | 0.52000 | 1.32692 | 2.25000 | 0.00000 |

## surrogate

MLP trained on 50000 simulator pairs; held-out 100 worlds; required channel RMSE <= 2x sensor sigma (0.1, 0.1, 0.06).

| surrogate metric | speedup | heldout_rmse_x | heldout_rmse_speed | heldout_rmse_time | accuracy_ok | verdict |
|---|---|---|---|---|---|---|
| surrogate | 7.0970x | 0.97134 | 0.34979 | 0.68097 | False | losing |

## cost / value of information

Selector `eig_per_cost` uses uniform probe cost 1.0 because the frozen contract has no
probe-cost field (heterogeneous costs are parked as R-42); the anchor arithmetic is
`net VOI = E[decision improvement] - acquisition cost`, with dollar anchors deferred to R-27.

| cost metric | value |
|---|---|
| probes_to_decision | 6.08000 |

## amortised posterior

Fixed-probe histories, 100 held-out worlds; 10000 training episodes.

| posterior | top1_acc | ece |
|---|---|---|
| ExactBelief | 0.27000 | 0.15477 |
| Amortised | 0.00000 | 0.96597 |

Amortised posterior verdict: losing.

## Forecast ablations

Rows ending in `_map_forecast` use only the most likely world for unseen probe predictions. Each shares its parent row’s observations, posterior and held-out probes, so identification and calibration scores stay the same. The `map_only` baseline collapses the belief after every observation.

## Resistors

seed=0  N=100 episodes  B=8  bbx=0.0.1  networks=12  terminal classes=9

Six terminals, chain, ring, star and equivalent mesh. Edge resistances are 0.2, 0.35 and 0.5 kΩ, multiplied by six for the mesh. Seeded permutations repeat with independent episode noise. Paired 95% bootstrap intervals resample episodes, not distinct topologies (1,000 resamples).

Drive from nodes 0–2 to nodes 3–5 at 2, 3 or 4 mA. Observe nodes 0–2 relative to the return. Held-out errors use node 0 voltage divided by 12 V and node 1 voltage divided by drive current (kΩ). Coverage uses all three channels.

| resistor baseline | probes_to_identify | solved@B | top1_acc | cf_rmse_V0_full_scale | cf_rmse_V1_per_mA_kΩ | cf_coverage | ece |
|---|---|---|---|---|---|---|---|
| resistors/random | 1.01000 [1.00000, 1.03000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.25000 [0.20000, 0.30000] |
| resistors/fixed | 1.03000 [1.00000, 1.07000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.25000 [0.20000, 0.30000] |
| resistors/map_only | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] |
| resistors/disagreement | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.25000 [0.20000, 0.30000] |
| resistors/eig | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.25000 [0.20000, 0.30000] |
| resistors/eig_per_cost | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.25000 [0.20000, 0.30000] |
| resistors/smc | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.25000 [0.20000, 0.30000] |
| resistors/random_map_forecast | 1.01000 [1.00000, 1.03000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.25000 [0.20000, 0.30000] |
| resistors/eig_map_forecast | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.25000 [0.20000, 0.30000] |

resistors/identifiability_rate = 0.50000 [0.40000, 0.60000]

## optimal-policy oracle

Offline, uniform prior over a seeded sample of the public board family. The search enumerates adaptive probe trees over all 27 public probes; observations are noiseless and grouped at atol=1e-6. Success means identifying the full-probe equivalence class. An unresolved leaf scores B+1 probes. Greedy EIG is exact entropy of noiseless outcomes, not the deployed Gaussian-noise selector.

| seed | N | B | greedy EIG mean probes | optimal mean probes | gap % |
|---|---|---|---|---|---|
| 0 | 60 | 3 | 2.366667 | 2.216667 | 6.7669 |
| 1 | 60 | 3 | 2.200000 | 2.183333 | 0.7634 |
<!-- sha256: dbf31eb1aece24e6a0ed88a7e16a979c586cf9704f1a894ad8aa2f27d4fef665 -->
