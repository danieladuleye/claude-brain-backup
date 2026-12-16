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

## Part 3 - Organic Modelling: the icing (59:05-1:30:13)
- Name things: double-click in the Outliner or F2 in the viewport. Delete the reference image when done.
- Icing follows the surface it sits on, so start from the donut: Shift+D then Esc (stays in place, now Donut.001; never leave two
  objects overlapping in a final scene), rename Icing.
- Front view, **X-ray on before box-selecting** (otherwise only visible verts get selected), select the bottom half incl. the middle
  row, X > **Faces** (Vertices would also eat the middle row). W cycles select tools: if drag-select turned into a circle, W was hit.
- Solidify 0.01 m with **offset +1** (default -1 pushes it inside the donut). Disable it in the viewport while editing.
- "Imperfection is the digital perfection": proportional editing (O / the icon), G Z, **scroll to resize the falloff** (Page Up/Down);
  the falloff circle can be huge and off-screen at first. Lock to Z so the pull doesn't skew in perspective.
- Drips: select 2 neighbouring edge verts, E Z down (one vert can't make a face). Real drips: thin neck, fat head.
- Shrinkwrap (Deform) target = donut (eyedropper) snaps the drips onto the surface; modifiers run top to bottom, so Shrinkwrap must
  be **first**, then Solidify, then Subdivision. It searches for the nearest surface point; pull too far and it loses the mesh.
- Subdivision rounds the icing away from the donut where it meets it: Solidify > Edge Data > **Crease Inner 1.0** keeps the inner
  edge tight so the icing hugs.
- Expose a bit more donut on top (pull some edge points up) - handmade look. Do the inner edge too (he forgot in his final).
- Thickness variation: apply modifiers **top to bottom** (Shrinkwrap, Solidify, Subdivision; Ctrl+A over the modifier), then the
  Sculpting workspace (view selected in Object mode first: numpad . doesn't work in Sculpt mode). F = brush size.
  **Inflate/Deflate** on drip heads and along the edge (fluid stalls there), **Grab** to reshape. His final icing: 16,128 verts.
- Homework: the plate (Circle, Solidify + Subdivision, concentric loops; shown at 89:35-89:50).

### My rebuild (test_p3.py, 8/8)
Pulls: 14 proportional pulls (mostly down, some up, falloff 3-5 cm); 8 drips of 2-3 extrusions, neck scaled 0.8, head 1.5;
modifiers exactly as his; applied; inflate emulated (headless, no sculpt viewport): verts pushed along normals with a smooth
falloff at the drip heads (what one Inflate dab does). Result 16,832 verts. Checked the icing's closest layer touches the donut.
First try was too timid: small pulls left a nearly straight edge, so look at his silhouette (88:50) and match the amplitude.
Also: positions captured before a Shrinkwrap are not where the geometry ends up - re-project them (BVH nearest) after applying.

## Part 4 - Materials (1:30:13-2:03:46)
- Plate: Circle (r 0.2, 32 verts, Fill N-Gon - an unfilled circle is just verts and doesn't render), E up, delete the top face,
  Alt+click loop S out (slanted wall), E + right-click (cancel the move) + S out (flat rim), E Z up (lip). If you cancel an extrude
  and click off you get **doubled verts**: select all, M > By Distance. Subdivision 2; inset the centre face far in (pinch hides
  under the donut); Ctrl+R support loops or **Shift+E edge crease** (cheaper, less nice); Solidify (0.01, above Subdivision).
- Lumps after the fact: **Shift+A > Lattice > Lattice Deform Selected** (new in 5.0) over donut+icing; resolution 4/4/3; scale the
  middle row in (fried donuts are pale and less puffy around the oil line), raise a few points, then apply the Lattice modifier on
  both and delete the lattice. H hide / Alt+H unhide. Multi-object edit mode also works for small tweaks.
- F12 renders from the **camera**; F11 shows the last render; numpad 0 camera view; N panel View > **Camera to View** lock to fly it
  (untick after!). Camera Viewport Display size only changes the viewport gizmo. Render slots + J to A/B compare.
- EEVEE: Render properties > **Raytracing ON** (off by default; bounce light, crevices, reflections). Cycles = path tracing,
  slower; he keeps EEVEE and compares at the end. Rendered viewport shading = live render.
- Principled BSDF: Base Color, Metallic, Roughness (icing ~0.31). Never pure black/white or 100 % saturation.
  **Subsurface** for food and skin: Weight 1 (0 or 1, not between), Scale = depth; **Radius defaults to 1/0.2/0.1 (red, for skin):
  set it to 1/1/1 for food** (drag down across the three fields and type once).
- The table is just a plane: model only what the camera sees.

### My rebuild (test_p4.py, 8/8)
Plate by his extrusion steps; lattice via `bpy.ops.object.lattice_add_to_selected()` (works headless in 5.3); EEVEE + ray tracing;
materials as above. Bug caught by a check: plate's flat bottom sat exactly on the table plane (z-fighting) and its Solidify grew
**downward** (floor normal faces down), sinking 9.5 mm into the table. Fix: measure the evaluated lowest point, put it 0.5 mm above
the table, raycast the plate floor and seat the donut on it. Also I had deleted the default light in part 1; he keeps it - restored.

## Handle v3 (after Daniel's review: "nothing like his, looks deformed")
He was right: v2 passed every check and the front outline, but from any other angle it was a **flat strap twisted at the top**.
- Cause 1: the handle kept the full 6.9 cm width of the 14-gon belly face while being 3.3 cm thick (2:1 strap). His handle is a
  round tube. Fix: taper the face's Y size to 5 cm on the stub, 3.4 cm after (square cross-section -> round under subdivision).
- Cause 2: the base face slopes 45 degrees down-out and the path turned up at once, dragging a thin fin down the body. Fix: a
  1 cm stub straight out of the belly (tilted up ~30 degrees) before the curve.
- Cause 3: the top joined at the rim and bulged above it; his meets the body clearly under the rim. Fix: join face between two
  cuts at 19.8 and 23.1 cm, about the tube's height.
Lesson: a front orthographic overlay only proves one projection. **Always review at least one 3/4 view and one back view next
to his frames before calling a shape done**, and compare cross-sections (width vs thickness), not only silhouettes.
Also: D:\Assets went offline mid-session (drive not mounted), taking the source video with it; keep the key 1080p grabs in the
lesson folder as they're made.

## Part 5 - Texturing (2:03:46-2:35:40)
- Image Texture into Base Color looks like a print on cardboard: real surfaces need **PBR map sets** (he uses Poliigon; free
  account). Blender 5.0 treats names containing 1001-2000 as UDIMs: switch the node to Single Image.
- Shading workspace (he joins the file browser/image editor away and splits a big Shader Editor on the right). Material Preview =
  fake HDRI lighting to judge materials.
- Wiring by hand: Base Color map = **sRGB**; every other map = **Non-Color**. Normal map (purple) -> **Normal Map node** -> Normal
  (colour to vector). Roughness map -> Roughness (unplug it if you want a buffed/epoxy look). ORM is for game engines; AO rarely
  needed; base colour + normal + roughness = 90 % of materials. The Poliigon add-on does all of this in one click.
- Textures are 2D: objects need UVs. Plate: Tab, A, **U > Unwrap (Angle Based)**; in UV Editing, S/R/G the islands to size the
  texture (30x30 cm scans). Torus primitives come with UVs, but extrusions and lattice changes break them: icing gets seams
  (**Ctrl+E > Mark Seam**) on the outer rim and the inner rim, then Unwrap. Ctrl+RMB drag cuts node links.
- Icing: disconnect the captured colour (keep the bump/roughness), restore his pink + subsurface 1/1/1.
- Donut: the scanned donut map fits the torus UVs directly. Displacement map -> Displacement node -> **Material Output
  Displacement**, material Settings > Displacement = **Displacement and Bump** (EEVEE now supports it), plus a Subdivision (3)
  so there is geometry to push. Restore subsurface.

### My rebuild (test_p5.py, 5/6)
No Poliigon account (I won't create accounts) and no downloads while Daniel was away, so `tex_gen.py` makes original map sets
with numpy: concrete (mottling, grain, air pits), speckled ceramic, icing sugar crystals, fried dough (golden crust, pale oil
band, pores). Wired exactly his manual way. Honest fail: icing UV area-ratio spread 0.41 (target < 0.35) after rim seams +
Angle Based; the thin rim strip skews it. Donut displacement scale 0.004 m (his 0.12 is in the add-on's own units).
Not done yet: parts 6 (mug UV unwrap), 7 (sprinkle scattering with geometry nodes), 8 (lighting, final render).

## Part 6 - UV unwrapping the mug (2:35:40-3:08:50)
- Primitives come pre-unwrapped: everything still cylinder-shaped reads OK, the hand-built handle is garbage. Modifier "On Cage"
  shows the subdivided result while you pick edges.
- Seams (edge mode, Ctrl+E > Mark Seam), with **Live Unwrap** on (UV Editor/3D header Options) so each seam re-unwraps:
  both handle joins, one cut down the handle, a vertical body cut hidden next to the handle (seams clustered in one spot the
  camera can avoid), the underside (/ = local view to get under it). L over an island (delimit Seam) selects that island.
- Island alignment: the scanned ceramic has a dip line that must run level. Align > Auto on one line at a time is tedious;
  the free **Mio3 UV** extension's **Gridify** squares a whole island (Edit > Preferences > Get Extensions, allow online
  access, extensions.blender.org, drag the zip in). Then match texel density across islands (compare square sizes, S / S Y),
  pull thin rows apart where Gridify squeezed them. Overlapping islands are fine for tiled textures, not for painting or games.
- Material tweaks: unplug the scan's roughness and use the slider for shinier ceramic; drop metallic and AO (Ctrl+X deletes a
  node and keeps the link). Concrete too pale: **RGB Curves** S-curve + **Hue/Saturation/Value** saturation down. M mutes nodes.
- Coffee foam: select the mug's inner ring, Shift+D, Esc, **P > Selection** -> new object "Foam"; F fill; I inset, G Z down,
  I again; shade smooth. The raised outer ring is the meniscus: the line that catches light, missing it reads fake.
  Matcaps (viewport shading) show such small shapes. Foam atlas texture: 7, U > Unwrap, scale the UVs over one cell. Unplug
  alpha if it renders see-through.

### My rebuild (test_p6.py, 11/11)
- Seams picked by geometry rules: handle = faces flood-filled out from the far +x face; handle-length cut = the +y inner corner
  row; body cut = the vertex column at 38.6 degrees (back side); rim and foot rings. 4 islands: inside 141, outside 123,
  handle 41, floor 1.
- **Follow Active Quads (the built-in stand-in for Gridify) did not straighten anything**: outside ring spread 0.028 -> 0.034. Two
  traps: it errors if the active face isn't a quad, and my first test measured the inside island instead of the outside.
  So I wrote an exact Gridify for the outside island: U = angle round the mug x mean circumference, V = arc length up the
  profile. Every ring is now level (spread 0.00000), area stretch 0.136. Texel density matched across islands.
- First dip mask came from UV V: wrong on the inside and handle islands (V means height only on the outside) -> patchy
  black/white rim and handle. A dip is a level line in space: mask from object Z + noise wobble, plus a face attribute
  `glazed_inside` so the inside is fully glazed. The level UVs still matter for the speckle pattern across seams.
- Foam: ring radius measured on the subdivided wall (Subdivision pulls the wall inside the cage ring), 64 verts, 1.5 mm into the
  wall. `bmesh.ops.inset_region` does nothing on a lone face; `inset_individual` does. Meniscus 2.5 mm.
- Part 5 fix: his two rim seams leave the icing shells as annuli cut from a dome (stretch 0.41). One more radial seam opens them
  into strips: 0.29, now 7/7.

## Part 7 - Sprinkles (3:09:28-3:46:20)
- Shift+RMB drag places the 3D cursor on a surface. Sprinkle = cylinder, **6 verts** (Subdivision multiplies: 32 would explode),
  tiny radius; Subdivision gives a diamond until **Ctrl+R loop cuts near both ends** hold the caps round; shade smooth.
- Repetition reads fake: make several shapes (short, long, bent, kinked). Put them in a **collection** (M > New Collection),
  untick it so only the scattered copies show. **Origin to Geometry** so each spawns from its middle.
- **Scatter on Surface** (new modifier in 5.0) on the icing: Instance Type Collection, **Pick Instance** on (else the whole
  collection is one instance) + Reset Transform; raise Density; Transform > Alignment Axis cycled to Y (lie flat);
  Randomize rotation 360 on Y + a little X; Surface Offset up slightly (they sink in wet icing a bit, not that much).
- Limit where: **Weight Paint** mode (red = 1, blue = 0) a vertex group; turn on **Front Faces Only** in the brush settings or
  it paints through; edit mode, weight 0, Assign to clear. Then plug the group into **Distribution Mask, not Density**
  (Density would replace 900 with 0-1).
- Overlaps: no circle packing; **Distribution Method Poisson Disk** (only with Density method) + Minimum Distance. Too high looks
  tweezer-placed; keep it a bit chaotic and reroll Seed. Rigid body is overkill.
- Colour: one shared material (Ctrl+L > Link Materials; the number shows users) with **Object Info > Random -> Color Ramp**,
  interpolation **Constant** (real sprinkles are one batch colour each); one primary colour with splashes; never fully
  saturated (contrast looks blow them out). Park the material in a spare slot on the icing to reach it. Sprinkles: a bit
  shiny + **subsurface** (weight 1, radius 1,1,1, tiny scale): the difference between plastic and sugar.
- View Transform AgX look: **Medium High Contrast** / High for finals (None is for grading), Very High for thumbnails.
- Homework: sprinkles on the plate (apply its Solidify first so you paint the right side).

### My rebuild (test_p7.py, 11/11)
- Used his actual node group: `geometry_nodes_essentials.blend` ships in `5.3/datafiles/assets/nodes/`; appended
  'Scatter on Surface' into a NODES modifier.
- **Blender 5.3 API change**: modifier inputs are no longer ID properties. `mod["Socket_2"] = x` raises "id properties not
  supported for this type". Now: `mod.properties.inputs.Socket_N.value = x`, menus take the item name ('Poisson Disk'),
  attribute mode `sock.type = 'ATTRIBUTE'; sock.attribute_name = 'Group'`. Identifiers from `node_group.interface.items_tree`.
- Weight paint emulated: outer shell only (BVH distance to the donut tells the shells apart = front faces only), weight from
  the normal's up-component with a soft shoulder fade and a little hand jitter.
- Result: 605 sprinkles, 6 shapes, 601/605 on painted area, 605/605 resting on the surface and lying flat, 0 overlapping
  centres (min distance 6.8 mm). Instances read back through `depsgraph.object_instances` (parent == Icing).

## Part 8 - Lighting and rendering (3:46:13-4:19:10)
- **Parent** so things move together: select child, Shift-select parent, Ctrl+P > **Object (Keep Transform)** (plain Object can
  reset the location). Children fold under the parent in the outliner. icing > donut > plate > table, foam > mug > table.
- Lamp types: point, sun, spot, area (area ~ point with radius; he uses point and sun). **Sun**: strength ~10 (where the
  slider tops out), blackbody **temperature** (warm). Position irrelevant, only rotation matters (no inverse-square falloff).
  Early-morning angle = a story (cafe, morning coffee).
- A naked sun floods everything: **blockers** (planes, R X Ctrl 90) shape it like a window, throwing the unimportant parts into
  shadow and hinting at a world outside the frame. G Shift+Z moves on the table without lifting.
- Film-noir darkness looks fake: add a **sky** lamp (point, blue-ish tint, high up) and an **indoor bounce** (point, warm-ish,
  off to the side). Work on **one light at a time**, others hidden. **Radius** = shadow softness: small radius shows detail,
  big radius shows form; the sky is huge so its radius must be big. Distance: inverse square, keep fill lamps far away.
  Backspace over a field resets it to default. Collection "Lighting", F2 / batch rename "Blocker".
- EEVEE is a game engine: screen-space bounce vanishes when what bounces leaves the frame. Fixes: **Shadows > Steps = 16**
  (default too low; at least 12), samples (viewport 16 vs render 64, more = less fuzz), a **Light Probe Volume** (grid of
  "ping-pong balls" just above the table, resolution ~4, Bake Light Cache; Viewport Display > Data to see them),
  **Jittered shadows** on the sun (tighter contact shadows; leave the viewport option off, it jitters).
- Retune materials under real light: icing SSS scale .03, sprinkles .008.
- **Depth of field**: camera > Depth of Field, Focus Object = the icing (the eyedropper picks the probe volume first). Smooth
  background = realism + guides the eye.
- **Cycles** = path tracer, physically correct, no probes or hacks, but slow: Preferences > System > Cycles Render Devices,
  **OptiX** for NVIDIA RTX (CUDA otherwise, HIP AMD, oneAPI Intel, Metal Mac), Device GPU; viewport denoise; render
  denoises automatically. Lock camera to view to frame (then unlock). EEVEE is fine if your machine can't do Cycles.

### My rebuild (test_p8.py 7/7, test_p8_cycles.py)
- First lighting pass was wrong in three ways next to his 4:17:30 frame: camera too close (donut filled the frame, plate gone),
  everything washed out (sky 260 W + bounce 55 W drowned the sun), and the sun came from front-left so the shadows fell the
  wrong way. Fix: camera pulled back to frame plate + mug top-right, sky 70 W / bounce 14 W, sun from behind-left (azimuth
  138, elevation 27) so shadows fall front-right like his, and a full window frame of four blockers (one pair shadowed only
  2/6 table test points; frame = 5/6) so only a patch of sun lands on donut + mug.
- Sprinkles were half his size: measured off his final frame (length ~1/10 of the donut width, ~1/45 thick) -> x1.8, Poisson
  distance 12.5 mm, 204 sprinkles (his look). Icing deepened towards his pink.
- Light cache bake works headless: `bpy.ops.object.lightprobe_cache_bake(subset='ALL')` with the probe active.
- Blockers get `visible_camera = False` so they can't leak into frame.
- Cycles exposed two EEVEE-hidden material bugs: his SSS scales (.03 icing, .008 sprinkles) made my 1 cm icing shell pale and
  blotchy and my 7 mm sprinkles washed out, because random-walk SSS really travels through thin shells. 0.006 / 0.0025 fixed it.
  A dark "corner" in the donut hole was the corner of the window's sun patch: opened the window wider.
- Cycles: OptiX on the RTX 5060 Laptop, 256 samples adaptive + denoise, 960x540 in ~15 s. EEVEE 128 samples ~7 s.
- blender-asset-qa (render profile) on Mug + Foam: **pass**, 0 errors. Mug 9,952 tris, watertight, no ngons, 1 island.
  Accepted warnings: Mug 90 % UV overlap (islands share tiled texture space; he says that's fine for tiled textures, not for
  painting/baking), Foam 64 zero-area UV faces in its rim ring (top projection; thin ring at the wall, no visible stretch).

## L04 done: all 8 parts rebuilt headless (P1-2 12/12, P3 8/8, P4 8/8, P5 7/7, P6 11/11, P7 11/11, P8 7/7, P8b 2/2).
Final: out/p8_final_eevee.png, out/p8_final_cycles.png, side by side with his 4:17:30 in out/p8_eevee_cycles_vs_his_41730.jpg.
Still different from his: his mug is brown glaze (mine black, my choice in P4), his table texture is richer, his plate rim is
lit by the sun patch while mine falls half in shade.
