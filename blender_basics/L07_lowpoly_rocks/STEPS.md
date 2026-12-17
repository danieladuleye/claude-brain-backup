# L07 - Grant Abbitt "Low Poly Rocks" quick tips (1H2YaRPfpdM, 2:54, Blender 3.4.1)
https://www.youtube.com/watch?v=1H2YaRPfpdM . Stylized low-poly rock from an icosphere, all ops identical in 4.x/5.x.
Builds on L05: reuses vertex bevel (Ctrl+Shift+B), GG slide, J join, edge bevel. New: icosphere subdivisions as a
poly budget, **Auto Merge Vertices** + vertex slide to collapse verts, M > At Center to turn an edge bevel into a crease.

Study: transcript made here (faster-whisper small.en, CPU; YouTube subs rate-limited), 1 fps frames, contact sheet,
1080p crops. Source: `C:\Users\Eriol\Downloads\blender_study_1H2YaRPfpdM\` (video, `transcript.txt`, `f/`,
`sheets/s01.jpg`, `crops/panel_icosphere.png`, `crops/n_scale.png`, `crops/status_vbevel.png`, `crops/status_ebevel.png`).

**No modifiers in this video**: no Decimate, Displace or Subdivision. Everything is hand edits in Edit Mode.
No material is set up on screen; the intro/outro renders show one flat sand-yellow material (colours below are
sampled from the render, so lighting is baked in = `~`).

Values read on screen: Icosphere Subdivisions 1, Radius 1 m, Generate UVs on (panel 0:22); Scale Z 1.592 (N panel
0:40); vertex bevel Segments 1, Profile 0.5, Affect Vertices, width 0.356 m mid-drag (status bar 0:40); edge bevel
Segments 1, Affect Edges (status bar 2:26); one Vertex Slide Factor 0.425 (panel 2:47). Everything else is by eye.

## Steps (timestamp - operation - values - bpy)
1. 0:04 Delete default cube. `bpy.data.objects.remove(bpy.data.objects['Cube'])`
2. 0:08 Shift+A Mesh > Ico Sphere, **Subdivisions 1**, Radius 1 m, Generate UVs on (default is 2; subdiv 1 = 12 verts,
   20 tris). Low subdiv is the poly budget of the whole rock.
   `bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1)`  bmesh: `bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1)`
3. 0:18 Object mode S Z, **1.592** (N panel; 1.5999 mid-drag). Tall rock. `obj.scale=(1,1,1.592)`
   (apply before edits for Roblox: `bpy.ops.object.transform_apply(scale=True)`)
4. 0:28 Tab, vertex mode, select one vertex, Ctrl+B then **V** (Affect Vertices), drag; or Ctrl+Shift+B directly.
   Segments **1**, Profile 0.5, width ~0.36 m (0.356 read mid-drag). Turns a pointy vertex into a flat facet.
   `bpy.ops.mesh.bevel(offset=0.356, segments=1, affect='VERTICES')`
   bmesh: `bmesh.ops.bevel(bm, geom=[v], offset=0.356, segments=1, affect='VERTICES', profile=0.5)`
5. 0:47 Repeat vertex bevel on a second (lower) vertex, width ~0.3 m. Same call.
6. 1:05 Header > **Auto Merge Vertices** ON (Options/snap area). `bpy.context.scene.tool_settings.use_mesh_automerge=True`
7. 1:10 Select a vertex, **GG** vertex slide onto a neighbour (slide all the way, it merges). Do top and bottom first
   to kill the points, then ~6-8 more around the rock. `bpy.ops.transform.vert_slide(value=1.0)`
   bmesh equivalent (collapse v into neighbour w): `bmesh.ops.pointmerge(bm, verts=[v,w], merge_co=w.co)`
8. 1:31 Fix dents/bad faces: don't slide into a vertex that leaves a concave dent; undo, select two verts across the
   bad face and **J** (Connect Vertex Path) to split it. `bpy.ops.mesh.vert_connect_path()`
   bmesh: `bmesh.ops.connect_verts(bm, verts=[a,b])`
9. 2:05 For a lumpy area, slide one vertex into another to "square it off". Same as step 7.
10. 2:18 Edge mode, select one long edge, Ctrl+B, Segments **1**, width ~0.08 m (small). Creates a thin strip.
    `bpy.ops.mesh.bevel(offset=0.08, segments=1, affect='EDGES')`
11. 2:34 Vertex mode, select the 2 verts at ONE end of the strip, **M > At Center**. The strip becomes a tapered crack/
    crease line across the rock. `bpy.ops.mesh.merge(type='CENTER')`
    bmesh: `bmesh.ops.pointmerge(bm, verts=[a,b], merge_co=(a.co+b.co)/2)`
12. 2:45 Final GG slides to round the silhouette (one read: Vertex Slide Factor **0.425**, Clamp on, Even off).
    `bpy.ops.transform.vert_slide(value=0.425)`
13. (render only) Flat shading, single material, base colour ~#D1AC58 lit / ~#4E3A1B shadow side; ground ~#C3A05D;
    sky gradient ~#DBD093. Suggested Base Color ~#C9A050. `mat.diffuse_color` / Principled `Base Color`.

## Result
~ 30-40 tris, flat-shaded, hand-faceted rock. Refs: `ref_render_front.png` (0:01 intro, large + small rock),
`ref_render_end.png` (2:52 outro cluster), `ref_viewport_zoomout.png` (2:14), `ref_viewport_persp_a.png` (2:30),
`ref_viewport_final.png` (2:47). Only one viewport angle family is shown (user perspective, slight orbit).

## Rules learned
- Subdivisions 1 icosphere is the right start for a rock; never subdivide, only remove.
- Auto Merge + GG is the fastest low-poly reduction: each slide removes a vertex and keeps faces planar-ish.
- Avoid concave dents; J-connect instead of sliding when a slide would cave in.
- Edge bevel + merge one end = cheap crack detail (adds 1-2 tris).
