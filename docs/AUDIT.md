# BLACK BOX · R-45 independent audit

**23 Dec 2026 HKT** · Seat A · [Review commit `fb67788`](https://github.com/RioluMeltan/MTTWorldModel/commit/fb677885f67620264f4ccb852926929d0bf8474c) · [Questions](#questions) · [Sign-off](#sign-off)

**The auditor recommended deferring release sign-off at the reviewed commit.** The original
review found a prior-definition decision score and a reversible stop certificate. B later
corrected the certificate and regenerated the signed report in `11718ac`; `bbx report-check`
passed and `probes_to_decision` is 9.00000 (the unresolved score), so the new result shows no
exact early-stop savings. Independent review of these later fixes and the team video remain open.
The [ladder](03-LADDER.md) records S1 and S3 as passed and S2 as a leader override.

| Scope | Result |
|---|---|
| Original 27 at the auditor's reviewed commit | **9 verified fixes** · 11 partial · 5 failed · 2 unverified |
| New A28–A36 | **9 findings** · 2 high · 5 medium · 2 low |
| Current status cells, all 36 | **32 fixed** · 3 disputed · 1 leader-accepted risk; later owner fixes still await independent review |
| Evidence | [Brief](#brief-evidence) · [Demo](#demo-number-check) · [Decision rule](#decision-rule) · [32 completed rungs](#rung-checks) |

## Findings

[High](#high-8) · [Medium](#medium-16) · [Low](#low-3) · [Verified fixes](#verified-fixes-9)

Select a source to open the reviewed lines or a commit to see the change.

All audit timestamps use Hong Kong time (HKT).

- **Found by** names the finder. Discovery times are upper bounds based on the available records.
  On 22 Dec, the first review arrived at 19:43 and A21 first appeared in a commit at 20:05.
  On 23 Dec, the second review arrived at 18:42 and the A36 replay result was recorded at 18:51.
  A35 was mentioned in the first review and received its own ID today. Exact first-observation
  times were unavailable.
- **Changed by** gives the Git author and commit time of the substantive edit under review, to the
  minute. A26 is an evidence entry. A dash means no applicable change or verification was recorded.
- **Review** lists the technical result, reviewers and any handback acknowledgement (ACK).
  Codex tested the checkout and Antigravity inspected the earlier read-only snapshot.
  A partial result leaves a specific gap. A failed check contradicts the stated resolution.
  [Unverified](#unverified-findings) means evidence is missing. A dash means no repair was verified.
- **Final reviewer** names the person who confirmed each finding and its status on 23 Dec.
  Open findings still require follow-up by their owners.

### High (8)

| ID | Finding · file:line | Severity | Owner | Found by · HKT | Status · change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A02 | **R-11 never stops on ambiguity**<br>[bbx/cli.py:81–97,141–162](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/cli.py#L81)<br>[docs/03-LADDER.md:90–91](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/03-LADDER.md#L90) | high | G, O, I | Antigravity<br>22 Dec 19:43 | `fixed dfdc57c`<br>The loop now checks whether every mathematically possible candidate in a stationary episode has the same public prediction on all allowed probes and stops before spending a probe. `bbx demo --scenario ambig --budget 6` selects a real equivalent pair [193, 1194] as a constructed prior, records `stopped_for_ambiguity=true`, spends zero probes, and prints an added launch with 1.000 noiseless bit. A distinguishable-pair regression continues probing; the full suite and bbx verify exited 0. The demo is explicitly scoped in docs/05; this does not claim a full-family Gaussian posterior collapses to that pair. | codex-b<br>23 Dec 20:41 | **FAIL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A03 | **R-12 overstates what a launch resolves**<br>[docs/00-BRIEF.md:35,40,57,122](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/00-BRIEF.md#L35)<br>[bbx/identify.py:93–126](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/identify.py#L93) | high | O, I | Antigravity<br>22 Dec 19:43 | `fixed 3222a0b`<br>The real-family CLI now says the top extra launch narrows its six-world ambiguous class without uniquely identifying the world. It promises a full noiseless split only when information gain reaches log2(class size). The Brief and R-12 wording distinguish the constructed-pair test from real-family behavior. The real-family CLI and focused tests passed; report-check passed. | codex-b<br>23 Dec 20:36 | **PARTIAL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A04 | **C4 recovery is conditional**<br>[docs/00-BRIEF.md:36,123](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/00-BRIEF.md#L36)<br>[docs/RESULTS.md:31–35](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/RESULTS.md#L31) | high | I, G | Antigravity<br>22 Dec 19:43 | `fixed a405425`<br>Brief C4 now states that recovery_probes averages 347 episodes that recovered within budget, among 495 detected in 1,000 changed episodes. The detection denominator and control false-alarm count are explicit. report-check passed. | codex-b<br>23 Dec 20:44 | **PARTIAL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A05 | **Conflicting release runs**<br>[docs/05-EVALUATION.md:11–13,87](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/05-EVALUATION.md#L11)<br>[docs/09-WRAP-UP.md:32–33](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/09-WRAP-UP.md#L32)<br>[prompts/09-final-check.md:19](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/prompts/09-final-check.md#L19) | high | I, G | Antigravity<br>22 Dec 19:43 | `fixed 4d3ed4a`<br>The published eval command is now N=1000, budget 8, seed 0, --all, and explicit docs/RESULTS.md in evaluation, wrap, and final-check instructions. A command-consistency check passed; the long regeneration is still running. | codex-b<br>23 Dec 20:32 | **PARTIAL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A06 | **The live script omits a click**<br>[docs/06-DEMO-90S.md:11–19,28–35](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/06-DEMO-90S.md#L11)<br>[bbx/ui/index.html:248,452,767](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/ui/index.html#L248) | high | I, G | Antigravity<br>22 Dec 19:43 | `fixed 4d3ed4a`<br>The live script now names the Reveal and Compare baselines clicks. Its beat budgets sum to 90 seconds and match the timeline. The full live path browser gate passed in A30; a human-spoken rehearsal remains open. | codex-b<br>23 Dec 20:32 | **PARTIAL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A07 | **Backup playback lacks evidence**<br>[docs/06-DEMO-90S.md:6–7,52–57,65–66](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/06-DEMO-90S.md#L6)<br>[docs/09-WRAP-UP.md:34–38,52–53](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/09-WRAP-UP.md#L34) | high | G, I, demo operator | Antigravity<br>22 Dec 19:43 | `disputed`<br>[`a265f7c`](https://github.com/RioluMeltan/MTTWorldModel/commit/a265f7c6e6cf66cf1f185f83d00a6d364c981037)<br>The unsupported recording command was withdrawn. The team owns capture at R-38. No playable backup or README link was available to verify. | Trent Chen<br>22 Dec 21:17 | **PARTIAL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A28 | **R-18 tests an unusually narrow split**<br>[bbx/family.py:44–49](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/family.py#L44)<br>[bbx/amortized.py:127–130,217–219](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/amortized.py#L127) | high | O, G | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed ab0f506`<br>Evaluation docs now label the structured every-tenth-world holdout: 1,188 training worlds have no friction in slot 11, versus 110/132 holdout and 87/100 sampled test worlds in that slot. The saved amortised row is explicitly a shifted-holdout result, not a random-world generalisation estimate. Counts were recomputed from the canonical family; report-check passed. | codex-b<br>23 Dec 20:42 | — | CHEN Qianjin |
| A29 | **R-52 can certify a reversible decision**<br>[bbx/belief.py:53–57,74–79](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/belief.py#L53)<br>[bbx/selectors.py:64–70](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/selectors.py#L64)<br>[bbx/loop.py:103–106](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/loop.py#L103) | high | O, G, I | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed 78072f1`<br>The certificate now uses finite-prior structural support, so rounded posterior zeros remain possible. `tests/test_voi.py::test_a29_real_board_counterexample_never_certifies_rounded_zero` reproduces the two-board action switch and confirms no premature stop. The regenerated R-52 report now scores the strict certificate at 9.00000; independent auditor review is pending. | — | — | CHEN Qianjin |

### Medium (16)

| ID | Finding · file:line | Severity | Owner | Found by · HKT | Status · change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A09 | **Old decision score under a new definition**<br>[docs/RESULTS.md:48–54](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/RESULTS.md#L48)<br>[docs/05-EVALUATION.md:39](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/05-EVALUATION.md#L39)<br>[bbx/evals.py:146–156,286–297](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/evals.py#L146) | medium | O, G, I | Antigravity<br>22 Dec 19:43 | `fixed 11718ac`<br>ADR-0009 and the rounded-zero regression use mathematical support for the action-invariant certificate. The full seed-0 N=1000/B=8 --all generator exited 0 and replaced the MAP-confidence 6.21700 with the strict decision score 9.00000. report-check and the focused tests passed. The result shows no exact early decision stop within budget; no decision-probe savings are claimed. | codex-b<br>23 Dec 21:13 | **FAIL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A10 | **ECE example reverses the direction**<br>[docs/05-EVALUATION.md:34,46–48](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/05-EVALUATION.md#L34)<br>[bbx/metrics.py:23–32](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/metrics.py#L23) | medium | I, G | Antigravity<br>22 Dec 19:43 | `fixed 47312df`<br>The ECE note now correctly calls a correct two-way tie (confidence 0.5, hit 1) underconfidence by 0.5. The metric implementation was unchanged. | codex-b<br>23 Dec 20:28 | **PARTIAL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A12 | **Metric names still differ**<br>[docs/03-LADDER.md:89](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/03-LADDER.md#L89)<br>[docs/05-EVALUATION.md:36–37,48–50](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/05-EVALUATION.md#L36)<br>[docs/00-BRIEF.md:121](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/00-BRIEF.md#L121) | medium | I, G | Antigravity<br>22 Dec 19:43 | `fixed 4d3ed4a`<br>The R-10 acceptance, evaluation definitions, kill criterion, and Brief C2 label now use generated column names cf_rmse_x/cf_rmse_speed, change_latency, and recovery_probes. report-check passed. | codex-b<br>23 Dec 20:32 | **PARTIAL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A13 | **S2 rehearsal evidence**<br>[docs/03-LADDER.md:4,94](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/03-LADDER.md#L4)<br>[progress/codex-a.md:41–45](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/progress/codex-a.md#L41-L45) | medium | G, leader | Antigravity<br>22 Dec 19:43 | `accepted-risk`<br>The leader allowed R-15 to land and Stage 3 to open. Three consecutive spoken runs on the demo laptop remain unverified. | — | **UNVERIFIED**<br>Codex<br>Antigravity | CHEN Qianjin |
| A14 | **R-39 checklist remains open**<br>[docs/03-LADDER.md:110](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/03-LADDER.md#L110)<br>[docs/ui/INDEX.md:25–30](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/ui/INDEX.md#L25) | medium | O, demo operator | Antigravity<br>22 Dec 19:43 | `disputed`<br>[`f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>The index identifies the checklist and records laptop timing. Its non-reader test remains unchecked. Supply the observation and reconcile the PR wording. | Trent Chen<br>23 Dec 11:54 | **FAIL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A15 | **The unresolved peg looks solid**<br>[bbx/ui/index.html:25,52,65,156–158,426–433](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/ui/index.html#L25) | medium | G, O | Antigravity<br>22 Dec 19:43 | `fixed ab80369`<br>A contrasting dark stripe overlay now appears on a filled mint peg when unresolved, with the dashed outline and label retained. Desktop and narrow reveal browser gates checked the computed stripe and outline, passed the animation gate, and reported no overflow or console errors. | codex-b<br>23 Dec 20:30 | **FAIL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A16 | **Partial report handling**<br>[bbx/cli.py:131–134](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/cli.py#L131)<br>[bbx/evals.py:339–350](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/evals.py#L339)<br>[README.md:53](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/README.md#L53) | medium | I, G | Antigravity<br>Codex<br>22 Dec 19:43 | `fixed fcc97bb`<br>The canonical path still rejects partial evaluation. The release checker now rejects a report missing board or resistor forecast ablations and mismatched domain episode counts. Focused tests, the full suite (144 passed), and report-check passed. | codex-b<br>23 Dec 20:50 | **PARTIAL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A17 | **Inference seat still mislabeled**<br>[bbx/contracts.py:389](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/contracts.py#L389)<br>[.agents/skills/rung/SKILL.md:25](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/.agents/skills/rung/SKILL.md#L25) | medium | I | Antigravity<br>22 Dec 19:43 | `fixed d366379`<br>The Belief protocol docstring and R-05 skill example now identify seat O as the inference owner. No type or runtime contract changed; bbx verify passed with zero stubs. | codex-b<br>23 Dec 20:33 | **PARTIAL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A18 | **Wiring and cut authority**<br>[docs/02-CONTRACTS.md:12–21](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/02-CONTRACTS.md#L12)<br>[docs/07-WORKFLOW.md:200–201](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/07-WORKFLOW.md#L200)<br>[docs/09-WRAP-UP.md:39–40](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/09-WRAP-UP.md#L39) | medium | I, leader | Antigravity<br>22 Dec 19:43 | `fixed f161113`<br>The shared-rung note and workflow now assign loop/UI wiring to G and integration docs/merges to I. The wrap checklist leaves `[!]` cuts to the leader. Rung owner mapping is unchanged; bbx verify passed. | codex-b<br>23 Dec 20:34 | **PARTIAL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A19 | **README queue has drifted**<br>[README.md:56–59](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/README.md#L56)<br>[docs/03-LADDER.md:123–124,145,151](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/03-LADDER.md#L123) | medium | I | Antigravity<br>22 Dec 19:43 | `fixed 47312df`<br>README now points to the live ladder STATE and rows instead of repeating completed/next rung claims; the stale R-26/R-27 queue is gone. | codex-b<br>23 Dec 20:28 | **PARTIAL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A20 | **Teaching values and simulator description**<br>[prompts/05-learn-packs.md:12–13](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/prompts/05-learn-packs.md#L12)<br>[bbx/contracts.py:194–196](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/contracts.py#L194)<br>[bbx/sim.py:217–223](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/sim.py#L217) | medium | I, B | Antigravity<br>22 Dec 19:43 | `fixed 47312df`<br>The teaching prompt now uses SensorConfig sigmas 0.05/0.05/0.03. Both domain notes say simulate_grid uses nested deterministic loops, matching bbx/sim.py. | codex-b<br>23 Dec 20:28 | **FAIL**<br>Codex<br>Antigravity | CHEN Qianjin |
| A30 | **R-26 browser gate skips the live path**<br>[tests/browser_r26.py:35](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/tests/browser_r26.py#L35)<br>[tests/browser_r26.cjs:59–76](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/tests/browser_r26.cjs#L59)<br>[bbx/cli.py:47–48](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/cli.py#L47) | medium | O, G | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed 2bdbc61`<br>The four-launch browser gate now covers preset, seal, prediction commit, probe, hidden switch, recovery, reveal, and expanded comparison. Requested 1280 and 375-width runs exited 0 without console errors or overflow; full suite 139 passed. Human stage rehearsal remains unverified. | codex-b<br>23 Dec 20:25 | — | CHEN Qianjin |
| A31 | **R-27 implies a unique world**<br>[bbx/ui/index.html:259–261,317](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/ui/index.html#L259)<br>[docs/05-EVALUATION.md:28](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/05-EVALUATION.md#L28)<br>[knowledge/SOURCES.md:18](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/knowledge/SOURCES.md#L18) | medium | G, I | Antigravity<br>23 Dec 18:42 | `fixed 2bdbc61`<br>The slide now names the true observational equivalence class and cites EPA Exhibit 4-77 at printed p. 427 / PDF p. 428; the mechanical figure is labelled pre-adjustment. Desktop and narrow browser gates passed; full suite 139 passed. | codex-b<br>23 Dec 20:25 | — | CHEN Qianjin |
| A33 | **A resistor refresh duplicates the oracle**<br>[bbx/evals.py:340–351,362–369](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/evals.py#L340)<br>[bbx/family.py:206–222](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/family.py#L206) | medium | G, B | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed fcc97bb`<br>A resistor refresh now strips an existing board-only oracle before appending the refreshed circuit section and one oracle. The board-only → resistor regression asserts one oracle and one resistor section; the full suite (144 passed) passed. | codex-b<br>23 Dec 20:50 | — | CHEN Qianjin |
| A34 | **A passing report check has limited scope**<br>[bbx/evals.py:383–417](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/evals.py#L383)<br>[tests/test_metrics.py:143–161](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/tests/test_metrics.py#L143) | medium | G, I | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed fcc97bb`<br>report-check now requires all four distinct C4 fields, the complete board/resistor/forecast/oracle section set, required rows, and matching seed/N/B across domains. Signed-report mutations for a single C4 field, mismatched resistor N, and a missing resistor ablation are rejected in tests; the full suite (144 passed) passed. | codex-b<br>23 Dec 20:50 | — | CHEN Qianjin |
| A36 | **C4 includes invisible changes**<br>[bbx/changes.py:31–37](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/changes.py#L31)<br>[bbx/evals.py:164–177](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/evals.py#L164)<br>[tests/test_changes.py:28–33](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/tests/test_changes.py#L28) | medium | G, B, I | Codex<br>23 Dec 18:51 | `fixed a405425`<br>A fresh seed-0 simulation reproduced 65 of 1,000 injected changes with identical noiseless readings on every allowed probe. Brief C4 and evaluation protocol disclose this invisible stratum beside the overall detected rate and retain all 1,000 events in its denominator. No estimand changed; report-check passed. | codex-b<br>23 Dec 20:44 | — | CHEN Qianjin |

### Low (3)

| ID | Finding · file:line | Severity | Owner | Found by · HKT | Status · change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A25 | **Historical R-39 reference**<br>[docs/11-ROADMAP.md:12](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/11-ROADMAP.md#L12)<br>[progress/opencode.md:36](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/progress/opencode.md#L36)<br>[progress/codex-a.md:1](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/progress/codex-a.md#L1) | low | I, O | Antigravity<br>Codex<br>22 Dec 19:43 | `disputed`<br>[`729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The stage diagram is corrected. The R-39 changes appear in [`75b5c38`](https://github.com/RioluMeltan/MTTWorldModel/commit/75b5c389c288a829c217ee9d4f69c06b23a7e112) and the acceptance log in [`ab51c77`](https://github.com/RioluMeltan/MTTWorldModel/commit/ab51c77692f58b656b69bfd7029ee18182e16623). This checkout cannot resolve the logged commit `47df1f5`. Preserve the historical entries. | codex-b<br>23 Dec 16:44 | **UNVERIFIED**<br>Codex<br>Antigravity<br>Trent Chen (ACK) | CHEN Qianjin |
| A32 | **R-27 inherits the header logo**<br>[bbx/ui/index.html:105–106,261](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/ui/index.html#L105) | low | G | Antigravity<br>23 Dec 18:42 | `fixed 2bdbc61`<br>The decorative mark is scoped to header strong. Browser checks at both requested widths confirm the header mark and no Decision mark; full suite 139 passed. | codex-b<br>23 Dec 20:25 | — | CHEN Qianjin |
| A35 | **The domain decision still reads as open**<br>[docs/08-OPEN-QUESTIONS.md:9](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/08-OPEN-QUESTIONS.md#L9)<br>[docs/03-LADDER.md:43,123](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/03-LADDER.md#L43) | low | I, leader | Antigravity<br>22 Dec 19:43 | `fixed f161113`<br>Q2 now records the implemented 2D simulated domain from accepted ADR-0001 and distinguishes the R-26 3D reveal as presentation, not a new physics domain. The expired pending-decision text is removed. | codex-b<br>23 Dec 20:34 | — | CHEN Qianjin |

### Verified fixes (9)

| ID | Finding · file:line | Severity | Owner | Found by · HKT | Status · change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A01 | **R-18 scaling and overlap**<br>[bbx/amortized.py:54–57,126–136,217–224](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/amortized.py#L54) | high | O, G | Antigravity<br>22 Dec 19:43 | [`fixed f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>Input scale now matches training. All 100 evaluation indices are disjoint from training. See A28 for the new split bias. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex<br>Antigravity | CHEN Qianjin |
| A08 | **C2 comparison scope**<br>[docs/00-BRIEF.md:34](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/00-BRIEF.md#L34)<br>[docs/RESULTS.md:13,15,19,68–70](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/RESULTS.md#L13) | medium | I, G | Antigravity<br>22 Dec 19:43 | [`fixed f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>The Brief distinguishes the collapsing baseline from a forecast on the same EIG history. The latter ties at printed precision. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex<br>Antigravity | CHEN Qianjin |
| A11 | **Coverage target and units**<br>[docs/05-EVALUATION.md:44–46](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/05-EVALUATION.md#L44)<br>[docs/RESULTS.md:25](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/RESULTS.md#L25) | medium | I, G, O | Antigravity<br>22 Dec 19:43 | [`fixed f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>The text now identifies marginal channel coverage of noiseless targets using predictive intervals that include sensor noise. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex<br>Antigravity | CHEN Qianjin |
| A21 | **Formula delimiters in Markdown**<br>[docs/03-LADDER.md:76,104,106,143](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/03-LADDER.md#L76)<br>[knowledge/CONCEPTS.md:34](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/knowledge/CONCEPTS.md#L34)<br>[knowledge/GLOSSARY.md:15](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/knowledge/GLOSSARY.md#L15) | medium | I | Codex<br>22 Dec 20:05 | [`fixed f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>The formulas render in one cell. All 40 ladder rows retain their seven columns and visible status. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex<br>Antigravity | CHEN Qianjin |
| A22 | **Provenance of learned rows and SMC**<br>[docs/05-EVALUATION.md:52–57](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/05-EVALUATION.md#L52)<br>[docs/RESULTS.md:23,39–40,58–59](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/RESULTS.md#L23) | low | O, G | Antigravity<br>22 Dec 19:43 | [`fixed 729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The guide and report describe saved values, replacement sampling, machine-specific speed and the full-family zero-jitter particle run. | codex-b<br>23 Dec 16:44 | **PASS**<br>Codex<br>Antigravity<br>Trent Chen (ACK) | CHEN Qianjin |
| A23 | **Surrogate hidden widths**<br>[bbx/surrogate.py:75–77](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/bbx/surrogate.py#L75)<br>[tests/test_surrogate.py:37](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/tests/test_surrogate.py#L37) | low | O | Antigravity<br>22 Dec 19:43 | [`fixed 729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The property returns output widths (128, 64). They match the stored model and the regression test. | codex-b<br>23 Dec 16:44 | **PASS**<br>Codex<br>Antigravity<br>Trent Chen (ACK) | CHEN Qianjin |
| A24 | **Starter prompts and UI run order**<br>[prompts/02-start-codex-b.md:18,24](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/prompts/02-start-codex-b.md#L18)<br>[prompts/01-start-codex-a.md:26](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/prompts/01-start-codex-a.md#L26)<br>[prompts/opencode/README.md:46–48](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/prompts/opencode/README.md#L46) | low | I, G, B | Antigravity<br>22 Dec 19:43 | [`fixed 729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The 10 s limit, generated-file exception, R-39 order and surrogate flag are reconciled. A16 covers the separate output command. | codex-b<br>23 Dec 16:44 | **PASS**<br>Codex<br>Antigravity<br>Trent Chen (ACK) | CHEN Qianjin |
| A26 | **Full-grid and Node evidence**<br>[tests/test_sim.py:128–138](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/tests/test_sim.py#L128)<br>[tests/test_ui.py:86,96,139,198](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/tests/test_ui.py#L86)<br>[progress/codex-b.md:114](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/progress/codex-b.md#L114) | low | G, B | Antigravity<br>22 Dec 19:43 | [`fixed ab6fb17`](https://github.com/RioluMeltan/MTTWorldModel/commit/ab6fb17208bd62cfe0ac54f53b77446c4b2c989c)<br>Evidence supplied. The subset test covers the specified 100 worlds. All 35,640 scalar results matched independently. Four Node checks ran. | Evidence<br>codex-b<br>23 Dec 11:28 | **PASS**<br>Codex<br>Trent Chen (ACK) | CHEN Qianjin |
| A27 | **Three local citations**<br>[docs/00-BRIEF.md:130,136](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/00-BRIEF.md#L130)<br>[docs/06-DEMO-90S.md:19](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/docs/06-DEMO-90S.md#L19) | low | A | Antigravity<br>Codex<br>22 Dec 19:43 | [`fixed cccdfba`](https://github.com/RioluMeltan/MTTWorldModel/commit/cccdfba9fa9b9b51b35b995fecca0477882d9e48)<br>The Q4, MVP decision and results links all resolve to the intended tracked files. | KevinQianjin<br>22 Dec 20:05 | **PASS**<br>Codex<br>Antigravity | CHEN Qianjin |

> **Owner codes** follow [AGENTS.md](../AGENTS.md). The first seat coordinates the response.
> **I** integrator · **O** OpenCode / inference · **G** generalist / evaluation and UI ·
> **B** physics · **A** independent auditor. Leader and demo operator are project roles.
> The owner, the Git author and the person confirming a repair can differ.

### Unverified findings

| Finding | Reason |
|---|---|
| **A13** · S2 rehearsal | G timed scripted runs on a different laptop. No timings were available for three consecutive spoken runs on the demo laptop. |
| **A25** · R-39 history | The log time matches the author time of `75b5c38`. Without `47df1f5` in this checkout, we could not compare it with `75b5c38` or `ab51c77`. |

### Review history

The [22 Dec table](https://github.com/RioluMeltan/MTTWorldModel/blob/d87e664c1044e84f3c25540220b1d078925ed103/docs/AUDIT.md#L26-L52)
records the original review. Codex verified the Antigravity findings. Antigravity verified A21.
Both reviewed A16, A25 and A27. CHEN Qianjin confirmed those original findings on 22 Dec.

For multi-commit work the table identifies the reviewed change. Earlier steps are recorded here.
Trent Chen added the R-39 laptop measurement in [`ffa0def`](https://github.com/RioluMeltan/MTTWorldModel/commit/ffa0def86636a1816c463a053a8e62afad39bebc)
on 22 Dec at 21:16 HKT. On 23 Dec codex-b published N=1,000 at 11:12 in
[`ff4c628`](https://github.com/RioluMeltan/MTTWorldModel/commit/ff4c6287a561d3255527aeecf7b7d73a7f2a8aeb) (A04–A05),
corrected the physics prompt at 13:08 in [`78c4268`](https://github.com/RioluMeltan/MTTWorldModel/commit/78c4268ea902e771c963532b581a0a2a30784437) (A24)
and added the decisive-observation test at 17:50 in [`64512a1`](https://github.com/RioluMeltan/MTTWorldModel/commit/64512a14e2926844cca74e2b36fba2012a8c0577) (A09).

The [R-67 handback](../covers/R-67.md) records 25 owner-reported fixes, one accepted risk and
one provenance dispute. The [incoming status edits](https://github.com/RioluMeltan/MTTWorldModel/blob/64512a14e2926844cca74e2b36fba2012a8c0577/docs/AUDIT.md#L26-L52)
postdate that sign-off. The table above gives the auditor’s current dispositions under the
[triage rules](AUDIT-TRIAGE.md). This separation addresses **AG-N02**. A disputed row names
the evidence still needed. Only A13 carries a leader exception.

Antigravity returned 7 passes, 11 partial results, 6 failures and 3 unverified items.
Two classifications changed after reconciliation. A01 closes the scale and overlap defects.
A28 tracks the newly observed split bias. The full-grid run and four Node tests close A26.
Codex verified the new findings against source, replay or a minimal example. The seven second-review
groups map to A09/A29 (AG-N01), the history above (AG-N02), A30 (AG-N03), A31/A32 (AG-N04),
A33 (AG-N05), A34 (AG-N06) and A35 plus the handback question (AG-N07).

**Main update.** At [`fb67788`](https://github.com/RioluMeltan/MTTWorldModel/commit/fb677885f67620264f4ccb852926929d0bf8474c)
on 23 Dec at 18:48 HKT, Trent Chen (I) acknowledged the R-67 handback in
[the integrator’s ledger](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/progress/deepseek.md#L67)
and removed the cover entry. [B’s assignment](https://github.com/RioluMeltan/MTTWorldModel/blob/fb677885f67620264f4ccb852926929d0bf8474c/covers/R-67.md#L3-L4)
covered A22–A25. The ACK records the A25 dispute and also names A26, which B already shared with G.
All five ACK labels refer to this one handback. The reviewed logs contain no separate ACK from O or G.
The technical verdicts come from independent checks.

The program, results and audit table were unchanged. The remaining R-26, R-27 and R-52 handbacks
follow the return process. All finding locations use `fb67788`.

## Reproduction

The joint review started at `64512a14e2926844cca74e2b36fba2012a8c0577`. Before testing, the working copy
and all 136 files of the independent snapshot matched that tree after line-ending normalization.
The snapshot contained no Git directory. The checkout advanced to `fb67788` during the run.
Only the ladder and the integrator’s ledger changed. The full suite was rerun at that revision.
All tests ran from the isolated audit checkout with an
external locked environment, Python 3.14.6, NumPy 2.5.5 and Node 24.24.0.

```powershell
uv sync --locked --offline
uv run pytest -q
uv run bbx verify
uv run bbx report-check
$out = Join-Path $env:TEMP ("bbx-" + [guid]::NewGuid().ToString('N') + ".md")
uv run bbx eval --n-worlds 1000 --budget 8 --seed 0 --all --out "$out"
uv run bbx report-check --results "$out"
uv run python -m bbx.family --oracle --seed 0
uv run python -m bbx.family --oracle --seed 1
```

The repeat run passed **132 tests with zero skips** in 56.39 s. The verifier reported contracts OK, 27 probes,
14 modules and zero stubs. The checked-in report passed `report-check`. The full evaluation finished
in **2,411.08 s** and its scratch report also passed. After normalizing line endings, the
only differences were the decision explanation, `probes_to_decision` (**6.21700 → 3.40100**)
and the integrity footer. The published and regenerated body hashes begin `e92a20aa83d9` and
`a92587d296db` respectively. The working results file was left intact.

Run the six browser checks with `tests/browser_r26.py` using widths 1280 and 375, once each
with `--motion normal`, `--motion reduce` and `--script browser_r27.cjs`. The browser tests used
the locked interpreter and a temporary Chrome profile. The live route ran separately via
`python -B -m bbx.cli demo --scenario all --seed 0 --serve` on loopback.

## Brief evidence

[Brief §Evidence](00-BRIEF.md) lines 114–126 ·
[Generated results](RESULTS.md) lines 3–35. The second scoring pass reused the public simulator
and episode generator. It recomputed class membership, errors, coverage, ECE and bootstrap
intervals from the posteriors. All 9 board rows × 7 metrics × 3 values (mean and endpoints)
agree at five decimal places.

| Brief | Recalculation | Results lines |
|---|---|---|
| 115–116 · protocol | Seed 0, **1,000** distinct worlds, B = **8**. Paired 95% intervals use 1,000 shared resamples of 1,000 indices with replacement, RNG (0, 3), percentiles 2.5 and 97.5. | 3, 7 |
| 120 · C1 | First step with ≥0.9 mass on the true class, or 9. EIG 3,745/1,000 = **3.74500** [3.68495, 3.80300]. Random 8,031/1,000 = **8.03100** [7.91600, 8.13405]. Solved by step 8, **1.00000 vs 0.28300**. Top-1 class hits, **1.00000 vs 0.54300**. | 11, 15 |
| 121 · C2 | EIG vs map_only. Position RMSE **0.00000 vs 0.26295** [0.25170, 0.27489]. Speed RMSE **0.00000 vs 0.30440** [0.29297, 0.31542]. Coverage **1.00000 vs 0.64590**. | 13, 15, 19, 23–25 |
| 122 · C3 | Size >1 on all 27 noiseless predictions at tolerance 10⁻⁶. 502/1,000 = **0.50200** [0.47100, 0.53300]. In those 502 episodes the largest final EIG world weight remained below 0.9. | 21 |
| 123 · C4 | Switch after 4. Detections 495/1,000 = **0.49500**. Mean delay 632/495 = **1.27677**. Mean recovery after the alert 803/347 = **2.31412**. Control alarms 1/1,000 = **0.00100**. | 27–35 |

**C2.** The 20 shared held-out draws used 5–15 distinct probes per episode (median 9).
Normalize x by board width and speed by launch speed. Average the per-world RMSEs.
The three channel intervals are marginal. Requiring all three to cover together gives 0.55660
for map_only. Holding EIG observations fixed, MAP and posterior-mean forecasts agreed within
10⁻⁶ in all 1,000 episodes. This limits the comparison to the policies tested.

**C3.** Grouping the 1,320 worlds gives 792 classes, 140 ambiguous. Simulating the top
`sensor_advisor` recommendation fully separated **26/140** classes and **54/502** sampled
ambiguous worlds. The other 114 classes split only partly. The test in
`tests/test_identify.py:138–151` uses a constructed predictor. Nine of 27 proposed extra probes
use entry 3, which the board rejects. The advisor filters them out. The 26/140 figure comes
from this enumeration, outside the generated results table.

**C4.** Of 495 detections, 471 occurred within two launches. Of 1,000 changed episodes,
**347 recovered within budget**. The one control alarm occurred in zero-based episode 758 at
step 2. The 65 undetectable changes in A36 all moved a peg and produced identical
27 × 3 grids. For example, episode 9 moves world 809 to 249. To reproduce, sample with RNG
(0, 0), call `make_change(world, 4, default_rng((0, i, 4)))` for each zero-based episode
and compare the two grids. None of those 65 episodes raised an alert after the move.
Rule 3 at Brief line 126 refers to [the generation rule](01-PRINCIPLES.md).

## Demo number check

[Script](06-DEMO-90S.md) · `bbx demo --scenario all --seed 0 --serve` · Demo layout · zero-based slots
peg 1, wall 9, friction 4. The browser and a separate replay through `create_app(seed=0, budget=4)`
used the same layout. An arbitrary judge layout changes the path.

| Script lines | Evidence from this replay |
|---|---|
| 6–12 · 0–18 s | The builder starts open. Choose the preset and SEAL. Three distinct objects on 12 slots give 12 × 11 × 10 = **1,320** equally weighted worlds. The animated lid appears at reveal. |
| 13 · 18–28 s | Three entries × three angles × three speeds = **27** choices. First launch (0, +30°, 4). Subtract mean posterior entropy at each noiseless outcome from log₂(1,320) under the uniform prior. The result is 3.5667391364 bits, printed as **3.566739** and displayed as 3.567 in the short field. |
| 14 · 28–42 s | Count weights ≥ 0.0001 after each step. **1,320 → 21 → 5 → 3 → 2** over four launches. The survivors each have 50% weight. |
| 15 · 42–52 s | Choose the first untried launch (0, 0°, 3), Predict, then Run probe. The 90% intervals give x **2.000** [1.918, 2.082], speed **1.180** [1.097, 1.262], time **4.619** [4.569, 4.668]. All three readings equal the means at shown precision. |
| 16 · 52–62 s | Worlds **193 and 1194** agree on all 27 predictions. Each extra launch at entry 1, −45°, speeds 2, 3 or 4 splits the pair into singletons. Two equal weights give 1 bit per option. |
| 17 · 62–75 s | Flip after probe 4. The alert appears at 5, within two probes. Counts **11 → 9 → 7 → 6**. Recovery at 8 costs 8 − 5 = **3** more probes. |
| 18 · 75–85 s | Choose **Reveal**. The trace reports 4 + 4 = **8** loop probes. The manual trial is separate. All three features match (3/3 = 100%). Exit RMSE over three unseen probes is 9.06 × 10⁻¹⁷, shown as **0.000**. |
| 19–23 · 85–90 s | Expand **Compare baselines**. In [RESULTS](RESULTS.md) lines 11–15 the 1,000-world means are 8.03100, 8.82200, 8.46400, 5.37600, 3.74500. Rounding halves up gives **8.03, 8.82, 8.46, 5.38, 3.75** for random, fixed, map_only, disagreement and EIG. |

The timeline adds to **90 s** (8 + 10 + 10 + 14 + 10 + 10 + 13 + 10 + 5). Lines 28–35 allocate
**82 s** (12 + 10 + 15 + 10 + 10 + 10 + 10 + 5). Clarify the opening, narrowing and change beats.
The optional R-27 slide falls outside the timer. The 10 s troubleshooting limit, the RTX 5070
machine, three consecutive ≤90 s spoken runs and the first-time viewer check are production
requirements. This local replay establishes the sequence. The seed-0 CLI control raised zero alerts.
The standalone change scenario uses a different board and reports switch, alert and recovery at 4, 6 and 8.

### Browser evidence

- R-26 ran three cycles per width and motion mode. Local Chrome at 1280 and 375 px reached
  110.11–120.01 fps in the normal animation measurements. Reduced motion rendered one frame.
  The six-probe harness skips prediction and change. Its elapsed times cannot certify a spoken run.
  The four-probe live route completed through prediction, change, reveal, comparison and back
  from the analogue slide with no console errors. The 3D reveal takes 1.3 s in the animation code.
- A15 reproduces in the [375 px reveal](ui/r26-reveal-375.png). The declared stripe
  `rgba(105,242,207,.16)` over `#69f2cf` yields the same RGB. The live peg had a gradient,
  a dashed outline and an unresolved label. Empty uncertain cells visibly differ.
- R-27 passed the two widths and returned to the boards. The [375 px slide](ui/r27-anchor-375.png)
  shows the stray brand icon. The slide labels the board result synthetic and disclaims field accuracy.
  [EPA Exhibit 4-77, PDF page 428](https://www.epa.gov/system/files/documents/2024-10/508_lcri_final_ea_10-21-2024.pdf#page=428)
  supports $40.50 visual, $307.60 + $64.21 = $371.81 vacuum and $1,490 mechanical **before adjustment**.
  K11 lists p. 427. Use the exhibit identifier. The 100,000 × ~$300 illustration is hypothetical.

## Decision rule

**A09 and A29.** The same 1,000 EIG-per-cost episodes give three distinct quantities.

| Quantity | Calculation | Meaning |
|---|---|---|
| Published under the old rule | 6,217 / 1,000 = **6.21700** | First individual MAP weight ≥0.9, including 502 unresolved scores of 9. |
| Score at `64512a1` and `fb67788` | 3,401 / 1,000 = **3.40100** | Both revisions use the same evaluator. It scores the first certificate on a full eight-step trace. Four first certify at step 8 and 16 never certify, scoring 9. |
| Launches with the optional stop enabled | 3,385 / 1,000 = **3.38500** | In a separate run, 980 episodes stopped early and 20 used all eight launches. The 16 unresolved cases each cost eight launches. |

For the last row, replay the same sample, RNG and unit-cost selector through
`run_episode(..., scenario="eval", decision_rule=DecisionStopRule(grid))`. The first certificate
histogram for steps 1–9 is 5, 129, 550, 204, 66, 16, 10, 4, 16. The two ways of scoring it agree.
The full traces showed no later action switches after certification. That empirical result alone
cannot establish the universal claim in [ADR-0009](adr/0009-action-invariant-decision-stop.md).

**Reproduction with two real boards.** Use zero-based indices, the default sensor and a uniform
prior over worlds 0 and 120. Evaluate two successive possible observations without a reset.
The second reading is deliberately extreme under the first hypothesis. These are constructed
inputs to the likelihood update. No observed benchmark failure rate is inferred.

```python
from bbx.contracts import ProbeSpace, SensorConfig
from bbx.family import enumerate_family
from bbx.loop import _candidate_belief
from bbx.selectors import DecisionStopRule
from bbx.sim import BoardSimulator

family = enumerate_family()
worlds = [family[0], family[120]]
sim, probes = BoardSimulator(), ProbeSpace().probes()
grid = sim.simulate_grid(worlds, probes)
belief, rule = _candidate_belief(grid, probes), DecisionStopRule(grid)
for probe, reading in [(probes[19], worlds[0]), (probes[15], worlds[1])]:
    belief = belief.update(probe, sim.run(reading, probe), SensorConfig())
    weights = belief.posterior()
    print(weights, rule.action(weights), rule.can_stop(weights))
```

The first log weights are 0 and −755.5713. Exponentiation rounds the second weight to zero,
so the rule returns action 2 and `True`. The next allowed update uses the retained finite log
weights, produces `[0, 1]` and selects action 11. The two boards disagree on the best launch.

On the full grid, exact grouping and the 10⁻⁶ partition both yield the same 792 classes.
Their preferred actions span five choices. The Gaussian update keeps finite log weights,
yet 1,155–1,319 of 1,320 floating-point masses were zero at certification. The smallest
positive mass seen was about 5 × 10⁻³²⁴. Ask O and I to specify how support is preserved
or define and justify an approximation through the ADR process.

## Additional evidence

### Models and split

- **A01 / A28.** Recreate 10,000 training draws with seed 0, exclude indices with remainder
  9 modulo 10, use the first eight probes and apply `_OBS_SCALE`. Both stored normalization
  vectors matched exactly. In-memory `train_amortized(out=None)` reproduced the learned parameters
  within 2.1 × 10⁻¹⁵. `evaluate_amortized(default_amortized())` returned exact top-1/ECE
  0.16000/0.08409 and amortised 0.00000/0.07084. The loss is reproducible for this split.
- With peg and wall fixed there are ten free friction positions in order. Every tenth world
  picks the last free position. The 132 reserved worlds use slots 9, 10 and 11 in counts
  **2, 20, 110**. The seed-0 test sample uses **0, 13, 87**. All 1,188 eligible training
  worlds were sampled. None uses slot 11. This distribution limits generalization claims.
- **A22 / A23.** Recreate the seed-0 permutation and benchmark the saved surrogate on its
  first 100 worlds across all 27 probes. Channel RMSEs 0.97134, 0.34979 and 0.68097 exceed
  the 2σ thresholds 0.10, 0.10 and 0.06. Replay of 50,000 training draws yielded 25,648
  distinct pairs. The saved speed ratio is 7.0970×. One local measurement gave 5.34×.
  Both runs miss the accuracy target.
- **A20 / A26.** `SensorConfig().sigma()` returns (0.05, 0.05, 0.03). The values in the
  prompt match the 2σ thresholds. `docs/08-OPEN-QUESTIONS.md:11` and
  `docs/10-DOMAIN-OPTIONS.md:28–29` describe vectorisation. The grid calls scalar
  `run` inside two loops. Full-grid equality and timing were measured separately on Windows
  with an Intel64 Family 6 Model 197 CPU.

### Ambiguity, oracle and report checks

- **A02 / A03.** At budgets 0, 6 and 8, `bbx demo --scenario ambig` prints the same
  group (110, 441, 771, 881, 991, 1101) and executes the entire budget. Expected gain is
  zero to six decimal places from launch 4. In `bbx advise --scenario ambig` the first
  three choices are entry 0, −45°, speeds 2/3/4. Each yields 1.251629 bits at cost 1.
  The 4+1+1 partition leaves four candidates tied. The live demo uses another group.
- **R-46.** A separate dynamic program grouped noiseless outcomes at tolerance 10⁻⁶.
  For a node containing one full-probe class the extra cost is zero. At depth zero an
  unresolved node adds one per remaining world. Otherwise charge one per world plus
  the child totals. Compare maximum entropy to minimum total cost across 27 probes.
  With N=60 and depth 3, seed 0 gives 142/60 vs 133/60, **6.7669%** over optimum.
  Seed 1 gives 132/60 vs 131/60, **0.7634%**. Both match the CLI. The test in
  `tests/test_family.py:134–138` checks repeatability and row prefixes. This oracle
  uses a noiseless model.
- **A05 / A16.** From the project root, partial board and resistor commands targeting the
  published path exit 2 before evaluation. In scratch space, `eval --all` uses N=50 and
  `eval --n-worlds 100 --budget 8 --seed 0 --all` uses N=100. Both generate successfully
  and both fail `report-check` against the current Brief with exit 1.
- **A33.** Use a fresh temporary path. Run `bbx eval --n-worlds 1 --out <tmp>`,
  then `bbx eval --domain resistors --n-worlds 1 --all --out <tmp>` on that same file.
  Two oracle sections result. The checker stops at `duplicate row seed`.
- **A34.** In memory, changing C1 to 3.74501, removing all C4 labels, misstating the
  false-alarm rate or changing a report without updating its footer was rejected.
  A single or repeated correct detection rate passed. On a temporary copy of the full
  report, a one-episode resistor refresh without `--all` removed both resistor forecast
  rows and still passed. The check compares the quoted Brief values and report integrity.
  It does not execute the generator or compare the script, README or decision row.

## Rung checks

All **32** rows marked `[x]` in the reviewed [ladder](03-LADDER.md) were checked for their named
artifacts. An artifact check does not grant a gate, change a rung or reproduce a hardware claim.

| Rung | Evidence at the reviewed commit | Result or gap |
|---|---|---|
| R-00 | Lockfile, contracts, MIT licence, `tests/test_boot.py` and `bbx/verify.py` | Boot artifacts present. The original stub counts describe the boot milestone. |
| R-01 | `tests/test_sim.py:11–100` | Straight, mirrored, speed, determinism, peg, friction and timeout checks passed. |
| R-02 | `tests/test_family.py:15–70` | 1,320 canonical layouts, repeatable sampling and normalized prior. |
| R-03 | `tests/test_belief.py:41–107` | Hand-computed Bayes, masking, normalization and immutability passed. |
| R-04 | `tests/test_sim.py:128–138` and the full scalar comparison | All 35,640 triples matched exactly. Local grid time 0.905 s. B’s separate timing is in `progress/codex-b.md:114`. |
| R-05 | `tests/test_selectors.py:56–112` | Separation, seeded selection, entropy-drop recomputation and zero gain passed. |
| R-06 | `tests/test_loop.py:14–62` and the seed-0 mini CLI | Six steps, first MAP class hit on step 3. Opaque candidate and round-trip checks passed. |
| R-07 | `docs/RESULTS.md:9–19` and `tests/test_metrics.py:115–123` | Table present, repeat test passed. The literal 50-world command now exits 2 (A16). |
| R-08 | `tests/fixtures/trace_mini.json` and `tests/test_ui.py:166–188` | Five fixture steps, 1,320 candidates and replay route verified. Live UI tested separately. |
| R-09 | `tests/test_ui.py:253–319` and the live builder | Seal and reveal work. The pre-reveal response omits layout details. |
| R-10 | `tests/test_counterfactual.py:31–118` and the live trial | Forecast precedes the observation. Three held-out records present. Literal metric name missing (A12). |
| R-11 | `tests/test_identify.py:42–115` and the ambiguous CLI | Class tests pass. The two-world stop fails (A02). |
| R-12 | `tests/test_identify.py:138–179` and the advisor CLI | Ranked options exist. The default top launch leaves four tied worlds (A03). |
| R-13 | `tests/test_change_beat.py:11–34` and change/control replay | CLI warning within two probes, recovery by step 8, control clean. Population limits in A04 and A36. |
| R-14 | `bbx/ui/__init__.py:36–59,209–225` and the reveal | Both boards and trace metrics appear. Filled-cell shading fails (A15). |
| R-15 | `tests/test_ui.py:333–363` and `docs/ui/INDEX.md:25–30` | Overlay and recorded frame-rate evidence exist. Three spoken rehearsals unverified (A13). |
| R-16 | `tests/test_smc.py:37–82,112` and the SMC row | 2,000-world total variation and 20,001-candidate checks passed. The benchmark uses 1,320 particles. |
| R-17 | `bbx/surrogate_weights.npz` and `docs/RESULTS.md:37–44` | Independent held-out RMSE reproduces the losing verdict. |
| R-18 | `bbx/amortized_weights.npz` and `docs/RESULTS.md:56–66` | Both posterior rows reproduce. Interpret the split narrowly (A28). |
| R-19 | `tests/test_voi.py:31–81` and `docs/RESULTS.md:46–54` | Unit-cost selector present. The decision row and stop guarantee need review (A09, A29). |
| R-20 | `tests/test_metrics.py:143–161` and scratch reports | Published check passes. The literal regeneration command defaults to N=50 and fails comparison (A05, A34). |
| R-21 | `tests/test_metrics.py:18–65` and `docs/RESULTS.md:72–92` | 12 networks, 9 terminal classes, 501 ambiguous episodes. Separate output needed. Refresh can duplicate the oracle (A33). |
| R-23 | `tests/test_ui.py:24–97` | Challenge stored, class ties and wrong guesses distinguished, reveal rendered. |
| R-24 | `tests/test_ui.py:139–165` | Node checked number provenance. The live explanation changed with the rationale. |
| R-25 | [ADR-0008](adr/0008-parallel-probes.md), `tests/test_loop.py:91–165` | Contract preceded the implementation. Six launches form three pairs chosen after steps 0, 2 and 4. Zero accepted, odd budget rejected. |
| R-26 | `bbx/ui/box3d.js` and `tests/browser_r26.py` | Vendored hashes and licence checked. Both widths cleared 30 fps locally. The harness covers a shorter route (A30). |
| R-27 | `tests/browser_r27.cjs` and `docs/ui/r27-anchor-375.png` | Source, synthetic label, one live score and return flow present. Wording and styling gaps (A31–A32). |
| R-39 | `docs/ui/INDEX.md:22–30` and 16 before/after PNGs | All four screens at both widths. Independent operation is still unchecked (A14). |
| R-45 | This dated record and the independent snapshot review | Technical recheck complete. Confirmed by CHEN Qianjin on 23 Dec 2026 HKT. |
| R-46 | `bbx/family.py:194–235` and `docs/RESULTS.md:94–101` | Both seeds reproduced. The table test checks prefixes only. See A33 for refresh behavior. |
| R-50 | `progress/codex-b.md:107` and the new scratch run | 1,000-world C1–C4 reproduced. Follow the explicit R-50 arguments. |
| R-67 | `covers/R-67.md:10–17` and all original rows | All 27 have owner dispositions. Independent verification leaves 17 disputed and A13 accepted-risk. |

R-52 was in progress at the shared snapshot. The action tests in `tests/test_voi.py:59–135`
passed, including prior and post-observation stops. A09 and A29 cover the remaining evidence.
R-22 was cut by the leader. Unstarted work was excluded.

## References and ownership

Checked all 64 tracked Markdown files, their local links, table shapes, command examples,
path-like tokens and rung IDs. All 68 IDs from R-00 to R-67 occur in the ladder, including
parked entries. Local Markdown destinations resolve. Remaining exceptions and scope follow.

| Where | Disposition for the owner |
|---|---|
| `AGENTS.md:96`, `docs/03-LADDER.md:78,109`, `docs/04-ARCHITECTURE.md:56`, `docs/11-ROADMAP.md:67`, `.agents/skills/eval-gate/SKILL.md:11–12` | Partial runs need explicit scratch output. A16 lists the exit code. The R-21 handback records an older invocation. |
| `docs/03-LADDER.md:108,144`, `prompts/08-auditor.md:30` and A05 | Only the explicit R-50 protocol regenerates the current sample here. The 50-world scratch example is a smoke test. |
| `docs/03-LADDER.md:131,148–149,172–173` | `--profile` and `bbx reproduce` are future work and exit 2 today. R-62 depends on parked R-42. The demo and wrap docs explicitly rule out `--record`. |
| `docs/07-WORKFLOW.md:160,181`, `docs/adr/0002-single-repo-contract-first.md:29`, `progress/codex-b.md:77` | `covers/R-14.md` is a worked example, `STATUS.md` a rejected design and `demo-out/r21-return-acceptance.md` a local receipt unavailable here. |
| `docs/learn/README.md:10–14,19`, `prompts/05-learn-packs.md:5,21`, `docs/03-LADDER.md:157` | The learning-pack sources and PDFs and `demo-out/90s.mp4` are planned R-38 outputs. The fallback is ignored by `.gitignore:8`. Check delivery separately. |
| `AGENTS.md:27–31`, `docs/02-CONTRACTS.md:12–16`, `docs/adr/0006-self-sustaining-loop.md:24` | Clarify ownership of `tests/test_counterfactual.py`, `tests/test_change_beat.py` and `tests/browser_r26.py` plus the two CJS files. Leader retains CUT. |
| `tests/test_boot.py:15–16`, `bbx/verify.py:12–27` | The import list is a subset. The verifier scans 14 modules for stubs. The model, resistor and UI tests supply behavior checks. |

## Questions

1. **O, G and I.** Which reproducible two-world case should drive R-11 and R-12? Should partial
   splits state exactly how many candidates remain?
2. **O and I.** How should R-52 handle finite log weights that round to zero? Does R-18
   intend to test a withheld friction position? Record any change in definition through an ADR.
3. **G, B and I.** Should C4 show invisible changes separately and state both detection and
   recovery denominators in the Brief? Which checks must a release report enforce?
4. **I and leader.** Can the team reconcile the wrap commands, cut authority, Q2 and remaining
   cover acknowledgements under `docs/07-WORKFLOW.md:172–184`? The active cover itself
   provides no evidence of a failed handback.
5. **Leader and demo operator.** Where are the three consecutive spoken runs on the stage
   laptop and the unaided builder trial? At R-38, where will the playable backup be delivered?

## Sign-off

Signed by **CHEN Qianjin** ([@KevinQianjin](https://github.com/KevinQianjin)) · Auditor · 2026-12-23 HKT

I confirm the results of this audit, including all 36 findings and the checks of 32 completed
rungs. My recommendation to defer release sign-off stands.

**Verification method** · Codex replayed the experiments, checked Git history and tested the UI.
Antigravity independently reviewed the `64512a1` snapshot.
