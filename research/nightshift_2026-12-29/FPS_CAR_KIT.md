# FPS Hypercar Kit V2 - Veyra W16 (`2026-12-29`)

## Summary
Full ground-up V2 remake of the Roblox FPS car kit after V1 (`Apex GT`) was rejected for boxy silhouette, glued-on details, and non-opening painted door lines. Modeled against Bugatti Chiron/Divo proportions and Claude's unfinished Bugatti studio render (`Glacier Sky Metallic Blue + Liquid Dark Gunmetal` two-tone, brushed-silver dorsal spine and C-line arch, carved horseshoe grille, 5-split Y-spoke forged wheels), completed with real separate hinged opening doors, curved almond door glass, crystal-clear one-way windshield, luxury Saddle Cognac + Charcoal Alcantara + Carbon FPS cockpit, finished rear louver bay + 6-strake carbon Venturi diffuser + quad titanium exhausts, and imported live into Roblox Studio `Place1`.

Repo: `https://github.com/danieladuleye/roblox-fps-car-kit`

## Blender Class-A SubD Architecture & Visual Iteration (4 Passes)
- **Unified Shared Seam Curves (`build_hypercar_v2.py`):** Instead of floating uncoordinated patches, every adjacent panel evaluates shared parametric Catmull-Rom curves (`hood_fender_seam`, `fender_door_seam`, `c_line_curve`, `door_trailing_seam`, `deck_haunch_seam`) so panel gaps stay crisp (3.5 to 8 mm) with zero triangular pinches or gaps.
- **Per-Shell Modifier Cleanup:** Applying `Mirror`, `Subsurf` (Level 2), `Solidify`, `remove_doubles`, and `recalc_face_normals` per sub-object BEFORE `bpy.ops.object.join()` prevents adjacent closed panels from welding into non-manifold or inverted-winding shared edges.
- **11 Modular Roblox-Ready Meshes (11/11 `blender-asset-qa --profile roblox` PASS, 0 errors, every mesh under Roblox 20,000-tri cap):**
  - `SM_Hypercar_BodyFront`: 17,368 tris
  - `SM_Hypercar_BodyRear`: 17,672 tris
  - `SM_Hypercar_Door_L` / `SM_Hypercar_Door_R`: 1,756 tris each (pivoted at front A-pillar hinge)
  - `SM_Hypercar_DoorGlass_L` / `SM_Hypercar_DoorGlass_R`: 384 tris each (exact door hinge pivot)
  - `SM_Hypercar_Glass`: 1,380 tris
  - `SM_Hypercar_Lights_Glow`: 2,744 tris (Neon-ready quad-LED headlights, rear LED blade, red dorsal spine)
  - `SM_Hypercar_Interior_Cockpit`: 11,300 tris
  - `SM_Hypercar_SteeringWheel`: 2,324 tris (centered at `(0, 0, 0)` for `Motor6D` spin)
  - `SM_Hypercar_Wheel`: 2,764 tris (5-split Y-spoke geometric mesh rim + tire + rotor at `(0, 0, 0)`)

## Key Roblox Studio & Luau Engineering Lessons Learned
1. **`Attachment.WorldCFrame` Before Parenting to `Workspace` Bug:** Setting `att.WorldCFrame = targetCf` on an unparented `Model` (`car.Parent == nil`) falls back to raw local `CFrame` and double-translates attachments once parented to `Workspace`. Fix: always assign `att.CFrame = parentPart.CFrame:ToObjectSpace(targetWorldCf)` directly. Verified `suspDist = 1.850` (exact match to `freeLength`) and `DriverCameraEye` at exact `(-1.37, 3.46, 0.91)` stud offset.
2. **Unpublished Place `EditableMesh` Live Import + Client Rehydration:**
   - Splitting all 11 Blender meshes by material role into 49 binary Base64 chunks (`VeyraW16_MeshData.rbxm`, 760 KB) and building via `AssetService:CreateEditableMesh()` + `AssetService:CreateMeshPartAsync(Content.fromObject(em))` puts the full 59,640-tri two-tone hypercar into an unpublished Studio place in 1.54 seconds.
   - **Critical gotcha 1:** Never call `em:Destroy()` after `CreateMeshPartAsync(Content.fromObject(em))` or the `MeshPart` immediately renders invisible; keep `EditableMesh` instances retained in a live module table (`_G.__VeyraLiveEditableMeshes`).
   - **Critical gotcha 2:** `EditableMesh` objects do not replicate across the Server-to-Client network boundary. `CarDriverController.client.luau` calls `VeyraMeshRehydrator.hydrateCarClientVisuals(car)` on the Client so unpublished places render the full 3D car in Play mode too, while `assets/export_glb/` and `assets/export_fbx/` support permanent Asset Manager upload once published.
3. **PhysicalProperties Friction Cap:** Roblox clamps `PhysicalProperties` friction to `[0, 2]`. Keep `frontTireFriction <= 2.0` and `normalTireFriction <= 1.95` to avoid Studio output warnings.
4. **3D `SurfaceGui` Bezel Clearance:** Offset the live `DashboardScreen` `Part` +0.04 studs toward the driver relative to the Blender cluster bezel so `DigitalClusterUI` (`MPH`, gear, RPM bar) renders cleanly proud without z-fighting.

## Verification Artifacts
- Blender 1080p renders: `renders/Hypercar_4View_Studio.png`, `renders/Hypercar_DoorsOpen_3Q.png`, `renders/Hypercar_FPS_Driver_POV.png`
- Live Roblox Studio `Place1` captures: `renders/Studio_Place1_Front34.jpg`, `renders/Studio_Place1_Rear34.jpg`, `renders/Studio_Place1_DoorsOpen.jpg`, `renders/Studio_Place1_FPS_Cockpit.jpg`
- Toolchain: `blender-asset-qa --profile roblox` 11/11 PASS, `selene` 0 errors/0 warnings, `lune` 7/7 PASS, `rojo build` PASS.
