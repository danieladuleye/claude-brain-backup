---
tags: [research, skills, plugins, mcp, repos, gamedev]
status: candidates-not-installed
date: 2026-12-15
---
# Skill, plugin and MCP repos worth looking at (game dev, every engine)

Nothing below is installed. Every one is a candidate. Before installing anything, read the repo directly (stars, age, licence, last commit) and **scan it with SkillSpector** (memory `skill-security-scanning`). Star counts come from aggregator sites and they disagree with each other.

## Skill collections
| Repo | What it is | Why it matters to us |
|---|---|---|
| `anthropics/skills` | Anthropic's first-party skills | The reference for how a skill should be written |
| `gamedev-skills/awesome-gamedev-agent-skills` | About 66 version-pinned game-dev skills with a **master router** (engine × discipline × genre × workflow). Installs as a plugin marketplace: `/plugin marketplace add gamedev-skills/awesome-gamedev-agent-skills` | Its routing pattern is what our 40+ blender-/roblox- skills lack. Read it to see how they split by discipline. |
| `Donchitos/Claude-Code-Game-Studios` (MIT) | About 49 agents and 74 skills organised as a full studio: leads per engine and per discipline | Shows how to structure an "AI army". Good source of role definitions (art director, tech artist, QA). |
| `sickn33/antigravity-awesome-skills` | Huge mixed collection with a `game-development` skill | Large, so scan it carefully |
| `wshobson/agents` | Includes `godot-gdscript-patterns`, the most-installed Godot skill | Godot developers' sauce for scripting patterns |
| `greedychipmunk/agent-skills` | `roblox-game-development` | Compare with our roblox-sauce |
| `travisjneuman/.claude` | One game-development skill covering Unity, Unreal and Godot | |
| Jeffallan claude-skills | Game Developer skill with Unity C# and Unreal reference files | |
| `ComposioHQ/awesome-claude-skills`, `travisvn/awesome-claude-skills`, `BehiSecc/awesome-claude-skills`, `GetBindu/awesome-claude-code-and-skills` | General curated lists | |
| Skill directories | skills.sh, tessl.io registry, claudemarketplaces.com/best/skills/game-dev, skillselion.com/game-dev | Browse these for proven skills |

## Self-improvement skills and tools
- `sentient-agi/EvoSkill`: automatic skill evolution from failures; supports the Claude Code harness. See note 01.
- `gepa-ai/gepa` (also `dspy.GEPA`): evolves text components (skills, prompts) against a metric.
- Community "self-improving-agent" skills: log errors, promote lessons to memory, often driven by hooks. Some are listed on tessl and skills.sh.
- `anthropic-skills:skill-creator` (already installed): skill **evals and benchmarks**. **Use this on our own skills.**

## MCP servers by engine and tool
| Tool | Server | Notes |
|---|---|---|
| Blender | `ahujasid/blender-mcp`, about 22.6K stars | Had a **prompt-injection fix in June 2026**, so keep it updated. We already use one Blender MCP. |
| Unity | `CoplayDev/unity-mcp`, about 8.9K stars, about 268 tools | The most popular Unity server |
| Godot | `Coding-Solo/godot-mcp`; `IvanMurzak/Godot-MCP` for C# | |
| Unreal | `ChiR24/Unreal_mcp`, which is actively maintained; `IvanMurzak/Unreal-MCP` | |
| Roblox | official Roblox Studio MCP plus robloxstudio and studiosync | Already set up here |
| 3D generation | 3D AI Studio (remote): generates models and images | One roundup's advice: pair **one MCP that makes content** with **one that operates a tool** |
| 2D/painting | Krita MCP and PhotoCraft MCP, already set up here | |
| Unity's own explainer | [unity.com/blog/mcp-servers-game-development](https://unity.com/blog/mcp-servers-game-development) | |

Roundups to read again:
- [chatforest: game engine MCP servers](https://chatforest.com/reviews/game-engine-3d-development-mcp-servers/)
- [strayspark: Unreal vs Blender vs Godot MCP](https://www.strayspark.studio/blog/unreal-vs-blender-vs-godot-mcp-comparison-2026)
- [agentrank: best MCP for game dev](https://agentrank-site.pages.dev/blog/best-mcp-servers-game-dev/)
