STUDIED 2026-12-14
# Roblox FPS viewmodel animation in Blender: RigEdit weapon joints, `FakeCamera` constraints, and HDRI lookdev
5:31 long, 30 fps. Visual step-by-step tutorial (`Quenzi`) taking a Roblox FPS pistol viewmodel from RigEdit Lite into Blender for first-person reload/equip animating and back.

## What the frames show
- **0:00–1:45 (Studio viewmodel rigging with `RigEdit Lite`):** rigs a Makarov pistol inside a viewmodel rig (`Arms`, `FakeCamera`, `MainHolder`, `Handle`, `Slide`, `Magazine`, `Bullet`, `Trigger`):
  - welds static bullets to `Magazine` (`Create Welds`), joints movable gun sub-parts (`Slide`, `Magazine`, `Trigger`) to `Handle` (`Create Joints`), parents the weapon model inside the viewmodel (removing any underscore prefix), and rigs weapon `Handle` to `Right Arm` (`1:39`).
- **1:52–3:09 (Blender import & `FakeCamera` constraint):** exports viewmodel via Roblox Blender Animations plugin, installs/opens the Blender add-on, imports the viewmodel, clicks `N -> Rbx Animations -> Rebuild Rig` (`2:46.5`), adds a Blender Camera (`FOV`), and adds **`Copy Location`** + **`Copy Rotation`** Bone Constraints targeting `Rig -> FakeCamera` (`3:09.0`, `Owner: World Space`).
- **3:31–5:28 (HDRI lighting, animating, & attach camera):** keys the pistol/arms in Pose Mode (`3:45`), loads an HDRI sky in `World -> Surface -> Environment Texture` (`4:07.5–4:16.5`) to check metallic reflections, animates reload (`4:52.5`), and uses `Camera Controls -> FakeCamera -> Attach Camera` (`5:15.0`) to preview true first-person FOV.

## Technique (my words)
1. **Include a `FakeCamera` bone inside FPS viewmodels:** binding Blender's Camera via `Copy Location` + `Copy Rotation` constraints to `FakeCamera` lets you animate camera kick/bob alongside weapon reloads and preview exact in-game framing.
2. **Joint moving gun parts (`Slide`, `Magazine`, `Trigger`), weld static bullets (`Create Welds`):** keeps the viewmodel bone tree clean in Blender.

## What I take / fix
- **`FakeCamera` + `Copy Location`/`Copy Rotation` constraints** is the standard FPS viewmodel camera-shake setup in Blender.
- Remember to **rename and place the gun Model inside the viewmodel before exporting** so `Rebuild Rig` picks up all weapon bones automatically.
