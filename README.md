# BLACK BOX — learning the invisible world through interaction

Hackbridge × neXus AI Hackathon 2027 · **World Model** track · 3 people · one repo.
Repo: <https://github.com/RioluMeltan/MTTWorldModel>

A hidden-physics board is built by the judges and sealed. The AI never sees inside: it only
launches a ball from an entry slot and reads three noisy numbers. From a small budget of probes
it works out which worlds could be inside, keeps several when they cannot be told apart,
predicts probes it has never run, and notices when the inside changes. Then the box opens and
the truth is put next to the inference.

**Try the live box:**

```bash
uv sync
uv run bbx report-check
uv run bbx demo --serve --scenario all --seed 0
```

Open the local address printed by the demo command. The [submission write-up](docs/SUBMISSION.md)
states the measured claims and their limits; the [generated results](docs/RESULTS.md) are the
source for its numbers. The team-recorded demo video and its link are still pending R-38.

| | |
|---|---|
| Track | World Model |
| **MVP due** | **Mon 28 Dec 2026** — submission-ready Sun 27 Dec, freeze after (`docs/adr/0004-mvp-28-dec.md`) |
| Semi-final | 22–24 Jan 2027, Xidian University Guangzhou Institute (in person, 3 days) |
| Team seats | DeepSeek runs two seats: `I` integrator (Hermes, this machine — docs, ladder, eval, no code) and `O` opencode (OpenCode on the user's machine — inference code); the user, the ML person, directs both. `G` generalist (`codex-a`, Codex) · `B` physics (`codex-b`, Codex) · `A` auditor (a person with several AI models, R-45). |
| Licence | MIT (`LICENSE`), repo public |

## Where things are

| Path | The question it answers |
|---|---|
| `docs/00-BRIEF.md` | what we are building, the four claims, what we are *not* doing |
| `docs/01-PRINCIPLES.md` | the 8 rules every change is checked against (lower number wins) |
| `docs/02-CONTRACTS.md` | who owns which file, and the frozen seam between the three agents |
| `docs/03-LADDER.md` | **the work queue** — rungs R-00…, ship lines S1–S3 |
| `docs/04-ARCHITECTURE.md` | data flow, invariants, what was rejected and why |
| `docs/05-EVALUATION.md` | metric definitions, baselines, protocol, kill criteria |
| `docs/06-DEMO-90S.md` | the 90-second demo script and which rung enables each beat |
| `docs/07-WORKFLOW.md` | branches, claims, sync cadence, merge/conflict rules, why the stack is split this way |
| `docs/08-OPEN-QUESTIONS.md` | every decision still pending, with the default we built on |
| `docs/09-WRAP-UP.md` | the end protocol (freeze → merge → eval → tag → submission) |
| `docs/10-DOMAIN-OPTIONS.md` | the world-domain candidates scored, for the team's decision |
| `docs/11-ROADMAP.md` | gate-by-gate roadmap from boot to the last rung (R-38): what opens a stage, who opens it, what each seat does next |
| `docs/RESULTS.md` | generated numbers — the only place a slide number may come from |
| `docs/adr/` | decisions that changed a contract or the direction |
| `prompts/` | what to paste to each seat: `06-cover.md` / `07-return.md` are the repeatable cover + return templates; `01-start-codex-a.md` (generalist), `02-start-codex-b.md` (physics), `03-sync.md`, `04-end.md`, `opencode/` (the user's machine: module prompts + run guide) |
| `.agents/skills/` | repo skills (Codex loads them automatically): rung, sync, eval-gate, domain, demo |
| `progress/` | append-only per-agent logs — the claim ledger |
| `covers/` | `covers/<RUNG>.md` handbacks written by whoever covers an offline seat's rung (docs/07 §Cover) |
| `knowledge/` | `SOURCES.md` (K1–K17), `INFORMATION-COST.md`, `GLOSSARY.md`, **`CONCEPTS.md`** — what each seat must be able to explain |
| `docs/learn/` | per-seat learning PDFs, written at each WRAP so a senior high school student can follow |
| `bbx/` | the package; `bbx/contracts.py` is the seam |

## Run it

```bash
uv sync
uv run pytest          # the full suite
uv run bbx verify      # contracts OK + module status (0 stubs)
uv run bbx demo --scenario mini --budget 6     # one closed-loop episode (R-06)
uv run bbx eval --n-worlds 50 --budget 8 --seed 0 --out demo-out/results-quick.md   # quick check into scratch (A16) — the published file is N=1000
uv run bbx reproduce    # rerun the published seed/N/budget with --all; byte-diff docs/RESULTS.md
```

`bbx reproduce` reads the protocol from `docs/RESULTS.md`, runs `bbx eval --all` into a
temporary file, and exits nonzero if any byte differs. The published run is lengthy on a
laptop. For a smaller local check, generate a scratch report and pass `--results <path>`.
Reports are written as UTF-8 with LF line endings on every platform; Git preserves LF
for `docs/RESULTS.md`. The byte comparison also rejects a file converted to CRLF.

### Judge phone and projector

On a trusted local network, run `uv run bbx demo --serve --scenario all --lan` on the demo laptop.
Open `http://<laptop-LAN-IP>:8000/phone` on the judge's phone and
`http://<laptop-LAN-IP>:8000/projector` on the projector. The phone downloads the public
candidate grid, builds and seals a layout locally, and sends one probe reading at a time.
The projector's inbox receives only probes and observations until the phone presses **Reveal**;
only then does the selected world index cross the network. Use the machine's firewall to allow
the local server port if needed. Keep the demo on a trusted LAN because the phone session has
no authentication.

**Same-screen fallback:** run `uv run bbx demo --serve --scenario all` and use the regular
judge builder at `http://127.0.0.1:8000/`. This preserves the scripted demo if phone or LAN
access is unavailable.

**Status:** `bbx verify` reports zero stubs. `docs/RESULTS.md` contains the published N = 1000 run; use `bbx report-check` to check the current Brief evidence against it. The live rung status and next gate are in the `STATE` line and rows of `docs/03-LADDER.md`; `docs/11-ROADMAP.md` explains the gate order. This avoids a second queue that can drift from the ladder.
