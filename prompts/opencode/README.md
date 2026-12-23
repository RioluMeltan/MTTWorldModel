# OpenCode seat `O` — the user's machine (inference + ML)

Runner: OpenCode v2.5.1 on Windows, model `deepseek/deepseek-flash` (paid; `opencode/deepseek-v4.1-flash-free`
is the free option, `deepseek/deepseek-v4-pro` the stronger one). Session: `bbx-inference`.
Working directory: this repo. Remote: `git remote -v` → `https://github.com/RioluMeltan/MTTWorldModel`.

## Run a module (PowerShell)

```powershell
cd "C:\Users\user\Documents\Python Programs\AI\mttworldmodel"
$prompt = Get-Content -Raw "prompts\opencode\p1-belief-selectors.md"
opencode run --session bbx-inference --model deepseek/deepseek-flash --auto $prompt *>&1 |
  Tee-Object -FilePath "$env:TEMP\bbx-opencode-p1.log"
```

If OpenCode fails with `EPERM` or cannot change directory, set the environment first (the usual
Windows cause: MSYS paths / the WindowsApps shims):

```powershell
$env:PWD = "C:\Users\user\Documents\Python Programs\AI\mttworldmodel"
$env:PATH = "$env:LOCALAPPDATA\Programs\ripgrep;C:\Program Files\Git\bin;C:\Program Files\Git\usr\bin;C:\Program Files\Git\cmd;" + $env:PATH
$env:SHELL = "C:\Program Files\Git\bin\bash.exe"
$env:OPENCODE_SHELL = "C:\Program Files\Git\bin\bash.exe"
Set-Location -LiteralPath $env:PWD
```

## After it finishes (the review gate — the user does this)
```bash
git status -sb
git diff --stat main...HEAD
uv run pytest -q          # must be green, new tests included
uv run bbx verify         # the two modules should now read "implemented"
git diff main...HEAD | less       # read it — the user owns the maths, not just the diff
git push -u origin r/R-03-R-05-inference-core     # you push; OpenCode only commits
```
Then open a PR (or merge locally) and push. The OpenCode seat ticks **its own** R-03/R-05 Status
cells in `docs/03-LADDER.md` in the same commit (`[ ]`→`[~]` claimed, `[~]`→`[x]` done) — nobody
waits for the integrator to tick the ladder.

## Run order
| prompt | rungs | when |
|---|---|---|
| `p1-belief-selectors.md` | R-03 + R-05 | now — unblocked at boot (uses a stub predictor) |
| `p2-identifiability.md` | R-11 + R-12 | after p1 is merged (needs the R-05 EIG definition) |

After p2 the O queue continues with R-10 (stage 2), then R-39 UI design pass → R-16 → R-17 →
R-18 → R-19 (stage 3). R-26 is leader-opened stretch work. The gate order and current per-seat queue
are in `docs/11-ROADMAP.md`: do not start a rung from a stage the leader has not opened.

**Sync-first:** before starting a prompt, and again before committing/merging, `git fetch origin && git status -sb` (behind → `git pull --rebase`) and check
`origin/main:progress/<seat>.md` for a `CLAIM` on your rung — a dep may be claimed and not yet merged;
that is a `BLOCKED` line, not a reason to build it yourself (docs/07 §Asynchronous working).

One **module prompt per run** — OpenCode re-plans on every build prompt, so do not send micro-prompts
or a second rung in the same prompt. A status question ("what did you change?") is an information
prompt — just ask, without a build prompt. After review, follow `AGENTS.md` for push, merge and the
next claimable rung.
