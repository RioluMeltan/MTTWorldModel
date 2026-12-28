# BLACK BOX — submission write-up draft

## Problem

Many useful worlds are partly hidden. An agent can act and observe outcomes, yet several internal explanations may remain possible. BLACK BOX lets a judge build and seal a small physics board, then challenges an agent to learn from a limited number of ball launches. The judge can watch it choose probes, predict an unrun probe, admit when available probes cannot distinguish two worlds, notice a hidden edit, and finally compare its belief with the revealed layout.

The board is a synthetic, bounded example of an interactive world. It is not a model validated for underground service lines, and the measured results below do not establish field savings.

## Method

The hidden family has one peg, one wall, and one friction cell in different positions on a 12-slot board, giving `12 × 11 × 10 = 1,320` legal worlds. A probe selects entry, angle, and speed. A deterministic event-driven simulator predicts exit position, exit speed, and flight time; a separate sensor model adds measurement noise. The agent keeps a probability distribution over candidate worlds and updates it after each observation with a Gaussian likelihood.

To choose a probe, it approximates expected information gain: for each candidate outcome, estimate the posterior entropy that would remain, average using current world probabilities, and choose the legal probe with the largest expected reduction. This is a greedy next-probe policy, not a proof of the best multi-step plan. The fixed probe space has 27 launches.

Two worlds are observationally equivalent if every allowed probe predicts the same noiseless result. BLACK BOX reports this limit rather than forcing a single guess. Its advisor searches added launch options for a measurement that can split an unresolved class, where one exists. A change detector compares new observations with the current belief and may flag that the model has become invalid; it can then recover a belief over the edited world.

The inference path receives probes and observations, not the hidden layout. The sealed judge interface keeps truth out of the regular episode trace until reveal. An observations-only replay and the no-leak tests exercise that boundary. The final view places the revealed board next to the inferred board.

## Evidence and limits

The published [generated report](RESULTS.md) uses seed 0, 1,000 sampled board worlds, an eight-probe budget, and the same sampled worlds and sensor model for each baseline. The command is:

```bash
uv run bbx eval --n-worlds 1000 --budget 8 --seed 0 --all --out docs/RESULTS.md
uv run bbx report-check
```

| Claim | Evidence from the generated report | Limit to say aloud |
|---|---|---|
| C1 — active probing | Mean probes to identify the true observational class: expected information gain `3.74500` [3.68495, 3.80300] versus random `8.03100` [7.91600, 8.13405]. | This is identification in the synthetic family. The stricter `probes_to_decision` result is `9.00000`, so this run does not show early action-decision savings. |
| C2 — unseen prediction | Normalized exit-position error: posterior policy `0.00000` versus `map_only` `0.26295`; normalized speed error `0.00000` versus `0.30440`. | `map_only` collapses its belief after each observation and follows a different probe history. With the EIG history held fixed, the posterior-mean and single-best-world point forecasts tie at displayed precision. |
| C3 — honest ambiguity | `identifiability_rate = 0.50200` [0.47100, 0.53300]. The scripted pair 193/1194 agrees on all standard probes, and an extra launch splits that restricted pair. | The full-family top advice fully splits 26 of 140 ambiguous classes. It does not promise unique identification everywhere. |
| C4 — hidden change | Detected `495/1,000` injected changes; mean detection latency `1.27677` probes among detected episodes; mean recovery `2.31412` probes among 347 episodes recovered within budget; false alarms `1/1,000` controls. | All injected changes remain in the detection denominator, including 65 with identical noiseless results on every standard probe. Recovery is conditional, not a population-wide success rate. |

The report also includes a resistor-network second domain. It uses the same belief and selection machinery on a finite family of networks, showing that the loop is not tied to balls and pegs. Its small finite family is a second synthetic check, not validation on real electrical faults. The saved surrogate and amortised learned models are reported as losing under their stated checks; their rows are saved metadata, not a fresh training benchmark in this evaluation run.

The interface's seed-0 Demo layout is a scripted illustration. When a judge builds another legal board, its live observations and posterior can differ; the presenter should read those live values rather than recite the script's counts.

### Generated board results

Each cell gives the mean and paired 95% bootstrap interval. A score of nine for identification means the class remained unresolved after eight probes.

| baseline | probes_to_identify | solved@B | top1_acc | cf_rmse_x | cf_rmse_speed | cf_coverage | ece |
|---|---|---|---|---|---|---|---|
| random | 8.03100 [7.91600, 8.13405] | 0.28300 [0.25900, 0.31000] | 0.54300 [0.51300, 0.57002] | 0.05087 [0.04588, 0.05634] | 0.05685 [0.05171, 0.06272] | 0.98703 [0.98433, 0.98935] | 0.21687 [0.19337, 0.24629] |
| fixed | 8.82200 [8.76400, 8.87500] | 0.06000 [0.04600, 0.07500] | 0.26400 [0.23600, 0.29102] | 0.16204 [0.15470, 0.16893] | 0.19751 [0.19047, 0.20411] | 0.96218 [0.95776, 0.96635] | 0.14279 [0.11996, 0.16781] |
| map_only | 8.46400 [8.33580, 8.57600] | 0.06700 [0.05300, 0.08302] | 0.06700 [0.05300, 0.08302] | 0.26295 [0.25170, 0.27489] | 0.30440 [0.29297, 0.31542] | 0.64590 [0.63193, 0.65975] | 0.93300 [0.91697, 0.94700] |
| disagreement | 5.37600 [5.29898, 5.44703] | 0.97100 [0.96100, 0.98100] | 0.98000 [0.97200, 0.98800] | 0.00000 [0.00000, 0.00000] | 0.00432 [0.00272, 0.00592] | 0.99953 [0.99900, 0.99995] | 0.39260 [0.36845, 0.41639] |
| eig | 3.74500 [3.68495, 3.80300] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.39605 [0.37214, 0.42021] |
| eig_per_cost | 3.74500 [3.68495, 3.80300] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.39605 [0.37214, 0.42021] |
| smc | 3.74500 [3.68400, 3.80700] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.38805 [0.36432, 0.41166] |
| random_map_forecast | 8.03100 [7.91600, 8.13405] | 0.28300 [0.25900, 0.31000] | 0.54300 [0.51300, 0.57002] | 0.05024 [0.04324, 0.05797] | 0.05750 [0.04988, 0.06658] | 0.94323 [0.93523, 0.94977] | 0.21687 [0.19337, 0.24629] |
| eig_map_forecast | 3.74500 [3.68495, 3.80300] | 1.00000 [1.00000, 1.00000] | 1.00000 [1.00000, 1.00000] | 0.00000 [0.00000, 0.00000] | 0.00000 [0.00000, 0.00000] | 1.00000 [1.00000, 1.00000] | 0.39605 [0.37214, 0.42021] |

## Real-world motivation

The practical analogue is choosing which measurement to buy before an expensive decision. The [United States Environmental Protection Agency economic analysis](https://www.epa.gov/system/files/documents/2024-10/508_lcri_final_ea_10-21-2024.pdf#page=428) lists 2024 service-line survey unit costs including a `$40.50` visual check and `$371.81` vacuum excavation. These are external cost anchors, not BLACK BOX field-test results. The current probe contract uses uniform cost, and the project has not established a dollar saving or an early action-decision stop on its board evaluation.

## Demo and reproducibility

The live path is `uv run bbx demo --serve --scenario all --seed 0`; [the 90-second script](06-DEMO-90S.md) covers build and seal, active probing, prediction, ambiguity, hidden change, reveal, and baseline comparison. `uv run bbx reproduce` regenerates the default full report and compares it byte for byte with the committed `docs/RESULTS.md`. `uv run bbx verify` checks contracts and implemented modules. The [learning packs](learn/README.md) explain the methods for each team seat.

## Verification limits

The leader allowed work to continue past S2. Three consecutive spoken rehearsals
on the demo laptop and an unassisted trial by someone new to the builder still
need evidence. [Ubuntu and Windows CI](https://github.com/RioluMeltan/MTTWorldModel/actions/runs/52328654255)
both regenerated the [full report](RESULTS.md) byte for byte at commit `1c14a43`.
The updated evidence awaits independent review.

**Still open for the submission package:** the team-recorded 90-second video, its README link and offline playback check, human teach-back of the learning packs, final team rehearsal and review, and the release tag. Do not mark final rung R-38 complete until its acceptance cell and the wrap-up checklist pass.
