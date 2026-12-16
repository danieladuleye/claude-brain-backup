---
tags: [security, skills, intake]
status: findings
date: 2026-12-15
---
# Repo intake and SkillSpector scan (2026-12-15)

## Downloaded
16 repos were shallow-cloned to `C:/Users/Eriol/AI Intake/repos_2026-12-15/`, about 1 GB in total. **Nothing is installed or executed.**

| Repo | MB | Skills |
|---|---|---|
| anthropics/skills | 16 | 20 |
| gamedev-skills/awesome-gamedev-agent-skills | 14 | 83 |
| Donchitos/Claude-Code-Game-Studios | 10 | 78 |
| sentient-agi/EvoSkill | 12 | 4 |
| gepa-ai/gepa | 73 | 1 |
| wshobson/agents | 11 | 186 |
| greedychipmunk/agent-skills | 3 | 43 |
| ComposioHQ/awesome-claude-skills | 15 | 864 |
| travisvn/awesome-claude-skills | 0.1 | list only |
| UCSB-NLP-Chang/video_demo | 10 | research code |
| Fugtemypt123/VIGA-release | 122 | research code |
| sickn33/antigravity-awesome-skills | 557 | 12,057 |
| CoplayDev/unity-mcp | 39 | 4 |
| Coding-Solo/godot-mcp | 0.2 | MCP |
| ChiR24/Unreal_mcp | 167 | MCP |
| ahujasid/blender-mcp | 5 | MCP |

## Scan method
`skillspector scan <skill dir> --no-llm --format json` was run once per skill. Scanning a whole repo with `--recursive` hangs, and `--output` is unsupported on Windows, so the output goes to stdout. Results are in `C:/Users/Eriol/AI Intake/scans_2026-12-15/summary.csv`.

Scanned so far: 233 skills from the game-dev-relevant repos (Game Studios, gamedev-skills, anthropics, greedychipmunk, EvoSkill, unity-mcp, gepa).

| Repo | SAFE | CAUTION | DO_NOT_INSTALL | no result |
|---|---|---|---|---|
| Game Studios | 51 | 23 | 4 | 0 |
| gamedev-skills | 70 | 9 | 1 | 3 |
| anthropics/skills | 7 | 7 | 2 | 4 |
| greedychipmunk | 22 | 9 | 11 | 1 |
| EvoSkill | 2 | 2 | 0 | 0 |
| unity-mcp | 2 | 0 | 1 | 1 |
| gepa | 0 | 0 | 0 | 1 |

## Reading the results
- The static mode is **heuristic and noisy**. It flags Anthropic's own `skill-creator` and `mcp-builder` as DO_NOT_INSTALL, for "data exfiltration" and "privilege escalation". Those skills legitimately run scripts and network tools. So a flag means **read it before installing**, not that it's malware. A CLEAN result doesn't prove safety either.
- Real risk signals worth a manual read:
  - "Prompt Injection" (Game Studios `qa-plan`)
  - "Memory Poisoning" (`angularjs-unit-test`)
  - "Supply Chain" (`datadog`)
  - "System Prompt Leakage" (`ebitengine-game`)
- DevOps skills (kubectl, terraform, helm, docker) score high because they run privileged commands. They're irrelevant to us anyway.

## Recommendation (needs Daniel's OK before installing anything)
**Install candidates:** SAFE, and useful to us, all from `gamedev-skills`:
- `game-feel`
- `game-ui-ux`
- `level-design`
- `audio-design`
- `camera-systems`
- `game-visuals`
- `shader-programming`
- `procedural-gen`
- `physics-tuning`
- `ai-behavior-trees-utility-ai`
- `save-systems`
- `input-systems`
- `dialogue-systems`
- `prototype-fast`
- the godot/unity/unreal/web engine skills, if we work in those engines

Our `roblox-*` engine skills already came from this same repo.

**Read, don't install:** the Game Studios production skills. They depend on the repo's own hooks and `yaml-helper.sh`, and assume its folder layout. Mine them for ideas: `skill-improve`/`skill-test` (a test-fix-retest loop; keep a change only if the score rises), `playtest-report`, `art-bible`, `balance-check`.

**Not now:** sickn33 (12k skills, mostly generic) and ComposioHQ (864 SaaS connectors). Out of scope.

**Next:** scan the fwjelaa plugin's 25 skills and hooks. The hooks run on every Luau file write, so that scan gets a manual review.

## fwjelaa plugin scan (25 skills plus the hook): manual review done
- **18 SAFE, 4 CAUTION** (blender-modeling, systems, trend-game, ui: heuristic "analysis-evasion" or "prompt leakage" flags with no matching code), **2 DO_NOT_INSTALL** (make-anim, make-model) and 1 with no result (make-map).
- I read the flagged code myself. It is benign:
  - `subprocess.run` launches Blender headless (`-b --factory-startup`) or `py -I`.
  - `exec` runs the kit's own local build scripts.
  - `serve.py` serves on 127.0.0.1 only.
  - `upload.py` and `upload_asset.py` post to the official `apis.roblox.com/assets/v1` with the user's Open Cloud key, and only when asked. **Uploading still needs Daniel's explicit OK each time.**
- **Hook** (`PostToolUse` on Write/Edit): a PowerShell or sh linter that pattern-matches Luau for Roblox mistakes. No network, no deletes, no `iex`, no downloads. It runs `-ExecutionPolicy Bypass` on its own script only.
- **Verdict:** OK to install as a plugin (marketplace `file:///.../fwjelaa`) once Daniel approves. Its knowledge base is already in the vault under `80 - Imported Libraries/fwjelaa vault`.
