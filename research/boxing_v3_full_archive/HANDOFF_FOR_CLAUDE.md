# Boxing Suite V3 — Full Handoff for Claude (2026-12-26)

## Cloud Place Reference
- **Roblox Place:** `Boxing` (`placeId: 113915895334205`, `universeId: 10795156720`)
- **Live Hierarchy in Place:**
  - `ReplicatedStorage.BoxingSuite`: `BoxingClipBuilderV2`, `BoxingClipDataA`, `BoxingClipDataB`, `BoxingClothing`, `BoxingGloves`, `BoxingHeavyBag` (dormant), `BoxingLoader`
  - `ReplicatedStorage.BoxingAnims`: 37 baked 60 FPS `KeyframeSequence`s (also mirrored in `StudioPreviewRig.AnimSaves`)
  - `StarterPlayer.StarterCharacterScripts.BoxingController`
  - `StarterPlayer.StarterPlayerScripts.BoxingShowcaseDriver`
  - `Workspace.BoxingArena`: `BoxingRing`, `ShowcaseBoxer`, `SparringPartner`, `StudioPreviewRig` (NO heavy bag spawned)

---

## Known Issues Flagged by Daniel (Fix First!)
1. **Gameplay feels laggy, jittery, and buggy:**
   - Audit `BoxingController.luau` and `BoxingShowcaseDriver.luau` first. Likely culprits:
     - Mid-swing hot-swap between full-body (`Jab`, `Cross`, etc.) and `*_Upper` tracks causing pops/jitter during movement transitions.
     - `LinearVelocity` bursts / root physics interactions fighting `Humanoid` movement.
     - Runtime `EditableImage` / `EditableMesh` synthesis on spawn (`BoxingClothing.Apply` + `BoxingGloves.Attach` running pixel-by-pixel Luau loops on the client main thread -> startup hitch). Consider uploading the ready `585x559` PNGs to Creator Hub and setting `BoxingClothing.PUBLISHED_IDS` so native `Shirt`/`Pants` load with zero CPU cost.
     - `BoxingLoader` fallback/stepping or track priority overlaps between locomotion (`Movement`) and upper-body strikes (`Action`/`Action2`).
2. **Boxing gloves do NOT fit Roblox's visual style:**
   - Current `BoxingGloves.luau` builds a high-poly realistic organic Cleto Reyes EditableMesh (`~4,880` tris, bumpy cowhide Leather material). Daniel wants **stylized, Roblox-native boxing gloves** that fit classic/modern blocky R15 proportions cleanly rather than photorealistic leather blobs.
3. **Sparring partner wasn't usable/present as expected for testing:**
   - Daniel reported not being able to test animations on a sparring partner because it wasn't there/working in his Edit/Play session. Verify `Workspace.BoxingArena.SparringPartner` persistence, `Archivable`, `HumanoidRootPart.Anchored`, collision/grounding, and `BoxingShowcaseDriver.luau` target resolution (note: Studio Edit-mode `EditableImage`/`EditableMesh` DataModelContent does NOT persist across place save/reopen, so rigs revert visually until runtime scripts re-apply or published AssetIds are used).
4. **Heavy punching bag skipped for now:**
   - `BoxingHeavyBag.luau` is saved as a dormant module in `ReplicatedStorage.BoxingSuite` and archived here, plus full constraint/deformation research in `docs/boxing_gloves_and_heavy_bag_blueprint.md`. Wire it up only after core combat, gloves, locomotion, and sparring partner feel tight.

---

## Archive Directory Map
- `scripts/studio_v3/` — Exact authoritative Luau scripts deployed to `Boxing` (`placeId: 113915895334205`):
  - `ReplicatedStorage_BoxingSuite/BoxingClipBuilderV2.luau` (37-clip decoder & Shoemake Cubic S^3 reconstructor)
  - `ReplicatedStorage_BoxingSuite/BoxingClipDataA.luau` & `BoxingClipDataB.luau` (22 packed ACCAD/CMU mocap clips)
  - `ReplicatedStorage_BoxingSuite/BoxingLoader.luau` (native AnimationClipProvider/KSP loader + PreSimulation fallback)
  - `ReplicatedStorage_BoxingSuite/BoxingGloves.luau` (current EditableMesh gloves — replace with stylized Roblox-native gloves)
  - `ReplicatedStorage_BoxingSuite/BoxingClothing.luau` (4-tier Female/Male detector + live Decal/published Shirt+Pants clothing)
  - `ReplicatedStorage_BoxingSuite/BoxingHeavyBag.luau` (dormant deformable heavy bag module)
  - `StarterCharacterScripts/BoxingController.luau` (player combat, locomotion, victim preview `V`, attire toggle `M`, KO `K`)
  - `StarterPlayerScripts/BoxingShowcaseDriver.luau` (arena NPCs, receiving-side hit reactions, `P` Spar Test mode)
- `scripts/pipeline/` — Python mocap compilers (`compile_boxing_v3_mocap.py`, `pack_cubic_v2.py`, audit scripts), Blender glove generator (`build_boxing_gloves_blender.py`), and 2D clothing generator (`generate_2d_boxing_clothing.py`).
- `docs/` — All research notes, specs, bibles, and verified Roblox API gotchas:
  - `AAA_Boxing_V3_Polish_Spec.md` (37-clip spec, ACCAD/CMU audit, victim reactions, closed-form supine KO math)
  - `boxing_gloves_and_heavy_bag_blueprint.md` (Blender gloves & heavy bag constraint/skinning research)
  - `boxing_r15_animation_bible.md` (R15 joint & boxing biomechanics reference)
  - `research_2d_roblox_clothing_uv_and_gender_detection.md` (official `585x559` UV coords, mirror formula, warm glaze, 4-tier gender IDs)
  - `research_game_anim_and_boxing_biomechanics.md`, `research_boxing_mocap_datasets_and_sources.md`, `research_aaa_roblox_combat_animation.md`, `research_roblox_boxing_craft.md`
  - Also see `../boxing_v3_anim_blender_2d_clothing_learnings.md` for concise Dec 2026 Studio API gotchas (`CreateDataModelContentAsync` 2-tuple return, `CreateMeshPartAsync` origin preservation, `EditableMesh` CCW winding).
- `assets/` — Official `585x559` clothing PNGs (`BoxingTrunks_Red/Blue`, `SportsBra_Female`, `MuscularTorso_Male`, `clothing_qa_sheet.png`), Blender `.blend`/`.glb`/`.fbx` + renders, and V3 animation contact sheets (`preview_v3/`).
