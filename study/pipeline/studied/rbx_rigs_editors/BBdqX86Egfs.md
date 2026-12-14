STUDIED 2026-12-14
# Custom character rigging in RigEdit Lite: root setup, 0.25 step, and fixing neck snap
4:53 long, 30 fps. Step-by-step RigEdit Lite tutorial covering model hierarchy, `HumanoidRootPart` sizing/orientation, PrimaryPart, joint placement, and troubleshooting misplaced pivots.

## What the frames show
- **0:00–1:25 (character assembly & `HumanoidRootPart`):** groups custom parts (`Head`, `Left Eye`, `Right Eye`, `Left Hand`, `RightHand`, `LeftFoot`, `RightFoot`, `LowerTorso`, `UpperTorso`) into a `Rig` Model. Inserts a new Part, resizes it to match the character center, sets `HumanoidRootPart` `CFrame` to match the torso center, and sets **`Rig.PrimaryPart = HumanoidRootPart`** (`3:14` — white selection outline appears at the center).
- **1:50–3:10 (root joint + step setting):** opens **RigEdit Lite**, clicks `HumanoidRootPart` -> `LowerTorso` -> `Create Joints`, then `LowerTorso` -> `UpperTorso` -> `Create Joints`. At `3:35`: **"I recommend setting the step to 0.25"** for precise joint-ball placement.
- **3:15–3:40 (neck snapping bug & fix):** demonstrates rotating the head in Moon Animator only to watch the head orbit wildly ("neck snapping") because the `Neck` joint pivot was placed at the torso center instead of the base of the neck. Fixes it in RigEdit Lite -> `Joints: Edit` -> moves the joint handle up to the collar/neck seam.
- **3:45–4:35 (remaining joints & verification):** connects `UpperTorso -> Left Hand / RightHand / Head`, `LowerTorso -> LeftFoot / RightFoot`, `Head -> Left Eye / Right Eye` with joints seated at actual hinge seams, then checks **"move to the side to check if there's any misplacements"** (`4:05`) by rotating limbs in Moon Animator (`4:20` — **"No more neck snapping!"**).

## Technique (my words)
1. **Strict root checklist before rigging:** add `HumanoidRootPart`, align its `CFrame` to the torso center, set `Model.PrimaryPart = HumanoidRootPart` (confirm the white center outline).
2. **Place joints at hinges, not part centers:** set RigEdit `Step = 0.25` and drag each joint dot (`Joints: Edit`) to the actual shoulder/hip/neck seam so limbs don't orbit or detach when rotated.
3. **Test-rotate every joint immediately** in Moon Animator or Animation Editor before calling a rig finished.

## What I take / fix
- **"Neck snapping" = joint pivot left at default center.** Whenever a custom pet head, ear, or tail orbits weirdly on rotation, open RigEdit `Joints: Edit` at `0.25` step and move the Motor6D pivot to the seam.
