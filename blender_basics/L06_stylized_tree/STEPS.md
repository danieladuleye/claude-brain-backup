# L06 - Polygon Runway "Blender Stylized Trees Tutorial" (jNDYp8aqiyw, 13:33, uploaded 2026-04-17, Blender 5.1.0)
https://www.youtube.com/watch?v=jNDYp8aqiyw . A stylised painterly tree: curve-pipe trunk, icosphere canopy,
leaf cards scattered with geometry nodes, toon shading (Shader to RGB > Map Range > Constant Color Ramp).
Builds on L01-L05. New tools: merge to one vertex (M > At Center), vertex extrude, Convert to Curve, curve Bevel
Depth/Resolution, Alt+S curve radius with proportional editing, Alt+D linked duplicate, Ctrl+J join, leaf card from a
plane, Geometry Nodes (Mesh to Volume, Distribute Points in Volume, Instance on Points, Random Rotation/Value,
Set Material, Sample Nearest Surface, Store Named Attribute), EEVEE toon ramp, instancer attribute in a shader.

Study: transcript via faster-whisper small.en (YouTube subs HTTP 429), 1 fps frames, 5 s contact sheets, 1080p
crops of the operator panel and properties/node panels. Source: `C:\Users\Eriol\Downloads\blender_study_jNDYp8aqiyw\`
(video, `transcript.txt`, `f/`, `sheets/`, `crops/op*.jpg` operator-panel tiles 0-340 s, `crops/full_<sec>.png`).

Honesty about values: the operator panel (bottom-left) is **collapsed in every frame** (Add Ico Sphere, Move, Resize,
Duplicate Linked show only the title), so no transform/primitive values can be read; all are by eye and marked `~`.
Values read off the screen: curve Bevel Depth **0.366 m**, Resolution **2** (props, 1:46); Mesh to Volume Density
**1.000**, Voxel Amount **64**, Interior Band Width **0.2 m**; Distribute Points in Volume Random, Density **26.410**
(6:50) then **79.510** in the final setup (11:40); Random Rotation Min Zenith 0 / Max Zenith 180 deg; Random Value
Min **0.690** Max **1.000** (6:50), final ~0.840 / ~0.910 (small text, 11:40); Map Range From Min **-0.420**, From
Max 1.000, To 0..1; Leaf ramp Constant, 4 stops, active stop 2 at Pos **0.649**; Tree ramp stop 1 Pos **0.277**,
stop colour Hex **#A55D46** (HSV 0.039/0.575/0.647, read off the picker, 12:15).

## Steps (timestamp - operation - values - bpy)
1. 0:30 Default cube, Edit mode, A, M > At Center (one vertex at origin).
   `bpy.ops.mesh.merge(type='CENTER')`; bmesh: `bmesh.ops.pointmerge(bm, verts=bm.verts[:], merge_co=(0,0,0))`
2. 0:40 Numpad 1, vertex mode, E repeatedly upward: ~4 verts in a slight zig-zag, trunk height ~1.6 m.
   `bpy.ops.mesh.extrude_vertices_move(TRANSFORM_OT_translate={"value":(dx,0,dz)})`
   bmesh: `r=bmesh.ops.extrude_vert_indiv(bm, verts=[v]); r['verts'][0].co += Vector(...)` (two verts out: one edge).
   Suggested path: (0,0,0) (0.05,0,0.5) (-0.05,0,0.9) (0.1,0,1.2) ~.
3. 0:56 Select a middle vertex, Shift+D, move a little, E out to the other side = second branch (a "Y" shape;
   ends ~(-0.45,0,1.55) and ~(0.4,0,1.6)). Then rotate view and G the tips in Y (~ +-0.2) so it is not planar.
   Note Shift+D makes a disconnected vertex: in bmesh just extrude from the fork vertex instead (connected is fine
   for a curve; Convert to Curve makes one spline per chain).
4. 1:22 Object mode, right-click > Convert To > Curve. `bpy.ops.object.convert(target='CURVE')`
5. 1:35 Object Data > Geometry > Bevel: Round, Depth **0.366 m**, Resolution **2**, Fill Caps off.
   `cu=obj.data; cu.bevel_mode='ROUND'; cu.bevel_depth=0.366; cu.bevel_resolution=2; cu.use_fill_caps=False`
   (Curve Deform Radius stays checked - needed for Alt+S.)
6. 1:46 Edit mode, select the branch tip points, O proportional on, Alt+S radius down (~0.2), wheel to grow falloff so
   the taper runs down the branches. bpy: set `p.radius` per spline point by hand, e.g. tips 0.2, fork 0.6, base 1.0 ~:
   `for s in cu.splines: for p in s.points: p.radius = ...` (poly splines use `.points`).
7. 2:22 Select bottom point, E, Z down ~0.15 m; proportional off; Alt+S wider (radius ~1.6 ~) = flared root.
8. 2:41 Object mode, Shift+A Icosphere (defaults: subdivisions 2, radius 1 m - panel collapsed, not changed), G up to
   the fork, S bigger ~1.2. `bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1, location=(0,0,2.2))` ~.
9. 2:54 Alt+D linked duplicate, move to the side, S smaller ~0.75; 3:04 Alt+D again, move up, smaller ~0.6.
   `bpy.ops.object.duplicate_move_linked(TRANSFORM_OT_translate={"value":(0.9,0,-0.2)})` ~.
   Script equivalent: three icospheres at ~(0,0,2.2) r1.2, (0.9,0.1,2.0) r0.75, (0.3,-0.2,2.9) r0.6.
10. 3:14 Select all three, Ctrl+J join (canopy = one object "Icosphere", used only as the leaf volume).
    `bpy.ops.object.join()`
11. 3:25 Leaf card: Shift+A Plane, G Y forward, Edit, Numpad 7, S X narrow (~0.5) ; Ctrl+R **2** cuts (said), right-click;
    select the two verts of each end column and S them together = pointed tip and stem end (diamond outline).
    `bpy.ops.mesh.primitive_plane_add(size=2)`; `loopcut_slide(MESH_OT_loopcut={"number_cuts":2,...}, TRANSFORM_OT_edge_slide={"value":0})`
12. 3:58 Select the 4 middle verts, G Z up slightly (~0.1) = bend/crease along the leaf.
13. 4:05 Select all, G Y so the stem end sits on the origin (origin at the back of the leaf).
14. 4:12 Ctrl+R 1 cut across the middle, right-click; select the two side verts, GG slide back a little; same on the
    other side = rounded outline. `bmesh.ops.subdivide_edges(..., cuts=1)` + move verts.
15. 4:29 Object mode, Shade Smooth; rename "Leaf"; S smaller (~0.2); Ctrl+A Scale. Also Ctrl+A Scale on the canopy.
    `bpy.ops.object.shade_smooth(); bpy.ops.object.transform_apply(scale=True)`
16. 5:04 Canopy: Geometry Nodes, New. Group Input > **Mesh to Volume** (Density 1.000, Amount, Voxel Amount 64,
    Interior Band Width 0.2 m) > **Distribute Points in Volume** (Random, Density 26.41 first, 79.51 final, Seed 0) >
    **Instance on Points** (Instance = Object Info "Leaf" dragged in; Rotation = **Random Rotation** Min Zenith 0, Max
    Zenith 180, Seed 0; Scale = **Random Value** Float Min 0.69 Max 1.0, final ~0.84/0.91) > Group Output.
    bpy: `ng=bpy.data.node_groups.new("GeometryNodes",'GeometryNodeTree')`; nodes `GeometryNodeMeshToVolume`,
    `GeometryNodeDistributePointsInVolume`, `GeometryNodeInstanceOnPoints`, `GeometryNodeObjectInfo`,
    `FunctionNodeRandomValue`; Random Rotation is a Blender 5 utility node group (if missing, use Random Value
    FLOAT_VECTOR min (0,0,0) max (2pi,2pi,2pi)). `mod=obj.modifiers.new("GeometryNodes",'NODES'); mod.node_group=ng`.
17. 7:26 Material "Leaf", then **Set Material** after Instance on Points (Material = Leaf).
18. 8:08 Painterly normals: **Normal** input + Group geometry into **Sample Nearest Surface** (data type switched
    Float > **Vector**), then **Store Named Attribute** on the instances: type Vector, domain **Instance**, name
    **"normals"**. (Order: Instance on Points > Store Named Attribute > Set Material > Output.)
19. 9:28 Leaf shader: **Attribute** node, type **Instancer**, name "normals" > Vector into a **Diffuse BSDF** Normal,
    Roughness 1.0 > **Shader to RGB** > **Map Range** (From Min **-0.420**, From Max 1.0, To 0..1, clamp) >
    **Color Ramp** Constant, 4 stops distributed evenly then tuned (active stop 2 Pos 0.649) > Material Output.
    Leaf ramp stops (sampled from the ramp bar, 11:40): **#3B544C** (blue-dark green), **#6EA565**, **#DDE142**,
    near-white end changed to a bright cream. Hue shifts toward blue in the dark and yellow in the light.
    In EEVEE, enable viewport Scene Lights + Scene World so it reacts to the light.
20. 11:56 Trunk: Shade Smooth, duplicate the material as "Tree" (same Diffuse > Shader to RGB > Map Range > Constant
    ramp, no normals attribute). Ramp: **#31100C** (dark), stop at Pos 0.277 = **#A55D46** (read), lighter stops
    changed toward warm orange/cream (exact ends not captured ~).
21. Final render colours, sampled from the flat-lit final shot (13:05): leaf light **#BCB771**, leaf shadow **#2B6643**,
    trunk lit **#733723**. Sky/grass are scene dressing, not part of the asset.

## Roblox notes
- The geometry-nodes leaves and the Shader-to-RGB toon ramp do not export to Roblox. For a Roblox asset: apply the
  GN modifier (Object > Apply, leaf instances become real mesh), cap the leaf count (~150-250 leaves x 8 tris), convert
  the trunk curve to mesh (`bpy.ops.object.convert(target='MESH')`, ~200-400 tris at resolution 2), and bake or vertex-
  paint the three ramp tones (dark/mid/light by the sampled canopy normal) instead of the shader.
- The canopy icospheres are a volume only: hide/delete them after applying the leaves.

## Refs
`ref_final_scene.png`, `ref_final_scene_b.png` (final render, 13:05/13:25), `ref_viewport_threequarter_shaded.png`
(final viewport + node setup, 11:40), `ref_leaves_grey_nodes.png` (first GN setup, 6:50), `ref_trunk_curve_bevel.png`
(curve bevel panel, 1:46), `ref_icosphere_blockout.png` (2:52), `ref_leaf_card.png` (4:06). The video shows the
asset only from front/three-quarter angles; no side/top views exist.
