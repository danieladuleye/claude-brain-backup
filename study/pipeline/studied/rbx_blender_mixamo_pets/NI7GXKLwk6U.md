STUDIED 2026-12-14
# Importing Blender custom-rigged mecha animations to Roblox: 24 fps, `Simplify = 0`, and scale matching
38:27 long, 30 fps. Deep-dive production guide for custom non-humanoid Blender IK rigs (mecha) exported via `.fbx` into Roblox Studio, covering frame rates, IK foot sliding, and root-bone floating.

## What the frames show
- **0:00–7:30 (rig & 24 fps rule):** adds a small-influence neck/head look-at IK bone (`7:57`) for subtle tracking. Advises **animating at `24 FPS`** (not 60 FPS) for Roblox games: Studio bakes every frame on import, so 60 FPS triples keyframe count and game lag (`10:00–13:00`). Reminds that **Roblox ignores bone Scale keys**, so stick to Location/Rotation.
- **13:57–21:09 (animating & looping):** keeps a clean `Base` 1-frame pose action (`13:57`) and duplicates it for new clips (`LookAround_24`, clicking the **Fake User shield** so Blender doesn't purge unused Actions!). Enables Auto Keying, adds a breakdown arc when turning the head (never straight A->B), and uses **`Shift+E -> Make Cyclic (F-Modifier)`** (`19:00`) or `Object -> Animation -> Bake Action` (`Pose`, `Frame Step = 1`) when Studio interpolation differs.
- **24:45–29:37 (critical FBX export settings):**
  - `Object Types`: **`Armature` ONLY** (never export Mesh with animation-only FBX);
  - `Armature`: **uncheck `Add Leaf Bones`**;
  - `Animation`: **uncheck `NLA Strips` and `All Actions`**, **`Sampling Rate = 1`**, and **`Simplify = 0.0`** (`26:01`) — warns that `Simplify > 0` deletes subtle IK counter-keys and **causes planted IK feet to jitter/slide on the floor** in Roblox!
- **30:49–37:00 (Studio import, scale matching, & floating root fix):**
  - When Studio asks `"Import animation based on FBX model or Selected?"`, **always choose `Selected`** (`33:13`).
  - If you scaled down an oversized Blender mesh inside Studio, copy that scale factor and re-export matching FBX scale (`34:25`) so IK feet lock with zero shake.
  - If re-exporting at custom scale lifts the root bone and makes the rig float (`35:37`), either place the rig's origin/root at the hip (outside the bottom bounding box) or tune `Humanoid.HipHeight` / `LinearVelocity` attachment height.

## Technique (my words)
1. **Roblox custom-rig `.fbx` export checklist:** `24 FPS`, `Armature` only, **`Add Leaf Bones` OFF**, **`NLA Strips` OFF**, **`All Actions` OFF**, **`Simplify = 0`**, and click Fake User shield on every Action in Blender.
2. **Never let `Simplify` stay at `1.0` on IK rigs:** `Simplify = 0` preserves exact per-frame foot locking so planted feet don't vibrate in Studio.
3. **Always pick `Selected` (not `FBX`)** in Studio's FBX animation import prompt.

## What I take / fix
- **`Simplify = 0` + `Add Leaf Bones = OFF` + `All Actions = OFF` + `24 FPS`** is the exact Blender FBX export preset to stop IK foot-shake and multi-action mixups in Roblox Studio.
- **Keep a `Base` rest Action with Fake User enabled** so every combat/idle clip starts and returns to an identical neutral pose.
