# L02 - "ABSOLUTE Beginner Basics.. Blender For Noobs 2025" (RoBuilder, peSv5IT5Ve4, 8:27)
Studied: full transcript (narration-led). Sheets not read frame by frame; the build is reproduced in code and scored instead (test_l02.py).

- Navigation: wheel zoom, MMB orbit, Shift+MMB pan. Numpad 1 front, 3 right, 7 top, 9 bottom (these are the *orthographic* views; no numpad: Alt+MMB drag snaps to them).
- Modes: only Object and Edit matter at first. Object mode moves the whole mesh; Edit mode moves verts/edges/faces. Tab toggles. 1/2/3 = vert/edge/face. A selects all.
- The five keys that make a first model: **S** scale (works on whatever is selected), **E** extrude (best on faces), **R** rotate, **Ctrl+R** loop cut, **Ctrl+B** bevel. Add an axis key to lock: `R Y`, `S X`, `E Z`.
- Alt+click an edge = select the whole loop (before bevel). Bevel + scroll wheel = more segments.
- Shade Smooth > Auto Smooth (angle raised = smoother) gets a soft look **without adding geometry**; micro-bevels are wasteful, prefer this.
- Shift+A > Mesh: Plane, Cube, Circle, UV Sphere, Icosphere, Cylinder, Cone, Torus. After adding, the operator panel (bottom left) sets vertices: cylinder to 8 for low poly / mobile.
- Build in the video (a pine tree): Cylinder(8) trunk: Tab, scale, grab top face, S. Circle(12): extrude edges `E Z`, S, Ctrl+R, S; `L` selects the linked piece; Shift+D duplicate, S, R repeated -> tiers. Rotate a tier `R Z` for variety.
- Takeaway the video states: a tiny set of keys is enough to make a game asset.

Lesson learned in code: the operator-panel "Vertices" value is the `vertices` argument of `primitive_cylinder_add`/`primitive_circle_add`; "extrude E Z" is extrude + translate along Z; `L` = select linked (`bmesh` flood fill).
