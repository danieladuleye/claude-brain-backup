STUDIED 2026-12-14
# Brainrot `Stud` texturing & assembly in Blender (`Ucupaint`, `Cube Projection`, `Multiply` layer)
17:41 (1061s) long, 60 fps. Spanish Master Class Part 2 finishing a house-brainrot (`Casa Infonavit`), rigging/separating parts, UV-projecting stud textures with `Ucupaint`, and baking diffuse maps.

## What the frames show
- **0:27–4:32 (Half-modeling & `Mirror` limbs):** builds 3-part legs with an enlarged central knee cube (`0:27.3–1:21.8`), joins + `Mirror`s limbs, cuts a chimney hole (`I` inset + inward `E` extrude, `3:10.9`), and models eyes/blush cheeks on one side only using `Mirror` (`4:05.4–5:54.5`).
- **7:43–10:54 (`Apply Scale` -> `Cube Projection` -> `Pack Islands`):** enters UV Editing (`7:43.6`), applies `Scale` (`Ctrl+A`) across every part, runs `U -> Cube Projection` (`10:00.0`) so stud textures map cleanly without stretching on box sides, and cleans layout with `Pack Islands` + `Average Island Scale`.
- **11:49–17:16 (`Ucupaint` `Multiply` stud layering & tiny flat color maps):** creates `casita_mat` in `Ucupaint`, stacks a grayscale **stud texture ABOVE a `Solid Color` layer set to `Multiply`** (`12:16.3–12:43.6`) so studs tint cleanly to any picked reference color, separates mouth/pupils (`P -> Selection`, `13:38.1`) onto tiny `128x128` pure-color maps, bakes the combined `Ucupaint` diffuse map, and wires it into `Base Color` (`17:16.3`).

## Technique (my words)
1. **Always `Apply Scale` -> `U -> Cube Projection` -> `Average Island Scale` for stud-textured blocky assets:** prevents stretched rectangular studs and mismatched stud density between torso, legs, and roof.
2. **Put your grayscale Stud texture on top of your base `Solid Color` set to `Multiply` (e.g., in `Ucupaint`), then bake down to 1 diffuse image:** lets you non-destructively color-swap whole brainrot characters while exporting one clean baked texture to Roblox.
3. **Use tiny `128x128` flat textures (or UV color palettes) for solid-black mouths and eye whites.**

## What I take / fix
- Exact Blender stud-texturing recipe (`Ctrl+A Scale` -> `Cube Projection` -> `Average Island Scale` -> `Multiply` stud overlay -> bake single albedo PNG).
- Keep eye/mouth cutouts as separate materials or shared palette islands so you don't waste texture memory.
