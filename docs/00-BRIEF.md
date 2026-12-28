# 00 · Brief — what we are building

**One line.** A hidden-physics box built by the judges; an AI that learns what is inside from a
few active probes, keeps every world that still fits, predicts probes it has never run, and says
out loud when the data cannot decide.

Track: World Model — neXus × Hackbridge 2027. **MVP due 28 Dec 2026**; semi-final 22–24 Jan 2027,
Guangzhou. The DeepSeek model runs two seats: `I` integrator (Hermes, this machine — docs, ladder,
eval, no code) and `O` opencode (OpenCode on the user's machine — inference code); the user is the
ML person who directs both. `G` generalist (codex-a, Codex) · `B` physics (codex-b, Codex).

## The problem
Someone hands you a system you cannot open: an opaque box with hidden internal structure. You may
poke it, and every poke costs time or money. You need to predict what it will do under an
intervention you have not tried, and to act on that prediction — install a sensor, pick a design,
choose a route. The honest answer is sometimes: *two different insides explain everything I have
seen, and no poke available to me separates them.*

## The world (bounded on purpose)
The box is a 2D board (`Board`, 12 × 8) with a 4 × 3 lattice of feature slots. A hidden world is a
selection of slots filled with pegs, walls and friction cells (`WorldSpec`, grammar in
`bbx/family.py`): 1 peg + 1 wall + 1 friction cell on distinct slots = 12 · 11 · 10 = **1 320
worlds** for the default configuration. A judge picks one from this grammar and seals it. A probe
launches a ball through one of 3 entry slots at one of 3 angles × 3 speeds (**27 allowed probes**).
The sensors return exit position, exit speed and flight time, with noise. The agent never sees the
world.

That the hidden world is *inside our simulator* but *not inside our agent* is the whole point.

## Four claims, in order of ambition
| # | Claim | Measured by (docs/05-EVALUATION.md) |
|---|---|---|
| C1 | Active probe selection reaches a confident posterior in fewer probes than random probing | `probes_to_identify` over random / fixed / disagreement / eig |
| C2 | Keeping a posterior over worlds predicts unseen probes more accurately than committing to one best-fit world — **against `map_only`, which collapses after *every* observation (a different probe history)**; with EIG's observations held fixed the posterior-mean and MAP point forecasts tie (audit A08) | `cf_rmse_x`, `cf_rmse_speed`: posterior (eig) vs `map_only` |
| C3 | The agent distinguishes "not yet known" from "not knowable with the allowed probes", and names an added measurement (a new probe, not a board sensor) that splits the class — **where one exists**: the top advice fully splits 26 of 140 ambiguous classes (audit A03) | `identifiability_rate`; advice verified by simulation in `tests/test_identify.py` |
| C4 | On some injected changes the agent flags an invalid model and recovers; report detection over all changed episodes and recovery over the episodes that recovered within budget | detected_rate, change_latency, recovery_probes, false_alarm_rate |

**C3 is the beat nobody else will have** and the one the prior conversation called the project's
most distinctive moment: the agent can say when allowed probes cannot distinguish worlds and suggest an added measurement that narrows the class. It promises a unique answer only when that measurement separates every class member in noiseless simulation.
Protect it: no tier-1 or tier-2 rung may be dropped in a way that removes it.

**Prior art to cite, not to claim:** closed-loop battery optimisation (Stanford et al. 2020 — 224
fast-charging protocols, 16 days instead of 500+) already shows that AI can cut the number of
experiments [K12]. So **C1 is a demonstration, not a novelty claim**; the delta we own is C3 (saying
when no available probe can decide, and naming the one sensor that would) and C4 (noticing the world
changed).

## The economic frame — the value of the next measurement
*Net value of information = E[decision improvement] − cost of acquiring it.* A probe is worth paying
for only if it can change a decision; a probe that cannot change any decision is not worth its cost,
however informative it sounds. The selector computes expected information gain per unit cost
(`eig_per_cost`, R-19); R-52 defines the decision as the launch with highest expected exit speed
(a timeout has zero utility). `probes_to_decision` counts probes until every observationally
distinct class with mathematical posterior support favors that same launch, even if its
floating-point weight rounds to zero. This is a conservative certificate:
no allowed probe can change the action. The generated seed-0, N=1000, B=8 board report gives
`probes_to_decision = 9.00000` (unresolved score B+1), so this strict certificate shows no
early decision stop or decision-probe savings in that run. C3 is its sharpest form: *no available probe can resolve the surviving class; an added measurement may split it* — a statement about the value of a measurement we do not own yet. The full brainstorm behind this frame (12 problems, six kinds of unknowability, the VOI formula)
is digested in `knowledge/INFORMATION-COST.md` — a post-hackathon research agenda, not a rung.

**The anchor we quote — underground service-line surveys** (leader decision, 22 Dec 2026): EPA 2024
unit costs [K11] — visual check **$40.50**, vacuum excavation **$371.81**, mechanical excavation
**$1,490** per pipe; a city with 100 000 lines is ≈ **$30 M** of inspection at $300 each. It has the
shape of our board: probes of different cost and informativeness, a prior from incomplete records, a
decision at the end. A labelled analogue, never an accuracy claim. (The other candidate — geothermal
wells, DOE **$6–10 M** per well, *the most probable spot is not the most informative next hole*
[K13] — stays in the notes only; it is not the anchor we quote.)

## Why this is not a toy (the "why AI" answer)
Every claim is a comparison under one protocol: same prior, same budget, same sensor noise, same
hidden worlds (paired). Baselines: random probing, a fixed probe sequence, and a single-world
MAP-only agent. Where the analytic simulator is the forward model, the AI contribution is
**inference under limited interaction** — posterior maintenance, experiment design, identifiability,
change detection. A learned surrogate (R-17) and an amortised posterior (R-18) are rungs with gates:
they must beat the analytic baseline on a metric, or they are reported honestly as not winning.

## What we are deliberately NOT doing
- No arbitrary judge-drawn worlds — infinite hypothesis space, inference impossible. The grammar is the contract.
- No GNN / Transformer / LLM stack for its own sake. Tier-3 rungs carry gates.
- No real accuracy claim from synthetic data. The real-world anchor is a labelled slide (R-27:
  underground service-line survey — see §The economic frame), not a field claim.
- No ten modules at 50%. Ship line **S2** (the 90-second demo) is the project; tiers 4–5 are garnish.
- No hardware. R-22 (ESP32 resistor bench) is cut — no parts can be obtained; every demonstration is
  software, and the R-21 resistor domain is simulated, not bench-measured.

## What the judge sees
The timed demo follows [the 90-second script](06-DEMO-90S.md). The judge builds and
seals a board. The agent chooses a launch, narrows the candidates, then predicts an
untried launch. It shows why the remaining worlds agree on every allowed probe and
suggests extra launches that could separate them. The judge changes the hidden board.
The agent detects the change and recovers. The judge opens the box and compares the
results with the baselines.

## The track in its own words (site screenshots, 17 Dec 2026)
- **Track 01 — World Model AI:** *"Beyond words: AI that understands and generates worlds you can
  step into, that change and respond."*
- **What it covers:** 3D scenes and video from text/images · physics and environment simulation that
  predicts what happens next · agents that learn and act in virtual worlds · games, simulation
  training and digital twins.
- **What judges look for:** **Is the world interactive and consistent? Is the pipeline complete and
  demoable live? Is there a real use for it?**
- **Tools they expect:** 3D generative models · video generation · Unreal / Unity / three.js ·
  physics engines · reinforcement learning.
- **Their example projects:** text→playable multiplayer 3D scene · robot simulation playground · a
  game world that reacts to players.

**Where we sit in that vocabulary.** Our core is a 2D hidden-physics board — a deliberate reduction
of "an environment that predicts what happens next": same inference problem, ~1000× cheaper
rollouts, every claim measurable. What must be legible on stage: (a) the board is a *world you can
probe and that changes and responds* (R-13 is that phrase); (b) the forward model is a physics
engine we wrote (R-01), not a call into a black box; (c) the three.js box with a lid (R-26) is the
same rung in their vocabulary — the first thing to pull forward if S2 lands early; (d) "interactive
and consistent" = the judge builds and seals (R-09) + the unseen probe is predicted before it runs
(R-10); "demoable live" = the S2 gate; "real use" = the R-27 anchor + C3's "which sensor should I
install?".

## Evidence (filled ONLY from `docs/RESULTS.md`)
Source: `docs/RESULTS.md` — seed 0, N = 1000 worlds, budget B = 8; means with paired 95 % bootstrap
intervals (1 000 resamples).

| Claim | Metric | Value | Where |
|---|---|---|---|
| C1 | probes_to_identify, eig vs random | **3.74500** [3.68495, 3.80300] vs **8.03100** [7.91600, 8.13405]; solved@8 1.00000 vs 0.28300; top1_acc 1.00000 vs 0.54300 | RESULTS.md |
| C2 | cf_rmse_x and cf_rmse_speed, posterior (eig) vs map_only | cf_rmse_x **0.00000** vs **0.26295** [0.25170, 0.27489]; cf_rmse_speed 0.00000 vs 0.30440 [0.29297, 0.31542]; cf_coverage 1.00000 vs 0.64590 | RESULTS.md |
| C3 | identifiability_rate | **0.50200** [0.47100, 0.53300] — about half the worlds have an ambiguous twin; the advice splitting a class is verified in `tests/test_identify.py` (no RESULTS row yet) | RESULTS.md |
| C4 | detection latency; recovery probes | detected_rate **0.49500** · change_latency **1.27677** · recovery_probes **2.31412** · false_alarm_rate **0.00100** | RESULTS.md |

C4 denominator note: detection was observed in 495 of 1,000 changed episodes. The recovery mean uses the 347 episodes that recovered within budget, among the 495 detected. All 1,000 changes remain in the detection-rate denominator, including 65 whose noiseless response is identical on every allowed probe; the control false-alarm count was 1 of 1,000.

Every number here is copied from `docs/RESULTS.md`, which is generated by `uv run bbx eval --all`
(docs/01-PRINCIPLES.md rule 3). Re-run the command before quoting one; re-copy if it moved.

## Constraints and assumptions
- 3 people: the user (ML expert) driving OpenCode (DeepSeek); a generalist (Codex); a physics
  person (Codex). Hardware ([`docs/08`](08-OPEN-QUESTIONS.md) Q4): user = RTX 5070 Laptop (8 GB, the demo machine),
  generalist = **RTX 4080** (corrected 17 Dec — the strongest GPU on the team; runs the eval
  harness), physics = weak laptop now (the slowest machine, performance floor) + a home desktop
  (~RTX 3070) **only reachable from 27 Dec — no rung may depend on it**. **Everything through the
  MVP is CPU numpy** — no GPU, no torch, no CUDA installs before 28 Dec; tier-3 learned rungs are a
  January item and train fine on the 4080 or the 5070 (or CPU at our scale).
- **MVP due Mon 28 Dec 2026** → submission-ready Sun 27 Dec, freeze after ([`docs/adr/0004`](adr/0004-mvp-28-dec.md)).
  That gives ~10 working days: tier 1 by 20 Dec, tier 2 (S2 = the demo) by 26 Dec.
- The implemented MVP domain is the 2D hidden-physics board in ADR-0001; R-26 renders that board
  in 3D, and R-21 adds the resistor second domain. `docs/10-DOMAIN-OPTIONS.md` preserves the
  historical alternatives. Any future domain change touches the simulator + family rather than
  the domain-agnostic inference contract.
- The research phase is over. New doubts go to `docs/08-OPEN-QUESTIONS.md`, not into a redesign.
