STUDIED 2026-12-14

# Beginner Guide to Blender 3.6 Grease Pencil (Full Setup, Shading & Modifiers) — `30:16, 24 fps, Katherine / Blender 3.6`

## What the frames show
- `00:00–09:04`: Walks through clean Blender 3.6 2D setup (`03:01–06:02`): unchecks **`Use Lights`** on GP Object + Data layers (keeps flat 2D colors accurate in `Material Preview`), enables **`Layer Specials -> Auto Lock Inactive Layers`** (stops Eraser/Sculpt from wrecking roughs underneath!), enables `Grease Pencil Tools` + `Import Images as Planes`, raises **Undo Steps** + **Autosave**, appends custom `KD brushes` w/ **Fake User** (`shield icon`), tunes Stabilizer (`Shift` temporary toggle while drawing!), sets `1920x1080 @ 24fps`, and saves via **`File -> Defaults -> Save Startup File`**.
- `10:05–18:09`: Compares **`Materials`** (global live color updates across whole cut) vs **`Color Attributes`** (fast sketchy palette wheel), opens a split **`Image Editor`** panel for reference color-picking (`12:06–13:07`), covers **`Ctrl` Quick-Erase**, **Fill Bucket -> `Alt + LMB` Boundary Strokes** (`Draw -> Clean Up -> Boundary Strokes` to strip guide lines cleanly after filling!), **`Duplicate Empty Keyframes`** to clone timing cadence onto the ink layer, **`Auto Key`** + **`Shift+D` / `S` reverse** / **`I`** frame insertion, **`Mask`** stenciling (`multiply/texture`), and **`Object Mode` Z-depth separation** across GP objects (`split window keeping 1 camera view while dragging Y depth!`).
- `19:10–29:15`: Shows `Edit Mode` limb rotation + **`Sculpt Mode` (`Push` w/ big soft radius, pressure OFF)** + **`Interpolate Sequence`** (`Edit Mode` breakdown generator), then demonstrates full workflow (`24:12–29:15`): multi-object organization (`Body/Head/Eyes/Brows`), `Noise` modifier (`line boil` + `Copy to Selected`), `Time Offset` loops, `Mirror`, **`Film -> Transparent`**, hiding unused Outliner objects' **Camera render icons**, and `QuickTime H.264 / AAC` or PNG sequence export.

## Technique (my words)
1. **Enable `Auto Lock Inactive Layers` + disable `Use Lights` -> `Save Startup File`:** Prevents accidental erasures on rough layers underneath and fixes muddy flat colors once forever.
2. **Use `Boundary Strokes` (`Alt+LMB` in Fill tool) -> `Clean Up -> Boundary Strokes` instead of ugly temporary ink gaps:** Lets you section open areas or carve clean inner eye/highlight borders quickly without permanent helper lines.
3. **Split viewport (`Camera View` + `3D Orbit`) when staging multiplane Grease Pencil depth:** Pushing BG GP objects along `Y` while watching real-time camera framing prevents perspective drift.
4. **Control `Sculpt Push` with `Pressure OFF` + wide radius:** Nudges weight shifts smoothly across existing strokes without denting local vertices.

## What I take / fix
- Enable **`Auto Lock Inactive Layers`** and **`Fake User` on custom brush/palette packs** in Blender's default 2D startup `.blend` immediately.
- Use `Layer Specials -> Duplicate Empty Keyframes` whenever building an ink or color layer directly matching rough timing slots.
