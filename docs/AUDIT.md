# BLACK BOX · R-45 independent audit

**26 Dec 2026 HKT · Seat A · Confirmed by CHEN Qianjin**

[Audited program `8e56c00`](https://github.com/RioluMeltan/MTTWorldModel/commit/8e56c00d518d67d9809615e612ca6cc23fb6874d) · [Signed baseline `f265013`](https://github.com/RioluMeltan/MTTWorldModel/blob/f2650138a5f27edafbf0ad3b249bf8c09dabcdce/docs/AUDIT.md) · [Owner evidence](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/covers/R-67-followup.md) · [Questions](#questions) · [Sign-off](#sign-off)

**Recommendation — defer release approval.** The four Brief claims and the scripted demo
numbers reproduced. The published decision rule shows no early savings. Before freeze,
close the release-check gaps, obtain the missing operator evidence and complete R-38.

| Scope | Independent assessment |
|---|---|
| 24 Dec baseline | All 44 revisited. The 26 verified fixes held. Four items still need external evidence or a decision on the record (A07, A13, A14, A25). |
| 14 proposed repairs | **9 passed** — A02, A30, A35, A37, A39, A40, A41, A42, A43. **5 partial** — A05, A16, A34, A38, A44. |
| 5 new findings | A45–A49 · 2 medium, 3 low. The decision issue affects an optional MAP-only configuration. |
| All 49 | **35 fixed** · **13 disputed** · **1 accepted-risk**. The 14 open items comprise 2 high, 8 medium and 4 low. |
| Coverage | [Reproduction](#reproduction) · [Brief](#brief-evidence) · [Demo](#demo-number-check) · [Decision rule](#decision-rule) · [37 completed rungs](#rung-checks) |

## Findings

[High](#high-2) · [Medium](#medium-8) · [Low](#low-4) · [Verified fixes](#verified-fixes-35) · [Unverified findings](#unverified-findings)

Sources point to the audited revision. **PASS** closes the named issue. **PARTIAL**
identifies a remaining gap. **FAIL** records a reproduced failure or contradiction.
**UNVERIFIED** means the required evidence is unavailable. A13 retains the leader’s
exception for S2 only. **CHEN Qianjin** reviewed all 49 findings and confirmed
the status recorded for each one. Open findings still require follow-up.

Codex verified the dispositions. **AG** denotes Antigravity’s independent source review.
**Agrees** supports closure, **source** identifies a repair that still needed execution,
**gap** identifies a remaining issue, **pending** needs external evidence and **finding**
credits an observation raised in that review. Rows without an AG label carry only the
current Codex assessment. The second review checks the integrated report.

All dates and times in this report use **Hong Kong time (UTC+8), December 2026**.
Discovery times are upper bounds to the minute. Changed by records the Git author and
commit time of the relevant repair or evidence. A dash means no repair was identified.
Links on open rows document progress. They do not certify closure.

### High (2)

| ID | Finding and source | Severity | Owner | Found by · HKT | Status and change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A07 | **Offline backup still pending**<br>[README.md:20–22](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/README.md#L20-L22)<br>[docs/06-DEMO-90S.md:52–57](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L52-L57)<br>[docs/09-WRAP-UP.md:48–52](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/09-WRAP-UP.md#L48-L52) | high | G, I, demo operator | Antigravity<br>22 Dec 19:43 | `disputed` · [`a265f7c`](https://github.com/RioluMeltan/MTTWorldModel/commit/a265f7c6e6cf66cf1f185f83d00a6d364c981037)<br>The team owns recording at R-38. The README still lists the video as pending. Supply a working link and confirm offline playback within 90 s. | Trent Chen<br>22 Dec 21:17 | **PARTIAL**<br>Codex<br>AG pending | CHEN Qianjin |
| A38 | **Cross-platform report bytes**<br>[.gitattributes:1–2](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/.gitattributes#L1-L2)<br>[bbx/evals.py:354–358](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/evals.py#L354-L358)<br>[docs/ci/README.md:3–10](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/ci/README.md#L3-L10)<br>[docs/ci/README.md:24–28](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/ci/README.md#L24-L28) | high | G, I | Antigravity<br>Codex<br>24 Dec 18:16 | `disputed` · [`a6170c0`](https://github.com/RioluMeltan/MTTWorldModel/commit/a6170c0d31ef0d2640e75412b5a6d4e88455c162)<br>Full Windows regeneration matched the LF export. Only the pre-existing local checkout retained 107 CRLF endings. Linux remains unverified. The workflow is a draft. | codex-b<br>24 Dec 23:34 | **PARTIAL**<br>Codex<br>AG gap | CHEN Qianjin |

### Medium (8)

| ID | Finding and source | Severity | Owner | Found by · HKT | Status and change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A05 | **Release instructions and output guard**<br>[docs/00-BRIEF.md:127–128](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L127-L128)<br>[bbx/cli.py:143–149](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/cli.py#L143-L149)<br>[bbx/evals.py:333–335](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/evals.py#L333-L335) | medium | I, G | Antigravity<br>22 Dec 19:43 | `disputed` · [`f959dd7`](https://github.com/RioluMeltan/MTTWorldModel/commit/f959dd7b431e41b78deb3b91e1ccd83ad52ff800)<br>R-20, R-50 and the CLI default now agree on 1,000. The Brief’s bare command exits 2. A one-world `--all` run still replaced the release file in a disposable copy. Align the Brief and guard non-release settings. | codex-b<br>25 Dec 16:51 | **PARTIAL**<br>Codex<br>AG gap | CHEN Qianjin |
| A13 | **S2 rehearsal exception**<br>[docs/03-LADDER.md:4](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L4)<br>[progress/codex-a.md:45](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/progress/codex-a.md#L45)<br>[docs/06-DEMO-90S.md:59–64](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L59-L64) | medium | G, leader | Antigravity<br>22 Dec 19:43 | `accepted-risk`<br>The leader allowed progression past S2. The exception remains limited to that decision. Supply three consecutive spoken runs on the demo laptop. | — | **UNVERIFIED**<br>Codex<br>AG pending | CHEN Qianjin |
| A14 | **R-39 checklist remains open**<br>[docs/03-LADDER.md:107](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L107)<br>[docs/ui/INDEX.md:25–30](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/ui/INDEX.md#L25-L30) | medium | O, demo operator | Antigravity<br>22 Dec 19:43 | `disputed` · [`f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>The index records timing and all 16 comparison images exist. The non-reader trial remains unchecked. Reconcile the index with the PR evidence required by the ladder. | Trent Chen<br>23 Dec 11:54 | **FAIL**<br>Codex<br>AG gap | CHEN Qianjin |
| A16 | **Quick examples mix two sample sizes**<br>[docs/05-EVALUATION.md:99–101](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/05-EVALUATION.md#L99-L101)<br>[README.md:65](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/README.md#L65)<br>[bbx/evals.py:340–351](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/evals.py#L340-L351) | medium | I, G | Antigravity<br>Codex<br>22 Dec 19:43 | `disputed` · [`f959dd7`](https://github.com/RioluMeltan/MTTWorldModel/commit/f959dd7b431e41b78deb3b91e1ccd83ad52ff800)<br>R-07 and R-21 passed with separate paths. Reusing the guide’s scratch path left a 50-world board beside 1,000 circuit episodes. Use separate names and explicit counts. `$TMP` was unset in this PowerShell session. | codex-b<br>25 Dec 16:51 | **PARTIAL**<br>Codex<br>AG gap | CHEN Qianjin |
| A34 | **Release check misses counts and incomplete rows**<br>[docs/00-BRIEF.md:125–128](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L125-L128)<br>[bbx/evals.py:397–412](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/evals.py#L397-L412)<br>[bbx/evals.py:454–463](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/evals.py#L454-L463) | medium | G, I | Codex<br>Antigravity<br>23 Dec 18:42 | `disputed` · [`a70b714`](https://github.com/RioluMeltan/MTTWorldModel/commit/a70b71418ab620f36b8d82a5ab372d4d2dcd167e)<br>Model records and several counts are now enforced. Altering 65 to 66 or dropping the resistor ambiguity rate still passes. The generated counts omit the 65. See the negative tests below. | codex-b<br>25 Dec 16:20 | **PARTIAL**<br>Codex<br>AG gap | CHEN Qianjin |
| A44 | **Browser checks can stall during startup**<br>[tests/browser_r26.py:61–70](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r26.py#L61-L70)<br>[tests/browser_r60.cjs:40–42](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r60.cjs#L40-L42)<br>[tests/browser_r60.cjs:65–67](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r60.cjs#L65-L67) | medium | G, O | Codex<br>24 Dec 18:23 | `disputed` · [`ba29df3`](https://github.com/RioluMeltan/MTTWorldModel/commit/ba29df373fc97d2b7584db2d629a9e5ef7283c03)<br>A30 and R-56 now pass without a delay. R-60 timed out at both widths. A 375 px retry captured the exception at line 40. Guard readiness and close the socket on failure. | codex-b<br>25 Dec 16:41 | **PARTIAL**<br>Codex<br>AG gap | CHEN Qianjin |
| A45 | **MAP collapse can certify a reversible decision**<br>[bbx/loop.py:150–154](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/loop.py#L150-L154)<br>[bbx/loop.py:191–200](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/loop.py#L191-L200)<br>[docs/05-EVALUATION.md:39](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/05-EVALUATION.md#L39) | medium | G, O | Codex<br>26 Dec 19:29 | `disputed`<br>For boards 0 and 120, probe 12 gives identical noiseless predictions and the same seeded observation. MAP collapse drops one possible world and the stop rule certifies step 1. Preserve exact support or reject this combination. The published run uses a different setting. | — | **FAIL**<br>Codex | CHEN Qianjin |
| A46 | **Submission draft omits open verification limits**<br>[docs/SUBMISSION.md:21–35](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/SUBMISSION.md#L21-L35)<br>[docs/SUBMISSION.md:45–47](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/SUBMISSION.md#L45-L47)<br>[docs/09-WRAP-UP.md:45–47](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/09-WRAP-UP.md#L45-L47) | medium | I | Antigravity<br>26 Dec 19:29 | `disputed`<br>The draft links the report, explains the C1–C4 limits and lists several open R-38 tasks. It omits the S2 exception, unassisted trial and pending Linux check. Clarify these limits and the table requirement before freeze. | — | **PARTIAL**<br>Codex<br>AG finding | CHEN Qianjin |

### Low (4)

| ID | Finding and source | Severity | Owner | Found by · HKT | Status and change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A25 | **Unresolved R-39 history**<br>[progress/opencode.md:36](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/progress/opencode.md#L36)<br>[docs/11-ROADMAP.md:12–13](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/11-ROADMAP.md#L12-L13) | low | I, O | Antigravity<br>Codex<br>22 Dec 19:43 | `disputed` · [`729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The roadmap is corrected. Git cannot resolve `47df1f5` and GitHub returned 422 for that prefix. Preserve the original entry and request a mapping from its author. | codex-b<br>23 Dec 16:44 | **UNVERIFIED**<br>Codex<br>AG pending<br>I (ACK) | CHEN Qianjin |
| A47 | **Short change demos exit with a traceback**<br>[bbx/cli.py:80–83](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/cli.py#L80-L83)<br>[bbx/cli.py:110–123](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/cli.py#L110-L123)<br>[bbx/loop.py:104–105](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/loop.py#L104-L105) | low | G | Codex<br>26 Dec 19:28 | `disputed`<br>`bbx demo --scenario change --budget 4` passes CLI validation, then exits 1 with an uncaught ValueError. Require at least five launches for this scenario and explain the limit. The default budget works. | — | **FAIL**<br>Codex | CHEN Qianjin |
| A48 | **Learning packs use UI before defining it**<br>[docs/learn/G-surface.md:35](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/learn/G-surface.md#L35)<br>[docs/learn/common.md:85](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/learn/common.md#L85)<br>[docs/09-WRAP-UP.md:61–63](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/09-WRAP-UP.md#L61-L63) | low | G, I | Antigravity<br>26 Dec 19:29 | `disputed`<br>Both pack drafts use UI without first expanding it to “user interface”. Spell it out at first use and refresh the matching PDFs before teach-back. | — | **FAIL**<br>Codex<br>AG finding | CHEN Qianjin |
| A49 | **Brief preview and timed script disagree**<br>[docs/00-BRIEF.md:35](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L35)<br>[docs/00-BRIEF.md:45](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L45)<br>[docs/00-BRIEF.md:87–89](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L87-L89)<br>[docs/06-DEMO-90S.md:16](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L16)<br>[docs/06-DEMO-90S.md:26–35](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L26-L35) | low | I, G | Codex<br>26 Dec 19:36 | `disputed`<br>The preview says five beats, lists six and asks for a sensor. The script budgets eight beats and offers extra launches. Align the outline and terminology. The tested advice in A03 still holds. | — | **FAIL**<br>Codex | CHEN Qianjin |

### Verified fixes (35)

| ID | Finding and source | Severity | Owner | Found by · HKT | Status and change | Changed by · HKT | Review | Final reviewer |
|---|---|---|---|---|---|---|---|---|
| A01 | **R-18 input scaling and train overlap**<br>[bbx/amortized.py:54–57](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/amortized.py#L54-L57)<br>[bbx/amortized.py:126–135](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/amortized.py#L126-L135)<br>[bbx/amortized.py:217–220](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/amortized.py#L217-L220) | high | O, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>Rebuilding the training mean gave zero maximum error. All 100 test indices were outside the training draws. See A28 for the distribution. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex | CHEN Qianjin |
| A02 | **Ambiguity stop at the budget boundary**<br>[bbx/loop.py:140–156](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/loop.py#L140-L156)<br>[tests/test_loop.py:89–114](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_loop.py#L89-L114) | high | G, O, I | Antigravity<br>22 Dec 19:43 | `fixed` · [`a49d315`](https://github.com/RioluMeltan/MTTWorldModel/commit/a49d315fdea528b2342602c7c3cbc5f202c91f9e)<br>The loop now checks the prior and the last boundary. Both budgets 0 and 6 stopped on 193/1194 with zero launches. The distinguishable control did not claim ambiguity. | codex-b<br>25 Dec 16:20 | **PASS**<br>Codex<br>AG source | CHEN Qianjin |
| A03 | **What one extra launch can resolve**<br>[bbx/cli.py:162–175](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/cli.py#L162-L175)<br>[docs/00-BRIEF.md:35–40](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L35-L40)<br>[tests/test_identify.py:17–23](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_identify.py#L17-L23) | high | O, I | Antigravity<br>22 Dec 19:43 | `fixed` · [`3222a0b`](https://github.com/RioluMeltan/MTTWorldModel/commit/3222a0b47163bee1506f1c7e4afee97b74fafcfe)<br>The six-world example now promises a narrower class. Its top launch gives groups of 4, 1 and 1. Only 26 of 140 ambiguous classes split completely. | codex-b<br>23 Dec 20:36 | **PASS**<br>Codex<br>AG agrees | CHEN Qianjin |
| A04 | **C4 recovery denominator**<br>[docs/00-BRIEF.md:123–125](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L123-L125)<br>[docs/RESULTS.md:33–35](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L33-L35) | high | I, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`a405425`](https://github.com/RioluMeltan/MTTWorldModel/commit/a405425f44ad5f66be335cdc5e77e58f4e5a4a79)<br>The Brief gives all three counts next to the mean. Only the 347 recoveries among 495 detections contribute to 2.31412. | codex-b<br>23 Dec 20:44 | **PASS**<br>Codex | CHEN Qianjin |
| A06 | **Missing click and timing mismatch**<br>[docs/06-DEMO-90S.md:11–19](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L11-L19)<br>[docs/06-DEMO-90S.md:28–35](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L28-L35)<br>[bbx/ui/index.html:255](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/index.html#L255) | high | I, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`4d3ed4a`](https://github.com/RioluMeltan/MTTWorldModel/commit/4d3ed4a441385bfac139b4894224ccf423dfaedf)<br>Reveal and Compare baselines are both scripted. The two timing breakdowns now total 90 s each. Live rehearsal remains A13. | codex-b<br>23 Dec 20:32 | **PASS**<br>Codex | CHEN Qianjin |
| A28 | **Structured amortised holdout**<br>[docs/05-EVALUATION.md:65–70](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/05-EVALUATION.md#L65-L70)<br>[bbx/amortized.py:127–130](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/amortized.py#L127-L130) | high | O, G | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed` · [`ab0f506`](https://github.com/RioluMeltan/MTTWorldModel/commit/ab0f506d13c7dae187176a6144b37f3830406f73)<br>The protocol labels the shift. Friction slot 11 occurs in 0 of 1,188 training worlds, 110 of 132 holdout worlds and 87 of 100 tested. The claim is limited to this split. | codex-b<br>23 Dec 20:42 | **PASS**<br>Codex | CHEN Qianjin |
| A29 | **A rounded zero could certify a reversible action**<br>[bbx/loop.py:150–156](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/loop.py#L150-L156)<br>[bbx/selectors.py:67–73](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/selectors.py#L67-L73)<br>[tests/test_voi.py:157–176](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_voi.py#L157-L176) | high | O, G, I | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed` · [`78072f1`](https://github.com/RioluMeltan/MTTWorldModel/commit/78072f138deb2e5a78e687b485403218b605e216)<br>The real-board action still changes from 2 to 11. The first posterior now correctly fails the stop check because both log weights are finite. | codex-b<br>23 Dec 19:56 | **PASS**<br>Codex | CHEN Qianjin |
| A37 | **Independence of signed findings**<br>[AGENTS.md:31](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/AGENTS.md#L31)<br>[docs/AUDIT-TRIAGE.md:13–17](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/AUDIT-TRIAGE.md#L13-L17)<br>[covers/R-67-followup.md:3–6](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/covers/R-67-followup.md#L3-L6) | high | I, A, leader | Codex<br>Antigravity<br>24 Dec 18:16 | `fixed` · [`d387c51`](https://github.com/RioluMeltan/MTTWorldModel/commit/d387c514249d5cef8085e864a0ba11de8eb87e8f)<br>Owner evidence is separate. Both incoming audit files match the 24 Dec signed revision. The auditor controls dispositions. Written ownership does not establish repository access controls. | codex-b<br>24 Dec 23:34 | **PASS**<br>Codex<br>AG agrees | CHEN Qianjin |
| A08 | **C2 comparison scope**<br>[docs/00-BRIEF.md:34](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L34)<br>[docs/RESULTS.md:13–19](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L13-L19)<br>[docs/RESULTS.md:75](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L75) | medium | I, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>The claim names the collapsing baseline. On the same EIG observations the MAP point forecast ties at the printed precision. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex<br>AG agrees | CHEN Qianjin |
| A09 | **Decision metric used a superseded rule**<br>[docs/RESULTS.md:51–59](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L51-L59)<br>[bbx/evals.py:153–156](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/evals.py#L153-L156)<br>[docs/00-BRIEF.md:54–58](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L54-L58) | medium | O, G, I | Antigravity<br>22 Dec 19:43 | `fixed` · [`11718ac`](https://github.com/RioluMeltan/MTTWorldModel/commit/11718ac9346625b884daf9bbefaa96ce977541a9)<br>The default score is 9.00000. The structural check certifies no early stop in this run. No savings are claimed. A39 concerns a different prior. | codex-b<br>23 Dec 21:13 | **PASS**<br>Codex | CHEN Qianjin |
| A10 | **Direction of the calibration example**<br>[docs/05-EVALUATION.md:52–54](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/05-EVALUATION.md#L52-L54)<br>[bbx/metrics.py:23–29](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/metrics.py#L23-L29) | medium | I, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`47312df`](https://github.com/RioluMeltan/MTTWorldModel/commit/47312dfda470b09e274f306ac2a05bc17a6e47aa)<br>The example now treats 0.5 confidence against a class hit of 1 as underconfidence by 0.5. The two quantities remain explicitly defined. | codex-b<br>23 Dec 20:28 | **PASS**<br>Codex | CHEN Qianjin |
| A11 | **Coverage target and units**<br>[docs/05-EVALUATION.md:50–52](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/05-EVALUATION.md#L50-L52)<br>[bbx/metrics.py:40–48](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/metrics.py#L40-L48)<br>[docs/RESULTS.md:25](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L25) | medium | I, G, O | Antigravity<br>22 Dec 19:43 | `fixed` · [`f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>Noiseless targets are scored per channel with intervals including sensor variance. The reported coverage is marginal. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex | CHEN Qianjin |
| A12 | **Generated metric names**<br>[docs/03-LADDER.md:86](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L86)<br>[docs/05-EVALUATION.md:54–56](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/05-EVALUATION.md#L54-L56)<br>[docs/00-BRIEF.md:121–123](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L121-L123) | medium | I, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`4d3ed4a`](https://github.com/RioluMeltan/MTTWorldModel/commit/4d3ed4a441385bfac139b4894224ccf423dfaedf)<br>R-10 and C2 use both generated RMSE names. The change labels match all four report columns. | codex-b<br>23 Dec 20:32 | **PASS**<br>Codex | CHEN Qianjin |
| A15 | **Unresolved peg was visually solid**<br>[bbx/ui/index.html:156–158](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/index.html#L156-L158)<br>[tests/browser_r26.cjs:70–77](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r26.cjs#L70-L77) | medium | G, O | Antigravity<br>22 Dec 19:43 | `fixed` · [`ab80369`](https://github.com/RioluMeltan/MTTWorldModel/commit/ab803698d4b4c46783b2cac08fd0b9d86ba99877)<br>The striped fill and dashed outline distinguish unresolved cells. All six reveal cycles passed the browser styling check. | codex-b<br>23 Dec 20:30 | **PASS**<br>Codex | CHEN Qianjin |
| A17 | **Inference ownership**<br>[bbx/contracts.py:388–390](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/contracts.py#L388-L390)<br>[.agents/skills/rung/SKILL.md:25](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/.agents/skills/rung/SKILL.md#L25) | medium | I | Antigravity<br>22 Dec 19:43 | `fixed` · [`d366379`](https://github.com/RioluMeltan/MTTWorldModel/commit/d366379c25ec96fd8c456a69a20479ff28cca08d)<br>Both the protocol and the sample R-05 stub credit O. The old append-only log heading is historical. | codex-b<br>23 Dec 20:33 | **PASS**<br>Codex | CHEN Qianjin |
| A18 | **Wiring and cut authority**<br>[docs/02-CONTRACTS.md:21](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/02-CONTRACTS.md#L21)<br>[docs/07-WORKFLOW.md:200–202](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/07-WORKFLOW.md#L200-L202)<br>[docs/09-WRAP-UP.md:39–40](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/09-WRAP-UP.md#L39-L40) | medium | I, leader | Antigravity<br>22 Dec 19:43 | `fixed` · [`f161113`](https://github.com/RioluMeltan/MTTWorldModel/commit/f1611134a0318a6a53fcd7e77db6898b982973e8)<br>The reviewed instructions assign loop and UI wiring to G, integration documents and merges to I, and cuts to the leader. | codex-b<br>23 Dec 20:34 | **PASS**<br>Codex | CHEN Qianjin |
| A19 | **README repeats a stale queue**<br>[README.md:90](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/README.md#L90)<br>[docs/03-LADDER.md:4](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L4) | medium | I | Antigravity<br>22 Dec 19:43 | `fixed` · [`47312df`](https://github.com/RioluMeltan/MTTWorldModel/commit/47312dfda470b09e274f306ac2a05bc17a6e47aa)<br>The README directs readers to the ladder. Its current queue is checked separately in A42. | codex-b<br>23 Dec 20:28 | **PASS**<br>Codex | CHEN Qianjin |
| A20 | **Teaching values and simulator description**<br>[prompts/05-learn-packs.md:12–13](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/prompts/05-learn-packs.md#L12-L13)<br>[bbx/contracts.py:194–196](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/contracts.py#L194-L196)<br>[docs/10-DOMAIN-OPTIONS.md:30–31](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/10-DOMAIN-OPTIONS.md#L30-L31) | medium | I, B | Antigravity<br>22 Dec 19:43 | `fixed` · [`47312df`](https://github.com/RioluMeltan/MTTWorldModel/commit/47312dfda470b09e274f306ac2a05bc17a6e47aa)<br>The prompt uses 0.05, 0.05 and 0.03 and rounds the first gain to 3.57 bits. The grid description matches the nested loops in the simulator. | codex-b<br>23 Dec 20:28 | **PASS**<br>Codex | CHEN Qianjin |
| A21 | **Formula delimiters in tables**<br>[docs/03-LADDER.md:101–103](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L101-L103)<br>[knowledge/CONCEPTS.md:34](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/knowledge/CONCEPTS.md#L34)<br>[knowledge/GLOSSARY.md:15](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/knowledge/GLOSSARY.md#L15) | medium | I | Codex<br>22 Dec 20:05 | `fixed` · [`f8c4a56`](https://github.com/RioluMeltan/MTTWorldModel/commit/f8c4a56008063db7e617fe534f2f4e0be7fa082d)<br>The formulas stay in their cells. All 40 ladder rows render seven columns and retain their source statuses. | Trent Chen<br>23 Dec 11:54 | **PASS**<br>Codex | CHEN Qianjin |
| A30 | **Four-launch demo coverage**<br>[tests/browser_a30.cjs:40–70](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_a30.cjs#L40-L70)<br>[tests/browser_r26.py:61–70](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r26.py#L61-L70) | medium | O, G | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed` · [`ba29df3`](https://github.com/RioluMeltan/MTTWorldModel/commit/ba29df373fc97d2b7584db2d629a9e5ef7283c03)<br>The stock check now enforces viewport width, prediction before observation, detection at 5 and recovery at 8. Both 375 and 1280 px passed. | codex-b<br>25 Dec 16:41 | **PASS**<br>Codex<br>AG source | CHEN Qianjin |
| A31 | **Scope of the real-world slide**<br>[bbx/ui/index.html:266–268](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/index.html#L266-L268)<br>[knowledge/SOURCES.md:18](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/knowledge/SOURCES.md#L18)<br>[tests/browser_r27.cjs:57–67](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r27.cjs#L57-L67) | medium | G, I | Antigravity<br>23 Dec 18:42 | `fixed` · [`2bdbc61`](https://github.com/RioluMeltan/MTTWorldModel/commit/2bdbc61d94ce7cc299022600caf6d49870c578a1)<br>The slide names the class, labels the synthetic result and gives the K11 locator and pre-adjustment basis. Both widths showed 3.74500. | codex-b<br>23 Dec 20:25 | **PASS**<br>Codex | CHEN Qianjin |
| A33 | **Duplicate oracle after circuit refresh**<br>[bbx/evals.py:340–353](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/evals.py#L340-L353)<br>[tests/test_metrics.py:179–186](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_metrics.py#L179-L186) | medium | G, B | Codex<br>Antigravity<br>23 Dec 18:42 | `fixed` · [`fcc97bb`](https://github.com/RioluMeltan/MTTWorldModel/commit/fcc97bb163a73755fb6f3632028579046e0786bf)<br>Refreshing a 50-world scratch report with 50 resistor episodes produced one circuit section and one oracle. | codex-b<br>23 Dec 20:50 | **PASS**<br>Codex | CHEN Qianjin |
| A36 | **Invisible changes in the detection denominator**<br>[docs/00-BRIEF.md:125](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L125)<br>[docs/05-EVALUATION.md:15](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/05-EVALUATION.md#L15)<br>[bbx/evals.py:164–177](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/evals.py#L164-L177) | medium | G, B, I | Codex<br>23 Dec 18:51 | `fixed` · [`a405425`](https://github.com/RioluMeltan/MTTWorldModel/commit/a405425f44ad5f66be335cdc5e77e58f4e5a4a79)<br>Both documents disclose the 65 indistinguishable edits. The replay retains all 1,000 changes in the denominator. The separate check for prose counts is A34. | codex-b<br>23 Dec 20:44 | **PASS**<br>Codex | CHEN Qianjin |
| A39 | **Decision score for a restricted prior**<br>[bbx/loop.py:237–240](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/loop.py#L237-L240)<br>[bbx/metrics.py:52–74](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/metrics.py#L52-L74)<br>[tests/test_voi.py:180–199](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_voi.py#L180-L199) | medium | G, O | Antigravity<br>24 Dec 18:16 | `fixed` · [`a49d315`](https://github.com/RioluMeltan/MTTWorldModel/commit/a49d315fdea528b2342602c7c3cbc5f202c91f9e)<br>The trace keeps the initial support. On boards 0 and 120 with only 0 possible, the loop and the scorer both return 0 after a JSON round trip. A45 tests a different use of the rule. | codex-b<br>25 Dec 16:20 | **PASS**<br>Codex<br>AG source | CHEN Qianjin |
| A40 | **Projector state after early reveal**<br>[bbx/ui/__init__.py:211–222](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/__init__.py#L211-L222)<br>[bbx/ui/projector.html:25–29](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/projector.html#L25-L29)<br>[tests/test_ui.py:226–252](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_ui.py#L226-L252) | medium | G | Antigravity<br>24 Dec 18:16 | `fixed` · [`b89e593`](https://github.com/RioluMeltan/MTTWorldModel/commit/b89e5932ab3aac25c2d5d56d34efb8c8a4d49c27)<br>Reveal clears the pending probe. Stale readings and replacement reveals are rejected. Both browser widths showed the terminal state and a new seal restarted the session. Physical LAN use remains untested. | codex-b<br>25 Dec 16:41 | **PASS**<br>Codex<br>AG source | CHEN Qianjin |
| A41 | **Replay requires the source update policy**<br>[bbx/loop.py:237](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/loop.py#L237)<br>[docs/04-ARCHITECTURE.md:58–64](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/04-ARCHITECTURE.md#L58-L64)<br>[tests/test_loop.py:57–68](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_loop.py#L57-L68) | medium | G, I | Antigravity<br>24 Dec 18:16 | `fixed` · [`feb25e3`](https://github.com/RioluMeltan/MTTWorldModel/commit/feb25e31e73f77deda95056f528b486a13aaa4f4)<br>The public trace records the update policy. With that policy the stationary MAP-only regression reproduces every posterior. The mismatched monitor still diverges, as expected. | codex-b<br>25 Dec 16:51 | **PASS**<br>Codex<br>AG source | CHEN Qianjin |
| A22 | **Provenance of the learned rows and SMC**<br>[docs/05-EVALUATION.md:58–63](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/05-EVALUATION.md#L58-L63)<br>[docs/RESULTS.md:23](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L23)<br>[docs/RESULTS.md:39–40](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L39-L40) | low | O, G | Antigravity<br>22 Dec 19:43 | `fixed` · [`729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The report identifies saved metrics and machine-specific timing. The guide explains sampling with replacement and full-family SMC with zero jitter. | codex-b<br>23 Dec 16:44 | **PASS**<br>Codex<br>I (ACK) | CHEN Qianjin |
| A23 | **Hidden layer widths**<br>[bbx/surrogate.py:75–78](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/surrogate.py#L75-L78)<br>[tests/test_surrogate.py:37](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_surrogate.py#L37) | low | O | Antigravity<br>22 Dec 19:43 | `fixed` · [`729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The property returns 128 and 64. Both sizes match the stored matrices and metadata. | codex-b<br>23 Dec 16:44 | **PASS**<br>Codex<br>I (ACK) | CHEN Qianjin |
| A24 | **Starter prompts and UI order**<br>[prompts/02-start-codex-b.md:18–24](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/prompts/02-start-codex-b.md#L18-L24)<br>[prompts/01-start-codex-a.md:26](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/prompts/01-start-codex-a.md#L26)<br>[prompts/opencode/README.md:46–48](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/prompts/opencode/README.md#L46-L48) | low | I, G, B | Antigravity<br>22 Dec 19:43 | `fixed` · [`729a338`](https://github.com/RioluMeltan/MTTWorldModel/commit/729a33836fe1842f0204a2501fa6a7f8e77654d0)<br>The prompts agree on the 10 s grid limit, generated output exception and R-39 order. The obsolete surrogate option is absent. | codex-b<br>23 Dec 16:44 | **PASS**<br>Codex<br>I (ACK) | CHEN Qianjin |
| A26 | **Full grid and Node checks**<br>[tests/test_sim.py:128–138](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_sim.py#L128-L138)<br>[progress/codex-b.md:114](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/progress/codex-b.md#L114)<br>[tests/test_ui.py:86–163](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_ui.py#L86-L163)<br>[tests/test_ui.py:271–328](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_ui.py#L271-L328) | low | G, B | Antigravity<br>22 Dec 19:43 | `fixed` · [`ab6fb17`](https://github.com/RioluMeltan/MTTWorldModel/commit/ab6fb17208bd62cfe0ac54f53b77446c4b2c989c)<br>The 100-world test remains. All 35,640 world–probe vectors matched scalar calls. Five Node-backed checks ran in the suite. | codex-b<br>23 Dec 11:28 | **PASS**<br>Codex<br>I (ACK) | CHEN Qianjin |
| A27 | **Three local citations**<br>[docs/00-BRIEF.md:132](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L132)<br>[docs/00-BRIEF.md:138](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L138)<br>[docs/06-DEMO-90S.md:19](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L19) | low | A | Antigravity<br>Codex<br>22 Dec 19:43 | `fixed` · [`cccdfba`](https://github.com/RioluMeltan/MTTWorldModel/commit/cccdfba9fa9b9b51b35b995fecca0477882d9e48)<br>The hardware, MVP decision and generated-results references resolve to the intended tracked files. | KevinQianjin<br>22 Dec 20:05 | **PASS**<br>Codex | CHEN Qianjin |
| A32 | **Header decoration leaked onto the slide**<br>[bbx/ui/index.html:105–106](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/index.html#L105-L106)<br>[tests/browser_r27.cjs:57–67](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r27.cjs#L57-L67) | low | G | Antigravity<br>23 Dec 18:42 | `fixed` · [`2bdbc61`](https://github.com/RioluMeltan/MTTWorldModel/commit/2bdbc61d94ce7cc299022600caf6d49870c578a1)<br>The selector is scoped to the header. The browser retained the mark there and showed none before Decision. | codex-b<br>23 Dec 20:25 | **PASS**<br>Codex | CHEN Qianjin |
| A35 | **Implemented domain and historical alternatives**<br>[docs/00-BRIEF.md:140–143](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L140-L143)<br>[docs/03-LADDER.md:40–42](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L40-L42)<br>[docs/10-DOMAIN-OPTIONS.md:3](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/10-DOMAIN-OPTIONS.md#L3) | low | I, leader | Antigravity<br>22 Dec 19:43 | `fixed` · [`f959dd7`](https://github.com/RioluMeltan/MTTWorldModel/commit/f959dd7b431e41b78deb3b91e1ccd83ad52ff800)<br>All three identify the 2D board as the implemented MVP. The 3D reveal is a view, the resistor network a second domain. | codex-b<br>25 Dec 16:51 | **PASS**<br>Codex<br>AG agrees | CHEN Qianjin |
| A42 | **Queue summary and completed handbacks**<br>[docs/03-LADDER.md:4](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L4)<br>[docs/03-LADDER.md:141–148](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L141-L148)<br>[docs/03-LADDER.md:154](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L154)<br>[progress/codex-a.md:77–81](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/progress/codex-a.md#L77-L81) | low | I, leader | Antigravity<br>24 Dec 18:16 | `fixed` · [`f959dd7`](https://github.com/RioluMeltan/MTTWorldModel/commit/f959dd7b431e41b78deb3b91e1ccd83ad52ff800)<br>STATE now distinguishes completed R-52, R-64 and R-65 from blocked R-62 and open R-38. Stage 5 remains unopened. | codex-b<br>25 Dec 16:51 | **PASS**<br>Codex<br>AG agrees | CHEN Qianjin |
| A43 | **Price basis on the live cost ladder**<br>[bbx/ui/index.html:266](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/index.html#L266)<br>[bbx/ui/index.html:284](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/index.html#L284)<br>[knowledge/SOURCES.md:18](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/knowledge/SOURCES.md#L18) | low | G, I | Antigravity<br>24 Dec 18:16 | `fixed` · [`f04485f`](https://github.com/RioluMeltan/MTTWorldModel/commit/f04485f1f54d3f89cc4a99684e4bcc7d700a8c2e)<br>Both views now label the mechanical price as the pre-adjustment survey average. The live browser showed the qualifier and all three prices. The separate runner issue is A44. | codex-b<br>25 Dec 16:41 | **PASS**<br>Codex<br>AG agrees | CHEN Qianjin |

> **Owner codes** follow [AGENTS.md](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/AGENTS.md#L25-L34). **I** integrator · **O** OpenCode / inference ·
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

The incoming report and auditor log were byte-identical in Git to the signed
24 Dec baseline. The [revised triage instructions](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/AUDIT-TRIAGE.md#L13-L17) put owner
evidence in handbacks or seat logs and reserve dispositions for A. The previous signature
applies only to the previous edition. This resolves the process conflict in A37.

- **Follow-up.** Independent execution closed A02, A30, A39, A40 and A41 after AG’s
  source review. The document and display checks support A35, A37, A42 and A43.
  A05 moves from high to medium because the two release rungs now agree. Remaining
  command risks are documented below.
- **New work.** Codex reproduced A45 and A47 and counted the preview steps in A49.
  AG identified A46 and A48. Codex compared those drafts with the wrap-up requirements.
  Other open R-38 tasks are recorded together below to avoid counting them twice.
- **Second review.** AG checked the assembled findings, evidence and ledger. Codex
  clarified the A45 setup, checked the cited lines for A41, A46 and R-20, and
  separated the pre-existing checkout from the clean Windows result.
- **Provenance.** Original discovery credits, dates and repair commits come from the
  signed baseline. A35 was raised on 22 Dec and assigned its ID on 23 Dec.

[Trent Chen’s R-67 ACK](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/progress/deepseek.md#L67) covers A22–A26 and explicitly retains the A25 dispute.
[O acknowledged R-52 and R-26](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/progress/opencode.md#L54-L55). [G acknowledged R-27, R-56, R-60, R-64 and R-65](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/progress/codex-a.md#L77-L81).
The latter entries apply to rungs, so they are kept separate from per-finding dispositions.
The [R-21 handback](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/progress/codex-b.md#L76) is also recorded.

## Reproduction

The [published report](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md) at `8e56c00` is **8,934 bytes** with SHA-256
`5c39d226a2a41ab82e35f1277a772c0f43bea94efdc077c77689b9cee95ef686`.
All **165 tracked files** in the read-only snapshot matched their Git objects.
Testing used an isolated Windows export, a locked offline environment, Python 3.14.6
and NumPy 2.5.5. The existing working copy’s generated report was left untouched.

```sh
uv sync --locked --offline
uv run pytest -q
uv run bbx verify
uv run bbx report-check
uv run bbx reproduce
```

| Check | Observed result |
|---|---|
| Suite and contracts | **152 passed on each of two runs**, zero skips, errors or failures. Verification found 14 implemented modules, 27 probes and zero stubs. The untouched report passed `report-check`. |
| Full Windows regeneration | **Exit 0** after 2,657.8 s on the fresh export. Both domains regenerated with the published protocol and matched the complete Git file byte for byte. |
| Line endings | The pre-existing local checkout had 9,041 bytes with CRLF. The Git object used LF. Removing only the 107 CR bytes in memory matched the Git object exactly. The first difference was at zero-based byte 22. The text check accepts either file. |
| Controls | The [real small-run test](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_reproduce.py#L9-L20) reproduced LF and rejected CRLF. A [separate test](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_reproduce.py#L23-L54) substitutes the generator to check single-byte edits. |
| Linux | Neither the owners nor this audit supplied a Linux run. The [draft workflow](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/ci/README.md#L3-L10) is inactive. GitHub returned no push workflow runs for this SHA. A38 remains partial. |
| R-07 and R-21 | Two 50-world board runs took 153.43 s and 168.62 s with identical bytes. The 50-episode circuit run took 3.47 s. Concurrent tasks rule out a machine benchmark. |

Run the following checks in a disposable project copy. Keep the two quick outputs
separate. The [R-20](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L105) and [R-50](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L141) release commands use 1,000 worlds,
budget 8, seed 0 and `--all`. The reproduction command uses that protocol in a temporary directory.

```sh
uv run bbx eval --n-worlds 50 --budget 8 --seed 0 --out demo-out/results-quick.md
uv run bbx eval --domain resistors --n-worlds 50 --budget 8 --seed 0 --out demo-out/results-resistors.md
uv run bbx demo --scenario mini --budget 6
uv run bbx demo --scenario ambig --budget 0
uv run bbx demo --scenario ambig --budget 6
uv run bbx advise --scenario ambig
uv run bbx demo --scenario change --seed 0
uv run bbx demo --scenario control --seed 0
uv run bbx demo --scenario parallel --budget 6
uv run bbx demo --scenario all --seed 0 --serve
```

### What the release check detects

Each A34 trial changed one temporary input. Modified result files received a fresh
checksum so the [content checks](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/evals.py#L387-L464) could run. The published values below
stand on the independent recalculation. The negative tests measure the checker’s coverage.

| Change to temporary input | Checker result |
|---|---|
| Edit a quoted C1, C2, C3 or C4 metric, or change the note’s 495 detected, 347 recovered or one false alarm | Rejected each edit |
| Remove a saved-model record, either oracle seed, a tested forecast row, the fixed row or the decision row | Rejected each deletion |
| Replace 65 indistinguishable edits with 66 or “All 1,000 changes” with “All 999 changes” in the Brief | **Accepted both** |
| Delete [resistor ambiguity rate](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L97) or leave an empty fixed, resistor fixed or decision row | **Accepted each** |
| Change [decision score](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L59) from 9.00000 to 2.00000 | **Accepted** |

The checker compares the [generated counts](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L31-L35) with selected phrases.
The number 65 is independently reproducible from the paired changes but has no count
in that generated section. The Brief’s statement about copying every number therefore
needs an owner decision on provenance (A34).

## Brief evidence

The reference is [Brief §Evidence](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L115-L125). With seed **0**, **1,000** distinct
worlds and budget **8**, the board table uses **1,000** paired bootstrap resamples
and central **95%** intervals. Using the project simulator and episode generator, Codex rebuilt
the board metrics and bootstrap intervals separately from the report writer. All **189**
values (9 rows × 7 metrics × mean and two endpoints) agreed within half a unit
of the fifth decimal place.

| Claim | Independent calculation and published values | Source |
|---|---|---|
| C1 · identification | EIG 3,745/1,000 = **3.74500** [3.68495, 3.80300]. Random 8,031/1,000 = **8.03100** [7.91600, 8.13405]. Solved@8 is 1.00000 vs 0.28300. Top-1 class hits are 1.00000 vs 0.54300. | [Board means](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L11-L15) |
| C2 · prediction | EIG vs collapsing MAP. Exit RMSE **0.00000** vs **0.26295** [0.25170, 0.27489]. Speed RMSE **0.00000** vs **0.30440** [0.29297, 0.31542]. Marginal coverage 1.00000 vs 0.64590. | [Forecasts](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L13-L19) |
| C3 · ambiguity | 502/1,000 = **0.50200** [0.47100, 0.53300]. Of 792 classes, 652 are singletons. The best added launch fully splits 26 of 140 ambiguous classes and partially splits 114. | [Rate](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L21) · [Advisor](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/identify.py#L157) |
| C4 · hidden change | Detected 495/1,000 = **0.49500**. Delay 632/495 = **1.27677**. Recovery 803/347 = **2.31412** after detection. One false alarm in 1,000 controls = **0.00100**. | [Change counts](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L29-L35) · [Recovery](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/loop.py#L215-L227) |

C1 counts a miss as B+1 and measures the true equivalence class. C2 uses 20 shared
unseen draws per world. The replays contained 5 to 15 distinct probes per world
(median 9), so every set involved repeats. Exit position was normalized by board
width and speed by launch speed. Each noiseless channel was checked against its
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

The [timed script](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L6-L23) uses the seed-0 **Demo layout**, with peg, wall and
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
| 1:25–1:30 · compare | 5 s. The [five comparison rows](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/stage.py#L74-L85) from the 1,000-world run give 8.03100, 8.82200, 8.46400, 5.37600 and 3.74500. Rounding half up gives **8.03, 8.82, 8.46, 5.38, 3.75**. |

The [beat budgets](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L25-L40) total 18 + 10 + 14 + 10 + 10 + 13 + 10 + 5 = **90 s**.
The optional R-27 slide follows the close. The separate CLI change case gives
4 → 6 → 8 with zero flags on its control. The scripted board and the CLI case
have different hidden worlds.

The [four required sentences, 10 s fallback rule and three-run checklist](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L42-L66)
are rehearsal instructions. The [RTX 5070](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/08-OPEN-QUESTIONS.md#L11) designation and
17 Dec vocabulary date are context. Hardware, three consecutive spoken runs, the
non-reader check and a playable 90 s backup still require operator evidence.

### Browser evidence

Run the [browser runner](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r26.py#L23-L30) from the project root with Node and Chrome.
Use the same isolated project interpreter for each width.

```sh
uv run python tests/browser_r26.py --script browser_a30.cjs --width 375 --budget 4
uv run python tests/browser_r26.py --script browser_r56.cjs --width 1280
uv run python tests/browser_r26.py --script browser_r60.cjs --width 375
```

| Check | Observed result |
|---|---|
| Four launches, A30 | 375 px in 1,627 ms and 1280 px in 1,548 ms. The public seal hid the layout. The trace committed a forecast before observation, detected at step 5 and recovered at 8. The comparison opened with five data rows and one header. |
| R-26 and R-27 | Three 1280 px reveal cycles gave 130.06, 143.97 and 143.96 fps. Each reduced-motion cycle at 375 px rendered one frame. Both slide widths showed 3.74500 with the K11 source and no overflow. |
| R-56 | Both widths passed on loopback. An early reveal left no pending probe. A new seal via the API reset the projector. This did not exercise a physical phone or a LAN connection. |
| R-60 | The stock runner timed out after 120 s twice at 375 px and once at 1280 px. A diagnostic retry at 375 px captured an exception at the [first readiness check](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r60.cjs#L40). Delaying attachment by two seconds let the unchanged script pass at both widths. |
| Price basis | The live screen and analogue slide label the mechanical price as the pre-adjustment survey average. Prices were $40.50, $371.81 and $1,490.00. The runner failures concern startup (A44). |

The direct browser walkthrough also matched the preset counts, switch and final reveal.
Automation times measure page actions. The S2 override remains in force. A spoken rehearsal still needs evidence.

## Decision rule

[ADR-0009](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/adr/0009-action-invariant-decision-stop.md#L16-L29) chooses the launch with the highest
posterior expected exit speed. A timeout earns zero. Every class with mathematical
support must favor that action. A Gaussian update can change relative weights
without removing a finite-prior class. On the published full prior the classes favor launch indices
2, 5, 8, 11 and 14, so the certificate cannot fire. All **1,000** EIG-per-cost replays retained full support through step 8.
The mean **9.00000** is the unresolved score B + 1. Each episode spent eight launches.

| Check | Independent result |
|---|---|
| Rounded-zero regression | Use public worlds 0 and 120. Observe probe 19 from the first and probe 15 from the second. After the first update the displayed posterior is [1, 0], both log weights are finite, the action is 2 and the certificate is false. After the second update the action is 11. |
| Restricted support (A39) | Give the 0/120 pair initial log weights [0, −∞]. The source trace stops before any launch. After serialization the score remains **0**. |
| Ambiguity (A02) | With either zero or six launches available the restricted 193/1194 pair reports a stop before probing. This tests observational equivalence separately from decision utility. |
| MAP-only combination (A45) | With both 0 and 120 possible and a budget of two, the exact loop uses both probes and scores **3** (unresolved). The collapsed loop certifies action 2 after **one** probe. |

**Reproduce A45.** Use the default public family indices 0 and 120, equal initial
weights, hidden world 120, seed 0 and budget 2. Return probe indices 12 and 15
in that order, counting from zero. Use `run_episode` with `scenario="eval"` and
a `DecisionStopRule` built on those worlds over all 27 default probes. Repeat with
`map_only=True`.

Both boards give the same noiseless vector (6, 2, 4) on probe 12. The two runs
receive the same seeded observation. The boards favor different actions, 2 and 11.
With an exact update the posterior remains [0.5, 0.5], favoring action 14. The second
probe changes the exact action to 11. MAP collapse discards world 120, certifies
action 2 and skips that second probe. Even when the stop rule is omitted at runtime,
the [decision scorer](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/metrics.py#L52-L76) returns 1 for that collapsed trace. The [published scorer](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/evals.py#L147-L156)
uses the uncollapsed `eig_per_cost` trace. Its result is unaffected.

## Additional evidence

- **Learned models** — Rebuilding training inputs reproduced the saved means exactly.
  On 100 held-out histories, exact top-1 and ECE were 0.16000 and 0.08409. The
  amortised pair was 0.00000 and 0.07084. The surrogate’s 100-world RMSE values
  were 0.97134, 0.34979 and 0.68097, above 0.10, 0.10 and 0.06. Both losing
  verdicts stand. The reported 7.0970× comes from stored timings. No model was retrained.
- **Oracle** — `uv run python -m bbx.family --oracle --seed 0` and the same command
  with seed 1 reproduced the [60-world, depth-three table](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L99-L106). Greedy vs
  optimal means were 2.366667 vs 2.216667 (6.7669%) and 2.200000 vs 2.183333
  (0.7634%). These are noiseless subset results.
- **Replay.** With the recorded update policy and the public prior, replaying only
  observed probe and reading pairs reproduced every posterior in both the four-launch
  preset and the eight-launch switch trace. The stationary MAP-only regression uses
  world 2, episode 2, budget 8 and seed 0. It also passes with the recorded policy.
- **Phone.** The [phone](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/phone.html#L81-L85) sends a raw outcome.
  The [server](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/__init__.py#L199-L203) adds noise before updating the belief.
  The boundary wording is a question for the owners.
- **R-38.** The [submission draft](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/SUBMISSION.md#L21-L35) agrees with the measured
  claims. The five Markdown/PDF pairs are present. Page counts are B 3, common 3,
  G 2, I 2 and O 4, all within the eight-page limit. The [teach-back](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/learn/README.md#L19)
  remains open. No seat FINAL entry, release tag or submission receipt was found
  in the fetched evidence. The team still owns the video, review and submission.

## Rung checks

All **37** completed rows in the [audited ladder](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md) were inspected.
The table separates the presence of an artifact from any unmet acceptance condition.
The gate decisions and rung states are unchanged.

| Rung | Evidence inspected | Result or gap |
|---|---|---|
| R-00 | Lockfile, licence, contracts, boot tests, verifier | Present. Original counts describe boot. |
| R-01 | [Simulator tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_sim.py) | Straight, mirror, speed, deterministic replay, peg, friction and timeout cases passed. |
| R-02 | [Family tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_family.py) | Distinct layouts, seeded samples and normalization passed. |
| R-03 | [Belief tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_belief.py) | Hand calculation, channel mask and immutability passed. |
| R-04 | [Grid test](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_sim.py#L128-L138) and full comparison | All 35,640 scalar vectors matched the grid exactly. Local grid 0.94 s. The hardware-specific record is [B’s](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/progress/codex-b.md#L114). |
| R-05 | [Selectors](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_selectors.py) | Separation, seeded choice, gain and zero-information checks passed. |
| R-06 | [Opaque inputs, trace and mini](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_loop.py#L15-L88) | Six launches. The first MAP class hit was at step 3. |
| R-07 | [Board table](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L9-L19) and repeat test | Both literal scratch runs passed with identical bytes. The designated laptop was unavailable for a timing check. |
| R-08 | [Fixture](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/fixtures/trace_mini.json) and [replay tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_ui.py#L166-L197) | Five steps and 1,320 candidates. Server and replay checks passed. |
| R-09 | [Seal and reveal](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_ui.py#L357-L422) | No selected features in the public sealed state. |
| R-10 | [Forecast tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_counterfactual.py) and manual route | Commitment preceded execution. Three held-out scores exist. |
| R-11 | [Stop tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_loop.py#L89-L114) and CLI | Both budgets 0 and 6 stopped on the pair. The distinguishable prior stayed open (A02). |
| R-12 | [Added-launch test](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_identify.py#L147-L187) and real class | Constructed split and qualified real-family advice passed. |
| R-13 | [Change and control](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_loop.py#L115-L147) | CLI alarm two steps after change. MAP returned to the new class. No control alarm. |
| R-14 | [Reveal metadata](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/__init__.py#L49-L72) and browser | Truth, inferred board, scores and unresolved positions present. |
| R-15 | [Checklist](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L59-L64) and reveal | **Spoken rehearsal unverified.** S2 remains a leader override (A13). |
| R-16 | [SMC tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_smc.py#L37-L82) and generated row | 2,000-world distance and over-20,000-candidate tests passed. |
| R-17 | [Surrogate](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L37-L44) and weights | Accuracy threshold missed. Losing verdict documented as required. |
| R-18 | [Amortised results](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L61-L71) and weights | Both models scored, split disclosed, losing verdict reproduced. |
| R-19 | [Unit costs and decision score](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L46-L59) | Rows and arithmetic present. Uniform costs imply no dollar claim. |
| R-20 | [Checker tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_metrics.py#L156-L240) and temporary generation | Release parameters now agree. The published check passes. **Negative controls still escape detection** (A34). |
| R-21 | [Circuit tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_metrics.py#L31-L90) and [circuit section](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/RESULTS.md#L77-L97) | The literal scratch command passed. 12 networks and 9 terminal classes. The inference modules do not import the board simulator. |
| R-23 | [Challenge tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_ui.py#L24-L138) | Recorded challenge, ties, wrong classes and reveal passed. |
| R-24 | [Rationale test](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_ui.py#L140-L164) | The explanation follows the supplied numbers. |
| R-25 | [ADR-0008](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/adr/0008-parallel-probes.md) and [batch tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_loop.py#L148-L226) | Three pairs from six launches. Pair choices precede readings. |
| R-26 | [3D renderer](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/ui/box3d.js) and [browser gate](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r26.cjs#L55-L83) | Normal and reduced-motion cycles passed. A30 covered the four-launch flow. Human timing remains open. |
| R-27 | [Anchor gate](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r27.cjs#L51-L67) | Both widths passed. The class wording, result and K11 locator agree. |
| R-39 | [UI checklist](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/ui/INDEX.md#L17-L30) and 16 before/after PNGs | All four screens at both widths. **Non-reader acceptance missing** (A14). |
| R-45 | [Acceptance](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L122) and this report | CHEN Qianjin confirmed this edition on 26 Dec 2026 HKT. The ladder row was already complete. |
| R-46 | [Oracle](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/family.py#L194-L224) and both seeds | Means and gaps reproduced. |
| R-50 | [Recorded wall time](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/progress/codex-b.md#L107-L109) and full protocol | C1–C4 checked. See R-64 for the file comparison. |
| R-52 | [Certificate and prior tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_voi.py#L161-L199) | Restricted-prior scoring passed. **Optional MAP-only combination fails** (A45). |
| R-56 | [Phone tests](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_ui.py#L198-L271) and [fallback](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/README.md#L75-L88) | Early reveal and reseal passed at both widths on loopback. A physical LAN trial remains unverified. |
| R-60 | [Cost ladder gate](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/browser_r60.cjs#L45-L57) | The price qualifier is present. **Stock startup failed** (A44). Delayed checks passed. |
| R-64 | [Byte comparison](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/bbx/cli.py#L189-L223) and [instructions](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/README.md#L66-L73) | Fresh Windows export passed the full comparison. Linux remains unverified (A38). |
| R-65 | [Proof pack](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/04-ARCHITECTURE.md#L45-L64) and [replay](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/tests/test_loop.py#L45-L68) | Both live traces and the stationary MAP-only test reproduced their posteriors with the recorded policy. |
| R-67 | [Original handback](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/covers/R-67.md#L10-L17) and [follow-up](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/covers/R-67-followup.md#L8-L20) | The original 27 dispositions remain documented. Reviewed all 14 later repair proposals separately. |

## References and ownership

Checked 77 Markdown files in the input snapshot. Relative links and heading
fragments resolve. All 68 referenced rung IDs occur in the ladder, including
backlog and parked entries. All 40 ladder rows render seven columns with their
original status. The following exceptions and examples remain with their owners.

| Kind | Locations and disposition |
|---|---|
| Release commands | The [Brief](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/00-BRIEF.md#L127-L128) asks for a bare rerun. Bare `bbx eval`, the [50-world shorthand](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/07-WORKFLOW.md#L20) and the old [circuit handback command](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/covers/R-21.md#L11) exit 2 against the protected default. The latter is historical evidence. Use the explicit release or scratch command above (A05, A16). |
| Quick examples | [README](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/README.md#L65) and [evaluation guide](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/05-EVALUATION.md#L99-L103) depend on `$TMP`. With an explicit scratch substitution the guide’s two commands mixed N=50 and N=1,000. The scenario list in braces is shorthand. Choose a single scenario. |
| Missing evidence | No tracked `demo-out/90s.mp4` or README playback link (A07). No object or durable mapping for the R-39 reference (A25). |
| Historical and illustrative paths | [The R-21 log](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/progress/codex-b.md#L77) cites an untracked local `demo-out/r21-return-acceptance.md`. [The cover example](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/07-WORKFLOW.md#L160) uses `covers/R-14.md`. [ADR-0002](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/adr/0002-single-repo-contract-first.md#L29) rejects a proposed `STATUS.md`. The R-64 scratch files are temporary. None serves as current release evidence. |
| Flags | [Recording guidance](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/06-DEMO-90S.md#L55-L56) explicitly says `--record` is unavailable. [R-36](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/03-LADDER.md#L128) proposes `--profile`. Neither is a supported current demo option. `--oracle` belongs to the family module. |
| Input limits | The change scenario switches after four launches. Budgets 0–4 cannot leave a post-switch probe. The CLI should explain the constraint (A47). |

## Questions

1. **G and I** — Should the writer protect the published output path for every off-protocol run?
   Should the generated counts include indistinguishable changes and the checker require
   a value in every mandatory row? Who can supply the Linux transcript?
2. **G and O** — Should the public API reject MAP collapse with a strict decision rule,
   or maintain a separate exact support mask for the certificate?
3. **I and the leader** — Does a linked full report plus a four-claim table satisfy
   the write-up requirement? Which remaining checks should the public draft disclose?
   For the learning packs, should O pair the [full term](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/learn/O-inference.md#L39-L41)
   with the abbreviation EIG before its [first use](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/learn/O-inference.md#L91)?
4. **G and I** — Does [the phone boundary](https://github.com/RioluMeltan/MTTWorldModel/blob/8e56c00d518d67d9809615e612ca6cc23fb6874d/docs/04-ARCHITECTURE.md#L45-L49) permit sending raw
   outcomes to the judge server for noise injection? Should a new phone session be
   available from the reveal screen without a reload?
5. **Leader and demo operator** — Where will the three spoken runs, non-reader
   observations, physical phone trial and offline playback be recorded? Can the R-39
   author supply the missing object or mapping?

## Sign-off

Signed by **CHEN Qianjin** ([@KevinQianjin](https://github.com/KevinQianjin)) · Auditor · 2026-12-26 HKT

I confirm the 49 findings, their recorded statuses and the checks of 37 completed rungs
for the audited program at `8e56c00`. I continue to recommend deferring release approval.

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
    S["Freeze 8e56c00<br/>Compare with signed<br/>baseline f265013"]
    S --> C["Codex<br/>Tests, calculations,<br/>demo and rung checks"]
    S --> A["Antigravity<br/>Independent review<br/>of the same sources"]
    C --> M["Codex<br/>Reproduce findings<br/>and reconcile evidence"]
    A --> M
    M --> R["Antigravity<br/>Check the integrated<br/>report and citations"]
    R --> V["Codex<br/>Verify corrections<br/>and scope"]
    V --> H(["CHEN Qianjin<br/>Final review<br/>confirmed"])
```
