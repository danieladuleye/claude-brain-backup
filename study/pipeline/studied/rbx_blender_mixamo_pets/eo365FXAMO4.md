STUDIED 2026-12-14
# Modern Blender 5 + RBXMonkey R6 animation workflow (bake to file/clipboard + Studio primary-part fix)
6:31 long, 30 fps. Clean Blender 5.1 tutorial using `RBXMonkey` add-on + Studio plugin to animate R6 rigs and import back to Roblox Studio.

## What the frames show
- **0:09–1:16 (Blender 5 install):** downloads `RBXMonkey - Roblox Importer/Exporter` + Studio plugin + starter R6 rig `.blend`. In Blender 5 (`Edit -> Preferences -> Extensions -> Install from Disk`), installs `RBXMonkey` (`1:03`).
- **1:30–3:04 (posing & `Bake to File`):** opens the pre-rigged color-coded R6 `.blend` (`FRONT / F / L / R`), switches Armature to `Pose Mode`, keys a slide animation in Dope Sheet, opens **`N -> RBX Monkey`** (`2:51`), checks `Full Range Bake`, and clicks **`Save to File`** (`cool_slide.rbxanim`, or `Bake (Clipboard)`).
- **3:18–5:19 (RBXMonkey Studio import):** installs `RBXMonkey - Blender Animations` plugin in Studio, spawns the included R6 rig, clicks **`Import Animation from Files`** (`4:25.5`), previews Loop (`4:39`), clicks `Upload Animation to Roblox` (`4:52.5`), and verifies all keyframes appear cleanly inside Studio's Clip Editor (`5:19.5`).
- **5:33–6:27 (fixing stock Roblox Avatar Builder R6 rigs):** demonstrates two orange warnings when using a default Studio R6 dummy instead of the download rig:
  1. `"PrimaryPart is Head"` -> change `Rig.PrimaryPart = HumanoidRootPart`, toggle plugin off/on;
  2. `"PrimaryPart isn't anchored"` -> set `HumanoidRootPart.Anchored = true` during import, toggle plugin off/on, then **unanchor `HumanoidRootPart` afterward** before playtesting!

## Technique (my words)
1. **`RBXMonkey` works cleanly in Blender 5.x** (`Extensions -> Install from Disk`) and supports `.rbxanim` file export as well as clipboard baking.
2. **Stock Studio R6 dummy prep for `RBXMonkey`:** set `PrimaryPart = HumanoidRootPart` + temporarily `Anchored = true` on `HumanoidRootPart` (toggle plugin to refresh), then unanchor before runtime.

## What I take / fix
- **Using `Bake -> Save to File` (`.rbxanim`)** is cleaner and less error-prone than overwriting the system clipboard on long sessions.
- Always double-check `PrimaryPart = HumanoidRootPart` + temporary anchor when importing onto stock Studio R6 rigs.
