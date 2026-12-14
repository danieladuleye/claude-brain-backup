STUDIED 2026-12-14
# 1,000+ hours with Claude Code: feature tier list, dumb-zone context, and TDD verification
22:30 (1350s) long, 60 fps. Comprehensive developer tier-ranking of Claude Code features, context degradation above `100k–200k` tokens, and practical agent engineering rules.

## What the frames show
- **3:38–6:49 (`CLAUDE.md`, Skills & Planner-Executor):** covers importing `AGENTS.md` into `CLAUDE.md` (`3:38.1`), curated `skills.sh` skills (`5:00.0–5:54.5`), and a two-stage "audit codebase + write plan for cheaper agent" flow (`6:49.0–7:16.3`).
- **9:32–16:49 (Verification, `/btw`, Dumb Zone & `/compact`):** shows telling Claude to run type checks/tests-first (`9:32.7`), `/btw` for non-disruptive mid-task questions (`11:21.8`), performance dropping past **`100k–200k` tokens ("dumb zone")** (`13:38.1`), and manual `/compact` (`15:00.0`).
- **19:05–20:27 (Final Feature Tier List):** **S:** Plans (`Shift+Tab`), Verification (tests-first, linters, browser screenshots), `/loop`, `/subagents`; **A:** Skills, MCPs (external tools only), Worktrees, `/goal`; **B:** `CLAUDE.md`, `/voice`, `/context`; **C:** `/btw`, `!` shell mode, `/compact`; **D:** `/init`.

## Technique (my words)
1. **Verification is triple-S tier — write tests/checks FIRST (or run type-checkers + Playwright screenshots), never implement-then-test:** an agent writing tests after code just writes tests that pass its own bugs.
2. **Respect the `100k–200k` token "dumb zone":** start a fresh session per task, give hyper-specific file paths to stop rambling searches, and manually `/compact` (specifying what to keep) before auto-compaction degrades output.
3. **Only add MCPs when interacting outside the repo; use Skills for patterns/workflows, and isolate parallel agents in Git Worktrees.**

## What I take / fix
- Reinforced workflow rules: **specific targets (don't let agents wander), fresh contexts per task, strict verification after edits, and restrained skill/MCP clutter**.
