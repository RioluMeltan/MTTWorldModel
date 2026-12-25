# 10 · Domain options — scored, for the team's decision (17 Dec 2026)

**Status: historical options; implemented MVP scope is settled (docs/08 Q2, ADR-0001).**
The core is the 2D board, R-26 adds its 3D reveal, and R-21 supplies the resistor second domain.
The scoring and schedule estimates below record the 17 Dec comparison, not an open redesign
or the current queue. Nothing in the inference stack depends on that comparison: `Belief`, `Selector`, `run_episode`
and the eval protocol take a `Predictor` callable, so a domain change rewrites the `B` modules
(`sim.py`, `family.py`, `changes.py`) and the world-builder panel — not the posterior, the
selectors, the ladder tiers 2–3 beats, or the evaluation.

## Scoring frame
Weights come from the track page (17 Dec): judges ask *interactive & consistent*? *complete pipeline,
demoable live*? *real use*? — plus our own four claims (C1–C4) and the **28 Dec MVP** clock.

| weight | criterion | what it measures |
|---|---|---|
| 25 % | **W1 Track fit** | the judge's three questions; the track page's vocabulary ("worlds you can step into, that change and respond"); how easily a lay judge reads it in 90 s |
| 25 % | **W2 Depth vs C1–C4** | can all four claims be measured, and is C3 (identifiability + "give me one sensor") constructible |
| 20 % | **W3 Feasibility by 28 Dec** | rollout cost, dependencies, build time to S2 with 3 seats + agents |
| 15 % | **W4 Spectacle** | 90-second legibility: does the audience see the world narrow, predict, refuse, recover, open |
| 15 % | **W5 Real-world anchor / originality** | is the "real use" sentence honest and non-generic |

5 = best. Weighted = 0.25·W1 + 0.25·W2 + 0.20·W3 + 0.15·W4 + 0.15·W5.

## The candidates

### A — 2D hidden-physics board (current, ADR-0001)
Judge fills 1 peg + 1 wall + 1 friction cell on a 4 × 3 lattice → **1 320 worlds**; 27 allowed probes
(3 entries × 3 angles × 3 speeds); observation = `[exit_x, exit_speed, flight_time]` + timeout.
Grid per episode = 1320 × 27 = **35 640 rollouts** of an event-driven analytic trajectory (each ends at the exit or T_MAX = 12 s), evaluated in nested loops in
numpy → a second or two. No external dependency. Exact Bayes works from day one.
**Lose:** the word "step into" is not literal — it is a board you probe. A sceptic can call it a
puzzle unless the baselines are shown.
W1 3.5 · W2 5.0 · W3 5.0 · W4 4.0 · W5 3.0 → **4.18**

### B — A with a 3D presentation (the same core; R-26 pulled into tier 2)
One three.js box with a lid you orbit and open at reveal; the physics and inference are A's.
Cost: a scene + camera (~half a day of the generalist's time, not a new dependency); nothing in the
eval changes. This is the only option that buys W1 without touching W3 much: *the world you can
probe is a box you can look into*.
W1 4.5 · W2 5.0 · W3 4.0 · W4 5.0 · W5 3.0 → **4.38**

### C — Hidden water network (WNTR / EPANET)
Judge seals a small network with hidden topology / blocked valves / leaks; probes = boundary flows
or pressures; observations = a few pressure sensors. Both the real-world story (K6) and the
identifiability story (equivalent resistances) are strong.
**Cost:** a single EPANET solve through WNTR is a few milliseconds (order of) → 35 640 solves ≈
1–2 minutes per episode, so the family must shrink to ~200 candidates or go to particles (SMC) from
day one, which changes R-03/R-05 assumptions and pushes R-16 into the critical path. Extra deps
(`wntr`), a hydraulic parameter model, and a builder UI for a network instead of a grid.
W1 4.0 · W2 4.5 · W3 2.5 · W4 3.5 · W5 5.0 → **3.90**

### D — Hidden resistor network (linear, 6 terminals)
Fastest to simulate and the cleanest identifiability maths (Y–Δ / equivalent resistance, exactly
the "two insides, one outside" story). But static: no flight time, no dynamics, the change beat is a
switch; spectacle is lowest.
W1 2.5 · W2 4.0 · W3 5.0 · W4 2.0 · W5 4.0 → **3.53**

### E — 3D robot / terrain playground (pybullet or similar; the team has a desktop RTX 4080 + an 8 GB laptop GPU, no 3D-sim box)
A robot pushes a ball across hidden terrain (friction, obstacles) — the track page's own example
("robot simulation playground"). Strongest "step into" reading.
**Cost:** a 3D physics scene, camera, non-determinism risk, GPU flipping under a 3-seat repo, and
physics tuning that eats days; identifiability needs constructing inside the 3D scene; evaluation
speed is acceptable only with a reduced family. Doable in a 3-week hackathon, not in 10 days
with the rest of the ladder.
W1 4.5 · W2 4.0 · W3 2.5 · W4 5.0 · W5 4.0 → **3.98**

### F — Game-rule induction in a small world ("a game world that reacts to players")
Hidden *rules* rather than hidden geometry: a small world with a grammar of mechanics (gravity
direction, magnet tiles, teleport pairs, …); the AI must find which rules are active and predict
the effect of a move it never made.
Most literal fit to the track sentence and the best story; but the rule grammar must be designed
and frozen before the first simulator line, the equivalence class is harder to define cleanly, and
the "change" beat has to be a rule change not a moved peg. Highest design risk for the clock.
W1 4.5 · W2 3.5 · W3 3.0 · W4 4.5 · W5 2.5 → **3.65**

### G — Continuous-parameter board (same board, continuous peg positions/radii)
Highest "real world" realism, but needs SMC from day one (R-16 first), so W3 collapses before the
MVP. Later refinement of A, not a replacement.

## The table
| option | W1 track fit | W2 depth | W3 feasible by 28 Dec | W4 spectacle | W5 real use | **weighted** |
|---|---|---|---|---|---|---|
| **A** 2D board | 3.5 | 5.0 | 5.0 | 4.0 | 3.0 | 4.18 |
| **B** A + 3D presentation | 4.5 | 5.0 | 4.0 | 5.0 | 3.0 | **4.38** |
| C water network (WNTR) | 4.0 | 4.5 | 2.5 | 3.5 | 5.0 | 3.90 |
| D resistor network | 2.5 | 4.0 | 5.0 | 2.0 | 4.0 | 3.53 |
| E 3D robot playground | 4.5 | 4.0 | 2.5 | 5.0 | 4.0 | 3.98 |
| F game-rule induction | 4.5 | 3.5 | 3.0 | 4.5 | 2.5 | 3.65 |
| G continuous board (SMC) | 4.0 | 5.0 | 2.0 | 4.0 | 3.5 | 3.78 |

## Recommendation
**B — keep A's core and pull R-26 (three.js box) from tier 4 into tier 2.** Best weighted score,
no new dependency, and it buys the track's "world you can step into" reading without putting the
28 Dec clock at risk. Keep the second-domain claim (R-21) as the resistor or water network in
January, not now.

**Decision rules** — when the team's answer differs:
- If the team accepts ~30 % schedule risk and wants the strongest track story → **E** or **F**.
  For F the rule grammar must be frozen in 48 h; the inference rungs (O) are reusable.
- If the team wants the real-world story to carry the pitch → **C** (add ~1 day for `wntr` + the
  network builder, shrink the family to ~200, plan for SMC earlier).
- If depth on identifiability is the whole point → **D** as the core (loss: the dynamics and change
  beats are weaker; keep A as the second domain).
- **Do not mix** core domains before the MVP; "two domains" is R-21 and a January item.

**Cost of changing your mind later.** Deciding by **19 Dec** (before R-02 lands): ~0 rungs re-done.
Deciding by **22 Dec**: re-do R-01, R-02, R-04 and the builder panel in R-09 (≈ 1–1.5 days of the
physics seat + a day of the generalist). Deciding after 24 Dec: the MVP slot is gone — ship A.
