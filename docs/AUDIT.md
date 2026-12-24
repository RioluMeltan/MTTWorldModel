# BLACK BOX · R-45 independent audit

**24 Dec 2026 HKT · Seat A · Confirmed by CHEN Qianjin**

[Audited program `9d2f344`](https://github.com/RioluMeltan/MTTWorldModel/commit/9d2f34416f197d63d10408d81f560da0d2579638) · [Signed baseline `910bf91`](https://github.com/RioluMeltan/MTTWorldModel/blob/910bf913f7b91c33caffbe0e215bad73eb617dcf/docs/AUDIT.md) · [Questions](#questions) · [Sign-off](#sign-off)

**Recommendation — defer release approval.** The four evidence rows and the scripted
demo numbers agree with the seed-0 checks. The strict decision rule yields no early
savings. Before freeze, reconcile the release commands and Windows regeneration,
separate owner updates from audit approval, and obtain the outstanding human evidence.

| Scope | Independent assessment |
|---|---|
| 23 Dec baseline | All 36 rechecked. The 9 previously verified fixes held. Of 23 later owner claims, 17 now pass and **6 remain partial**. |
| A01–A36 today | **26 fixed** · 9 disputed · 1 leader-accepted risk |
| A37–A44 | **8 new disputes** · 2 high · 4 medium · 2 low |
| All 44 | **26 fixed** · **17 disputed** · **1 accepted-risk**. Open by severity — 5 high, 9 medium, 4 low. |
| Coverage | [Reproduction](#reproduction) · [Brief](#brief-evidence) · [Demo](#demo-number-check) · [Decision rule](#decision-rule) · [37 completed rungs](#rung-checks) |

## Findings

[High](#high-5) · [Medium](#medium-9) · [Low](#low-4) · [Verified fixes](#verified-fixes-26) · [Unverified findings](#unverified-findings)

Each source opens the **audited snapshot**, including the incoming report cited in A37.
The bold verdict is Codex’s assessment after checking the evidence.
**AG** gives Antigravity’s independent first-pass result or identifies a new finding it raised.
A **PASS** closes the stated issue. **PARTIAL** identifies a remaining gap. **FAIL** records
a failed check or a contradiction. **UNVERIFIED** means that evidence is unavailable.
Only A13 carries a leader decision. CHEN Qianjin reviewed all 44 findings and confirmed
the status recorded for each one. Open findings still require follow-up.

All audit times are **Hong Kong time (UTC+8)**, December 2026. Discovery times are upper
bounds to the minute from the review records. Changed by gives the Git author and
commit time of the substantive change or evidence. A dash means no applicable repair
was identified. A linked commit on an open row records progress only.

### High (5)

| ID | Finding and source | Severity | Owner | Found by · HKT | Status and change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A02 | **Ambiguity stop at the budget boundary**<br>[bbx/cli.py:81–108](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/cli.py#L81-L108)<br>[bbx/loop.py:136–143](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/loop.py#L136-L143)<br>[tests/test_loop.py:75–98](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_loop.py#L75-L98) | high | G, O, I | Antigravity<br>22 Dec 19:43 | `disputed` · [`dfdc57c`](https://github.com/RioluMeltan/MTTWorldModel/commit/dfdc57c4b63dd6b957655c30cfedc3e21abd43b7)<br>The six-probe allowance now stops before launch on the constructed pair. A zero budget is accepted and prints the same banner with the stop flag false. Check the prior first or reject zero. | codex-b<br>23 Dec 20:41 | **PARTIAL**<br>Codex<br>AG PARTIAL | CHEN Qianjin |
| A05 | **Two different release protocols**<br>[docs/03-LADDER.md:105](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L105)<br>[bbx/cli.py:35–41](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/cli.py#L35-L41)<br>[docs/09-WRAP-UP.md:32–33](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/09-WRAP-UP.md#L32-L33) | high | I, G | Antigravity<br>22 Dec 19:43 | `disputed` · [`4d3ed4a`](https://github.com/RioluMeltan/MTTWorldModel/commit/4d3ed4a441385bfac139b4894224ccf423dfaedf)<br>Wrap and final check now specify 1,000. R-20 still runs 50 by default and can replace the release file. Use the full R-50 command at every release entry point. | codex-b<br>23 Dec 20:32 | **PARTIAL**<br>Codex<br>AG PARTIAL | CHEN Qianjin |
| A07 | **Offline backup still pending**<br>[README.md:20–22](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/README.md#L20-L22)<br>[docs/06-DEMO-90S.md:52–57](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/06-DEMO-90S.md#L52-L57)<br>[docs/09-WRAP-UP.md:48–52](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/09-WRAP-UP.md#L48-L52) | high | G, I, demo operator | Antigravity<br>22 Dec 19:43 | `disputed` · [`a265f7c`](https://github.com/RioluMeltan/MTTWorldModel/commit/a265f7c6e6cf66cf1f185f83d00a6d364c981037)<br>Capture belongs to the team at R-38. The withdrawn flag is explained. No tracked video or playback link could be tested. Supply the link and offline playback evidence at freeze. | Trent Chen<br>22 Dec 21:17 | **PARTIAL**<br>Codex<br>AG PARTIAL | CHEN Qianjin |
| A37 | **Owner updates retain the earlier human approval**<br>[docs/AUDIT.md:14–16](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/AUDIT.md#L14-L16)<br>[docs/AUDIT.md:45–52](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/AUDIT.md#L45-L52)<br>[docs/AUDIT.md:434–437](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/AUDIT.md#L434-L437) | high | I, A, leader | Codex<br>Antigravity<br>24 Dec 18:16 | `disputed`<br>The incoming file flags pending review but changes 23 dispositions under the old review cells and signature. Preserve the signed snapshot and separate owner evidence from A’s acceptance. Resolve the conflicting instructions. | — | **FAIL**<br>Codex<br>AG finding | CHEN Qianjin |
| A38 | **Windows regeneration differs at the first line ending**<br>[bbx/evals.py:352–356](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/evals.py#L352-L356)<br>[bbx/cli.py:194–222](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/cli.py#L194-L222)<br>[tests/test_reproduce.py:9–32](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_reproduce.py#L9-L32) | high | G, I | Antigravity<br>Codex<br>24 Dec 18:16 | `disputed`<br>The full Windows run differs from Git at offset 22. Converting CRLF to LF alone restores the exact file. Specify release line endings and test a real regeneration on both platforms. | — | **FAIL**<br>Codex<br>AG finding | CHEN Qianjin |

### Medium (9)

| ID | Finding and source | Severity | Owner | Found by · HKT | Status and change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A13 | **S2 rehearsal exception**<br>[docs/03-LADDER.md:4](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L4)<br>[progress/codex-a.md:45](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/codex-a.md#L45)<br>[docs/06-DEMO-90S.md:59–64](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/06-DEMO-90S.md#L59-L64) | medium | G, leader | Antigravity<br>22 Dec 19:43 | `accepted-risk`<br>The leader allowed progression past S2. The exception remains limited to that decision. Supply three consecutive spoken runs on the demo laptop. | — | **UNVERIFIED**<br>Codex<br>AG UNVERIFIED | CHEN Qianjin |
| A14 | **R-39 checklist remains open**<br>[docs/03-LADDER.md:107](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L107)<br>[docs/ui/INDEX.md:25–30](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/ui/INDEX.md#L25-L30) | medium | O, demo operator | Antigravity<br>22 Dec 19:43 | `disputed` · [`f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>The index records laptop timing. The unassisted builder test is unchecked, and the ladder still requires PR evidence. Record the observation and reconcile the locations. | Trent Chen<br>23 Dec 11:54 | **FAIL**<br>Codex<br>AG FAIL | CHEN Qianjin |
| A16 | **Quick commands target a protected file**<br>[bbx/cli.py:142–145](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/cli.py#L142-L145)<br>[AGENTS.md:96](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/AGENTS.md#L96)<br>[.agents/skills/eval-gate/SKILL.md:11](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/.agents/skills/eval-gate/SKILL.md#L11) | medium | I, G | Antigravity<br>Codex<br>22 Dec 19:43 | `disputed` · [`fcc97bb`](https://github.com/RioluMeltan/MTTWorldModel/commit/fcc97bb163a73755fb6f3632028579046e0786bf)<br>The write guard and missing-ablation checks work. The R-07 and R-21 instructions still exit 2. Use explicit disposable paths for partial runs. See the reference list. | codex-b<br>23 Dec 20:50 | **PARTIAL**<br>Codex<br>AG PARTIAL | CHEN Qianjin |
| A30 | **Coverage of the four-launch path**<br>[tests/browser_a30.cjs:40–63](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_a30.cjs#L40-L63)<br>[covers/R-26.md:28](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/covers/R-26.md#L28)<br>[tests/browser_r26.py:65–70](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_r26.py#L65-L70) | medium | O, G | Codex<br>Antigravity<br>23 Dec 18:42 | `disputed` · [`2bdbc61`](https://github.com/RioluMeltan/MTTWorldModel/commit/2bdbc61d94ce7cc299022600caf6d49870c578a1)<br>The new path exercises prediction and the switch. The script accepts a wider viewport and never asserts the recovery step. Enforce 375 px and check detection at 5 and recovery at 8. | codex-b<br>23 Dec 20:25 | **PARTIAL**<br>Codex<br>AG PARTIAL | CHEN Qianjin |
| A34 | **Release checks miss counts and missing data rows**<br>[bbx/evals.py:391–411](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/evals.py#L391-L411)<br>[bbx/evals.py:428–434](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/evals.py#L428-L434)<br>[docs/00-BRIEF.md:125](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/00-BRIEF.md#L125) | medium | G, I | Codex<br>Antigravity<br>23 Dec 18:42 | `disputed` · [`fcc97bb`](https://github.com/RioluMeltan/MTTWorldModel/commit/fcc97bb163a73755fb6f3632028579046e0786bf)<br>Four distinct C4 labels, forecast rows and matching protocols are enforced. Altered C4 counts and omitted model or oracle data still pass. Validate the counts and required records. | codex-b<br>23 Dec 20:50 | **PARTIAL**<br>Codex<br>AG PASS | CHEN Qianjin |
| A39 | **The scorer loses restricted prior support**<br>[bbx/loop.py:144–148](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/loop.py#L144-L148)<br>[bbx/metrics.py:52–65](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/metrics.py#L52-L65)<br>[bbx/selectors.py:67–73](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/selectors.py#L67-L73) | medium | G, O | Antigravity<br>24 Dec 18:16 | `disputed`<br>On boards 0 and 120 with only the first possible, the loop stops at 0. The scorer returns 1. Pass the initial support to the scorer or state and enforce its uniform-prior restriction. | — | **FAIL**<br>Codex<br>AG finding | CHEN Qianjin |
| A40 | **The projector requests another launch after reveal**<br>[bbx/ui/__init__.py:158–168](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/__init__.py#L158-L168)<br>[bbx/ui/__init__.py:211–220](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/__init__.py#L211-L220)<br>[bbx/ui/projector.html:25–36](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/projector.html#L25-L36) | medium | G | Antigravity<br>24 Dec 18:16 | `disputed`<br>After one outcome and an early reveal, state contains both truth and a next probe. The projector still says Box sealed. Clear the pending probe and render a terminal state. | — | **FAIL**<br>Codex<br>AG finding | CHEN Qianjin |
| A41 | **Replay requires the source update policy**<br>[bbx/loop.py:29–48](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/loop.py#L29-L48)<br>[bbx/loop.py:177–186](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/loop.py#L177-L186)<br>[docs/04-ARCHITECTURE.md:51–56](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/04-ARCHITECTURE.md#L51-L56) | medium | G, I | Antigravity<br>24 Dec 18:16 | `disputed`<br>The preset replays exactly. A stationary MAP-only episode diverges with the default invalidation monitor. Document the replay modes and test the matching settings. | — | **PARTIAL**<br>Codex<br>AG finding | CHEN Qianjin |
| A44 | **Browser checks can stall at startup**<br>[tests/browser_r26.py:61–70](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_r26.py#L61-L70)<br>[tests/browser_a30.cjs:35–38](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_a30.cjs#L35-L38)<br>[tests/browser_r56.cjs:43–47](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_r56.cjs#L43-L47) | medium | G, O | Codex<br>24 Dec 18:23 | `disputed`<br>Two widths timed out on both A30 and R-56. Delaying attachment let the unchanged scripts finish. Wait for the target DOM, guard missing elements and close the socket on error. | — | **FAIL**<br>Codex | CHEN Qianjin |

### Low (4)

| ID | Finding and source | Severity | Owner | Found by · HKT | Status and change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A25 | **Unresolved R-39 history**<br>[progress/opencode.md:36](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/opencode.md#L36)<br>[docs/11-ROADMAP.md:12–13](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/11-ROADMAP.md#L12-L13) | low | I, O | Antigravity<br>Codex<br>22 Dec 19:43 | `disputed` · [`729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The roadmap is corrected. The logged 47df1f5 still cannot be resolved locally. Preserve the entry and request a durable object or reference. | codex-b<br>23 Dec 16:44 | **UNVERIFIED**<br>Codex<br>AG UNVERIFIED<br>I (ACK) | CHEN Qianjin |
| A35 | **Domain described as both open and settled**<br>[docs/08-OPEN-QUESTIONS.md:9](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/08-OPEN-QUESTIONS.md#L9)<br>[docs/00-BRIEF.md:140–141](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/00-BRIEF.md#L140-L141)<br>[docs/03-LADDER.md:40–42](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L40-L42) | low | I, leader | Antigravity<br>22 Dec 19:43 | `disputed` · [`f161113`](https://github.com/RioluMeltan/MTTWorldModel/commit/f1611134a0318a6a53fcd7e77db6898b982973e8)<br>Q2 identifies the implemented 2D board. The Brief, ladder and options page still call the decision open. Ask I to distinguish historical options from current scope. | codex-b<br>23 Dec 20:34 | **PARTIAL**<br>Codex<br>AG PARTIAL | CHEN Qianjin |
| A42 | **Ladder summary still calls finished work open**<br>[docs/03-LADDER.md:4](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L4)<br>[docs/03-LADDER.md:142–147](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L142-L147)<br>[progress/opencode.md:54](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/opencode.md#L54)<br>[progress/codex-a.md:80–81](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/codex-a.md#L80-L81) | low | I, leader | Antigravity<br>24 Dec 18:16 | `disputed`<br>R-52, R-64 and R-65 have completed rows and acknowledged handbacks. The summary still calls them open. Reconcile the queue wording without changing the acceptance record. | — | **FAIL**<br>Codex<br>AG finding | CHEN Qianjin |
| A43 | **The cost ladder omits the price basis**<br>[bbx/ui/index.html:266](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/index.html#L266)<br>[bbx/ui/index.html:284](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/index.html#L284)<br>[knowledge/SOURCES.md:18](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/knowledge/SOURCES.md#L18) | low | G, I | Antigravity<br>24 Dec 18:16 | `disputed`<br>The two views use the same prices. Only the optional slide identifies the mechanical figure as a pre-adjustment survey average. Carry that qualifier into the live view. | — | **PARTIAL**<br>Codex<br>AG finding | CHEN Qianjin |

### Verified fixes (26)

| ID | Finding and source | Severity | Owner | Found by · HKT | Status and change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A01 | **R-18 input scaling and train overlap**<br>[bbx/amortized.py:54–57](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/amortized.py#L54-L57)<br>[bbx/amortized.py:126–135](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/amortized.py#L126-L135)<br>[bbx/amortized.py:217–220](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/amortized.py#L217-L220) | high | O, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>Rebuilding the training mean gave zero maximum error. All 100 test indices were outside the training draws. See A28 for the distribution. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A03 | **What one extra launch can resolve**<br>[bbx/cli.py:161–174](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/cli.py#L161-L174)<br>[docs/00-BRIEF.md:35–40](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/00-BRIEF.md#L35-L40)<br>[tests/test_identify.py:17–23](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_identify.py#L17-L23) | high | O, I | Antigravity<br>22 Dec 19:43 | `fixed` · [`3222a0b`](https://github.com/RioluMeltan/MTTWorldModel/commit/3222a0b47163bee1506f1c7e4afee97b74fafcfe)<br>The six-world example now promises a narrower class. Its top launch gives groups of 4, 1 and 1. Only 26 of 140 ambiguous classes split completely. | codex-b<br>23 Dec 20:36 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A04 | **C4 recovery denominator**<br>[docs/00-BRIEF.md:123–125](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/00-BRIEF.md#L123-L125)<br>[docs/RESULTS.md:33–35](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L33-L35) | high | I, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`a405425`](https://github.com/RioluMeltan/MTTWorldModel/commit/a405425f44ad5f66be335cdc5e77e58f4e5a4a79)<br>The Brief gives all three counts next to the mean. Only the 347 recoveries among 495 detections contribute to 2.31412. | codex-b<br>23 Dec 20:44 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A06 | **Missing click and timing mismatch**<br>[docs/06-DEMO-90S.md:11–19](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/06-DEMO-90S.md#L11-L19)<br>[docs/06-DEMO-90S.md:28–35](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/06-DEMO-90S.md#L28-L35)<br>[bbx/ui/index.html:255](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/index.html#L255) | high | I, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`4d3ed4a`](https://github.com/RioluMeltan/MTTWorldModel/commit/4d3ed4a441385bfac139b4894224ccf423dfaedf)<br>Reveal and Compare baselines are both scripted. The two timing breakdowns now total 90 s each. Live rehearsal remains A13. | codex-b<br>23 Dec 20:32 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A28 | **Structured amortised holdout**<br>[docs/05-EVALUATION.md:65–70](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/05-EVALUATION.md#L65-L70)<br>[bbx/amortized.py:127–130](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/amortized.py#L127-L130) | high | O, G | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed` · [`ab0f506`](https://github.com/RioluMeltan/MTTWorldModel/commit/ab0f506d13c7dae187176a6144b37f3830406f73)<br>The protocol labels the shift. Friction slot 11 occurs in 0 of 1,188 training worlds, 110 of 132 holdout worlds and 87 of 100 tested. The claim is limited to this split. | codex-b<br>23 Dec 20:42 | **PASS**<br>Codex<br>AG PARTIAL | CHEN Qianjin |
| A29 | **A rounded zero could certify a reversible action**<br>[bbx/loop.py:144–148](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/loop.py#L144-L148)<br>[bbx/selectors.py:67–73](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/selectors.py#L67-L73)<br>[tests/test_voi.py:157–176](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_voi.py#L157-L176) | high | O, G, I | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed` · [`78072f1`](https://github.com/RioluMeltan/MTTWorldModel/commit/78072f138deb2e5a78e687b485403218b605e216)<br>The real-board action still changes from 2 to 11. The first posterior now correctly fails the stop check because both log weights are finite. | codex-b<br>23 Dec 19:56 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A08 | **C2 comparison scope**<br>[docs/00-BRIEF.md:34](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/00-BRIEF.md#L34)<br>[docs/RESULTS.md:13–19](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L13-L19)<br>[docs/RESULTS.md:75](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L75) | medium | I, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>The claim names the collapsing baseline. On the same EIG observations the MAP point forecast ties at the printed precision. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A09 | **Decision metric used a superseded rule**<br>[docs/RESULTS.md:51–59](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L51-L59)<br>[bbx/evals.py:153–156](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/evals.py#L153-L156)<br>[docs/00-BRIEF.md:54–58](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/00-BRIEF.md#L54-L58) | medium | O, G, I | Antigravity<br>22 Dec 19:43 | `fixed` · [`11718ac`](https://github.com/RioluMeltan/MTTWorldModel/commit/11718ac9346625b884daf9bbefaa96ce977541a9)<br>The default score is 9.00000. The structural check certifies no early stop in this run. No savings are claimed. A39 concerns a different prior. | codex-b<br>23 Dec 21:13 | **PASS**<br>Codex<br>AG PARTIAL | CHEN Qianjin |
| A10 | **Direction of the calibration example**<br>[docs/05-EVALUATION.md:52–54](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/05-EVALUATION.md#L52-L54)<br>[bbx/metrics.py:23–29](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/metrics.py#L23-L29) | medium | I, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`47312df`](https://github.com/RioluMeltan/MTTWorldModel/commit/47312dfda470b09e274f306ac2a05bc17a6e47aa)<br>The example now treats 0.5 confidence against a class hit of 1 as underconfidence by 0.5. The two quantities remain explicitly defined. | codex-b<br>23 Dec 20:28 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A11 | **Coverage target and units**<br>[docs/05-EVALUATION.md:50–52](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/05-EVALUATION.md#L50-L52)<br>[bbx/metrics.py:40–48](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/metrics.py#L40-L48)<br>[docs/RESULTS.md:25](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L25) | medium | I, G, O | Antigravity<br>22 Dec 19:43 | `fixed` · [`f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>Noiseless targets are scored per channel with intervals including sensor variance. The reported coverage is marginal. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A12 | **Generated metric names**<br>[docs/03-LADDER.md:86](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L86)<br>[docs/05-EVALUATION.md:54–56](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/05-EVALUATION.md#L54-L56)<br>[docs/00-BRIEF.md:121–123](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/00-BRIEF.md#L121-L123) | medium | I, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`4d3ed4a`](https://github.com/RioluMeltan/MTTWorldModel/commit/4d3ed4a441385bfac139b4894224ccf423dfaedf)<br>R-10 and C2 use both generated RMSE names. The change labels match all four report columns. | codex-b<br>23 Dec 20:32 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A15 | **Unresolved peg was visually solid**<br>[bbx/ui/index.html:156–158](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/index.html#L156-L158)<br>[tests/browser_r26.cjs:70–77](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_r26.cjs#L70-L77) | medium | G, O | Antigravity<br>22 Dec 19:43 | `fixed` · [`ab80369`](https://github.com/RioluMeltan/MTTWorldModel/commit/ab803698d4b4c46783b2cac08fd0b9d86ba99877)<br>Computed styles now give a dark stripe over mint and a dashed outline. All six reveal cycles passed the style assertion. | codex-b<br>23 Dec 20:30 | **PASS**<br>Codex<br>AG PARTIAL | CHEN Qianjin |
| A17 | **Inference ownership**<br>[bbx/contracts.py:388–390](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/contracts.py#L388-L390)<br>[.agents/skills/rung/SKILL.md:25](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/.agents/skills/rung/SKILL.md#L25) | medium | I | Antigravity<br>22 Dec 19:43 | `fixed` · [`d366379`](https://github.com/RioluMeltan/MTTWorldModel/commit/d366379c25ec96fd8c456a69a20479ff28cca08d)<br>Both the protocol and the sample R-05 stub credit O. The old append-only log heading is historical. | codex-b<br>23 Dec 20:33 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A18 | **Wiring and cut authority**<br>[docs/02-CONTRACTS.md:21](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/02-CONTRACTS.md#L21)<br>[docs/07-WORKFLOW.md:200–202](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/07-WORKFLOW.md#L200-L202)<br>[docs/09-WRAP-UP.md:39–40](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/09-WRAP-UP.md#L39-L40) | medium | I, leader | Antigravity<br>22 Dec 19:43 | `fixed` · [`f161113`](https://github.com/RioluMeltan/MTTWorldModel/commit/f1611134a0318a6a53fcd7e77db6898b982973e8)<br>The reviewed instructions assign loop and UI wiring to G, integration documents and merges to I, and cuts to the leader. | codex-b<br>23 Dec 20:34 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A19 | **README repeats a stale queue**<br>[README.md:88](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/README.md#L88)<br>[docs/03-LADDER.md:120–122](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L120-L122) | medium | I | Antigravity<br>22 Dec 19:43 | `fixed` · [`47312df`](https://github.com/RioluMeltan/MTTWorldModel/commit/47312dfda470b09e274f306ac2a05bc17a6e47aa)<br>The README directs readers to the ladder and has dropped the obsolete next-up list. See A42 for a separate inconsistency inside the ladder. | codex-b<br>23 Dec 20:28 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A20 | **Teaching values and simulator description**<br>[prompts/05-learn-packs.md:12–13](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/prompts/05-learn-packs.md#L12-L13)<br>[bbx/contracts.py:194–196](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/contracts.py#L194-L196)<br>[docs/10-DOMAIN-OPTIONS.md:28–29](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/10-DOMAIN-OPTIONS.md#L28-L29) | medium | I, B | Antigravity<br>22 Dec 19:43 | `fixed` · [`47312df`](https://github.com/RioluMeltan/MTTWorldModel/commit/47312dfda470b09e274f306ac2a05bc17a6e47aa)<br>The prompt uses 0.05, 0.05 and 0.03 and rounds the first gain to 3.57 bits. The grid description matches the nested loops in the simulator. | codex-b<br>23 Dec 20:28 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A21 | **Formula delimiters in tables**<br>[docs/03-LADDER.md:101–103](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L101-L103)<br>[knowledge/CONCEPTS.md:34](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/knowledge/CONCEPTS.md#L34)<br>[knowledge/GLOSSARY.md:15](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/knowledge/GLOSSARY.md#L15) | medium | I | Codex<br>22 Dec 20:05 | `fixed` · [`f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>The formulas stay in their cells. All 40 ladder rows render seven columns and retain their source statuses. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A31 | **Scope of the real-world slide**<br>[bbx/ui/index.html:266–268](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/index.html#L266-L268)<br>[knowledge/SOURCES.md:18](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/knowledge/SOURCES.md#L18)<br>[tests/browser_r27.cjs:57–67](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_r27.cjs#L57-L67) | medium | G, I | Antigravity<br>23 Dec 18:42 | `fixed` · [`2bdbc61`](https://github.com/RioluMeltan/MTTWorldModel/commit/2bdbc61d94ce7cc299022600caf6d49870c578a1)<br>The slide names the class, labels the synthetic result and gives the K11 locator and pre-adjustment basis. Both widths showed 3.74500. | codex-b<br>23 Dec 20:25 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A33 | **Duplicate oracle after circuit refresh**<br>[bbx/evals.py:340–353](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/evals.py#L340-L353)<br>[tests/test_metrics.py:167–174](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_metrics.py#L167-L174) | medium | G, B | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed` · [`fcc97bb`](https://github.com/RioluMeltan/MTTWorldModel/commit/fcc97bb163a73755fb6f3632028579046e0786bf)<br>Refreshing a one-world board file with the resistor section produced one circuit section and one oracle. | codex-b<br>23 Dec 20:50 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A36 | **Invisible changes in the detection denominator**<br>[docs/00-BRIEF.md:125](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/00-BRIEF.md#L125)<br>[docs/05-EVALUATION.md:15](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/05-EVALUATION.md#L15)<br>[bbx/evals.py:164–177](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/evals.py#L164-L177) | medium | G, B, I | Codex<br>23 Dec 18:51 | `fixed` · [`a405425`](https://github.com/RioluMeltan/MTTWorldModel/commit/a405425f44ad5f66be335cdc5e77e58f4e5a4a79)<br>Both documents disclose the 65 indistinguishable edits. The replay retains all 1,000 changes in the denominator. The separate check for prose counts is A34. | codex-b<br>23 Dec 20:44 | **PASS**<br>Codex<br>AG PARTIAL | CHEN Qianjin |
| A22 | **Provenance of the learned rows and SMC**<br>[docs/05-EVALUATION.md:58–63](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/05-EVALUATION.md#L58-L63)<br>[docs/RESULTS.md:23](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L23)<br>[docs/RESULTS.md:39–40](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L39-L40) | low | O, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The report identifies saved metrics and machine-specific timing. The guide explains sampling with replacement and full-family SMC with zero jitter. | codex-b<br>23 Dec 16:44 | **PASS**<br>Codex<br>AG PASS<br>I (ACK) | CHEN Qianjin |
| A23 | **Hidden layer widths**<br>[bbx/surrogate.py:75–78](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/surrogate.py#L75-L78)<br>[tests/test_surrogate.py:37](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_surrogate.py#L37) | low | O | Antigravity<br>22 Dec 19:43 | `fixed` · [`729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The property returns 128 and 64. Both sizes match the stored matrices and metadata. | codex-b<br>23 Dec 16:44 | **PASS**<br>Codex<br>AG PASS<br>I (ACK) | CHEN Qianjin |
| A24 | **Starter prompts and UI order**<br>[prompts/02-start-codex-b.md:18–24](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/prompts/02-start-codex-b.md#L18-L24)<br>[prompts/01-start-codex-a.md:26](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/prompts/01-start-codex-a.md#L26)<br>[prompts/opencode/README.md:46–48](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/prompts/opencode/README.md#L46-L48) | low | I, G, B | Antigravity<br>22 Dec 19:43 | `fixed` · [`729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The prompts agree on the 10 s grid limit, generated output exception and R-39 order. The obsolete surrogate option is absent. | codex-b<br>23 Dec 16:44 | **PASS**<br>Codex<br>AG PASS<br>I (ACK) | CHEN Qianjin |
| A26 | **Full grid and Node checks**<br>[tests/test_sim.py:128–138](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_sim.py#L128-L138)<br>[progress/codex-b.md:114](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/codex-b.md#L114)<br>[tests/test_ui.py:86–163](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_ui.py#L86-L163)<br>[tests/test_ui.py:242–299](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_ui.py#L242-L299) | low | G, B | Antigravity<br>22 Dec 19:43 | `fixed` · [`ab6fb17`](https://github.com/RioluMeltan/MTTWorldModel/commit/ab6fb17208bd62cfe0ac54f53b77446c4b2c989c)<br>The 100-world test remains. All 35,640 world–probe vectors matched scalar calls. Five Node-backed checks ran in the suite. | codex-b<br>23 Dec 11:28 | **PASS**<br>Codex<br>AG PASS<br>I (ACK) | CHEN Qianjin |
| A27 | **Three local citations**<br>[docs/00-BRIEF.md:132](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/00-BRIEF.md#L132)<br>[docs/00-BRIEF.md:138](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/00-BRIEF.md#L138)<br>[docs/06-DEMO-90S.md:19](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/06-DEMO-90S.md#L19) | low | A | Antigravity<br>Codex<br>22 Dec 19:43 | `fixed` · [`cccdfba`](https://github.com/RioluMeltan/MTTWorldModel/commit/cccdfba9fa9b9b51b35b995fecca0477882d9e48)<br>The hardware, MVP decision and generated-results references resolve to the intended tracked files. | KevinQianjin<br>22 Dec 20:05 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |
| A32 | **Header decoration leaked onto the slide**<br>[bbx/ui/index.html:105–106](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/index.html#L105-L106)<br>[tests/browser_r27.cjs:57–67](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_r27.cjs#L57-L67) | low | G | Antigravity<br>23 Dec 18:42 | `fixed` · [`2bdbc61`](https://github.com/RioluMeltan/MTTWorldModel/commit/2bdbc61d94ce7cc299022600caf6d49870c578a1)<br>The selector is scoped to the header. The browser retained the mark there and showed none before Decision. | codex-b<br>23 Dec 20:25 | **PASS**<br>Codex<br>AG PASS | CHEN Qianjin |

> **Owner codes** follow [AGENTS.md](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/AGENTS.md#L25-L34). **I** integrator · **O** OpenCode / inference ·
> **G** generalist / evaluation and UI · **B** physics · **A** independent auditor.
> The first seat coordinates the response. The leader and demo operator are project roles.
> A handback acknowledgement (**ACK**) records an owner’s receipt of work. Only a separate
> technical check can establish a fix.

### Unverified findings

| ID | Why evidence is insufficient | Evidence needed |
|---|---|---|
| A13 | The S2 override records a decision to proceed. Automated UI timings cannot establish spoken delivery. | Three consecutive seed-0 laptop runs, each within 90 s, with no manual fixes. |
| A25 | The logged `47df1f5` does not resolve in the fetched repository. | The original object or an explicit mapping from its author. |

### Review history

The signed 23 Dec review covered `fb67788`. CHEN Qianjin’s confirmation applies to that
edition. The incoming [owner summary](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/AUDIT.md#L5-L16) acknowledges that subsequent
fixes needed review. Comparison with the signed table found 23 changes from disputed to
fixed under the same review and final-reviewer cells. The earlier signature also remained.
The repository records codex-b as the author of the intervening report updates.
No inference about intent is needed.

- **Still partial among those 23** — A02, A05, A16, A30, A34 and A35. The four other
  previously open entries were A07, A13, A14 and A25.
- **First-pass reconciliation** — Antigravity reported 23 passes, 10 partials, one failure
  and two unverified entries across A01–A36. Direct checks support closing A09 and A15.
  A28 asked for a disclosure or a different split, and the disclosure is present. A36’s
  count was independently checked. A34 remains partial after additional negative tests.
- **New observations** — Antigravity’s six groups were split by cause, including the
  restricted-prior score, phone state, replay and regeneration. A30 retains the width
  issue. The startup timeouts are A44. The raw phone reading is addressed in Questions.
- **Provenance** — The signed baseline supplies the original finders and discovery
  bounds. A21 was first recorded on 22 Dec at 20:05. A35 was raised on 22 Dec and
  assigned its ID on 23 Dec. A37–A43 were known by 24 Dec 18:16. A44 was recorded
  during the browser checks. These times do not estimate when a defect was introduced.

[Trent Chen’s R-67 ACK](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/deepseek.md#L67) covers A22–A26 and explicitly retains the A25 dispute.
[O acknowledged R-52 and R-26](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/opencode.md#L54-L55). [G acknowledged R-27, R-56, R-60, R-64 and R-65](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/codex-a.md#L77-L81).
The latter entries apply to rungs, so they are kept separate from per-finding dispositions.
The [R-21 handback](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/codex-b.md#L76) is also recorded.

### Audit ownership

[Seat A’s file assignment](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/AGENTS.md#L31) and [the ownership contract](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/02-CONTRACTS.md#L16-L22)
reserve the report for the auditor. [The triage instructions](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/AUDIT-TRIAGE.md#L8-L10) direct owners
to write dispositions into it, while [the same document](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/AUDIT-TRIAGE.md#L48-L54) preserves
file ownership. For A37, keep evidence submissions in the owner’s handback or PR.
Seat A can then assess the change and publish a dated decision for human confirmation.

## Reproduction

The audit used **161 tracked files** exported from `9d2f344`. Each snapshot file matched
its Git object. Tests ran on a disposable copy with a locked offline environment,
Python 3.14.6 and NumPy 2.5.5 on Windows. Only the independent audit checkout holds
this working revision. The audited [generated file](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md) has SHA-256
`5c39d226a2a41ab82e35f1277a772c0f43bea94efdc077c77689b9cee95ef686`.

```sh
uv sync --locked --offline
uv run pytest -q
uv run bbx verify
uv run bbx report-check
uv run bbx reproduce
```

- **Suite** — 144 tests collected, quiet suite exit 0. Verification found 14 implemented
  modules, 27 public probes and zero stubs. The unmodified release report passed
  `report-check`.
- **Byte comparison** — **Exit 1** after 3,548.99 s on this Windows host. The first
  difference was at zero-based offset 22. Git supplied 8,934 bytes with LF endings.
  The temporary generator wrote 9,041 bytes with CRLF. Converting only those 107 line
  endings in memory produced **8,934 identical bytes** and the SHA-256 above.
  The data and text reproduced. The raw byte gate failed (A38).
- **Controls** — A native one-world report reproduced exactly. An LF-only copy failed
  at offset 22. A single changed character in the native file failed at offset 9.
  The [unit test](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_reproduce.py#L9-L32) substitutes the generator.
- **Commands** — In a disposable working directory the literal R-20 command wrote
  N=50. Checking it against the Brief exited 1, reporting 1,000 quoted and 50
  generated. The R-07 and R-21 commands exited 2 without changing the target.
  The [R-50 protocol](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L141) explicitly sets N, budget, seed and all models.

To rerun the release protocol independently, use a fresh scratch directory for the output.
The following audit commands assume a disposable project copy.

```sh
uv run bbx eval --n-worlds 1000 --budget 8 --seed 0 --all --out scratch/full.md
uv run bbx report-check --results scratch/full.md
uv run bbx demo --scenario mini --budget 6
uv run bbx demo --scenario ambig --budget 6
uv run bbx advise --scenario ambig
uv run bbx demo --scenario change --seed 0
uv run bbx demo --scenario control --seed 0
uv run bbx demo --scenario all --seed 0 --serve
```

### What the release check detects

The [checker](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/evals.py#L385-L436) rejected an edited C4 metric, a duplicate C4 label,
missing board or circuit forecast rows and an absent decision row. The suite also
checks matching protocol metadata. Refreshing the resistor section of a one-world
board report left a single oracle and a single resistor section.

For A34, each test below used a fresh disposable input. Changes to the release
file were given a consistent footer to test the content checks in isolation.

| Input varied one at a time | Observed exit | Remaining issue |
|---|---|---|
| Change 495 to 496, 347 to 346 or 65 to 66 in the Brief denominator note | 0 for each | The row parser skips these prose counts. |
| Remove the surrogate, ExactBelief or Amortised row | 0 for each | A heading can stand in for missing results. |
| Remove either oracle seed row or the resistor ambiguity line | 0 for each | A header alone does not establish completeness. |

## Brief evidence

The reference is [Brief §Evidence](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/00-BRIEF.md#L115-L125). With seed **0**, **1,000** distinct
worlds and budget **8**, the board table uses **1,000** paired bootstrap resamples
and central **95%** intervals. Using the project simulator and episode generator, I rebuilt
the board metrics and bootstrap intervals separately from the report writer. All **189**
values (9 rows × 7 metrics × mean and two endpoints) agreed within half a unit
of the fifth decimal place.

| Claim | Independent calculation and published values | Source |
|---|---|---|
| C1 · identification | EIG 3,745/1,000 = **3.74500** [3.68495, 3.80300]. Random 8,031/1,000 = **8.03100** [7.91600, 8.13405]. Solved@8 is 1.00000 vs 0.28300. Top-1 class hits are 1.00000 vs 0.54300. | [Board means](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L11-L15) |
| C2 · prediction | EIG vs collapsing MAP. Exit RMSE **0.00000** vs **0.26295** [0.25170, 0.27489]. Speed RMSE **0.00000** vs **0.30440** [0.29297, 0.31542]. Marginal coverage 1.00000 vs 0.64590. | [Forecasts](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L13-L19) |
| C3 · ambiguity | 502/1,000 = **0.50200** [0.47100, 0.53300]. Of 792 classes, 652 are singletons. The best added launch fully splits 26 of 140 ambiguous classes and partially splits 114. | [Rate](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L21) · [Advisor](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/identify.py#L157) |
| C4 · hidden change | Detected 495/1,000 = **0.49500**. Delay 632/495 = **1.27677**. Recovery 803/347 = **2.31412** after detection. One false alarm in 1,000 controls = **0.00100**. | [Change counts](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L29-L35) · [Recovery](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/loop.py#L206-L218) |

C1 counts a miss as B+1 and measures the true equivalence class. C2 uses 20 shared
unseen draws per world. The replays contained 5 to 15 distinct probes per world
(median 9), so every set involved repeats. I normalized exit position by board
width and speed by launch speed and checked each noiseless channel against its
90% interval. MAP-only coverage was 0.64590 by channel and 0.55660 for all three
channels together. For all 1,000 EIG histories the posterior mean and MAP point
forecast agreed within 0.000001 on the held-out probes.

C3 uses all 27 noiseless responses at tolerance 0.000001. The CLI’s six-world class
splits 4 + 1 + 1 with its top choice. Of the 502 ambiguous sampled worlds, 54 belong
to classes fully split by the top choice and 448 to classes only narrowed by it.

C4 pairs the first four launches with an unchanged control. There were 385, 86,
21 and 3 detections at delays 1, 2, 3 and 4 respectively. Delays 0, 1, 2 and 3
after detection accounted for 9, 54, 103 and 181 recoveries. The threshold is
0.9 posterior mass on the new class. **347 of 495 detections recovered** within budget.
Comparing the old and new responses across all probes leaves **65 of 1,000** edits
indistinguishable. They remain in the denominator. The recovery mean is conditional.

## Demo number check

The [timed script](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/06-DEMO-90S.md#L6-L23) uses the seed-0 **Demo layout**, with peg, wall and
friction at slots 1, 9 and 4. The loopback server returned HTTP 200 at
`127.0.0.1:8000`. The judge routes and the browser checks used the same four-launch
preset. A different judge layout may change every subsequent number.

| Beat | Recalculation |
|---|---|
| 0:00–0:18 · build and seal | 8 + 10 s. Three distinct features give 12 × 11 × 10 = **1,320** worlds. Three entries, angles and speeds give **27** probes. |
| 0:18–0:28 · first launch | 10 s. Entry 0, +30°, speed 4. Uniform prior entropy less the average noiseless-outcome posterior entropy gives **3.56673913644 bits**. Cost is one launch. |
| 0:28–0:42 · narrow | 14 s. Counting weights ≥ 0.0001 after each launch gives **1,320 → 21 → 5 → 3 → 2**. |
| 0:42–0:52 · predict | 10 s. First available probe (0, 0°, 3). Exit **2.000** [1.918, 2.082], speed **1.180** [1.097, 1.262], time **4.619** [4.569, 4.668]. The forecast preceded execution. Each actual equalled its predicted mean to displayed precision. |
| 0:52–1:02 · advise | 10 s. Worlds **193 and 1194** have maximum difference 0 on all 27 probes. Three added launches at entry 1, −45°, speeds 2, 3 and 4 each yield **1 bit** on this pair. |
| 1:02–1:15 · change | 13 s. Switch after 4, alarm at 5, recovery at 8. Counts **11 → 9 → 7 → 6**. Detection takes one probe, within the two-probe line. Recovery takes **8 − 5 = 3**. |
| 1:15–1:25 · reveal | 10 s. **8** loop probes (4 + 4), plus the separate manual prediction test. The reveal records **3/3** correct features and exit RMSE **0.000** (about 9.06 × 10⁻¹⁷) on **3** unseen probes. |
| 1:25–1:30 · compare | 5 s. The [five comparison rows](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/stage.py#L74-L85) from the 1,000-world run give 8.03100, 8.82200, 8.46400, 5.37600 and 3.74500. Rounding half up gives **8.03, 8.82, 8.46, 5.38, 3.75**. |

The [beat budgets](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/06-DEMO-90S.md#L25-L40) total 18 + 10 + 14 + 10 + 10 + 13 + 10 + 5 = **90 s**.
The optional R-27 slide follows the close. The separate CLI change case gives
4 → 6 → 8 with zero flags on its control. The scripted board and the CLI case
have different hidden worlds.

The [four required sentences, 10 s fallback rule and three-run checklist](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/06-DEMO-90S.md#L42-L66)
are rehearsal instructions. The [RTX 5070](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/08-OPEN-QUESTIONS.md#L11) designation and
17 Dec vocabulary date are context. Hardware, three consecutive spoken runs, the
non-reader check and a playable 90 s backup still require operator evidence.

### Browser evidence

Run the [browser runner](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_r26.py#L23-L30) from the project root with Node and Chrome.
The examples show the four-launch and reduced-motion paths.

```sh
uv run python tests/browser_r26.py --script browser_a30.cjs --budget 4 --width 375
uv run python tests/browser_r26.py --script browser_r26.cjs --width 375 --motion reduce
```

| Gate | Observation on this host |
|---|---|
| R-26 reveal | Three normal 1280 px cycles measured 82.10, 105.28 and 105.28 fps. Three 375 px reduced-motion cycles rendered one frame each. The peg assertion passed and there was no reported overflow. |
| R-27 and R-60 | Both 1280 and 375 px passed. Header mark, class label, back navigation and the shared $40.50, $371.81 and $1,490.00 price table matched the repository’s K11 entry. |
| A30 | The stock launcher timed out after 120 s at both requested widths. An isolated retry delayed Node attachment by 2 s. The same JS then passed in 1,275 and 1,305 ms at effective widths 1,254 and 526 px. |
| Additional 375 px check | A diagnostic wrapper fixed the viewport, guarded DOM readiness and checked steps 5 and 8. Advice, commit-before-run, switch, 3D reveal and the six-row table including the header completed in 1,403 ms. Width and scroll width were both 375. |
| R-56 phone | Both stock launches timed out. With attachment delayed by 3 s, the unchanged JS passed at 1280 and 375 px. No selected features appeared in the pre-reveal state. This was a loopback test. |

A diagnostic run encountered an exception at the first A30 readiness check. The waits
access a DOM element that may be absent during navigation. Error handlers set an exit
code while a socket may remain open. The retries isolate a timing dependency. They
do not establish a unique cause for every timeout or a live presentation time.

## Decision rule

[ADR-0009](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/adr/0009-action-invariant-decision-stop.md#L16-L29) chooses the launch with the highest
posterior expected exit speed. A timeout earns zero. Every class with mathematical
support must favor that action. A Gaussian update can change relative weights
without removing a finite-prior class. On the published full prior the classes favor launch indices
2, 5, 8, 11 and 14, so the certificate cannot fire. The independent replay returned **9** for all **1,000** episodes.
The mean **9.00000** is the unresolved score B + 1. Each episode spent eight launches.

| Check | Independent result |
|---|---|
| Rounded-zero regression | Use public worlds 0 and 120. Observe probe 19 from the first and probe 15 from the second. After the first update the displayed posterior is [1, 0], both log weights are finite, the action is 2 and the certificate is false. After the second update the action is 11. |
| Restricted support | On the same grid set initial log weights to [0, −∞]. With budget 8 the loop correctly records a prior stop and zero steps. The scorer recreates a uniform prior and returns the empty history length plus one, **1**. This leaves the full-prior result intact. |
| Ambiguity | With budget 6 the constructed pair spends zero probes and records a stop. With budget 0 the same CLI prints the pair banner but returns a false flag. This is a boundary case of the separate ambiguity test. |

## Additional evidence

- **Learned models** — Rebuilding training inputs reproduced the saved means exactly.
  On 100 held-out histories, exact top-1 and ECE were 0.16000 and 0.08409. The
  amortised pair was 0.00000 and 0.07084. The surrogate’s 100-world RMSE values
  were 0.97134, 0.34979 and 0.68097, above 0.10, 0.10 and 0.06. Both losing
  verdicts stand. The reported 7.0970× comes from stored timings. No model was retrained.
- **Oracle** — `uv run python -m bbx.family --oracle --seed 0` and the same command
  with seed 1 reproduced the [60-world, depth-three table](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L99-L106). Greedy vs
  optimal means were 2.366667 vs 2.216667 (6.7669%) and 2.200000 vs 2.183333
  (0.7634%). These are noiseless subset results.
- **Phone** — For the first preset launch the phone submits an uncorrupted vector
  near (10.722425, 4, 5.638788). The server adds noise before inference. The
  projector received about (10.727573, 3.950974, 5.614263) in revision 1.
  No selected layout crossed that interface before reveal. After one reading and
  reveal, state still offered entry 0, −30°, speed 3 (A40).
- **Replay** — Replaying just the four preset probe and observation pairs from the
  same public prior reproduced every posterior. For public world index 2, episode
  index 2, seed 0, budget 8, EIG and MAP collapse in the stationary evaluation,
  `replay_observations` with `map_only=True` differed by default. Adding
  `monitor_invalid=False` reproduced every row. The update policy matters.

## Rung checks

All **37** rows marked complete in the [audited ladder](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L63-L148) were inspected.
Each row identifies the artifact and the check performed. The original stage
decisions and the working queue are unchanged.

| Rung | Evidence inspected | Result or gap |
|---|---|---|
| R-00 | Lockfile, licence, contracts, boot tests, verifier | Present. Original counts describe boot. |
| R-01 | [Simulator tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_sim.py) | Straight, mirror, speed, deterministic replay, peg, friction and timeout cases passed. |
| R-02 | [Family tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_family.py) | Distinct layouts, seeded samples and normalization passed. |
| R-03 | [Belief tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_belief.py) | Hand calculation, channel mask and immutability passed. |
| R-04 | [Grid test](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_sim.py#L128-L138) and full comparison | All 35,640 scalar vectors agreed within 0.000000001. Local grid 2.16 s. The hardware-specific record is [B’s](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/codex-b.md#L114). |
| R-05 | [Selectors](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_selectors.py) | Separation, seeded choice, gain and zero-information checks passed. |
| R-06 | [Opaque inputs, trace and mini](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_loop.py#L15-L74) | Six launches. The first MAP class hit was at step 3. |
| R-07 | [Board table](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L9-L19) and repeat test | Present. **Command failed** with exit 2 (A16). The original laptop speed limit was not retested there. |
| R-08 | [Fixture](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/fixtures/trace_mini.json) and [replay tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_ui.py#L166-L197) | Five steps and 1,320 candidates. Server and replay checks passed. |
| R-09 | [Seal and reveal](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_ui.py#L328-L393) | No selected features in the public sealed state. |
| R-10 | [Forecast tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_counterfactual.py) and manual route | Commitment preceded execution. Three held-out scores exist. |
| R-11 | [Stop tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_loop.py#L75-L98) and CLI | Named pair stops. **Boundary gap** at zero budget (A02). |
| R-12 | [Added-launch test](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_identify.py#L147-L187) and real class | Constructed split and qualified real-family advice passed. |
| R-13 | [Change and control](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_loop.py#L99-L131) | CLI alarm two steps after change. MAP returned to the new class. No control alarm. |
| R-14 | [Reveal metadata](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/__init__.py#L49-L72) and browser | Truth, inferred board, scores and unresolved positions present. |
| R-15 | [Checklist](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/06-DEMO-90S.md#L59-L64) and reveal | **Spoken rehearsal unverified.** S2 remains a leader override (A13). |
| R-16 | [SMC tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_smc.py#L37-L82) and generated row | 2,000-world distance and over-20,000-candidate tests passed. |
| R-17 | [Surrogate](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L37-L44) and weights | Accuracy threshold missed. Losing verdict documented as required. |
| R-18 | [Amortised results](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L61-L71) and weights | Both models scored, split disclosed, losing verdict reproduced. |
| R-19 | [Unit costs and decision score](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L46-L59) | Rows and arithmetic present. Uniform costs imply no dollar claim. |
| R-20 | [Checker tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_metrics.py#L144-L209) and temporary generation | **Command failed to reproduce the Brief.** Default N=50, checker gaps A05 and A34. |
| R-21 | [Circuit tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_metrics.py#L19-L78) and [circuit section](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/RESULTS.md#L77-L97) | 12 networks, 9 classes. **Literal command exits 2**. Scratch output works (A16). |
| R-23 | [Challenge tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_ui.py#L24-L138) | Recorded challenge, ties, wrong classes and reveal passed. |
| R-24 | [Rationale test](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_ui.py#L140-L164) | The explanation follows the supplied numbers. |
| R-25 | [ADR-0008](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/adr/0008-parallel-probes.md) and [batch tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_loop.py#L132-L210) | Three pairs from six launches. Pair choices precede readings. |
| R-26 | [3D renderer](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/ui/box3d.js) and [browser gate](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_r26.cjs#L55-L83) | Animation passed locally. **Live test gaps** A30 and A44. Human timing remains open. |
| R-27 | [Anchor gate](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_r27.cjs#L51-L67) | Both widths passed. The class wording, result and K11 locator agree. |
| R-39 | [UI checklist](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/ui/INDEX.md#L18-L30) and 16 before/after PNGs | All four screens at both widths. **Non-reader acceptance missing** (A14). |
| R-45 | [Acceptance](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L122) and this report | CHEN Qianjin confirmed this edition on 24 Dec 2026 HKT. |
| R-46 | [Oracle](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/family.py#L194-L224) and both seeds | Means and gaps reproduced. |
| R-50 | [Recorded wall time](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/codex-b.md#L107-L109) and full protocol | C1–C4 checked. See R-64 for the file comparison. |
| R-52 | [Certificate tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_voi.py#L113-L176) | Constructed stop and reversible action checks passed. **Restricted support mis-scored** (A39). |
| R-56 | [Phone tests](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_ui.py#L198-L242) and [fallback](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/README.md#L73-L86) | No selected layout before reveal. **Stale state and startup failures** (A40, A44). No physical LAN trial. |
| R-60 | [Cost ladder gate](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/browser_r60.cjs#L45-L57) | Shared constants and analogue label passed at both widths. Qualifier gap A43. |
| R-64 | [Byte comparison](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/cli.py#L188-L222) and [instructions](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/README.md#L66-L71) | **Windows LF comparison failed** (A38). An edited byte was rejected. |
| R-65 | [Proof pack](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/04-ARCHITECTURE.md#L45-L56) and [replay](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/tests/test_loop.py#L45-L56) | Preset replay passed. **Policy needs clarification** (A41). |
| R-67 | [Handback](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/covers/R-67.md#L10-L17) and original 27 entries | All have dispositions. Ownership conflict remains A37. |

## References and ownership

Scanned 75 tracked Markdown files in the input snapshot. Checked relative links and
heading fragments, file-like references, command options in context, and all 68 distinct
rung IDs against the ladder, including its backlog and parking sections. Relative
link destinations resolve. The remaining exceptions are listed here for the owners.

| Kind | Locations and disposition |
|---|---|
| Incompatible commands | [Quick commands](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/AGENTS.md#L96), [eval skill](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/.agents/skills/eval-gate/SKILL.md#L11), [R-07](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L75), [R-21](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L106), [architecture](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/04-ARCHITECTURE.md#L72), [CLI example](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/bbx/cli.py#L5) and [roadmap](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/11-ROADMAP.md#L67) still direct partial runs at the default or published path. [The audit prompt](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/prompts/08-auditor.md#L30) uses 50 worlds for a scratch check. It cannot establish the published 1,000-world figures. See A05 and A16. |
| Missing deliverable | The team’s `demo-out/90s.mp4` and README playback link remain pending at R-38 (A07). Five learning PDFs and their Markdown drafts are tracked. Human teach-back remains outside this check. |
| Historical and illustrative paths | [The R-21 log](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/progress/codex-b.md#L77) cites an untracked local `demo-out/r21-return-acceptance.md`. [The cover example](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/07-WORKFLOW.md#L160) uses `covers/R-14.md`. [ADR-0002](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/adr/0002-single-repo-contract-first.md#L29) rejects a proposed `STATUS.md`. The R-64 scratch files are temporary. None serves as current release evidence. |
| Flags | [Recording guidance](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/06-DEMO-90S.md#L55-L56) explicitly says `--record` is unavailable. [R-36](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/03-LADDER.md#L128) proposes `--profile`. Neither is a supported current demo option. `--oracle` belongs to the family module. |
| Status and old references | The domain page still says [open](https://github.com/RioluMeltan/MTTWorldModel/blob/9d2f34416f197d63d10408d81f560da0d2579638/docs/10-DOMAIN-OPTIONS.md#L3) (A35). The ladder summary is A42. The R-39 object remains unresolved (A25). |

## Questions

1. **Leader and I** — Will owner replies go to handbacks or PRs so that A alone
   changes the reviewed dispositions and the auditor approves each new edition?
2. **G and I** — What line-ending policy should the release use across Windows and
   Linux, and which C4 counts and data rows must be enforced by the release checker?
3. **O and G** — Should the decision scorer accept restricted priors, and should zero
   budget inspect the prior or be rejected for the ambiguity demo?
4. **G and I** — Does the phone boundary permit raw outcomes at the judge server
   before sensor noise is added? The phone sends a raw outcome and the projector
   sees a noisy observation. Clarify the boundary and the replay flags for each mode.
5. **Leader and demo operator** — Where will the three spoken runs, unassisted
   builder trial and offline backup playback be documented? Who can supply the
   historical R-39 object?

## Sign-off

Signed by **CHEN Qianjin** ([@KevinQianjin](https://github.com/KevinQianjin)) · Auditor · 2026-12-24 HKT

I confirm the 44 findings, their recorded statuses and the checks of 37 completed rungs
for the audited program at `9d2f344`. I continue to recommend deferring release approval.

> [!IMPORTANT]
> **Only CHEN Qianjin may edit `docs/AUDIT.md`.** Please submit corrections and supporting
> evidence in a pull request comment or in the responsible seat’s handback.
>
> **Scope of my signature.** I take responsibility only for the exact version of this
> report that I personally commit. My signature does not cover subsequent edits, even
> if my name and this sign-off remain in the file. Each revised version requires my
> separate review and signature.

### How we checked the report

```mermaid
flowchart LR
    S["Freeze program<br/>snapshot 9d2f344<br/>Use signed report<br/>910bf91 as the baseline"]
    S --> C["Codex · Primary audit<br/>Run tests and the demo,<br/>recompute metrics<br/>and check completed rungs"]
    S --> A["Antigravity · First review<br/>Independently inspect<br/>the frozen sources<br/>and proposed fixes"]
    C --> M["Codex · Reconcile<br/>both reviews<br/>Check disputed claims<br/>and integrate<br/>the findings"]
    A --> M
    M --> R["Antigravity · Second review<br/>Cross-check the integrated<br/>report against the evidence"]
    R --> V["Codex · Verify the four<br/>citation corrections<br/>and recheck all<br/>report links"]
    V --> H(["CHEN Qianjin · Final review<br/>Confirm the findings<br/>and sign the report"])
```
