---
tags: [blender, modelling, hard-surface, subd, bpy, reference, ai-workflow]
date: 2026-11-18
---

# Blender manual deep dive: modelling for scripts (Blender 5.3)

What this is: a working reference for modelling in Blender through Python. It comes from reading the bundled manual RST (every page under `modeling/meshes` and `modeling/modifiers`, plus object shading, materials intro, Principled BSDF, material slots and the glossary). Every bpy name below was checked against the bundled API RST, and every enum and default was checked by introspection in headless Blender 5.3.0.

Tested companion recipe: `C:\Users\Eriol\OneDrive\Documents\Assets\03 Blender and 3D\tools\subd_hardsurface_recipe.py`. Its renders and `subd_recipe_metrics.json` are saved in the same folder.

Manual source: `...\Claude Extensions\ant.dir.gh.blender.blender-mcp\blmcp\data\manual`. API source: `...\blmcp\data\api`.

Units: Blender works in metres. A prop modelled at real size is tiny, and several **defaults are written for metre-sized objects**. At pistol scale these defaults wreck a model, so set them yourself every time:

| Property | Default | What it does at prop scale |
|---|---|---|
| `BevelModifier.width` | 0.1 (100 mm) | swallows the whole part |
| `MirrorModifier.merge_threshold` | 0.001 (1 mm) | welds 1 mm detail at the seam |
| `WeldModifier.merge_threshold` | 0.001 | same problem |
| `RemeshModifier.voxel_size` | 0.1 | output is a blob |
| `SolidifyModifier.thickness` | 0.01 (10 mm) | far too thick |
| `uv.unwrap margin` | 0.001 | fine |

---

## 0. Data model you must know before scripting (4.0+ / 5.x)

- **Edge and face flags are attributes now:**
  - `sharp_edge` (bool, edge): Mark Sharp
  - `sharp_face` (bool, face): flat shading
  - `crease_edge` and `crease_vert` (float): SubD creases
  - `bevel_weight_edge` and `bevel_weight_vert` (float)
  - `custom_normal` (face corner): custom split normals
- **In bmesh, use float layers by those names:** `bm.edges.layers.float.get("crease_edge") or ....new("crease_edge")`, and the same for `"bevel_weight_edge"`. In bmesh, `e.smooth = False` writes `sharp_edge`.
- **Mesh helpers:**
  - `me.edge_creases_ensure()`, `me.vertex_creases_ensure()`
  - `me.shade_smooth()`: removes `sharp_face` and keeps `sharp_edge`
  - `me.shade_flat()`
  - `me.normals_split_custom_set(list_per_corner)` and `me.normals_split_custom_set_from_vertices(...)`
  - `me.has_custom_normals`
  - `me.corner_normals`: per corner, read-only `.vector`
  - `me.normals_domain`: returns 'POINT', 'FACE' or 'CORNER', which tells you which shading path is active
- **Auto Smooth no longer exists:**
  - `bpy.ops.object.shade_auto_smooth(angle=...)` adds the **Smooth by Angle** modifier (a geometry-nodes asset) and pins it last (`Modifier.use_pin_to_last`).
  - `shade_smooth` and `shade_flat` remove that modifier.
  - `bpy.ops.object.shade_smooth_by_angle(angle, keep_sharp_edges)` sets `sharp_edge` destructively instead.
  - The edit-mode equivalent is `bpy.ops.mesh.set_sharpness_by_angle(angle, extend)`.
- **Free normals** (5.x) are object-space vectors set by the Set Mesh Normal node in Free mode. They are fast, but they do not update when the mesh deforms, so use them on static meshes only.
- **Applying modifiers without operator context:**
  ```python
  me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
  ob.modifiers.clear()
  ob.data = me
  ```
  The operator route also works: `bpy.ops.object.modifier_apply(modifier=name)` with the object active. The manual warns that applying a modifier that is not first in the stack applies it **as if it were first**.
- Modifiers evaluate top to bottom. New ones go to the bottom. Stack order is the design decision: Mirror must come before SubD, or you get two surfaces that never merge.

## 1. Blockout

| Tool | bpy | Settings that matter | Gotchas |
|---|---|---|---|
| Primitives | `bmesh.ops.create_cube(bm, size, matrix, calc_uvs)`, `create_cone`, `create_circle`, `create_grid`, `create_uvsphere`, `create_icosphere` | `size` is the full edge length (2 = ±1). Cylinder op `mesh.primitive_cylinder_add(vertices, radius, depth, end_fill_type='NGON'|'NOTHING'|'TRIFAN')`. | Use an n-gon cap for a SubD cage only if the cap gets a holding loop. Use a triangle fan only for low poly. |
| Loft rings (best for scripts) | `bm.faces.new((a[i],a[j],b[j],b[i]))` between rings of equal length | Make each cross-section a grid; its boundary is the ring and its inside fills the caps with quads. | Call `bmesh.ops.recalc_face_normals` after building. |
| Extrude | `bmesh.ops.extrude_face_region`, `extrude_edge_only`, `extrude_discrete_faces`; op `mesh.extrude_region` | Region extrude: only the border loop is extruded and the inner region moves along. | Extruding a fully closed volume just duplicates it. "Dissolve Orthogonal Edges" = Extrude Manifold. |
| Inset | `bmesh.ops.inset_region` / `inset_individual`; op `mesh.inset(thickness, depth, use_even_offset, use_edge_rail, use_individual, use_outset, use_boundary)` | `use_even_offset` on. Depth inset = panel or recess. | This is the clean SubD way to make a panel; prefer it to a Boolean. |
| Loop cut | op `mesh.loopcut_slide` (macro of `MESH_OT_loopcut` + `TRANSFORM_OT_edge_slide`); bmesh `subdivide_edgering(edges, cuts, interp_mode, smooth, profile_shape)` | Cuts stop at poles, tris and n-gons. | Interactive-only in practice. For scripts, add stations to the loft, or use `subdivide_edgering` on a selected ring. |
| Offset edge loops | op `mesh.offset_edge_loops_slide`; bmesh `offset_edgeloops(edges, use_cap_endpoint)` | Adds a loop on both sides of the selected loop. | This is the manual way to add support loops. |
| Bisect | `bmesh.ops.bisect_plane(bm, geom, dist, plane_co, plane_no, clear_inner, clear_outer)` | `clear_inner` deletes the side behind the normal. | Snap near-plane verts to x = 0 afterwards so Mirror merges them. |
| Symmetrize | op `mesh.symmetrize(direction='NEGATIVE_X'...)`; bmesh `symmetrize` | Directions: NEGATIVE_X, POSITIVE_X, ... | Snap to Symmetry fixes near-symmetric meshes by matching vertex pairs. |
| Spin / Screw | bmesh `spin`; op `mesh.spin(steps, angle, center, axis)` | Merge the duplicate seam after a full 360. | The Screw modifier works in object space around the origin. The Screw operator works in world space around the cursor. |
| Bridge / Grid fill | `bmesh.ops.bridge_loops`, `grid_fill`; op `mesh.bridge_edge_loops(number_cuts, interpolation='SURFACE')`, `mesh.fill_grid(span, offset, use_interp_simple)` | Grid fill works best when opposite sides have equal vertex counts. | "Loops not connected" means the edge chains are not connected into one closed loop. |
| Mirror modifier | `use_axis=(True,False,False)`, `use_bisect_axis`, `use_bisect_flip_axis`, `use_clip=True`, `use_mirror_merge=True`, `merge_threshold`, `mirror_object` | Mirrors across the **object origin**, or across `mirror_object`. Bisect cuts geometry that crosses the plane. | Put the origin on the plane. Clipping locks plane vertices in place. Flip UV and offset settings are for baking overlap. |
| Lattice / Simple Deform / Cast | `LatticeModifier.object`, `SimpleDeformModifier.deform_method` (TWIST/BEND/TAPER/STRETCH), `CastModifier` | Taper and bend are measured from the origin along a local axis. | They work in local space, so apply scale first. Cast also needs scale applied. |

**Cage rules (manual, Structure page plus Subdivision Surface):**
- Quads subdivide predictably.
- Poles (3, 5 or more edges) pinch. Find them with `bpy.ops.mesh.select_by_pole_count(pole_count=4, type='NOTEQUAL')`.
- **Non-contiguous normals** make that region fall back to "Simple" subdivision. Run `bmesh.ops.recalc_face_normals` first.
- Select non-manifold geometry with `mesh.select_non_manifold(use_wire, use_boundary, use_multi_face, use_non_contiguous, use_verts)`.

## 2. SubD hard-surface: support loops and creases

**Subdivision Surface modifier (`'SUBSURF'`):**

| Property | Value / notes |
|---|---|
| `subdivision_type` | CATMULL_CLARK or SIMPLE |
| `levels` (viewport) | default 1. Never set it above `render_levels`. |
| `render_levels` | 2 for props |
| `quality` | 1–10, default 3. Only used with `use_limit_surface`. Higher values make creases more accurate. |
| `use_limit_surface` | True |
| `use_creases` | True |
| `use_custom_normals` | Interpolates existing custom normals. Without it, new faces take the normal of their original face. |
| `boundary_smooth` | ALL or PRESERVE_CORNERS |
| `uv_smooth` | NONE, PRESERVE_CORNERS, PRESERVE_CORNERS_AND_JUNCTIONS, PRESERVE_CORNERS_JUNCTIONS_AND_CONCAVE, PRESERVE_BOUNDARIES (default), SMOOTH_ALL |
| `show_only_control_edges` | "Optimal Display" |

Ctrl-1/2/3 sets viewport levels only.

**How to control sharpness, in order of preference for game props:**

1. **Support (holding) loops.** A loop at distance d from an edge gives a fillet of roughly d after SubD.
   - Script trick: a Bevel with **`segments=2, profile=1.0`** puts the middle vertex back on the corner. That is exactly two holding loops at ±width. This is the same as the manual's "Support Loops" custom-profile preset.
   - Bake it with `limit_method='WEIGHT'`, `edge_weight="bevel_weight_edge"`, and tag edges by angle (> 30°).
   - **Use one width everywhere.** A 4 mm nose bevel mixed with 0.5 mm elsewhere kinked all four nose corners. Shape big radii with real geometry instead (arc rings), and keep the support width uniform.
2. **Creases** (`crease_edge` 0–1; Shift-E; `transform.edge_crease(value)`).
   - Use 0.3–0.7 for a tightened soft edge.
   - **1.0 is a mathematically sharp corner, so also mark it sharp** (`e.smooth=False`). Otherwise smooth normals smear across it. Measured: a 76° corner-to-face normal mismatch at crease 0.8 unmarked.
   - The Solidify modifier sets inner, outer and rim creases (`edge_crease_inner/outer/rim`).
   - The Wireframe modifier can crease its junctions (`use_crease`, `crease_weight`).
3. **Vertex crease** (`crease_vert`) sharpens a corner point only.

**Bevel modifier (`'BEVEL'`), with the bpy names:**

| Property | Values and notes |
|---|---|
| `affect` | EDGES or VERTICES |
| `offset_type` | OFFSET, WIDTH, DEPTH, PERCENT, ABSOLUTE |
| `width` | Use `width_pct` with PERCENT. |
| `segments` | |
| `profile` | 0.5 = round, 1.0 = square/support |
| `profile_type` | SUPERELLIPSE or CUSTOM |
| `limit_method` | NONE, ANGLE (default, `angle_limit` 30°), WEIGHT, VGROUP |
| `use_clamp_overlap` | |
| `loop_slide` | Off can give more even widths. |
| `miter_outer` | MITER_SHARP, MITER_PATCH, MITER_ARC |
| `miter_inner` | MITER_SHARP or MITER_ARC |
| `spread` | |
| `vmesh_method` | ADJ (grid fill) or CUTOFF |
| `harden_normals` | Creates `custom_normal` if missing. |
| `mark_seam`, `mark_sharp` | |
| `material` | -1 = use the neighbour's material |
| `face_strength_mode` | FSTR_NONE, FSTR_NEW, FSTR_AFFECTED, FSTR_ALL |

Measured on the recipe:
- **`miter_outer='MITER_PATCH'`** cut the worst smooth-edge dihedral from 134.6° to 73.1° and removed all valence-6 poles at pocket corners.
- **`miter_inner='MITER_ARC'` broke the mesh** (2,368 non-manifold edges). Never use it for support loops.

**`bmesh.ops.bevel` trap:**
- Its defaults are `affect='VERTICES'` and `segments=0`.
- Its enum spellings differ from the modifier's: miters are 'SHARP', 'PATCH', 'ARC' and face strength is 'NONE', 'NEW', 'AFFECTED', 'ALL'.
- Always pass `affect='EDGES'` and `segments` explicitly.

**Edit-mode op:** `mesh.bevel(offset_type, offset, offset_pct, segments, profile, affect, clamp_overlap, loop_slide, mark_seam, mark_sharp, material, harden_normals, face_strength_mode, miter_outer, miter_inner, spread, vmesh_method)`.

**Where support loops end:** loops that stop on a flat face leave n-gons or triangles there. That is harmless **only if the face is planar**: Catmull-Clark of a planar region stays planar. The pinch comes from n-gons that touch curvature, or concave n-gons whose centre lies outside the face.

## 3. Mid-poly: bevel plus weighted normals (the game-ready alternative to SubD)

- **Stack:** Bevel (`segments` 2–3, `profile` 0.5–0.7, `limit_method='ANGLE'` 30°, `harden_normals=True` or `face_strength_mode='FSTR_AFFECTED'`) → Weighted Normal.
- **Weighted Normal modifier (`'WEIGHTED_NORMAL'`):**
  - `mode`: FACE_AREA (default), CORNER_ANGLE or FACE_AREA_WITH_ANGLE.
  - `weight`: 1–100, 50 = neutral; higher favours the big faces.
  - `thresh`: default 0.01, treats near-equal areas as equal.
  - `keep_sharp`: respects `sharp_edge`.
  - `use_face_influence`: reads face strength set by the Bevel or by `mesh.mod_weighted_strength(set, face_strength='WEAK'|'MEDIUM'|'STRONG')`.
  - `vertex_group`, `invert_vertex_group`.
- The manual: with Face Influence, if weak, medium and strong faces meet at a vertex, **only the strong face's normal counts**.
- Weighted Normal needs smooth shading. In 4.1+ there is no auto-smooth toggle, so call `me.shade_smooth()` and let `sharp_edge` and the modifier split normals.
- **Edit-mode equivalents** (custom normals live on face corners):
  - `mesh.average_normals(average_type='CUSTOM_NORMAL'|'FACE_AREA'|'CORNER_ANGLE', weight, threshold)`
  - `mesh.set_normals_from_faces(keep_sharp)`
  - Merge, Split, Point to Target, Copy/Paste Vector, Smooth Vectors, Reset Vectors
  - Add or remove the data with `mesh.customdata_custom_splitnormals_add` / `_clear`

## 4. Booleans and cleanup

**Boolean modifier (`'BOOLEAN'`):**

| Property | Values and notes |
|---|---|
| `operation` | INTERSECT, UNION, DIFFERENCE (default) |
| `operand_type` | OBJECT or COLLECTION. With FLOAT, a collection cannot INTERSECT. With EXACT, an **empty** collection removes the object's own self-intersections. |
| `solver` | EXACT (default, slow, handles overlap), FLOAT (fast, no overlap; `double_threshold`), MANIFOLD (fastest, manifold input only, plus the special case of Difference with a plane) |
| `use_self` | Exact only: self-intersection |
| `use_hole_tolerant` | Exact only: for non-manifold input; slow |
| `material_mode` | INDEX or TRANSFER |

- The edit-mode version is `mesh.intersect_boolean(operation, use_swap, use_self, threshold, solver='EXACT'|'FLOAT')`.
- Knife Intersect gives cuts without removing anything.
- Knife Project (`mesh.knife_project(cut_through)`) projects a curve or open mesh along the **view**, so it is awkward headless.

**SubD-safe boolean workflow (measured):**
1. **Plan cage loops where the cut will land.** Make the cutter faces coincide with existing loops. Then the boolean only pushes existing quads in.
   - The same cuts dropped on a coarse cage produced 46 concave splits, 13-edge poles, 439 edges over 80° and pinching.
   - The planned cage produced 2 concave splits, 0 n-gons out, 0 non-manifold and a clean render.
2. Cut the **full closed** mesh (Exact), then bisect to the half for Mirror. A cutter that crosses an open mirror boundary is non-manifold input.
3. Clean before anything is subdivided:
   - `remove_doubles(dist ≈ 0.001 mm)`
   - `dissolve_degenerate(dist)`
   - delete loose verts
   - `connect_verts_concave(faces)`: a concave n-gon folds under Catmull-Clark
   - `connect_verts_nonplanar(angle_limit 1°)`
   - `recalc_face_normals`
   - assert 0 non-manifold edges (`e.is_manifold`)
4. **Do not run `dissolve_limit` across the whole mesh at that stage.** It deletes the planned flat loops.
5. **Bevel the full mesh, then halve it.** Beveling edges that end on the mirror-plane boundary left triangles and 12 non-manifold edges after Mirror merged it back.

**Cleanup ops** (Mesh → Clean Up):

| Tool | bpy | Notes |
|---|---|---|
| Delete Loose | `mesh.delete_loose(use_verts, use_edges, use_faces)` | |
| Decimate | `mesh.decimate(ratio, use_symmetry, symmetry_axis)` | |
| Degenerate Dissolve | `mesh.dissolve_degenerate(threshold)` | |
| Limited Dissolve | `mesh.dissolve_limited(angle_limit=5°, use_dissolve_boundaries, delimit={'NORMAL','MATERIAL','SEAM','SHARP','UV'})` | |
| Make Planar | `bmesh.ops.planar_faces` | |
| Split Non-Planar / Concave | `connect_verts_nonplanar` / `connect_verts_concave` | |
| Merge by Distance | `mesh.remove_doubles(threshold, use_unselected, use_sharp_edge_from_normals)` | `use_sharp_edge_from_normals` keeps custom-normal sharp edges as Sharp marks. |
| Fill Holes | `bmesh.ops.holes_fill(edges, sides)` | |

- Triangles to quads: `mesh.tris_convert_to_quads(face_threshold, shape_threshold, topology_influence, uvs, vcols, seam, sharp, materials)`. The manual tip is topology influence 100–130% with max angle 180°.
- **Non-destructive cleanup:**
  - Weld modifier: `mode` ALL or CONNECTED, `merge_threshold`, `loose_edges`.
  - Edge Split modifier: legacy. The manual says to use custom normals instead.

## 5. Curved and compound surfaces (grips, guards, housings)

- Build the section as an **octagon-like ring**, not a square. The chamfered corners subdivide into an even radius.
  - Taper by scaling each ring.
  - Rake by offsetting each ring.
  - **Wide ring spacing = soft round-over. Tight spacing = crisp edge.**
  - Recipe grip: max smooth dihedral 32.3°, 0 folded faces, clean zebra.
- **Shrinkwrap modifier (`'SHRINKWRAP'`):**
  - `wrap_method`:
    - NEAREST_SURFACEPOINT (default)
    - PROJECT: `use_project_x/y/z`, `use_negative_direction`, `use_positive_direction`, `project_limit`, `subsurf_levels`, `cull_face` = OFF/FRONT/BACK, `use_invert_cull`, `auxiliary_target`
    - NEAREST_VERTEX
    - TARGET_PROJECT: smooth, slower, ignores flat shading
  - `wrap_mode`: ON_SURFACE, OUTSIDE_SURFACE, ABOVE_SURFACE (offset along the target's smooth normal), INSIDE, OUTSIDE
  - `offset`, `vertex_group`
  - Use it to drape a strap, decal plate or grip panel onto a curved body. It also conforms a retopo cage to a high-poly mesh.
  - Manual tip for re-projecting sculpt detail through Multires: PROJECT + ABOVE_SURFACE + Negative.
- **Surface Deform, Mesh Deform, Lattice** bend finished detail along a compound shape:
  - Surface Deform target rules: no edges with more than 2 faces, no concave faces, no doubles, no collinear edges.
  - Mesh Deform binding is slow; the cage normals must point out.
- **Solidify (`'SOLIDIFY'`)** for shells:
  - `solidify_mode`: EXTRUDE (Simple) or NON_MANIFOLD (Complex)
  - `thickness`: in local space, so non-uniform scale gives uneven walls
  - `offset`: -1..1
  - `use_even_offset`, `use_quality_normals`, `use_rim`, `use_rim_only`, `nonmanifold_thickness_mode` (FIXED, EVEN, CONSTRAINTS), `nonmanifold_boundary_mode`
  - `thickness_clamp`, `use_thickness_angle_clamp`, `bevel_convex`, `shell_vertex_group`, `rim_vertex_group`
- Displace (normal, custom normal or RGB to XYZ) and Wave are for texture-driven relief. Smooth, Laplacian Smooth and Corrective Smooth are for noise, not hard surface.

## 6. Projecting details: shrinkwrap and data transfer

**Data Transfer modifier (`'DATA_TRANSFER'`):**

| Setting | bpy |
|---|---|
| Source | `object` |
| Object Transform | `use_object_transform` (default True; turn it off if the meshes don't overlap in world space) |
| Corner data | `use_loop_data=True` + `data_types_loops={'CUSTOM_NORMAL'}` (also COLOR_CORNER, UV) |
| Mapping | `loop_mapping`: NEAREST_POLYNOR (default), TOPOLOGY, NEAREST_NORMAL, NEAREST_POLY, POLYINTERP_NEAREST, POLYINTERP_LNORPROJ |
| Edge data | `use_edge_data` + `data_types_edges` (SHARP_EDGE, SEAM, CREASE, BEVEL_WEIGHT_EDGE, FREESTYLE_EDGE) |
| Face data | `use_poly_data` + `data_types_polys` (SMOOTH, FREESTYLE_FACE) |
| Vertex data | `use_vert_data` + `data_types_verts` (vertex groups and others) |
| Mix | `mix_mode`: REPLACE, ABOVE_THRESHOLD, BELOW_THRESHOLD, MIX, ADD, SUB, MUL; `mix_factor` |
| Limits | `max_distance` + `use_max_distance`, `ray_radius`, `islands_precision` (≈ 0.02 for UVs) |
| Layer selection | `layers_*_select_src/dst` |

- The modifier **does not create missing layers**. Press Generate Data Layers, or create them yourself. Layers it generated stay behind if you remove the modifier.
- Topology mapping needs identical element count and order.
- **Classic uses:**
  - Transfer smooth normals from a clean proxy (for example an un-cut cylinder) onto a boolean-cut low poly, so shading ignores the cut topology.
  - Copy creases or sharp edges between LODs.
- The one-shot operator is `object.data_transfer(data_type, loop_mapping, use_object_transform, ...)`. `object.join_uvs` copies UVs between meshes with identical topology.
- Normal Edit modifier (`'NORMAL_EDIT'`):
  - `mode`: RADIAL or DIRECTIONAL; `target`; `use_direction_parallel`
  - `mix_mode`: COPY, ADD, SUB, MUL; `mix_factor`, `mix_limit`, `no_polynors_fix`
  - Use it for foliage and for bending normals toward the camera.

## 7. Normals: custom split normals and harden

- Shading is per **face corner**. Smooth faces average the vertex normal across smooth edges. Sharp edges (`sharp_edge`) split the "smooth fan". Custom normals are stored per fan in `custom_normal`.
- **Harden** = the bevel or chamfer faces bend and the big flat faces stay flat:
  - Bevel `harden_normals=True`, or
  - Bevel `face_strength_mode` + Weighted Normal `use_face_influence`, or
  - Weighted Normal FACE_AREA with weight 50–100 on its own.
- Check it numerically. On a supposedly flat zone, every `me.corner_normals[i].vector` should equal the face normal.
  - Recipe result: side 0.128°, top 0.128°, slot floor 0.059°.
- Flip and Recalculate (`mesh.normals_make_consistent(inside)`) change face winding. **They do not touch custom normals.**
- Triangulate keeps custom normals (`TriangulateModifier.keep_custom_normals`). Do it before export if the engine would otherwise triangulate differently.
- FBX and Alembic are the only importers that read custom normals.

## 8. UVs

**Unwrap:** `uv.unwrap(method, fill_holes, correct_aspect, use_subsurf_data, margin_method, margin, ...)`.
- `method`: ANGLE_BASED, CONFORMAL (op default) or MINIMUM_STRETCH (SLIM, with `iterations`, `no_flip`, importance weights).
- Use `use_subsurf_data=True` to unwrap with the SubD positions.

**Smart UV Project:** `uv.smart_project(angle_limit=66°, island_margin, margin_method, rotate_method, area_weight, correct_aspect, scale_to_bounds)`.
- `rotate_method`: AXIS_ALIGNED, AXIS_ALIGNED_X, AXIS_ALIGNED_Y (default).
- The manual recommends it for mechanical parts and architecture. Use 30–45° for crisper islands on hard surface.

**Projections:**
- `uv.cube_project(cube_size, ...)` is centred on the pivot and aligned to the local axes.
- `uv.cylinder_project(direction, align, pole='PINCH'|'FAN', seam, radius, ...)` and the sphere equivalent. Use FAN poles.
- `uv.follow_active_quads(mode='EVEN'|'LENGTH'|'LENGTH_AVERAGE')` works well on strips (straighten one quad first).
- `uv.lightmap_pack` is for baking only.

**Layout:**
- `uv.pack_islands(shape_method='CONCAVE'|'CONVEX'|'AABB', margin_method='SCALED'|'ADD'|'FRACTION', margin, rotate, rotate_method='ANY'|'CARDINAL'|'AXIS_ALIGNED'|...)`. AABB + ADD is fastest. FRACTION gives exact pixel margins (1/1024 = 1 px) but can be about 10× slower.
- `uv.average_islands_scale(scale_uv, shear)` equalises texel density.
- `uv.minimize_stretch(fill_holes, blend, iterations)`.
- `uv.seams_from_islands(mark_seams, mark_sharp)`.

**Seams:**
- `mesh.mark_seam(clear)`.
- Put seams on sharp or hard edges and hidden sides.
- Seam bilateral parts along the mirror axis so the two halves can stack.
- Check that a seam is continuous with Select Linked (Delimit Seam).

**Mirror and SubD with UVs:**
- Mirror `use_mirror_u/v`, `offset_u/v` shift the mirrored half off-tile so bakes don't overlap.
- SubD `uv_smooth` default PRESERVE_BOUNDARIES. For hard surface, keep the boundaries or corners.

**Shader:** an image texture uses UVs by default. Procedural textures use Generated coordinates. With no material, a render is grey; with a material but no image loaded, it renders black.

## 9. Game-ready reduction

- **Decimate (`'DECIMATE'`):**
  - `decimate_type`: COLLAPSE (`ratio` counts triangles; `use_symmetry`, `symmetry_axis`; `use_collapse_triangulate`; vertex group with `vertex_group_factor`), UNSUBDIV (`iterations`; use even numbers to undo SubD), DISSOLVE (= planar; `angle_limit`, `delimit` NORMAL/MATERIAL/SEAM/SHARP/UV, `use_dissolve_boundaries`)
  - It does not preview in Edit Mode.
- **Practical order for a SubD prop:**
  1. Keep the cage and its support loops as the **low/mid poly**.
  2. Apply SubD only for the bake source (high poly).
  3. Planar-decimate large flat regions with `delimit={'SEAM','SHARP','UV'}`.
  4. Triangulate (`'TRIANGULATE'`, `quad_method` default SHORTEST_DIAGONAL, `ngon_method` BEAUTY or CLIP, `min_vertices` = 5 for n-gons only).
  5. Weighted Normal last.
- **Remesh:**
  - Remesh modifier `mode`: BLOCKS, SMOOTH, SHARP (`octree_depth`, `scale`, `sharpness`), VOXEL (default; `voxel_size`, `adaptivity`).
  - `object.voxel_remesh` gives uniform topology with no inner geometry. Use it for sculpt, print and physics proxies, **never for a SubD cage**.
  - `object.quadriflow_remesh(mode='FACES'|'RATIO'|'EDGE', target_faces, use_preserve_sharp, use_mesh_symmetry, ...)` makes quads suitable for SubD or Multires. Neither remesher gives good topology for deformation, which still needs manual retopo.
- Multires: `Rebuild Subdivisions` and `Apply Base`. Bake from Multires uses Viewport level 0 vs Render level as the low/high pair. It must be first among generate modifiers.
- Measure before and after: `len(me.polygons)` and triangles = Σ(len(face) − 2).

## 10. Materials basics (scripted)

- The Principled BSDF is the OpenPBR-based uber shader.
  - Inputs: Base Color, Metallic, Roughness, IOR (1.5), Alpha, Normal, plus the Specular IOR Level (0.5 neutral) and Tint.
  - Find the node with `next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')`.
- Keep colours ≤ 1 and mix BSDFs only with Mix Shader so energy stays conserved.
- Material slots: `ob.data.materials.append(mat)` adds a slot. Faces pick a slot via `material_index`. The Bevel and Solidify material offsets index into those slots.
- **Zebra check** for surface quality:
  - World = Wave texture BANDS (Generated coords) through a constant ColorRamp.
  - Material: metallic 1, roughness about 0.04.
  - Kinks show as broken stripes.
  - For EEVEE set `world.probe_resolution='4096'` (the 1024 default gave jagged stripes) and `world.sun_threshold=0`.
- The EEVEE engine id in 5.3 is `'BLENDER_EEVEE'`. Headless `-b --factory-startup` renders EEVEE fine on this machine (10 frames in about 11 s).

## 11. Script-environment gotchas found while testing

- Always launch with `--factory-startup`. Without it, the user's add-ons load. Here the tripo add-on tried to bind port 60600 and errored.
- The Wireframe modifier's even thickness (`use_even_offset`) threw a **2 m spike** off a skinny support-loop face. The manual warns about this. Set it to False for preview wires.
- `runpy.run_path` returns a **copy** of the globals. To patch module constants, use `fn.__globals__`.
- Hooks and Laplacian Deform store vertex indices. Generate modifiers (SubD) must come **after** them.
- Corrective Smooth needs Bind Coordinates if a Mirror or SubD sits above it.

## Recipe test evidence (2026-11-18, Blender 5.3.0)

**Slide cage:** 322 verts, 320 quads, 0 tris and 0 n-gons before the cuts. Valence: 8 × 3-poles (the cap corners), the rest 4.

**After boolean and cleanup:** 0 non-manifold edges, 0 n-gons. The final half cage after support loops has 633 faces.

**Evaluated slide** (Mirror → SubD 2 → Weighted Normal):

| Check | Result |
|---|---|
| Faces | 20,928 |
| Non-manifold edges | 0 |
| Degenerate faces | 0 |
| Folded faces | 0 |
| Max smooth-edge dihedral | 49.1° |
| Flat zones (side / top / slot floor) | normals within 0.13° / 0.13° / 0.06° |

**Evaluated grip:** 992 faces, 0 non-manifold, 0 folded, max smooth dihedral 32.3°, top edge creased 1.0 and marked sharp (40 split edges after SubD).

**Iterations that failed, and their fixes:**

| Failure | Measured | Fix |
|---|---|---|
| Arbitrary boolean | 439 edges > 80°, 13-poles | planned loops |
| Bevel on the mirror boundary | 12 non-manifold | bevel the full mesh, then bisect |
| Sharp miters | 134.6° max | PATCH |
| Mixed 4 mm / 0.5 mm widths | kinked nose | arc rings, uniform width |
| Crease 0.8 unmarked | 76° normal smear | crease 1.0 + sharp |

**Renders:** `subd_recipe_*.png` (overview, front ¾, rear ¾, serrations, top slot, nose, grip, two zebra passes, cage wire), all next to the recipe.

**Known limits:**
- The 1.6 mm serration floor is too narrow to stay flat with 0.5 mm loops (worst normal 21°). It reads as a rounded groove.
- The grip's creased top outline shows slight faceting at SubD 2.
- Visual judgement was by eye on these renders. No engine import was tested.
