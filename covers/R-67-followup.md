# R-67 follow-up — owner evidence for the signed 24 Dec audit

This is seat B's evidence submission under the leader's takeover authorization.
It does not change the findings, review cells, signature, or human approval in
`docs/AUDIT.md`. Seat A must assess the proposed repairs before closing findings.
Detailed command output and limitations are in `progress/codex-b.md`.

| Finding | Proposed repair and commit | Evidence and remaining gap |
|---|---|---|
| A02, A39 | `a49d315` checks prior and final-budget stopping boundaries and preserves public prior/support for the decision scorer. | Loop/VOI focused tests: 19 passed in 25.49s. Includes zero-budget ambiguous/distinguishable cases and the real 0/120 restricted-prior trace roundtrip. Independent review pending. |
| A05, A16 | `f959dd7` aligns release commands and CLI defaults with the published protocol; partial commands write scratch files. | Exact documented board and resistor commands with seed 0, N=50, B=8 exited 0. Separate CLI-default regression passed. No speed claim from concurrent runs. |
| A30, A44 | `ba29df3` waits for controls, guards absent DOM elements, enforces viewport widths, checks detection/recovery, and closes the socket on rejection. | Stock browser launcher passed at exact 375 and 1280 widths without an attachment delay; detection at 5, recovery at 8; errors arrays empty. Human-spoken timing remains open. |
| A34 | `a70b714` requires model/oracle data rows and checks C4 counts, rates, and quoted denominators. | Regression rejects each removed required row, count edits, and detection/recovery/control prose edits. Focused check: 1 passed, 9 deselected in 0.52s; published report-check passes. |
| A35, A42 | `f959dd7` distinguishes implemented scope from historical options and reconciles the STATE summary with completed rows and acknowledged handbacks. | Status ticks and gate exceptions preserved; stage 5 remains unopened, R-62 blocked, R-38 incomplete. Signed audit unchanged. |
| A37 | `d387c51` reserves signed audit dispositions for the auditor and directs owner evidence to logs or handbacks. | Conflicting triage instructions removed; current signed audit is preserved. Independent assessment and human confirmation remain with A. |
| A38 | `a6170c0` writes canonical UTF-8/LF report bytes and preserves LF in Git checkout. | Real small-report regeneration and CRLF-tamper rejection: 2 passed in 84.86s. Original full Windows reproduction session exited 0; final console text was lost during a tool transport/runtime restart. Report-check passes and committed report bytes remain unchanged. No Linux result; workflow draft in `docs/ci/` is inactive. |
| A40 | `b89e593` clears the pending probe at phone reveal, renders terminal state, and resets it at a new seal. | API tests cover early reveal, rejected stale readings/replacement, and reseal. Browser phone/projector reveal and restart pass at both widths. Physical phone use remains unverified. |
| A41 | `feb25e3` records public update policy and documents matching replay options. | Auditor's stationary MAP-only case reproduces with the recorded policy after trace roundtrip and differs with the mismatched default monitor. Focused replay: 2 passed, 10 deselected in 35.26s. |
| A43 | `f04485f` labels the live mechanical price as a pre-adjustment survey average. | Narrow cost-ladder gate passes at width 375 with no overflow or console errors; costs remain from the same constant table. |

Full-suite checkpoints are recorded with their exact scope: 149 passed after
the stop/scorer/report fixes, 150 after the phone/browser fixes, and 151 after
the replay change. The final CLI-default adjustment was then checked separately
by its focused regression. `bbx report-check` and `bbx verify` passed after the
replay changes. These checks support the owner submissions; they are not audit approval.

## Evidence that still requires the team or external state

- A07: team-recorded demo video, README link, and offline playback verification.
- A13: consecutive spoken rehearsals on the demo laptop; leader's existing exception remains.
- A14: an unassisted builder test by someone who has not read the docs, with recorded observation.
- A25: original unresolved R-39 object or an explicit durable mapping from its author; preserve the historical entry.
- A38: obtain a real Linux result and independent review of the recovered Windows exit-status evidence. A workflow draft or a queued run does not satisfy this.
- R-38: human learning-pack teach-back, final team review, tag, and submission.

The agent has not manufactured human evidence, recorded the team video, changed
the signed audit, or marked final release complete.
