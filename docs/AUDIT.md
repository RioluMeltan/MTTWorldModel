# AUDIT — the auditor's record (seat A, rung R-45)

**2026-12-22 · reviewed main `4d1d1ac95b3ddc5e375c5ae8e1f59b312d4b8008`**

The checked-in 50-world report reproduces. C1–C3 match the Brief at its printed precision.
The script, change summary and learned-model interpretation need owner review before the pitch.
The [ladder](03-LADDER.md) still records S2 and S3 as pending. This audit certifies neither gate.

**First handoffs.** I and G should settle the live script, fallback and evaluation size. O should
check the R-18 inputs and the scope of single-probe advice. The leader and demo operator hold the
rehearsal evidence. See [Questions](#questions) for decisions.

The 27 entries below include 7 high, 14 medium and 6 low severity items. The Status column
records each resolution. A13 covers a limited leader exception; A25 retains a provenance dispute.

## Findings

Locations use the reviewed commit. Owners identify whom to consult. `disputed` means the audit
challenges a statement or its evidence; its recorded argument explains the resolution.
`accepted-risk` applies only to the recorded leader exception. `fixed` cites the resolving commit.
Antigravity reported twelve groups of findings from a snapshot taken before R-25 landed.
I checked all twelve groups against this revision and verified the parallel implementation separately.

| ID | Where (file:line) | Finding and owner action | Severity | Status | Owner | Review |
|---|---|---|---|---|---|---|
| A01 | `bbx/amortized.py:54–56,125–132,181–187,212–234`, `docs/RESULTS.md:55–62` | R-18 uses scaled training statistics on unscaled inputs. All 100 evaluation worlds also occurred in training. The stored score reproduces but cannot establish performance on unseen worlds. Align preprocessing and specify the split before rerunning. | high | fixed f8c4a56 | O, G | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A02 | `docs/03-LADDER.md:87–88`, `bbx/cli.py:21–39,70–71`, `bbx/loop.py:99–143` | R-11 and R-12 lack both promised CLI paths. The demo runs to its budget even when the remaining worlds are indistinguishable. The UI badge does not implement a stop rule. Agree how to complete or formally revise the acceptance. | high | fixed f8c4a56 | G, O, I | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A03 | `docs/00-BRIEF.md:35,119`, `docs/06-DEMO-90S.md:17`, `bbx/identify.py:68–99,118–122,157–171`, `bbx/contracts.py:159–163` | C3 measures ambiguity. The advisor proposes an extra launch, with no board sensor at (x, y). The simulator rejects the extra entry. Even the best single supported launch fully separates only 26 of 140 ambiguous classes. Bound the claim to demonstrated cases or seek a contract decision. | high | fixed f8c4a56 | O, I | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A04 | `docs/00-BRIEF.md:36,120`, `docs/RESULTS.md:27–33`, `bbx/evals.py:162–175,227–248,392–396` | C4 still says the table is absent. The checker accepts an empty set of quoted C4 metrics. Only 21 of 50 changed runs recovered within budget. Publish success counts and conditional denominators alongside the means. | high | fixed f8c4a56 | I, G | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A05 | `docs/05-EVALUATION.md:11,70`, `docs/09-WRAP-UP.md:32–34`, `docs/11-ROADMAP.md:97–100`, `docs/RESULTS.md:3` | WRAP and the Brief use 50 worlds. The evaluation protocol and S3 require 100. The 100-world output fails the current Brief check. Reconcile the protocol, generated report and prose together before S3. | high | fixed f8c4a56 | I, G | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A06 | `docs/06-DEMO-90S.md:12–20,27–30`, `bbx/cli.py:45–46`, `bbx/ui/index.html:346–358,440,561,629` | The stage script starts sealed, forecasts 0.41 bits, narrates five probes and implies two-step recovery. The live preset starts in the builder, takes four probes before the switch and recovers three probes after the warning. Rehearse against the trace below. | high | fixed f8c4a56 | I, G | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A07 | `docs/06-DEMO-90S.md:45–53`, `docs/09-WRAP-UP.md:35,47–49`, `.gitignore:8`, `bbx/cli.py:23–28` | The fallback recording command exits 2. The backup is absent from this checkout and its directory is ignored. Verify playback on the stage machine and agree on a delivery path before relying on the fallback. | high | fixed f8c4a56 | G, I, demo operator | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A08 | `docs/00-BRIEF.md:34,118`, `docs/RESULTS.md:13,15,18–19,66`, `bbx/loop.py:134–137` | C2 compares two different inference histories. With EIG observations held fixed, posterior-mean and MAP forecasts tie at published precision. Limit the interpretation to the tested comparison. | medium | fixed f8c4a56 | I, G | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A09 | `docs/03-LADDER.md:103`, `docs/05-EVALUATION.md:37`, `bbx/metrics.py:52–58`, `bbx/evals.py:43–61`, `bbx/loop.py:99` | R-19 records a confidence threshold after the run. It never tests whether the recommended action can still change or stops the loop. Define the action and stop condition before quoting decision savings. | medium | fixed f8c4a56 | O, G, I | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A10 | `docs/05-EVALUATION.md:32`, `bbx/metrics.py:35–48`, `docs/RESULTS.md:78–88` | ECE compares one world’s confidence to a class hit. This follows the frozen definition but can penalise a correct tie. Decide whether the reported confidence and success event should use the same unit. | medium | fixed f8c4a56 | I, G | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A11 | `docs/05-EVALUATION.md:29–31`, `bbx/belief.py:119–123`, `bbx/evals.py:64–73,84–87`, `bbx/metrics.py:41–48` | The predictive interval includes sensor noise, whereas the target is noiseless. Coverage averages separate channels over repeated draws. Label the estimand before making a calibration claim. | medium | fixed f8c4a56 | I, G, O | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A12 | `docs/03-LADDER.md:86`, `docs/05-EVALUATION.md:34–35`, `docs/RESULTS.md:9,31–33` | R-10 names `counterfactual_rmse`. The actual columns are `cf_rmse_x` and `cf_rmse_speed`. Change metrics likewise use shorter labels. There are no change or decision intervals despite the general CI wording. Align the names and scope. | medium | fixed f8c4a56 | I, G | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A13 | `docs/03-LADDER.md:4,91–94`, `progress/codex-a.md:41–45` | G’s log records the leader’s instruction to land R-15 on local evidence and open Stage 3. The accepted risk covers only the decision to land R-15. S2 still needs target-machine playback, frame rate, spoken rehearsals and audience evidence. | medium | accepted-risk | G, leader | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A14 | `docs/03-LADDER.md:106`, `docs/ui/INDEX.md:25–26`, `progress/opencode.md:35–36` | R-39 has the image set. Its target-machine and independent operator checks remain open. No completed PR checklist was located. Attach the missing evidence or identify where it is recorded. | medium | fixed f8c4a56 | O, demo operator | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A15 | `bbx/ui/index.html:142–146,387`, `docs/ui/INDEX.md:13,21` | The filled unresolved peg loses its stripes. Later background shorthand clears the image. The dashed outline and accessible name survive. Check occupied as well as empty slots when fixing the legend or styling. | medium | fixed f8c4a56 | G, O | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A16 | `README.md:50–59`, `bbx/cli.py:30–36`, `bbx/evals.py:316–335`, `docs/05-EVALUATION.md:69–71` | The quick command writes to the full report path by default. A resistor-only refresh without `--all` also removes two ablations. Both reduced copies still pass the Brief check. Use explicit scratch outputs for partial runs. | medium | fixed f8c4a56 | I, G | **Found by** Antigravity, Codex<br>**Verified by** Codex, Antigravity<br>**Confirmed by** CHEN Qianjin |
| A17 | `docs/03-LADDER.md:53–55,86,89,102`, `docs/04-ARCHITECTURE.md:9–23`, `docs/06-DEMO-90S.md:25–32`, `bbx/contracts.py:389` | Old A/I labels survive in the diagram, demo and R-13. The R-18 owner cell still says A despite O’s implementation. The staffing sentence breaks after R-24 and R-10 says “+G UG”. Reconcile against ADR-0005, Q15 and the current queue. | medium | fixed f8c4a56 | I | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A18 | `docs/02-CONTRACTS.md:12–16,21`, `docs/07-WORKFLOW.md:201`, `docs/04-ARCHITECTURE.md:49`, `docs/09-WRAP-UP.md:37–38` | R-19, R-23 and R-26 still appear under G in the contract, versus O/B/O in Q15. Some tests and weights lack explicit owners. Single-writer and integrator-cut language conflicts with ADR-0006. Confirm the exceptions without changing assignments here. | medium | fixed f8c4a56 | I, leader | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A19 | `README.md:15,17,50–59`, `docs/learn/README.md:19`, `bbx/verify.py:12–22`, `tests/test_boot.py:15–16` | The overview abbreviates the ADR path and still reports Stage 2, 74 tests and a changes stub. The learning index still describes stub numbers. Current verification checks nine modules, with zero stubs. Later modules need separate evidence. | medium | fixed f8c4a56 | I | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A20 | `knowledge/CONCEPTS.md:60,65`, `prompts/05-learn-packs.md:12–13`, `docs/08-OPEN-QUESTIONS.md:11`, `docs/10-DOMAIN-OPTIONS.md:28–29`, `bbx/sim.py:174–204,217–223` | The teaching material references a missing `sim.DT` and a fixed 0.01 s step. The simulator advances to events and fills its grid with nested loops. Do not teach the 0.41-bit illustration as a measured value. | medium | fixed f8c4a56 | I, B | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A21 | `docs/03-LADDER.md:73,100,102`, `knowledge/CONCEPTS.md:34`, `knowledge/GLOSSARY.md:15` | Unescaped vertical bars in formulas split table cells. With markdown-it-py table parsing the visible status becomes M, acceptance text and L respectively. The three raw ladder status cells are complete. Escape the formula separators in an owner edit. | medium | fixed f8c4a56 | I | **Found by** Codex<br>**Verified by** Antigravity<br>**Confirmed by** CHEN Qianjin |
| A22 | `bbx/evals.py:124,251–295`, `bbx/surrogate.py:139–149,213–236`, `bbx/smc.py:64–68` | The learned rows reuse saved metrics, including a machine-dependent speed ratio. The surrogate samples with replacement. The SMC row uses full family size and default zero jitter. Distinguish these settings from fresh benchmarks or scaling tests. | low | fixed 729a338 | O, G | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A23 | `bbx/surrogate.py:75–77` | The `hidden` property returns (45, 128), the input dimensions of the first two weight matrices. Their output widths and the stored metadata give (128, 64). Forward evaluation does not rely on this property. | low | fixed 729a338 | O | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A24 | `prompts/02-start-codex-b.md:18,24`, `prompts/01-start-codex-a.md:26`, `.agents/skills/eval-gate/SKILL.md:12`, `prompts/opencode/README.md:40–48` | The physics prompt uses 5 s where R-04 uses 10 s. Starter prompts restrict generated output more narrowly than the general rule. The suggested surrogate flag is unavailable and the run order omits the UI pass. Reconcile the prompt set. | low | fixed 729a338 | I, G, B | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A25 | `docs/11-ROADMAP.md:12`, `progress/opencode.md:36`, `progress/codex-a.md:1` | The diagram labels both transitions S1. The R-39 log hash `47df1f5` is absent from this main history. The generalist ledger still says inference. Preserve historical entries and add any clarification through their owners. | low | disputed (see A25 resolution context) | I, O | **Found by** Antigravity, Codex<br>**Verified by** Codex, Antigravity<br>**Confirmed by** CHEN Qianjin |
| A26 | `tests/test_ui.py:85,95,138`, `tests/test_sim.py:128–158` | Three browser-helper tests depend on Node. The grid test checks scalar equality on a subset. Retain the skip count and separate full-family timing when collecting acceptance evidence. All three Node checks ran here. | low | fixed ab6fb17 | G, B | **Found by** Antigravity<br>**Verified by** Codex<br>**Confirmed by** CHEN Qianjin |
| A27 | `docs/00-BRIEF.md:127,133`, `docs/06-DEMO-90S.md:20` | Linked Q4, the MVP decision and the generated table to their actual files. Link markup only. | low | fixed cccdfba | A | **Found by** Antigravity, Codex<br>**Verified by** Codex, Antigravity<br>**Confirmed by** CHEN Qianjin |

**A25 resolution context.** The stage diagram now labels the boot-to-core transition as the R-00
check and the core-to-hero transition as S1. The old `progress/opencode.md` hash `47df1f5` is a
historical local reference absent from this main history; current main contains R-39 implementation
commits `75b5c38` and `ab51c77`. The first line of `progress/codex-a.md` is likewise a historical
seat label. Both ledgers are append-only, so their original lines remain intact; the current seat map
is [AGENTS.md](../AGENTS.md) and the current rung owner is in [the ladder](03-LADDER.md). The
remaining concern is disputed on provenance grounds: those entries describe historical local state,
while the linked commits and current owner table establish the present state.

> **Owner legend** — Seat codes follow [AGENTS.md](../AGENTS.md).
>
> - **I** — Integrator (documentation and contracts)
> - **O** — OpenCode (inference and algorithms)
> - **G** — Generalist (integration, evaluation and UI)
> - **B** — Physics (simulation and world generation)
> - **A** — Auditor (independent review)
>
> **Leader** and **demo operator** refer to project roles.

**Review** — *Found by* identifies who raised the issue in this audit. *Verified by* identifies
who cross-checked the evidence. *Confirmed by* names the final human reviewer. Confirmation
applies to the finding. The **Status** column tracks its resolution separately.

Where both tools are listed, each checked the other’s contribution.

- **A16** — Antigravity flagged the missing resistor ablations. Codex found the quick-run overwrite.
- **A25** — Antigravity flagged the duplicate gate label and outdated seat title. Codex checked
  the R-39 commit ID and found it missing from the reviewed main history.
- **A27** — Antigravity flagged the abbreviated ADR path. Codex also identified the Q4 and results
  links. Antigravity verified all three edits.

## Reproduction

Windows, Python 3.14.6, uv 0.14.0, Node v24.24.0. I used a separate checkout with a locked
environment, external caches and scratch reports. Run the following from the project root in
PowerShell. Use a fresh temporary directory for each audit.

```powershell
$out = New-Item -ItemType Directory -Path (Join-Path $env:TEMP ([guid]::NewGuid().ToString()))
uv sync
uv run pytest -q
uv run bbx verify
uv run bbx report-check
uv run bbx eval --n-worlds 50 --budget 8 --seed 0 --out "$out/quick.md"
uv run bbx eval --n-worlds 50 --budget 8 --seed 0 --all --out "$out/full50.md"
uv run bbx report-check --results "$out/full50.md"
uv run bbx eval --n-worlds 100 --budget 8 --seed 0 --all --out "$out/full100.md"
uv run bbx report-check --results "$out/full100.md"
```

- Sync, all 121 tests (zero skips), verify and the default report check exited 0. The full 50-world
  output matches [RESULTS](RESULTS.md), including its footer after normalising line endings.
  SHA-256 of the body per `bbx/evals.py:310–313` is
  `15c4ad054361f6b7e378762282c68445ba27a3abcce75a6ab33cc71be0c7a895`.
- Two quick runs had identical hashes and each took less than five minutes locally. The full
  50-world rerun on the reviewed revision took 125.25 s. The last check above **intentionally exits 1** against
  the current Brief with `protocol: quoted 50, generated 100`. At 100, EIG vs random is
  3.66 vs 8.12 probes and detection is 0.52. These are separate audit results.
- On a temporary Brief, changing C1 from 3.48 to 3.49 produced exit 1. The unchanged C4
  placeholder passes because it contains no named values. The checker reads the Evidence
  section and verifies report integrity. It cannot validate the demo, interpretations or completeness
  of optional sections. Running `uv run bbx eval --domain resistors --out "$out/section-check.md"`
  on a **copy** of the full report retains seven matching resistor rows but drops both forecast ablations. The quick
  board run omits both forecast rows and the resistor section. Both copies still pass.

## Brief evidence

I regenerated the report, then scored the episode posteriors separately using the public probe grid.
For each of the seven main board rows, all seven means and both interval endpoints match the printed
precision. The audit reused the simulator and episode generation. It did not assume their physical
validity. Locations at left refer to [the Brief](00-BRIEF.md).

| Lines | Recalculation | Source in docs/RESULTS.md |
|---|---|---|
| 111–113 | Seed 0, N = 50, B = 8. The 95% paired intervals use 1,000 shared draws of 50 world indices with replacement, RNG (0, 3), percentiles 2.5 and 97.5. | 3, 7 |
| 117 · C1 | First step with ≥ 0.9 mass on the true class, or 9 if unsolved. EIG 174/50 = **3.48** [3.24, 3.74] vs random 397/50 = **7.94** [7.38, 8.40050 → 8.40]. Solved@8 is 50/50 = 1.00 vs 15/50 = 0.30. Top-1 class hits are 50/50 = 1.00 vs 36/50 = 0.72. | 11, 15 |
| 118 · C2 | EIG vs map_only position RMSE **0.00000** vs **0.22364** [0.16443, 0.28468]. Speed RMSE **0.00000** vs **0.24052** [0.18525, 0.29739]. Coverage 1.00000 → 1.00 vs 0.71233 → 0.71. | 13, 15, 23–25 |
| 119 · C3 | Equivalence class size > 1 on all 27 noiseless probes at tolerance 1e-6. Ambiguous worlds = 24/50 = **0.48** [0.36, 0.62]. There is no row for success of the advice. | 21 |
| 120 · C4 | No measured values in the Brief. Switch after 4. Detected 30/50 = **0.60000**. Latency 37/30 = **1.23333**. Recovery 53/21 = **2.52381** after the flag. Control false alarms 0/50 = **0.00000**. | 27–33 |
| 122–123 | Rule 3 is a reference to the requirement to generate claims from results. C1–C4 label the claims and R-13 labels the change work. | `docs/01-PRINCIPLES.md:18–20` |

**What the comparison supports**

- C1 counts confident classes. An exact layout can remain uncertain. C2 uses 20 shared unseen
  draws per world, with 6–13 distinct probes (median 10) after excluding all executed probes.
  Take the square root of each world's mean squared error after normalising by board width or
  launch speed, then average over worlds. The 0.71233 is marginal coverage. Requiring all three
  channels at once gives 0.63500 on these traces. The two quantities answer different questions.
- Collapsing after every update changes later probes. For the same EIG histories both forecast
  methods agree to 1e-6 on all 50 worlds. With random histories the point forecast has lower
  reported errors (0.03727 vs 0.04787 and 0.04048 vs 0.05976), with overlapping intervals.
  The [kill criteria](05-EVALUATION.md) at lines 59–62 do not fire on the stated comparisons.
  K3 names `map_only`, a different experiment from `eig_map_forecast`.
- C3 gives 792 classes over all 1,320 worlds, 652 of them singletons. Of 140 ambiguous classes,
  the top recommendation fully separates 10 pairs and 16 triples. It only partitions the other
  114. Among the 24 sampled ambiguous worlds, 2 receive complete splits. For example, the class
  containing world 110 splits into groups of 4, 1 and 1. The default board supports 18 extra
  angle choices. Nine more using entry 3 are skipped (`bbx/sim.py:139`, `bbx/contracts.py:161`).
- C4 flags after 1, 2 and 3 probes in 24, 5 and 1 cases. Thus 29/50 flag within two probes.
  Of the 30 flags, 21 reach 0.9 new-class mass by step 8, giving 21/50 = **42%** overall.
  Recovery delays of 1, 2 and 3 occur 1, 8 and 12 times. Three changes preserve the original
  observable class. No missing time is counted as zero. K4 tests the reported latency and
  false alarms, with no explicit minimum detection or recovery rate.

## Demo number check

I ran `uv run bbx demo --scenario all --serve` and the explicit `--seed 0` version, then opened
<http://127.0.0.1:8000/>. Use **Demo layout → SEAL → Next probe** until **Test prediction**.
Keep the first untried choice, then use **Predict → Run probe → Flip hidden switch → Next probe**
until **Reveal → Compare baselines**. The preset uses zero-based slots 1, 9, 4 for peg, wall and
friction (`bbx/ui/index.html:346–349`). A judge-selected board can follow a different path.

| [Script](06-DEMO-90S.md) lines | Check against the selected run |
|---|---|
| 1–8, 40, 45–55 | The launch seed defaults to 0. One backup and a maximum 1:30 are operating requirements. RTX 5070 identifies the intended laptop per `docs/08-OPEN-QUESTIONS.md:11`. The audit host differs. 17 Dec 2026 is the recorded track-page date per `knowledge/SOURCES.md:16`. S2 and the rung numbers are identifiers. |
| 12–13 | The initial view is a builder. After SEAL the prior contains **12 × 11 × 10 = 1,320** arrangements of the three distinct features. The allowed probe count is **3 × 3 × 3 = 27** (entries, angles, speeds). |
| 14, 26, 35 | One ball per launch. The first live choice is entry 0, +30°, speed 4, expected gain **3.566739 bits**. No legal first choice rounds to 0.41. Even interpreting 2·0·+30° as speed 2, entry 0, angle +30° gives 3.024262. The realised entropy drop on this board is 5.974005 bits. This last value depends on the observation. |
| 15, 27 | The live display counts weights ≥ 0.0001. **1,320 → 21 → 5 → 3 → 2** at probes 0–4. Extending the unchanged episode to five keeps 2, with zero expected gain at probe 5. The separate five-step fixture below yields 96 → 32 → 12 → 6 → 2. Neither matches the scripted ~40 or the stated progression. |
| 16, 28 | The unrun probe (entry 0, 0°, speed 3) was committed before Run. The 90% position prediction was 2.000 [1.918, 2.082], speed 1.180 [1.097, 1.262], flight time 4.619 [4.569, 4.668]. All three actuals were inside, with zero signed errors on this example. |
| 17, 29, 36 | Worlds 193 and 1194 agree on all 27 probes (maximum absolute difference 0). After **Run probe**, the UI lists three tied options for one extra launch outside the original probe space (`bbx/ui/stage.py:69–71`, `bbx/ui/index.html:571–574`). All use entry 1 at −45°, with speeds 2, 3 and 4 in display order. Each costs 1 and has an expected gain of 1 bit. At any of these speeds, world 193 times out and world 1194 exits at x = 2. No position sensor or automatic stop was observed. |
| 18, 30 | Switch after 4. Probe 5 flags the mismatch, within 2. The UI then needs **3** more probes through 8 to recover. Visible counts after the change are 11 → 9 → 7 → 6. The separate change CLI flags at 6 and recovers at 8, giving two delays of 2. |
| 19, 31, 37 | Reveal reports **4 + 4 = 8** loop probes, 3/3 structural matches = 100%, exit RMSE 0.000 on 3 post-switch counterfactuals and recovery 8 − 5 = 3. The manual launch is outside the loop count. Pre-switch records are retained separately. Reveal uses raw x units. The report normalises by board width. |
| 20, 32 | Four **comparators** plus EIG make five displayed rows. The script’s list omits disagreement. The comparison reads the generated table, with probes 7.94, 8.76, 7.40, 5.36 and 3.48 in display order (`bbx/ui/stage.py:74–85`, `docs/RESULTS.md:11–15`). |
| 12–20, 22–32 | Cue boundaries in seconds are 0, 8, 20, 30, 45, 55, 65, 75, 85, 90. Differences are 8 + 12 + 10 + 15 + 10 + 10 + 10 + 10 + 5 = **90 s**. The budget table covers the last 82 s. The opening accounts for the other 8. The 2× cue has no current speed control (`bbx/ui/index.html:561`, planned R-31). |
| 34–38, 44–55 | Four spoken lines and three fallback steps are list counts. The 10 s debug limit, one backup, three consecutive runs ≤ 90 s at seed 0 and one first-time observer are requirements. Control produced 0 flags. I completed three consecutive scripted browser passes without console errors. Spoken timing, backup playback and the audience test remain unverified. |

The fixture command is `uv run bbx demo --serve --trace tests/fixtures/trace_mini.json`.
I stepped through all five frames, starting at 1,320. Its first rationale is **3.4** bits, entry 2,
+30°, speed 3. For the separate live traces run `uv run bbx demo --scenario mini --budget 6 --seed 0`,
`uv run bbx demo --scenario change --seed 0` and `uv run bbx demo --scenario control --seed 0`.
The stage path uses `bbx/ui/__init__.py:36–59,153–165,167–201` and `bbx/loop.py:144–169`.

## Completed rung check

I read the final status field in the raw ladder at the reviewed commit. All 26 completed rows
are included, counting R-21 once. The labels below describe audit evidence only. They do not
change the status of any development task.

| Rung · ladder line | Artifact and observation |
|---|---|
| R-00 · 63 | Historical pass. Exported the R-00 tree at `d8ec75b` with `git archive`. In that tree `python -m pytest -q` passed 19 cases and `python -m bbx.cli verify` listed 9 stubs. License, 5 skills and 5 decisions plus template present. |
| R-01 · 69 | `tests/test_sim.py:11–125` passed the seven required physics cases, including a trapped timeout. |
| R-02 · 70 | `tests/test_family.py:11–66` passed counts, distinct slots, sampling and prior checks. |
| R-03 · 71 | `tests/test_belief.py:41–107` passed hand Bayes, masking, entropy, normalisation and immutability. |
| R-04 · 72 | `tests/test_sim.py:128–158` passed. Full float64 grid (1,320, 27, 3) took 0.542 s locally. [PR 6](https://github.com/RioluMeltan/MTTWorldModel/pull/6) and `progress/codex-b.md:36` separately record the physics machine. |
| R-05 · 73 | `tests/test_selectors.py:56–112` passed separation, seeded selection, entropy and bound checks. |
| R-06 · 74 | `tests/test_loop.py:14–61` passed isolation and trace checks. Mini seed 0 reached the true MAP class on step 3 of 6. |
| R-07 · 75 | Table and repeatability verified in scratch. See `progress/codex-a.md:19–23` for the generalist machine. |
| R-08 · 76 | `tests/test_ui.py:165–190` and the real fixture replay passed. Browser errors and warnings were empty. |
| R-09 · 85 | `tests/test_ui.py:217–282` and the live builder confirmed sealing, public status and reveal. |
| R-10 · 86 | **Name mismatch.** `tests/test_counterfactual.py:31–118` and live prediction passed. Three recorded entries exist. A12 lists the literal missing column. |
| R-11 · 87 | **CLI and stop missing.** `tests/test_identify.py:42–115` and the live badge work. The early unit-only handoff in `prompts/opencode/p2-identifiability.md:35–36` does not demonstrate the final CLI. |
| R-12 · 88 | **CLI missing, limited advice.** `tests/test_identify.py:138–176` splits a stub class. The real preset splits in simulation. See A03. |
| R-13 · 89 | `tests/test_change_beat.py:11–34`, `tests/test_changes.py:75`, change and control passed the named scenario. Wider recovery is conditional. |
| R-14 · 90 | Both boards and trace-derived scores observed. `tests/test_ui.py:283–312` covers disputed positions and trajectories. See A15 for the rendering issue. |
| R-15 · 91 | **Limited acceptance.** Overlay, trajectories and reduced-motion path exist. The leader allowed landing with outstanding evidence (A13). |
| R-16 · 100 | `tests/test_smc.py:37–112` passed 2,000-world TV < 0.1, 20,001-world support and jitter tests. The SMC row exists. |
| R-17 · 101 | `bbx/surrogate_weights.npz` and the losing row exist. Recomputed accuracy fails the stated limits. Speed alone does not pass the criterion. |
| R-18 · 102 | **Evaluation defect.** `bbx/amortized_weights.npz`, the two scores and the verdict exist. A01 limits their interpretation. |
| R-19 · 103 | **Stop rule missing.** Selector and decision row exist. `tests/test_voi.py:30–50` checks unit cost and MAP confidence. No action-invariance test was found. |
| R-20 · 104 | 50-world regeneration and both positive and negative checks passed. See `tests/test_metrics.py:143–163` and A04–A05 for the scope. |
| R-21 · 105 | `tests/test_metrics.py:18–77` passed. Seven common resistor rows match. No simulator imports in belief or selectors. `covers/R-21.md` and `progress/codex-b.md:76` record handback. |
| R-39 · 106 | **Incomplete evidence and visual regression.** All 16 PNGs have their labelled widths. Both 375 and 1280 live views fit horizontally. Unresolved peg background computed as none, empty unresolved cell as a gradient, both outlined. See A14–A15. |
| R-23 · 116 | `tests/test_ui.py:23–138` and Beat the AI reveal confirmed a stored result. The preset reported 100% class confidence and 50% layout confidence for a tied pair. |
| R-24 · 117 | `tests/test_ui.py:139–164` ran with Node. The explanation changed with the rationale. The four live bit values matched their trace values. |
| R-25 · 118 | **Verified.** `bbx/sim.py:122–134`, `tests/test_sim.py:161–226` and `tests/test_loop.py:91–174` cover parallel launches. Eight physics and three loop cases passed. The CLI and paired replay worked with the real simulator. |

**R-25 replay.** Run `uv run bbx demo --scenario parallel --budget 6 --seed 0`, then add
`--serve` for replay. The six records passed `check_parallel_batches` and JSON round-trip.
Pairs (1, 2), (3, 4) and (5, 6) were selected after 0, 2 and 4 observations. Back, Next pair and
Restart worked, with zero console errors. The last two bars show 11.778 s and 7.867 s on the
same scale. Budget 5 was rejected and budget 0 returned an empty valid trace. The historical
proposal at `docs/adr/0008-parallel-probes.md:106–109,135` predates this implementation.
The scalar evaluation does not measure a parallel speed advantage.

## Additional checks for the owners

**R-18.** With `uv run python` I replayed `evaluate_amortized(default_amortized())`. At the
published precision ExactBelief is 0.27000 top-1 / 0.15477 ECE and Amortised is 0.00000 /
0.96597. The reconstructed scaled training means match the saved means exactly. Each of the 100
evaluation layouts occurs 3–16 times among the 10,000 training episodes. Supplying the same
histories in training units to the same weights changes the hits from 0/100 to 21/100. This
input-only diagnostic leaves the overlap in place. It cannot replace a new evaluation.

**R-17.** I ran `benchmark_surrogate` on the first 100 worlds of the seed-0 permutation using
`default_surrogate()`. Channel errors 0.97134, 0.34979, 0.68097 exceed 0.10, 0.10, 0.06. The
metadata ratio gives 7.0970×. A single local measurement gave 4.09×. Replaying
`bbx/surrogate.py:137–147` produced 25,648 distinct pairs in 50,000 draws from 32,940 possible
training pairs. The sample requirement does not demand uniqueness.

**R-19 and calibration.** The first individual MAP mass ≥ 0.9 occurs on steps 1–5 in
1, 7, 6, 10 and 2 runs respectively. The other 24 receive 9. The sum is 299, giving 5.98 per
world. All 50 episodes actually use eight probes. In the resistor evaluation, 26/50 hidden
networks are in tied pairs. ECE is 26/50 × (1 − 0.5) = 0.26000 for EIG. Scoring class mass
against class hits on those same traces gives 0.00000. This illustrates the definition in A10.

<details>
<summary>Reproduce the advice, recovery and input checks with the checked-in models</summary>

Run the block below from the project root in PowerShell. It reads the models and prints diagnostics.
It does not train, save, or regenerate any tracked file.

```powershell
@'
import numpy as np
from bbx.amortized import default_amortized, _OBS_SCALE
from bbx.changes import make_change
from bbx.contracts import ProbeSpace, SensorConfig
from bbx.family import enumerate_family, sample_family
from bbx.identify import equivalence_classes, sensor_advisor, _candidate_probes
from bbx.loop import SharedEIG, _candidate_belief, run_episode
from bbx.sim import BoardSimulator

F, P, sim = enumerate_family(), ProbeSpace().probes(), BoardSimulator()
grid = sim.simulate_grid(F, P)
groups = equivalence_classes(F, P, sim.simulate_grid)
classes = {j: g for g in groups for j in g}
extra = {f"probe(entry={p.entry}, angle={p.angle:g}, speed={p.speed:g})": p
         for p in _candidate_probes(P)}
splits = {}
for g in groups:
    if len(g) > 1:
        p = extra[sensor_advisor(F, P, sim.simulate_grid, g)[0]["where"]]
        parts = equivalence_classes([F[j] for j in g], [p], sim.simulate_grid)
        splits[g[0]] = len(parts) == len(g)
print("Complete splits, ambiguous classes", sum(splits.values()), len(splits))

prior = _candidate_belief(grid, P)
policy = SharedEIG(prior)
sample = lambda n: sample_family(n, rng=np.random.default_rng((0, 0)))
delays, recovery, alarms, decisions = [], [], [], []
for i, h in enumerate(sample(50)):
    def run(name, event=None):
        return run_episode(h, sim, policy, family=F, prior=prior, budget=8,
                           seed=0, episode_index=i, scenario=name, change=event)
    changed = run("change", make_change(h, 4, np.random.default_rng((0, i, 4))))
    alarms.append(bool(run("control").meta["invalid_steps"]))
    if changed.detected_at:
        delays.append(changed.detected_at - 4)
        if changed.recovered_at:
            recovery.append(changed.recovered_at - changed.detected_at)
    rows = run("eval").meta["posteriors"]
    decisions.append(next((k for k, row in enumerate(rows, 1) if max(row.values()) >= .9), 9))
print("Observed counts and totals", [(len(v), sum(v)) for v in (delays, recovery, alarms, decisions)])

model, sensor = default_amortized(), SensorConfig()
train = np.random.default_rng(0).integers(len(F), size=10000)
overlap, hits = [], [0, 0]
for i, h in enumerate(sample(100)):
    rng = np.random.default_rng((0, i))
    x = np.array([sensor.corrupt(sim.run(h, p), sim.board, rng).vector() for p in P[:8]])
    j = F.index(h)
    overlap.append(int((train == j).sum()))
    for k, data in enumerate((x, x / _OBS_SCALE)):
        hits[k] += int(model.posterior(data).argmax() in classes[j])
print("Overlap count, min, max, raw and rescaled hits", sum(n > 0 for n in overlap),
      min(overlap), max(overlap), hits)
'@ | uv run python -
```

</details>

## References and small edits

I enumerated 118 tracked files with `git ls-files` and checked all 57 Markdown files, including
prompts, skills, handbacks and ledgers. I resolved relative Markdown links, compared literal paths
and section names with the tree, and matched numbered rung references against definitions.
All IDs R-00 through R-45 resolve. R-28 through R-37 are in the tier list, R-38 is the final pack,
R-39 is in stage 3 and R-40 through R-44 are parked. IDs do not imply launch permission.

### Links fixed / small details added

- Linked the hardware reference to [Q4](08-OPEN-QUESTIONS.md) and the schedule reference to
  [ADR-0004](adr/0004-mvp-28-dec.md). The demo table now links to [RESULTS](RESULTS.md).
  `README.md:15` also abbreviates the ADR path. The full target is
  `docs/adr/0004-mvp-28-dec.md`. I left the root overview for I with the status update in A19.
- ADR-0004 supersedes [0003](adr/0003-timeline-assumption.md).
  [0005](adr/0005-seats-after-17-dec.md) and [0006](adr/0006-self-sustaining-loop.md) amend
  [0002](adr/0002-single-repo-contract-first.md). [0007](adr/0007-cover-offline-seat.md)
  governs handback. The R-21 marker is consistent with its lines 27–30 and
  `docs/07-WORKFLOW.md:181–182`. B recorded the R-23 scope in `progress/codex-b.md:79`.

### CLI and path inventory

I compared `uv run bbx --help`, `demo --help` and `eval --help` with actual CLI exits.
The first four rows identify missing interfaces. The last row distinguishes roadmap items.

| Finding | Availability at this commit | References |
|---|---|---|
| A02 | `uv run bbx demo --scenario ambig` exits 2. | `docs/03-LADDER.md:87`, `docs/04-ARCHITECTURE.md:55`, `docs/05-EVALUATION.md:73`, `docs/06-DEMO-90S.md:29`, `docs/adr/0001-hidden-world-family.md:32`, `.agents/skills/demo/SKILL.md:16`, `prompts/opencode/p2-identifiability.md:35` |
| A02 | `uv run bbx advise --scenario ambig` exits 2. | `docs/03-LADDER.md:88`, `docs/05-EVALUATION.md:72` |
| A07 | `uv run bbx demo --scenario all --seed 0 --record` with a scratch MP4 path exits 2. `demo-out/90s.mp4` is ignored and unavailable here. | `.agents/skills/demo/SKILL.md:14,28`, `docs/06-DEMO-90S.md:8,45–46,53`, `docs/07-WORKFLOW.md:22`, `docs/09-WRAP-UP.md:35,47`, `docs/11-ROADMAP.md:84`, `docs/03-LADDER.md:136` |
| A24 | `uv run bbx eval --with-surrogate` with a scratch output exits 2. The flag is suggested as a possible addition. | `.agents/skills/eval-gate/SKILL.md:12` |
| Planned | The timing flag `--profile` belongs to R-36. The parallel command is now available and was checked under R-25. | `docs/03-LADDER.md:118,127`, `docs/adr/0008-parallel-probes.md:106–111` |

Short numbered document names resolve by prefix. `covers/R-14.md` is an example
(`docs/07-WORKFLOW.md:152–160`). `STATUS.md` is a rejected alternative
(`docs/adr/0002-single-repo-contract-first.md:29`). `demo-out/r21-return-acceptance.md` is a local
record (`progress/codex-b.md:77`). The learning PDFs and their sources are future WRAP outputs
(`docs/learn/README.md:10–19`, `prompts/05-learn-packs.md:5,21`, `docs/09-WRAP-UP.md:62–72`).
Template names, external-tool flags and these examples were excluded from missing deliverables.

## Questions

1. **Leader / I** — Which protocol should govern WRAP and S3? Does Q2 in
   `docs/08-OPEN-QUESTIONS.md:9` still need a domain decision? Who will reconcile the seat map
   and document scope for the additional tests and weights?
2. **G / O / I** — Should the pitch promise the illustrated extra launch for a particular pair,
   or does it require a sensor contract and CLI stop behaviour? Which live layout and closing
   comparison should the speaker rehearse?
3. **I / G** — Which C2 interpretation and C4 success threshold should be presented? Should
   calibration use a class event throughout, and should coverage target a noisy observation or
   simulator truth? Route any definition changes through an ADR.
4. **O / G** — What does R-18 achieve with aligned preprocessing and a genuinely disjoint split?
   What decision and loss would justify R-19 stopping?
5. **Leader / demo operator** — Where are the target laptop frame-rate record, three spoken runs,
   independent operator observation, R-39 checklist and playable offline backup? None was verified
   here. No training run, gate transition, release or submission was performed.

## Sign-off

Signed by **CHEN Qianjin** ([@KevinQianjin](https://github.com/KevinQianjin)) · Auditor · 2026-12-22 UTC

**Verification method** · Codex reproduced the results, ran the tests and replayed the demo.
Antigravity independently reviewed the code, documentation and logs in read-only mode.
