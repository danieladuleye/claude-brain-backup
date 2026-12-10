---
tags: [roblox, editablemesh, destruction, field-tested]
---

# EditableMesh Crumple (Cardboard Dents)

Found 2026-11-14 making smashed presents crumple like real boxes instead of breaking into pieces. Checked on Studio screenshots in Edit mode. Not playtested.

- **Low-poly box meshes can't dent.** A bevelled box from Blender has vertices only at its corners and bevels: 96 vertices and none in the middle of a face. Re-export with every face cut into a grid (about 0.45 studs per cell), built face by face and welded.
  - `bmesh.ops.subdivide_edges` with different cut counts per axis leaves the faces un-gridded.
  - Result: 720 vertices on the box body. Script: `Presents Game\present_crush.py`.
- **Recipe:**
  1. `AssetService:CreateEditableMeshAsync(part.MeshContent)` (fixed size).
  2. `part:ApplyMesh(AssetService:CreateMeshPartAsync(Content.fromObject(mesh)))`.
  3. `ResetNormal` on every normal, so lighting follows the new shape.
  4. Read once with `BatchGetValues(vertexIds)`, write each frame with `BatchSetValues`.
- **Mesh space to part space:** vertex positions are in mesh space. Part space is `position * (part.Size / part.MeshSize)`.
- **Deform in one shared space** (the root hitbox), and apply the same function to the box, the lid and the ribbons so they bend together.
- **Dent shape that reads as cardboard:**
  - Displacement is wide and shallow: falloff across the surface, not a sphere.
  - It's strongest at the hit and fades toward the far face, which holds its shape.
  - Ridged noise across the dent makes folds.
  - A hit from above squashes toward the floor, bows the sides out and sags the top in the middle.
- **Replicate it as data, not geometry.** The server appends dents (box-space point, direction, power, slam flag, seed) to a JSON attribute, and every client bends its own copy. Apply in order, cap the list, and apply instantly for late joiners.
- **Permissions gate:** editing meshes fails in a published game until **Allow Mesh / Image APIs** is on in Experience Settings > Security. Studio Edit mode worked without it.
