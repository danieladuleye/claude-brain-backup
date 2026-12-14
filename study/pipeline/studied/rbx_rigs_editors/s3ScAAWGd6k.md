STUDIED 2026-12-14
# Eclipse Animator feature overview: keybinds, curves, Stretch, M-double, Master Control, and IK/FK
8:47 long, 30 fps. Silent on-screen-text showcase of Eclipse Animator's UI, curve editor, themes, IK/FK, and docking workflow.

## What the frames show
- **0:00–0:45:** opens Eclipse Rig Tools (avatar preview + R6/R15 spawner), starts a new animation, and shows **Dock Mode** (`0:40`) so the timeline stays neatly docked like Studio's editor; **`R`** does "Blender rotating".
- **0:59–2:28 (keyframe edit & curve view):** **`F2`** opens the keyframe edit menu (`Handle Type`: Free/Aligned/Automatic/Auto Clamped, `Interpolation Mode`: Constant/Linear/Bezier/Elastic/Bounce, `Easing Mode`: Automatic/Ease In/Out); opens the built-in curve graph right inside the timeline and shows **`Stretch Frames`** (`2:28`) for timing scaling.
- **3:04–3:40 (`M` to double / interpolate):** **"Select any keyframe and press M to double it"** (`3:04`), smoothing turns just like Moon Animator.
- **4:25–5:28 (themes, looping, non-rig objects):** showcases customizable themes (`Cosmic Flowers`, `AMOLED`, `Old Eclipse`), timeline loop toggle (`4:52`), and adding **any non-rig workspace object** (`5:10`–`5:28`, white cylinder animated alongside rig).
- **5:46–7:21 (`Master Control`, `Fill Frames`, and `IK / FK`):** adds **`Master Control`** (`5:46`) to move/rotate the whole rig root cleanly, uses **`Fill Frames`** (`6:04`), and demos live **`IK / FK`** posing (`7:21`, pinned limb targets with red IK pole/guide lines).

## Technique (my words)
1. **Eclipse key workflow differences from Moon Animator:** `F2` (keyframe/handle menu with full Bezier handle modes like Blender: Free/Aligned/Auto Clamped), `M` (double/smooth keyframes), `Master Control` (world root track), and built-in `IK / FK` switching on R6/R15 rigs.
2. **Use `Fill Frames` + `Handle Type = Auto Clamped`** to prevent overshoot bumps on held poses.

## What I take / fix
- **Eclipse's `IK / FK` + Blender-style Bezier handle types (`Auto Clamped` / `Free` / `Aligned`)** inside Studio bridges the main feature gap between Moon Animator and Blender.
