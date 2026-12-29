# claude-brain-backup

Persistent knowledge base, Roblox game-design research, asset pipelines, and restore point for Daniel's AI-assisted Roblox development workflow.

## Repository Structure

| Directory | Contents |
|---|---|
| `research/` | Structured video studies, market scans, game-design teardowns, and live-ops playbooks |
| `vault/` | Mirror of the **Roblox Sauce** Obsidian vault (design rules, research inbox, reference notes) |
| `memory/` | Persistent AI memory & rule index (`MEMORY.md`) |
| `skills/` | Custom workflow & domain skills (synced alongside `claude-skills-backup`) |
| `study/` & `study_pipeline/` | Video-study scripts, R6 animation research, and Krita/Blender study notes |
| `figma_ui/` & `figma_vectors_1to1/` | Roblox UI style studies, Figma-to-Studio layout specs, and 1:1 vector assets |
| `blender_animals/`, `cars/`, `clothing/`, `structures/`, `ugc/`, `vfx/` | 3D modeling, rigging, PBR texturing, and asset QA pipelines |
| `tools/` | Sync, inspection, and pipeline helper scripts |
| `CLAUDE.md` | Global workspace rules and conventions |

## Recent Research Highlights

- **`research/video_study_2026-12-28/VIDEO_STUDY.md`** — Frame-by-frame & transcript teardown of 12 Roblox dev videos (idea selection, 5 Levels of Market Sophistication, PTR vs. bounce rate, 5 retention locks, 100/1K/10K CCU real payout dashboards, post-ad retention math, and 7 AI-game pitfalls).
- **`research/video_study_2026-12-28/DEEP_RESEARCH_2026-12-29.md`** — Full-stack reference covering VS Code + Rojo + Claude Code + CI/CD, game-agnostic Luau services, `buffer` remotes & anti-exploit, consumables monetization, Unified Lighting & Atmosphere, Blender R6/R15 animation, Cycles GFX + Mist/AO compositing, and mechanical audio design.
- **`research/live_ops_playbook_2026-12-26/`** — Live-ops cadence, events, and retention playbook.
- **`research/market_study_2026-12-25/`** — Genre saturation and market opportunity scans.
- **`research/game_design_learning_2026-12-19/`** — 53-video game design synthesis (`LEARNING.md`) and core rules.

## Syncing

Run `sync.ps1 "commit message"` to mirror local state, commit, and push, or `git add <specific-files>` for targeted research updates.
