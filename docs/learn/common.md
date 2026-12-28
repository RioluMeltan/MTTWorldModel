# BLACK BOX: the shared explanation

This pack is for every seat. The board is a synthetic experiment, not a claim about a real service line. Numbers below come from the default family, the published evaluation, or the timed demo script.

**Contents:** 1 World model; 2 Family; 3 Probe; 4 Observation; 5 Baseline; 6 Four claims; 7 Identifiability; 8 Calibration; 9 Repetition; 10 No leak; 11 Ship line; 12 Demo story; Answer without notes.

## 1. World model

A **world model** predicts what will happen if an action is taken in a particular state. Here the state includes a hidden peg, wall, and friction cell. The action is a ball launch. The physics simulator predicts the exit position, speed, and time. The agent uses those predictions before it chooses another launch.

**Worked example.** For one launch, the demo's selected probe has entry 0, angle +30 degrees, and speed 4. The launch velocity is 2 units per second to the right and about 3.464 units per second downward. The full simulator then follows collisions and friction to produce the observation; launch velocity alone is not an exit prediction.

**Check yourself.** 1. What two inputs does a prediction need? **A world and an action.** 2. Is the model merely a picture of the box? **No; it predicts a probe result.** 3. Is this a model of a real underground pipe? **No; it is a synthetic board.**

## 2. Hypothesis space, or family

The **family** is the list of hidden worlds the agent is willing to consider. The default board has 12 distinct lattice slots. It assigns one peg, one wall, and one friction cell to different slots. The family is deliberately bounded; the agent cannot infer arbitrary drawings outside it.

**Worked example.** There are 12 choices for the peg, then 11 for the wall, then 10 for friction: `12 × 11 × 10 = 1,320` worlds. After the peg uses a slot, the wall cannot use that same slot.

**Check yourself.** 1. Why is the count not `12 × 12 × 12`? **Features cannot share a slot.** 2. How many worlds are in the default family? **1,320.** 3. What happens if the truth is outside the family? **The agent's model is misspecified.**

## 3. Probe

A **probe** is one permitted action. For the board, it specifies a top entry, a launch angle, and a speed. A probe costs one ball in the demo's story. The agent chooses among a fixed space of legal probes; adding a new kind of measurement changes what can be learned.

**Worked example.** The standard probe space has 27 launches. The first demo choice is entry 0, angle +30 degrees, speed 4; the selector's expected information gain for it is 3.566739 bits in that scripted state. That number is a prediction about learning, not a measured exit speed.

**Check yourself.** 1. Name the three probe fields. **Entry, angle, speed.** 2. How many standard probes are allowed? **27.** 3. Does a high expected information gain prove which world is true? **No; it predicts a useful split before observing.**

## 4. Observation

An **observation** is the result the agent receives after the probe: horizontal exit position, exit speed, and flight time. The sensor may add noise. The hidden feature positions are not part of the observation.

**Worked example.** In the scripted unseen-probe beat, the agent predicts exit position 2.000, exit speed 1.180, and flight time 4.619 before the box answers. It also shows intervals: position [1.918, 2.082], speed [1.097, 1.262], and time [4.569, 4.668]. The run can then be compared with those predictions.

**Check yourself.** 1. Which three channels are observed? **Exit position, exit speed, flight time.** 2. Is the peg slot in the observation? **No.** 3. Why predict before running? **It makes the forecast testable against the result.**

## 5. Baseline

A **baseline** is a simpler rule evaluated under the same conditions. It makes a claim of improvement falsifiable. The published board comparison uses random, fixed, single best world, maximum disagreement, and expected information gain strategies on the same sampled worlds, probe budget, noise, and legal actions.

**Worked example.** In the published seeded evaluation, random probing takes a mean 8.031 probes to identify the true observational class; expected information gain takes 3.745. Those means come from the same 1,000 sampled worlds with an eight-probe budget, where an unsolved episode is scored as nine. A separate strict decision metric found no early decision-probe savings in that run.

**Check yourself.** 1. Why use the same worlds? **So the strategy, not world difficulty, explains the comparison.** 2. What is the random baseline? **It selects a legal probe uniformly at random.** 3. Does a faster identification mean every decision was faster? **No; the strict decision result was negative.**

## 6. The four claims

The project labels its testable statements **C1** through **C4**. C1 asks whether active selection identifies the true observational class in fewer probes than random. C2 asks whether retaining uncertainty over worlds improves unseen-probe forecasts compared with collapsing to one best world. C3 asks whether the agent can report that allowed probes cannot distinguish surviving worlds and name an added measurement where one helps. C4 asks whether it can detect some hidden changes and recover, while counting failures and false alarms.

**Worked example.** For C4, the published change test detected 495 of 1,000 injected changes; it reports the remaining changes in the denominator, including 65 with identical noiseless responses on all 27 legal probes. The recovery mean is computed only over 347 episodes that recovered within budget. These are different denominators, so the two figures must not be read as one success rate.

**Check yourself.** 1. Which claim tests unseen forecasts? **C2.** 2. Which claim asks for an added measurement? **C3.** 3. Does C4 say every change is detectable? **No.**

## 7. Identifiability

A hidden world is **identifiable** under a probe space when its possible observations distinguish it from every other world in the family. Two worlds are observationally equivalent if all allowed probes give the same noiseless result. This is a limit of the available actions, not a reason to guess.

**Worked example.** Scripted worlds 193 and 1194 agree on all 27 standard probes. Three extra-launch options listed in the demo each separate the pair and yield one bit for that two-world question. That extra launch is advice for a restricted pair; the published full-family advice does not promise to uniquely identify every world.

**Check yourself.** 1. Can repeating the same 27 tests separate a truly equivalent pair? **No.** 2. Is an added launch already in the standard space? **No.** 3. Must sensor advice split every ambiguous class? **No.**

## 8. Calibration

**Calibration** asks whether stated confidence matches how often predictions are correct. If a method says 90 percent sure in many comparable cases, roughly 90 percent of those cases should be right. Expected calibration error groups forecasts by confidence and summarizes the gap between confidence and observed frequency.

**Worked example.** In the published board evaluation, the expected-information-gain row has top-choice accuracy `1.00000` but expected calibration error `0.39605`. Being correct on every sampled world's observational class did not make the stated confidence well calibrated: the confidence was often below the observed frequency. The error is a measured gap across confidence groups, not an error rate for the chosen class.

**Check yourself.** 1. What is compared? **Stated confidence and observed frequency.** 2. Is high confidence by itself proof of calibration? **No.** 3. Does a 90 percent statement guarantee a single prediction? **No; calibration is about groups of cases.**

## 9. Determinism and seed

**Determinism** means identical inputs give identical output. The board simulator has no random noise. Sensor corruption and sampling do use randomness, so a fixed **seed** lets the evaluation repeat the same noise and sampled worlds.

**Worked example.** The published report uses seed 0, 1,000 sampled worlds, and an eight-probe budget. Running its documented command with the same code and settings regenerates `docs/RESULTS.md` byte for byte; the reproduce command checks that comparison.

**Check yourself.** 1. Does the simulator roll a random number? **No.** 2. Where may noise enter? **Sensor corruption.** 3. Why publish the seed? **So another run can reproduce the comparison.**

## 10. No-leak rule

The **no-leak rule** is that the agent receives only probes and their observations while inferring. The sealed feature layout is the answer sheet. The interface may reveal it after the experiment, but that reveal is separate from the evidence used by the agent.

**Worked example.** An observations-only replay can rebuild the same posterior from a trace of probe results. If a probe trace includes 8 observations, replay needs those 8 results and the public model family; it does not need the hidden peg slot. The no-leak tests check this path.

**Check yourself.** 1. What is withheld during inference? **The hidden layout.** 2. What does replay consume? **Probe and observation history.** 3. When may the user interface (UI) show the hidden layout? **At the reveal step.**

## 11. Ship line and minimum viable product

A **ship line** is an observable product state. The **minimum viable product**, or MVP, is the live judge demonstration. S1 means the episode loop and comparison run. S2 means the live 90-second story runs. S3 means every stated result has a row in the generated report. A feature list alone does not prove any of these.

**Worked example.** The standard demo's beat budgets add to 90 seconds: 18 to build and seal, 10 for the first probe, 14 to narrow, 10 to predict, 10 for ambiguity, 13 for change, 10 to reveal, and 5 to close. The final recording still needs to be made by the team and checked against the current report.

**Check yourself.** 1. What is S2? **A live 90-second demo.** 2. What is S3? **A report row for each claim.** 3. Does a planned timing budget prove a rehearsal passed? **No.**

## 12. The 90-second story

The story follows one causal chain: build and seal a board; choose probes; watch the possible worlds narrow; forecast a probe before running it; admit a pair cannot be distinguished by the standard probes; detect a hidden change; reveal truth beside belief; compare baselines. Speak the scripted numbers only for the seed-0 Demo layout. A judge-built layout can follow a different path, so read its live values.

**Worked example.** The scripted posterior display goes from 1,320 candidates to 21, then 5, then 3, then 2 over four probes. The last two are the deliberately ambiguous pair. The later change beat uses four further loop probes, for eight total in that scenario.

**Check yourself.** 1. Why forecast before the box answers? **To make prediction testable.** 2. Why reveal at the end? **To compare truth with what the agent inferred.** 3. Should the seed-0 counts be recited for a different judge-built board? **No; read that board's live values.**

## Answer without notes

**Four claims in one sentence each.** C1: Active probes identify the true observational class faster than random in the published board test. C2: Keeping a distribution over worlds improves unseen-probe prediction against the single-world baseline in that test. C3: The agent can say when legal probes cannot separate a pair and suggest an added measurement where one helps. C4: The agent flags some hidden changes and recovers, with missed detections and false alarms reported.

**Three judge questions.** Is the world interactive and consistent? Is the pipeline complete and demoable live? Is there a real use for it? The board is a synthetic, bounded example; the real-world analogue is about the value of deciding which additional measurement to buy, not a validated field deployment.

**The must-say sentences, verbatim:**

1. “It picks the probe that splits the remaining worlds most.”
2. “Two worlds explain everything, and nothing it is allowed to do can separate them.”
3. “The numbers are its error, not ours.”
4. “It is a world you can probe — and that changes and responds.”

Source trail: `knowledge/CONCEPTS.md`; `docs/00-BRIEF.md`; `docs/05-EVALUATION.md`; `docs/06-DEMO-90S.md`; generated `docs/RESULTS.md`; and the source code under `bbx/`.
