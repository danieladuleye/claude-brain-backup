STUDIED 2026-12-14
# Moon Animator 2 essentials: hotkeys, Easy Weld props, part tracks, camera FOV, and export
4:40 long, 30 fps. Concise, well-structured Moon Animator 2 reference covering rigs, prop welding, animating parts, cameras, and Studio export.

## What the frames show
- **0:00–1:43 (core hotkeys & timeline):**
  - `Space` play; `R` toggle rotate/position; `B` toggle Onion Skin; **`G` reset part transform**;
  - **`7`** edit selected keyframe / easing style (`Space` inside Ease window previews live); **`8`** edit file settings (timeline length & Loop);
  - Scroll wheel zooms timeline; middle-click pans; `Ctrl+1/2/3/4` triggers Studio Select/Move/Size/Rotate tools (`1:52`).
- **2:01–2:24 (attaching props via `Easy Weld`):** `Cleaner -> Clean` on the prop -> `Parts` tab -> select `Right Arm`, `Ctrl`-click `Handle` **in that exact order** -> click **`Join`** to create an animatable joint, then drag the prop inside the Rig model.
- **2:33–3:18 (animating non-rig Parts):** inserts a Part, adds it to Moon Animator with `CFrame`, `Color`, and `Size` checked, and uses **`+`** to insert keyframes + **`7`** to change `Color` (red -> green) and `Size` smoothly alongside characters.
- **3:31–4:07 (camera & export):** `Add Camera` -> sets `FieldOfView = 35` (`35` for tight cinematic framing), keys `CFrame`, uses `Ctrl+H` to hide UI and **`Ctrl+Space` to toggle Camera Tracks on/off** (`3:49`). Uses **`Export All`** (`4:07`) -> finds `KeyframeSequence`s in `ServerStorage` -> right-click -> `Save to Roblox...`. Also notes `Import to Rig` (with `Ungroup Keyframes`) and `Marker Track` for animation events.

## Technique (my words)
1. **`Easy Weld` order matters:** `Clean` prop first, then select `RigLimb -> Ctrl + PropHandle` (`Part0` then `Part1`) and hit `Join`, then parent prop under the Rig.
2. **Cinematic preview defaults:** `FOV = 35` for dramatic shots, `Ctrl+Space` to quickly pop out of camera lock while editing poses, and `Ctrl+H` for clean playback.
3. **Don't forget `Ungroup Keyframes`** after `Import to Rig` if you want to edit individual limb tracks.

## What I take / fix
- **`G` = reset transform** and **`Ctrl+Space` = toggle camera lock** are super handy Moon Animator shortcuts I hadn't logged yet.
- **`Easy Weld -> Cleaner -> Clean -> Join (Limb then Handle)`** avoids unanchored-weld drift when attaching weapons or pets.
