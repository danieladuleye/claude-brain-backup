STUDIED 2026-12-14
# Spine 2D weapon slash FX: Photoshop ring texture to 2-bone additive rig (DucVu FX)
2:35 long, 30 fps. Complete pipeline from painting a reusable slash arc in Photoshop to rigging, keying, and layering impact spikes in Spine 2D.

## What the frames show
- **0:00–0:05:** final character dual-blade swing with an electric blue-to-white slash ring and sharp red/blue impact sparks.
- **0:10–1:35 (Photoshop texture):**
  - 0:10–0:20: starts with a solid blue circle and punches a center hole to make a ring;
  - 0:25–0:55: paints a white leading edge and steps down through cyan to deep blue/violet — **"Don't just create a gradient of brightness; keep a gradient of brightness and color"**;
  - 1:00–1:05: uses the **Smudge tool** in concentric streaks to break up the flat gradient into directional speed trails;
  - 1:15–1:25: erases/tapers the tail edge into a razor-thin crescent;
  - 1:30–1:35: duplicates the painted ring onto a **Linear Dodge (Add)** layer and soft-brushes glow around the white core and blue rim.
- **1:36–1:38 (Spine rig):** two-bone hierarchy: `slash_scale` (parent: controls position and non-uniform perspective squash/scale) -> `slash_rotate` (child: controls **only rotation**), holding additive slots `Vfx/slash_add_2` and `Vfx/slash_add_top_2`.
- **1:48–2:01 (timing & sharpness):**
  - 1:48–1:52: **"carefully match the slash fx to the weapon movement — Brightest area follow the weapon"**;
  - 1:57–1:59: **"The duration of weapon slash effect should be around 7 to 10 frames"**;
  - 1:59–2:01: **"To make the sword feel very sharp, let's put a bright light on it"** (`intensity_add` star/lens streak pinned to the blade tip).
- **2:10–2:14 (impact follow-through):** **"Impact and some particles come last"** — long thin additive spikes (`skill_ground_impact_*`) shoot outward along the slash tangent as the arc fades.

## Technique (my words)
1. **Texture rules:** hue-shift the brightness ramp (white -> cyan -> cobalt -> violet, never white -> grey), smudge along the arc for speed streaks, taper the tail to zero, and bake an additive glow pass.
2. **Two-bone separation:** parent bone squashes the circle into a perspective ellipse (`slash_scale`); child bone spins the crescent smoothly inside that tilted plane (`slash_rotate`) without shearing.
3. **7–10 frame slash + blade flare:** keep the slash arc snappy (7–10 frames at 30 fps), keep the brightest head glued to the sword tip, add a hot pinpoint flare on the blade, and fire tangent impact spikes right after.

## What I take / fix
- **Parent-scale / child-rotate rig** is directly transferable to Roblox `MeshPart` / `Beam` / `BillboardGui` slash rings and Blender rigs: scale the parent for attack angle/perspective, spin the child on its local axis.
- **Hue-shifted ramp + smudge streaks + 7–10 frame window + tip flare** is my checklist whenever a melee slash looks flat or muddy.
