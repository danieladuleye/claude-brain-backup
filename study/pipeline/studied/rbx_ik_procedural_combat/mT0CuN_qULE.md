STUDIED 2026-12-14
# R6 & R15 IK in Moon Animator via `IK Rig Plugin`: posing leg poles and converting back
1:00 (60.0s) long, 60 fps. Short workflow guide adding real-time IK pinning to R6 and R15 rigs inside Moon Animator using the free `IK Rig Plugin`.

## What the frames show
- **0:00–0:27 (`IK Rig Plugin` install & setup):** highlights R6 leg-slipping pain (`0:00.0`), opens Creator Store -> Plugins (`0:13.5–0:18.0`), ticks **`Include Unverified Creators`** to find `IK Rig Plugin`, clicks `Insert` on the rig (`0:22.5`), and enables **`Toggle IK`** (`Hide GUI` optional, `0:27.0`).
- **0:31–0:45 (Posing with `IKRig` & poles in Moon Animator):** explains the IK rig isn't directly compatible with normal R6/R15 animations (`0:31.5–0:36.0`), adds it into Moon Animator (`0:40.5–0:45.0`), and drops the torso while feet stay planted — plus movable leg pole targets for knee aim.
- **0:49–0:58 (Baking back with `Convert`):** saves/exports animations (`AnimSaves`), closes Moon Animator, clicks **`Convert`** in the plugin (`0:49.5–0:54.0`), selects the rig + animation tracks, and spawns a standard R6/R15 rig with baked keyframes ready to publish (`0:58.5`).

## Technique (my words)
1. **Use an IK-rig wrapper + `Convert` step when animating grounded R6/R15 poses in Studio:** keeps feet locked to the floor during squats, dashes, and heavy landings without counter-keying thighs/shins every frame.
2. **Remember to `Export Rigs` / save `AnimSaves` and close Moon Animator before hitting `Convert`:** ensures the plugin reads the latest keyframes and writes cleanly onto a standard exportable rig.

## What I take / fix
- Handy lightweight fallback when animating directly inside Moon Animator instead of Blender (`IK Rig Plugin`, filter `Include Unverified Creators`).
- Double-check baked keyframes on the converted regular rig (`Linear`/`Cubic` spacing) before uploading to Roblox so foot skate doesn't creep between keys.
