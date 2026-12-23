# 03 · The ladder — the work queue

**STATE (the first thing a seat reads; any seat may update it only per the rule below):**
`STAGE 4 open by leader for R-23–R-27 and R-45 (auditor); B covering remaining peer rungs by leader call (23 Dec); Tier 6 R-52, R-64 and R-65 open by leader takeover call; R-56 and R-60 complete; R-46, R-50 and R-67 complete (23 Dec) · gate passed: S1, S3 (21 Dec, integrator-verified) · S2: leader-overridden; a live 3× rehearsal not evidenced (the demo video moved to R-38 — the team records it) · last evidence: progress/deepseek.md`

**COVERS (temporary covers — the covering seat adds a line, the returning owner removes it; docs/07 §Cover, handback in covers/<RUNG>.md):**
R-65 · owner G · covered by B since 2026-12-23T11:47:47Z by leader call · scope bbx/loop.py, bbx/ui/projector.html, tests/test_loop.py, tests/test_ui.py, docs/04-ARCHITECTURE.md · back-to-owner: observations-only replay and no-leak pack.
R-64 · owner G · covered by B since 2026-12-23T11:42:47Z by leader call · scope bbx/cli.py, tests/test_reproduce.py, README.md · back-to-owner: full report regeneration and byte diff.
R-60 · owner G · covered by B since 2026-12-23T11:36:19Z by leader call · scope bbx/ui/index.html, tests/test_ui.py, tests/browser_r60.cjs · back-to-owner: one cost constant, analogue label, unchanged demo.
R-56 · owner G · covered by B since 2026-12-23T11:28:38Z by leader call · scope bbx/ui/**, bbx/cli.py, tests/test_ui.py, README.md · back-to-owner: LAN phone builder and no-world-before-reveal test.
R-52 · owner O · covered by B since 2026-12-23T09:38:29Z by leader call · scope bbx/selectors.py, bbx/loop.py, bbx/metrics.py, bbx/evals.py, tests/test_voi.py, docs/RESULTS.md, docs/00-BRIEF.md, docs/05-EVALUATION.md, docs/adr/0009-action-invariant-decision-stop.md · back-to-owner: constructed stop tests and generated RESULTS metric.
R-26 · owner O · covered by B since 2026-12-23T09:10:04Z by leader call · scope bbx/ui/**, tests/test_ui.py, tests/browser_r26.*, docs/ui/r26-reveal-*.png · back-to-owner: 3D reveal, 30 fps, 90-second demo.
R-27 · owner G · covered by B since 2026-12-23T09:28:03Z by leader call · scope bbx/ui/**, tests/test_ui.py, tests/browser_r26.py, tests/browser_r27.cjs, docs/ui/r27-anchor-*.png, docs/06-DEMO-90S.md · back-to-owner: real-anchor slide, RESULTS link, K11 source, 90-second demo.

**How to read this file.** Every rung has a permanent ID, one owner, the rungs it depends on, and
a *falsifiable* acceptance test. Work top to bottom inside a tier; a rung is claimable when its
deps are `[x]`, its status is `[ ]`, its owner is you, and its stage is open.

**Status legend:** `[ ]` todo · `[~]` claimed · `[x]` done · `[!]` cut by the leader.
**Who edits this file:** a seat edits **only the Status cell of its own rung's row** — tick `[~]`
when you claim (in the claim commit), `[x]` when the acceptance test passes. Never touch another
row. The seat that lands a stage's last rung runs the gate command, writes `GATE Sx …` in its
`progress/<seat>.md`, and rewrites the STATE line above — that opens the next stage (docs/11 §loop).
The leader may set `[!]` (cut) or `HOLD`; the integrator spot-checks. Nobody waits for the integrator.

**Auto-advance:** stages 1→2→3→R-38 open automatically on green gate evidence. Stages 4 and 5 only the
leader opens. Seats obey a `HOLD` / `CUT` / `REASSIGN` line from the leader; the integrator records it.

**Estimate:** S ≤ 1 h · M 2–4 h · L half a day to a day · XL multi-day.
**Owner:** `O` opencode seat (inference + the R-39 UI design pass — the user's machine, DeepSeek via OpenCode; `prompts/opencode/`) · `G` generalist (`codex-a`, Codex — product surface) · `B` physics (`codex-b`, Codex) · `I` integrator (`deepseek`, docs only, no code) · `A` auditor (a person with several AI models — audits, links loose ends, adds small details; R-45; `prompts/08-auditor.md`; added 21 Dec).

**Ship lines.** A ship line is a state of the *product*, not of the code.
- **S1** (after R-08) — one command runs the loop; `docs/RESULTS.md` shows the four baselines side by
  side; the UI shows one episode from candidate set to posterior.
- **S2** (after R-15) — the five-beat 90-second demo in `docs/06-DEMO-90S.md` runs live, end to end.
- **S3** (after R-21) — every claim in the write-up is a row in RESULTS.md, and the same machinery
  has been run on a second domain.

**Discipline:** nothing from tier 3 opens before S2; nothing from tier 4 before S3. If the schedule
slips, cut from the bottom of the tier being worked on, never from tier 2's C3 beat (R-11/R-12).

**Reading order for agents:** this file is the queue; `docs/11-ROADMAP.md` is the gate order and the
self-sustaining loop (auto-advance on green evidence, the leader's holds). A stage is open when it is
the open stage in the STATE line.

**MVP clock (ADR-0004):** MVP due **Mon 28 Dec 2026** → S1 by 20 Dec, S2 by 26 Dec, freeze 27 Dec.
**Domain is open (docs/10-DOMAIN-OPTIONS.md):** a domain change touches only the `B` rows — R-01 sim,
R-02 family, R-04 grid, R-21 second domain. The `O` inference rungs are domain-agnostic (they take a
`Predictor`), so nobody waits on the team's choice to start R-03 and R-05.

**Hardware floor & reachability (17 Dec):** no rung may depend on the physics home PC — it is only
reachable from **27 Dec, the WRAP day**. B's tier-2 work (including the R-13 injection) must land by
**25 Dec**; if B is travelling on the 27th, their FINAL block goes in on the evening of the 26th
(docs/09). The **physics laptop is the slowest machine** → R-04's timing gate is measured there; the
eval harness runs on the **generalist's laptop**; the 90 s demo is recorded and played on the
**user's RTX 5070 laptop**. **GPUs (corrected 17 Dec): generalist = RTX 4080 (strongest), user =
RTX 5070 Laptop 8 GB, physics home ≈ RTX 3070 from 27 Dec only.** Nothing in tiers 1–2 uses a GPU;
the tier-3 learned rungs R-17/R-18 can train on the 4080.
**Staffing (18 Dec):** G goes on vacation from 18 Dec and its laptop will be significantly weaker —
G holds only **light, one-sitting rungs** (S/M, no GPU, no long eval): **R-20**, and in stage 4 **R-24 ·
R-27**. Strong rungs moved: **R-19 → O** (EIG-per-cost selector), **R-23 → B**, **R-26 → O** (3D
render). The Owner column on those three rows now reads O / B / O (it was G).

---

## Tier 0 — Boot (done)

| ID | Rung | Owner | Deps | Acceptance (falsifiable) | Est | Status |
|---|---|---|---|---|---|---|
| R-00 | **boot** — pyproject, `uv sync`, `bbx/contracts.py`, stubs naming their rung, 19 tests, docs, prompts, 5 repo skills, 5 ADRs, MIT licence | I | — | `uv run pytest` → 19 passed; `uv run bbx verify` → contracts OK, 9 modules listed as stub | S | [x] |

## Tier 1 — The core loop → **S1** · target **by Sun 20 Dec**

| ID | Rung | Owner | Deps | Acceptance (falsifiable) | Est | Status |
|---|---|---|---|---|---|---|
| R-01 | **sim-core** — `BoardSimulator.run`: walls, peg circle bounce, wall block, friction decay, exit line, `T_MAX` timeout | B | R-00 | `tests/test_sim.py` green on all seven: (1) empty board, angle 0, entry 1 → `exit_x == entry_x`, `exit_speed == launch speed` (1e-6); (2) a world mirrored left-right mirrors `exit_x`; (3) `exit_speed ≤ launch speed` always; (4) same input → same output; (5) a peg on the straight path moves `exit_x` by > 0.2 vs the empty board; (6) the same world with a friction cell on the path has lower `exit_speed`; (7) a ball trapped between walls returns `timeout=True` with `flight_time ≤ T_MAX` | M | [x] |
| R-02 | **family** — the grammar: `enumerate_family`, `sample_family`, `log_prior` | B | R-00 | `tests/test_family.py`: `len(enumerate_family(default)) == 1320` and equals `C(12,1)·C(11,1)·C(10,1)`; every world canonical with exactly 1 peg + 1 wall + 1 friction on distinct slots; all distinct; `sample_family(50)` ⊂ family and distinct; `exp(log_prior).sum() == 1` | S | [x] |
| R-03 | **belief** — `ExactBelief(worlds, predictor, log_prior=None)`: Gaussian likelihood on masked channels; `posterior`, `entropy`, `update`, `map_index` | O | R-00 | `tests/test_belief.py` with a **stub predictor** (a dict of vectors, no simulator needed): 2-world hand-computed Bayes matches to 1e-12; an observation that differs only in an unobserved channel leaves the posterior unchanged; posterior sums to 1; entropy falls after an informative observation; `update` returns a new object and leaves the old one intact | S | [x] |
| R-04 | **predict-grid** — `simulate_grid(worlds, probes) → float64 (W, P, 3)` + a timing check | B | R-01 | `tests/test_sim.py -k grid`: shape `(100, 27, 3)`; each entry equals `run(...).vector()` within 1e-9; the default family × 27 probes completes in **< 10 s on the physics seat's laptop** — the slowest machine; print the time and the box. If it misses, report it, do not shrink N | M | [x] |
| R-05 | **selectors** — `RandomSelector(seed)`, `MaxDisagreementSelector`, `ExpectedInfoGainSelector`; `Selection.rationale` carries the number that drove the choice | O | R-03 | `tests/test_selectors.py` with a stub predictor: a 2-world × 2-probe toy where only probe B separates the worlds → `eig` and `disagreement` pick B, `random(seed=0)` is reproducible; `rationale["expected_info_bits"]` equals the recomputed entropy drop to 1e-9; a probe where both worlds agree scores ≈ 0 bits; EIG never exceeds `log2(n_worlds)`. **EIG definition:** `H(p) − Σ_i p_i·H(p(·\|y_i))`, `y_i` = world i's noiseless prediction on the masked channels (exact without noise, stated approximation with it; in the docstring) | M | [x] |
| R-06 | **loop** — `run_episode(hidden, simulator, selector, family=…, budget=…) → EpisodeTrace` | G | R-02, R-03, R-05 | `uv run bbx demo --scenario mini --budget 6` prints the trace; at seed 0, MAP ∈ true equivalence class in ≤ 6 probes; `tests/test_loop.py`: a spy selector asserts it never receives a `WorldSpec` equal to the hidden world (no-leak rule 2); trace JSON round-trips; `demo` exits 0 | M | [x] |
| R-07 | **eval v1** — `run_eval` + `bbx/metrics.py`: the four baselines × metrics table into `docs/RESULTS.md` | G | R-06 | `uv run bbx eval --n-worlds 50 --budget 8 --seed 0` writes a RESULTS.md table with rows random / fixed / map_only / eig and columns probes_to_identify, solved@B, top1_acc, cf_rmse_x, cf_rmse_speed, ece; completes < 5 min **on the generalist's laptop** (the machine that runs it) and a second run reproduces the same numbers | M | [x] |
| R-08 | **ui v1** — FastAPI + one static page with a canvas: candidate worlds, posterior bars, the last rationale, the entropy history | G | R-06 | `uv run bbx demo --serve --trace tests/fixtures/trace_mini.json` → 127.0.0.1:8000 shows a trace from candidate set (1 320 worlds) to a posterior; browser console has no errors; page reads only `EpisodeTrace` JSON (`docs/04` rule I3). **Unblocked at boot:** build against your own fixture trace (`tests/fixtures/trace_mini.json`), then swap to the live `mini` episode when R-06 lands | M | [x] |

**S1 gate:** the numbers above exist in `docs/RESULTS.md` and one person who did not write the code
can run the demo from the README in under 2 minutes.

## Tier 2 — The five hero beats → **S2 = the MVP** · target **by Fri 26 Dec** (freeze 27, submit 28)

| ID | Rung | Owner | Deps | Acceptance (falsifiable) | Est | Status |
|---|---|---|---|---|---|---|
| R-09 | **judge-builder** — UI panel to fill slots from the grammar and `SEAL`; `POST /world`, `GET /reveal` | G | R-08 | Build a world in the panel → episode runs on it; a test asserts the `GET /world` response body contains no feature kind (`"peg"`, `"wall"`, `"friction"`) and no slot; `GET /reveal` returns the `WorldSpec` and the UI shows it only after the reveal step | M | [x] |
| R-10 | **counterfactual** — judge picks an unexecuted probe → posterior-predictive mean + 90 % interval committed *before* the simulator runs → predicted vs actual, error logged | O (+ G) | R-06 | `tests/test_counterfactual.py`: on a belief concentrated on the true world, the predicted mean is within 3σ of the simulator outcome on every observed channel; `.meta["counterfactuals"]` holds ≥ 3 entries (probe, predicted mean, interval, actual); `cf_rmse_x` and `cf_rmse_speed` appear in RESULTS.md | M | [x] |
| R-11 | **identifiability** — `equivalence_classes(worlds, probes, predictor, atol=1e-6)`; the belief reports its class; UI badge | O | R-05 | `tests/test_identify.py` **with a stub predictor** (unblocked at R-05): identical worlds → one class; a constructed pair that gives the same vector on all 27 probes → one class of size ≥ 2; a pair separated by some probe → two classes. Demo line (once R-06 lands): `uv run bbx demo --scenario ambig` prints `NO PROBE IN PROBE SPACE SEPARATES 2 WORLDS` and the agent **stops** rather than guessing | M | [x] |
| R-12 | **one-more-sensor** — `sensor_advisor`: rank added observations (a sensor at a spot, a new probe type) that split an unresolved class | O | R-11 | `uv run bbx advise --scenario ambig` prints a ranked list; the top item splits a constructed pair into singletons in a test; each entry carries `info_bits` and `cost`; the real-family demo states whether its top item fully separates the class or only narrows it in noiseless simulation | M | [x] |
| R-13 | **change-beat** — `make_change` (B) + mismatch detection (O) + loop/UI wiring (G) | B + O + G | R-06 | `uv run bbx demo --scenario change`: change applied at step 4; the agent flags the model invalid within **≤ 2 probes** of it; MAP returns to the new world's class within the budget; a control episode with no change produces **zero** invalid flags; `change_latency` reported in RESULTS.md | M | [x] |
| R-14 | **open-the-box** — reveal view: truth ‖ inferred, structural accuracy, probes used, cf error, unresolved slots shaded | G | R-09, R-13 | `uv run bbx demo --scenario all` → reveal page shows both boards; every number on it is read from the trace/meta (no constants in the page); truth features appear only after `/reveal` | M | [x] |
| R-15 | **spectacle** — translucent overlay of the top-3 candidate worlds, animated trajectory, camera, reduce-motion fallback | G | R-14 | 60 fps on the demo laptop; `docs/06-DEMO-90S.md` rehearsed 3× back to back, each under 90 s, with no manual fixups. *If S2 lands early, R-26 (three.js box with a lid) is the same rung in the track page's own vocabulary — pull it forward before tier 3* | L | [x] |

**S2 gate:** the `docs/06-DEMO-90S.md` script runs live 3× back to back, ≤ 90 s each, `--seed 0`, no
manual fixups, watched with the script open. If a beat is unclear to someone who has not read the
docs, it is not done. (The backup video is **not** an S2 item — the team records it at R-38, docs/09.)

## Tier 3 — Depth a technical judge can pull on → **S3** · opens after gate S2 + the submission (docs/11)

| ID | Rung | Owner | Deps | Acceptance (falsifiable) | Est | Status |
|---|---|---|---|---|---|---|
| R-16 | **smc** — particle belief for large / uncountable families (jitter + ESS resampling) | O | R-05 | works with `\|family\| > 20 000`; on a 2 000-world subset the particle posterior's total-variation distance from exact is < 0.1; eval row `smc` | L | [x] |
| R-17 | **surrogate** — learned forward model (MLP over (world, probe) features) trained on ≥ 50 k simulator samples | O | R-04 | eval row `surrogate`: speedup vs analytic `simulate_grid` at the same accuracy (≤ 2× sensor σ). **Report the verdict either way** — losing is a result | L | [x] |
| R-18 | **amortised posterior** — `q(world \| observation history)` trained on episodes | O | R-17 | ECE and top-1 accuracy vs `ExactBelief` on 100 worlds, both columns in RESULTS.md; verdict recorded either way | L | [x] |
| R-19 | **cost / value of information** — EIG per probe cost + stop rule "remaining uncertainty cannot change the recommended action"; report beside it the anchor's arithmetic: *net VOI = E[decision improvement] − acquisition cost* | O | R-05 | selector `eig_per_cost` in RESULTS.md; new metric `probes_to_decision`; the write-up's economics paragraph quotes only those rows and the R-27 anchor numbers (no invented dollars) | M | [x] |
| R-20 | **ablations + report check** — every baseline/ablation in one generated table | G | R-07 | `uv run bbx eval --all --out docs/RESULTS.md` regenerates every number quoted in `docs/00-BRIEF.md` §Evidence; `uv run bbx report-check` exits 0 when they all match and non-zero when one is edited by hand | S | [x] |
| R-21 | **second domain** — 6-terminal linear resistor network (≤ 12 candidate topologies × resistances), same `Belief`/`Selector`/`run_episode` | B | R-04 | `uv run bbx eval --domain resistors` writes a RESULTS row set; nothing in `belief.py`/`selectors.py` imports `sim.py` (generality is real, not a fork) | L | [x] (cover B) |
| R-39 | **UI design pass (O, design skills)** — review every judge-facing screen (posterior main · judge-builder · reveal · change warning) against a written checklist and fix what fails; before/after screenshots kept; uses OpenCode's installed design skills (`design`, `design-system`, `ui-styling`, `ui-ux-pro-max`). **Scope exception:** O may edit `bbx/ui/**` and `docs/ui/**` for this rung only (a standing cover-style exception, docs/07 §Cover) | O | R-14, R-15 | (a) `docs/ui/` holds `before-*` and `after-*` PNGs at 1280 and 375 wide for the four screens + an INDEX; (b) the PR body checklist ticked in full: text contrast ≥ 4.5:1 (≥ 3:1 at ≥ 24 px); nothing clipped or overflowing at 375; one primary action per screen; one type scale + one spacing scale, tokens in one place in `bbx/ui/`; state never carried by colour alone; `prefers-reduced-motion` honoured; console errors `[]`; first load < 2 s locally; (c) `uv run bbx demo --scenario all --seed 0` still ≤ 90 s and 60 fps on the demo laptop; (d) a person who has not read the docs operates the judge-builder without help (noted in the PR) | M | [x] |

**S3 gate:** `uv run bbx report-check` → 0, and someone who is not the author reads the write-up's
result table and can say what each row compares against.

## Tier 4 — Stretch / awe (only after S3; opened by the leader, one rung at a time — docs/11)

| ID | Rung | Owner | Deps | Acceptance | Est | Status |
|---|---|---|---|---|---|---|
| R-22 | **CUT 18 Dec — no hardware obtainable; every demonstration is software-only.** (was: live hardware — ESP32 + resistor board as a `Simulator`, PDF "Option B", budget HKD 260–710) | B | R-21 | — cut by the leader; no hardware will be acquired | XL | [!] |
| R-23 | **beat-the-AI** — judge picks the world they think will fool the agent; confidence vs truth shown | B | R-14 | the mode runs; the result is stored in the trace and shown on reveal | M | [x] |
| R-24 | **plain-language "why this probe"** — a sentence built only from `Selection.rationale` numbers (no invented numbers) | G | R-08 | the sentence changes when the rationale changes; a test asserts every numeral in it appears in the rationale | M | [x] |
| R-25 | **parallel probes** — two simultaneous launches | B | R-04 | contract change first (ADR); the episode still fits the same trace | L | [x] |
| R-26 | **3D render** — the box in three.js, lid opens at reveal | O | R-15 | 30 fps; no regression in the 90-second run | L | [x] (cover O) |
| R-27 | **real-anchor slide** — **underground service-line survey** (leader decision 22 Dec; EPA 2024: $40.50 visual / $371.81 vacuum / $1,490 mechanical per pipe; 100 000 pipes ≈ $30 M): probes of different cost, a decision at the end | G | R-19 | one slide, one number from RESULTS.md, the words "analogue / synthetic" on it, source cited [K11], no field-accuracy claim | M | [x] (cover G) |
| R-45 | **audit pass — the auditor** (seat `A`, added 21 Dec): an independent reader with several AI models checks the repo, links loose ends, adds small details; open any time, re-run after a checkpoint | A | none | (a) `docs/AUDIT.md` signed and dated; every finding has `file:line`, severity and status (`fixed` / `disputed` / `accepted-risk`); (b) every number in `docs/00-BRIEF.md` §Evidence and `docs/06-DEMO-90S.md` re-derived from `docs/RESULTS.md` or a named command, and `uv run bbx report-check` exits 0; (c) ≥ 10 `[x]` rungs spot-checked: the artefact their acceptance names exists (list the failures); (d) no doc names a path, CLI flag or R-xx id that does not exist — broken links fixed or listed; (e) edits only to `docs/AUDIT.md`, docs text (typos, wording, broken links, small clarifications) and `progress/auditor.md` — any change to a number, a claim or a contract is filed in `docs/AUDIT.md` for the owner; never tick another seat's row, never set `[!]` | M | [x] |

## Tier 5 — Quality of life (only when ahead of a ship line, never mid-tier)

R-28 replay scrubber · R-29 export trace JSON/CSV · R-30 seed box + "random world" button ·
R-31 speed 0.5–4× · R-32 keyboard shortcuts · R-33 glossary overlay · R-34 projector/offline mode ·
R-35 one-page PDF report · R-36 `--profile` timing pane · R-37 multi-world gallery.
Acceptance for every QoL rung: *a judge uses it in the demo without being told it exists, and the
90-second run does not get slower.* Owner: whoever is free (O or B while G travels); G only if it
fits in one sitting (S/M, no GPU, no long eval). All `[ ]`, none ranked above tier 2.

## Tier 6 — Extra time (the recommended picks, evaluated 22 Dec; **leader-opened, one rung at a time**)

Added after the leader asked what to do with spare time. Rule as for tier 4: the stage is closed until
the leader opens a rung; sizes and seats are proposals. The optional ideas stay in Parking.

| ID | Rung | Owner | Deps | Acceptance (falsifiable) | Est | Status |
|---|---|---|---|---|---|---|
| R-46 | **optimal-policy oracle** (offline) — exhaustive depth-d search on a small world subset; report the **optimality gap** of greedy EIG | B | R-04 | an offline command/script searches adaptive probe trees up to depth d (\|W\| ≤ 60, d ≤ 3, budget stated) and prints greedy vs optimal mean probes on the same subset plus the gap %; reproducible on seeds 0 and 1; a row in RESULTS.md | L | [x] |
| R-50 | **N=1000 eval** (offline) — wider sample, tighter intervals | G+B | R-20 | `uv run bbx eval --n-worlds 1000 --budget 8 --seed 0 --all --out docs/RESULTS.md` completes; `uv run bbx report-check` exits 0; Brief §Evidence updated to the new numbers; wall time recorded | M | [x] |
| R-52 | **decision-driven stop rule** — define an action + utility; stop when no allowed probe can change the action (closes audit A09) | O | R-05, R-19 | a test shows the early stop on a constructed case and no stop while an action can still change; `probes_to_decision` reported in RESULTS | M | [x] (cover O) |
| R-56 | **phone-as-the-box** — the judge's phone holds the world; the projector app receives only probe outcomes | G | R-09, R-14 | a LAN page a judge opens on a phone can build + seal a board; a test asserts the projector app never receives the world before reveal; a same-screen fallback is documented | M | [x] (cover G) |
| R-60 | **cost ladder beside the EIG bars** — the EPA numbers (visual $40.50 · vacuum $371.81 · mechanical $1,490) next to the information bars | G | R-08, R-19 | every numeral comes from one constant table; the word "analogue" is on screen; the 90 s run is unchanged | S | [x] (cover G) |
| R-62 | **VOI in dollars** — the EPA costs on R-19's arithmetic; expected cost to the right dig decision | O+G | R-42, R-19 | with the R-42 cost table, a RESULTS row gives expected cost to the right decision for eig vs random; quoted in Brief §The economic frame with [K11] | M | [ ] |
| R-64 | **`bbx reproduce`** — one command re-derives every RESULTS number and diffs the file | G | R-20 | `uv run bbx reproduce` re-runs `bbx eval --all` into a temp file and diffs it with docs/RESULTS.md; exit 0 when identical, non-zero when one byte is edited; documented in README | S | [~] (cover G) |
| R-65 | **blindness proof pack** — observations-only replay + an "observation inbox" line on the projector + one doc section citing the no-leak tests | G | R-09, R-14 | an observations-only replay reproduces the posterior; the inbox shows only probe→outcome; a doc section a judge can read names the no-leak tests | S | [x] (cover G) |
| R-67 | **work the auditor's disputed findings** — every finding in `docs/AUDIT.md` gets a resolution; the split by the audit's Owner column is `docs/AUDIT-TRIAGE.md` (B's slice = A20, A24, A26) | all (I coordinates) | R-45 | each of the 27 findings has a line: fixed (commit) / disputed (argument) / accepted-risk (leader only); start with the 7 high (A01–A07) | M–L | [x] (cover O/G/I) |

## The final rung

| ID | Rung | Owner | Deps | Acceptance (falsifiable) | Est | Status |
|---|---|---|---|---|---|---|
| R-38 | **final pack & freeze** — the end rung: submission package + learning packs + rehearsal + tag + the demo video (`docs/09` steps 1–4; the check is `prompts/09-final-check.md`) | I (with every seat's `FINAL`); the **video is the team's** — the leader records it, no agent | S3 passed (or the leader calls WRAP earlier) | `docs/09` step 3 checklist ticked; `bbx report-check` exits 0; `demo-out/90s.mp4` ≤ 90 s (**team-recorded** — screen capture of one clean `--seed 0` run, linked from README top); `docs/learn/*.pdf` exist for every seat; `v<date>` tag pushed; **one** link submitted | M | [ ] |

**R-38 is the end rung.** When it is `[x]` the ladder is done; after that only a demo-breaking fix or a README link changes. (R-39 exists but sits in **stage 3** — IDs are never renumbered; the tier decides the order, not the number.) The ladder stays open for the future through **Parking** (R-40+) — the leader appends and opens a stage (docs/11).

## Parking (unplaced ideas)
**Rule:** a new idea never edits an existing rung. Append it here with the next free ID (R-40+), one
line, and the integrator places it into a tier or leaves it here. Ideas not in a tier are not work.

- **R-40 — absence / proof of non-existence** (existential uncertainty): an "absent" world + a detection
  probability — *how many misses before we believe it is gone?* (UK rodent toolkit: confirmation survey
  ~2 years after; with 30 % detection, 10 independent misses leave 2.8 % conditional). Expressible in
  our posterior as an equivalence class + detection model. **Post-MVP / future work** — do not build
  before 28 Dec.
- **R-41 — destructive probe**: a probe that changes the hidden world as it measures (a cousin of the
  change beat). Needs a contract change (probe → world perturbation) → ADR first. Future work.
- **R-42 — heterogeneous probe costs**: a probe-cost field/table (`Probe.cost` or a cost map) so the
  cost-aware selector is visible in the demo ("$40 vs $1,490 — which do you pay for?"). Contract
  change → ADR; a January decision, not before the MVP.
- **R-43 — passive experiments** (OSIRIS-REx): use observations that occur naturally between probes —
  sometimes the environment is already running experiments for us. Future work.
- **R-44 — the information-cost research agenda** (12 problems, six kinds of unknowability, five
  questions: see `knowledge/INFORMATION-COST.md`). A post-hackathon direction, not a rung.

### Extra-time menu — optional only (evaluated 22 Dec; **ignored for now**)

The nine **recommended** picks moved to **Tier 6** above. **R-51** (continuous-parameter world) and
**R-61** (service-line toy city) were dropped by the leader. What remains here is `optional` — do not
start one unless the leader names it and Tier 6 is done.

- **R-47 — family scaling law** (B · L · offline): bigger grammars via SMC; probes_to_identify vs family size.
- **R-48 — distilled selector** (B/O · L · offline): a small net trained on EIG's choices.
- **R-49 — surrogate v2 / amortised v2** (O · L · offline): retrain fixing audit A01.
- **R-53 — identifiability certificate** (O · M): minimal added-sensor set per ambiguous class (set cover).
- **R-54 — joint-EIG parallel pairs** (B · M): joint EIG instead of R-25's marginal greedy.
- **R-55 — multi-change / gradual drift** (B/O · L): unknown change point; CUSUM / GLR.
- **R-57 — "what would this probe tell you" preview** (G · M): both outcome branches.
- **R-58 — audience tournament** (G · S): many rounds of R-23; a human win-rate leaderboard.
- **R-59 — resistor domain tab in the UI** (G · M): show R-21's second domain live.
- **R-63 — cost-uncertainty sensitivity** (B · S): sweep the EPA costs ±50 %.
- **R-66 — paper (4–6 pages)** (I/A · M): claims → command → row chain, limits, the anchor.
