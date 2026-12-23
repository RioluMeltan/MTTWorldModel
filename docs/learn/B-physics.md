# BLACK BOX: the physics behind one probe

Physics seat learning pack · source: `knowledge/CONCEPTS.md` § B, `bbx/sim.py`, `bbx/contracts.py`, `bbx/family.py`, and `bbx/resistors.py`. The board is a synthetic model, not a claim about real service lines.

## Contents

1. Position, direction, and launch speed
2. Bounces: walls, blocks, and pegs
3. Friction, event stepping, and timeout
4. The list of possible worlds and repeatability
5. Hidden changes and the resistor domain
6. Answer without notes

## 1. Position, direction, and launch speed

**Two-dimensional position.** A point on the board has a horizontal coordinate `x` and a vertical coordinate `y`. The board is 12 units wide and 8 units high. The top edge is `y = 0`; larger `y` means farther down. A probe is one ball launch from the top. At constant velocity, new position equals old position plus velocity times elapsed time.

**Launch direction.** The probe chooses an entry, an angle, and a speed. Angle zero points straight down; a positive angle points right. If the speed is `v` and the angle is `a`, horizontal velocity is `v × sin(a)` and downward velocity is `v × cos(a)`. The default probe space has 3 entries, 3 angles, and 3 speeds: `3 × 3 × 3 = 27` legal launches.

**Worked example.** The demo's first launch has angle `+30°` and speed `4`. Its horizontal velocity is `4 × sin(30°) = 2` units per second; its downward velocity is `4 × cos(30°) ≈ 3.464` units per second. The simulator follows that direction until the next event changes it. A straight-down, speed-2 launch on an empty 8-unit-high board would reach the exit line after `8 ÷ 2 = 4` simulated seconds.

**Check yourself — position.**

1. Does `y` increase toward the top or bottom? **Bottom.**
2. Where is the top edge? **At `y = 0`.**
3. At constant velocity, what moves position forward? **Velocity multiplied by elapsed time.**

**Check yourself — launch.**

1. Which way does a positive launch angle steer? **Right.**
2. What is horizontal velocity at angle zero? **Zero.**
3. How many default launches are legal? **27.**

## 2. Bounces: walls, blocks, and pegs

**Wall reflection.** A vertical boundary reverses horizontal velocity and leaves vertical velocity alone. A horizontal boundary does the reverse. The board's left, right, and top edges reflect; crossing the bottom edge ends the launch. A hidden wall feature is an axis-aligned square, so its faces use the same rule. This is elastic reflection: a bounce changes direction but not speed by itself.

**Peg reflection.** A peg is a circle at a slot centre. At contact, imagine a short line from the peg centre to the ball: that line is the surface normal. The ball's velocity component along that normal reverses; the component along the tangent remains. In symbols, reflected direction `r = d − 2(d · n)n`, where `d` is the incoming unit direction and `n` is the unit normal. The dot means “take the part of one direction along another.”

**Worked examples.** If a ball approaches a vertical wall with velocity `(2, 3)`, it leaves with `(-2, 3)`. For a head-on peg hit, a ball moving straight down with direction `(0, 1)` meets the peg's top, whose outward normal is `(0, -1)`; it reflects straight up as `(0, -1)`. An off-centre hit deflects sideways instead.

**Check yourself — walls and blocks.**

1. What changes in a vertical-wall bounce? **The horizontal velocity changes sign.**
2. What changes in a horizontal-wall bounce? **The vertical velocity changes sign.**
3. Does a friction-free bounce itself slow the ball? **No.**

**Check yourself — peg.**

1. What shape is the peg? **A circle.**
2. What direction is its surface normal? **From the centre to the contact point.**
3. Why can a peg send a ball sideways? **An off-centre contact has a slanted normal.**

## 3. Friction, event stepping, and timeout

**Friction decay.** A friction feature marks one whole lattice cell. As the ball travels distance `s` inside that cell, its speed is multiplied by `exp(-μs)`, where `μ` (mu) is that cell's friction strength and `exp` is the exponential function. Speed loses a fraction according to *distance travelled*, even when the ball bounces inside the cell. The simulator integrates elapsed time consistently with the changing speed.

**Event stepping and tunnelling.** The simulator does not move in fixed time slices. It solves for the nearest event along the ball's ray: a board edge, square wall, peg circle, friction-cell boundary, or time limit. It moves exactly to that event and then continues with the new direction or speed. A coarse fixed step could jump across a narrow peg without noticing it; solving for the first contact prevents that form of tunnelling.

**Timeout encoding.** If the ball has not crossed the bottom exit by `T_MAX = 12` simulated seconds, its observation is the fixed vector `exit_x = -1`, `exit_speed = 0`, `flight_time = 12`, with `timeout = true`. A timeout is not a position on the board. The same encoding is used by a single rollout and by the world-by-probe grid.

**Worked example.** With friction strength `μ = 0.35` and travel distance `s = 2`, speed is multiplied by `exp(-0.35 × 2) = exp(-0.7) ≈ 0.497`. A speed of `4` would become about `1.99` after that distance. The calculation describes the friction rule; a particular board may bounce or leave the cell sooner.

**Check yourself — friction.**

1. What makes speed fall in a friction cell: elapsed time or distance? **Distance travelled.**
2. Does `μ` describe the friction strength or the board width? **Friction strength.**
3. If travel distance is zero, what is the speed multiplier? **`exp(0) = 1`.**

**Check yourself — event stepping.**

1. Does this simulator use a fixed time step? **No.**
2. What event might interrupt a straight segment? **A collision or a friction-cell boundary.**
3. Why find the first contact exactly? **So a fast ball cannot skip through a narrow object.**

**Check yourself — timeout.**

1. What is the encoded exit position on timeout? **`-1`, a sentinel, not a board coordinate.**
2. What is the timeout speed? **Zero.**
3. What simulated time triggers the timeout? **12 seconds.**

## 4. The list of possible worlds and repeatability

**World grammar.** The default board has 12 slots in a 4-column, 3-row lattice. A legal hidden world contains one peg, one square wall, and one friction cell, all in different slots. The peg has 12 choices, the wall has 11 remaining choices, and friction has 10: `12 × 11 × 10 = 1,320` worlds. Before seeing evidence, the agent can enumerate every one. For 27 probes, a full noiseless prediction grid contains `1,320 × 27 = 35,640` rollouts.

**Determinism and seeding.** `BoardSimulator.run(world, probe)` has no random noise. Repeating the same world and probe produces exactly the same observation, including timeout encoding. Only `SensorConfig.corrupt` adds sensor noise; a seeded generator makes those noisy readings repeatable for a test or benchmark. The simulator is the defined ground truth *inside this synthetic task*: it implements the rules that create the observations. A learned surrogate may imitate it but must be measured against it.

**Worked example.** Imagine the peg has already taken slot 1. The wall cannot use slot 1, leaving 11 choices. After the wall takes another slot, friction has 10 choices. Choosing an illegal repeated slot would count a world twice or create an impossible board, so the enumerator never does it.

**Check yourself — world grammar.**

1. Why is the world count `12 × 11 × 10`, rather than `12³`? **Features occupy distinct slots.**
2. How many pegs are in a default world? **One.**
3. What does the prediction grid hold? **One noiseless three-channel result for each world and legal probe.**

**Check yourself — repeatability.**

1. Does the physics simulator draw random sensor noise? **No; `SensorConfig.corrupt` does.**
2. What stays identical when a world and probe are repeated? **The noiseless observation.**
3. Why set a random seed for evaluation? **To repeat the noisy readings and world sample.**

## 5. Hidden changes and the resistor domain

**Hidden change.** A change event quietly replaces the world after a chosen probe step. The injector can move a feature, exchange unlike features, or remove a surplus feature when the grammar permits it. The agent receives the next probe outcome, not the new layout. A changed layout need not be observable: in the seeded evaluation, 65 of 1,000 injected changes have identical noiseless readings on every allowed probe. Detection is therefore reported over *all* changed episodes, with that limitation disclosed.

**Second domain: a resistor network.** A resistor is a component that opposes electric current. Ohm's law says voltage difference equals current times resistance: `V = I × R`. The second domain uses six terminals and a finite family of chain, ring, star, and equivalent mesh networks. A probe injects a chosen current at one terminal and reads terminal voltages. Different internal networks can have the same external readings, just as different boards can have the same ball outcomes. The agent's belief and probe selector operate on a simulator's public predictions in either domain.

**Worked example.** A current of `2` milliamperes through a `0.5` kilo-ohm resistor gives `2 × 0.5 = 1` volt. Here “milli” means one thousandth and “kilo” means one thousand; the factors cancel. This is an Ohm's-law illustration using the domain's legal current and resistance values, not a claim that every network probe reads one volt.

**Check yourself — hidden change.**

1. What does the agent see immediately after a hidden change? **Only the next noisy probe outcome.**
2. Can every change be detected with the allowed probes? **No; some changed worlds give identical readings.**
3. Why does the detector retain all changes in its denominator? **The test must include hard and invisible cases.**

**Check yourself — resistor domain.**

1. What relates voltage, current, and resistance? **Ohm's law: voltage equals current times resistance.**
2. Can distinct internal networks have the same terminal readings? **Yes.**
3. Why is this domain a useful check? **It tests the same inference loop with different physics and another kind of ambiguity.**

## 6. Answer without notes

> **What does one probe simulation actually compute?** It starts a ball at the selected entry with the selected speed and angle, follows straight segments between exact collision and friction-boundary events, reflects at walls and pegs, decays speed inside friction cells, and returns exit position, exit speed, flight time, or the fixed timeout encoding.

> **Why is the simulator ground truth rather than a learned model?** The synthetic task defines its world by these deterministic physics rules. The judge's hidden layout and a probe determine the noiseless outcome; sensor corruption is added only afterward. A learned model is an approximation whose predictions are checked against this simulator.

The source-of-truth details are in `bbx/sim.py` and `docs/02-CONTRACTS.md`. The family count and resistor grammar are in `bbx/family.py` and `bbx/resistors.py`.
