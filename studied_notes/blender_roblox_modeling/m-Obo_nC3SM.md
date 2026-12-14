STUDIED 2026-12-14
# Custom Cartoon Cat Rig in Blender (`Joey Carlino`): `Alt` bone roll, 2-bone IK + Pole, and `Shrinkwrap` eyelids
59:26 (3566.2s) long, 30 fps. Complete intermediate Blender rigging walkthrough building a stylized cartoon cat armature with clean bone rolls, IK limbs, facial sliders, and surface-hugging eyelids/brows.

## What the frames show
- **0:02–0:20 (Rig skeleton & consistent `Alt` Bone Roll):** fits deform bones to limbs/clothing (`Alt+S` shells at `08:57.3`), fixes joint bend orientations consistently across fingers/limbs using **`Alt` + Bone Roll** in Edit Mode (`11:11–13:25`), batch-renames bones (`Ctrl+F2`), auto-names `.L`/`.R`, and runs **`Symmetrize`** (`20:08.9`).
- **0:29–0:38 (2-bone Arm/Leg IK & Poles):** builds foot/hand `IK` constraints (`Chain Length = 2`), extrudes knee/elbow Pole targets (`E -> Y`, clears parent with **`Alt+P`**, `29:06.2–33:49.2`), and wires Root bone hierarchy (`35:49.2–38:03.5`).
- **0:40–0:58 (Weights cleanup & `Shrinkwrap` face bones):** binds with Automatic Weights then isolates whisker/ear/neck leaks via Weight Paint masking (`40:17–44:46.5`), and rigs floating eyes/brows/eyelids (`49:15.2–53:43.8`) using a **`Shrinkwrap`** bone constraint (`Align to Normal` = Y) followed by **`Apply Selected as Rest Pose`**.

## Technique (my words)
1. **Standardize Edit-Mode bone axes + `Alt+Roll` across all fingers/limbs BEFORE adding constraints or symmetrizing:** makes curling a whole hand or bending knees work cleanly along one local axis (`X` or `Z`).
2. **Always `Alt+P` clear parent on IK Pole targets (or parent to Root/Foot instead of the IK shin/forearm):** a pole parented to its own IK chain creates instant dependency-graph jitter loops.
3. **Drive stylized floating eyebrows/mouths/eyelids over spherical heads with `Shrinkwrap` bone constraints (`Align to Normal`) + `Apply as Rest Pose`:** keeps cartoon facial parts gliding flush across curved eyes without clipping inside the eyeball.

## What I take / fix
- **`Shrinkwrap` bone constraint + `Align to Normal`** is a killer rigging trick for floating cartoon brows, pupils, and stickers on rounded stylized Roblox/Brainrot heads.
- Remember **`Ctrl+F2` batch rename + `Names -> Auto-Name Left/Right` + `Symmetrize`** saves huge rigging setup time.
