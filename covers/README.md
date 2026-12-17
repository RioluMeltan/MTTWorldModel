# covers/ — what happened while a seat was away

One file per covered rung: `covers/<RUNG>.md`, written by the seat that **covered** it (docs/07 §Cover,
ADR-0007). It is the returning owner's handback: what was built, how it was verified, what was decided
that they would otherwise have to re-derive, and what is still open.

- The covering seat creates `covers/<RUNG>.md` from `covers/TEMPLATE.md` **before** it closes the rung
  — it is part of the cover's definition of done (same commit as the `[R-xx][cover G]` commit).
- The returning owner reads every cover file that names it as owner, **before** claiming anything, and
  runs the docs/07 §Returning after an absence checklist. It does **not** delete the cover file —
  history stays readable; it ACKs in its progress file and removes the one-line entry from the
  `COVERS` block in `docs/03-LADDER.md`.
- Empty until the first cover exists.
