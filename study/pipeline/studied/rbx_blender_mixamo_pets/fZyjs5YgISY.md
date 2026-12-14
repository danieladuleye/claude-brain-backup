STUDIED 2026-12-14
# Importing Mixamo Roomba dance onto an anchored Roblox dummy NPC (`AnimationController`)
5:51 long, 30 fps. Short Mixamo -> `Import 3D` -> `AnimationController` tutorial for stationary/dancing background NPCs.

## What the frames show
- **0:09–0:45:** downloads a Mixamo animation (`Roomba Dancing`, `With Skin`, 30 fps `.fbx`) applied to a pre-uploaded Roblox dummy.
- **0:58.5–2:33 (Studio `Import 3D` + Animation Editor):** clicks `Import 3D` (`Rig Type = Custom`, `0:58.5`), places the imported dummy, opens `Clip Editor` -> `... -> Import -> From FBX Animation` (`1:57.0`), loads the same `.fbx`, previews, and publishes to Roblox (`3:31.5–4:07.0`).
- **4:34.5–5:33 (`AnimationController` + `Anchored` fix):** adds `Animator` and `Animation` under `AnimationController`, pastes the published ID, and runs a playback script (`4:43.5`). On first Play test (`5:33.0`), the unanchored dummy falls straight through/onto the floor — fixes by **selecting the dummy Model and clicking `Anchor`** (`5:46.5`) so the Roomba dance loops in place.

## Technique (my words)
1. **Static looping NPCs (`AnimationController`) need `Anchored = true`** on the root/model so gravity doesn't knock them over (unlike `Humanoid` rigs, `AnimationController` applies no upright balancing forces).

## What I take / fix
- Whenever an `AnimationController`-driven shopkeeper, pet stand, or lobby NPC flops onto the floor on Play, anchor its root part.
