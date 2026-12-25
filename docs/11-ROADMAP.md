# 11 · Roadmap — stage gates, no dates, and how the team keeps moving by itself

The MVP date (28 Dec) is the only dated gate. After it everything is **evidence-driven**: a stage
opens when the previous gate's evidence is green — which any seat can check and any seat can record.
The leader (the user) stays in charge: they can hold, cut, reassign, park, and call wrap at any
time; the default when they say nothing is **forward motion**.

**Roles.** Leader = the user · `O` opencode (inference) · `G` generalist · `B` physics · `I`
integrator (Hermes: docs, ladder, ADRs, no code — a reviewer and scribe, **not a gate**).

```
stage 0 boot ──R-00 check──▶ stage 1 core loop ──S1 gate──▶ stage 2 hero beats = MVP
   ──S2 gate + WRAP──▶ stage 3 depth ──S3 gate──▶ [stage 4 stretch?] [stage 5 QoL?]  (leader picks)
   ──▶ R-38 final pack & freeze (the last rung) ──▶ WRAP / submit / freeze
```

## The self-sustaining loop (read this first)

1. **Sync first** (`git fetch origin && git status -sb`; behind → `git pull --rebase`), then **read the
   `STATE` line** at the top of `docs/03-LADDER.md` — it names the open stage, the gate
   just passed and the next gate. Any seat may update it, only in the way below. *(Async: the three
   seats work on different clocks — a clone can lag a claim or a merge. Fetch first, and read
   `docs/07-WORKFLOW.md` §Asynchronous working: a claimed dep is `BLOCKED`, not yours to build.)*
2. **Pick the next rung** = the highest row in the open stage with status `[ ]`, your owner letter,
   all deps `[x]`. Tick **your own row** to `[~]` (in the claim commit), append `CLAIM R-xx <UTC>` to
   `progress/<you>.md`. Never touch another seat's row.
3. **Branch** `r/<RUNG>-<slug>` → build to the acceptance cell → tests → commit `[R-xx]` → push →
   **open the PR and squash-merge it yourself once acceptance is green** (the leader or the integrator
   may block with a one-line comment; otherwise no one waits). Tick your row to `[x]`, append
   `DONE R-xx <sha> <result>`.
4. **Nothing claimable?** A dep is a stub → `BLOCKED R-xx waiting on R-yy (<seat>)` + next unblocked
   rung. Your queue in the open stage is empty → report `queue empty — awaiting gate`; meanwhile do
   the standing non-rung job: review an open PR, reread your CONCEPTS rows, check the demo script
   still matches what exists. A later stage closed → do **not** start it.
5. **Closing a stage (automatic).** The seat that lands a stage's **last** rung (all rows `[x]`, or
   `[!]` cut by the leader):
   - runs the gate evidence command (the gate line in the stage below),
   - pastes its output into its own `progress/<seat>.md` as `GATE Sx <one-line result>`,
   - edits the `STATE` line in `docs/03-LADDER.md`: `STAGE <N+1> open · gate passed: Sx · next gate: S<N+1>`,
   - says in its 5-line report `GATE Sx PASSED — stage N+1 open`.
   From that commit, the next stage's rungs are claimable by everyone. **No message from the leader
   or the integrator is required.** If the evidence is not green, do not open — write
   `GATE Sx FAILED <what is missing>` in your progress file and report the blocker.
6. **The leader's hold.** The leader may at any time post a one-line decision in chat:
   `HOLD STAGE N` (the STATE line gets `· HOLD by leader` and nobody claims from that stage until
   `RELEASE`), `CUT R-xx` (`[!]`), `PARK <idea>` (Parking), `REASSIGN R-xx → <seat>`, `WRAP`
   (`docs/09`), `DOMAIN: A|B` (at S1 only), `OPEN STAGE 4|5` / `PULL R-xx` (those two stages are the
   **only** ones that never auto-open). Seats obey the leader's line; the integrator records it.
7. **Nothing is ever blocked on the integrator.** Ladder row ticking, merging and gate calls are all
   a seat's own action. The integrator updates docs, writes ADRs, reviews, keeps the ledger honest.

## The stages

### Stage 0 — Boot (done) · `R-00`
Evidence: `uv run pytest` 19 passed, `uv run bbx verify` lists 9 stubs, docs 00–11, prompts, skills,
`knowledge/CONCEPTS.md`, ADRs 0001–0005. STATE line: `STAGE 1 open`.

### Stage 1 — Core loop · gate **S1** · R-01 … R-08
| who | rungs, in order |
|---|---|
| B | R-01 sim-core → R-02 family → R-04 predict-grid |
| O | R-03 belief → R-05 selectors |
| G | R-08 ui v1 (fixture trace, unblocked) → R-06 loop → R-07 eval v1 |

**Gate S1 evidence (the seat that lands the 8th rung runs this):**
`uv run bbx demo --scenario mini --budget 6` (true class in ≤ 6 probes, seed 0) ·
`uv run bbx eval --n-worlds 50 --budget 8 --seed 0 --out demo-out/results-quick.md` writes a scratch table with the four baselines in
< 5 min on the generalist's laptop, twice with the same numbers · `uv run bbx demo --serve --trace
tests/fixtures/trace_mini.json` renders · `uv run pytest -q` green · `uv run bbx verify` shows
R-01…R-08 implemented.
**After S1 opens stage 2 automatically.** The leader may still vote the domain here (`DOMAIN: A|B`);
a domain change re-opens only the B rows.
**Cut order if behind (leader):** simplify R-08 to a table (no canvas); never cut R-06 or R-07.

### Stage 2 — the five hero beats · gate **S2 = the MVP** · R-09 … R-15
| who | rungs, in order |
|---|---|
| G | R-09 judge-builder → R-14 open-the-box → R-15 spectacle |
| O | R-11 identifiability → R-12 sensor advisor → R-10 counterfactual (code side) |
| B | R-13 change injection (code side) |

G owns the loop wiring and the UI side of R-10/R-13; O owns the detection logic in R-13.
**Gate S2 evidence:** the `docs/06-DEMO-90S.md` script runs live 3× back to back, ≤ 90 s each, `--seed 0`,
no manual fixups · RESULTS.md current · reveal numbers read from the trace · control episode 0 false
alarms. (The backup video is **not** an S2 item: the team records `demo-out/90s.mp4` at R-38 — docs/09.) Then **WRAP (W-MVP, `docs/09` steps 1–4)** — seat FINAL
blocks, merge, `bbx eval` re-run, tag, submission package, **learning packs**.
**After the submission + WRAP, stage 3 opens automatically** (same automatic rule).
**Cut if behind (leader):** R-15 first, then simplify R-14. Never R-11, R-12, R-13.

### Stage 3 — depth · gate **S3** · R-16 … R-21, R-39
| who | rungs, in order |
|---|---|
| O | R-39 UI design pass (first — deps R-14, R-15 are done) → R-16 SMC → R-17 surrogate → R-18 amortised posterior → R-19 cost / value of information (was G) |
| G | R-20 ablations + report-check (light — the one stage-3 rung G keeps) |
| B | R-21 second domain (resistor network) |

**Gate S3 evidence:** `uv run bbx eval --n-worlds 1000 --budget 8 --seed 0 --all --out docs/RESULTS.md`
regenerates every number (N ≥ 100; the published run is N = 1000 — R-50) · `uv run bbx report-check` exits 0 · every claim quoted in `docs/00-BRIEF.md` §Evidence has a
row · R-16's row exists · R-17/R-18 have a verdict **either way** (win or honest loss) · R-39's
`docs/ui/` before/after screenshots exist and the checklist is ticked.
**After S3:** `R-38` (final pack) becomes claimable automatically. Stages 4 and 5 stay shut until the
leader opens them.

### Stage 4 — stretch · R-23 … R-27, R-45 · **leader-opened only, one rung at a time**
**R-22 live hardware is CUT (18 Dec, leader): no hardware can be obtained — the demo is software-only.**
R-23 beat-the-AI (B, was G) · R-24 plain-language "why this probe" (G, light) · R-25 parallel probes
(B; contract change → ADR first) · R-26 3D box render (O, was G) · R-27 real-anchor slide (G, light,
labelled synthetic) · **R-45 audit pass (A — the auditor seat; open by leader 21 Dec, any time; see
`prompts/08-auditor.md`)**.
**Staffing (18 Dec):** G is on vacation from 18 Dec on a much weaker laptop → G takes only light,
one-sitting rungs (S/M, no GPU, no long eval): R-20 in stage 3 and R-24/R-27 in stage 4. R-19 → O,
R-23 → B, R-26 → O.
**Rule:** each acceptance passes **and the 90 s demo still runs ≤ 90 s after adding it**. Default: skip.

### Stage 5 — quality of life · R-28 … R-37 · **leader-opened only**
One rule (`docs/03-LADDER.md` §Tier 5): *a judge uses it in the demo without being told it exists, and
the 90 s run gets no slower.* The leader closes it by calling WRAP.

### Stage 6 — the final rung · **R-38** final pack & freeze
`R-38` is the last rung: assemble the final package, learning packs, rehearsal, tag (`docs/09` steps
1–4). Owner `I` (with every seat's `FINAL` block). When `R-38` is `[x]`, the ladder is done; after
that only a demo-breaking fix or a README link may change. Later ideas go to **Parking** (R-40+), and
the leader opens a new stage to build one.

### Tier 6 — extra time (added 22 Dec) · **leader-opened, one rung at a time**
The recommended picks from the extra-time menu sit in `docs/03-LADDER.md` Tier 6: **R-46** optimal-policy
oracle · **R-50** N=1000 eval · **R-52** decision-driven stop rule · **R-56** phone-as-the-box · **R-60**
cost ladder · **R-62** VOI in dollars · **R-64** `bbx reproduce` · **R-65** blindness proof pack · **R-67**
auditor's disputed findings. Optional ideas stay in Parking (ignored for now); R-51 and R-61 were
dropped.

## Per-seat full queue (your whole path, start to finish)
| seat | queue in stage order (`‖` = a stage gate — auto, but don't cross one on your own before its evidence is green) |
|---|---|
| **B** physics | R-01 · R-02 · R-04 ‖ R-13 (injection) ‖ R-21 ‖ R-23 · R-25 [stage 4, leader] (R-22 cut) |
| **O** inference | R-03 · R-05 ‖ R-11 · R-12 · R-10 (code) ‖ R-39 (UI design pass) · R-16 · R-17 · R-18 · R-19 ‖ R-26 [stage 4, leader] |
| **G** generalist | R-08 · R-06 · R-07 ‖ R-09 · R-14 · R-15 ‖ R-20 ‖ R-24 · R-27 [stage 4, leader] — light, one-sitting rungs only while on vacation from 18 Dec |
| **I** integrator | ladder/state hygiene from progress files · ADRs · the S3 write-up table · R-38 pack · learning-pack prompt · reviews |
| **A** auditor (21 Dec) | R-45 audit pass — any time; re-run after a checkpoint. Files: `docs/AUDIT.md` · `progress/auditor.md` · small docs-text edits |

After a seat's list ends: review, or the leader reassigns an Owner, or it reports `queue empty` and
waits for the next gate/WRAP. A rung's Owner cell may change; the queue is a default, not a cage.

## The leader's loop — what stays with the user
- **Always available, always optional:** `HOLD STAGE N` · `RELEASE` · `CUT R-xx` · `PARK <idea>` ·
  `REASSIGN R-xx → <seat>` · `COVER R-xx → <seat>` (docs/07 §Cover) · `WRAP` · `DOMAIN: A|B` (at S1).
- **Exclusive to the leader:** opening Stage 4 or 5 (and pulling one rung at a time), accepting a
  negative result into the write-up as a claim, and the final freeze call.
- **Between gates:** read the 5-line reports (rung · passed · unverified · next · blocker); answer a
  blocker in one line; nothing else is needed for the team to keep moving.
- **The rule:** a stage opens on green evidence — not on hope. If the gate command has not been run,
  the answer is "not yet", and the seat that landed the last rung writes `GATE Sx FAILED <missing>`.

## Not in any stage
Parking ideas (R-40+), hardware the team does not own, anything that changes a claim without a
RESULTS row, and any rung claimed from a stage that is closed or held.
