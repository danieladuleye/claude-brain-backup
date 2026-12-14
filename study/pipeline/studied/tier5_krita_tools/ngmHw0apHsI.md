STUDIED 2026-12-14

# Blender 4.4 2D Animation (Grease Pencil): UI, Modes & Rough Sketch (PolyPaint) — `9:30, 24 fps, PolyPaint / Blender 4.4`

## What the frames show
- `00:57–03:10`: Clean tour of **Blender 4.4's `2D Animation` template** (`01:16–02:51`): top workspace tabs, Viewport + mode dropdown (`Draw`, `Object`, `Edit`, `Sculpt`), Outliner, Properties (`changing World Settings canvas color`), and adding a blank Grease Pencil object (`Add -> Grease Pencil -> Blank`).
- `03:48–06:58`: Highlights critical 2D setup tweaks (`03:48–05:04`): check **`Auto Lock Inactive Layers`** in Data -> Layer Specials (prevents erasing roughs underneath), uncheck **`Use Lights`** (keeps 2D colors faithful), compare **`Material` color** (global batch-recolor) vs **`Color Attribute / Vertex Color`** (freeform brush tints), pick presets from the new bottom **Asset Shelf**, and map **`D` (Draw) / `E` (Erase)** (`05:23–06:58`). Flags a subtle Blender gotcha (`06:20`): **holding `Ctrl` uses its *own* assigned Eraser preset** — unless both `Control`-erase and `E`-erase share `Eraser Hard`, resizing the eraser won't sync!
- `07:36–08:52`: Blocks a rough stylized cat turnaround (`07:36–08:33` proportions + center axis line -> iterative shape refinement), noting it is far faster to finalize character design sheets in 2D raster tools (`Krita/CSP/PS`) *before* animating in Blender (`08:52` Module 1 roadmap).

## Technique (my words)
1. **Point `Control`-hold quick erase to the exact same `Eraser Hard` preset as your `E` tool:** Otherwise resizing your eraser doesn't apply when holding `Ctrl` during drawing.
2. **Use `Materials` for final repeatable character palettes, `Color Attributes` for loose exploration:** Material colors recolor entire multi-frame scenes with one click; vertex/color attributes behave like Photoshop/Krita during roughs.
3. **Design characters on 2D raster sheets *before* opening Blender Grease Pencil:** Let Blender shine on animation, depth, modifiers, and camera work rather than grinding early exploration sketches inside vector nodes.

## What I take / fix
- Always inspect Blender's Tool Properties -> **Eraser preset for `Ctrl`-hold** so quick-erase radius/hardness matches the `E` eraser tool.
- Enable **`Auto Lock Inactive Layers`** and **`Use Lights OFF`** on every Blender 4.x Grease Pencil scene before drawing frame 1.
