# BLACK BOX evaluation

seed=0  N=50  B=8  bbx=0.0.1  worlds=1320

Family configuration `FamilyConfig(board=Board(width=12.0, height=8.0, cols=4, rows=3, margin=0.0), n_pegs=1, n_walls=1, n_friction=1, peg_radius=0.45, wall_half=0.9, friction_mu=0.35)`

Means over worlds with paired 95% bootstrap intervals (1,000 resamples). ECE uses all worlds and is recomputed per resample.

| baseline | probes_to_identify | solved@B | top1_acc | cf_rmse_x | cf_rmse_speed | cf_coverage | ece |
|---|---|---|---|---|---|---|---|
| random | 7.94000 [7.38000, 8.40050] | 0.30000 [0.18000, 0.42000] | 0.72000 [0.60000, 0.84000] | 0.04787 [0.03023, 0.06817] | 0.05976 [0.03755, 0.08717] | 0.99200 [0.98100, 1.00000] | 0.37973 [0.26134, 0.50215] |
| fixed | 8.76000 [8.56000, 8.92000] | 0.12000 [0.04000, 0.22000] | 0.40000 [0.26000, 0.54000] | 0.14509 [0.11323, 0.17960] | 0.17314 [0.14403, 0.20254] | 0.96267 [0.94299, 0.97800] | 0.22752 [0.12106, 0.33526] |
| map_only | 7.40000 [6.44000, 8.20000] | 0.20000 [0.10000, 0.32000] | 0.20000 [0.10000, 0.32000] | 0.22364 [0.16443, 0.28468] | 0.24052 [0.18525, 0.29739] | 0.71233 [0.64599, 0.77602] | 0.80000 [0.68000, 0.90000] |
| disagreement | 5.36000 [4.98000, 5.78000] | 0.92000 [0.84000, 0.98000] | 0.98000 [0.94000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00760 [0.00021, 0.01633] | 1.00000 [1.00000, 1.00000] | 0.38810 [0.28648, 0.49410] |
| eig | 3.48000 [3.24000, 3.74000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.38143 [0.27781, 0.49178] |
| random_map_forecast | 7.94000 [7.38000, 8.40050] | 0.30000 [0.18000, 0.42000] | 0.72000 [0.60000, 0.84000] | 0.03727 [0.01184, 0.06922] | 0.04048 [0.01039, 0.07614] | 0.96267 [0.93367, 0.98767] | 0.37973 [0.26134, 0.50215] |
| eig_map_forecast | 3.48000 [3.24000, 3.74000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.38143 [0.27781, 0.49178] |

identifiability_rate = 0.48000 [0.36000, 0.62000]

MAP-only uses EIG and collapses to its MAP after each observation. Fixed cycles through the public probe order.

Each world uses 20 shared unseen probes, repeating shuffled cycles when necessary. RMSE is normalized by board width or launch speed. Coverage averages the marginal 90% intervals across all three noiseless channels.

## change

Change at step 4; control is the same episode without a change event.

| change scenario | detected_rate | change_latency | recovery_probes | false_alarm_rate |
|---|---|---|---|---|
| change vs control | 0.60000 | 1.23333 | 2.52381 | 0.00000 |

## Forecast ablations

Rows ending in `_map_forecast` use only the most likely world for unseen probe predictions. Each shares its parent row’s observations, posterior and held-out probes, so identification and calibration scores stay the same. The `map_only` baseline collapses the belief after every observation.

## Resistors

seed=0  N=50 episodes  B=8  bbx=0.0.1  networks=12  terminal classes=9

Six terminals, chain, ring, star and equivalent mesh. Edge resistances are 0.2, 0.35 and 0.5 kΩ, multiplied by six for the mesh. Seeded permutations repeat with independent episode noise. Paired 95% bootstrap intervals resample episodes, not distinct topologies (1,000 resamples).

Drive from nodes 0–2 to nodes 3–5 at 2, 3 or 4 mA. Observe nodes 0–2 relative to the return. Held-out errors use node 0 voltage divided by 12 V and node 1 voltage divided by drive current (kΩ). Coverage uses all three channels.

| resistor baseline | probes_to_identify | solved@B | top1_acc | cf_rmse_V0_full_scale | cf_rmse_V1_per_mA_kΩ | cf_coverage | ece |
|---|---|---|---|---|---|---|---|
| resistors/random | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.26000 [0.19000, 0.32000] |
| resistors/fixed | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.26000 [0.19000, 0.32000] |
| resistors/map_only | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] |
| resistors/disagreement | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.26000 [0.19000, 0.32000] |
| resistors/eig | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.26000 [0.19000, 0.32000] |

resistors/identifiability_rate = 0.52000 [0.38000, 0.64000]

All methods reached the true terminal class on the first probe in every episode. This run cannot establish a probe-count advantage.

<!-- sha256: 60a9a50490fbe09518872bda4f661ece401434c38cec93e33eb98e1d1cf75ed0 -->
