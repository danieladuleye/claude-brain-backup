---
tags: [roblox, field-tested, moc]
type: moc
updated: 2026-11-01
---

# Field-Tested Laws Index

29 notes from Claude's memory, added 2026-11-01: what real builds taught, mostly June to September 2026. Open only the note the task needs.

## How to read them

- **Evidence:** each note records where a finding came from. None was re-tested on import, and engine behavior may have changed since. Check the docs for anything drift-prone.
- **Precedence:** Daniel's current instruction beats these notes, and the rest of the vault beats them on general rules.
- **Playtests:** some notes suggest starting a playtest as a quick check. The standing rule is to ask Daniel first, every time.
- **Per-game detail:** place IDs and game names are examples. Current per-game state stays in Claude's memory.
- **Backticked names** such as `split-slimes` refer to Claude memory files that are not in the vault.

## Scripting and bugs

- [[Lua Scope and Rename Law]]: bugs that compile clean and fail silently.
- [[Timing and Input Laws]]: `os.clock` in replicated attributes, VehicleSeat axes, re-seat paths, invisible parts casting shadows.
- [[Human Code Style]]: no AI-looking code, no emojis in scripts, in-game text tone.
- [[Optimization Laws]]: where place bloat really hides.
- [[Gifting and Receipt Laws]]: gifted passes and the `ProcessReceipt` double grant on retry.

## NPCs, rigs and animation

- [[AI Anti-Flicker Laws]]: every AI threshold is a pair; dwell, windup, one decision variable.
- [[NPC Animation Law]]: the server writes intent, the client performs it.
- [[Rig Seating and Animation Laws]]: floating rigs, weight-0 tracks, R15 grips on R6.
- [[Tool Handle and Camera Handoff Laws]]: why blades detach silently on equip, and the 12.5-stud camera snap.

## Platforms and input

- [[Target All Platforms]]: console, VR and mobile, with mobile first.
- [[Console Mobile and VR Input Laws]]: PS5 vs Xbox glyphs, VR camera ownership, five silent breakages, what the MCP harness can't prove.

## UI

- [[UI Design Principles]]: why UI looks amateur vs designed; hierarchy, one hot-action color, the 8pt grid.
- [[UI Craft Laws]]: decal vs image IDs, UIGradient behavior, the first-UIScale trap, layout traps.
- [[Cartoony UI Recipe]]: the front-page style, and why pro buttons are 9-slice images.
- [[UI Scale Laws]]: Scale layout and deformation fixes. Read its current-rule line first.
- [[ViewportFrame 3D Preview Laws]]: lighting, framing and click coordinate mapping.
- [[Cross-Place GUI Transfer]]: moving GUIs between places when `import_rbxm` fails.

## Economy and growth

- [[Ultimate Success Formula]]: EXPLODE / LAST / EARN, the 67 laws and the decision checklist.
- [[Idle Economy Design and Testing]]: formulas and the four diagnostics, including the seesaw.
- [[Kick a Lucky Block Economy Laws]]: big starting numbers, a shallow ladder, upgrade cost anchored to item income.
- [[The Mutation Formula]]: loop fusion research. Dated market evidence.
- [[Launch and Sponsor Checklist]]: game-page rules and sponsor do's and don'ts. Community advice.

## World, camera and effects

- [[Building Doctrine]]: measured laws from the study places.
- [[Stud Ground Technique]]: blocky ground and two-layer water.
- [[Edit-Mode Parts Only]]: bake world geometry; scripts wire up what exists.
- [[Cutscene Direction Laws]]: lighting for a 360-degree camera, goal-lerp motion, debris drag.
- [[Guide Beam Recipe]]: the arrow points at `Attachment0`.

## Studio tooling

- [[Studio Edit Persistence Traps]]: which script writes survive a playtest stop, and `grep_scripts` false negatives.
- [[Studio MCP Reconnect]]: clearing the stale server on port 58741.

Related: [[Roblox Development Golden Rules]], [[Roblox Studio Agent Safety and MCP Workflow]], [[Responsive Roblox UI]], [[Roblox Game Design and LiveOps Operating System]].
