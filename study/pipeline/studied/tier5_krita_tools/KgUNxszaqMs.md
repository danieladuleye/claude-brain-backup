STUDIED 2026-12-14

# Using Krita for Animation: Transform Masks, Curve Interpolation & Grouping (Wobbe F. Koning) — `8:10, 23.98 fps, Wobbe F. Koning / Krita`

## What the frames show
- `00:16–01:54`: Loads `Animation Curves` docker (`Settings -> Dockers`), draws a simple cartoon face on `Paint Layer 1`, attaches a **`Transform Mask`**, and creates keyframed position/scale/rotation across `frames 0 -> 12 -> 24` (`limiting playback end to 48`).
- `02:10–04:38`: Edits curves per-channel (`hides Position Z/Scale/etc.` to isolate **`Position X`**, **`Position Y`**, **`Rotation Z`**): demonstrates **Krita's segment-start Bezier rule** (`02:43–04:05` — you must convert the *left/starting* keyframe of a span to a Bezier spline before the whole curve segment bends!).
- `04:54–07:54`: Solves two critical Krita gotchas: (1) adding a nose at `frame 12` while transformed misses the face unless you **toggle the Transform Mask Eye OFF** first (`04:54` draw onto un-transformed base coordinates, then toggle mask back ON!); (2) adding a color layer below ink causes color to stay frozen at the origin until you **`Ctrl+G` Group both layers AND drag the Transform Mask up onto the Parent Group** (`05:43–07:54` `"Not Below! Behind / Paint Behind"` note at `06:16`).

## Technique (my words)
1. **Temporarily hide the `Transform Mask` (`Eye icon OFF`) whenever editing base pixel artwork mid-timeline:** Because Krita applies Transform Masks live at display time, painting directly with the mask visible offsets new strokes relative to the underlying layer coordinates.
2. **Drag the `Transform Mask` onto a `Ctrl+G` Parent Group, never leave it on `Line Art` alone:** Grouping `Line Art` + `Color Fill` under one shared Transform Mask guarantees colors track translations/rotations identically.
3. **Flip *both* endpoints of a span to Bezier (`starting key controls incoming curve`):** Krita curve spans remain linear until the preceding keyframe itself is switched to Bezier interpolation.

## What I take / fix
- Always build Krita tweenable rigs from day one as `Group [Color + Line Art] -> Transform Mask` rather than attaching the mask straight to `Paint Layer 1` and needing to re-parent later.
- Toggle the Transform Mask Eye off before sketching any mid-animation detail additions (`eyebrows, nose, shadow fixes`) onto animated frame cells.
