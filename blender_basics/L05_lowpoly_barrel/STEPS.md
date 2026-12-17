# L05 - Grant Abbitt "Make A Low Poly Barrel - Beginner Tutorial" (0jWLjAaIEMg, 15:08, Blender 2.93)
https://www.youtube.com/watch?v=0jWLjAaIEMg . Stylized low-poly game prop, all ops still identical in Blender 4.x/5.x.
Builds on L01-L04: first hard-surface/low-poly prop; new tools = loop cut count, edge bevel, vertex bevel
(Ctrl+Shift+B), inset, extrude+scale with axis exclusion (Shift+Z), F-fill, J join verts, GG edge slide,
P separate, material slots + Assign, Ctrl+Numpad+ select more.

Study: full transcript (faster-whisper small.en; YouTube subs hit HTTP 429), 1 fps frames, 5 s contact sheets,
1080p crops of the operator panels. Source files: `C:\Users\Eriol\Downloads\blender_study_0jWLjAaIEMg\`
(video, `transcript.txt`, `f/` 1 fps frames, `sheets/`, `crops/`).

Honesty about values: Grant drags most values by eye and never types them. Only these were read on screen:
Cylinder Vertices 16 (said), Radius 1 m, Depth 2 m (panel), loop cut 2, bevel segments 1 (panel, shape 0.5),
bracket extrude scale 1.113 (panel, 4:56). Everything marked `~` is measured from frames/estimated; tune by
comparing against `ref_*.png`. No triangle count is shown; the scripted result below is ~ 300 tris per barrel.

## Steps (timestamp - operation - values - bpy)
1. 1:58 Delete default cube. `bpy.data.objects.remove(bpy.data.objects['Cube'])`
2. 2:05 Shift+A Mesh > Cylinder, Vertices **16** ("divisible by 4 so it can be quartered with mirrors"),
   Radius 1 m, Depth 2 m, Cap N-Gon, Generate UVs on.
   `bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=1, depth=2, end_fill_type='NGON')`
   Rule: decide primitive params before editing; the panel is gone after the first edit.
3. 2:45 Edit mode, Ctrl+R on a vertical edge, wheel to **2** cuts, right-click (no slide). Cuts at z = +-0.333.
   `bpy.ops.mesh.loopcut_slide(MESH_OT_loopcut={"number_cuts":2,"edge_index":<vertical edge>}, TRANSFORM_OT_edge_slide={"value":0})`
   bmesh: `bmesh.ops.subdivide_edges(bm, edges=vertical_edges, cuts=2, use_grid_fill=False)`
4. 3:06 Edge mode, Alt+LMB both new loops, S scale out (barrel belly) ~1.15 (by eye).
   `bpy.ops.transform.resize(value=(1.15,1.15,1))` - only XY in effect since loops are flat; bmesh `scale` op with
   `vec=(1.15,1.15,1)` about the origin.
5. 3:24 Ctrl+B edge bevel on both loops, Segments **1**, Shape 0.5, width ~0.17 m (each loop becomes a 2-edge
   band = the metal hoop region). `bpy.ops.mesh.bevel(offset=0.17, segments=1, affect='EDGES')`
   bmesh: `bmesh.ops.bevel(bm, geom=loop_edges, offset=0.17, segments=1, affect='EDGES', profile=0.5)`
6. 4:11 Object mode, Shift+D, X: duplicate along X (version A = one mesh for game; version B = separate hoops
   for sculpting). For Roblox, do version A only.
7. 4:28 (A) Face mode, Alt+LMB the two hoop face loops (the faces created by the bevel), E extrude, S, Shift+Z,
   scale **1.113** (panel). `bpy.ops.mesh.extrude_region_move(); bpy.ops.transform.resize(value=(1.113,1.113,1))`
   bmesh: `r=bmesh.ops.extrude_face_region(bm, geom=hoop_faces)`; scale new verts in XY by 1.113 about z axis.
   (B variant 5:11: Shift+D faces, Esc, P > Selection, then extrude+scale on the hoop object. bmesh: duplicate +
   `bpy.ops.mesh.separate(type='SELECTED')`.)
8. 6:50 Face mode, select top and bottom caps, I inset, thickness ~0.12 m (rim of planks).
   `bpy.ops.mesh.inset(thickness=0.12, use_individual=True)`; bmesh `inset_individual(bm, faces=caps, thickness=0.12)`
9. 7:10 E then right-click (extrude in place), S Z inwards (scale in Z only) so both inner caps sink ~0.15 m.
   `bpy.ops.mesh.extrude_region_move(TRANSFORM_OT_translate={"value":(0,0,0)}); bpy.ops.transform.resize(value=(1,1,0.85))`
   (scale about origin; z 1.0 -> 0.85). bmesh: extrude_face_region on both inner caps, then `v.co.z *= 0.85`.
10. 7:38 Notches: edge mode, pick a top-rim vertical edge (rim outer/inner edge), Ctrl+B bevel down ~0.08 m,
    Delete > Faces on the triangular wedge, select an open edge, F, F (Blender 2.9+ fills both sides).
    Second notch smaller ~0.05. Repeat 1-2 on the bottom rim, random positions.
    bpy: `bevel(offset=0.08, segments=1, affect='EDGES')`, `bpy.ops.mesh.delete(type='FACE')`, `bpy.ops.mesh.edge_face_add()` x2.
    Simpler scriptable equivalent: select the rim top face of one plank and translate it down -0.08 in Z.
11. 8:43 Undulation: select a few top-rim edges, G Z (Shift for fine) +-0.02..0.05; extrude 1-2 plank faces up
    ~0.04 so a plank sticks out; same on the bottom. bmesh: `bmesh.ops.translate(bm, verts=..., vec=(0,0,dz))`
    with seeded random dz per plank (seed it so the build is repeatable).
12. 9:42 Hoop dents: vertex mode, a hoop corner vert, Ctrl+Shift+B vertex bevel ~0.06 m (do NOT let it reach the
    neighbouring edge), select the two new verts, J join (vert connect), GG to slide one along.
    `bpy.ops.mesh.bevel(offset=0.06, affect='VERTICES'); bpy.ops.mesh.vert_connect_path()`
    bmesh: `bmesh.ops.bevel(..., affect='VERTICES')` + `bmesh.ops.connect_verts`.
    Then 10:28 G Z a few hoop edge pairs down ~0.02 for wobble. Two dents per barrel.
13. 11:17 Shading tab. Material "Wood": Principled Base ~#885E3F (sampled lit side; darker sides ~#5A3A25),
    Roughness ~0.8 ("more roughness looks better for low poly"), desaturated toward yellow.
14. 12:25 Material "Metal": Metallic 1.0, Base ~#3B3A35 (dark) - renders up to #717E74 where it catches light.
15. 13:02 One-mesh version: add slot 2 = Metal, edit mode face select, Alt+LMB hoop face loops, Ctrl+Numpad+
    (select more) to grow onto the hoop's top/bottom faces, Assign. bpy: `obj.data.materials.append(metal)`;
    set `f.material_index = 1` for hoop faces (bmesh, the faces produced by step 7 extrude + side walls).
16. 14:16 Floor: plane scaled up, under the barrel, material "Floor" darker wood. Eevee: Ambient Occlusion +
    Screen Space Reflections on (Blender 4.2+/5.x EEVEE Next: these are always-on raytracing/AO settings; use
    `scene.eevee.use_raytracing=True`). Background in refs ~#2C3548 blue-grey gradient.
17. Final shot (0:00-0:20, 15:00): stack of 5 barrels, one lying on its side, duplicated and rotated
    (the "varied top and bottom" means flipped copies look different).

## Roblox notes
- Use version A (single mesh, 2 material slots). Scale: 1 m radius / 2 m tall is a big barrel; for Roblox
  scale to ~1.5 x 2 studs or set in Studio. Apply scale before export.
- Flat shading suits the style: keep Shade Flat (or Smooth by Angle 30). No subdivision.

## References
`ref_threequarter_stack_a.png`, `_b`, `_c`, `ref_side_stack.png` (0:02-0:14 hero render) and
`ref_final_render.png` (15:05). The video never shows a clean orthographic front/side of a single barrel;
for orthographic comparison use 1 fps frames `f/0415.jpg`-`f/0440.jpg` (side view of the finished shape before notches).
