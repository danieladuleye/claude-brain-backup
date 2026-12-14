STUDIED 2026-12-14
# Smooth R6 Blender render rigs + Roblox animation export/import + `Bone` parenting UGC accessories
5:38 long, 30 fps. Two-part guide covering (1) exporting Blender animations to Roblox rigs and (2) setting up beveled "Smooth R6" Blender rigs with avatar textures and Pose-Mode accessory parenting for thumbnails/renders.

## What the frames show
- **0:45–2:28 (Blender -> Studio animation bridge):** extracts and installs `RBX_Animation_Exporter` in Blender (`N -> RBLX Animation`), animates a normal R6 rig (`Warn: Smooth R6 rigs do NOT export back to Roblox Studio!`), clicks `Export Animation` (copies to clipboard), and uses the Studio companion plugin **`Import Animation from Clipboard` -> `Export Animation`**.
- **3:36–4:43 (Smooth R6 render rig setup):** installs `Roblox Starter Rigs (Blender 3.4+)`, exports player avatar from Studio via right-click -> `Export Selection` (`.obj`), swaps the Smooth R6 rig's `Head`/`Body` shader nodes with the exported `.png` texture + HD face pack (warns **R6 textures only, R15 textures break UVs**), then `File -> Import -> Wavefront OBJ` with **`Split by Group` checked** (`4:21`), centers via `Set Origin -> Geometry to Origin`, and deletes the blocky OBJ body parts leaving only UGC hats/wings/gear.
- **4:57–5:19 (`Bone` parenting UGC + fly cam):** selects Armature -> switches to **`Pose Mode`**, selects a UGC accessory -> `Shift`-selects target bone (e.g., `Head`) -> **`Ctrl+P -> Bone`** (`5:06`), repeats for all accessories, presses `Shift+A -> Camera`, uses **`Shift+~` (backtick) to fly-navigate** (`5:19.5`), and renders.

## Technique (my words)
1. **Smooth R6 rigs = renders/GFX only; normal R6 rigs = in-game animations:** never build in-game Roblox animations on a subdivided/beveled render rig.
2. **Clean UGC attachment in Blender:** import avatar `.obj` with **`Split by Group` ON**, delete the dummy body meshes, then `Pose Mode -> Select Accessory -> Shift+Select Bone -> Ctrl+P -> Bone` so hats/backpacks track animations rigidly without skin weights.

## What I take / fix
- **`Split by Group` on `.obj` import + `Ctrl+P -> Bone` in Pose Mode** is the fastest way to attach Roblox UGC accessories to a render rig for thumbnails and icons.
- **`Shift + ~` (fly navigation)** makes framing Blender GFX cameras effortless.
