# 09 · Wrap-up protocol (the end)

An agent mid-rung does not stop cleanly by itself — so "the end" is a procedure with roles, triggered
by the user saying **WRAP** to the Codex sessions and to the OpenCode seat.

**Two WRAPs.**
- **W-MVP — Sun 27 Dec 2026** → submission **Mon 28 Dec**. This is the one that matters.
- **W-TRIP — ~Wed 21 Jan 2027** → freeze before Guangzhou (22–24 Jan).

## Step 1 — every seat, on WRAP
The Codex seats get `prompts/04-end.md`; the OpenCode seat gets the same text in its session
(the user pastes it). The seat does, in order:
**Seat B timing:** the physics person is back at the home PC on 27 Dec (WRAP day) — its `FINAL` block and PR are written on the **evening of 26 Dec**; after that, nothing before the submission depends on their machine.

1. **Stop.** No new rung, no new file. If the current rung passes its acceptance test, commit it;
   if not, commit it on its branch as `wip: [R-xx] …` and say so.
2. Push your branch (teammates) or **commit only** (OpenCode seat — the user reviews and pushes).
   Open (or update) the PR: acceptance output, **what is unverified**, what you would do with one more hour.
3. Append a `FINAL` block to `progress/<seat>.md`:
   ```
   FINAL <UTC> branch=r/R-13-change-beat commit=<sha>
   DONE   <rungs finished since the last WRAP, with acceptance>
   HALF   <rungs partly done: what works, behind a flag, untested>
   NOT VERIFIED <anything believed but not measured>
   ```
4. Do not edit `docs/03-LADDER.md`, `docs/RESULTS.md`, or anyone else's files.
5. Reply: branch, PR link, 3 bullets that work, 1 bullet that does not.

## Step 2 — integrator (Hermes/DeepSeek; the user pushes)
1. `git fetch origin && git checkout main && git pull --rebase`; merge open PRs in dependency
   order; `uv run pytest -q && uv run bbx verify` green on `main`.
2. `uv run bbx eval --n-worlds 1000 --budget 8 --seed 0 --all --out docs/RESULTS.md` → then
   `uv run bbx report-check`. Fix prose to match the table; never edit a table to match prose.
3. **Team (the leader, not an agent) — the demo video.** Screen-record one clean
   `uv run bbx demo --scenario all --seed 0 --serve` run against `docs/06-DEMO-90S.md`, ≤ 90 s →
   `demo-out/90s.mp4`; watch it once against the script; link it from the README top. (`bbx demo` has
   no `--record` flag.) The integrator then confirms the file exists, is ≤ 90 s, plays offline, and
   that the numbers on screen match the current `docs/RESULTS.md`.
4. Reconcile `docs/03-LADDER.md` with the `FINAL` lines (owners should already have ticked); list any `HALF` row for a leader cut decision; only the leader marks `[!]`. Set the STATE line.
5. Tag `v<YYYYMMDD>`; print the push/tag commands for the user (they hold the GitHub account).

## Step 3 — the submission package (in the repo + one video)
- [ ] `README.md` top: what it is, why it matters, how to run in 3 commands, the 90 s video link,
      the seats, the stack (what ran on DeepSeek, what on Codex).
- [ ] Write-up: problem, method (posterior, EIG selection, equivalence classes, change detection),
      the RESULTS.md table, limitations (synthetic world, bounded grammar), real-world anchor
      labelled synthetic, what is **not** verified.
- [ ] `demo-out/90s.mp4` — **recorded by the team** (screen capture of one clean `--seed 0` run,
      ≤ 90 s), linked from the README top, plays offline.
- [ ] Every number in the write-up matches `docs/RESULTS.md`.
- [ ] Licence present; no secrets. The video has a home: committed after un-ignoring
      `demo-out/90s.mp4`, or an unlisted link pasted into the README top.
- [ ] One link, submitted once, not edited after.

## Step 4 — learning packs (required at both WRAPs)
The team has to *explain* the technical parts, not just ship them. This is how every seat gets there
without notes.

**Input:** `knowledge/CONCEPTS.md` — the concept list, whose it is, and where in the repo it bites.
**Output, per seat:** `docs/learn/<SEAT>-<topic>.pdf` plus its `.md` source.
**Style rule (hard): written so a senior high school student can follow.** Define every symbol in
words before using it; one worked numeric example per concept; three self-test questions with
answers at the end of each section; ≤ 8 pages; no acronym unexplained at first use; no "obviously".

| who | the pack | must be able to answer, without notes |
|---|---|---|
| **O** (user, ML) — **the AI + CS aspects at the pitch** | Bayes' rule → Gaussian likelihood; entropy (bits) & expected information gain; why greedy EIG is a heuristic; equivalence class & identifiability; calibration (ECE); counterfactual error; SMC/ESS if R-16 ran; numerical stability & why log-probabilities | "Why does it choose *that* probe?" · "Why can it stop and say two worlds are indistinguishable instead of guessing?" · "Why is a posterior better than the single best world?" |
| **G** (generalist) | `EpisodeTrace` schema & the no-leak rule; the eval protocol (same worlds, same budget, paired); what the rationale numbers in the UI mean; how a 90 s beat is built from a scenario | "How do you know the agent never saw the hidden world?" · "What does the table compare, and what would falsify the claim?" |
| **B** (physics) | 2D kinematics & collision reflection (walls, circle); friction decay; time step, tunnelling; determinism & seeding; the world grammar & counting 1 320; timeout encoding; the resistor second domain | "What does a probe simulation actually compute?" · "Why is the simulator the ground truth and not a learned model?" |
| **I** (integrator) | every metric definition; the four kill criteria; the claim → command → row chain | "What would make claim C1 false, and where would you see it?" |
| **everyone** (`common.pdf`) | the four claims in one sentence each; the 90 s story; why a baseline exists before a claim; the track's three judge questions | the `docs/06-DEMO-90S.md` must-say sentences, verbatim |

**Acceptance:** each PDF ≤ 8 pages; a teammate who is not the author reads one page and can
restate the concept; each demo-beat owner answers their "must be able to answer" question without
notes. **Deadlines:** MVP packs at W-MVP (27 Dec) — before the submission, not after.

**How to build them:** write the markdown from `knowledge/CONCEPTS.md` (one section per concept),
then convert to PDF (pandoc or the Hermes `pdf` tooling). `prompts/05-learn-packs.md` is the prompt
that produces the markdown and the conversion command.

## Step 5 — after the freeze (10–21 Jan)
- No code on `main` except a demo-breaking fix or a README/video link.
- Everything else is appended to **Parking** in `docs/03-LADDER.md` (R-40+), not built.
- Only work allowed: rehearsal (3× ≤ 90 s), projector test, offline test of `demo-out/90s.mp4`,
  tier-3 rungs if tier 2 is done, the learning packs (re-read them once before the trip), the
  in-person plan (which tier-4 rungs on which day).

## Step 6 — in-person semi-final (22–24 Jan)
The demo is frozen at S2 and never modified during the event without a rehearsal; any new claim
needs a RESULTS row before it is said out loud; tier-4 rungs only as the days allow.
