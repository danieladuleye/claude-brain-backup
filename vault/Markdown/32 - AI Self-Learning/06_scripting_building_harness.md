---
tags: [research, scripting, level-building, harness, evaluator]
status: findings
date: 2026-12-15
---
# Scripting, level building, and how Anthropic runs long agent jobs

## Anthropic harness lessons (primary sources, read 2026-12-15)
Sources:
- [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps) (Mar 2026)
- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) (Nov 2025)
- [Demystifying evals for AI agents](https://anthropic.com/engineering/demystifying-evals-for-ai-agents)

**These explain my M8 and coat failures directly:**
1. **Separate the generator from the evaluator.** It is far easier to make a standalone evaluator sceptical than to make the generator critical of its own work. Left alone, Claude "talks itself into" approving flawed work. That is exactly what happened when I compared my own renders to his frames.
2. **Make subjective quality gradable.**
   - Use criteria per discipline. Their four: design quality, originality, craft, functionality.
   - Rewrite "is it beautiful?" as "does it follow our principles?"
   - Penalise "AI slop" patterns by name.
   - Calibrate the evaluator with **few-shot examples that carry full score breakdowns**; this reduced score drift.
3. **Every criterion has a hard threshold.** If any one fails, the sprint fails and the generator gets detailed feedback. Sprint 3 alone had 27 criteria.
4. **Sprint contract before work starts:** generator and evaluator agree what "done" means and how it will be tested.
5. **The evaluator uses the real thing.** For visual work it opened the live page with Playwright, screenshotted it and scored each criterion. For us that means rendering from the tutorial's camera and scoring against the frame, or a Studio screen_capture.
6. **Tune the evaluator.** Read its logs, find where it disagreed with the human, and fix the QA prompt; repeat for several rounds. **Daniel's corrections are that human signal.** Every "this is still trash" should become a rubric line.
7. **Feature list as JSON with `passes: false`.** Agents may only flip `passes` and must never edit the tests; JSON is harder for the model to quietly rewrite than Markdown. **One feature per session.** Each session starts by reading the git log and progress file and running a smoke test.
8. 5–15 iterations per generation, runs up to 4 h. The harness cost was about 20x more than a solo run, and the result was clearly better.
9. Drop harness parts that newer models no longer need, one at a time.
10. A limit they name: "Claude can't hear", so audio QA needs numeric checks (loudness, spectrum, length) rather than vibes.

## Scripting (any engine)
- CLAUDE.md is the entry point. It routes to rules, docs and skills. Write a **specific rule for each practice** Claude ignores (Unity guide: [Building a solid CLAUDE.md for Unity](https://devinreimer.substack.com/p/building-a-solid-claudemd-for-unity)).
- **Edit the editor through MCP, not files.** Unity devs send scene and prefab edits through the MCP rather than hand-editing YAML. Our equivalent is Studio MCP, Rojo for scripts, and never hand-editing place XML.
- Overnight automation: compile and type checks without the editor open. For us: `luau-lsp`/`selene` checks plus `rbx-unit-test`.
- **Claude Code Game Studios** has a playtest-report skill that turns raw notes into structured findings stored in dated folders. Its QA workflow is test plan, then smoke tests, then regression suite, then playtest report. ([analysis](https://martianlee.github.io/posts/2026-04-18-claude-code-game-studios-architecture))
- Claude's [AI-native SDLC playbook](https://claude.com/blog/the-ai-native-sdlc-playbook): institutional knowledge lives in versioned CLAUDE.md files and skills, and AI writes both the tests and the code.
- Reference: [VibeGame CLAUDE.md](https://huggingface.co/spaces/dylanebert/VibeGame/blob/main/CLAUDE.md), an example CLAUDE.md written for a game engine.

## Level and environment building with agents
- **Agentic PCG** (NYU): wrap existing procedural generators as tools. The LLM reads the level state and its metrics, proposes edits, and a **loss function accepts or rejects** each one ([pdf](https://zehua-jiang.github.io/AgenticPCG/assets/AgenticPCG.pdf)). This is a verifier gate again.
- **Actor + Critic dual agents** that tune PCG parameters beat a single agent ([2512.10501](https://arxiv.org/abs/2512.10501)).
- **AutoUE** (Mar 2026, [2603.07106](https://arxiv.org/html/2603.07106)): a multi-agent Unreal game builder. Its scene agent drives Unreal's PCG to make an editable layout graph.
- **Database-driven levels** (AIIDE 2025, [2508.18533](https://arxiv.org/html/2508.18533v1)): the LLM builds libraries of room templates and mechanics offline, then levels are assembled from those parts. This maps onto our modular kit approach (`blender-environment-kits`, `roblox-build-polished-structures`).
- Others: World Craft ([2601.09150](https://arxiv.org/html/2601.09150v1)), text to environment layouts; Word2Minecraft, open-source story-to-level.
- Takeaway for Roblox building: compute numbers for each build (footprint, gaps, part counts, palette share), check the screenshot with a critic pass, and accept or reject each edit.
