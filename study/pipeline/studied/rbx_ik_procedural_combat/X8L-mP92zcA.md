STUDIED 2026-12-14
# R15 combat animations via AI pipelines: Unreal Fab retargeting and FreeMoCap 3-cam capture
6:36 (396.5s) long, 30 fps. Technical breakdown of two zero-hand-keyframing pipelines to get R15 sword/combo animations into Roblox using Unreal Engine Python export + Blender/Claude retargeting and FreeMoCap multi-camera mocap.

## What the frames show
- **0:00–1:21 (The problem & UE asset source):** showcases smooth R15 sword combat (`0:00.0`), notes you don't need custom rig skill to source animations, and pulls licensed 71-bone Unreal Mannequin combat packs from Fab.com (`1:07.5`) to target Roblox's `15 Parts` (`1:21.0`).
- **1:34–3:09 (Headless Unreal Python export + Claude retargeting):** runs `claude-export-clip.py` headless (`0 windows`, `1:34.5`) dumping `215 frames x 71 bones` JSON (`1:48.0`), maps `Arms + Legs` to point along the Unreal bones (`2:01.5`), forces **`1. Hand on the sword`** first (`2:15.0`) so grip tracks stay locked, runs automated sword-vs-torso collision checks cutting intersection frames from **`1,693 before`** down to 67 (`2:28.5–2:42.0`), and exports both body + weapon tracks (`3:09.0`).
- **3:36–5:51 (FreeMoCap custom move pipeline):** installs FreeMoCap (`3:49.5`), calibrates `2 or 3 cameras` using a `printed checkerboard` (`4:03.0`), switches detector to `MediaPipe` for `.blend`/`.fbx`/`.bvh` export (`4:43.5`), and maps capture dots onto Roblox R15 (`4:57.0–5:24.0`).
- **5:37–6:04 (Known FreeMoCap limits & summary):** flags straight-arm twist ambiguity (`5:37.0`), lack of dedicated weapon bone tracking, lowest-foot ground pinning + camera fps limits, concluding: **Unreal Engine if it exists, FreeMoCap if nobody has it** (`6:04.5`).

## Technique (my words)
1. **Constrain `hand on the sword` first, then run body-vs-blade collision cleanup:** retargeting limb orientations naively causes swords to slice through the rig's torso; fixing grip alignment and pruning penetration frames cleans combo data programmatically.
2. **Export the weapon track alongside the 15 R15 body parts:** keeps visual blade swing synced 1:1 with server hitbox evaluation.
3. **Switch FreeMoCap to `MediaPipe` before capturing:** required to export usable `.blend`/`.fbx`/`.bvh` joint data for retargeting.

## What I take / fix
- **Headless Unreal -> JSON -> Blender retargeting + intersection check** is a massive accelerator for R15 combat combos if licensed packs are available.
- When using mocap (`FreeMoCap`), expect manual elbow/wrist twist cleanup on straight punches/slashes and always pin the lowest foot to ground (`Y=0`).
