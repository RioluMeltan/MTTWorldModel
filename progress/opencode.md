# progress/opencode.md — opencode seat O (inference; append only, see progress/README.md)

# grammar: JOIN / CLAIM / DONE / BLOCKED / SYNC / NOTE / FINAL
# prompts: prompts/opencode/p1-belief-selectors.md (R-03 + R-05), then p2-identifiability.md (R-11 + R-12)
CLAIM R-03 2026-12-17T05:13:49Z
CLAIM R-05 2026-12-17T05:13:49Z
DONE R-03 2026-12-17T05:15:03Z 83ae9ee pytest -q 32 passed
DONE R-05 2026-12-17T05:15:03Z ec1152c pytest -q 32 passed
CLAIM R-11 2026-12-17T05:25:42Z
CLAIM R-12 2026-12-17T05:25:42Z
DONE R-11 2026-12-17T05:26:46Z 3c3849b pytest -q 40 passed
DONE R-12 2026-12-17T05:26:46Z a9243af pytest -q 40 passed
SYNC 2026-12-17T05:33:51Z main=19bb080 tree=clean
BLOCKED R-10 waiting on R-06 (codex-a)
NOTE R-10 also requires Stage 2, but STATE is STAGE 1 open; O open-stage queue empty.
SYNC 2026-12-17T06:49:40Z main=58246ac tree=clean
NOTE R-03/R-05 Status cells were still [~] on main despite merged DONE lines; ticked [x] (own rows only) to unblock R-06.
SYNC 2026-12-17T06:52:40Z main=7cda15c tree=clean
SYNC 2026-12-17T06:59:56Z main=e39c49d tree=clean
CLAIM R-10 2026-12-17T06:59:56Z
NOTE R-10: leader directed start after R-06 merged; O code side in belief.py, G wiring/UI still pending.
NOTE R-10 handoff: bbx.belief.predict_counterfactual(probe, predictor, sensor) + complete_counterfactual ready; loop.meta["counterfactuals"] (G) and RESULTS.md counterfactual_rmse (R-07) still pending.
SYNC 2026-12-17T07:11:51Z main=06b887e tree=clean
NOTE R-10: leader directed finishing loop wiring on this branch; run_episode commits 3 unexecuted-probe predictions before sim runs; RESULTS.md already carries cf_rmse_x/cf_rmse_speed from R-07.
DONE R-10 2026-12-17T07:12:33Z 1303100 pytest -q 70 passed
CLAIM R-13 2026-12-17T07:13:16Z
NOTE R-13: O owns mismatch detection logic; changes.py (B) and loop/UI wiring (G) remain pending.
NOTE R-13 handoff: bbx.belief.predictive_p_value(belief, probe, obs, sensor) + is_model_invalid(..., alpha=1e-8) ready; evaluate before belief.update, then reset/recover on flag.
SYNC 2026-12-17T13:33:38Z main=addf8ac tree=clean
NOTE R-13 finish: added CLI change/control scenarios, generated change_latency table in RESULTS.md (detected_rate 0.60, change_latency 1.23333, recovery 2.52381, false_alarm_rate 0.00000), lowered detector alpha to 1e-8.
DONE R-13 2026-12-17T13:42:32Z d62576f pytest -q 83 passed
SYNC 2026-12-17T14:48:28Z main=7332d27 tree=clean
CLAIM R-39 2026-12-17T14:48:28Z
NOTE R-39: UI design pass per prompts/opencode/p3-ui-design-pass.md; design skills loaded.
NOTE R-39: tokens centralized in :root (no raw hex outside); before/after PNGs at 1280/375 for 4 screens in docs/ui + INDEX; contrast 6.94-17.22:1, horizontal overflow 0 at 375, console errors [], first load 28-59 ms; 60fps on demo laptop and independent non-reader test unverified.
DONE R-39 2026-12-17T14:53:17Z 47df1f5 pytest -q 87 passed
CLAIM R-16 2026-12-17T14:54:09Z
NOTE R-16: implement bbx/smc.py particle belief (jitter + ESS resampling); eval row smc integration depends on G eval harness.
NOTE R-16: ParticleBelief supports 20,001 worlds, TV<0.1 on 2,000-world subset, systematic ESS resampling + lognormal jitter; eval smc row generated (eig-like: probes_to_identify 3.50, top1 1.00, cf_rmse 0.00); docs/RESULTS.md sha updated.
DONE R-16 2026-12-17T14:58:36Z 674f423 pytest -q 92 passed
CLAIM R-17 2026-12-17T14:58:53Z
NOTE R-17: pure-numpy MLP surrogate over (world, probe) features, trained on >=50k simulator pairs; report speedup/accuracy verdict either way.
NOTE R-17: MLP (128,64) trained on 50,000 simulator pairs; held-out 100 worlds: RMSE (0.971,0.350,0.681) vs 2σ threshold (0.1,0.1,0.06), speedup 7.10x; verdict LOSING reported honestly in docs/RESULTS.md.
DONE R-17 2026-12-17T15:03:20Z 5b06ce1 pytest -q 96 passed
CLAIM R-18 2026-12-17T15:03:56Z
NOTE R-18: compact pure-numpy amortised posterior MLP over fixed-probe histories; compare ECE/top1 vs ExactBelief on 100 worlds, report verdict either way.
NOTE R-18: MLP trained on 10,000 fixed-probe episodes; 100 held-out worlds: ExactBelief top1=0.27 ECE=0.155 vs Amortised top1=0.00 ECE=0.966 -> verdict LOSING recorded in RESULTS.md.
DONE R-18 2026-12-17T15:06:58Z afc360b pytest -q 99 passed
CLAIM R-19 2026-12-17T15:07:24Z
NOTE R-19: eig_per_cost selector (uniform cost=1; heterogeneous costs parked R-42) + probes_to_decision metric + RESULTS row/section.
NOTE R-19: RESULTS row eig_per_cost matches eig (3.48 probes, cf_rmse 0, top1 1.0); probes_to_decision mean 5.98; cost-section states net VOI arithmetic and defers dollar anchors to R-27.
DONE R-19 2026-12-17T15:13:11Z ec2b754 pytest -q 101 passed
SYNC 2026-12-24T01:56:07Z main=1acfc3e tree=clean
ACK COVER R-52 (B, 78072f1) - verified tests/test_voi.py 6 passed, bbx report-check OK, RESULTS probes_to_decision 9.00000, full pytest 144 passed, verify 0 stubs; removed R-52 COVERS line. Human stage rehearsal unverified.
ACK COVER R-26 (B, 2bdbc61) - verified browser_r26 1280 normal (88.98/115.89/164.69 fps, errors []) and 375 reduce (1 frame, no overflow, errors []), full pytest 144 passed, verify 0 stubs; removed R-26 COVERS line. Human-spoken rehearsal unverified.
CLAIM R-62 2026-12-24T02:02:34Z
NOTE R-42/R-62 opened under leader authorization: heterogeneous EPA cost map (ADR-0010) + expected-cost-to-decision evaluation for eig_per_cost vs random; generated REPORT row and Brief quote.
NOTE R-62: R-42 ProbeCostTable in contracts + bbx/costs.py EPA entry map ($40.50/$371.81/$1,490 [K11]); generated cost section rows cost/eig_per_cost=2390.97600 USD (rate 1.00) vs cost/random=4317.39467 USD (rate 0.40); Brief economic frame updated; report-check OK.
DONE R-62 2026-12-24T02:07:33Z 1513b68 pytest -q 147 passed
