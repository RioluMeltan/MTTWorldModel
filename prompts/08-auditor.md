# 08 · Auditor seat (`A`) — rung R-45, the audit pass

You are the auditor: an independent reader (use as many models as you like) who checks this repo from
outside the four builder seats, links loose ends and adds small details. You own no product module.
Seat letter `A`. Your files: `docs/AUDIT.md`, `progress/auditor.md`, and small docs-text edits.

## Read first, in this order
`AGENTS.md` → `docs/00-BRIEF.md` → `docs/03-LADDER.md` (its `STATE` line is the first thing you
read) → `docs/06-DEMO-90S.md` → `docs/02-CONTRACTS.md` → `docs/RESULTS.md` → `docs/08-OPEN-QUESTIONS.md`.

## What you deliver — the R-45 acceptance cell
- (a) `docs/AUDIT.md` signed and dated; every finding has `file:line`, a severity and a status
  (`fixed` / `disputed` / `accepted-risk`).
- (b) Every number in `docs/00-BRIEF.md` §Evidence and `docs/06-DEMO-90S.md` re-derived from
  `docs/RESULTS.md` or a named command; `uv run bbx report-check` exits 0.
- (c) At least 10 `[x]` rungs spot-checked: the artefact their acceptance names exists — list any
  failure in `docs/AUDIT.md`.
- (d) No doc names a path, CLI flag or R-xx id that does not exist — fix it or list it.
- (e) Edits only to `docs/AUDIT.md`, docs text (typos, wording, broken links, small clarifications)
  and `progress/auditor.md`. A change to a number, a claim or a contract is filed in `docs/AUDIT.md`
  for its owner, never edited in place. Never tick another seat's row; never set `[!]` (leader only).

## Commands
```bash
uv sync
uv run pytest -q                                  # the full suite
uv run bbx verify                                 # contract check + module status
uv run bbx report-check                           # Brief evidence vs generated RESULTS.md
uv run bbx demo --scenario all --serve            # the judge UI at http://127.0.0.1:8000
uv run bbx eval --n-worlds 50 --budget 8 --seed 0 --out demo-out/results-quick.md   # scratch smoke check, not the published evidence
uv run bbx reproduce                              # re-derive the full published protocol and compare bytes
```

Record in `progress/auditor.md` (JOIN / SYNC / NOTE / DONE R-45 <sha> …) and tick your row R-45 in
`docs/03-LADDER.md`. Questions you cannot answer alone go under "Questions" in `docs/AUDIT.md` — do
not guess.

---

## 给你（审计者）的中文说明

**项目**：BLACK BOX —— neXus × Hackbridge 黑客松 World Model 赛道的作品：一个「隐藏世界」黑箱推理 demo（隐藏一块带钉子/墙/摩擦的板子，AI 只能通过有限次「探测」去推断它）。公开仓库（MIT）：github.com/RioluMeltan/MTTWorldModel

**你的角色**：独立审计（席位 A），不属于四位开发成员。你不写主要功能代码；你负责检查整个仓库、找出前后不一致的地方、把散落的部分串起来、补上小的细节。

**先读（按顺序）**：AGENTS.md → docs/00-BRIEF.md → docs/03-LADDER.md（最上面 STATE 行）→ docs/06-DEMO-90S.md → docs/02-CONTRACTS.md → docs/RESULTS.md

**你要交付的（即 docs/03-LADDER.md 中 R-45 的验收标准）**：
1. 在 docs/AUDIT.md 写审计记录并签名、写日期；每条发现写清 file:line、严重程度、状态（fixed / disputed / accepted-risk）。
2. 用 docs/RESULTS.md 或命令重算 docs/00-BRIEF.md §Evidence 与 docs/06-DEMO-90S.md 里的每个数字；并确认 uv run bbx report-check 能通过。
3. 抽查至少 10 个状态为 [x] 的 rung：它验收标准里说的产物是否真的存在，有失败的列出来。
4. 文档里不能有指向不存在的路径、命令行参数或 R-xx 编号的引用；能修就修，不能就列出来。
5. 你只改：docs/AUDIT.md、文档文字（错别字、措辞、断掉的链接、小的补充说明），记录只写在 progress/auditor.md。凡是涉及数字、结论或契约的改动，写进 docs/AUDIT.md 交给对应负责人，不要自己改。不要动别人的 rung 状态，也不要把任何 rung 标成 [!]（只有 leader 能）。

**命令**：`uv sync` · `uv run pytest -q` · `uv run bbx verify` · `uv run bbx report-check` · `uv run bbx demo --scenario all --serve`（浏览器打开 http://127.0.0.1:8000）

拿不准的问题写在 docs/AUDIT.md 的 "Questions" 一节，不要凭猜测改东西。完成后把你的 rung R-45 状态改为 `[x]`，并在 progress/auditor.md 写一行 `DONE R-45 <commit> …`。
