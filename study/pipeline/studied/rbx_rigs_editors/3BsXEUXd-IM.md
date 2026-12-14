STUDIED 2026-12-14
# Making organic "wiggles" in Blender Graph Editor for Roblox rigs (text-annotated guide)
6:30 long, 30 fps. Silent on-screen text tutorial showing how to turn stiff R6 Roblox poses into bouncy, overshoot-driven motion using only the torso F-curves in Blender.

## What the frames show
- **0:00–0:45:** uses a color-coded Roblox R6 rig (`FRONT` / `F` / `L` / `R` decals) in Blender's Animation layout (`Graph Editor` left, `3D Viewport` right, `Dope Sheet` bottom). States **"I'll be using graph editor on the torso as it is the main COG (Center of Gravity)"** and **"ONLY use graph editor on the torso... unnecessary for other body parts"**.
- **0:49–1:15:** explains F-curve anatomy: each dot is a keyframe with Bezier handles; press **`T`** to set interpolation/keyframe type.
- **1:20–2:15 (Location curves = overshoot + recoil):** locates `Z Location (Torso)` (up/down) -> shapes a deep dip and rise with smooth arc handles (**"Arcs = smoother animation"**), then adds **recoil + recovery + settle** waves after the overshoot; repeats on `X` and `Y` Location curves (e.g. `2:10` **`Shift+D` to extrude/duplicate a keyframe** to hold/shape the plateau). Note at `3:50`: **"you don't have to have a fixed timing for each of your curves"** — offsetting X/Y/Z peaks slightly prevents robotic lockstep.
- **2:55–4:45 (Rotation curves):** shapes `X`/`Y`/`Z Quaternion Rotation` curves into smooth S-waves (left/right lean + forward/back tilt), skipping `W` unless it visibly contributes; **"NOW, we are getting very wiggly!"** (`4:30`).
- **5:00–5:45 (limb pass):** keeps limbs out of the Graph Editor and keys head/arms directly in the viewport (`R`, Auto Keying on) to follow the torso's momentum.
- **6:00–6:20 (pros summary):** great control over exaggeration, smoother arcs than viewport-only keying, easy micro-tuning of individual body axes.

## Technique (my words)
1. **Graph Editor belongs on the Torso/Root COG first:** shaping `X/Y/Z Location` and `Rotation` F-curves on the torso into asymmetric overshoot -> recoil -> settle arcs drives 80% of the "weight" and bounce.
2. **Stagger curve peaks across axes:** don't line up every axis's overshoot and settle on the exact same frame — slight offset gives organic "wiggle".
3. **Viewport-key the limbs on top:** once the torso curves bounce nicely, key arms and head directly in the viewport to follow through.

## What I take / fix
- **Stop fighting quaternion/location curves on every finger/limb:** polish the Torso/Root curves in the Graph Editor for weight + recoil, and block limbs cleanly in the viewport.
- **`Shift+D` on curve keys + staggered axis peaks** is the cleanest way to remove stiff, linear Roblox rig motion in Blender.
