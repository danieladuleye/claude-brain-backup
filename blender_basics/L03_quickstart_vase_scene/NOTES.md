# L03 - "The Ultimate Blender Quickstart Guide (2026)" (zac in 3D, 583N5TMBeVw, 36:31)
Studied: complete transcript + sheet 104 (final render). Goal of the video: a sunset vase-on-a-shelf render from zero. Reproduced in code: test_l03.py.

## Layout (0:25-2:14)
Viewport = everything; default Cube/Camera/Light; Timeline (animation, ignore); Properties panel = where any property lives (tabs: camera data, material...); Outliner = scene contents, click to select.
## Moving (2:14-7:50)
G grab / S scale (no click needed until you confirm); X Y Z constrain; **Shift+axis = everything EXCEPT that axis** (S Shift+Z scales X and Y only). Undo Ctrl+Z. Number keys: 1 front, 3 side, 7 top, 0 camera (laptop: Prefs > Input > Emulate Numpad; or ` pie menu). Playing with navigation first is the advice.
## Modelling rules he states
- Delete default light (X), cube; Shift+A > Mesh. Pick the mesh nearest the target shape (vase -> cylinder).
- **Anything that changes geometry: do it in Edit mode** (keeps scale honest). Object-mode scaling is OK for sizing the finished object, but then Ctrl+A > Apply Scale before bevel modifiers.
- Faces should have 3 or 4 edges; **n-gons are disliked** (hard to material/work with). Cylinder caps are n-gons; fine here.
- The add-object popup (bottom-left operator panel) is only editable right after adding: set cylinder vertices (~24). Don't brute-force smoothness with vertices.
- Room: Plane > Edit > select edges > **E then Z** extrude walls; **G Z** to adjust. Window = Ctrl+R loop cuts to frame a face, then **X > Faces** to delete it. Single-sided wall causes lighting artefacts: add a **Solidify** modifier.
- Vase: cylinder(24); Alt+click selects an edge loop (bottom face / ring); bottom face S wider; top face **I** inset, **E** extrude down (not too far, or it breaks through the bottom); Ctrl+R loop cut mid, S the ring outward; G Z to shape; Shade Smooth then Shade Auto Smooth; **Ctrl+B** bevel on a loop (segments in the panel; **Shift while dragging = slow/precise**); or a **Bevel modifier** (non-destructive, 2-3 segments). Scale the finished vase down in Object mode, sit it on the shelf (check height in side view 3).
- Shelf: Cube > Edit > S Y long, S Z thin; G Z / G Y to place on the wall; sink it slightly into the wall (G X) to avoid gaps. Bevel modifier (Shift-drag small): nothing real has perfect 90 degree edges.
## Materials + render
- Properties > Material (beach ball) > New; Base Color; Roughness (0 shiny, 1 matte); Metallic. Name materials (double click). Reuse via the browse dropdown; the copy icon makes a single-user copy so changes don't hit both.
- Solid view does not show colour: Material Preview, or Rendered for Cycles (material preview always uses Eevee).
- Render engine Cycles; GPU Compute if available (else CPU; Prefs > System); viewport samples ~30, render samples ~200, Denoise on.
- World properties: Color -> **Sky Texture**; rotate sun, lower elevation for sunset; sun size softens shadows. Air/aerosols tint.
- Camera: select, **Shift+` fly mode** (WASD + mouse), click to set; Camera data > **Depth of Field**, Focus Object = a vase, F-stop ~0.8 for strong blur. Shoot from the shadow side. F12 renders; 1920x1080 default (Output props).
- Extras: Shift+D duplicate (second shelf); **Array** modifier (blinds: plane scaled thin, 14 copies, offset, rotated 90) casts slatted shadows even if the blinds are out of frame. If objects sink into the shelf, raise them in front view.
