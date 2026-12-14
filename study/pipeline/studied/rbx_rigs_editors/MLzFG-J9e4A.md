STUDIED 2026-12-14
# Custom character rigging checklist in RigEdit Lite (4 non-negotiable rules)
4:38 long, 30 fps. Short rigging guide for custom characters (shows a legless stylized avatar) built around 4 explicit RigEdit rules.

## What the frames show
- **0:00–0:45 (grouping & RigEdit):** groups all character parts (`Ctrl+G`), renames the Model so Moon Animator doesn't collide on `Dummy`, and opens `RigEdit Lite` (notes Pro or Lite both work).
- **0:45–1:55 (the 4 Rigging Reminders slide):**
  1. **Set `Model.PrimaryPart = HumanoidRootPart`**;
  2. **Anchor `HumanoidRootPart`** (`Anchored = true`) so parts like Torso move cleanly around a stable root in editors (or unanchor for in-game Humanoid rigs);
  3. **The rest of the character parts must NOT be anchored** (`Anchored = false`);
  4. **Connect `HumanoidRootPart` -> `Torso` with a joint** (most common forgotten joint).
- **2:10–3:10 (naming & Motor6D wiring):** names every part by role (`Torso`, `Head`, `LeftArm`, `RightArm`), clicks `HumanoidRootPart`, holds `Ctrl` on `Torso`, clicks `Create Joints`, then repeats `Torso -> Arms / Head`.
- **3:18 (mesh optimization tip):** **"Try turning stuff that would contain a lot of parts, such as hair, into meshes with Blender"** before rigging so you aren't wiring 30 tiny hair parts to the head.
- **3:36–4:15:** opens Moon Animator and tests posing arms/head/torso to verify no parts stay stuck or detach.

## Technique (my words)
1. **4-point pre-flight check:** `PrimaryPart = HumanoidRootPart`, only `HumanoidRootPart` anchored (when testing/static), all limbs unanchored, and `HumanoidRootPart -> Torso` joint actually created.
2. **Collapse multi-part hair/accessories into single meshes in Blender** before bringing them into Studio for rigging — saves dozens of useless Motor6Ds or welds.

## What I take / fix
- Keeping that **4-point checklist** in mind instantly catches the two classic "why won't my custom rig animate?" bugs: forgot `HumanoidRootPart -> Torso` joint, or left a limb `Anchored = true`.
