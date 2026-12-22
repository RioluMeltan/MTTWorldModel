# 06 · The 90-second demo

The script is written **before** the code. If a rung does not appear in a beat below, it does not
get built before S2. Every beat maps to rungs, so "done" is checkable.

Assume the projector, **the demo laptop (the user's RTX 5070 laptop — it plays the backup)**, `uv run bbx demo --serve --scenario all --seed 0`, and one pre-recorded backup `demo-out/90s.mp4` on the desktop.
Total ≤ 1:30. The backup is recorded by the **team** (the leader), once, at the final pack (R-38, docs/09) — no agent records it, and there is no `--record` flag in `bbx demo`.

| t (s) | what the judge sees | what is said (one sentence) | rungs |
|---|---|---|---|
| 0:00–0:08 | a dark board, sealed; 1 320 faint candidate worlds behind the lid | "This box was built by the judges. Its inside is hidden. The AI knows one thing: which 1 320 worlds are allowed." | R-09, R-15 |
| 0:08–0:20 | judge fills slots (peg / wall / friction) on the panel and presses **SEAL** | "The judge builds a world, and then the lid closes." | R-09 |
| 0:20–0:30 | AI picks probe 1 from the 27; a caption: *probe 2·0·+30° — expected information 0.41 bits*; ball launches | "Every probe costs one ball, so it picks the probe that splits the remaining worlds most." | R-08, R-05 |
| 0:30–0:45 | posterior bars: 1 320 → ~40 → 6 → 2; entropy waterfall descends; ghost worlds thin out | "After five probes, six worlds, then two." | R-08, R-15 |
| 0:45–0:55 | judge asks for an unrun probe; AI prints a predicted exit position with an interval; the simulation runs; actual lands inside | "It predicts a probe it has never run — before the box answers." | R-10 |
| 0:55–1:05 | two worlds remain; badge: **NO PROBE IN THE 27 SEPARATES THESE TWO**; then a ranked list, top row highlighted: *+1 sensor at (x, y) → separates them in 1 probe* | "It stops. Two worlds explain everything; nothing it is allowed to do can tell them apart. And it says which one extra sensor would." | R-11, R-12 |
| 1:05–1:15 | judge flips a hidden switch; next prediction misses; banner **UNEXPECTED — model may be invalid**; two quick probes; posterior re-forms on a new world | "Then the judge changes the inside. It notices within two probes, says its model is invalid, and recovers." | R-13 |
| 1:15–1:25 | **OPEN THE BOX**: truth board ‖ inferred board; numbers: probes used 8, structural accuracy, counterfactual error, recovery probes | "Here is the truth, and here is what it believed. The numbers on the right are its error, not ours." | R-14 |
| 1:25–1:30 | results table from [RESULTS.md](RESULTS.md): random / fixed / map-only / ours | "One protocol, four baselines. Active probing, a posterior instead of a single guess, and the honesty to say what cannot be known." | R-07, R-20 |

## Timing budget
| beat | budget | rung owner | why it could slip |
|---|---|---|---|
| build + seal | 12 s | I | the panel takes too many clicks — pre-fill a world, judge only presses SEAL if time is short |
| probe 1 + rationale | 10 s | A | the caption reads as jargon — use R-24 wording |
| posterior narrowing | 15 s | I | animation too slow → reduce to 2× speed |
| counterfactual | 10 s | A | interval too wide → it is what it is; say the number |
| identifiability + advice | 10 s | A | class may be a singleton on the judged world → scenario `ambig` exists for this |
| change + recover | 10 s | B+A | recovery takes > 2 probes → retune threshold before the event |
| reveal | 10 s | I | numbers must be read from the trace, not typed |
| close | 5 s | I | keep the last sentence memorised |

## Must-say sentences (rehearse verbatim)
1. "It picks the probe that splits the remaining worlds most."
2. "Two worlds explain everything, and nothing it is allowed to do can separate them."
3. "The numbers are its error, not ours."
4. "It is a world you can probe — and that changes and responds."

**Judge-facing vocabulary to echo** (the track page's own words, 17 Dec 2026): *interactive and
consistent* · *complete pipeline, demoable live* · *a real use for it*. Do not say "Bayesian
posterior" before the judge has seen the bar chart move; say "it keeps every world that still fits".

## If it breaks on stage
1. `demo-out/90s.mp4` (recorded by the team from a clean `--seed 0` run at the final pack) plays; say
   the same sentences over it.
2. If the server dies mid-demo: switch to the recording (item 1) and explain afterwards. There is no
   `--record` flag in `bbx demo` — the recording is made with any screen recorder by the team.
3. Never debug live for more than 10 seconds: switch to the recording, explain afterwards.

## Rehearsal checklist (before S2 is called done)
- [ ] three consecutive runs, each ≤ 90 s, `--seed 0`, no manual fixups
- [ ] a person who has not read the docs watches once and can say what happened
- [ ] the numbers shown match the current `docs/RESULTS.md` (R-20 check)
- [ ] after the change beat, the false-alarm counter is 0 on the control run

**Not an S2 item:** the backup video `demo-out/90s.mp4` is recorded by the team at the final pack
(R-38, `docs/09`), not by an agent — the S2 rehearsal is the live run only.
