# BLACK BOX: what the product shows and why

This is a draft for the generalist's teach-back. It explains the product surface using the actual trace contract, seeded evaluation, and demo script. A fixture is labelled as a fixture; a scripted Demo layout is labelled as scripted. Neither is a new experiment.

**Contents:** 1 Episode loop; 2 Episode trace; 3 Sealed interface; 4 Paired comparison; 5 Mean and interval; 6 Rationale; 7 Fixture trace; Answer without notes.

## 1. The episode loop

An **episode** is one sequence of tests against one hidden board. The agent chooses a legal probe, the simulator produces the noiseless result, the sensor adds noise, and the agent updates its weights over possible worlds. That order matters: the agent chooses before it hears the answer. The loop records the selection and result, then repeats until its probe budget is spent or a valid stopping rule applies.

**Worked example.** The scripted Demo layout starts with 1,320 candidate worlds. After four selected probes, its display shows 21, then 5, then 3, then 2 candidates above the displayed weight threshold. The remaining pair is deliberately ambiguous under the standard 27 probes. Those counts are for the seed-0 Demo layout; a judge-built board can produce different counts.

**Check yourself.**

1. When does the agent choose a probe? **Before it receives that probe's outcome.**
2. What does the sensor add? **Measurement noise, after the simulator's deterministic result.**
3. Are the scripted candidate counts guaranteed for a new judge-built board? **No.**

## 2. EpisodeTrace: one run as data

`EpisodeTrace` is the recorded episode that the evaluator and regular interface read. A `StepRecord` stores the step number, probe, observation, selector name, rationale numbers, and uncertainty after the update. The trace also stores scenario, seed, and optional change, detection, and recovery steps. Its `truth_label` is an opaque identifier; the hidden peg, wall, and friction slots are not included in the trace.

**Worked example.** The hand-written `tests/fixtures/trace_mini.json` contains a first step with probe entry 2, angle +30 degrees, speed 3; an example observation of exit position 4, exit speed 2, and flight time 2.1; a selector rationale `expected_info_bits: 3.4`; and `entropy_after: 6.313628853842042`. These are fixture values for testing display and schema, not measured evaluation results.

**Check yourself.**

1. What records the chosen action and measured result? **A `StepRecord`.**
2. Does `truth_label` expose the hidden feature slots? **No; it is opaque.**
3. Should a fixture value be quoted as a benchmark result? **No.**

## 3. The sealed interface and no-leak boundary

The **no-leak rule** means the agent sees only public probe definitions and observations during inference. The judge can seal a world through `/world`, but its response does not reveal the feature layout. `/reveal` is a separate step after the experiment. The phone mode keeps the selected world on the phone before reveal; the projector receives probe-and-outcome inbox entries, not the answer sheet. An observations-only replay rebuilds the posterior without the hidden world.

**Worked example.** In `tests/test_ui.py::test_judge_seal_and_reveal`, the test seals a layout, checks the sealed `/world` response, and then calls `/reveal` with a matching revision. A wrong revision is rejected. The phone test separately checks that the selected world stays off the projector until reveal. The tests check what the user interface (UI) receives. Its wording alone cannot prove blindness.

**Check yourself.**

1. Which endpoint exposes truth after the experiment? **`/reveal`.**
2. What must the projector inbox show before reveal? **Probe and outcome only.**
3. How can the posterior be replayed without truth? **From public predictions plus the probe-and-observation history.**

## 4. Paired comparison

A **paired comparison** gives each strategy the same sampled worlds, probe budget, legal actions, sensor model, and evaluation seed. This prevents a strategy from appearing better merely because it received easier worlds. The strategy may choose a different probe history, but the experimental population is shared. The board comparison includes random, fixed, single-best-world, maximum-disagreement, and expected-information-gain choices.

**Worked example.** The published board evaluation uses 1,000 sampled worlds, seed 0, and an eight-probe budget. Its identification means are 8.03100 for random and 3.74500 for expected information gain. An unsolved episode is scored as nine, so the means include failure to identify within budget. This comparison supports the identification claim; the stricter action-decision metric in the same report is 9.00000 and does not support early decision-probe savings.

**Check yourself.**

1. Why share the sampled worlds? **To control for different world difficulty.**
2. Must the strategies choose the same probes? **No; their selection rules are what is compared.**
3. Does one favorable metric prove every related claim? **No; each claim has its own defined metric.**

## 5. Mean and 95 percent interval

A **mean** is the sum of scores divided by the number of evaluated worlds. A **95 percent bootstrap interval** estimates uncertainty in that mean by repeatedly resampling the paired episodes. It is about the measured average, not a promise that 95 percent of individual episodes fall in the interval. The published board table uses paired resampling, so its intervals retain the shared-world comparison.

**Worked example.** Expected-information-gain selection has a mean of `3.74500` probes to identify, with interval `[3.68495, 3.80300]`. Random has `8.03100`, with interval `[7.91600, 8.13405]`. The intervals are far apart for this seeded synthetic evaluation. A real-world deployment would need its own evidence; these intervals describe the sampled board family.

**Check yourself.**

1. What does a mean summarize? **The evaluated episode scores.**
2. Does a 95 percent interval describe where 95 percent of individual episodes land? **No.**
3. Why preserve pairing during resampling? **The strategies faced the same sampled worlds.**

## 6. Selector rationale is recorded, not narrated into existence

A **selection rationale** is a number or label the probe selector returns with its chosen probe. The interface prints the recorded rationale; it does not invent an explanation after seeing the hidden truth. Expected information gain is measured in **bits**, a way to express the expected reduction in uncertainty before taking a probe. It is a greedy next-step score, not a guarantee of the best full sequence.

**Worked example.** For the first scripted Demo-layout probe, the selector chooses entry 0, +30 degrees, speed 4 and reports `3.566739` expected information bits. The interface shows that recorded value while the ball launches. The handwritten fixture's `3.4` bits is only a display test and must not replace the scripted trace number.

**Check yourself.**

1. Who computes the rationale? **The selector.**
2. Does the interface need the hidden world to print it? **No.**
3. Is a one-step information score an optimal eight-step plan? **No.**

## 7. Fixture trace and the live demo

A **fixture trace** is a manually written record used to build or test the interface while the live loop is still under development. It proves that the screen can consume the agreed data shape. It does not prove the simulator, selector, or evaluation produced those numbers. The live demo uses generated traces, including a before-the-answer prediction, hidden change, and final reveal.

**Worked example.** The first fixture step reports exit position 4, speed 2, and time 2.1. In the separate seed-0 scripted demo, the unseen-probe forecast is position 2.000, speed 1.180, and time 4.619 before the judge runs it. Both can appear in UI development, but only the latter is the scripted demo value. For a new judge-built world, the screen must use its new trace instead.

**Check yourself.**

1. What can a fixture prove? **That the UI reads the trace schema.**
2. What can it not prove? **That the physics and inference generated its values.**
3. Where should live values come from? **The current episode trace.**

## Answer without notes

**How do you know the agent never saw the hidden world?** The inference path uses public candidates plus probe-and-observation history, `EpisodeTrace` carries no feature list, `/world` keeps the layout sealed, and `/reveal` exposes it separately. The observations-only replay and UI no-leak tests exercise those boundaries.

**What does the table compare, and what would falsify the claim?** The board table compares selection strategies over the same sampled worlds, budget, actions, and sensor model. If expected-information-gain identification were approximately random under the frozen `probes_to_identify` metric, C1's “fewer probes” wording would fail. The current published identification result favors expected information gain, while the stricter decision-stop result is negative.

Source trail: `knowledge/CONCEPTS.md` § G, `bbx/contracts.py`, `bbx/loop.py`, `tests/fixtures/trace_mini.json`, `tests/test_ui.py`, `docs/04-ARCHITECTURE.md`, `docs/05-EVALUATION.md`, `docs/06-DEMO-90S.md`, `docs/RESULTS.md`.
