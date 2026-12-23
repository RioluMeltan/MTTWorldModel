# BLACK BOX: choosing what to ask

This is a draft for the inference seat's teach-back. It explains the methods behind the demo and the limits of the published synthetic results. A **posterior** means the current probabilities assigned to possible hidden worlds after observations.

**Contents:** 1 Bayes; 2 Gaussian sensor; 3 Log weights; 4 Entropy; 5 Expected information gain; 6 Noisy approximation; 7 Greedy choice; 8 Disagreement; 9 Equivalence; 10 Sensor advice; 11 Single-best baseline; 12 Counterfactuals; 13 Calibration; 14 Class identification; 15 Particles; 16 Learned models; Answer without notes.

## 1. Bayes' rule

**Bayes' rule** updates a world's probability using how well that world predicted the evidence. Multiply its prior probability by the likelihood of the observation under that world, then divide all resulting weights by their sum. A **prior** is the probability before this observation; a **likelihood** is how plausible the reading is if that world is true. The updated probabilities are the posterior.

**Worked example.** The default family contains 1,320 worlds, so a uniform prior gives each world `1/1,320`. If two worlds have the same prior but one makes a reading three times as likely, that world receives three times the other's posterior weight after the update. This is an arithmetic illustration, not a claim that the demo produced a three-to-one likelihood ratio.

**Check yourself.** 1. What changes a prior into a posterior? **The observation's likelihood under each world.** 2. Why divide by the weight sum? **So probabilities total one.** 3. Does a world with a better prediction always get the entire weight? **No.**

## 2. Gaussian likelihood

The sensor model treats measurement errors in each observed channel as **Gaussian**, a bell-shaped distribution centered on the simulator's noiseless prediction. Each channel has a **standard deviation**, written sigma, that sets its noise scale. The three default scales are `0.05` for exit position, `0.05` for exit speed, and `0.03` for flight time. A one-sigma error is plausible; a much larger error gets a much lower likelihood.

**Worked example.** If an exit-position reading is `0.05` away from a world's prediction, its standardized error is one because position sigma is `0.05`. Ignoring the common normalization factor, the Gaussian likelihood multiplier is `exp(-1/2)`. The inference code sums squared standardized errors across whichever channels the sensor exposes.

**Check yourself.** 1. What is sigma for flight time? **0.03.** 2. Is the sensor error centered on the hidden layout directly? **No; on that layout's predicted observation.** 3. Are masked channels used in the update? **No.**

## 3. Log probabilities and numerical stability

Multiplying many small likelihoods can become too small for a computer number to hold. A **log probability** stores the logarithm of a weight, turning products into sums. The code subtracts the largest log weight before exponentiating to normalize. A posterior entry that rounds to floating-point zero is not automatically a mathematically impossible world; the strict action-stop rule preserves that distinction.

**Worked example.** A one-sigma residual contributes `-0.5` to a world's log likelihood, whereas a zero residual contributes `0`, apart from a common constant. After eight independent one-sigma contributions, the accumulated relative log score is `-4`. This example uses the actual sensor-scale rule and the evaluation budget of eight; it is not a measured episode.

**Check yourself.** 1. Why add logs? **To avoid multiplying very small numbers.** 2. Why subtract the largest log weight? **To normalize without overflowing or losing the leading term.** 3. Does a rounded zero prove a world is impossible? **No.**

## 4. Entropy in bits

**Entropy** measures uncertainty across the posterior. A **bit** is the information needed to choose between two equally likely possibilities. If all candidates are equally likely, the entropy is the base-two logarithm of their count. Unequal probabilities reduce the effective uncertainty.

**Worked example.** The 1,320 equally weighted default worlds have `log2(1,320) = 10.366322...` bits of entropy, about 10.4 bits. A posterior concentrated on one world has zero bits. These are endpoints; the trace records entropy after each update.

**Check yourself.** 1. What does higher entropy mean? **More uncertainty.** 2. What is the uniform-family entropy here? **About 10.4 bits.** 3. Is a low entropy proof that the model family contains truth? **No.**

## 5. Expected information gain

**Expected information gain** scores a probe by how much it is expected to lower posterior entropy *before* the result is known. For every result the model regards as possible, imagine updating the posterior, measure the remaining entropy, and average those entropies by their probabilities. Subtract that expected remainder from the current entropy. The selector chooses the legal probe with the highest score.

**Worked example.** The seed-0 scripted Demo layout's first selection is entry 0, +30 degrees, speed 4. Its recorded expected gain is `3.566739` bits among the 27 standard probes. That is a pre-observation score, not a promise that the realized reading reduced entropy by exactly that amount.

**Check yourself.** 1. Is the score computed before the probe runs? **Yes.** 2. What quantity does it expect to reduce? **Posterior entropy.** 3. Is it an exit-speed prediction? **No.**

## 6. The posterior-weighted outcome approximation

Exact noisy expected information gain would integrate over every possible continuous sensor reading. The current selector instead takes each candidate world's **noiseless predicted outcome** as a representative possible reading. It updates the belief as if that reading were observed, then averages the resulting entropy using current posterior world weights. This is exact in the noiseless limit and an approximation with noise.

**Worked example.** With 1,320 candidate worlds and 27 probes, the prediction grid contains `1,320 × 27 = 35,640` world-probe outcomes. For one probe, the selector can use up to 1,320 representative outcomes rather than integrate over every real-valued noisy reading. Its Demo-layout first-probe score from this rule is `3.566739` bits.

**Check yourself.** 1. What stands in for a noisy outcome? **A candidate world's noiseless prediction.** 2. When is this construction exact? **In the noiseless limit.** 3. Is the reported score an exact continuous-noise integral? **No.**

## 7. Why greedy choice is a heuristic

A **greedy** selector chooses the best next probe under its current belief. It does not search every future observation and every later action. Planning a full sequence would form a branching tree: the second probe should depend on what the first one reveals. Greedy information gain is useful and measurable, but it is not a proof of the best eight-step policy.

**Worked example.** At each step the board selector has 27 legal probes to compare; the published episode budget is eight. Choosing the best of 27 *now* does not evaluate every conditional branch of an eight-probe plan. The published mean of `3.74500` probes to identify supports this selector's measured performance against baselines, not global optimality.

**Check yourself.** 1. How many steps does the greedy score look ahead? **One.** 2. Why could a later choice depend on the first result? **The posterior changes.** 3. Does beating random prove an optimal plan? **No.**

## 8. Maximum disagreement

**Maximum disagreement** is a cheaper selection rule: choose the probe whose predicted exit positions are most spread out under the current posterior. It uses posterior-weighted standard deviation of exit position. It need not measure how well all sensor channels will reduce uncertainty, so it is a baseline rather than the same algorithm as information gain.

**Worked example.** In the generated board evaluation, disagreement takes a mean `5.37600` probes to identify, while expected information gain takes `3.74500` under the same family, worlds, and budget. The comparison shows how the broader information score performed in this synthetic test.

**Check yourself.** 1. Which channel sets disagreement's score? **Predicted exit position.** 2. Is it the same as expected entropy reduction? **No.** 3. Why compare it? **It is a simpler adaptive baseline.**

## 9. Equivalence classes and identifiability

An **observational equivalence class** contains worlds that give the same noiseless readings for every allowed probe. If a class has more than one world, no standard probe can determine which member is true. The agent should distinguish “not yet learned” from “cannot be learned with these actions.” Sensor noise does not create information where all noiseless predictions are identical.

**Worked example.** Scripted worlds 193 and 1194 agree on all 27 standard probes. The constructed restricted-pair demo can stop before probing because its public prediction grid proves the pair indistinguishable under that action space. This does not claim that the full-family Gaussian posterior collapses exactly to those two worlds.

**Check yourself.** 1. Can repeating the same allowed probes separate that pair? **No.** 2. Does the restricted-pair demo prove a full-family posterior has only two worlds? **No.** 3. What could help? **A new measurement that predicts differently for the pair.**

## 10. Sensor advice

**Sensor advice** searches an allowed extension to the probe space and asks which added action best separates an unresolved class. It describes the value of a *new measurement*, not a claim that the original 27 probes secretly could do more. Advice may be partial: some classes cannot be fully split by the available extension.

**Worked example.** For worlds 193 and 1194, the demo lists three tied extra launches: entry 1, angle −45 degrees, and speeds 2, 3, or 4. Each splits that two-world pair and provides one bit for that restricted question. Across the full family, the top advice fully splits 26 of 140 ambiguous classes, so the project does not promise unique identification for all classes.

**Check yourself.** 1. Is the suggested extra launch among the original 27? **No.** 2. Does one bit here mean every world is identified? **No; it separates the stated pair.** 3. Is advice guaranteed to split every class? **No.**

## 11. Maximum-posterior world and single-best baseline

The **maximum a posteriori** world, shortened to **MAP**, is the candidate with the highest posterior weight. A MAP-only baseline throws away the other candidates after each update and continues from that one-world belief. This changes later probe choices as well as forecasts. A separate forecast ablation keeps the full posterior's probe history but makes a forecast using only its MAP world; those are different comparisons.

**Worked example.** In the board table, `map_only` takes `8.46400` probes to identify and has unseen exit-position error `0.26295`; the expected-information-gain posterior row has `3.74500` probes and `0.00000` exit-position error. But the `eig_map_forecast` ablation shares EIG's observations and also has `0.00000` exit-position error. The C2 improvement against `map_only` includes a different probe history; it is not proof of a forecast gain when that history is held fixed.

**Check yourself.** 1. What does MAP select? **The single highest-weight world.** 2. Does MAP-only keep the other worlds for the next choice? **No.** 3. Did the EIG forecast ablation show a point-error gain over MAP on the same history? **No.**

## 12. Counterfactual error and coverage

A **counterfactual** forecast predicts an unrun probe before the truth is revealed. Root mean squared error, shortened to **RMSE**, summarizes the size of forecast errors; the report scales position by board width and speed by launch speed. **Coverage** asks how often a stated interval contains the held-out truth. The interval in code includes sensor noise, while the held-out comparison uses noiseless truth, which matters when interpreting high coverage.

**Worked example.** The scripted unseen-probe forecast is exit position `2.000` with interval `[1.918, 2.082]`, exit speed `1.180` with `[1.097, 1.262]`, and flight time `4.619` with `[4.569, 4.668]`. The judge runs that probe only after the forecast is committed. In the published board table, the EIG row's normalized position RMSE is `0.00000` and marginal coverage is `1.00000` over the seeded held-out probes; those are synthetic evaluation results, not field guarantees.

**Check yourself.** 1. When must the forecast be recorded? **Before running its probe.** 2. What does RMSE summarize? **Forecast error magnitude.** 3. Is reported coverage a joint three-channel probability? **No; it is marginal across channels.**

## 13. Expected calibration error

**Calibration** compares a stated confidence with how often the associated event occurs. Expected calibration error, shortened to **ECE**, groups cases by confidence and averages the gap to their observed accuracy. Here the confidence is the probability of one MAP world, but correctness means that MAP belongs to the true observational class. That difference can make a correct tied-world answer look underconfident.

**Worked example.** If two observationally identical worlds each hold probability `0.5`, a MAP choice is correct at the class level, but its single-world confidence is `0.5`. The gap for that case is `0.5`. In the published EIG row, top-choice class accuracy is `1.00000` while ECE is `0.39605`, showing that perfect sampled class accuracy did not imply calibrated stated confidence.

**Check yourself.** 1. What confidence does ECE use here? **The MAP world's own probability.** 2. What event counts as correct? **MAP belongs to the true class.** 3. Can a correct two-way tie appear underconfident? **Yes.**

## 14. Probes to identify

`probes_to_identify` is the first probe count at which posterior probability on the *true observational class* reaches at least 90 percent. The class is used because identical worlds cannot be separated by any of the 27 allowed probes. If the threshold is not reached by the budget, the score is the budget plus one. This metric is about identification, not necessarily about choosing the best action.

**Worked example.** With budget eight, an unresolved episode is scored nine. The published means are `3.74500` for EIG and `8.03100` for random. The stricter decision-stop measure is `9.00000` in that run: the project does not claim early decision-probe savings from the identification result.

**Check yourself.** 1. What probability threshold is used? **90 percent on the true class.** 2. What score does an unsolved eight-probe episode receive? **Nine.** 3. Is this the strict action-decision stopping metric? **No.**

## 15. Particle approximation and effective sample size

**Sequential Monte Carlo**, shortened to **SMC**, represents a belief with weighted candidate particles rather than an explicit weight for every possible world. **Effective sample size**, or **ESS**, estimates how many equally weighted particles carry the current weight; concentrated weights mean smaller ESS and can trigger resampling. The published SMC row uses a particle count equal to the full family and zero jitter. It is a comparison at that setting, not evidence that a small particle set scales well.

**Worked example.** With 1,320 equally weighted particles, ESS is 1,320. If all weight were concentrated on one particle, ESS would be one. The published SMC identification mean is `3.74500`, matching EIG at the displayed precision, but the full-family particle count makes this a weak scaling test.

**Check yourself.** 1. What does low ESS indicate? **Weights are concentrated on fewer particles.** 2. How many particles does the published row use? **The full family count, 1,320.** 3. Does this row prove small-particle efficiency? **No.**

## 16. Learned surrogate and amortised posterior

A **surrogate** is a learned model that imitates the physics simulator's probe outcomes. An **amortised posterior** is a learned model that maps an observation history directly to a belief over worlds, reusing training effort across episodes. Both need independent accuracy checks. Their published rows read saved model metadata; running the general evaluation command does not retrain or retime them.

**Worked example.** The saved surrogate is marked losing: its exit-position RMSE is `0.97134`, above its allowed `0.1` threshold, even though the saved speed ratio is `7.0970` on its training machine. The saved amortised posterior's top-choice accuracy is `0.00000` on its structured holdout, versus `0.16000` for exact belief there. That holdout has a slot-distribution shift, so it is not a random-world generalization estimate. Faster or learned is not automatically better.

**Check yourself.** 1. Did `bbx eval --all` retrain these models? **No; it loaded saved metadata.** 2. Did the surrogate meet its required position error? **No.** 3. Does the structured holdout establish random-world generalization? **No.**

## Answer without notes

**Why choose that probe?** The selector scores each legal probe by its expected reduction in posterior entropy, using candidate-world predicted outcomes as a noisy-model approximation, and records the winning score before the result arrives. The first scripted Demo-layout score is `3.566739` bits.

**Why say two worlds cannot be distinguished?** If all 27 public probes predict the same noiseless results for the pair, their outcomes cannot identify which member is true. The constructed 193/1194 pair has this property; an extra launch can split that restricted pair.

**Why keep a posterior rather than one best world?** It preserves alternatives that still fit the data, supports honest forecasts and identifiability claims, and informs probe selection. The published comparison against a MAP-only agent favors the posterior policy, but the same-history EIG point-forecast ablation ties at the displayed precision. The benefit should be described with that scope.

Source trail: `knowledge/CONCEPTS.md` § O, `bbx/belief.py`, `bbx/selectors.py`, `bbx/identify.py`, `docs/05-EVALUATION.md`, `docs/06-DEMO-90S.md`, `docs/RESULTS.md`, `docs/00-BRIEF.md`.
