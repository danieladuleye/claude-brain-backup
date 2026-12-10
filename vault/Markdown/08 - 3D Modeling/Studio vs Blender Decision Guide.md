# Studio vs Blender Decision Guide

**Studio Parts** suit blockouts, modular architecture, collision-first props, rapidly iterated gameplay geometry and simple stylized assets. **Blender meshes** suit custom silhouettes, organic forms, controlled topology/UVs, rigged assets and authored surface detail.

## Workflow
Block out at actual Roblox play scale first. Confirm silhouette and camera distance. Model detailed meshes only if gameplay benefits. Import with correct pivot, orientation, collision setting and materials, then profile visual cost on representative devices.

Before replacing a shared visual template, inventory every clone and display consumer. Preserve the existing root type, pivot, scale, orientation, collision and interaction contract, or migrate all consumers together. Verify the new asset in every real context, including moving conveyors, held tools, flat placement and any viewport preview.

## Studio-verified example — shared pack visual, 2026-10-02

A first custom booster-pack mesh replaced a shared `BasePart` template. Keeping the root part and tool-handle contract avoided a gameplay rewrite. The same asset was checked on the conveyor, as a carried/placed pack, in the billboard/prompt flow, and in the opening viewport. This confirmed that template compatibility and consumer coverage matter more than whether a mesh imports successfully.

Status: operational decision guide; detailed exporter settings require Blender and Roblox version-specific verification.

## Decision table (added 2026-11-25)

Rule of thumb: **if it's mostly boxes, wedges and cylinders, or the player builds, moves or collides with it, make it in Studio. If its silhouette is curved, organic, sculpted or needs its own UVs, deformation or a rig, make it in Blender.**

| Thing | Where | Why |
| --- | --- | --- |
| Blockouts, layout, scale tests | Studio | Iterate in the real camera and at play scale; nothing to export |
| Buildings, walls, floors, stairs, shelves, counters, plots, tycoon pads | Studio Parts | Modular and snappable; collision is the geometry; cheap to edit live |
| Stylised low-poly architecture with bevels, arches, roof tiles, trims | Blender, then MeshParts | Bevels and repeated trim pieces are crude in Parts and heavy as CSG |
| Decor and hero props (plants, lamps, statues, trophies, food, packs, weapons, tools) | Blender | Curved silhouettes and controlled topology; Part-built decor reads crude (Daniel rejected this 2026-11-05) |
| Characters, pets, creatures | Blender | Organic forms, rigging, skinning, faces |
| Anything rigged or deforming (pets, mounts, flags, packs that tear) | Blender | Bones and skinned meshes only come from there; Empire's pack was split along the tear line in Blender |
| Terrain, water, large grass fields | Studio Terrain | Native, LOD'd, cheap; Blender can't make it |
| Rocks, cliffs, trees and foliage clusters | Blender (or a vetted asset pack) | Organic shapes; reuse a few variants rotated and scaled |
| Materials for Parts | Studio MaterialVariants | Tileable textures on Parts; textures painted in Blender go on meshes only |
| Hand-painted or baked textures, AO, gradients | Blender bake, then a SurfaceAppearance or texture on the MeshPart | Per-asset authored surface |
| Lighting, atmosphere, post effects | Studio | Engine-only |
| VFX | Studio (ParticleEmitters, flipbooks, Trails) | Daniel's rule: particles and flipbooks, not meshes; Blender only for the occasional mesh shell or flipbook render |
| Thumbnails and ad renders | Studio capture or a Blender render of posed rigs, then a paintover | Studio for the real look; Blender (or Moon Animator posing) for hero poses and lighting control |
| Animations | Studio animator (Moon or Eclipse) for Roblox rigs; Blender for creature rigs | Keep keyframes where the rig lives |

Budget checks before Blender: triangle count per prop (aim for hundreds, not thousands, for repeated decor), one material per mesh where possible, the pivot at the base, and a collision fidelity of Box or Hull for decor. Repeated decor should use the same MeshId so Studio instances it.
