STUDIED 2026-12-14

# Cloud Strife Sakuga Livestream: Breakdowns, CSP Tools & Layout Staging (Dong Chang) — `155:50, 60 fps, Dong Chang / Clip Studio Paint`

## What the frames show
- `00:00–20:46`: On-canvas live workshop explaining **Extremes vs Breakdowns** with an alien jump diagram (`10:23` `"breakdown A4 / A5"`): extremes mark start/end states (`A1`, `A6`); breakdowns are the required intermediate *actions* (`squish`, `jump push`, `midair`) without which `A1 -> A6` teleports, whereas true inbetweens simply sit geometrically halfway (`15:35`).
- `25:58–88:16`: Ties down a Cloud Strife greatsword leap & slash in CSP using vector lines (`red/blue` color-sep guides at `46:45`, `135:03`, `4:7:1` timing notes on canvas `62:20`). Shows `Edit -> Track -> Rename in Timeline Order` and `Assign Multiple Cells` to retime `3s -> 2s`, plus copy-pasting consistent rigid props like the Buster Sword between frames (`93:30–129:52`).
- `109:05–150:39`: Explains **why wide-travel cuts require an oversized canvas** (`109:05`, `145:27`): keeping a consistent medium shot scale while Cloud leaps point A to B forces a large BG layout canvas, then animating camera tracking directly via **CSP Camera Folder + Operation (`Object`) tool** keyframes rather than jumping to After Effects (`150:39` rotated tilted camera frame).

## Technique (my words)
1. **Test Key vs Breakdown with the midpoint test:** If a drawing can be drawn purely by averaging the adjacent frames, it's an inbetween; if it introduces a distinct squash, anticipation, or pivot, it's a Breakdown (Key).
2. **Use the `4-7-1` limb leg-shape trick on run cycles:** Tracking leg silhouette shapes across `reverse-4 -> 7 -> 1` clarifies dynamic run stride transitions.
3. **Batch-retime fast via `Rename in Timeline Order` -> `Assign Multiple Cells`:** Renumber all keys/breakdowns cleanly before re-exposing sections onto `2s` or `3s`, or save micro-speed tweaks for compositing.
4. **Animate inside a Camera Folder (`Operation` tool) on an oversized layout canvas:** Draw full spatial travel at crisp resolution and keyframe the virtual lens directly in CSP.

## What I take / fix
- Stop mistaking breakdowns for mechanical inbetweens — block every action's extremes first, then force yourself to draw all narrative pivots (`squash/launch/apex/land`) before asking for halfways.
- Use oversized CSP layout canvases whenever a character travels multiple body-lengths across a medium shot so line weight never degrades on zoom.
