STUDIED 2026-12-14

# Complete Blender 3.6 2D Animation (Grease Pencil) Course — `50:04, 30 fps, Jesse J. Jones / Blender 3.6`

## What the frames show
- `00:00–11:41`: Sets up a Blender 2D Animation (`Spacebar = Search`), covers tablet/mouse navigation (`Numpad 0` / camera icon resets accidental 3D orbit; `Emulate 3 Button Mouse -> Alt` for pen/trackpad), brushes (`Rough Pencil`, `F` resize, strength pressure), Eraser (`Dissolve / Point / Stroke` + `Scissor` trim), Geometry shapes (`Middle Mouse` or `Enter` confirms), and the 4 core Grease Pencil modes: **Draw** (`draw strokes`), **Object** (`G/R/S` whole GP object), **Edit** (`Point/Stroke` transform), and **Sculpt** (`Push` nudge lines without redrawing, `08:20–11:41`).
- `13:21–25:02`: Animates a bouncing ball on `Lines` + **Auto Keying** (`13:21–20:01`): blocks top-to-squash keys (mixing Edit Mode `S` stretch on frame 4), customizes Onion Skins (`Red` before / `Green` after), duplicates downward keyframes (`Shift+D`), mirrors timing backward via **`S -> -1`** (`23:22–25:02`), and converts `1s -> 2s` cleanly via **`S -> 2`**.
- `26:42–38:23`: Fills & shades cleanly (`26:42–36:43`): disables Paint Bucket **`Brush -> Advanced -> Visual Aids`** so filling takes 1 click instead of 2; uses **Multi-Frame + Inverted Fill (`-`)** clicking outside all selected balls to flood-fill the entire animation in 1 click; creates a **`Holdout`** material to punch out donut holes (`26:42`); adds a **`Shadow` layer** masked (`Mask -> Fills`) on **`Fills`** with **`Use Lights` UNCHECKED** on every 2D layer (`35:03–36:43`); demonstrates `3D Cursor` custom rotation pivot (`Shift+RMB`), horizontal flip (`S -> X -> -1`), and **`Import Image as Planes`** shifted back along `Y` for camera parallax (`38:23`).
- `41:43–48:24`: Adds a second blank GP object (`Shift+A` in Object Mode), separates an animated `Mouth` layer, imports sound in the **Video Sequencer** (`Playback -> Audio Scrubbing`), keys lip-sync poses then slides **all lip-sync keys 2 frames earlier** (`sounds lead visuals naturally`), copies a `2`-frame blink cycle, and exports `FFmpeg -> MPEG-4` with **Audio Codec = MP3** (`default is No Audio!`).

## Technique (my words)
1. **Treat Grease Pencil timing like Blender 3D transforms:** `Shift+D` -> `S -1` reverses a drop into a rebound effortlessly, and `S 2` converts a `1s` blockout straight onto `2s`.
2. **One-click `Multi-Frame` + `Inverted Fill (-)` floods whole cuts:** Disabling `Visual Aids` removes the annoying double-click confirm, and `Holdout` fill materials carve clean interior holes cleanly.
3. **Disable `Use Lights` on every 2D layer + mask shadows to `Fills`:** Stops 3D scene lights from muddying 2D flat colors, while clipping `Shadow` to `Fills` lets `Edit Mode` shift/scale shadow edges cleanly.
4. **Slide finished lip-sync `-2 frames` earlier & turn Audio Codec ON before export:** Audio feels crisply synced when mouth shapes lead sound slightly, and Blender ships FFmpeg audio disabled by default.

## What I take / fix
- Always turn off `Visual Aids` on Grease Pencil Fill Bucket and uncheck `Use Lights` on every new 2D layer in Blender.
- Keep `Auto Key` OFF when making global Object Mode size/position adjustments, and check `Audio Codec != No Audio` on every Blender MP4 render.
