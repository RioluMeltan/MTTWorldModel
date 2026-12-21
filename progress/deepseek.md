# progress/deepseek.md — integrator seat

2026-12-17T11:30Z SETUP R-00 boot: scaffold in RioluMeltan/MTTWorldModel — bbx/contracts.py, 9 stub modules, 19 tests, docs 00–09 + RESULTS template, 3 ADRs, prompts 01–04, 5 repo skills, knowledge/ (sources + glossary). `uv run pytest` 19 passed; `uv run bbx verify` contracts OK.
2026-12-17T11:30Z CLAIM R-06 (blocked on R-02, R-03, R-05 — not started). While blocked: R-08 page against a fixture trace; propagate Q1–Q5 answers from docs/08-OPEN-QUESTIONS.md.

2026-12-17T12:10Z ANSWERS recorded (docs/08): MVP due 28 Dec; user=ML via OpenCode seat O; generalist=codex-a (G); physics=codex-b (B); GPUs 5070/3080/4080; public repo + MIT (LICENSE added); 4th teammate possible, non-blocking; probes frozen at 27.
2026-12-17T12:10Z DOCS: ADR-0004 (MVP 28 Dec, supersedes 0003), ADR-0005 (four seats; integrator writes no code), docs/10-DOMAIN-OPTIONS.md (7 options scored, recommendation B), seats remapped A→O / I(code)→G across LADDER + CONTRACTS + AGENTS + WORKFLOW, prompts/01 rewritten for the generalist (first rung R-08), prompts/opencode/ README + p1 (R-03+R-05) + p2 (R-11+R-12), knowledge/CONCEPTS.md, docs/learn/README.md, prompts/05-learn-packs.md, progress/opencode.md.
2026-12-17T12:10Z NOTE: from here the integrator seat writes no code. Code goes through OpenCode (O), codex-a (G), codex-b (B).

2026-12-17T12:40Z ANSWERS: GPUs believed swapped (generalist 4080 / physics 3080) — either fine, stronger may run physics; pitch + learning packs allocated by expertise (ML person = AI + CS). Q11 = all three deliverables. Updated docs/08, knowledge/CONCEPTS.md, docs/09.

2026-12-17T13:05Z HARDWARE CORRECTED (docs/08 Q4; ADR-0004/0005 amended): user RTX 5070 Laptop 8GB / 32GB RAM / no torch; generalist work laptop, NO GPU; physics weak laptop now + home desktop ~RTX 3070 (unconfirmed). Nothing in tiers 1-2 needs a GPU; no torch/CUDA before the MVP; R-04 timing gate now measured on the physics laptop (<10 s).

2026-12-17T13:20Z HARDWARE/TIMING: physics home PC (~3070) only from 27 Dec (WRAP day) -> no rung may depend on it; B tier-2 incl. R-13 injection lands by 25 Dec, B FINAL on the evening of 26 Dec (docs/09). Generalist laptop slightly better than physics' -> physics laptop = slowest (R-04 gate), generalist laptop runs the eval (R-07 < 5 min), demo recorded/played on user's 5070 laptop.

2026-12-17T13:45Z DOCS: docs/11-ROADMAP.md (gate-driven stages 0-6, per-seat full queue, the leader's loop, 'how a seat picks what next'); R-38 final pack & freeze = the last rung added to the ladder; tier 3/4 headings now gate-based (no dates); pointers added in AGENTS.md, README, prompts 01/02, prompts/opencode/README.

2026-12-17T14:05Z SELF-SUSTAINING (ADR-0006): each seat ticks its own ladder row; PR author self-merges on green; stages 1→2→3→R-38 auto-advance on gate evidence via the STATE line; the leader keeps HOLD/CUT/PARK/REASSIGN/WRAP/DOMAIN/OPEN STAGE 4|5. Updated: AGENTS.md, docs/11-ROADMAP.md, docs/03-LADDER.md (STATE line), docs/07, docs/02, skills rung+sync, prompts 01/02/04-end, prompts/opencode p1/p2 + README, progress/README.
2026-12-17T14:05Z STATE: user ran OpenCode p1 → R-03 and R-05 ticked [~] (stage 1 open).

2026-12-17T14:25Z VERIFIED PR #1 (merge 48cc305, branch r/R-03-R-05-inference-core): bbx/belief.py + bbx/selectors.py implemented, tests/test_belief.py + tests/test_selectors.py added; `uv run pytest -q` 32 passed; bbx verify: belief/selectors implemented (7 stubs left). DONE lines are in progress/opencode.md. Tick R-03, R-05 [x]. R-11 deps relaxed to R-05 (unit tests use a stub predictor; scenario ambig waits on R-06) so the O seat can start p2 now.
2026-12-17T14:25Z NOTE: my docs commit rebased on origin/main (PR merge); c14cb2e -> after rebase. pending push.

2026-12-17T14:40Z ASYNC note added (AGENTS.md §Async working, docs/07 §Asynchronous working, docs/11 step 1, sync + rung skills, progress/README, prompts/opencode/README): clone can lag a CLAIM/merge; fetch first; a claimed dep is BLOCKED not yours; build against main not a branch; late landings re-base keeping both rows; gate evidence counts merged [x] on origin/main; never idle for another seat.

2026-12-17T14:55Z SYNC-FIRST rule added (AGENTS.md, docs/07 checkpoints ①-⑦, docs/11 step 1, rung + sync + eval-gate skills, prompts 01/02, opencode p2 + README): git fetch + git status -sb before claim/edit/PR/merge/long run/eval/tick; never merge while behind; after a pull re-read STATE line + acceptance cell; pytest before continuing.

2026-12-17T15:05Z VERIFIED p2 branch r/R-11-R-12-identifiability (ca60bbc): bbx/identify.py implemented, tests 40 passed, bbx verify 6 stubs left; rows R-11/R-12 ticked [x] by the O seat in-branch (owner-ticks-own-row followed). Not merged yet — user merges the PR.
2026-12-17T15:05Z FIX: the sync-first docs commit was accidentally made on top of r/R-11-R-12-identifiability (shared checkout was on that branch) — cherry-picked to main (f7c3737) and the branch reset to its origin tip ca60bbc. Docs hygiene note added to docs/07 §opencode seat: integrator always checks out main before committing docs. Checkout left on main.

2026-12-17T16:20Z DECISION (leader): implemented the information-cost brainstorm's framing — 00-BRIEF §The economic frame (VOI = E[decision improvement] − acquisition cost), C1 marked as prior art (Stanford battery K12), anchor bullets updated; R-19 + R-27 reworded to the underground service-line / geothermal anchor (K11, K13); SOURCES K11–K17 added; knowledge/INFORMATION-COST.md digest; Parking R-40…R-44 (absence, destructive probe, probe costs, passive experiments, the agenda); docs/08 Q14 recorded. No rung/domain/date change. NOTE: docs commit on main after checkout+pull (main at cd9add0).

2026-12-17T17:30Z INTEGRATOR HOUSEKEEPING after sync (main 7c98e7f, 64 tests pass, 3 stubs: R-07 metrics/evals, R-13 changes; demo mini runs; no open PRs): (1) docs/RESULTS.md carve-out — it is generated by `uv run bbx eval` and the seat that runs the eval writes it (AGENTS.md owners table + docs/02-CONTRACTS.md); resolves the G note "Evaluate outside tracked docs per leader ownership rule". (2) bbx/verify.py owner labels updated to the seat letters (B physics, O opencode, G generalist; column widened).

2026-12-17T18:10Z SYNC+HOUSEKEEPING (main c29fcb7; pulled; 74 tests pass; 1 stub left: bbx/changes.py R-13; STATE: STAGE 2 open, gate S1 passed): deduplicated the ladder (R-09 and R-10 rows were duplicated by merge dc1923f — kept one each, [x]); README refreshed (status, test count, commands, SOURCES K1-K17, INFORMATION-COST); 00-BRIEF §Evidence filled from docs/RESULTS.md (C1 eig 3.48 vs random 7.94; C2 cf_rmse_x 0.0 vs 0.22364; C3 identifiability_rate 0.48; C4 pending R-13).

2026-12-17T19:00Z COVER RULE (ADR-0007, after user: codex-a offline often, codex-b may pick up its deps): a seat with an empty queue covers an absent owner's rung if unblocked [ ] (always) or [~] with the leader's COVER R-xx → <seat>; recorded in 3 places (progress COVER line, COVERS block in docs/03-LADDER.md under STATE, row status [x] (cover G), commit [R-14][cover G]); Owner column unchanged; coverer edits only that rung's files; on return the owner runs docs/07 §Returning after an absence (sync, read COVERS + git log for [cover G], run acceptance, ACK or REOPEN, never redo/revert). Updated AGENTS.md rules 1/9/10, docs/07 §Cover + §Returning, docs/11, rung+sync skills, ladder COVERS block.

2026-12-17T19:30Z COVER PROMPTS + HANDOFF DOCS: prompts/06-cover.md (leader → covering seat, fill <RUNG>/<OWNER>/<YOU>) and prompts/07-return.md (leader → returning owner, reads covers/<RUNG>.md); covers/README.md + covers/TEMPLATE.md (handback: acceptance output, decisions, unverified); docs/07 §Cover step 5 + §Returning step 2 + prompts pointer; AGENTS rule 10; rung skill; ladder COVERS line; README rows.

2026-12-17T20:10Z COVER SYMMETRIC: docs/07 §Cover now says either Codex seat covers the other (G↔B), trigger includes out of credits/unreachable; owner=…/covering=… fields swap; AGENTS rule 10, prompts/06-cover.md, ADR-0007 amended 17 Dec.

2026-12-17T20:40Z ADDED R-39 (stage 3, owner O): UI design pass with OpenCode's design skills — before/after screenshots in docs/ui/ at 1280/375, checklist (contrast, no clipping, hierarchy, type+spacing tokens, state not colour-only, reduced motion, console errors [], load <2s), S2 demo still ≤90 s / 60 fps, a non-reader can operate the judge-builder. Scope exception: O may edit bbx/ui/** + docs/ui/** for R-39 only. Ladder row + docs/11 stage-3 O queue + S3 gate line + prompts/opencode/p3-ui-design-pass.md. (UI so far is G's work, not OpenCode's — hence the rung.)

2026-12-17T21:00Z HARDWARE CORRECTED (2): generalist codex-a has an RTX 4080 (not 'no GPU' — strongest GPU on the team). Updated docs/08 Q4, 00-BRIEF, 07 Machines, 03-LADDER note, ADR-0004/0005 amendments, 10-DOMAIN option E parenthetical, prompts/02. R-15 / in-progress + done rungs untouched.

2026-12-17T21:20Z STAFFING (leader): G on vacation from 18 Dec with a much weaker laptop → G keeps only light one-sitting rungs R-20 (stage 3), R-24/R-27 (stage 4); reassigned R-19 G→O, R-23 G→B, R-26 G→O; tier-5 QoL to whoever is free. Ladder owner cells + staffing note, docs/11 stage 3/4 + queues, docs/08 Q15. R-15 untouched (still [~] with G).

2026-12-18 LEADER: remove physical options — R-22 (ESP32 live hardware) is CUT [!] (no hardware obtainable; software-only demo). Ladder R-22 row, docs/11 stage 4 + B queue, docs/08 Q9 settled, 00-BRIEF 'not doing' bullet, 02-CONTRACTS owner list, prompts/02.

2026-12-21T13:45Z ADR-0008 ACCEPTED (integrator, R-25 contract-first): bbx/contracts.py gets the optional runtime-checkable ParallelSimulator protocol (run_parallel(world, (probe, probe)) -> (Observation, Observation)) and check_parallel_batches(trace) validating meta.probe_mode/probe_batches (contiguous pairs, full coverage, selection_after_step = a-1, posteriors per step); tests/test_contracts.py two new tests; ADR status accepted; docs/02 protocol table + prose. B (bbx/sim.py BoardSimulator.run_parallel) and G (loop/CLI/UI) can now implement.
