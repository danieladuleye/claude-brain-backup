# Blender to Roblox Export Checklist

- [ ] Confirm target geometry type: static mesh, skinned rig, or multipart assembly.
- [ ] Apply/inspect scale and rotation with export workflow in mind.
- [ ] Place object origins/pivots intentionally.
- [ ] Check normals, smoothing and mesh topology.
- [ ] Remove hidden geometry and unused material slots.
- [ ] UV unwrap and inspect seams/texel density.
- [ ] Validate material and texture compatibility with Roblox import.
- [ ] Export a **single small test object** before batch exporting.
- [ ] Inspect size, axis orientation, collisions, lighting and close/far silhouette in Studio.
- [ ] Profile imported result; check device constraints.

Status: generic workflow. Exact exporter switches are version-specific and still require research.

## Palette mesh joining check — November 8, 2026

Verified in Blender 4.5.4 with a static pet export: primitive meshes used `UVMap`, while custom facial markings used `PaletteUV`. Joining them preserved separate layers and the markings sampled the wrong palette swatch in the render. Normalize the active UV-layer name on every component before joining; then verify the joined mesh has the intended single layer and inspect its face colors. For generated palette images, save and reload the actual PNG before final rendering so the preview samples the same image used by the export. A local FBX reimport confirmed one mesh, one UV layer and one material; after topology cleanup, the audit reported zero warnings. This is Blender/export evidence only, not a Studio import or performance check.

## Verified Studio-local mesh fallback (2026-10-10)

When Open Cloud model upload is unavailable but an authorized Studio editor session is connected, an audited Blender mesh can still be installed without changing the runtime template contract:

- Export the Blender mesh Y-up with -Z forward, triangulate it, and retain per-corner UV indices.
- Rebuild that exact topology through `EditableMesh`, including `AddUV()` and `SetFaceUVs()`.
- Create the single `MeshPart` with `AssetService:CreateMeshPartAsync(Content.fromObject(editableMesh))`.
- Preserve the old template's CFrame, children, attributes, anchoring, and collision/query settings, and keep a Studio backup before replacement.
- Verify the resulting dimensions and every shared consumer in a real playtest. The Soccer Card Shop pack test produced a 2.2 x 3 x 0.34 MeshPart with 374 vertices and 744 triangles.

Texture note: a face-aligned SurfaceGui wrapper image is a reliable visual fallback for dynamically generated MeshParts if the legacy MeshPart TextureID does not visibly resolve in the current Studio session. Keep the body Color set as the edge/loading fallback and verify the uploaded image independently in an ImageLabel.

Evidence: verified in the connected Soccer Card Shop Studio place, including conveyor clones, ten pack colorways, and runtime error checks.

## Converted-curve and facing checks (verified 2026-11-04)

In Blender 4.5, converted capped Bezier tubes in a prop kit rendered normally but the topology audit reported coincident cap seams as non-manifold edges. Welding vertices at 1e-6 units, dissolving degenerate edges, recalculating face normals, and triangulating again removed the warnings. Audit signed volume as well: a thin planar emblem extrusion had reversed faces that were easy to miss in a two-sided workbench render. Re-run the audit after cleanup; a successful render is not proof of valid export geometry.

Check an asymmetric prop against its actual in-game interaction face. The tested FBX/Open Cloud pipeline imported upright at the correct stud dimensions but required a 180-degree Y correction of a monitor's art around the preserved Screen anchor. Do not rotate the authored SurfaceGui-bearing Screen just to align imported art. Reset imported PivotOffset rotation separately from the mesh's facing.

MeshPart:ApplyMesh can replace mesh content and collision data while preserving the existing part instance and its child contracts. Capture and restore Size, CFrame and PivotOffset deliberately, then recheck tint, texture and fidelity properties. Evidence: 57 prop meshes updated in Edit mode while preserving named children and transforms; final Blender audit across three kits reported zero warnings.

Official method reference: https://create.roblox.com/docs/reference/engine/classes/MeshPart#ApplyMesh .


UV count alone does not establish usable texture mapping. A read-only EditableMesh check of an existing pack body returned thousands of UV entries, but every coordinate was exactly the same point. Inspect UV bounds and distribution before producing a wrapper atlas or promising that TextureID will show face artwork. When the owner's geometry must stay intact, a face-aligned SurfaceGui can be an integration option; test it across closed/open animation stages rather than silently replacing the mesh.

## Repairing collapsed pack UVs (verified 2026-11-11)

The connected Tackle pack was exported through EditableMesh into OBJ and imported into Blender 4.5.4. Its 8,850 vertices and 17,696 triangle indices matched exactly after import. Separate front, rear and edge UV islands allowed ten texture atlases to share the original geometry. Reading the uploaded mesh back in Studio found zero UV error against Blender's per-corner coordinates. For a tearing animation, map the body and flap against the complete pack bounds using their authored relative transforms, so the artwork crosses the tear consistently.

Account for both UV island aspect and physical face aspect when placing a square logo on a portrait atlas. A square pixel patch can become an ellipse on the mesh when its island has different texel density along X and Y. Check the rendered logo before uploading a full texture batch.

The signed-in Studio plugin context successfully uploaded EditableImage and EditableMesh assets through AssetService:CreateAssetAsync. In this session, CreateAssetVersionAsync rejected the Image type despite the documentation listing it. Creating a replacement image asset succeeded. Successful ContentProvider loads and UV comparisons were Edit-mode evidence. The Windows lock screen prevented fresh Studio screenshots, and gameplay was not playtested in this pass.


## Asset-backed mesh upload from Blender topology (verified 2026-11-13)

A locally loaded Studio plugin uploaded an EditableMesh directly with AssetService:CreateAssetAsync(editableMesh, Enum.AssetType.Mesh, {Name = ..., Description = ...}); check both pcall success and Enum.CreateAssetResult.Success. The second return value is the mesh asset ID. CreateMeshPartAsync(Content.fromAssetId(assetId), options) then produced a persistent asset-backed MeshPart. Content.fromObject(editableMesh) is for temporary object-backed mesh rendering, not the current CreateAssetAsync object argument.

A bevelled Blender mesh retained all 188 triangles and exact stud bounds through this route. The encoded asset split vertices by corner attributes, so its vertex count increased while triangle geometry matched. Uploaded normals differed by at most 0.03 degrees; compare normals with a small angle tolerance rather than exact equality. Preserve per-corner normals and UVs explicitly through SetFaceNormals and SetFaceUVs. This was verified by reading the uploaded asset back and by an Edit-mode visual preview; runtime behaviour was not tested.

Official source: https://create.roblox.com/docs/reference/engine/classes/AssetService#CreateAssetAsync .
