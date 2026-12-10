---
tags: [roblox, tackle-soccer, environment-art, studio-parts, blender]
status: v7-edit-mode-verified-runtime-pending
---

# Tackle Soccer zone-art rebuild

## Scope and boundary

- Target: `tackle soccer players`, placeId `109940126300826`.
- Live environment path: `Workspace.Zones.Section1..Section10.WorldArtV2`.
- Latest recovery snapshot: `ServerStorage.Tackle_ZoneWorld_Before_20261016_V4_ReferenceRebuild`.
- Earlier V2 and V3 snapshots remain available.
- Reference places inspected read-only: Steal an Egg, Roll a Slime Army, Rodeo, and Odyssey.
- No Play/Run session and no publish occurred. All evidence below is Studio Edit-mode evidence.

## Corrected construction rules

- The world is block-led. Parts are the default construction language.
- Proven reference assets may contain WedgeParts, but wedges are not improvised merely to increase detail.
- Cosmic silhouettes are the narrow exception: the user explicitly requested original Blender mesh shapes for stars and galaxy props.
- Odyssey is a visual reference only for the Japanese room. Its mesh trees and finished Torii were staged for study, then removed from the live zone.
- Every live environment BasePart uses `Material=Plastic`.
- The only live material variants are `Weld` and `Universal`.
- `Weld` marks trunks, branches, posts, beams, rails, columns, piers, and similar joined structure.
- `Universal` marks foliage, stone, ice, bone, water accents, and ornamental masses.
- All scenery is anchored and has `CanCollide=false`, `CanTouch=false`, and `CanQuery=false`.
- No scripts are permitted inside `WorldArtV2`.

## Reference findings

- Rodeo stores useful authored environments under `ServerStorage.Maps`.
- Rodeo's Snow map supplied the Christmas tree and two snow-bank meshes. They were sanitized and installed as non-interactive scenery.
- Rodeo's volcano was copied for study, but it did not fit this lane and was removed from live use.
- Odyssey supplied proportion and composition reference for its entrance Torii, cherry blossoms, and stone lanterns. The live Japanese zone is an original block translation, not a copied mesh scene.
- Steal an Egg's useful lesson is room composition: one readable landmark, asymmetric secondary masses, varied scale, and intentional empty gameplay space.
- Joined reference props depend on overlapping descendants, restrained rotations, and a clear silhouette rather than scattered same-size pieces.

## Current V7 zone set

- Section 1 Forest: authored block trees, log, bushes, and varied flowers.
- Section 2 Lake: basin, connected dock, waterside tree, reeds, lilies, and small planting.
- Section 3 Desert: stepped pyramid, joined mesa, cactus set, a connected sandstone arch, and a low buried skeleton.
- Section 4 Jungle: large joined block trees, pool, bushes, and a connected moss temple arch. The floating vine set was removed.
- Section 5 Snow: four snow trees, snowman, frozen pond, one Rodeo Christmas tree, two sculpted snow banks, and two three-spire persistent mesh ice gardens.
- Section 6 Volcano: an original six-tier calculated block caldera, two stepped lava flows, ordered basalt colonnades, and three reduced dead trees. The copied Rodeo volcano was removed.
- Section 7 Abyss: persistent low-poly rock shelves, whale skeleton, coral, a joined sunken arch, and bubbles. The former flat sand slabs were removed.
- Section 8 Prehistoric: the rib tunnel was reduced to 45 percent scale and moved off the center lane; fossils, cycads, bones, research table, and an open excavation frame remain.
- Section 9 Cosmic: original Blender-authored star, ringed planet, and spiral-galaxy layouts were rebuilt as persistent opaque EditableMesh content. The former overlapping block assemblies were deleted, removing their z-fighting.
- Section 10 Japanese: one calculated block Torii, four distinct joined block sakura silhouettes, two block lanterns, and nine stepping stones. No Odyssey meshes remain live.

## Blender and mesh artifacts

- Source project: `cosmic_meshes/cosmic_props.blend`.
- Exports: `cosmic_meshes/cosmic_star.fbx`, `ringed_planet.fbx`, and `spiral_galaxy.fbx`.
- Direct Roblox upload was unavailable because no Open Cloud asset-write key was configured.
- The same authored vertex layouts were installed without publishing by converting EditableMesh data to persistent DataModel-scoped opaque content.
- All installed MeshParts still obey the Plastic plus Universal material contract.

## Final Edit-mode evidence

- Final inventory: 1,482 BaseParts.
- Class split: 1,460 block Parts and 22 MeshParts; zero live WedgeParts and zero live UnionOperations.
- Mesh distribution: 10 in Snow, 4 in Abyss, and 8 in Cosmic.
- Japanese live geometry: 110 Parts and zero MeshParts.
- Static safety audit: zero scripts, zero collidable parts, zero touchable parts, zero queryable parts, and zero unanchored parts.
- Material audit: zero non-Plastic BaseParts and zero variants outside `Weld` or `Universal`.
- A true rotated world-AABB scan of the 24-stud center corridor found zero low scenery intrusions after scaling and offsetting the volcano.
- Gameplay-angle screenshots were reviewed after the V7 corrections for Snow, Volcano, Abyss, Prehistoric, Cosmic, and Japanese.
- Runtime movement, ball physics, guardian pathing, camera behavior, and device performance remain unverified until Play/Run is authorized.

## Superseded work

- The first generated side-strip prop pass was rejected for repeated silhouettes, weak joins, poor scale variation, and theme mismatch.
- V3's large slab ruins, floating jungle vines, spike-like desert bones, giant center rib tunnel, copied Rodeo volcano, copied Odyssey Japanese assets, and overlapping cosmic block assemblies are no longer live.

## V8 Blender volcano and pond-water replacement

- Added an original Blender-authored volcano source at `volcano_ponds/tackle_volcano_ponds.blend`, with an FBX export and multi-angle PNG previews beside it.
- The volcano is a watertight faceted sculpt, not a stepped Part assembly. It uses an asymmetric base, an uneven crater rim, three erosion gullies, broken slope rhythm, and a deliberately non-circular silhouette.
- Rock, crater lava, and the descending lava spill are three separate MeshParts so their colors remain independently editable.
- Installed the volcano as `Workspace.Zones.Section6.WorldArtV2.SculptedVolcano`, centered at approximately `(64, 18.92, 1500)` with a `78.38 x 37.83 x 63.75` stud visual footprint. Its nearest edge remains outside the 24-stud center escape corridor.
- Replaced Section 2's three rectangular `LakeBasin` slabs with `OrganicLakeWater`, a watertight irregular lake mesh sized to the former footprint.
- Replaced Section 4's three rectangular `JunglePool` slabs with `OrganicJunglePond`, a separately shaped watertight pond mesh. It is not a resized copy of the lake outline.
- The frozen pond remains ice rather than liquid water and was intentionally left unchanged.
- Recovery snapshot: `ServerStorage.Tackle_VolcanoPonds_Before_20261017`.
- Blender audit: 0 warnings; all production objects are triangulated and watertight with no loose vertices, zero-area faces, or non-manifold edges. The largest object is 1,568 triangles, far below Roblox's 20,000-triangle per-mesh platform ceiling.
- Studio scoped audit for the five new MeshParts: 0 scripts, 0 collisions, 0 touch/query surfaces, 0 unanchored parts, 0 non-Plastic materials, 0 invalid material variants, and 0 temporary mesh content. All use the `Universal` material variant.
- A live name scan found no remaining Part-based water under `WorldArtV2`; the only named water surfaces are the two new MeshParts.
- Edit-mode viewport inspection covered the volcano from an oblique and elevated crater angle, plus both pond footprints. Runtime movement and device performance remain pending because this workflow pass did not enter Play/Run.

### Form research used

- Blender's official sculpting guidance recommends even topology through voxel remeshing for predictable sculpting and calls out Clay Strips and related brushes for complex base forms. The production asset translates that principle into evenly distributed, watertight topology before low-poly reduction.
- Blender's official displacement guidance distinguishes real geometric displacement from bump-only shading; the volcano's ridges, gullies, crater, and broken slopes are actual silhouette geometry rather than a surface shader trick.
- USGS composite-volcano references show truncated cones, summit craters, blocky lava surfaces, and erosion-cut flank ravines. Those observations informed the crater and drainage cuts without copying a specific real volcano.

## 2026-10-17 follow-up

- Verified that the Steal an Egg reference place uses a customized copy of Roblox's official open-source custom `ProximityPrompt` sample, not the previously installed ExpressivePrompts package. Evidence: its `StarterPlayerScripts.Game.ProximityPromptScript` uses the same native control texture tables and `ProximityPromptService.PromptShown` lifecycle documented by Roblox, with an SAE-specific `InputIconsConfig` wrapper and game-specific additions.
- The Tackle prompt bootstrap was replaced from that SAE/Roblox implementation, while removing the SAE-only input-config dependency in favor of `UserInputService:GetImageForKeyCode()`.
- New original Blender gym source was created at `gym_meshes/tackle_gym_meshes.blend`: Starter, Pro, and Elite treadmills plus a bench-press rack, with separate recolorable bodies. Blender audit passed with zero warnings and all individual meshes below 2,500 evaluated triangles. Cloud model publication remains blocked because no `asset:write` Open Cloud credential is configured.
- Zone art pass added non-collidable, script-free worldbuilding to Sections 6-10 and preserved the Plastic plus `Weld`/`Universal` material contract. Runtime/gameplay validation was intentionally not performed in this pass.
