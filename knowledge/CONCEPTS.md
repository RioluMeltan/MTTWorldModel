# CONCEPTS — what each seat must be able to explain (and, at WRAP, teach back)

Allocation is **by expertise, not by file ownership** — at the pitch the ML person covers the AI and
computer-science aspects, the physics person the simulation, the generalist the product surface, the
integrator the evaluation. Every row: a **plain-language hook a senior high school student can follow**
+ where it bites in the repo. At each WRAP (`docs/09` step 4) each seat's rows become a PDF in `docs/learn/` written to that
standard: definition in words first, one worked numeric example, three self-test questions with
answers, ≤ 8 pages, no unexplained acronym.

## Common — everyone
| concept | plain-language hook | where it bites |
|---|---|---|
| world model | A model that takes "what is happening now" and "what I do" and predicts "what happens next" — and can be asked before you do it. | `docs/00-BRIEF.md` |
| hypothesis space (the family) | The full list of worlds we are willing to consider before any evidence — for us, 1 320 boards. | `bbx/family.py`, R-02 |
| probe | One legal action the agent may take. Here: one ball launch (entry, angle, speed). | `contracts.Probe`, `ProbeSpace` |
| observation | The only thing the agent is told after a probe: where the ball left, how fast, how long it took — with sensor noise. | `contracts.Observation` |
| baseline | The plain method you compare against (e.g. random probing). If the clever method doesn't beat it, it isn't clever. | `docs/05-EVALUATION.md` |
| the four claims | C1 fewer probes than random · C2 a posterior predicts unseen probes better than one best guess · C3 says "these two worlds cannot be told apart, give me a sensor" · C4 notices when the world changes. | `docs/00-BRIEF.md` |
| identifiability | Some worlds give the same answer to every allowed test. Then no amount of testing can tell them apart — and the honest agent says so. | `bbx/identify.py`, R-11 |
| calibration | When the model says "90 % sure", is it right 90 % of the time? | `ece` in `docs/05` |
| determinism / seed | Same input → same output. Randomness exists only where a seed fixes it, so a run can be repeated exactly. | `docs/02-CONTRACTS.md` |
| no-leak rule | The agent must never see the answer sheet: it gets observations, never the hidden world. | `docs/01-PRINCIPLES.md` rule 2 |
| ship line / MVP | A product state, not a feature list: S1 the loop runs, S2 the 90-second demo runs live (= the MVP), S3 every claim has a results row. | `docs/03-LADDER.md` |
| the 90-second story | build & seal → probes narrow the worlds → predict an unrun probe → "cannot distinguish, give me one sensor" → hidden change → open the box. | `docs/06-DEMO-90S.md` |

## O — inference (the user, ML)
| concept | plain-language hook | where it bites |
|---|---|---|
| Bayes' rule | After seeing evidence, each world's plausibility = how well it predicted the evidence × how plausible it was before. | `ExactBelief.update`, R-03 |
| Gaussian likelihood | If a world predicts exit 5.0 and the sensor has noise 0.05, seeing 5.02 is plausible and seeing 9.0 is almost impossible. | `SensorConfig`, R-03 |
| log-probabilities | Multiplying tiny probabilities underflows; add their logs and subtract the largest before exponentiating. | R-03 |
| entropy (bits) | How many yes/no questions it takes to pin the world down: log₂(1320) ≈ 10.4 bits when all worlds are equally likely. | `Belief.entropy`, R-03 |
| expected information gain | Before running a probe, average the entropy drop over the outcomes you think are possible: how much you expect to learn. | `ExpectedInfoGainSelector`, R-05 |
| the posterior-weighted outcome approximation | EIG ≈ H(p) − Σᵢ pᵢ·H(p(·\|yᵢ)) with yᵢ = world i's noiseless prediction: exact without noise, approximate with noise; stated in the docstring. | `bbx/selectors.py`, R-05 |
| why greedy EIG is a heuristic | It picks the best single next probe, not the best plan of eight — planning would need a tree over all outcomes. | `docs/05`, R-19 |
| max disagreement | Cheaper proxy: probe where the candidate worlds' predictions are most spread out. | `MaxDisagreementSelector` |
| equivalence class | A group of worlds that predict the same thing on every allowed probe (within `atol`). A class of size 2 means "cannot distinguish". | `equivalence_classes`, R-11 |
| sensor advice | Of all the extra measurements we could add, which one splits the unresolved class, at what cost? | `sensor_advisor`, R-12 |
| MAP & MAP-only baseline | MAP = the single most likely world; MAP-only = an agent that throws the rest away — the control C2 must beat. | `docs/05`, `map_only` |
| counterfactual error & coverage | RMSE between the predicted value for an unrun probe and the truth; coverage = how often the 90 % interval really contains it. | `cf_rmse_*`, `cf_coverage` |
| ECE | Expected calibration error: average distance between "how sure it said" and "how often right". | `ece` |
| `probes_to_identify` | First probe count where the posterior puts ≥ 90 % on the true world's *class* (not the exact world — an indistinguishable world can never get that). | `docs/05` |
| SMC / ESS *(tier 3)* | When worlds are too many to list, keep a weighted sample of them, resample when the weights collapse (ESS = effective sample size). | R-16 |
| surrogate / amortised posterior *(tier 3)* | A small neural net that imitates the simulator, or maps histories to posteriors directly; only claimed if it wins a metric. | R-17, R-18 |

## G — product surface (generalist, codex-a)
| concept | plain-language hook | where it bites |
|---|---|---|
| the loop | probe → observe (noisy) → update belief → record; repeat until the budget is spent. | `run_episode`, R-06 |
| `EpisodeTrace` | One episode as data: per step the probe, the observation, the selector's name, its rationale numbers and the entropy after; plus change timestamps. The UI and the evaluator read only this. | `contracts.EpisodeTrace` |
| no-leak in the API | `/world` never returns the hidden features; only `/reveal` does, after the reveal step. | R-09 |
| paired comparison | Every baseline gets the same worlds, the same budget, the same noise; otherwise the table compares apples to oranges. | `docs/05` |
| mean ± 95 % CI over N worlds | One world proves nothing; the table reports an average and how uncertain that average is. | `docs/05` |
| rationale comes from the selector | The "why this probe" number is computed by the selector and carried on the trace; the UI only prints it. | `Selection.rationale` |
| fixture trace | A hand-written trace that lets the UI be built before the loop exists. | `tests/fixtures/`, R-08 |

## B — physics (codex-b)
| concept | plain-language hook | where it bites |
|---|---|---|
| 2D kinematics, y down | The ball starts at the entry at the top; its position advances by velocity × the event interval, and y increases downward. | `BoardSimulator.run` |
| launch velocity | Angle 0 is straight down; positive angle steers right: vx = speed·sin(angle), vy = speed·cos(angle). | `Probe.launch_velocity` |
| wall reflection | Hitting a vertical wall flips the horizontal velocity, hitting a horizontal wall flips the vertical one. | R-01 |
| circle collision | At a peg, reflect the velocity about the line from the peg centre to the ball (a mirror about the radius). | R-01 |
| friction decay | Inside a friction cell the speed decays with distance: v ← v·exp(−μ·ds). | R-01 |
| event-driven stepping | No fixed `dt`: the simulator advances to the next event (segment end, collision, friction boundary, `T_MAX = 12 s`) and moves the ball over that interval — a fast ball cannot tunnel through a peg. | `bbx/sim.py` (`BoardSimulator.run`), `T_MAX` |
| timeout encoding | A ball that never exits records exit_x = −1, exit_speed = 0, flight_time = time reached — the same vector everywhere. | `docs/02-CONTRACTS.md` |
| counting the family | Pick 1 of 12 slots for the peg, 1 of the remaining 11 for the wall, 1 of 10 for the friction cells: 12·11·10 = 1 320. | `enumerate_family`, R-02 |
| change event | A secret edit after step k: move a feature, swap its kind, or remove it — the new world must differ and stay in the grammar. | `make_change`, R-13 |
| resistor network *(tier 3)* | Ohm's law on a graph: conductances add in parallel, resistances in series; two layouts can give identical terminal readings. | R-21 |

## I — evaluation & process (integrator)
| concept | plain-language hook | where it bites |
|---|---|---|
| metric definitions | Each metric is an exact, frozen definition (docs/05) — otherwise two runs are not comparable. | `docs/05-EVALUATION.md` |
| kill criteria K1–K4 | The observation that would falsify each claim, written before the numbers exist. | `docs/05` §Kill criteria |
| claim → command → row | Every sentence with a number in it traces to a command and a row in RESULTS.md; `report-check` verifies the chain. | R-20 |

## Per-seat "answer without notes" questions (used at WRAP, `docs/09` step 4)
- **O**: "Why does it choose *that* probe?" · "Why can it stop and say two worlds are
  indistinguishable instead of guessing?" · "Why is a posterior better than one best guess?"
- **G**: "How do you know the agent never saw the hidden world?" · "What does the table compare,
  and what would falsify the claim?"
- **B**: "What does one probe simulation actually compute?" · "Why is the simulator the ground
  truth and not a learned model?"
- **I**: "What would make claim C1 false, and where would you see it?"
- **Everyone**: the four claims in one sentence each; the three judge questions; the `docs/06`
  must-say sentences, verbatim.
