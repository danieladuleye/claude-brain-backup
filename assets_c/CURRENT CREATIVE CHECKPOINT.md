# Creative checkpoint — November 16, 2026

This is the shared Codex/Claude continuation record. The goal currently reports `usageLimited`, not complete. Daniel has not approved the models or shop as final-quality work. Preserve the latest files and resume from concrete visual defects rather than repeating broad library collection.

## Current files

- Blender: `03 Blender and 3D\Codex Reef and Tools\Codex_Tools_Reference_Rebuild.blend`.
- Active scene: `Codex Tools - Reference Bench`, arranged so the five props do not overlap. The historical folder name does not restore the canceled reef task.
- Current geometry: original Codex pistol, AK and RPG exterior game props; licensed CC0 Poly Haven hammer and spade. Do not present those two source models as original Codex geometry.
- Latest pistol: v5 front-only finger contour, smooth backstrap and a restrained stippled palm field. Current render: `review_v5\Pistol\oblique.png`.
- Latest complete static GLB pack: `exports\`, with per-asset previews and `export_manifest.json`.
- Studio UI source/export: `04 Asset Library\UI and Icons\Codex Generic Shop\build_shop.luau` and `GenericShopPrototype.rbxm`.
- Actual final UI screenshots there: `after-weld-and-generated-icons.png`, `final-portrait.png`, `final-lower-card.png`.

## What is verified

The original three current meshes have zero open/nonmanifold edges, zero degenerate faces, finite UVs and no missing UV layers at the recorded audit. Final triangle counts are pistol5464, AK5732 and RPG4096. The delivery hammer is3617 triangles; the delivery spade was reduced from11436 to4000 on a copy. Its one-way maximum source-vertex to reduced-surface error measured0.000331 stud; the reduced preview was inspected. This metric is not a complete shape or UV-distortion proof.

All five latest GLBs were exported from the intended active scene, with exactly one joined mesh per asset, and cleanly reimported. Their triangle counts, dimensions, UV presence and loaded texture nodes matched. The numeric dimensions are studs and require `MeshScaleUnit.Stud` on a Studio file import. Tool grip pivots are inferred; avatar hand fit is unverified. These are static visual props, not rigged weapons or gameplay systems.

The first export attempt accidentally included selected objects from other scenes. The clean-reimport gate caught this before upload. The exporter now explicitly uses `use_active_scene=True` as well as selection, and uses explicit scene/view-layer overrides. Do not assume selection alone isolates a multiscene blend file.

The initially pale model renders came from excessive review-light power, not a faulty saved sRGB atlas. Direct PNG samples disproved the first gamma hypothesis. No inverse-gamma patch was applied. The current finishing maps incorporate reviewed CC0 Poly Haven wood and ambientCG Metal038 grain plus original subtle polymer response in a portable1k atlas. Color is sRGB; normal/scalar maps are Non-Color; normal maps are tangent-space OpenGL.

## Studio UI corrections to preserve

Five original generated images were uploaded through Open Cloud and returned Approved: shopping bag, gift, coin pile, potion and a separate simple single currency coin. The Weld source texture was downloaded unmodified from Daniel's selected UI Resources catalog and uploaded separately. `asset_ids.json` resolves the resulting Decal IDs to actual Image IDs; `upload_manifest.json` preserves operations, hashes and approval results. No credential value is in these files.

The actual Studio-owned images were resized to1024×1024 from1254×1254 local masters. Transparent-alpha crop rectangles were scaled accordingly. Price buttons use the single currency coin, rather than a small detailed pile. Its visible-height/number-height ratio measured1.05 with matched vertical centers at the checked layout.

There are zero Weld images under button ancestors. Only the header and three card faces retain Weld. The actual existing first-card transparency curve was preserved and applied to those four pattern images; it fades more at the ends and less near the middle. The section's amber highlight uses a fixed color with a separate high-at-both-ends transparency sequence. Do not replace these fades with a navy-to-brown color gradient.

The latest UI has larger title/descriptor type, saturated cyan/lime/gold surfaces, clean gradient buttons, a grouped starter-bundle illustration and separate portrait composition. Final Edit screenshots include the lower potion card. All visible generated artwork was verified loaded at those checks. No playtest, purchases, performance measurement or game publication was performed. Prices/products are fictional prototype copy.

## Engine model caveats

Five v4 Model assets were uploaded and returned Approved, and a temporary Studio import returned the expected single MeshPart per model, dimensions and all four SurfaceAppearance map IDs. The folder later disappeared from Workspace; neither Codex root nor the UI agent removed it. Root did not reinsert it over a potentially deliberate edit.

Those cloud Model IDs in `exports\upload_manifest.json` refer to the earlier v4 upload checkpoint, not the latest v5 local GLB hashes. Do not label the current local pack uploaded without comparing hashes. The Blender/export checkpoint remains available independently.

The raw-ID preload probe was not valid evidence that PBR render loading succeeded or failed: mesh IDs were requested through an inappropriate generic content path, and current ContentProvider documentation explicitly excludes SurfaceAppearance from PreloadAsync because it uses processed texture packs. Studio also logged texture-pack generation requiring a valid place/universe while this place has PlaceId0. A separate metadata read through the configured key returned403 and was not bypassed. Actual Studio PBR appearance remains unverified; field values and import dimensions are not a rendered acceptance check.

## Honest review and continuation

Read `review_v4\FRESH VISUAL REVIEW.md`. The independent reviewer inspected all15 gun views plus source references and the actual shop screenshot. The three original guns were rated around6–6.5/10 at that checkpoint. Remaining weaknesses include AK stock/body transitions and selected-reference stock angle, RPG optic/secondary forms, and the pistol's grip/surface treatment. The later v5 pistol addresses part of that last criticism; it has not received a fresh independent acceptance review. Do not inflate scores or call this perfection.

The original fish study and motion evidence remain in `03 Blender and 3D\Codex Fish Study`. Broad subject/style, anatomy/articulation, UV/shading and UI research remains in `05 Guides and Research\Blender AI Skills Research 2026-11-15`. Research volume is not proof of learned mastery.

Both workers' local routing files point to `SHARED_CREATIVE_WORKFLOW.md`. A read-only Claude peer-review request and attempted response are saved in the research root. The actual Claude CLI returned “Not logged in”; no acknowledgment by an existing Claude conversation is claimed. The shared files are accessible for its next authenticated session.

Useful free asset intake, source licenses, hashes and scan results are under `04 Asset Library\Research Intake 2026-11-16`. Kenney UI Pack was acquired as CC0; the Particle download failed and is excluded. BuiltByBit/ClearlyDev listings were account/license-gated, so no bypass or claimed download occurred. Defender reported no threats for scanned static intake; that is not a guarantee.
