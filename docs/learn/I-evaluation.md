# BLACK BOX: how to challenge the claims

This learning pack explains the evaluation contract. It is a draft for the integrator's teach-back, not evidence that a human has performed that teach-back. The board results are synthetic and belong to a bounded family of hidden layouts.

**Contents:** 1 Frozen metric definitions; 2 The four kill criteria; 3 Claim to command to row; Answer without notes.

## 1. Frozen metric definitions

A **metric** is a rule for turning experiment outcomes into a number. Its denominator, units, and treatment of failures are part of the rule. Freezing those choices before comparing strategies prevents a result from changing meaning after it is seen. A **confidence interval** is a range computed from repeated samples to show uncertainty around an estimated mean; it does not guarantee that any one new episode will fall inside the range.

For the board, the same 1,000 sampled worlds, eight-probe budget, 27 legal probes, sensor settings, and seed 0 are used for each strategy. The primary identification metric is the first probe count at which the agent assigns at least 90 percent probability to the true world's *observational equivalence class*. An equivalence class contains worlds that make the same noiseless predictions for all 27 legal probes. If the agent does not reach the threshold within eight probes, the score is nine. It would be unfair to require 90 percent on one exact world when an observationally identical twin exists.

**Worked example.** The generated board table reports mean `probes_to_identify` of `3.74500` for expected-information-gain selection and `8.03100` for random selection. The random row includes episodes scored as nine when they were unsolved after the eight-probe budget. The paired 95 percent bootstrap intervals are `[3.68495, 3.80300]` and `[7.91600, 8.13405]`. They come from the same sampled world set, so the comparison controls for world difficulty.

Other frozen outcomes answer different questions: `cf_rmse_x` and `cf_rmse_speed` measure error on unrun probes; `cf_coverage` checks whether held-out truth falls in a predicted 90 percent interval; expected calibration error compares confidence with observed frequency; `identifiability_rate` counts worlds with an ambiguous twin. For changes, detection rate uses **all** injected changes; latency uses detected episodes; recovery mean uses episodes recovered within budget; false-alarm rate uses no-change controls. These denominators must be stated whenever the numbers are quoted.

**Check yourself.**

1. What score does an unsolved eight-probe episode receive? **Nine.**
2. Why score the true observational class instead of one exact world? **An indistinguishable twin can never be separated with the allowed probes.**
3. Does a recovery mean describe every injected change? **No; it is conditional on recovery within budget.**

## 2. The four kill criteria

A **kill criterion** is an observation written in advance that would make a claim too strong to say. It keeps a good-looking demo from replacing the comparison. The criteria in `docs/05-EVALUATION.md` are labelled K1 through K4, matching the four claims in the Brief. They are decision rules for how to speak about a result, not automatic code pass/fail checks.

**K1, active probing:** if expected-information-gain selection is approximately random on `probes_to_identify`, including overlapping 95 percent intervals, remove “fewer probes” from the claim. **K2, ambiguity:** if `identifiability_rate` is approximately zero, the indistinguishable-world beat is empty and must be redesigned or cut. **K3, posterior prediction:** if the posterior and single-best-world baseline have the same unseen-probe position and speed errors within their intervals, say that keeping many worlds bought nothing for this prediction task. **K4, hidden change:** if false alarms are high or detection latency exceeds three probes, tune or cut the change beat; never stage a false success.

**Worked example.** Published C1 identification intervals do not overlap: expected-information-gain selection is `[3.68495, 3.80300]` and random is `[7.91600, 8.13405]`. That supports the narrower, measured identification comparison. A separate stricter decision-stop metric is `9.00000` in the same run, so the project does **not** claim an early decision-probe saving. One favorable metric cannot be substituted for another.

**Check yourself.**

1. What would K2 near zero mean? **The standard probes rarely leave an indistinguishable pair, so the C3 beat lacks evidence.**
2. Which criterion tests whether keeping a posterior improves unseen forecasts? **K3.**
3. Does passing the identification comparison prove earlier action decisions? **No; the strict decision metric is separate and was negative in the published run.**

## 3. Claim, command, row

A numerical sentence needs a reproducible trail: a **claim** says what is being compared; a **command** fixes the code path, inputs, sample size, budget, and seed; a **row** in the generated report contains the measured outcome. The report integrity command checks that required sections and Brief quotations agree with the generated report. It is a consistency check, not proof that a claim generalizes to real service-line investigations.

The publication command is `bbx eval --n-worlds 1000 --budget 8 --seed 0 --all --out docs/RESULTS.md`. `--all` includes the board, resistor, ablations, oracle, and change sections. `bbx report-check` validates the signed report's required rows and quoted Brief values. `bbx reproduce` regenerates the full default report and compares it byte for byte with `docs/RESULTS.md`. In this repo, the local virtual environment executable is `.venv/Scripts/bbx.exe`; with `uv` installed, `uv run bbx ...` invokes the same package entry point.

**Worked example.** The Brief's C4 row quotes `detected_rate 0.49500`. The generated report records 495 detections among 1,000 changed episodes. Its recovery mean `2.31412` is over 347 episodes that recovered within budget, not all 1,000 changes. The report-check command checks the C4 labels; the denominator note explains what each value means. The seed and command let someone regenerate the table rather than hand-editing it.

**Check yourself.**

1. Where should a measured number first appear? **In the generated RESULTS row from a documented command.**
2. What does `bbx reproduce` compare? **A fresh default report with the committed report, byte for byte.**
3. Does `report-check` validate a field deployment? **No; it checks internal report consistency.**

## Answer without notes

**What would make C1 false, and where would you see it?** If expected-information-gain selection were approximately random on the frozen `probes_to_identify` metric, including overlapping 95 percent intervals, the “fewer probes” wording would fail K1. Read the `eig` and `random` board rows in `docs/RESULTS.md`, generated with the same worlds, budget, and seed. The current identification comparison favors `eig`; the stricter decision-stop result is negative and must be stated separately.

Source trail: `knowledge/CONCEPTS.md` § I, `docs/05-EVALUATION.md` § Metrics and Kill criteria, `docs/00-BRIEF.md` § Claims, `docs/RESULTS.md`, `docs/09-WRAP-UP.md` step 2.
