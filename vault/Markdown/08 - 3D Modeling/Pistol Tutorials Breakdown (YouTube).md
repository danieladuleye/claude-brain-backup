---
tags: [3d-modeling, blender, hard-surface, weapon, pistol, glock, subd, mid-poly, youtube, tutorial-breakdown, bpy]
date: 2026-11-18
status: complete
related: "[[Pistol Modelling Research (Glock 17 Gen5)]]"
---

# Pistol Tutorials Breakdown (YouTube)

Why this exists: Claude cannot watch video, so this note turns real YouTube tutorials (read through their transcripts, chapters and descriptions) into ordered, bpy-applicable steps for the Glock 17 Gen5 rebuild. It is the companion of [[Pistol Modelling Research (Glock 17 Gen5)]], which holds the dimensions and the slide-vs-frame diagnosis.

**How the material was obtained.** YouTube search results were parsed straight from `youtube.com/results`. Transcripts came from the `youtube_transcript_api` Python package (it was already installed; nothing new was installed). Descriptions and chapter lists came from each watch page's `ytInitialPlayerResponse`. Third-party transcript sites (youtubetotranscript, youtube-transcript.io) returned 403 or JS-only pages and gave nothing. After about 30 fetches YouTube started returning `IpBlocked` / HTTP 429, so some videos only have their description. Four retry rounds over about 20 minutes stayed blocked. **Next time, fetch these first:** DIMENSION 3D's 4.5 h Glock 19 complete (9uKeG4DcNSU), Ryuu's SubD tutorial (xUEs7cszlb0), Josh's booleans on curved surfaces (ivu0b4UG-dU), On Mars 3D's SubD topology tip (pxerDwUVmI0), PzThree's SubD Workflow (iNYJ3wVeysg), and Mindev parts 3 and 6.

**Honesty labels used below.**
- **[transcript]**: the step is in the spoken transcript I read.
- **[desc]**: from the description or chapter list only.
- **[inferred]**: my own reading of what the tutor is doing, or a bpy translation. Treat it as a suggestion, not as something the tutor said.
- Auto-captions mangle words ("Glock" becomes "clock", "insert" means **Inset**, "excluding" means **Extrude**, "bble" means **bevel**). I corrected these silently.
- Many tutors give no numeric widths. Where no number is given, none is invented here.

---

## Source ledger

| # | Video | Channel | Length | What I got |
|---|---|---|---|---|
| 1 | [Glock 17 Pistol Modelling, Full Tutorial](https://www.youtube.com/watch?v=FsONLmNvUF4) | DIMENSION 3D | 1:18:25 | full transcript (auto), description |
| 2 | [Glock 19 Part 1: Reference Setup & Blockout](https://www.youtube.com/watch?v=MdljmUn44rA) | DIMENSION 3D | 16:48 | full transcript (auto), description |
| 3 | [Glock 19 Complete Tutorial (Blender + Substance)](https://www.youtube.com/watch?v=9uKeG4DcNSU) | DIMENSION 3D | 4:35:20 | description + chapters only (IP-blocked) |
| 4 | [Glock 19 Timelapse With Explanation](https://www.youtube.com/watch?v=hjTICVgTlvk) | Jen's World | 25:06 | full transcript, chapters |
| 5 | [Modeling a Glock in Blender (stream 1)](https://www.youtube.com/watch?v=3wJG5DavZHE) | Aryan | 2:49:43 | full transcript, mostly off-topic chat; technical moments extracted |
| 6 | [Modeling a Glock in Blender (stream 2)](https://www.youtube.com/watch?v=tz18ezoU_ho) | Aryan | 2:15:26 | same as #5 |
| 7 | [Topology Perfection with Bevels](https://www.youtube.com/watch?v=2tVsEVuDhvQ) | Aryan | 9:44 | full transcript |
| 8 | [Grip Knurling (texturing)](https://www.youtube.com/watch?v=JV8fTbruMSA) | Aryan | 5:42 | full transcript |
| 9 | [How to Make a Glock in Blender! (low poly)](https://www.youtube.com/watch?v=DDZtQZ9CGTg) | Thomas Potter | 12:29 | full transcript |
| 10 | [Gun Modeling GLOCK PISTOL Game Asset](https://www.youtube.com/watch?v=XVUJBCkPqpA) | None Design 3D | 12:32 | full transcript (manual captions, fragmentary) |
| 11 | [Game Ready Weapon Tutorial pt1: blockout](https://www.youtube.com/watch?v=fN6TrRs2I7U) | Mindev | 1:00:14 | full transcript; parts 2 to 6 description only |
| 12 | [Modelling a P90 grip in SubD workflow](https://www.youtube.com/watch?v=YziuMq6gFek) | Jordan Moss | 37:52 | full transcript |
| 13 | [My Most Common Hard Surface Workflow](https://www.youtube.com/watch?v=QrqBbKvO2EA) | Josh, Blender Bros | 23:03 | full transcript |
| 14 | [Become a Boolean PRO](https://www.youtube.com/watch?v=lCA1AFEQ_z4) | Josh, Blender Bros | 9:41 | full transcript |
| 15 | [The truth about AAA game modeling workflow](https://www.youtube.com/watch?v=1EZoBf8Awj4) | Josh, Blender Bros | 21:04 | full transcript |
| 16 | [Game Assets in Blender: A Complete Workflow](https://www.youtube.com/watch?v=j3G9zn4cu-U) | Josh, Blender Bros | 3:24:31 | full transcript, keyword-extracted (213k chars) |
| 17 | [Why THESE modeling rules are so important](https://www.youtube.com/watch?v=JZ5_vME_2iI) | Josh, Blender Bros | 6:54 | full transcript |
| 18 | [Hardened normals vs weighted normals](https://www.youtube.com/watch?v=kIupMZgE5qc) | Ryuu, Blender Bros | 5:07 | full transcript |
| 19 | [Hard-Surface Modeling Fundamentals](https://www.youtube.com/watch?v=nsTjnQ067sw) | CG Boost (Louis du Mont) | 31:06 | manual captions (gappy), chapters |
| 20 | [6 Hard-Surface Modeling Tricks](https://www.youtube.com/watch?v=Ml2t8uxPAQU) | CG Boost (Louis du Mont) | 9:32 | manual captions (gappy), chapters |
| 21 | [Lattice & Shrinkwrap Workflow](https://www.youtube.com/watch?v=jD0t6kcq7zM) | Grant Abbitt | 3:16 | full transcript |
| 22 | [Perfect topology on curved surfaces using Shrinkwrap](https://www.youtube.com/watch?v=WzS_P24XvU4) | Blender Secrets | 1:02 | partial captions + description |
| 23 | [Clean Up Support Loops Without Changing the Shape](https://www.youtube.com/watch?v=gK4BqI5GD00) | RenderHub 3D | 0:54 | full transcript |
| 24 | [Texturing a Pistol in Substance Painter](https://www.youtube.com/watch?v=V6oOWWnwXkY) | Pirani Arts | 16:49 | full transcript, chapters |
| 25 | [Glock 17 Magazine, Game-Ready Workflow](https://www.youtube.com/watch?v=YwRybEDz8qg) | GhostS | 11:33 | full transcript, chapters |
| 26 | [DXT Pistol Creation Process](https://www.youtube.com/watch?v=yl6ha5uTyJk) | Stellar-Tech Industries | 1:54:16 | transcript is mostly music; ~5 spoken passages |

Description or chapters only, no usable transcript: [Poly Bevel, Glock 17 Gen 5 for games](https://www.youtube.com/watch?v=8KGtETzhbQQ) (subtitles disabled), [Pavel Serak, AK pistol grip SubD + shrinkwrap](https://www.youtube.com/watch?v=IDU-SuUEdfM), [Guu, Tavor grip SubD](https://www.youtube.com/watch?v=96-3NbL59pA), [GAME WEAPONS, M1911 blockout](https://www.youtube.com/watch?v=Nlv3wQMaTBQ) (music only), [JBird632, Glock 19 parts 1 and 2](https://www.youtube.com/watch?v=mBVvcXOg4Gg), [Okan Ozelmas, Glock19 base mesh](https://www.youtube.com/watch?v=nYi0srdqb58), [On Mars 3D, Perfect Sub-D topology tip](https://www.youtube.com/watch?v=pxerDwUVmI0), [Ryuu, SubD for hard surface](https://www.youtube.com/watch?v=xUEs7cszlb0), [Josh, Booleans on curved surfaces](https://www.youtube.com/watch?v=ivu0b4UG-dU).

Not found on YouTube with these searches: a Kaizen or Blender Guru weapon tutorial (Kaizen's hit was a materials video, Blender Guru's were beginner donut content). Polygon Runway has no gun video; its hard-surface overview was not fetched.

---

## Per-tutorial breakdowns

### 1. DIMENSION 3D, Glock 17 Full Tutorial (Blender 3.6) [transcript]
Pure subdivision workflow, separate objects per part, almost everything built from cubes.

1. Import the side reference image. Start the **slide** from a cube matched to the reference, scaled on Y for width.
2. Add a cylinder rotated 90° on X for the barrel. Add edge loops at the cut positions and move vertices to the reference.
3. Delete the bottom faces and the hidden side faces from the top view. **Apply scale (Ctrl+A) before every bevel**, said every time. Inset, delete, snap vertices.
4. Bevel selected edges, Shade Auto Smooth. Delete faces that a **Solidify** (with **Even Thickness**) will rebuild, then apply the Solidify.
5. Merge doubled vertices at corners. Knife with **C held** to cut straight through both sides.
6. Select all sharp edges, deselect any that should stay soft, bevel them, then add **Subdivision (Ctrl+2)**.
7. Where the SubD stretches a face: knife-cut a new edge, bevel it into two edges, slide one. **"Take two more edge loops in between so that the corner edges don't get stretched out"** (said on the rear plate, the magazine catch and the rear part).
8. **Frame:** a cube, two edge loops scaled on Y, delete the middle faces, bridge (F). Extrude down repeatedly to follow the grip angle. Scale vertices to zero on an axis to straighten a row. Use the **Normal** pivot to scale along the face normal.
9. Add edge loops on the grip and **bevel those loops "to help me model the grip part later"**. Model one side only, then mirror.
10. **Magwell / grip base:** in the top view the grip flares outward. Add an edge loop and scale those vertices on Y (outward). Join with J and merge to get the shape.
11. Raise vertices "so there is enough space for a bevel" before bevelling. Inset the bottom faces and extrude inward for the magwell opening.
12. **Magazine:** cube, extrude the base plate down, extrude-and-scale, bevel, then SubD.
13. **Trigger guard:** extrude frame faces step by step along the reference, extrude straight on X, straighten with scale-to-zero. Delete upper faces and **Bridge** the two edge rings to close the guard. Add a loop and bevel for the hard edge. **Two edge loops placed close to each other** make the hard edge on the guard's flat underside.
14. Trigger and other small parts: cube, edge loops, apply scale, bevel, SubD. Cylinders (rotate 90° on X) for pins.
15. **Grip texture panels, method A:** a plane rotated 90° on X covering the grip, edge loops, **Inset with Individual on**, invert the selection and delete, circle-select-delete the unwanted cells. **Solidify with Even Thickness**, offset on Y, bevel all edges, mirror, then **Weighted Normal** "to get rid of this effect" (the shading smear).
16. **Grip texture panels, method B (curved area):** a plane covering the area, apply scale, edge loops, **Shrinkwrap modifier targeting the handle**, apply it, inset all, invert, delete, Solidify, bevel the hard edges, Weighted Normal.

Warnings: apply scale before bevelling; corners stretch under SubD unless two extra loops are added near them.

### 2. DIMENSION 3D, Glock 19 Part 1: reference and blockout [transcript]
1. Front view, Shift+A > Image > Reference. Read the real length, width and height off PureRef.
2. Scene units set to Imperial / inches. A cube typed to the exact dimensions in the N panel. The reference is placed inside it, and the cube's display is set to **Wire**.
3. Lock the reference: Outliner filter, enable "Selectable", turn selection off for the refs.
4. **Slide:** a cube with the exact length typed in. Apply scale, bevel the two top edges, Shade Auto Smooth with a raised angle.
5. The horizontal loop doesn't continue across because the vertices aren't connected. Fix: **Mirror on Y with Bisect on Y**, then apply.
6. Muzzle: a cylinder **reduced from 32 to 16 vertices**, rotated 90°, edge loop marked sharp.
7. Snap with snap base set to Vertex. Scale to zero on Z to straighten.
8. N-gon fix: delete the edges, knife with **C (straight cut)**, scale X to zero to straighten, join with **J**.
9. A curved bevel uses **4 segments** "so we get a smoother curve".
10. A visible hard line on a smooth surface was **two overlapping edges**. Delete one.

### 3. DIMENSION 3D, Glock 19 Complete Tutorial [desc]
Chapters show the pro time split: reference/blockout 0:01:20, **slide 0:04:30 (16 min)**, **frame and case 0:21:00 (36 min)**, trigger 0:57:30, magazine 1:07:30, **detail modelling 1:23:25 (53 min)**, **high-poly workflow 2:16:45 (56 min)**, UVs 3:12:00, baking in Substance 3:38:45, texturing 3:54:50, decals 4:24:44. The listed topics include ID-map material masking, normal + world-space normal bakes, decals, edge wear and fingerprints. The frame takes roughly twice as long as the slide.

### 4. Jen's World, Glock 19 with voiceover [transcript]
1. Trigger from a plane: vertex bevel (Ctrl+Shift+B), subdivide and connect, proportional editing to shape, extrude.
2. Slide from a cube: loop cuts, bevel, Subdivision. **Select > Select Sharp Edges, then Ctrl+B with Miter Outer = Arc**, then connect vertices so everything stays quads. Mirror with Ctrl+M Y.
3. Delete faces on one side, reshape, then **Alt+E Extrude Faces Along Normals** for thickness.
4. Angled parts use the **Shear** tool.
5. Mirror trick: pivot to 3D cursor, **S Y -1**, then set the pivot back to Median Point.
6. Hand grip gets a SubD modifier plus proportional editing. Round openings: inset, **LoopTools > Circle**, extrude in. Double vertices: **M > Merge by Distance**.
7. Grip texture faked in the shader: a **Voronoi texture into a Bump node**, then the Normal input of the Principled BSDF.

### 5/6. Aryan, Glock livestreams [transcript, low signal]
Most of both streams is off-topic chat. The technical points extracted:
1. Width from the front: place a **32-vertex circle** on the barrel and scale it until it meets the reference. The semicircle around it gives the slide width.
2. Slide top chamfers use a **Bevel modifier with Limit Method = Weight** instead of manual bevels, "because I'm going to have to adjust them".
3. Rear-slide cut: a **64-vertex** circle cutter extruded back. Applying the Bevel modifier first means the cutter's verts and the bevel's verts line up, so the boolean stays clean.
4. **Equal-length-edge trick:** to push a cut deeper evenly, fill it, bevel with **profile shape 1**, delete the inner area. Now all side edges are equal length, so edge slide (GG with Alt) moves them uniformly.
5. Grip texture and tiny details are **modelled flat and baked to a normal map**, not modelled on the frame ("this is all going to be baked, so it doesn't matter how many vertices").
6. Before shrinkwrapping, **recalculate normals** so the modifier knows the outside.
7. "Always apply the scale before you bevel something."

### 7. Aryan, Topology Perfection with Bevels [transcript]
How to sharpen edges under a SubD modifier:
1. Don't add random loop cuts and don't use **mean crease**. In his view creases are the wrong way here (CG Boost disagrees; see section 20).
2. **Ctrl+B with Segments = 2 and Shape (profile) = 1.0** gives a support edge on each side of the original edge.
3. **Bevel all the edges of one region in a single operation.** Bevelling them one at a time leaves broken ends. Keep continuous loops.
4. At intersections, select **every edge connected to the corner vertex** (in Edge mode, not Vertex mode). This avoids "quads that look like triangles" (a vertex joining two edges at 180°).
5. Alternative: **Miter Outer = Arc** adds an extra edge you can connect with J into two quads. It can cause n-gons or shading artifacts on curved faces.
6. Shift+G > **Similar Face Angle** selects edges with the same sharpness. Preview each bevel larger than needed to inspect it, then undo and redo it properly.

### 8. Aryan, Grip Knurling [transcript]
1. New plane (default scale), subdivide, knife a diamond. Raise the centre and corner vertices to make one pyramid.
2. **Array** count ~20, apply. A second Array with relative offset 0 on X and 1 on Y, same count, apply.
3. **Merge by Distance**. Ctrl+B tiny bevel with **2 segments, shape 1**. Shade smooth.
4. Snap the cursor to the centre of one pyramid. Add a plane and **scale it by a whole number (for example 15, never 2.5) so the tile is seamless**. Lift it slightly above the surface.
5. Fix normals (face orientation all blue). New image texture: 32-bit float, Non-Color.
6. Cycles bake, type **Normal**, Selected to Active, **samples 16** (more doesn't improve normals).
7. On the gun: select the grip area, mark seams, unwrap, material with Image Texture (Non-Color) > Normal Map node > Principled Normal. Scale with UVs or a Mapping node (Ctrl+T).

### 9. Thomas Potter, Low-poly Glock [transcript]
1. Reference opacity **0.4**. Cube, Ctrl+R centre loop, delete half, **Mirror with Clipping**.
2. Low-poly handle: "one maybe two edges" for the shape, no finger bumps.
3. Extrude the grip up, S Z 0 to flatten. Duplicate the top face and separate it (P) as the slide.
4. Barrel: a mesh circle at **6 or 8 vertices**, rotated 90° on X. Knife a hole and join with J instead of a boolean, to save tris.
5. Trigger guard: one continuous mesh with the frame, extruded segments with S X 0 on the inner side, vertex-snapped flat.

### 10. None Design 3D, Glock game asset [transcript, fragmentary]
Cube, loop cuts in wireframe. Select sharp edges and bevel, then a SubD modifier. Half the trigger with a Mirror modifier, **clipping on**. Boolean modifier for cuts, origin set to geometry. Knife-fix ugly SubD spots, **M > Merge** for stray vertices. Procedural material: bump + color ramp on generated coordinates.

### 11. Mindev, Game Ready Weapon pt1: blockout [transcript]
The series is blockout (pt1, pt2), high poly (pt3, pt4), low poly + UVs (pt5), baking (pt6) [desc].
1. Reference left and right side images. **Disable "show in perspective"** on reference images, opacity **0.5**, disable selection.
2. Turn on **Backface Culling** to see normal direction.
3. **Slide starts as a 32-vertex circle** at the barrel centre, extruded forward. Delete the bottom half, extrude down. The circle gives correct width and depth from the side view alone.
4. Snapping: **Vertex + Active**. G Z with Ctrl snaps to a vertex, then scale to 0 to make it straight.
5. Delete half, **Mirror with Clipping**.
6. "In the early blockout stages you can add n-gons, triangles. It doesn't really matter too much even in the high poly."
7. **Frame starts from the slide's underside:** he started the slide first so its underside shape could be copied to the frame top and match exactly. "The slide should overlap the frame a tiny bit."
8. Trigger guard: extrude and rotate segments to follow the curve. Rough curve shortcut: line up two edges and **Ctrl+B** the corner. **Keep the edges of a curved strip pointing toward the curve's centre** ("all these edges kind of face inwards ... better topology flow, with a high poly especially"). Avoid twisted edges.
9. Bulgy shapes: simplify, bevel, adjust verts. Double-tap G to slide the outer edge into a curve. Remove faces so a loop doesn't run across the whole mesh.
10. **Slide rails:** duplicate and separate the shape, apply the mirror, flatten, extrude inward, **scale up slightly so it doesn't exactly touch the frame**, then Ctrl+F > Boolean.
11. Ejection port: **disable the Mirror modifier** to work on one side only.
12. **MatCap + Screen Space Cavity** for modelling.
13. Slide cuts: cutters plus Ctrl+Numpad- (BoolTool difference), then clean up.

### 12. Jordan Moss, P90 grip SubD [transcript]
The best transcript here for compound polymer forms.
1. Read the form first: "one big form that's compromised of lots of compound shapes ... cut from the same cloth". The hard part is where a smooth rounded compound form meets a sharp cut on an angled surface.
2. Box-model the body form from a rectangle (easier to see than plane-pushing).
3. Treat the shallow first bevel as part of the main form. Cut it **manually with edges** (add edges, straighten on Z, move points) instead of a boolean that would eat into the bevel.
4. A **45° chamfer** makes the cut-in. Keep it a "very small chamfer cuz I'm going to subd this".
5. Cylinder cutters: **24 divisions** for the big one, half the divisions for a smaller one. Scale along normals with **Alt+S** to follow the bevel edge.
6. Booleans are allowed, then "collapse" the result and fix what it broke.
7. **Bevel with offset type = Percent** goes the full width and clamps at both ends. Clamp Overlap stops at the first edge it touches. After a percent bevel, **Merge by Distance with a very small distance**.
8. "Throw n-gons everywhere that is humanly possible to **hold all of these edge widths**", so the SubD doesn't explode, then add **inner and outer loops** around the curved bevel.
9. An edge that is nearly a support edge: "give it a little push to become a support edge". **"Being close is better than being too far away"** for supports.
10. Use **triangle terminations** to end loops. Terminate loops on flat areas: "a lot of the shapes at the top, you could easily terminate them up there".
11. **Pinch fix:** "this edge here is causing a pinch, too much of a fan ... remove, add it back at the correct distance." Then "a lot of massaging points".
12. Check the result with a better material (matcap) at the end.

### 13. Josh (Blender Bros), My Most Common Hard Surface Workflow [transcript]
1. Cylinders at **64 vertices** for round parts. Shade Auto Smooth.
2. Snap the face flush (G X with Ctrl). **Union boolean, solver Exact** (Float "used to be called fast" and fails on coplanar faces).
3. Apply, select all, **Limited Dissolve at about 0.1** so the rounded part survives.
4. Don't apply a boolean you will want to run loops through: **edit the cutter's quads** (loop cut, Ctrl+B, extrude, Alt+S) instead.
5. **Clear Sharp before bevelling**, or the old sharps show as lines.
6. When a bevel won't behave, dissolve the constraining edge, temporarily **connect (J) to assist the bevel**, then dissolve it. **Apply scale** first. Then Merge by Distance in tiny increments until it removes exactly the duplicates; too high collapses the mesh.
7. Non-flat region: **scale to 0 on an axis to make it coplanar**, then Limited Dissolve.
8. **Mesh > Symmetrize** across the centre to force clean connection points.
9. Thin slot: plane plus **Solidify with offset 0** (both directions), used as a difference cutter.
10. **Shift+G Coplanar** to select flat areas. Ctrl+Alt+click selects same-direction edges.
11. Model in MatCap with Cavity on (both, values 1).

### 14. Josh, Become a Boolean PRO [transcript]
1. Difference, Union, Intersect. Hide cutters in their own collection.
2. Keep booleans **live (unapplied)** until you need the geometry, for example to bevel between unioned cylinders.
3. Shading breaks come from **n-gons on curved surfaces**. Fixes: denser mesh, **Data Transfer (normals) from a clean mesh**, manual retopo, or a remesher.
4. Boolean on a curve: **add loops above, below and between around the hole, and add loops to the cutter itself**, so the n-gons are small and pushed into the bevel.
5. Exact vs Float only matters when faces occupy the same space. Otherwise scale the cutter slightly.
6. "Booleans on flat surfaces are the most ideal ... all you need to do is use a weighted normal modifier."

### 15. Josh, AAA game modeling workflow [transcript]
1. Topology needs are contextual. A static prop can be n-gons; deforming assets need quads.
2. **Triangles are always flat, so they never shade wrong.** Shading errors come from bent n-gons/quads, usually boolean n-gons on curves. Weighted Normal "is not going to magically solve" a bent polygon.
3. **MADT:** Model, Automate (UV), Decimate (make the low poly), Triangulate.
4. Keep form-defining geometry and large through-holes in the low poly. **Bake small flat-surface details**: text, little notches, shallow holes.
5. **Low poly: 1-segment bevel (mid-poly) for the edge highlight. High poly: 3 segments.**
6. Modifier order on the low poly: **Bevel > Weighted Normal > Triangulate**, triangulate last.
7. Triangulate in Blender before export so the engine or Substance doesn't triangulate differently.
8. Accept tiny shading artifacts; fix only the big ones.

### 16. Josh, Game Assets in Blender: A Complete Workflow [transcript, keyword-extracted]
1. Model the high poly freely and non-destructively, then **duplicate each piece into a low_poly collection** and decimate it there.
2. On each low piece: remove the booleans whose detail can be baked, "smart apply" the rest, set the **Bevel to 1 segment and Limit Method = Weight**, re-mark sharps, and harden normals.
3. **Bake rule:** detail that defines the form, has curvature or is very deep can't be baked. "If I'm not sure ... I don't want to take the risk."
4. Reduce bevel segments on bevelled curves (Ctrl+Q style shortcut; "from 12 segments to 4").
5. Result: about 168k tris (3-segment bevels) down to about 18.7k tris (1-segment) with almost no visible difference.
6. Unwrap first, triangulate last. Bevel edges marked as seams.

### 17. Josh, Why these modeling rules are so important [transcript]
**70/30 rule:** 30% clusters of detail, 70% calm space. **Echoing:** repeat existing angles and shapes, for example the same 45° chamfer at different lengths. Blockouts settle proportion before detail. For a Glock this means the slide serrations and the grip texture are the detail clusters, and the flat slide sides and dust cover are the rest areas.

### 18. Ryuu (Blender Bros), Hardened vs weighted normals [transcript]
1. A bevel on a booleaned box smears because auto smooth includes the big faces.
2. **Weighted Normal** makes big faces flat by bending their normals perpendicular. To be fully flat it needs the bevel's **Face Strength mode**, **Weight 100** and **Face Influence**. It has to be added per object.
3. **Harden Normals** (a Bevel modifier option) does the same per bevel, works on many objects at once, and **works with 1-segment mid-poly bevels**.

### 19. CG Boost, Hard-Surface Fundamentals [transcript, gappy captions]
1. Round Cube base (Extra Objects add-on), all quads. SubD with matching render level, Shade Auto Smooth.
2. Solidify for thickness, then a Bevel to stop SubD blur.
3. Handle: apply scale, inset, bridge faces, **crease** (Shift+E) the hard edge, add a **Bevel modifier** (raise segments if still soft) and increase the SubD level by one if needed.
4. **Attach parts with Shrinkwrap:** put only the handle-end faces in a **vertex group**, Shrinkwrap with that vertex group, **wrap method Project along one axis** (enable negative direction) and a small **offset**.
5. Bevel modifier: turn off **Clamp Overlap** when it limits the bevel, raise the angle, add a segment, **Harden Normals**.
6. A Bevel modifier must sit **below the Boolean** in the stack to bevel the cut edges.
7. Decal panel: subdivided plane, a Simple SubD for density, then Shrinkwrap Project. **Apply rotation and scale first or it fails.**

### 20. CG Boost, 6 Hard-Surface Tricks [transcript, gappy captions]
1. **Curved hard surface without a dense mesh:** a ~16-vertex low mesh with SubD. **Shift+G > Face Angles** to select the hard edges, **Shift+E crease**. Then select creased edges (Shift+G > Crease), set **Bevel Weight = 1**, and add a Bevel modifier with **Limit Method = Weight**.
2. **Pinching at the mirror seam** happens when the Mirror sits after the Bevel/SubD. **Pin Bevel and SubD to last** (Blender 4.2+), and a Mirror added later goes before them.
3. **Mesh decal:** snap the origin to its contact edge, snap with Face + Align Rotation. A vertex group on the contact verts, Shrinkwrap at the top of the stack limited to that group.
4. **Fix shading on the shrinkwrapped part:** **Data Transfer > Face Corner Data > Custom Normals**, mapping **Nearest Face Interpolated**, source = base mesh. Copy the modifier to the other selected objects.

### 21. Grant Abbitt, Lattice & Shrinkwrap [transcript]
Shrinkwrap alone squashes a detailed object. A vertex group only sticks the bottom. Instead: Shift+S cursor to selected, add a **Lattice** with **W = 1** (flat) and **U = V = 6**, slightly overlapping the bottom. Parent the object to the lattice with **Ctrl+P > Lattice Deform**. Put a **Shrinkwrap on the lattice** targeting the surface. The detail now conforms as a whole and can slide around with face snapping + Align Rotation to Target.

### 22. Blender Secrets, Shrinkwrap base objects [captions partial + description]
"Keep a smooth subdivided version of the base shape and use a Shrinkwrap modifier on a more detailed duplicate." Add cuts and holes to the duplicate. Exclude new extruded parts from the modifier with a vertex group.

### 23. RenderHub 3D, Clean up support loops [transcript]
Full-length support loops add useless geometry. Cut across the concave corner, **slide-merge (GG) the vertices of loops that support nothing**, dissolve the unused loops (Ctrl+X). The result looks the same with much cleaner topology. "Not the least and not the most" geometry.

### 24. Pirani Arts, Texturing a Pistol in Substance Painter [transcript]
1. **Bake Mesh Maps:** Normal, World Space Normal, ID, AO, Curvature, Position, Thickness at **4K**. Use "low poly as high poly" when no high exists. Smart materials don't show cavity or dirt until the maps are baked.
2. Metal frame: a smart material, then tweak Base Color, Metallic up, Roughness down. Tame the rust generator's balance and contrast, and lower its opacity.
3. Extra roughness variation: fill layer (roughness only), black mask, fill with a grayscale texture at **Tri-planar projection** (contrast about 0.2).
4. **Plastic part:** plastic smart material, black mask, **Polygon Fill** with **symmetry (L)** to choose the faces.
5. **Grip pattern:** a fill layer on Height only with a pattern, black mask, tri-planar or UV projection, higher tiling, rotated. **Metal Edge Wear generator** for edge highlights.

### 25. GhostS, Glock 17 Magazine [transcript]
Fusion 360, ZBrush polish for the high poly, then Maya low poly. Close holes and use the **pure black trick** in texturing instead of modelling interiors. Delete interior faces that are never seen. Colour variation and subtle tints from reference.

### 26. Stellar-Tech, DXT Pistol [transcript, sparse]
The spoken parts: blockout in Blender with HardOps/Boxcutter. **Remesh each part (ZBrush DynaMesh / ZRemesher) plus a smoothing pass to make the high poly.** Low poly: delete unneeded loops and **direct triangulation** to avoid long, skinny triangles. In Substance he would now use an **object/ID map baked from the high poly** instead of hand-masking pins. Export as PBR metal-rough or UE4-packed.

---

## Where the tutors agree, and where they don't

**Consensus (3 or more sources):**
- Orthographic references, locked, about 0.4–0.5 opacity, at true dimensions (DIMENSION, Mindev, Potter).
- Model half, then **Mirror with Clipping** (DIMENSION, Potter, Mindev, None Design, Jen).
- **Apply scale before any bevel** (DIMENSION, Aryan, Josh, CG Boost).
- Get the slide width from a circle fitted to the barrel in the front view (Mindev, Aryan).
- MatCap + cavity while modelling (Mindev, Josh, Jordan).
- **Bake small details** (grip texture, text, shallow pins) to normals instead of modelling them on the game mesh (Aryan x2, Josh x2, Stellar).
- Booleans on curved surfaces need extra loops and normal transfer, or they shade badly (Josh x2, CG Boost).

**Disagreements:**
- **Crease vs bevel support:** Aryan calls mean crease "the wrong way" and uses Ctrl+B 2 segments, profile 1. CG Boost uses crease + bevel weight + Bevel modifier happily. For a Roblox mesh the SubD is applied anyway, so either is acceptable; bevelled support loops survive export better [inferred].
- **Topology purity:** Josh and Mindev accept n-gons and triangles. Jordan accepts n-gons only to hold widths before SubD. All of them want clean SubD where the surface curves.

---

## MASTER PROCEDURE: how pros build a Glock in Blender, in bpy terms

Target: Blender 5.3, 1 unit = 1 m. Dimensions are in [[Pistol Modelling Research (Glock 17 Gen5)]] §2 (overall about 202 mm long, slide 25.5 mm wide). API names checked against the bundled Blender API docs: `BooleanModifier.solver` in {FLOAT, EXACT, MANIFOLD}, `Modifier.use_pin_to_last`, `BevelModifier.miter_outer` in {MITER_SHARP, MITER_PATCH, MITER_ARC}, `SubsurfModifier.use_creases/use_limit_surface/use_custom_normals`, edge crease = attribute `crease_edge`, `bpy.ops.object.shade_auto_smooth(angle=…)` adds the Smooth by Angle modifier.

### Phase 0. Scene and references
1. Units metric, scale 1.0. Add side/top/front reference empties (`bpy.ops.object.empty_image_add` or `bpy.data.objects.new(name, None)` with `empty_display_type='IMAGE'`). Set `empty_image_depth='BACK'`, `show_empty_image_perspective=False`, `color[3]=0.45`, `hide_select=True`.
2. Build a bounding box cube at true size (`obj.dimensions = (0.202, 0.0255+, 0.139)`), display `'WIRE'`. Fit the photo inside it (DIMENSION method).
3. Separate objects per part from the start: `Slide`, `Frame`, `Barrel`, `Trigger`, `Mag`, `SlideStop`, `TakedownLever`, `Sights`, plus a `Cutters` collection hidden from render and viewport.

### Phase 1. Blockout, settle proportion first (all sources)
4. **Barrel/slide width from a circle:** `bmesh.ops.create_circle(bm, segments=32, radius=r)` at the bore axis, rotated 90°. Fit `r` to the front reference. Slide width = barrel diameter plus the walls.
5. Blockout masses only: slide box, frame, grip (tilted to the grip angle), trigger-guard ring, magazine floorplate. N-gons and tris are fine here (Mindev). Check every span within 5% of target before detailing.

### Phase 2. Slide: machined, so a profile plus a weighted Bevel modifier
6. Model the half (Y ≥ 0) and add Mirror:
   ```python
   m = slide.modifiers.new("Mirror", 'MIRROR'); m.use_axis = (False, True, False)
   m.use_clip = True; m.use_mirror_merge = True; m.use_bisect_axis[1] = True
   ```
7. **Apply scale** (`bpy.ops.object.transform_apply(scale=True)`, or `obj.data.transform(Matrix.Diagonal(scale))` then reset scale). Do this before any bevel.
8. Mark the top chamfer edges with bevel weight (attribute, no operator needed):
   ```python
   bw = me.attributes.get("bevel_weight_edge") or me.attributes.new("bevel_weight_edge", 'FLOAT', 'EDGE')
   for e in chamfer_edges: bw.data[e.index].value = 1.0
   ```
   Bevel modifier: `limit_method='WEIGHT'`, `segments=1` (mid-poly, Josh) or 3 for a hero/high poly, `harden_normals=True` (Ryuu), `miter_outer='MITER_ARC'` (Aryan, Jen), `use_clamp_overlap=False` if it stops early (CG Boost).
9. Cuts (ejection port, serrations, front-slide relief): cutters in `Cutters`. Boolean `solver='EXACT'` when faces are coplanar, otherwise any (Josh). **Overshoot the cutter** a little past the surface (Mindev's rails, Josh). Serrations: one box plus an Array modifier as the operand. The Bevel modifier must come **after** the Boolean in the stack (CG Boost).
10. After applying a union: `bmesh.ops.dissolve_limit(bm, angle_limit=radians(0.1)…)`. Josh's "0.1" is the UI value; keep it tiny so curved parts survive [inferred]. Then `bmesh.ops.remove_doubles(bm, verts=…, dist=1e-5)`, raising the distance only until the duplicates are gone.
11. Ejection port is right-side only, so **disable or apply the Mirror** before cutting it (Mindev).

### Phase 3. Frame: moulded polymer, so a SubD cage
12. **Start the frame from the slide's underside loop** so the two match exactly (Mindev). Duplicate those edges, separate them into `Frame`, extrude down. Leave a 0.3–0.6 mm visible gap ([[Pistol Modelling Research (Glock 17 Gen5)]]).
13. Build the cage with `bmesh.ops.extrude_edge_only`, `bmesh.ops.bridge_loops` (DIMENSION bridges the trigger guard closed), and `bmesh.ops.subdivide_edgering` or `bmesh.ops.bevel` for new loops. `bpy.ops.mesh.loopcut_slide(MESH_OT_loopcut={"number_cuts":1,"edge_index":i}, TRANSFORM_OT_edge_slide={"value":0.0})` only works with a 3D-view context override, so prefer bmesh in headless scripts [inferred].
14. Modifier stack on the frame, in order: `Mirror` (clip, merge) > `Bevel` (weight, optional) > `Subsurf` > `WeightedNormal` / Smooth by Angle. **Pin the Bevel and Subsurf to last** (`mod.use_pin_to_last = True`) so a later Mirror can't land after them and pinch the seam (CG Boost).
   ```python
   s = frame.modifiers.new("Subsurf", 'SUBSURF'); s.levels = 2; s.render_levels = 2
   s.use_creases = True; s.use_limit_surface = True; s.use_pin_to_last = True
   ```
15. **Hard edges on the frame** (rail tops, magwell lip, trigger-guard underside flat). Pick one method per object:
    - Support loops: `bmesh.ops.bevel(bm, geom=edges, offset=w, offset_type='OFFSET', segments=2, profile=1.0, affect='EDGES', clamp_overlap=False, miter_outer='ARC')`. Aryan: 2 segments, profile 1 = one support edge each side. Bevel **all** edges of a region in one call, and include every edge meeting a corner vertex.
    - Crease: `me.attributes.new("crease_edge",'FLOAT','EDGE')` with values 0.8–1.0 (CG Boost uses full crease) plus `use_creases=True`. Good for preview; bevel-support survives export better [inferred].
16. **Corners:** add two extra loops near a hard corner so its neighbours don't stretch (DIMENSION). Support loops sit close to the edge: "close is better than too far" (Jordan).
17. **Clean the supports:** where a support loop runs through a flat area it doesn't need, cut across the concave corner and merge the loop end into the corner (`bmesh.ops.pointmerge`), then dissolve the loop (`bmesh.ops.dissolve_edges`) (RenderHub).

### Phase 4. Soft compound curves with no pinching (grip, trigger-guard undercut, magwell flare)
These rules come from Jordan Moss, Mindev, DIMENSION, Josh, CG Boost and Blender Secrets, merged:
18. **One form, then cuts.** Model grip + frame as one continuous cage. The finger-groove-less Gen5 front strap, the beavertail and the magwell flare are **profile changes along continuous loops, not separate pieces** (Jordan "cut from the same cloth"; DIMENSION extrudes the grip down from the frame).
19. **Loop orientation on curves:** on the trigger guard and the grip's front/back strap, keep the cross-loops **radial, pointing at the curve's centre** (Mindev). Twisted cross edges cause the wobble.
20. **Even spacing on curves, tight spacing only at creases.** Tight pairs read as hard edges (DIMENSION's two close loops on the guard underside). Wide even spacing reads as a smooth taper.
21. **Never put poles or loop terminations on the curved part.** Terminate loops (triangle/quad terminations) on **flat** areas: the grip's flat side panel, the dust cover underside, the inside of the guard (Jordan). **A fan of edges into one vertex causes the pinch:** delete it and re-add it at the correct distance (Jordan).
22. **Magwell flare** (DIMENSION): add one edge loop near the bottom of the grip, scale only those vertices outward on Y. Keep one more loop above it so the flare is a smooth taper and doesn't kink. Then inset the bottom face and extrude it up for the well. Leave room ("move vertices up so there is enough space for a bevel") before the lip bevel.
23. **Trigger-guard undercut** (the relief behind the guard where the middle finger sits): treat it as a shallow manual cut on the existing loops (Jordan's "cut it in manually with edges" instead of a boolean that eats the bevel). Use a **45° chamfer** at its edges so SubD rounds it, with an inner and an outer support loop around it.
24. **Booleans on the curved frame:** if one is unavoidable (pin holes, the takedown slot), add loops above, below and between around the hole **and in the cutter** so the n-gons stay small (Josh). Then transfer clean normals (step 26).
25. **Mirror seam:** Mirror with `use_clip=True` and `use_mirror_merge=True`, and it must sit **before** Bevel/Subsurf (pin those last). Delete any stray centre faces, and use Symmetrize (`bpy.ops.mesh.symmetrize(direction='NEGATIVE_Y')`) to force clean centre connections (Josh).
26. **Shading insurance on the curved frame:** keep a hidden `Frame_Base`, a smooth subdivided copy of the cage before cuts. On the detailed frame add:
    ```python
    dt = frame.modifiers.new("NormalsFromBase", 'DATA_TRANSFER'); dt.object = frame_base
    dt.use_loop_data = True; dt.data_types_loops = {'CUSTOM_NORMAL'}; dt.loop_mapping = 'POLYINTERP_NEAREST'
    ```
    This is CG Boost's Face Corner > Custom Normals > Nearest Face Interpolated, and Josh's "normal transfer modifier". Optionally use a vertex group so it only affects the area around the cuts [inferred].
27. **Check, don't trust:** a matcap with cavity, and a reflective/striped matcap to read surface flow. "A lot of massaging points" is normal (Jordan).

### Phase 5. Grip texture panels and the Gen5 stipple
Choose by target:
28. **Game mesh (Roblox):** do not model the stipple. Model it flat and **bake a normal map** (Aryan's knurling recipe): pyramid tile > Array x2 > Merge by Distance > Ctrl+B 2 seg shape 1 > a whole-number-scaled plane > Cycles bake Normal, Selected to Active, samples 16 > Non-Color image. For Roblox, apply it through `SurfaceAppearance.NormalMap` [inferred]. Alternatives: Substance height fill with a tri-planar pattern (Pirani), or a quick shader Voronoi > Bump (Jen, render-only).
29. **Modelled panel (hero or high poly):**
    - Plane over the panel area, edge loops for resolution, apply scale.
    - Shrinkwrap onto the grip (or onto `Frame_Base`, the Blender Secrets rule):
      ```python
      sw = panel.modifiers.new("Wrap", 'SHRINKWRAP'); sw.target = frame_base
      sw.wrap_method = 'PROJECT'; sw.use_project_y = True
      sw.use_negative_direction = True; sw.use_positive_direction = True
      sw.wrap_mode = 'ON_SURFACE'; sw.offset = 0.0003
      ```
      Use `NEAREST_SURFACEPOINT` for simple panels. **Apply rotation and scale first** or Project fails (CG Boost). Recalculate normals first (Aryan).
    - Apply it. Inset the panel cells (individual), invert and delete, **Solidify** (`use_even_offset=True`, thin), bevel the edges, then **WeightedNormal** (`mode='FACE_AREA'`, `weight=50`, `keep_sharp=True`) to remove the smear (DIMENSION).
    - For a complex raised detail that must keep its own shape: **Lattice W=1, U=V=6, parent with Lattice Deform, Shrinkwrap on the lattice** (Grant).

### Phase 6. Small parts
30. Cylinders: 64 verts for big round SubD/boolean parts (Josh, Aryan), 24 (Jordan), 16 for the muzzle (DIMENSION), **6–8 for low-poly pins** (Potter). Pins, slide stop, trigger safety blade: a cube or cylinder, apply scale, bevel, SubD, and two loops near the corners.
31. Trigger: from a plane, shaped with proportional editing, extruded, mirrored (Jen). Or a cube with loops (DIMENSION).
32. Magazine: cube, extrude the floorplate down, extrude-scale, bevel, SubD (DIMENSION). Hide the interior: cap the top and use the "pure black" interior in texturing (GhostS).

### Phase 7. Game version (mid-poly / low-poly) and export
33. **MADT** (Josh): duplicate into `LowPoly`. Remove booleans for bakeable detail, apply the rest, set Bevel `segments=1`, `limit_method='WEIGHT'`, `harden_normals=True`.
34. Modifier order on each low piece: **Bevel > WeightedNormal > Triangulate** (`quad_method='BEAUTY'`, `ngon_method='BEAUTY'`, `keep_custom_normals=True`). Triangulate last (Josh). Direct triangulation away from long skinny triangles (Stellar).
35. Apply the SubD on frame parts at level 1–2, then decimate or dissolve flat-area loops (`bmesh.ops.dissolve_limit` on planar regions) [inferred from Josh's "dissolve that out because that detail can be baked"].
36. Unwrap first, triangulate last. Bevel edges and hard edges become seams.
37. Bake: Normal, World-Space Normal, **ID (from high-poly objects/materials)**, AO, Curvature, Position, Thickness (Pirani, Stellar). Substance: polymer smart material on the frame via polygon-fill mask with symmetry, a metal material on the slide, the Edge Wear generator, a tri-planar roughness breakup.
38. Hand off to `roblox-blender-export` and run `blender-asset-qa` before calling it done.

### Mistakes the tutors explicitly warn against
- Bevelling with unapplied scale gives skewed bevels (DIMENSION, Josh, Aryan).
- Bevelling edges one at a time under SubD leaves broken loop ends (Aryan).
- Joining (Ctrl+J) instead of a Union boolean: the geometry isn't actually merged (Josh).
- Float/Fast solver on coplanar faces leaves junk; use Exact or offset the cutter (Josh).
- Leftover Mark Sharp edges show as lines after a bevel; clear sharp first (Josh).
- Merge by Distance set too high collapses the mesh (Josh).
- Two overlapping edges create a fake hard line (DIMENSION).
- Mirror placed after Bevel/SubD pinches the seam (CG Boost).
- Shrinkwrap on a whole detailed object flattens it; use a vertex group or a lattice (Grant, CG Boost).
- Expecting Weighted Normal to fix a bent n-gon; it can't (Josh).
- A flat chamfer-free low poly reads harsh; even one bevel segment improves the read (Josh).
- Big samples for normal bakes waste time; 16 is enough (Aryan).
