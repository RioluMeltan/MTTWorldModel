# AUDIT-TRIAGE — R-67: who resolves which finding (22 Dec)

The allocation below is historical. For the signed 24 Dec audit, read the current
Owner column in `docs/AUDIT.md` and the proposed repair evidence in
[`covers/R-67-followup.md`](../covers/R-67-followup.md). The handback does not confer
audit approval; its remaining human and cross-platform checks are explicit.

R-67 is a **multi-owner** rung: 27 findings in `docs/AUDIT.md`, each with its own Owner column —
no single seat can resolve findings that live in another seat's files. This is the split, taken from
that Owner column. A finding belongs to every seat listed; the **first** seat is its coordinator.

**Before doing anything: re-check the finding on current `main`.** This allocation was written
for the original audit; the current signed report in `docs/AUDIT.md` is the review baseline.
Owners record proposed fixes, commit IDs, commands, outputs and remaining gaps in their own
progress log or a handback. They do not edit the signed audit's findings, review cells or
signature. Seat A assesses that evidence and publishes a dated disposition for human
confirmation. An owner saying a fix passes does not confer independent audit approval.

## Who does what (from the audit's Owner column)

| seat | findings | count |
|---|---|---|
| **I** integrator | A02 A03 A04 A05 A06 A07 A08 A09 A10 A11 A12 A16 A17 A18 A19 A20 A21 A24 A25 | 19 |
| **G** generalist | A01 A02 A04 A05 A06 A07 A08 A09 A10 A11 A12 A13 A15 A16 A22 A24 A26 | 17 |
| **O** opencode | A01 A02 A03 A09 A11 A14 A15 A22 A23 A25 | 10 |
| **B** physics | **A20 A24 A26** | 3 |
| **leader** | A13 A18 | 2 |
| demo operator | A07 A14 | 2 |
| A auditor | A27 (already `fixed`) | 1 |

**The seven high findings, first:** A01 (O, G) · A02 (G, O, I) · A03 (O, I) · A04 (I, G) · A05 (I, G) ·
A06 (I, G) · A07 (G, I, demo operator).

## B's slice (physics) — the part B can do without anyone else

- **A20** (medium, with I) — B confirms from the source what `bbx/sim.py` actually does (event-driven
  steps, nested-loop grid fill, no `sim.DT`) and what the text should say; the **edit** is in
  `knowledge/CONCEPTS.md` / `prompts/05-learn-packs.md` — I's files.
- **A24** (low, with I, G) — B's part is the R-04 wording in `prompts/02-start-codex-b.md` (5 s vs the
  rung's 10 s); the other prompts and the skill belong to I and G.
- **A26** (low, with G) — the grid-test subset assertion in `tests/test_sim.py` is B's; the three
  Node-dependent browser tests in `tests/test_ui.py` are G's.

## Needs the leader

- **A13** is already `accepted-risk` (the leader's earlier exception). **A18** (I, leader) — ownership
  wording in `docs/02-CONTRACTS.md` vs Q15.
- **Policy:** only the leader authorizes `accepted-risk`. Owners submit fix evidence or a
  dispute argument in their own log or handback; the auditor records reviewed dispositions.
- `docs/AUDIT.md` §Questions 5 (leader / demo operator): target-laptop frame rate, the three spoken
  runs, the non-reader check, the playable offline backup — human evidence, not an agent's.

## Rules

- One finding = one evidence entry in the owner's progress log or handback. The auditor alone
  updates the signed report's status and review cells after assessing that evidence.
- A change to a number, a claim or a contract goes through an ADR first (I lands the contract); never
  hand-edit `docs/RESULTS.md`.
- A doc edit alone does not close a finding the auditor asked evidence for — cite the command output.
- Nobody edits another seat's files; the fix or the argument goes to the seat that owns them. I
  coordinates (this file).
