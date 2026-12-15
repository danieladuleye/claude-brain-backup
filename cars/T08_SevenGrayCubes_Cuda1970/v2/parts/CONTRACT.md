# Part contract (Cuda v2)
- Blender 5.3, bpy + bmesh, headless: C:/Users/Eriol/Apps/Blender/5.3.0/blender.exe -b --factory-startup --python <script> -- <args>
- Module defines `build(M, coll)` -> list of objects. M = dict of materials with keys:
  paint, black, chrome, glass, lamp, red, amber, rubber, rim, white, dark. Link objects into `coll`. Build BOTH sides explicitly (apply any mirror).
- Frame: metres, Z up, ground z = 0, car front toward -Y, +X = car's right... (just mirror-symmetric about x = 0).
- Low-poly game style like the tutorial: clean quads, flat-chord curves (12-16 segs), smooth-by-angle (30 deg) or flat; no bevel modifiers left; no n-gons on curved faces.
- Must sit EXACTLY on its mount surfaces given in the brief: no gaps, no floating, no protrusion past the given limits.
- References: ../ref/blueprint_side_front_rear.png (front view top-left, rear view top-right, side view bottom; car faces RIGHT in the side view), ../ref/*_grid.png (metric grids, labels in metres).
