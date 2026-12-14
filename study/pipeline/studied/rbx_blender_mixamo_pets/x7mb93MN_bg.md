STUDIED 2026-12-14
# Rigging a 4-legged cat in Blender with Rigify `Basic.Quadruped`: tail/neck snapping & symmetry
5:31 long, 30 fps. Focused Rigify quadruped tutorial covering exact metarig placement, X-symmetry, and fixing the two Rigify bone-disconnect errors before generating the control rig.

## What the frames show
- **0:00–1:16 (setup):** enables built-in `Rigify` in `Preferences -> Add-ons`, spawns `Shift+A -> Armature -> Rigify Meta-Rigs -> Basic.Quadruped`, enables **`Viewport Display -> In Front`** (`0:45`) so bones always show over the cat mesh, switches to side ortho view + `Tab` Edit Mode, enables **`X-Axis Mirror` symmetry** (`1:16`), and uses marquee box-select so paired front/back bones move together.
- **1:30–3:10 (the two Rigify traps & fixes):**
  1. **Tail-root disconnect (`2:24–3:00`):** moving the pelvis/tail root bone accidentally disconnects the tail chain (`"for the rig to work, these need to be in the exact same spot"`);
  2. **Neck/chest disconnect (`3:22–3:45`):** moving the neck bone detaches it from the spine top; fixes both cleanly with **`Shift+S -> Cursor to Selected`** on the target joint -> select disconnected bone tip -> **`Shift+S -> Selection to Cursor`** (`3:45`) so `Generate Rig` won't error!
- **3:54–5:28 (front check, `Generate Rig`, and binding):** verifies paw/ear alignment from front view (`3:54`), sets paw toes cleanly (`4:07`), clicks `Generate Rig` (`4:39` — spawns yellow/blue/green FK+IK Rigify control rig!), parents Mesh -> Shift-select Rig -> `Ctrl+P -> With Automatic Weights`, and tests neck/paw/tail posing (`5:01–5:28`).

## Technique (my words)
1. **Always check `Viewport Display -> In Front` + `X-Axis Mirror` + marquee select** before aligning a `Basic.Quadruped` metarig.
2. **Never break bone-chain connections at tail root or neck base:** if `Generate Rig` complains, snap the disconnected head/tail ball back onto its parent tip using **`Shift+S -> Cursor to Selected` -> `Selection to Cursor`**.

## What I take / fix
- **`Shift+S` snapping for tail-root / neck-base disconnects** is the #1 fix whenever Blender's `Rigify -> Generate Rig` throws `"Cannot connect chain"` errors on quadruped pets.
- **Remember `Viewport Display -> In Front`** when fitting rigs inside chunky pet meshes.
