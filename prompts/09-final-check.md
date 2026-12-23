# 09 · The final check — R-38 (final pack & freeze)

Run this at WRAP, when the leader says the project is ending. You are doing the end-of-project check;
`docs/09-WRAP-UP.md` steps 1–4 are the protocol, this is the checklist and the one rule that is not
an agent's job.

## Not an agent: the demo video (the team records it)
`demo-out/90s.mp4` is recorded by the **team (the leader), not by any agent** — `bbx demo` has no
`--record` flag.
- Screen-record one clean `uv run bbx demo --scenario all --seed 0 --serve` run, following
  `docs/06-DEMO-90S.md`, ≤ 90 s → `demo-out/90s.mp4`.
- Watch it once against the script; the numbers on screen must match the current `docs/RESULTS.md`.
- Give it a home: commit it after un-ignoring `demo-out/90s.mp4`, or paste an unlisted link into the
  README top. The video is linked from the README top; it is not re-recorded after submission.

## The check, in order
1. `git fetch origin && git checkout main && git pull --rebase`; merge open PRs in dependency order;
   `uv run pytest -q`; `uv run bbx verify`.
2. `uv run bbx eval --n-worlds 1000 --budget 8 --seed 0 --all --out docs/RESULTS.md`; then
   `uv run bbx report-check` exits 0.
3. Reconcile `docs/03-LADDER.md` with every seat's `FINAL` block; set the STATE line; tick R-38.
4. Confirm the video: `demo-out/90s.mp4` exists, ≤ 90 s, plays offline; linked from the README top.
5. `docs/learn/*.pdf` exist for every seat (`docs/09` step 4).
6. Tag `v<YYYYMMDD>`; print the push/tag commands for the user (they hold the GitHub account);
   **one** link submitted, once.

## Reply with
what is green, what is not (list it), where the video lives, and the tag.
