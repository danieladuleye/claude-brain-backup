# L09 - Grant Abbitt "Hand Painted Wood | Detailed follow along guide | Blender 2.8" (lIe5noBp2kU, 21:45, Blender 2.80)
https://www.youtube.com/watch?v=lIe5noBp2kU . First new style after low-poly: **hand-painted texture** (WoW /
Battle Chasers look). The model is a trivial tapered plank (16 verts, 14 faces); 90% of the video is texture painting in
Blender's Texture Paint workspace: base fill, colour-varied base strokes, dark grain lines, smear, highlights, then Screen
and Multiply blend brushes. No add-ons, no Substance. Everything works the same in 4.x/5.x (Texture Paint mode, palettes,
brush blend modes; in 4.3+ brushes are assets, so "set up a separate screen brush" = duplicate the Paint Hard brush asset).

Why this one: the 10-25 min chest/sword candidates were timelapses (no values) or 50-70 min. This is the clearest short
beginner hand-painting lesson from a channel on the list. Weak point: almost no modelling. Pair it later with a chest.

Study: faster-whisper small.en transcript (YouTube subs hit HTTP 429), 1 fps frames, 5 s contact sheets, full-frame reads.
Source files: `C:\Users\Eriol\Downloads\blender_study_lIe5noBp2kU\` (video.mp4, transcript.txt, f/, sheets/, crops/, refs/).

Honesty about values: read on screen: scale (1, 3.877, 0.355) -> dimensions 2 x 7.755 x 0.710 m (N panel 0:37), mesh
16 v / 14 f after cuts (status bar 1:50), texture slot "Material Base Color" 2048 x 2048, Blank (dialog 2:32), Alpha
unticked (said 2:33), draw brush radius 50 px strength 0.700 (header 2:32), detail brush radius 17 px strength 0.700,
Blend Mix, Symmetry Mirror Z (panel 10:00), node chain Image Texture -> Principled BSDF -> Material Output (2:48).
Colours are pixel samples from the video frames (8-bit sRGB after the viewport's view transform, so expect ~5% drift).
Loop-cut rotation/scale amounts were dragged by eye and never typed: marked ~.

## Steps (timestamp - operation - values - bpy)
### Model (0:20-1:00)
1. 0:27 Default 2 m cube. S Y ~3.877, S Z ~0.355 -> 2 x 7.755 x 0.71 m plank.
   `o=bpy.context.object; o.scale=(1,3.877,0.355)`
2. 0:37 Tab, Ctrl+R **2** loop cuts across the length (number of cuts 2, spaced evenly).
   `bpy.ops.mesh.loopcut_slide(MESH_OT_loopcut={"number_cuts":2,"edge_index":<a long edge>})`
   bmesh: `bmesh.ops.subdivide_edges(bm, edges=long_edges, cuts=2, use_grid_fill=True)`
3. 0:43 Select the first loop (Alt+click), R Z ~3 deg (just "really slightly") = irregular board.
   `bmesh.ops.rotate(bm, verts=loop1, cent=loop1_center, matrix=Matrix.Rotation(radians(3),3,'Z'))`
4. 0:49 Select the second loop, S ~1.08 (scale "up really slightly").
   `bmesh.ops.scale(bm, verts=loop2, vec=(1.08,1,1.08), space=Matrix.Translation(-loop2_center))`
5. 0:55 Face mode (3), select one end face, S ~1.15. Plank now bulges/tapers unevenly: the stylised "nothing is
   straight" rule in 3 operations.
   `bmesh.ops.scale(bm, verts=end_face.verts, vec=(1.15,1,1.15), space=Matrix.Translation(-end_center))`

### UV unwrap (1:00-2:15)
6. 1:12 Edge mode (2). Alt+click the long bottom edge loop on one side, Ctrl+E Mark Seam.
   `bpy.ops.mesh.mark_seam(clear=False)`  bmesh: `e.seam=True` for that 4-edge line.
7. 1:22 Face mode, click each end face, Ctrl+E Mark Seam (marks its 4 border edges) -> ends become separate islands.
   (Smart UV Project is fine too, "manual gives a touch more control".)
8. 1:39 Object mode, **Ctrl+A > Scale** (scale must be 1 before unwrapping, else UVs stretch). N panel now 1,1,1.
   `bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)`
9. 1:46 Edit mode, A, U > Unwrap (Angle Based, margin 0.001 default).
   `bpy.ops.uv.unwrap(method='ANGLE_BASED', margin=0.001)`
10. 2:00 UV Editing workspace, island select, move the two end islands into the free top strip, R 90, S ~1.1 to fill
    space. Layout: long body islands fill the lower ~75%, the two ends sit side-by-side on top (see ref frame 2:10).
    `bpy.ops.uv.pack_islands(rotate=True, margin=0.01)` is the scripted stand-in.

### Material and texture setup (2:17-3:40)
11. 2:17 Texture Paint workspace. Properties > Texture Slots > **+ > Base Color**: name "Material Base Color",
    **2048 x 2048**, Color black (default), Generated Type **Blank**, **Alpha off**, 32-bit off. This auto-creates the
    material and the node chain below. Object turns magenta until the slot exists.
    ```python
    img=bpy.data.images.new("Material Base Color",2048,2048,alpha=False)
    mat=bpy.data.materials.new("Material"); mat.use_nodes=True
    nt=mat.node_tree; bsdf=nt.nodes["Principled BSDF"]
    tex=nt.nodes.new("ShaderNodeTexImage"); tex.image=img; tex.location=(-400,300)
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    o.data.materials.append(mat)
    ```
    Nodes (2:48 shader editor): **Image Texture (Color) -> Principled BSDF (Base Color) -> Material Output (Surface)**.
    Principled left at 2.80 defaults: Metallic 0, Specular 0.5, Roughness 0.5 (~ not zoomed). Nothing else: the
    lighting is painted into the colour, which is the whole point of the style. Optional (20:56): Image Color ->
    Bump (Height) -> BSDF Normal for slight relief; he skipped it.
12. 2:48 Fill brush (Fill tool), colour brown **#665521**, click inside the 2D Image Editor (not the 3D view) so the
    fill bleeds over the seams. Script stand-in: `img.pixels[:] = [0.133,0.090,0.016,1.0]*(2048*2048)` (linear of #665521).
13. 3:18 Split off a Shader Editor top-left to watch the nodes; viewport in Solid > Texture colour or Material Preview.
    View transform: never touched in the video, so Blender 2.80 default **Filmic** (~). For hand-painted work set
    **Standard** so painted colours display 1:1 (and in Roblox they show unchanged):
    `bpy.context.scene.view_settings.view_transform='Standard'`

### Painting (3:40-20:40) - all strokes are tablet strokes; scripted versions can only approximate
14. 3:47 Draw brush. S = eyedropper, sample the base, start a **Palette** (Brush > Palette > New, + adds the current
    colour). Palette swatches read at 10:00: **#65532b, #938846, #472c21** plus dark grain **#371c01**.
15. 4:12 Brush > Symmetry > **Mirror Z** on (paints top and bottom at once). Turn it off for side details later.
    `bpy.context.scene.tool_settings.image_paint.use_symmetry_z=True` (4.x: `ts.image_paint.use_symmetry_z`;
    in older API `ts.image_paint.symmetry`)
16. 4:39 Base variation layer: radius ~50 px, strength 0.7, long strokes along the length in 3-4 near colours: slightly
    redder/darker (~#5e4520), lighter (~#7a6a35), redder (~#6e4a25), touch greener (~#66602a). Include the sides.
    Ends of this stage (5:45): already reads as wood from a distance - "match detail to camera distance".
17. 6:06 Grain: darkest colour pushed darker (**#371c01**), pointed brush, radius **17 px**, strength 0.7, pen pressure on
    BOTH radius and strength. Draw knots (eye shapes, 2-3 rings) and long tapered crack lines: press hard in the middle,
    light at the ends.
18. 7:42 Smear brush, bigger radius, strength up a little: rub out hard edges and seam lines.
19. 9:52 Mirror off (or Mirror X) for the side faces; long thin grain lines along the sides.
20. 10:42 Highlight brush: lighter colour (~#938846), smaller radius, lower strength: paint a light line beside every dark
    crevice and brighten corners ("every crevice gets a highlight; edges catch light").
21. 12:15 Dents: dark centre, gradient out with lower strength and bigger brush, smear to blend, highlight the lip.
22. 14:24 Fine dark hairlines along the grain; curve the grain at the ends.
23. 15:52 Edge highlight pass: brush Blend **Screen** (Lighten group), light yellow tone, low strength (~0.2-0.3), big
    radius, soft passes along all edges and strongly on corners. Use Material/Rendered view with flat shading to see edges.
    `brush.blend='SCREEN'; brush.strength=0.25`
24. 18:56 Darken pass: Blend **Multiply** with a LOW (dark) tone, low strength, to push areas in; alternate Screen and
    Multiply. Set up two separate brushes for this.
    `brush.blend='MUL'`
25. 20:48 Image > Save As (PNG) - the painted texture is lost on close otherwise. `img.filepath_raw=path; img.file_format='PNG'; img.save()`
26. 21:05 Object mode, right-click > **Shade Smooth**. `bpy.ops.object.shade_smooth()`

## What's new vs L01-L08
Texture Paint workspace, texture slots, Image Texture node, seams by hand + apply scale before unwrap, fill in UV
editor to avoid seam gaps, palettes, symmetry while painting, pen pressure, smear, Screen/Multiply blend brushes,
"value structure first: base -> dark -> highlight -> screen/multiply". For scripted reproduction (no tablet), plan to
paint by code: numpy-draw base noise bands, dark knot ellipses and crack polylines with tapered width, a lighter offset
copy for highlights, and a cavity/edge mask (from UV island borders) for the Screen pass.

## Refs (C:\Users\Eriol\Downloads\blender_study_lIe5noBp2kU\refs, copied below)
ref_0003/0008/0013/0018/0023: intro turnaround (3/4, side, top 3/4, end 3/4, long side). ref_1277/1282/1287: final in
viewport (shadeless 3/4 views). ref_1293/1298/1303: outro hero angles.
