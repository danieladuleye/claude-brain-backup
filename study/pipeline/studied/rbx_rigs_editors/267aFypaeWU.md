STUDIED 2026-12-14
# Moon Animator crash course: hotkeys, onion skin, camera, easing, and multi-rig paste
12:07 long, 30 fps. Covers Moon Animator's core workflow from Character Inserter to multi-rig animation copying and Roblox export.

## What the frames show
- **0:00–0:55:** Character Inserter -> R6 preset or username import (`baki` avatar) -> `New Rig Animation`.
- **1:00–2:30 (keybinds & timeline):** `R` toggles **Position / Rotation** gizmo; `Shift+Y` undoes pose edits; double-click a rig to keyframe **all parts at once**; three-dots menu sets timeline length (default 5s) and FPS (`60` default, or `24` for punchy/choppy feel).
- **3:00–4:40 (copy/mirror & onion skin):** `Ctrl+C` -> `Ctrl+R` (reflect/mirror) -> `Ctrl+V` builds quick run cycles; **`B`** toggles **onion skin** outlines so you can trace jump arcs; middle-mouse drag pans the timeline.
- **5:00–6:45 (weight & anticipation):** demonstrates why arm-only punches look robotic — **"animate the torso first"** and swing the whole body + legs into an **anticipation wind-up** before the punch extends; over-exaggerate silhouette poses.
- **7:00–9:30 (recording & camera):** OBS window capture with Explorer/Toolbox hidden + Device Emulator set to `HD 1080` Actual Resolution + `Ctrl+H` to hide Moon UI. Adding a `Camera` track -> `7` opens keyframe properties for **FOV** (`50` = tight cinematic lens, `80` = wider, `120` = max) and `CFrame`; pressing **`M`** on a middle camera keyframe smooths the path; pressing **`7`** on rig keyframes opens **Easing Style + Direction** (`In` slow-start/fast-end vs `Out` fast-start/slow-end).
- **9:45–12:07 (export & multi-rig reuse):** `File -> Explore Rigs` creates `AnimSaves` inside the rig -> right-click -> `Save/Export -> Save to Roblox` to get the animation ID. To copy onto extra rigs: `Explore Rigs` on source rig -> select target rig -> `File -> Import` -> `Paste Keyframes`, then press **`2`** to select the rig track and offset/rotate (`Ctrl+R`) the whole animation in place.

## Technique (my words)
1. **Moon Animator essential hotkeys:** `R` (move/rotate), `B` (onion skin), `7` (easing/FOV properties), `M` (smooth camera middle key), `Ctrl+R` (reflect/mirror pose), `Ctrl+H` (hide UI for preview).
2. **Always key torso first + full-body anticipation:** isolated limb motion looks amateur; pull the torso and opposite leg back before any strike.
3. **Batch-populating background characters:** export `AnimSaves` once, `Paste Keyframes` onto extra rigs, then offset root track (`2`) rather than re-animating clones.

## What I take / fix
- **`Ctrl+R` pose reflection** + **double-click rig to key all parts** speeds up symmetric walk/run blocking dramatically in Moon Animator.
- **`M` smoothing on camera keyframes** + **50 FOV** is a clean default for Roblox showcase/trailer renders.
