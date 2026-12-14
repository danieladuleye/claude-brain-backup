STUDIED 2026-12-14
# Complete Blender R6 & R15 setup (2024+ Blender 4.x): drag-drop add-on, IK/FK toggles, and clipboard bake
11:20 long, 30 fps. Clean modern setup guide for Roblox R6 and R15 IK/FK rigs in Blender 4.x using `RBX Animations (Ultimate Edition)`.

## What the frames show
- **1:25–2:15 (modern Blender 4.x install):** downloads `RBX Animations` add-on `.zip` and **drags and drops it straight into Blender** to install, then installs the paired Roblox Studio `Blender Animations (Ultimate Edition)` plugin (restarts Studio).
- **2:37–5:19 (R6 IK/FK rig workflow):** opens the R6 `.blend` rig; in **`Pose Mode`**, limbs default to **IK control boxes** (`3:22`), with an `IK/FK` slider in the `N`-panel if you want single-bone FK rotation (`3:49`). Blocks a simple wave (`4:12–4:34`, copying frame `1` to the end frame and trimming unused keys), clicks **`Bake to Clipboard`** under `Rbx Animations` (`4:34`), opens an R6 dummy in Studio -> `Import from Clipboard` -> `Ctrl+V` (`4:57`), and uploads.
- **6:09–10:39 (R15 IK/FK rig workflow):** downloads the Blender 4.0+ R15 Blocky Rig (Gumroad), clicks `Allow` for rig UI Python scripts if prompted, and shows R15 **`Arm Properties` / `Leg Properties` FK-IK switches** in the `N`-panel (`0.0` vs `1.0` switches between box IK targets and circular FK rotation rings, `6:54–8:33`). Keys a wave (`9:54`), bakes to clipboard, and imports onto an R15 avatar in Studio (`9:13–9:36`).
- **10:39–11:01 (Blender beginner tip):** stresses that **Blender is strictly context-sensitive** to both active selection (`Mesh` vs `Armature` vs `Nothing`) and mouse cursor location (right-click in Timeline vs 3D Viewport).

## Technique (my words)
1. **Use pre-built IK/FK R6 & R15 `.blend` community rigs + `Bake to Clipboard`:** skips rebuilding armatures every project and gives instant IK feet/hands with one-slider FK switching when you need clean shoulder arcs.
2. **Match first and last keyframes on loops and trim unused end frames** before hitting `Bake to Clipboard`.

## What I take / fix
- **Knowing the R15 rig's `Arm/Leg Properties` FK-IK toggle (`N`-panel)** solves the common "why won't these arm rings rotate?" confusion on downloaded Roblox Blender rigs.
- Remember Blender 4.x supports **drag-and-drop `.zip` add-on installation** right into the viewport.
