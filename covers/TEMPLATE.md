# Cover record · R-xx — <rung name> (copy to covers/R-xx.md)

- **Owner of record:** <G|B|O> · **Covered by:** <seat> · **Since (UTC):** 2026-12-xxTxx:xxZ
- **Why:** <owner offline; leader said COVER R-xx → <seat> (or: unblocked `[ ]` rung after 2 sync slots)>
- **Commits:** <short sha> `[R-xx][cover <OWNER>] <summary>`
- **Files changed (the covered owner's files):** <list — nothing else in their tree>

## Acceptance evidence (the row's own cell — copy the command and its output)
```
<command>   →   <output summary>
```

## What was decided (things you would otherwise have to re-derive)
- <design choice, threshold, naming, a deviation and why>

## What is still open / not verified
- <the honest list; "none" is a valid answer>

## When you come back
Run the row's acceptance command. Passes → `ACK COVER R-xx (…, sha)` in your progress file and delete
this rung's line from the `COVERS` block in docs/03-LADDER.md. Fails or partial → set the row back to
`[~]`, write `REOPEN R-xx <what is missing>` on the COVERS line, and fix it. Never redo it from scratch.
