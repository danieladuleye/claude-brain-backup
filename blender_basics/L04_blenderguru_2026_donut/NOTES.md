# L04 - Blender Guru "Beginner Blender Tutorial (2026)" (z-Xl9tGqH14, 4:19:10, Blender 5.0)
The donut course, 5th edition. New in this edition: a coffee mug (Parts 1-2) before the icing.
Rebuilt in Blender 5.3 from code, part by part: `test_p1_p2.py`, ... Shared helpers: `l04_lib.py`.

How it was studied (honest coverage): full transcript of each part read, plus 1080p frames pulled from the source video at every
moment a value, a menu or a shape matters (`grab.py` in the session scratchpad: ffmpeg -> PIL tiles). The 1 fps sheets are
too small to read UI numbers; the 960x540 1 fps frames and the 1080p video are on disk in
`D:/Assets/05 Guides and Research/Blender Basics Videos/z-Xl9tGqH14/`. Not every one of the 15,550 seconds was looked at.

Measuring method that worked: pick a frame where he is in Front Orthographic with the cage visible (49:00), crop it 1:1,
draw a 50 px grid, calibrate px per metre from a known size (cylinder depth 0.24 m -> 2119 px/m), read ring radii and
handle path from it. Then render my mug from an orthographic camera with the same scale and centre, alpha silhouette,
and draw its outline in red on his frame (`out/p2_front_mask.png`). That overlay caught two bugs the checks passed.

## Part 1 - The Basics (0:00-28:16)
- Navigation: MMB orbit, Shift+MMB pan, scroll/Ctrl+MMB zoom; no MMB: gizmo or Prefs > Input > Emulate 3 Button Mouse (Alt+LMB).
  4K screens: Prefs > Interface > Resolution Scale 1.5-1.8. Click the axis gizmo balls to snap views. Numpad . = view selected
  (no numpad: hold ` > View Selected).
- X > Delete (or Del). Shift+A adds at the 3D cursor. Start from the primitive closest to the object.
- The Adjust Last Operation panel (bottom left) exists only until the next action; F9 brings it back sometimes.
  Shift while dragging a value = fine increments.
- Donut: Torus major radius 0.1 m (real donut ~10 cm), minor ~0.057, major segments 48, minor 18 (extra resolution for shaping).
  Right click > Shade Smooth: flat vs smooth is shading only, no extra geometry.
- Mug: Cylinder radius 0.13, depth 0.24, **vertices 14** (low, because Subdivision Surface multiplies it; start chunky).
- G/R/S act instantly on keypress (no click); then X/Y/Z to lock an axis; Blender is Z up. Tab toggles Object/Edit;
  can't select other objects in Edit mode (the classic beginner trap). 1/2/3 = vertex/edge/face select.
- Delete the top face (X > Faces). Thickness without edit mode: Modifier > Generate > Solidify (0.021 m, offset -1).
  Modifiers are non-destructive: the real mesh is unchanged (toggle the monitor icon to see).
- Subdivision Surface (levels 2/2): each level averages points; a 90 degree corner with far-away neighbours becomes a big
  oval. Fix = support loops: Ctrl+R loop cut, slide it close to the edge. N-gons (5+ sides) confuse subdivision (star
  pinch on the bottom cap): Inset (I) the cap so the n-gon is surrounded by quads.
- Save: Shift+Ctrl+S, name_01; the + / - next to the file name (or numpad +/-) bumps the number.

## Part 2 - Basic Modelling (28:16-58:59)
- Always model from reference: the brain abstracts away detail (door knob example). Add > Image > Reference, or drag the file in.
  It comes in rotated to the view: Alt+R clear rotation, R X 90. Scale it so mug and photo match (S). Ortho front view (numpad 1)
  flattens perspective; photos have perspective so it's a best guess.
- Shaping: Alt+click an edge loop, S to scale about its centre, GG to edge-slide. Rim scaled in, belly loop slid up to ~1/3
  height and scaled out (r 0.156), old bottom ring slid up and scaled for the curve into the foot, bottom face S in then E down
  for the foot, two Ctrl+R loops tight at the foot bottom.
- Before extruding the handle, **apply the Solidify** (dropdown > Apply) or the modifier will thicken the handle too.
- The handle starts from the existing outer face just below the belly, centred on the X axis (check in top view that the red
  axis line runs through its middle). E extrudes along the face normal (bad normals: Shift+N). G up, R to turn the face, a
  Ctrl+R on the stub near the base so subdivision doesn't make a nub, GG the top edge down to thin it, then E/G/R repeatedly,
  or Ctrl+RMB which extrudes to the cursor and auto-rotates the face along the path.
- Joining: a Ctrl+R loop on the body so one body face matches the handle end. His slow way: select 2 verts + F four times, then
  delete the two leftover inner faces (they break the smooth shading); fast way: delete both faces, select both loops,
  Bridge Edge Loops (needs equal vertex counts). Shift+N recalc normals if black artefacts. Orbit before deleting to confirm
  the right face is selected.
- Keep faces near-square: GG a pinching edge to relieve tension.
- Homework he suggests: model the saucer yourself.

### My rebuild (test_p1_p2.py, 12/12) and what went wrong on the way
1. First handle twisted into a ribbon: I rotated each extruded face with `rotation_difference` (free axis). His handle path is
   planar, so the face must turn about the Y axis only (that's what Ctrl+RMB does).
2. The handle's top never joined the body: my "find the body face" search ran after the handle existed and matched a handle
   face in the same height band. Select join targets before creating geometry that can match the same filter.
3. My first body loop cut was a plane bisect, which also sliced the handle (n-gons 2 -> 8). A real Ctrl+R follows one edge
   ring; for bisects, cut before the extra geometry exists or restrict the geometry list.
4. I thinned the handle cage to 0.022 m reading the *smoothed tube* width; the cage is ~0.033 (subdivision shrinks it).
   Measure cages from cage lines, not the smooth surface.
5. Workbench final renders ignore the viewport background colour; use film_transparent + alpha for silhouettes.
Remaining differences vs his: my top join sits at the rim (his slightly below it), my handle base flares a bit wider.
