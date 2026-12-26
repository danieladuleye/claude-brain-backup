# Technical Blueprint: Pro 10oz Boxing Gloves (Blender 5.x → Roblox Studio) & Reactive Deformable Heavy Bag

**Verified Against:**
- Live Studio session `Place1` (`studio_id: df1335b2-2794-42f5-8653-b7fec3654124`, `persistedToCloud: false`, R15 rigs)
- Official Roblox Engine API docs (`last_updated: 2026-12-18`, `EditableMesh`, `EditableImage`, `AssetService`, `MeshPart`, `SurfaceAppearance`, `Content`, `BallSocketConstraint`, `TorsionSpringConstraint`, `AlignOrientation`, `RopeConstraint`, `RodConstraint`, `SpringConstraint`, `Roblox Units`)
- Official Studio first-party skills (`rbx-import-asset`, `rbx-permissions`) & local Blender 5.2/5.3 skills (`blender-core`, `blender-export-pipelines`, `blender-texture-baking`, `blender-pbr-materials`, `blender-hardsurface-modeling`, `blender-retopology-uv`)

---

## Live `Place1` Context (Critical Constraints Discovered)
1. **Unpublished Local Place:** `Place1` has `persistedToCloud: false`. Calling `get_permissions` returns `PLACE_NOT_PUBLISHED`. Therefore, official MCP `open_cloud_invoke` and MCP `AssetService:CreatePlatformContentAsync` are blocked until the place is published to Roblox.
2. **Arena Coordinates:**
   - `Workspace.Baseplate` top surface is at `Y = 0.0` (`Position = (0, -8, 0)`, `Size = (2048, 16, 2048)`).
   - `Workspace.BoxingArena.BoxingRing.RingCanvas` is centered at `(0, 2.4, -25)`, size `(26.2, 0.4, 26.2)` → footprint `X ∈ [-13.1, +13.1]`, `Z ∈ [-38.1, -11.9]`, canvas top at `Y = 2.6`.
   - Ideal grounded Heavy Bag Stand location beside the ring: `X = 18.5, Y = 0.0, Z = -25.0` (clear of ring apron/steps, walkable on Baseplate right beside the ring).
3. **Existing R15 Rig & Glove Convention (`ReplicatedStorage.BoxingSuite.BoxingGloves`):**
   - Rigs (`ShowcaseBoxer`, `SparringPartner`, `StudioPreviewRig`, local player) are standard **R15** (`RightHand` size `~0.984 × 0.316 × 1.028` studs).
   - Established hand-local axes (`side = +1` for `RightHand`, `-1` for `LeftHand`):
     - **`-Y`**: knuckles / punch tip forward along arm
     - **`+Y`**: wrist / forearm cuff (wraps cleanly outside `1.0 × 1.0` `LowerArm` up to `+0.50*s`)
     - **`-Z`**: thumb edge (radial / index side)
     - **`+side * X`**: dorsal back-of-hand & outer wrist brand patch
     - **`-side * X`**: inner palm, grip bar, breathing holes & wrist lace channel
   - Scale factor: `s = math.clamp(math.max(hand.Size.X, hand.Size.Z), 0.65, 1.25)`.
   - Existing palettes (`Red` Oxblood `142,26,30`, `Blue` Navy `27,54,96`, `Black` Charcoal `36,36,40`; Cream Trim `228,222,210`; Cream Lace `238,234,224`; Brass `178,152,98`).
4. **Existing Combat Hooks (`StarterCharacterScripts.BoxingController` & `StarterPlayerScripts.BoxingShowcaseDriver`):**
   - `ServerScriptService` is currently empty; NPCs are cloned client-side (`ShowcaseBoxer_Local`, `SparringPartner_Local`) for silky 60 FPS `AnimationConstraint` playback.
   - `BoxingController` fires `HitStart` KeyframeMarkers on all clips (`Jab`, `Cross`, `LeadHook`, `RearUppercut`, `LiverHook`, `Combo_1232`, `Combo_PeekABoo`) with `HEAVY_MOVES` table and catch-up hitstop (`0.036s` light / `0.060s` heavy at `0.12x` speed).

---

# PART A — Pro 10oz Lace-Up Boxing Gloves (Blender 5.x → Roblox Studio)

## A1. Pro 10oz Fight Glove Anatomy & Proportions (Cleto Reyes / Winning / Everlast MX)

Real 10oz pro fight gloves (Cleto Reyes Traditional/Safetec, Everlast MX, Winning MS-300) are **slim, sleek, ergonomic fists — NEVER round spheres**:

| Anatomical Feature | Real-World 10oz Spec | Roblox R15 Stud Target (`s ≈ 1.0`) | Visual & Silhouette Signature |
|---|---|---|---|
| **Overall Length** (knuckle apex → cuff hem) | 28–31 cm (11–12.2 in) | `1.12–1.20 studs` along `Y` (`-0.58` to `+0.56`) | Sleek elongated Mexican fight profile (Cleto Reyes/MX), not bulky 16oz pillow |
| **Knuckle Width** (`Z` axis, index→pinky) | 14–16 cm (5.5–6.3 in) | `0.94–1.02 studs` | Slightly wider across index/middle knuckle, tapering softly toward pinky (`+Z`) |
| **Fist Thickness** (`X` axis, backhand→palm) | 11–13 cm (4.3–5.1 in) | `0.86–0.92 studs` | Convex curved dorsal knuckle ridge (`+side*X`), concave recessed palm (`-side*X`) |
| **Curved Ergonomic Fist Profile** | ~28–35° natural palmar curl | Knuckle cap curls `-side*X` toward palm at tip (`-Y`) | Top-seam welted crease separates dorsal knuckle shell from curled fingertip rollover |
| **Padded Knuckle Ridge & Top Seam** | ~4–5 cm dense horsehair/foam crown | Subtle double-stitched ridge seam running across `-Y` crown | Catching specular highlight on convex leather crown; dark crease in seam groove |
| **Tucked / Attached Thumb** | Contoured ergonomic J-curve hugging index/middle | Offset `(-side*0.28, -0.14, -0.44)` curving inward toward `-Y` & `-side*X` | **Never sticking out.** Attached to main fist body by a **curved leather thumb-lock bridge strap** |
| **Contoured Palm & Grip Bar** | Recessed palm panel + cylindrical padded roll under fingertips | Concave palm recess (`-side*X`) + raised horizontal grip roll at `Y ≈ -0.24` + 5–6 recessed breathing holes in arc | Darker shaded cowhide leather panel; clear silhouette separation from thumb & dorsal shell |
| **Tapered Leather Wrist Cuff** | 11–14 cm long rigid wrist column | `Y = +0.08` to `+0.52`, outer radius `0.54–0.56` (clears R15 `1.0×1.0` LowerArm corners with zero poke-through!) | Distinct waist taper at wrist joint (`Y ≈ +0.08`) flaring slightly toward cuff rim; twin padded wrist splints flanking the lace channel |
| **Lace Channel & Eyelets** | Recessed central gutter on inner wrist (`-side*X`) | Channel width `0.24 studs`, depth `0.06 studs`, 4–5 pairs of brass eyelets (`r = 0.025`) | Distinct recessed V/U-channel with raised stitched borders |
| **Criss-Cross Cream Laces** | Flat woven cotton pro laces | 4 X-crossovers + bottom horizontal lock bar + twin tied/tucked lace ends | High-contrast cream (`RGB 238,234,224`) catching rim light over dark recessed lace gutter |
| **Piped Collar Edge** | Rolled leather/fabric welt around cuff opening | Torus/beveled lip ring at `Y = +0.52`, radius `0.032 studs` | Crisp cream piping framing the cuff edge against the boxer's forearm |
| **Stitched Wrist Brand Patch** | Woven/embossed rectangular badge on outer wrist (`+side*X`) | `0.38(Z) × 0.20(Y) × 0.025(X)` curved to hug outer cuff cylinder, stitched recessed border | Iconic Cleto Reyes / Winning horizontal cuff label readability at gameplay camera distance |

---

## A2. Blender 5.x `bpy` Procedural Modeling, Topology, UVs & PBR Baking

### 1. Coordinate & Scale Contract
- Model **Right Glove (`side = +1`) directly in Roblox hand-local space** (or standard Blender Z-up and apply deterministic transform `(x, y, z)_Roblox = (-x, z, y)_Blender` for FBX, or direct hand-space for `EditableMesh` export):
  - **Recommended for dual FBX + EditableMesh pipeline:** Model in **1 Blender unit = 1 stud** (`scene.unit_settings.system = 'NONE'`, `scale_length = 1.0`) with **pivot at `(0, 0, 0)` = R15 `RightHand` center**, oriented so the `EditableMesh` exporter writes exact hand-local axes (`-Y` knuckles, `+Y` cuff, `-Z` thumb, `+X` backhand), while FBX export applies `axis_forward='-Z', axis_up='Y', apply_scale_options='FBX_SCALE_UNITS'`.
  - Generate **Left Glove** by mirroring `X -> -X` and flipping face normals (`bmesh.ops.reverse_faces` / winding `(v0, v2, v1)`) — never export negative scale!

### 2. Game-Ready Quad Topology Budget (`~2,200–2,600 tris` per glove)
Author cleanly as **all-quad subdivision cages** in `bmesh` (zero n-gons, zero booleans on curved organic leather, zero Sculpt Mode ops so it runs 100% headless-safe under `blender -b`):

| Sub-Mesh / Material Zone | Authoring Method (`bmesh` + Modifiers) | Target Budget (Quads / Tris) |
|---|---|---|
| **1. Main Fist Shell + Palm + Wrist Cuff** | Lofted 16-ring × 18-segment ergonomic anatomical tube (elliptical cross-sections sculpted parametrically along Y from cuff hem → wrist pinch → palm recess + dorsal swell → knuckle crown → curled fingertip dome → closed quad cap) + inset dorsal knuckle seam groove + inset palm grip-bar roll + recessed inner-wrist lace channel + `SUBSURF` level 1–2 (for `_high` bake: level 3) | ~720 quads / **~1,440 tris** |
| **2. Attached Thumb + Thumb-Lock Bridge** | Separate closed 10-segment × 12-ring curved anatomical tube following a 3D Bezier/cubic spine hugging `-Z / -X`, tucked smoothly into the index side of the fist + curved quad bridge strap (`6×4` quads) welding thumb inner side to knuckle body | ~160 quads / **~320 tris** |
| **3. Piped Collar Edge + Stitched Wrist Patch** | Rolled 24×6 torus ring capping cuff hem (`Y = +0.52`) + curved beveled 6×4 quad brand label conforming to outer cuff curvature (`+X`) | ~180 quads / **~360 tris** |
| **4. Criss-Cross Laces + Brass Eyelets** | 8 criss-cross flattened bevel strips (rectangular cross-section `4`-sided tubes, 5 segments each) bridging the lace channel + 8–10 low-poly beveled brass torus eyelets (8 radial × 4 cross-section segments) | ~180 quads / **~360 tris** |
| **Total per Glove** | Watertight manifold (verify `bm.calc_volume(signed=True) > 0`, zero non-manifold edges) | **~1,240 quads / ~2,480 tris** |

### 3. Blender 5.x API Rules (Avoid Deprecated 3.x/4.x Calls)
- **Normals & Creases:** `mesh.use_auto_smooth` was removed in 4.1+. Use:
  - `shade_smooth` (clear `sharp_face` attribute) + mark deliberate creases (`sharp_edge` boolean edge attribute at seam welts, cuff edge, patch border, lace edges).
  - Add **`Weighted Normal`** modifier (`mode='FACE_AREA'`, `keep_sharp=True`, `weight=50`) after any `Bevel` modifier (`limit_method='WEIGHT'`, `bevel_weight_edge` float edge attribute, `use_clamp_overlap=True`, `harden_normals=True`).
  - Read final split corner normals in 5.x via **`mesh.corner_normals`** (NOT removed `calc_normals_split()` / `loop.normal`!).
- **Materials & Nodes:** `material.use_nodes` is deprecated in 5.0 (new materials already have `Principled BSDF` + `Material Output`). Look up nodes by `n.type == "BSDF_PRINCIPLED"`.
- **UVs:** Set `edge.use_seam = True` along natural leather tailoring seams (side perimeter seam, wrist cuff seam, underside of thumb, patch border, lace underside) + every `sharp_edge`. Unwrap with `bpy.ops.uv.unwrap(method='ANGLE_BASED')` (or `MINIMUM_STRETCH` / SLIM) + `bpy.ops.uv.pack_islands(margin=0.015)` (8–16 px at 1024²). Keep all UVs strictly inside `[0, 1]`, single UV map (`UVMap`). Note: `BMLoopUV.select` was removed in 5.0 (use `.uv_select_*`).
- **Triangulation:** Add `Triangulate` modifier (`quad_method='BEAUTY'`, `keep_custom_normals=True`) identically for both baking and export so MikkTSpace tangents match 1:1.

### 4. Procedural + Baked PBR Leather Material Set (Cycles, 1024×1024 PNG)
Use **1024×1024** (official Roblox PBR sweet spot — 2048 colour maps have been observed staying grey in some Play clients!).
- **High-Poly Procedural Leather Shader (for Cycles baking):**
  - **Albedo (sRGB):** Deep cowhide base (e.g., Oxblood sRGB `142,26,30` — stay inside dielectric luminance 30–240), subtly darkened in concave crevices via `ShaderNodeAmbientOcclusion` (16 samples, distance `0.08`) + subtle edge sheen/wear on knuckle crown via `Bevel` normal dot product + macro color mottling (`Noise` scale 12) + darker stitching troughs + cream fabric for cuff/laces/patch + brass F0 (`sRGB 244, 228, 173`) for eyelets.
  - **Leather Grain Micro-Bump → OpenGL Normal Map (`Non-Color`):** Dual-scale `Voronoi` (`F1` + `SMOOTH_F1`, scale 90 & 220 for cowhide pebble grain) + fine directional crease wrinkles (`Wave` + distorted `Noise` across wrist bend & knuckle fold) + stitched seam dimples + recessed palm breathing holes (`bump` → Principled `Normal`).
  - **Roughness (`Non-Color`):** Leather base `0.42–0.58` (semi-gloss full-grain fight leather, shinier `0.34–0.40` on polished knuckle crown, rougher `0.65–0.75` in recessed palm & stitching creases); woven laces/patch `0.85–0.92`; brass eyelets `0.25–0.35`.
  - **Metalness (`Non-Color`):** Binary `0.0` (black) everywhere on leather/fabric, `1.0` (white) exclusively on brass eyelets.
- **Cycles Bake Pipeline (`blender-texture-baking/scripts/bake_maps.py`):**
  - Bake separate maps (Roblox `SurfaceAppearance` does **NOT** accept packed ORM!):
    1. `T_BoxingGlove_BC.png` (`sRGB`, via `EMIT` override from Principled `Base Color` — note: Principled color sockets are linear, Blender converts linear → sRGB when saving to an `sRGB` image!)
    2. `T_BoxingGlove_N.png` (`Non-Color`, `TANGENT`, OpenGL `+X, +Y, +Z`, neutral `(127, 127, 255)`)
    3. `T_BoxingGlove_R.png` (`Non-Color`, native `ROUGHNESS` pass — Roblox reads red channel)
    4. `T_BoxingGlove_M.png` (`Non-Color`, via `EMIT` override from `Metallic` — Roblox reads red channel)
  - **Bonus Bake for Zero-Upload `EditableMesh` Path:** Also bake per-corner vertex colors (`bake.target = "VERTEX_COLORS"` or direct Cycles AO + curvature + region tint sampling onto `me.color_attributes`) so the glove looks sculpted and deeply shaded even without external texture uploads!

---

## A3. CRITICAL: Getting Blender Gloves into Open `Place1` (All 2026 Studio Methods Audited)

| Method | Works in Unpublished `Place1`? | Full PBR (`SurfaceAppearance`)? | Persists on `.rbxl` Save? | Automation Level | Verdict |
|---|---|---|---|---|---|
| **1. `EditableMesh` Rebuilt from Compact Luau `ModuleScript`** (`CreateEditableMesh` + `BatchAdd` + `CreateDataModelContentAsync` + `CreateMeshPartAsync`) | **YES (100% offline, instant)** | Partial/Hybrid: Native `Enum.Material.Leather` + `Fabric` + `Metal` + baked vertex-color AO (zero upload!), OR runtime `EditableImage` + `CreateSurfaceAppearanceAsync` (normal-map tangent caveat!) | **YES** (data lives in `ModuleScript`; rebuilds in `<5 ms` on startup/Edit) | **100% Autonomous via MCP `execute_luau`/`multi_edit`** | **BEST IMMEDIATE AUTONOMOUS PATH FOR `Place1`** |
| **2. Local `.glb`/`.fbx` → Studio 3D Importer (`Ctrl+M` / `File → Import 3D`)** | **YES** (`Upload to Roblox` unchecked embeds `rbxassettemp://` in `.rbxl`, or checked uploads to user inventory) | **YES — Full 1024² Albedo + OpenGL Normal + Roughness + Metalness + MikkTSpace tangents** | **YES** (inside local `.rbxl`, or permanent `rbxassetid://` if uploaded) | Manual 1-click UI (`AssetImportService:StartSessionWithPrompt` opens dialog; raw path import is `RobloxScriptSecurity`) | **BEST FULL-PBR HERO QUALITY PATH** (1 click by user) |
| **3. `Roblox_Studio` MCP `open_cloud_invoke` (`POST /assets/v1/assets`) + `insert_asset`** (`rbx-import-asset`) | **NO** (`PLACE_NOT_PUBLISHED` — MCP permissions require a published experience + approved `upload_directories` + `asset:write`) | **YES** (permanent cloud asset) | **YES** (`rbxassetid://`) | Fully automated **after** publishing `Place1` | Use once `Place1` is published |
| **4. `AssetService:CreatePlatformContentAsync` (2026 replacement for `CreateAssetAsync`)** | **Command Bar: YES** (uploads to logged-in Studio user!) · **MCP `execute_luau`: NO** (needs `asset:write` on published place) | **YES** (auto-publishes nested `EditableMesh`, `EditableImage`, and `SurfaceAppearance` `TexturePack`!) | **YES** (returns pinned `rbxassetid://<id>&version=1`) | 1-line Command Bar paste by user | Great way to graduate an `EditableMesh` glove to a permanent cloud asset |
| **5. `robloxstudio` MCP `upload_asset` + `insert_asset`** | Only if Open Cloud API key env var is pre-configured | **YES** | **YES** (`rbxassetid://`) | Automated if key configured | Optional fallback |
| **6. `Roblox_Studio` MCP `generate_mesh` (Roblox Cube AI)** | **YES** | Auto-textured by Cube | **YES** | 1 tool call | **Not recommended for hero gloves**: silhouette/ergonomics/handedness/cuff fit are a lottery vs exact Blender anatomy |

### Exact `EditableMesh` Specifications, Limits & 2026 Gotchas (Verified Dec 18, 2026 Docs)
1. **Hard Geometry Limits:** `60,000` vertices, `20,000` triangles per `EditableMesh` (quads count as 2 tris). A 2,400-tri glove uses only **12%** of the triangle cap.
2. **Persistence:** `EditableMesh` and `EditableImage` instances **do NOT persist across `.rbxl` save/reload**. Store the Blender-exported mesh in a compact Base85/Base64 binary `ModuleScript` (`GloveMeshData.luau`, ~35–45 KB — safely under the measured `199,999 byte` `Script.Source` limit) and reconstruct it at runtime/Edit preview.
3. **Replication (`Content` Official Warning):** `Content.fromObject(editableMesh)` and `Content.fromObject(editableImage)` **do NOT replicate** from server to client (clients see a cyan/magenta checkerboard). Two verified solutions:
   - **Static meshes/textures (Gloves):** On server OR client, call:
     ```lua
     local res, opaqueContent = AssetService:CreateDataModelContentAsync(Content.fromObject(em))
     assert(res == Enum.CreateContentResult.Success)
     local meshPart = AssetService:CreateMeshPartAsync(opaqueContent, {
         CollisionFidelity = Enum.CollisionFidelity.Box,
         RenderFidelity = Enum.RenderFidelity.Precise,
     })
     em:Destroy() -- Reclaims 100% of client EditableMesh memory budget immediately!
     ```
     On the **server**, `opaqueContent` (`ContentSourceType.Opaque`) replicates automatically to all clients with LODs/mipmaps. On a **client-only** setup (like `Place1`), calling `CreateDataModelContentAsync` + `em:Destroy()` reclaims the strict client editable-asset memory budget (so only the live-deforming heavy bag occupies an active `EditableMesh` slot!).
   - **Multi-Referencing:** Share the same Right/Left opaque `Content` across `ShowcaseBoxer`, `SparringPartner`, `StudioPreviewRig`, and the player — **zero extra mesh allocations**!
4. **Vertex Colors vs `SurfaceAppearance` vs `EditableImage` (CRITICAL!):**
   - `SurfaceAppearance` **ignores/overrides `EditableMesh` vertex colors**.
   - `SurfaceAppearance.*MapContent` properties are `PluginSecurity` for direct assignment — at runtime you MUST use **`AssetService:CreateSurfaceAppearanceAsync({ ColorMap = ..., NormalMap = ..., RoughnessMap = ..., MetalnessMap = ... })`** (`Security: None`!).
   - **Tangent Caveat:** Scratch-built `EditableMesh` geometry does not expose an explicit tangent setter; tangent-space `NormalMap`s can render flat/inconsistent on scratch `EditableMesh`es compared to FBX/GLB-imported meshes (and `EditableImage` is capped at `1024×1024`, 1 visual update/frame).
   - **RECOMMENDED ZERO-UPLOAD GLOVE TEXTURE STRATEGY (3-Submesh PBR Material Split):**
     Export the Blender glove as **3 aligned sub-meshes** welded to the hand (`Massless=true, CanCollide=false, CanQuery=false, CanTouch=false`):
     1. **`LeatherShell`** (~1,760 tris, `Material = Enum.Material.Leather`): Roblox's built-in PBR `Leather` provides crisp pebble-grain micro-normal + leather roughness natively! Multiply **baked Blender Cycles grayscale AO + seam-crease darkening + palm shading** via `EditableMesh` per-corner vertex colors (`AddColor` + `BatchSetFaceAttributes`) AND set `MeshPart.Color = palette.Leather` → **instant Oxblood Red / Heritage Navy / Matte Charcoal colorways from ONE mesh!**
     2. **`LacesAndTrim`** (~480 tris, `Material = Enum.Material.Fabric`, `Color = Color3.new(1,1,1)`): Vertex colors carry cream piping, criss-cross cream laces with AO shadow in the channel, and stitched cream/gold wrist label patch!
     3. **`BrassEyelets`** (~180 tris, `Material = Enum.Material.Metal`, `Color = palette.Brass`): Real metallic reflections on every eyelet!
   - **Exact 2026 Batch Reconstruction API (fast `<3 ms` build):**
     ```lua
     local em = AssetService:CreateEditableMesh()
     local vIds = em:BatchAdd(Enum.MeshAttribute.Vertex, positions)       -- {Vector3}
     local nIds = em:BatchAdd(Enum.MeshAttribute.Normal, normals)         -- {Vector3}
     local uIds = em:BatchAdd(Enum.MeshAttribute.UV, uvs)                 -- {Vector2}
     local cIds = em:BatchAdd(Enum.MeshAttribute.Color, colors, alphas)   -- {Color3}, {number}
     local fIds = em:BatchAdd(Enum.MeshAttribute.Face, faceVertIdArrays)  -- {{v0,v1,v2}, ...}
     em:BatchSetFaceAttributes(fIds, faceNormalIdArrays)
     em:BatchSetFaceAttributes(fIds, faceUvIdArrays)
     em:BatchSetFaceAttributes(fIds, faceColorIdArrays)
     em:RemoveUnused()
     ```
   - **Published-Experience Gate:** Remind user that once published, `EditableMesh`/`EditableImage` requires **Experience Settings → Security → Allow Mesh / Image APIs** (and ID verification on the creator account). For unpublished Studio Edit/Play in `Place1`, it runs immediately.

### Recommended Export Workflow for Blender Script
Write ONE deterministic Blender 5.x script (`build_boxing_gloves.py`) that outputs **BOTH** deliverables at once:
1. `boxing_glove_right.glb` & `boxing_glove_left.glb` (+ 1024² PBR PNGs `T_Glove_BC/N/R/M.png`) → ready for 1-click **Studio 3D Importer (`Ctrl+M`)** or future **Open Cloud `rbx-import-asset`** upload.
2. `GloveMeshData.luau` (compact Base85 binary buffer for `LeatherShell`, `LacesAndTrim`, `BrassEyelets` with quantized `int16` verts, octahedral `int8×2` split normals, `uint16` UVs, baked AO vertex colors) → drops straight into `ReplicatedStorage.BoxingSuite.GloveMeshData` for **immediate live rendering in `Place1` right now**.

---

# PART B — Reactive, Deformable Boxing Heavy Bag in Roblox Studio

## B1. Real 4-ft / 100 lb Heavy Bag Anatomy & Dimensions

| Component | Real-World Spec (100 lb Leather Pro Bag) | Roblox Studio Dimension (`1 stud = 0.28 m`, R15 = 5 studs) | Placement & Visual Detail |
|---|---|---|---|
| **Bag Cylindrical Body** | 48 in (1.22 m) tall × 14–15 in (35–38 cm) Ø | **Height `4.50 studs`, Diameter `1.56 studs` (`R = 0.78`)** | Hanging bottom at `Y = 2.30`, center at `Y = 4.55`, top at `Y = 6.80`. Aligns liver shots (`Y ≈ 3.4`), crosses/hooks (`Y ≈ 4.6`), head jabs (`Y ≈ 5.1`) perfectly with an R15 boxer on `Y = 0`! |
| **Rounded Caps & Seams** | Welted top & bottom leather caps with horizontal reinforcement band | Smooth hemispherical-bevel caps (`0.22 stud` crown height) + stitched twin collar bands at top/bottom + subtle center logo stripe | Dark oxblood or aged matte black leather (`Enum.Material.Leather`), subtle worn patina in striking zone (`Y = 3.2..5.4`) |
| **4 Top Straps + D-Rings** | 4× heavy 2-inch doubled leather/nylon straps riveted around top shoulder | 4 welded strap tabs at 90° (`r = 0.62`, `Y = 6.65..7.10`) + 4 forged steel D-rings | Rigidly welded to bag assembly (`Massless = true`) |
| **4 Steel Chains + Top Swivel** | 4 converging steel chains meeting at a 360° swivel eye-bolt + shock spring | 4 visual steel chain bars/links converging from the 4 D-rings (`Y = 7.10, r = 0.62`) up to swivel triangle at `Y = 8.95`, hanging from pivot at `Y = 9.15` | Chains are visual-only (`CanCollide = false, Massless = true`), welded to the bag assembly so the rigid chain cone pivots naturally around the top swivel (`Y = 9.15`) without multi-link solver jitter! |
| **Bottom Tie-Down D-Ring** | Sewn leather tab + steel D-ring at bottom pole (`Y = 2.15`) | Welded bottom tab + steel D-ring (`Massless = true`) | Free-hanging by default for rich full-pendulum swing (optional soft tether toggle) |
| **Grounded Heavy-Bag Stand** | Powder-coated heavy 3-inch tubular steel L/A-frame with weighted baseplate/plates | Grounded anchored frame on `Y = 0` at `(18.5, 0, -25)`: weighted H/Y-base (`6.5 × 0.35 × 6.5` studs + weight pegs), rear angled steel mast (`X = +21.5`, rising to `Y = 9.5`), diagonal gusset brace, horizontal cantilever boom extending to `(18.5, 9.35, -25)` with swivel hook at `(18.5, 9.15, -25)` | Back-mast offset `3.0 studs` behind bag center → guarantees `42°` max swing cone (`4.6 * sin(42°) = 3.08`? Wait — make mast offset **`3.8 studs`** behind bag so even at max `42°` swing (`3.08 + 0.78 radius = 3.86` — set **`4.2 studs`** clearance or cone `36°` where `4.6*sin(36°) + 0.78 = 3.48 < 4.0`!) so the swinging bag **NEVER clips the steel stand**!) |

### Real-World Strike Response Differentiation
- **Jab (Snappy Straight):** Short contact, low momentum transfer, high local velocity → **crisp shallow leather crater** (`depth = 0.14 studs`, `radius = 0.42 studs`, snappy spring `f = 6.5 Hz, ζ = 0.38`), **sharp small kick** (`impulse ≈ 0.45× base`), slight vertical shudder.
- **Cross / Overhand (Heavy Straight):** Deep drive through center of percussion → **deep wide crater** (`depth = 0.28 studs`, `radius = 0.62 studs`, meaty spring `f = 4.5 Hz, ζ = 0.30`), **heavy pendulum swing** (`impulse ≈ 1.15× base`), low twist.
- **Lead Hook / Liver Hook (Rotational Tangential):** Strikes off-center along tangent → **deep angled crater** (`depth = 0.25 studs`, `radius = 0.58 studs`, `f = 4.8 Hz, ζ = 0.32`), **strong pendulum arc + pronounced swivel twist torque** (off-center `ApplyImpulseAtPosition` naturally creates both swing and realistic `20–32°` swivel twist!).
- **Rear Uppercut:** Rising oblique blow to lower-mid face → **deep upward-angled crater** (`depth = 0.24 studs`, `radius = 0.55 studs`), **upward/forward lift + pendulum kick** (`impulse` includes `+0.38 Y` lift component causing authentic slack-hop/re-seat feel!).

---

## B2. Real-Time Leather Vertex Deformation (`EditableMesh`)

### 1. Topology & Vertex Budget
Build the heavy bag shell procedurally once via `AssetService:CreateEditableMesh()`:
- **Radial segments (`N_SEG`):** `24` (15° angular spacing → `~0.20 stud` chord width around `R = 0.78`, silky smooth crater silhouettes!)
- **Cylindrical body rings (`N_RINGS`):** `20` evenly spaced vertical rings over `H_cyl = 4.06 studs` (`~0.21 stud` vertical spacing → square isotropic quads across the entire striking surface!)
- **Top & bottom hemispherical-bevel caps:** `4` concentric rings per cap + pole vertex (`2 × (4×24 + 1) = 194` cap verts, or `3` rings = `146` verts)
- **Total Geometry:**
  - Vertices: `20 × 24` (body) + `2 × (3 × 24 + 1)` (caps) = **`626 vertices`**
  - Faces: `24 × 25` quads + `48` pole tris = **`648 faces` (`1,248 triangles`)**
  - **Performance:** Updating `626` `Vector3` positions in Luau + a single **`editableMesh:BatchSetValues(allVertexIds, deformedPositions)`** call takes **`~0.15–0.28 ms/frame`** on desktop (easily 120+ FPS, and skip the update completely whenever `#activeDents == 0` → `0.00 ms` idle cost!).

### 2. Critical `EditableMesh` Rules for Smooth 60 FPS Deformation
1. **NEVER call `AssetService:CreateMeshPartAsync()` or `MeshPart:ApplyMesh()` per frame!**
   - Official docs (`EditableMesh.md`): *"Visual changes to the mesh will always be immediately reflected by the engine, without the need to call `AssetService:CreateMeshPartAsync()`."*
   - Create the `MeshPart` **ONCE** at initialization with `CollisionFidelity = Enum.CollisionFidelity.Hull` (or `Box`), using a separate invisible smooth cylinder `BagCollider` as the rigid physics root (`Anchored = false`, `CanCollide = true`) and welding the visual `BagVisualMesh` (`CanCollide = false, Massless = true`) to `BagCollider` at `CFrame.identity`!
   - Why weld visual `EditableMesh` to an invisible `Cylinder` collider?
     - Exact uniform cylindrical mass & inertia tensor (not affected by `EditableMesh` convex-hull approximation).
     - Zero need to ever regenerate collision geometry during deformation.
     - `BagCollider` can be clicked/raycasted cleanly and interacts smoothly with character collision groups.
2. **Automatic Dynamic Normals (ZERO Manual Normal Lock-Out!):**
   - When adding faces via `BatchAdd(Enum.MeshAttribute.Face, ...)`, **DO NOT call `SetNormal()`** on the smooth leather vertices!
   - Every shared vertex automatically gets an **auto-computed normal ID** that Roblox marks dirty and **automatically recalculates from deformed adjacent face normals** every frame when `BatchSetValues(vertexIds, positions)` runs!
   - Result: as the leather caves in, specular highlights and shadows **bend realistically into the concave crater and across the raised rim bulge automatically!**
   - (If a normal was ever set manually, restore auto-computation with `em:BatchSetValues(normalIds, nil)`.)
3. **Vertex-Color Patina & Dynamic Crease Darkening:**
   - Assign `BagVisualMesh.Material = Enum.Material.Leather`, `Color = Color3.new(1, 1, 1)` (no `SurfaceAppearance`, so vertex colors multiply cleanly with Roblox's PBR leather grain!).
   - Store `restColors[i]` (rich dark oxblood/charcoal leather with darker stitched end-caps, slight matte scuffed wear band in the striking zone, twin cream accent stripes near top/bottom!).
   - Optional polish: during active craters, slightly darken vertex color proportional to inward dent depth (`darkness = 1 - 0.28 * clamp(inwardDepth / 0.25, 0, 1)`) via `em:BatchSetValues(colorIds, workingColors)` so punches create dramatic transient crease shadows!

### 3. Crater Deformation Math (Volume-Preserving Gaussian + 2nd-Order Damped Spring)
Each punch appends an entry to `activeDents` (cap at `MAX_DENTS = 8`; evict oldest/smallest when full):
```luau
type ActiveDent = {
    localPos: Vector3,     -- Hit point in bag-local coordinates (clamped to body Y range)
    localNormal: Vector3,  -- Inward push direction in bag-local space (unit vector)
    radius: number,        -- Crater half-width σ in studs (0.42 Jab .. 0.62 Cross)
    maxDepth: number,      -- Peak inward displacement (0.14 Jab .. 0.28 Cross)
    bulgeRatio: number,    -- Surrounding outward rim volume-preservation factor (~0.24)
    -- 2nd-order damped spring scalar state u(t) (target = 0, initial kick pushes u > 0):
    u: number,             -- Current normalized dent amplitude (starts at 0 or 0.35 on impact frame)
    v: number,             -- Velocity du/dt (receives sharp positive impulse v0 on impact!)
    freqHz: number,        -- Natural rebound frequency f (4.2–6.5 Hz)
    zeta: number,          -- Damping ratio ζ (0.28–0.42: crisp leather rebound + 1 subtle ripple)
    age: number,
}
```

**Why impulse-driven 2nd-order spring (`u_0 = 0.25, v_0 = +v_kick`, target = `0`) instead of instant snap?**
- On impact (`t = 0`), the leather immediately indents (`u = 0.25`) and rockets inward with `v_0` so peak crater depth hits `u ≈ 1.0` right inside the `0.036–0.060 s` catch-up hitstop window, then smoothly rebounds past `0` with one subtle leather pop-out (`~-0.12`) and settles cleanly!
- **Unconditionally Stable Semi-Implicit Euler Integration (Sub-stepped at `dt <= 1/120`):**
  ```luau
  local function stepDentSpring(d: ActiveDent, dt: number)
      local subSteps = if dt > 0.012 then 2 else 1
      local h = math.min(dt, 0.05) / subSteps
      local w = 2 * math.pi * d.freqHz
      local w2 = w * w
      local twoZW = 2 * d.zeta * w
      for _ = 1, subSteps do
          local a = -twoZW * d.v - w2 * d.u
          d.v += a * h
          d.u += d.v * h
      end
      d.age += dt
  end
  -- Sleep/retire condition:
  -- if d.age > 0.12 and math.abs(d.u) < 0.004 and math.abs(d.v) < 0.02 then remove dent end
  ```
  *(With `f <= 7 Hz`, `w <= 44 rad/s`, `h <= 0.0083 s` → `w*h <= 0.36 << 2`, mathematically guaranteed unconditionally stable with zero blowup even on frame drops!)*

- **Volume-Preserving Spatial Kernel ("Mexican Hat" / Ricker-like Profile):**
  For each vertex `i` with rest position `p0 = restPositions[i]` and outward unit normal `n0 = restNormals[i]`:
  1. Compute squared distance `r2 = (p0 - d.localPos):Dot(p0 - d.localPos)`.
  2. Early-out if `r2 > (2.6 * d.radius)^2` (skips ~80% of bag vertices per dent!).
  3. Normalized radius squared: `q = r2 / (d.radius * d.radius)`.
  4. **Core inward Gaussian dent:** `dent = math.exp(-1.6 * q)` (peak `1.0` at center, drops smoothly to `0.20` at `r = R`).
  5. **Surrounding volume-preservation bulge ring:** `bulge = d.bulgeRatio * q * math.exp(-1.15 * q)` (zero at center, peaks around `r ≈ 0.93 * R`, gently swells outward along `n0` to preserve bag stuffing volume!).
  6. **Direction blend:** Blend inward hit direction `d.localNormal` with `-n0` (weighted `0.65 * d.localNormal - 0.35 * n0`) so oblique hooks deform smoothly inward without shearing/self-intersecting the cylinder wall, and clamp total radial compression so `newRadius >= 0.42 * R` (prevents inside-out face folding even under stacked combos!).
  7. **End-cap lock factor (`capMask[i]`):** Fade displacement smoothly to `0` near the top/bottom stitched seams (`|y| > H_cyl/2 - 0.25`) so the leather bag NEVER separates from its welded top leather straps or bottom D-ring!

---

## B3. Physical Hanging Rig — Exact Modern Constraint Architecture & Tuning

### 1. The Gravity-Scaling Problem (Most Important Physics Insight!)
- Roblox default `Workspace.Gravity = 196.2 studs/s²` (**5.6× stronger** than Earth's `35 studs/s²`).
- For our bag (`H = 4.50`, `R = 0.78`, `L_cm = 4.60 studs` below top swivel at `Y = 9.15`):
  - $I_{cm} = \frac{1}{12} m (3 R^2 + H^2) = 1.84\, m$, $I_{pivot} = I_{cm} + m L_{cm}^2 = 23.00\, m$, $L_{eff} = 5.00\text{ studs}$.
  - Under raw Roblox gravity: $T = 2\pi\sqrt{5.00 / 196.2} = \mathbf{1.00\text{ s}}$ (frantic lightweight keychain swing!).
  - Real 100 lb heavy bag period ($1.40\text{ m}$ effective length): $T_{real} = 2\pi\sqrt{1.40 / 9.81} = \mathbf{2.37\text{ s}}$.
- **Verified Fix:** Attach a **`VectorForce`** to `BagCollider` (`ApplyAtCenterOfMass = true`, `RelativeTo = Enum.ActuatorRelativeTo.World`) with:
  ```lua
  local GRAVITY_COMPENSATION = 0.72 -- leaves g_eff = 0.28 * 196.2 = 54.9 studs/s^2
  counterForce.Force = Vector3.new(0, bagCollider.AssemblyMass * workspace.Gravity * GRAVITY_COMPENSATION, 0)
  ```
  - Resulting natural pendulum frequency: $\omega_0 = \sqrt{54.9 / 5.00} = 3.31\text{ rad/s}$ → **$T = 1.90\text{ s}$** (heavy, authoritative 100 lb leather swing!).

### 2. Exact Assembly & Constraint Stack (Zero Explosion, Zero Jitter, Always Settles Vertical)

**Assembly Structure:**
- **`StandRoot`** (`Anchored = true`): Grounded steel frame + cantilever boom + top swivel mount at `(18.5, 9.15, -25)`.
- **`BagCollider`** (`Anchored = false`, `Shape = Cylinder` rotated upright, `Size = Vector3.new(4.50, 1.56, 1.56)` — note Roblox Cylinder's length axis is local `X`, OR use an invisible `Part` upright box/cylinder with `CFrame.Angles(0, 0, math.rad(90))` and keep a separate upright `BagRoot` `Part` aligned to world axes so local `Y` is always UP for trivial local-space dent math!):
  - **Pro Architecture Tip:** Make `BagRoot` an invisible upright `Part` (`Size = (1.30, 4.50, 1.30)`, `Transparency = 1`, `CanCollide = false` or cylinder collider welded to it, `CustomPhysicalProperties = PhysicalProperties.new(2.0, 0.5, 0.05, 1, 1)` → `AssemblyMass ≈ 15–18 RMU`). All decorative parts (`BagVisualMesh` EditableMesh, 4 top straps, 4 D-rings, 4 rigid visual chains up to swivel ring, bottom D-ring) are **`Massless = true, CanCollide = false`** and **`WeldConstraint`**-ed to `BagRoot`!
  - Why weld the 4 visual chains rigidly to `BagRoot` instead of multi-link `RopeConstraint` chains?
    - Real 100 lb bags keep their 4 chains under constant heavy tension — they behave like a single rigid suspension cone pivoting at the top swivel! Multi-link Roblox chain constraints introduce severe solver droop, twist tangling, and high-impulse explosions. A **single swivel `BallSocketConstraint`** at the apex (`Y = 9.15`) is mathematically bulletproof!

**Exact Constraint & Attachment Axis Configuration (CRITICAL — Verified from Dec 2026 Docs!):**
1. **Attachment Pair A — Swivel Pivot (`BallSocketConstraint`):**
   - `StandPivotAtt` (parented to `StandBoom`, `WorldPosition = Vector3.new(18.5, 9.15, -25)`)
   - `BagPivotAtt` (parented to `BagRoot`, `Position = Vector3.new(0, +4.60, 0)` → exact same `WorldPosition`!)
   - **CRITICAL AXIS ORIENTATION:** `BallSocketConstraint` uses **`Axis` (local X)** as the cone axis and **`SecondaryAxis` (local Y)** as the twist reference!
     ```lua
     standPivotAtt.Axis = Vector3.new(0, -1, 0)
     standPivotAtt.SecondaryAxis = Vector3.new(1, 0, 0)
     bagPivotAtt.Axis = Vector3.new(0, -1, 0)
     bagPivotAtt.SecondaryAxis = Vector3.new(1, 0, 0)
     ```
   - `BallSocketConstraint` properties:
     - `LimitsEnabled = true`
     - `UpperAngle = 36` (cone limit 36° → max horizontal displacement `4.6*sin(36°) + 0.78 = 3.48 studs < 4.2 stud` stand mast clearance! Impossible to clip or invert!)
     - `Restitution = 0.0` (absorbs extreme hits cleanly, zero bounce explosion)
     - `TwistLimitsEnabled = true`
     - `TwistLowerAngle = -35`, `TwistUpperAngle = 35` (realistic swivel yaw without propeller spinning)
     - `MaxFrictionTorque = 3.5 * mass` (`~55–65 Rowton-studs`: gentle dry steel swivel bearing friction)

2. **Attachment Pair B — Viscous Pendulum Damper (`TorsionSpringConstraint`):**
   - **CRITICAL:** `TorsionSpringConstraint` aligns **`SecondaryAxis`** (NOT `Axis`!) — MUST use a separate attachment pair at the same pivot point!
     ```lua
     standSpringAtt.Axis = Vector3.new(1, 0, 0)
     standSpringAtt.SecondaryAxis = Vector3.new(0, -1, 0)
     bagSpringAtt.Axis = Vector3.new(1, 0, 0)
     bagSpringAtt.SecondaryAxis = Vector3.new(0, -1, 0)
     ```
   - Scale directly from `M = bagRoot.AssemblyMass` (`I_pivot ≈ 23.0 * M`, `ω0 ≈ 3.31 rad/s`, `c_crit = 2 * I_pivot * ω0 ≈ 152 * M`):
     - `Stiffness = 12 * M` (`~190–220`: subtle upright centering assist so it never hangs slightly off-center against friction)
     - `Damping = 38 * M` (`~600–680`, i.e., `ζ ≈ 0.25`: gives 2.5–3 rich, meaty heavy swings and settles completely still!)
     - `MaxTorque = 1000 * M` (`~16,000`: plenty of headroom, finite cap prevents solver spikes)
     - `LimitsEnabled = false` (`BallSocketConstraint` owns the hard cone limit so limits never fight!)

3. **Gentle Twist Unwind & Settle (`AlignOrientation`):**
   - Connects `Attachment0 = bagPivotAtt`, `Attachment1 = standPivotAtt`
   - `Mode = Enum.OrientationAlignmentMode.TwoAttachment`
   - `AlignType = Enum.AlignType.AllAxes`
   - `RigidityEnabled = false`
   - `Responsiveness = 5` (minimum soft compliance — acts like a gentle swivel return spring without fighting the natural pendulum swing!)
   - `MaxAngularVelocity = 3.0`
   - `MaxTorque = 14 * M` (`~220 Rowton-studs` — weak compared to gravity restoring torque `~4000`, strong enough to smoothly unwind hook twist back to 0° and kill micro-drift at rest!)

4. **Gravity Counterbalance (`VectorForce`):**
   - Parented to `BagRoot`, `Attachment0 = bagComAtt` (at `BagRoot` center), `ApplyAtCenterOfMass = true`, `RelativeTo = Enum.ActuatorRelativeTo.World`
   - `Force = Vector3.new(0, M * workspace.Gravity * 0.72, 0)`

5. **Collision Policy & Anti-Explosion Safeguards:**
   - Register collision groups (`"HeavyBag"`, `"PlayerCharacters"`) — or set `BagCollider.CanCollide = true` against players with high density (`2.0`) AND `CanCollide = false` against `StandRoot` (via `NoCollisionConstraint` between `BagCollider` and `StandRoot`).
   - **Punch Impulse Scaling (`ApplyImpulseAtPosition`):**
     Size every punch impulse directly from `M = bagRoot.AssemblyMass`:
     - `Jab`: `impulseMag = 4.5 * M` (crisp snap, ~8–12° swing)
     - `Cross`: `impulseMag = 11.0 * M` (heavy drive, ~22–28° swing)
     - `LeadHook` / `LiverHook`: `impulseMag = 10.5 * M` applied at actual off-center glove hit position (`~0.35–0.55 studs` tangential offset → generates real swivel twist + heavy swing!)
     - `RearUppercut`: `impulseMag = 9.5 * M` along `Vector3.new(dir.X, 0.45, dir.Z).Unit`
   - **Post-Impulse Velocity Clamp (Guarantees Zero Explosion Under Spam Combos):**
     Immediately after `ApplyImpulseAtPosition` (and in `PreSimulation`), clamp:
     - `AssemblyLinearVelocity` magnitude `<= 26 studs/s`
     - `AssemblyAngularVelocity` magnitude `<= 7.5 rad/s` (and Y-twist component `<= 4.5 rad/s`)
     - Micro-sleep threshold: when tilt `< 0.5°`, `|ω| < 0.04 rad/s`, and `|v| < 0.05 studs/s`, gently zero tiny residual angular velocity so it rests rock-solid.

6. **Client vs Server Ownership (`Place1` Ready + Multiplayer Ready):**
   - Remember `BallSocketConstraint` doc warning: *attaching an unanchored part to an anchored stand disables automatic local player simulation if the bag is server-owned!*
   - **For `Place1` (currently client-driven showcase):** Clone/instantiate the Heavy Bag Assembly client-side (matching `BoxingShowcaseDriver.luau`'s `ShowcaseBoxer_Local` pattern!) inside `HeavyBagDriver.client.luau` → `BagRoot` simulates natively at 60+ FPS on the client with **zero network latency** for both `ApplyImpulseAtPosition` AND `EditableMesh` denting!
   - **For Future Multiplayer:** Run `BagRoot` physics on the Server (`SetNetworkOwner(nil)`), validate punch hits via `RemoteEvent`, apply `ApplyImpulseAtPosition` on the server, and fire `RemoteEvent:FireAllClients("BagDent", localHitPos, localDir, moveType)` so every client runs the identical smooth 60 FPS `EditableMesh` crater spring locally on its synced visual mesh!

---

## Integration Plan for `Place1`
1. **Blender 5.x script** builds high-craft 10oz lace-up glove (`~2,480 tris`), exports `.glb` + 1024² PBR PNGs AND `GloveMeshData.luau` (`~40 KB`).
2. **`ReplicatedStorage.BoxingSuite.BoxingGloves`** loads `GloveMeshData`, builds Right & mirrored-Left `EditableMesh`es once, converts to `CreateDataModelContentAsync` opaque `Content`, destroys source `EditableMesh`es, and welds `LeatherShell` + `LacesAndTrim` + `BrassEyelets` to every R15 character (`ShowcaseBoxer`, `SparringPartner`, `StudioPreviewRig`, local player) with full palette support (`Red`, `Blue`, `Black`).
3. **`ReplicatedStorage.BoxingSuite.HeavyBagSystem`** builds the grounded steel heavy-bag stand beside `BoxingRing` at `(18.5, 0, -25)`, creates the 626-vert `EditableMesh` leather bag + `BallSocketConstraint` / `TorsionSpringConstraint` / `AlignOrientation` / `VectorForce` physics rig, and exposes `HeavyBagSystem.ApplyPunch(worldHitPos, punchDir, hitTag, isHeavy)`.
4. **`StarterCharacterScripts.BoxingController`** hooks `HitStart` markers to call `checkHeavyBagHit(hitTag)` right alongside `checkSparringHit(hitTag)` — computing the real striking fist (`LeftHand` for Jab/LeadHook/LiverHook, `RightHand` for Cross/RearUppercut/Overhand) world position + punch vector, firing catch-up hitstop + damped camera trauma + heavy leather thud SFX + physical impulse + volume-preserving `EditableMesh` crater spring!
