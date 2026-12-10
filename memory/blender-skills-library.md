---
name: blender-skills-library
description: 2026-11-15 haul of every GitHub Blender/modelling agent skill (36 repos) at C:\Users\Eriol\blender-skills-library; 34 installed globally; the blender-library router skill and the house quality-gate workflow.
metadata:
  node_type: memory
  type: reference
  originSessionId: a62aa7d6-74e5-45b2-8dac-5f29dddedc82
  modified: 2026-11-16T04:45:27.478Z
---

Library: `C:\Users\Eriol\blender-skills-library` (INDEX.md lists all 819 SKILL.md files). Installed in `~/.claude/skills`: EL4CTEO's 28 `blender-*` skills, hybrid-creature-modeling, roblox-blender-export, roblox-blender-modelling, blender-lpm-skill, concept-target-visual-gate, and `blender-library` (the router and house workflow). Vault note: `Markdown\09 - Blender\Blender Skills Library (GitHub haul 2026-11-15).md`.

**Why:** Daniel saw the Net a Fish dev making fish that are fully Claude-made, rigged and under 5k tris, and wanted every md file that helps.
**How to apply:** for modelling, start with the installed skills, then grep the library INDEX. Every model goes through a self-check, then a fresh subagent review, three cycles at most. Write lessons into the vault right away. Related: [[roblox-building-doctrine]], [[modelling-scope-and-joins]], [[custom-materials-and-blockouts]].

**Live window:** the 4.5 bridge add-on speaks newline-JSON `python.execute` on 9876, so the official Blender MCP tools time out against it. Drive the open window with `Assets\03 Blender and 3D\tools\blender_live.py` (Daniel wants all modelling done visibly in the open window). First test asset: Coral Snapper fish in `03 Blender and 3D\TestFish`; lessons are in vault `09 - Blender\Test Fish - Coral Snapper (lessons 2026-11-15).md`. Daniel: "good first try", wants anims more alive, and every style and subject, not just animals.

**Props Set 01 (2026-11-18):** AK, Glock, RPG-7, hammer, shovel and 3 reef formations, in `Assets\03 Blender and 3D\Props Set 01`. Claude works in its OWN Blender 5.3 (`%USERPROFILE%\Apps\Blender\5.3.0`, launched with `tools\claude_bridge.py`, port 9877, driven by `tools\claude_live.py`). Codex owns the 4.5 window and its own files, so never touch them. Measure refs with `tools\measure_ref.py`, review with `render_review.py` (6 angles + clay), export with `export_roblox.py` (Emission colour bake + normal/rough/metal maps). Lessons are in vault `08 - 3D Modeling\Props Set 01 ... (lessons 2026-11-18).md`. The shared Codex/Claude hub is `Assets\SHARED_CREATIVE_WORKFLOW.md`; read it first.

**Treasure Chest (2026-11-26):** my first rigged and animated stylized prop, in `Assets\03 Blender and 3D\Treasure Chest`. It was built in my own Blender 5.3 over the 9877 bridge (launch: `blender.exe --python tools\claude_bridge.py`).
- Uses one palette PNG for all colours, a Root and Lid rig, and ChestOpen and ChestIdle actions.
- QA passed. Studio import is untested.
- Lessons are in vault `08 - 3D Modeling\Treasure Chest - stylized rigged prop (lessons 2026-11-26).md`: Standard view transform, sRGB palette, parameter-name collisions, hidden collections skip their modifiers.
