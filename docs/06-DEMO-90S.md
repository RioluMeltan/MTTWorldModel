# 06 · The 90-second demo

The script is written **before** the code. If a rung does not appear in a beat below, it does not
get built before S2. Every beat maps to rungs, so "done" is checkable.

Assume the projector, **the demo laptop (the user's RTX 5070 laptop — it plays the backup)**, `uv run bbx demo --serve --scenario all --seed 0`, and one pre-recorded backup `demo-out/90s.mp4` on the desktop.
Total ≤ 1:30. The backup is recorded by the **team** (the leader), once, at the final pack (R-38, docs/09) — no agent records it, and there is no `--record` flag in `bbx demo`.

| t (s) | what the judge sees | what is said (one sentence) | rungs |
|---|---|---|---|
| 0:00–0:08 | the judge builder is open (panel, tools, **Demo layout** and **SEAL**) | "The judge builds a world — three hidden features on a board." | R-09 |
| 0:08–0:18 | judge presses **Demo layout** (or fills peg / wall / friction) and **SEAL**; the lid closes; the prior shows 1 320 worlds | "The judge builds a world, and then the lid closes: 1 320 possible insides." | R-09, R-15 |
| 0:18–0:28 | AI's first pick of the 27: entry 0 · +30° · speed 4 — expected information **3.566739 bits**; the ball launches | "Every probe costs one ball, so it picks the probe that splits the remaining worlds most." | R-08, R-05 |
| 0:28–0:42 | **Next probe** steps the posterior down: 1 320 → 21 → 5 → 3 → 2 worlds over the four probes (weights ≥ 0.0001) | "Four probes: from 1 320 worlds to two." | R-08, R-15 |
| 0:42–0:52 | at **Test prediction** the judge keeps the first untried probe (entry 0 · 0° · speed 3) → **Predict**: x 2.000 [1.918, 2.082] · speed 1.180 [1.097, 1.262] · time 4.619 [4.569, 4.668] → **Run probe**: the actual lands inside | "It predicts a probe it has never run — before the box answers." | R-10 |
| 0:52–1:02 | worlds **193** and **1194** agree on all 27 probes; the badge says no probe in the probe space separates them; three tied extra-launch options (entry 1 · −45° · speed 2 / 3 / 4, 1 bit each) split the pair | "Two worlds explain everything; nothing it is allowed to do can distinguish them — one extra launch can." | R-11, R-12 |
| 1:02–1:15 | the judge flips the hidden switch (after probe 4); probe 5 flags **UNEXPECTED — model may be invalid**; three more probes (counts 11 → 9 → 7 → 6) recover the posterior by step 8 | "Then the judge changes the inside. It notices within two probes, says its model is invalid, and recovers." | R-13 |
| 1:15–1:25 | press **Reveal**: truth board ‖ inferred board; numbers read from the trace: 8 loop probes (4 + 4), structural accuracy 3/3, exit RMSE 0.000 on 3 unseen probes, recovery 3 probes | "Here is the truth, and here is what it believed. The numbers on the right are its error, not ours." | R-14 |
| 1:25–1:30 | expand **Compare baselines · RESULTS.md**; results table from [RESULTS.md](RESULTS.md): random / fixed / map_only / disagreement / ours — 8.03 · 8.82 · 8.46 · 5.38 · 3.75 probes | "One protocol, five rows. Active probing, a posterior instead of a single guess, and the honesty to say what cannot be known." | R-07, R-20 |

*Live numbers are the `--seed 0` **Demo layout** run, checked against the trace in `docs/AUDIT.md`
§Demo number check and restated at N = 1000. A judge-built board takes a different probe path —
read the on-screen values if the judge builds their own world.*

## Timing budget
| beat | budget | rung owner | why it could slip |
|---|---|---|---|
| build + seal | 18 s | G | the panel takes too many clicks — the Demo layout button pre-fills a world, the judge only presses SEAL |
| probe 1 + rationale | 10 s | G / O | the caption reads as jargon — use R-24 wording |
| posterior narrowing | 14 s | G | animation too slow → step on; there is no speed control yet (R-31) |
| counterfactual | 10 s | G | interval too wide → it is what it is; say the number |
| identifiability + advice | 10 s | O | class may be a singleton on the judged world → scenario `ambig` exists for this |
| change + recover | 13 s | B / G | recovery takes 3 probes on the Demo layout (8 − 5) — say "three probes", not two |
| reveal | 10 s | G | numbers must be read from the trace, not typed |
| close | 5 s | I | keep the last sentence memorised |

**Stage 4 optional slide (R-27, after the timed close):** from the reveal, press **Real-world analogue**.
It shows EPA service-line investigation costs [K11] and one live value from generated RESULTS.md,
labelled synthetic. **Back to reveal** returns to the boards. This extra slide is outside the
90-second core script; the timed path needs no additional click.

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
