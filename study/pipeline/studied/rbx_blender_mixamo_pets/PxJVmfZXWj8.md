STUDIED 2026-12-14
# Sketchfab model -> Mixamo auto-rig -> Roblox Studio `AnimationController` playback in 3 minutes
2:51 long, 30 fps. Fast beginner walkthrough showing how to make any Sketchfab `.fbx` NPC/prop dance in Roblox Studio without a `Humanoid`.

## What the frames show
- **0:00–0:27 (Sketchfab):** downloads a rigged/unrigged `.fbx` character model from Sketchfab (`Donald Trump`).
- **0:31.5–1:07.5 (Mixamo):** uploads `.fbx` to `mixamo.com`, picks a silly dance animation, and downloads `.fbx` (`With Skin`, 30 fps).
- **1:12.0–2:10.5 (Studio Import 3D + Animation Editor):** uses `Import 3D` in Roblox Studio to bring in the animated `.fbx`, scales the imported rig down to Roblox proportions (`1:25.5`–`1:34.5`), opens Studio's Animation Editor on it -> `... -> Import -> From FBX Animation`, selects the same `.fbx`, previews, and publishes to Roblox (`2:06.0`) to copy the `AnimationId`.
- **2:15.0–2:46.5 (`AnimationController` setup):** creates an `Animation` instance inside the model's `AnimationController`, pastes the `AnimationId`, and runs a short loader script inside `AnimationController` so the NPC loops the dance in Play mode (`2:46.5`).

## Technique (my words)
1. **Single-FBX double duty:** downloading a Mixamo clip `With Skin` gives you *both* the `Import 3D` mesh/bone rig *and* the `From FBX Animation` clip in one file.
2. **Use `AnimationController` for background NPCs/dancers:** skips Humanoid physics/nameplates entirely while still driving full skeletal animations.

## What I take / fix
- Quickest 3-minute way to drop dancing/animated background NPCs into a Roblox lobby using Sketchfab + Mixamo + `AnimationController`.
