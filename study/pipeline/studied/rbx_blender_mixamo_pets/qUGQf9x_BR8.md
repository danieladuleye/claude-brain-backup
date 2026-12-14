STUDIED 2026-12-14
# Grow a Garden style blocky pet in Roblox Studio: stud resurface, RigEdit joints, Moon Animator walk/idle
10:21 long, 30 fps. Complete Studio-native pet creation tutorial building a blocky duck/chicken pet, rigging joints, animating walk + idle in Moon Animator, and wiring movement playback.

## What the frames show
- **0:00–2:42 (modeling & stud look):** shows finished blocky dog and duck/chicken pets (`0:00`), builds the chicken from colored Studio Parts (`1:16.5`), applies the **ReSurface plugin** for clean stud textures, groups into Unions per body part (`1:34.5–1:57`), and names every part (`Head`, `Torso`, `LeftWing`, `RightWing`, `LeftLeg`, `RightLeg`, `Tail`). Welds static eyes to `Head` and creates a transparent `HumanoidRootPart` matching `Torso` position and size (`2:19.5–2:42`).
- **3:00–4:48 (Edit Rig dot placement):** opens **Edit Rig** (`3:00`), connects `HumanoidRootPart -> Torso`, then `Torso -> Head / LeftWing / RightWing / Tail / LeftLeg / RightLeg`. **Drags every red joint dot strictly to the anatomical hinge seam** (`4:25.5–4:48`, e.g., hip socket at top of leg, shoulder at wing root, neck base) so limbs swing cleanly instead of floating out of the body.
- **5:10–6:36 (Humanoid setup & collision trap):** inserts `Humanoid`, sets **`CanCollide = false` on every part EXCEPT `Torso`** (`5:10.5`), tunes `HipHeight` so feet touch the grass, sets `Model.PrimaryPart = HumanoidRootPart`, and opens Moon Animator (`5:51.0`). Shows why joint dot placement matters (`6:13.5` close-up on leg hinge).
- **6:36–10:15 (walk, idle, and scripting):** animates a bouncy leg-swap walk with subtle head-look (`6:36.0`) and wing flap (`6:58.5`), plus an idle (`7:43.5`), exports via `Export Rigs`, adds `Animator` under `Humanoid`, publishes both IDs, puts `idle` and `run` `Animation` instances inside an `Animations` folder, wires the pet movement script, and hides the overhead tag with `Humanoid.DisplayDistanceType = None` (`9:58.5`).

## Technique (my words)
1. **Studio-native pet rig standard:** `HumanoidRootPart` (same size/pos as `Torso`, `PrimaryPart`), `CanCollide = false` on all limbs/head/wings (only `Torso` collides), static eyes welded to `Head`, and `DisplayDistanceType = None`.
2. **Seat Edit Rig dots on seams:** neck base, wing root, tail root, and top of legs — verified immediately in Moon Animator before writing keyframes.
3. **Secondary life on simple block pets:** adding subtle head rotation + wing flutter onto a simple 2-leg walk cycle makes blocky pets feel alive.

## What I take / fix
- **Matches our `roblox-pet-modelling` principles cleanly:** `DisplayDistanceType = None`, limbs `CanCollide = false`, joint pivots seated at seams, and layered head/wing secondary motion on walks.
