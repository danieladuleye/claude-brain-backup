STUDIED 2026-12-14

# Clean Up and Color Anime Animations in Clip Studio Paint (Nami Scene) — `9:15, 24 fps, Clip Studio Paint`

## What the frames show
- `00:00–02:28.5`: Shows the exact CSP **Cel Folder** stack: `Cel Folder -> Base Color (raster)`, `Shadow (Folder -> Vector lines + Raster fill)`, `Line Art (vector)`, and `Ref Lines / iro-wake` (vector, Layer Color set to Red — **explicitly NOT set as a Draft Layer** or the `Doga Fill Tool` ignores it when bucket-filling!). Demonstrates 4 line tips: draw with the elbow/arm, use heavier weight on brows/lashes (`2px` vs `1px` body), use a **`No Anti-Alias` (`Doga` tapered) brush** (`02:28.5`) so anti-aliased edge pixels don't hide 1px gaps, and speed up cel edits with Vector `Operation -> Free Transform` + stroke copy-paste (`01:34.5`).
- `03:45–06:40.5`: Pastes Genga frames into the clean Animation Folder and runs `Right-click -> Track Edit -> Create All Supported Cels` (`04:25.5`) to duplicate the full subfolder template across every frame automatically; flips through frames clicking `Base Color` first in every cell to flat-fill rapidly.
- `07:34.5–09:13.5`: Sets the entire **Shadow Folder's Layer Color to one brown tint** with **`Multiply`** blending (`07:34.5`), then simply draws shadow borders in pure black and bucket-fills (`07:57.0–08:33.0`) to produce instant harmonious multi-hue shadows across skin, hair, and clothes (plus an optional Secondary Shadow folder), then toggles `Ref Lines` off (`09:13.5`).

## Technique (my words)
1. **Batch-generate foldered cels with `Create All Supported Cels`:** Build one clean template folder (Base, Shadow, Line Art, Ref Lines), duplicate it to frame 1, and let CSP scaffold every subsequent animation cel folder in one command.
2. **Never mark `Ref Lines` as Draft if using `Doga Fill Tool`:** Keep `iro-wake` color-separation vectors red via Layer Color only so fill tools obey them as hard boundaries, then hide the layer at render time.
3. **Aliased vector linework + single Multiply Shadow Folder:** Draw `No Anti-Alias` vector ink (`2px` lashes / `1px` body) for gap-free `Doga Fill`, and paint shadow zones in pure black inside a Layer-Colored `Multiply` folder so one tint shades all local colors uniformly.

## What I take / fix
- Adopt this exact 4-layer Cel Folder template + `No Anti-Alias` vector pen + black-filled `Multiply` Shadow Folder in CSP whenever animating anime-style cels — it cuts flatting and shading time down to minutes per 5-frame cut.
- Remember the `Draft Layer` trap: leaving Draft mode on breaks `Doga Fill Tool` boundary detection against red `iro-wake` lines.
