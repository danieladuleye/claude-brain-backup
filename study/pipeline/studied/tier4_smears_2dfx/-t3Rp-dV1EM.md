STUDIED 2026-12-14
# Stylized 2D VFX explosion timelapse from rough silhouette to multi-pass glow (DucVu FX)
2:59 long, 30 fps. 7-hour Adobe Animate + DXPanel workflow compressed to 3 minutes, showing the full layer-by-layer build of a stylized plasma/smoke explosion.

## What the frames show
- **0:00–0:04 (intro) & 2:51–2:55 (final result):** side-by-side comparison of the flat pink base silhouette on the left and the shaded, glowing blue/magenta explosion on the right. Includes a sharp cyan directional lightning spark at 0:04 / 2:52.5.
- **0:09–0:35 (base shape):** draws the clean silhouette of the key pose first, then writes **"Base shape evolves through the influence of force"** — carving negative-space holes inside the blob that stretch and peel upward as the force dissipates. At 0:35: **"Use two strong frames to animate the opening"** (a solid bulbous burst frame snapping into the carved rising plume).
- **0:45–0:49 (shadow):** **"Apply a shadow layer and structure the form"** and **"The lighting direction is upward"** — dark purple shadow bands wrap the upper/outer caps while the bottom/inner undersides stay bright.
- **1:00–1:43 (layered lights & glow):**
  - `light_1` (deep blue) -> **"add the first light layer and gradually taper it down"**;
  - `light_2` (bright cyan) -> **"the second light layer - cool down"**;
  - `light_3` -> **"third light layer - cool down (layer 1 + layer 2)"**;
  - 1:41–1:42: **"apply blend mode and glow filter for light layers"** (`Blend: Add`, `Glow` filter Blur X/Y ~16–40, Strength 75–200%).
- **2:12–2:37 (depth core):** **"Build depth by adding an extra layer beneath all elements"** and **"Keep negative space in mind while creating this layer"** — a hot magenta/pink core layer (`Layer_16`) tucked *behind* the dark blue/purple outer smoke shell so you peek through the negative-space holes into a glowing heart.

## Technique (my words)
1. **Silhouette + two-frame opening first:** never detail early. Nail a chunky 2-frame explosive opening, then let negative-space holes carve and tear the silhouette upward along the force vector.
2. **Upward lighting on explosions:** invert normal top-down lighting — the core/bottom is the light source, so shadows sit on the upper/outer rims of the smoke billows.
3. **Three additive light passes + hidden inner core:** build light in 3 cooling-down tiers (`base` -> `shadow` -> `light_1` -> `light_2` Add+Glow -> `impact`), then slip a contrasting saturated color layer *underneath* everything so the cutouts reveal internal depth.

## What I take / fix
- **Flipping lighting upward** is why pro 2D explosions feel luminous instead of like muddy clouds.
- **Behind-layer color core:** putting a hot contrasting layer (magenta under cyan/indigo) visible only through the negative-space holes gives instant 3D depth to flat 2D shapes — super useful for Krita FX and Roblox VFX flipbooks.
