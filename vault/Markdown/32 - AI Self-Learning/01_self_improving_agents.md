---
tags: [research, ai-agents, self-learning, skills]
status: findings
date: 2026-12-15
---
# How AI agents teach themselves skills (2026 state of the art)

All of these share one core loop: **attempt the task, verify, distil into a reusable skill, retrieve it next time, prune bad skills.** The model's weights stay frozen; the agent gets better because its skill library, memory and prompts get better.

## The main methods
| Method | What it does | Takeaway for us |
|---|---|---|
| **Voyager** (2023, Minecraft) [arxiv 2305.16291](https://arxiv.org/pdf/2305.16291) | Writes code skills, runs them in the game, and only adds a skill to the library once it has been **verified by execution**. Skills are indexed by plain-language descriptions. | Only save a skill after it has worked. Our equivalent is the Blender/Studio scripts that passed QA. |
| **ExpeL** | Pulls **insights** out of both successes and failures and keeps them as text rules. | This is the same idea as our "lessons.md" files. |
| **Agent Workflow Memory (AWM)** | Turns solved tasks into reusable natural-language **workflows**. | Same idea as our skill procedures. |
| **SkillWeaver / OS-Copilot / JARVIS-1** | Web, OS and game agents that build skill APIs as they explore. | |
| **EvoSkill** (Mar 2026) [arxiv 2603.02766](https://arxiv.org/abs/2603.02766), code: sentient-agi/EvoSkill | Three agents: an **executor** runs the tasks, a **proposer** analyses the failures, a **skill-builder** writes the skill folders. It supports Claude Code skill folders directly (`evoskill run`, mode `skill_only`). SealQA went from 26.6% to 38.7%, and skills transferred to other tasks. | This is exactly how we should improve our blender-* and roblox-* skills. It needs a scored test set; its weakness is that it relies on ground-truth answers. |
| **Zep "Learning by Doing"** (Nov 2026) [arxiv 2611.01386](https://arxiv.org/pdf/2611.01386) | Trace → Reflector + Curator → versioned Skill. **Admission gates**, and "self-reflection alone does not count as verification". Skills compiled from a strong model raised weaker models' pass rate by 4.5–18.8 points. | A skill update must be backed by a verified run, not by "I think this is right". |
| **SkillBrew** [2605.29440](https://arxiv.org/pdf/2605.29440) | Curates skill banks: pruning and upkeep. | Skill libraries rot. Prune and merge them regularly. |
| **Trace2Skill / SKILL-DISCO / Workflow-to-Skill** (2026) | Mine many trajectories and turn them into skills. | Mining the session transcripts is a source of skills. |
| **RL + skill library** [2512.17102](https://arxiv.org/abs/2512.17102v2) | Points out that prompt-only libraries are inconsistent and adds RL. | We can't train Claude, so our substitute is better verification. |
| **GEPA** (ICLR 2026 Oral) [arxiv 2507.19457](https://arxiv.org/abs/2507.19457), code: gepa-ai/gepa | Reflective text evolution with a Pareto front. It optimises any text component (prompts, skills, specs) from feedback. Beats GRPO with 35x fewer rollouts. Available as `dspy.GEPA`. | Could evolve SKILL.md text against a scoring metric. |

Surveys to read:
- [SoK: Agentic Skills](https://arxiv.org/pdf/2602.20867): self-generation only works where **verification is deterministic**.
- [Agent Skills survey 2605.07358](https://arxiv.org/pdf/2605.07358)
- [Adaptation of Agentic AI 2512.16301](https://arxiv.org/pdf/2512.16301)

## Anthropic's own tooling
- **skill-creator, updated March 2026** ([article](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills)): writes **evals** for skills, benchmarks them and tunes their descriptions. It's installed here as `anthropic-skills:skill-creator`, and we should use it on our own skills.
- The Agent Skills format is an open standard that Anthropic donated to the Agentic AI Foundation, so skills carry over to Codex, OpenCode and others.
- Community "self-improving-agent" skills (tessl, skills.sh, claudeskills.info) log errors and corrections to markdown and promote lessons to memory. One variant uses **hooks**, on the grounds that hooks always fire while skills only fire when the model chooses to (the README claims 50–80%; unverified). Scan any of them with SkillSpector before installing.

## Why my M8 and coat follows fell short, in these terms
- **No deterministic verifier.** I compared my renders to his frames by eye. Voyager and EvoSkill only work because they score every attempt. Fix: an automatic **silhouette / colour-region IoU score** between my render and his frame from the same camera. A follow isn't done until that score passes.
- **Lessons weren't compiled into a gated skill.** Notes piled up instead. Fix: after each tutorial, run a Reflector + Curator pass that only updates the skill when the score improved.
