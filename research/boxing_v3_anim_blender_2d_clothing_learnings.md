# Boxing Suite V3 — Verified R15 Combat Animation, Blender→Roblox Gloves & 2D Classic Clothing Learnings

> Date: 2026-12-26 | Verified live in Roblox Studio (Edit + Play Solo API contracts) and Blender 4.5.4 LTS.

---

## 1. Critical Dec 2026 Roblox Studio API Gotchas (Verified Live)

### A. `AssetService:CreateDataModelContentAsync(content)` Returns a **2-Tuple**
- **Bug pattern:** Writing `local ok, opaque = pcall(function() return AssetService:CreateDataModelContentAsync(content) end)` captures `Enum.CreateContentResult.Success` (`EnumItem`) in `opaque`, causing `Decal.TextureContent = opaque` to throw `Content expected, got EnumItem` and `CreateMeshPartAsync(opaque)` to fail silently inside `pcall`.
- **Verified fix:**
  ```lua
  local ok, status, opaque = pcall(function()
      return AssetService:CreateDataModelContentAsync(Content.fromObject(editable))
  end)
  if ok and status == Enum.CreateContentResult.Success and typeof(opaque) == "Content" then
      editable:Destroy()
      return opaque
  end
  ```
- **Why this matters:** Converting `EditableMesh` / `EditableImage` to opaque `DataModelContent` frees the per-session live Editable memory budget immediately while allowing `AssetService:CreateMeshPartAsync` and `Decal.TextureContent` to render crisply in unsaved Studio places with zero upload latency.

### B. `EditableMesh` -> `CreateMeshPartAsync` Pivot Auto-Centering
- `AssetService:CreateMeshPartAsync` recenters the resulting `MeshPart`'s local origin at the bounding-box center `(minV + maxV) * 0.5` of its vertices, NOT at `(0, 0, 0)`.
- **Verified fix:** Before baking/destroying the `EditableMesh`, iterate `em:GetVertices()` / `em:GetPosition(vid)` to compute `center = (minV + maxV) * 0.5`, and weld the created `MeshPart` at `CFrame.new(center * scale)`. Multi-part assets (leather shell + piped trim/laces + brass eyelets) then lock together at **0.000 studs** drift on both mirrored sides.
- **Left/Right mirroring:** Negate `X` on vertices (`rv.X * side`) AND flip triangle winding (`AddTriangle(v0, v2, v1)`) plus face-color order (`{ c0, c2, c1 }`) when `side < 0` so outward face normals never invert.
- **Outward CCW ring winding & R15 square-forearm clearance:** When sweeping horizontal superellipse rings in `(cos θ, sin θ)` around `+Y` (CW from `+Y`), connect `(r0[j], r1[jn], r0[jn])` and `(r0[j], r1[j], r1[jn])` so `(v1-v0) × (v2-v0)` points **outward** (reversed winding makes the entire glove leather shell invisible from outside via backface culling!). For R15 blocky `1.0 × 1.0` `LowerArm` wrists whose corners sit at `(±0.50, ±0.50)`, a cuff superellipse of `rx = rz = 0.60, p = 6.5` gives `0.60 * cos(45°)^(2/6.5) = 0.539 > 0.50` — 100% zero forearm corner poke-through!

### C. Live 2D Clothing in Unsaved Places (`ShirtTemplateContent` vs `Decal.TextureContent`)
- `Shirt.ShirtTemplateContent` and `Pants.PantsTemplateContent` reject `EditableImage` / opaque DataModel `Content` objects (they require uploaded `rbxassetid://` URIs via Creator Hub or `AssetService:CreatePlatformContentAsync`).
- **Dual-mode architecture:** Support `PUBLISHED_IDS` for native `Shirt`/`Pants` in published experiences, and automatically fall back to `EditableImage` -> `CreateDataModelContentAsync` -> per-face `Decal.TextureContent` (`ZIndex = 1` trunks/boots, `ZIndex = 2` sports bra or muscular torso glaze) so every avatar renders live in unsaved Studio testing.

### D. `Animator:LoadAnimation` Local Hash Timing & `HipHeight` Translation Scaling
- `KeyframeSequenceProvider:RegisterKeyframeSequence(ks)` (and `AnimationClipProvider:RegisterAnimationClip(ks)`) returns a session hash ID whose `AnimationTrack.Length` populates after a brief async tick (~0.05s); wait before checking `Length > 0`.
- Roblox's `Animator` scales `Pose.CFrame.Position` on `LowerTorso` by `Humanoid.HipHeight / 2.0` (e.g., `1.0962` on standard R15 `HipHeight = 2.1924`). Author `LowerTorso` translations divided by `HipHeight / 2.0`, and pair with a runtime `Root.C0` delta for universal bundle support.

---

## 2. AAA R15 Boxing Animation Craft (37-Clip V3 Architecture)

### Key Fixes from V1/V2 -> V3
1. **Readable Weighty Impact Timing (No More "Too Fast / Blur"):**
   - Slowed strikes into readable combat arcs (`Jab 0.45s`, `Cross 0.55s`, `LeadHook 0.60s`, `LiverHook 0.58s`, `RearUppercut 0.65s`, `OverhandRight 0.72s`) with **4–6 frame apex extension plateaus** (holds at peak reach so the eye registers the punch cleanly before retraction) and eased anticipation/snap/follow-through curves via Shoemake Cubic $S^3$ Bezier reconstruction at 60 FPS.
   - Upgraded motion-capture source clips (OSU ACCAD `Male2_E3_CrossLeft`, `Male2_E8_UppercutRight`, plus real ACCAD locomotion/combatives & CMU `90_16` boxing sequences).
2. **Full 8-Clip Boxing Locomotion Suite (Permanent Default Suppression):**
   - `BoxingWalkFwd`, `BoxingWalkBack`, `BoxingWalkLeft`, `BoxingWalkRight`, `BoxingRun`, `BoxingJump`, `BoxingFall`, `BoxingLand`.
   - Suppresses Roblox's default `Animate` tracks completely while keeping the boxer's high guard and footwork stance intact across directional movement and jumps.
3. **Movement-Compatible Matched-Pair Strikes (`*_Upper`):**
   - Every core strike ships as both a full-body planted version (`15/15` joints) and an upper-body moving version (`Jab_Upper`, `Cross_Upper`, `LeadHook_Upper`, `RearUppercut_Upper`, `LiverHook_Upper`, `OverhandRight_Upper` with `8/15` active joints — `LowerTorso` + legs `Weight = 0`).
   - **65% Hip-to-Thorax Torque Compensation:** When lower-body hip rotation is masked out for walking, transfer 65% of the missing hip yaw into `UpperTorso` so moving punches still snap with shoulder drive instead of looking like stiff arm pokes.
   - Zero-pop mid-swing hot-swap between full-body and `*_Upper` tracks when the player starts/stops moving mid-punch (`TimePosition` sync).
4. **7 Dedicated Receiving-Side (Victim) Animations:**
   - `Recv_JabHead` (`0.38s`), `Recv_CrossHeavy` (`0.60s`), `Recv_HookLeft` (`0.58s`), `Recv_Uppercut` (`0.68s`), `Recv_LiverShot` (`1.10s`, delayed fold to knees), `Recv_GuardBlock` (`0.26s`, `8/15` upper-body absorb), `Recv_GuardBreak` (`0.88s`, arms blown wide).
   - Biomechanical lead-lag order: Head snaps first (1–3 frames) -> UpperTorso follows (3–6 frames) -> LowerTorso/hips shift weight (5–9 frames) -> trailing arms & counter-step recovery.
5. **Exact Closed-Form Floor-Flush Supine KO (Zero Mid-Air Floating):**
   - Standard R15 standing `floorRelToHrp = -(HipHeight + HRP.Size.Y * 0.5) = -3.1924`.
   - To lie supine flush on the canvas without hovering or clipping:
     $$t_{y,\text{eff}} = -\left(H_{\text{hip}} + \frac{H_{\text{HRP}}}{2} + C_{0,y} - \frac{D_{\text{torso}}}{2}\right)$$
   - Keep spine flat with `WAIST_COMP = +2.7°` (note sign: `-2.7°` arches the lower back +0.137 studs off the mat!), and pair `KnockdownKO` (`1.24s`) into `KnockdownDowned` (`1.60s` breathing loop) plus runtime `Root.C0` `HipHeight` calibration so custom avatar bundles land flush too.

---

## 3. Blender 4.5.4 LTS Sculpted Pro 10oz Boxing Gloves Pipeline

- **Silhouette & Proportions (Cleto Reyes 10oz Profile):**
  - Cosine-clustered hemispherical knuckle crown (`y = -0.822`), contoured palm grip pocket + horizontal grip bar, tucked 16-ring Catmull-Rom regulation thumb + thumb-lock strap, sleek rounded-square superellipse cuff (`p = 5.4`) that wraps cleanly over R15 `LowerArm` with zero poke-through, rolled cuff piping, criss-cross cream laces, 8 beveled brass eyelets, and embedded woven dorsal brand patch (`x_lift = -0.012`).
- **Blender 4.5 LTS Compatibility Notes:**
  - Always set `mat.use_nodes = True` before accessing `mat.node_tree.nodes`, and use `'BLENDER_EEVEE_NEXT'` for fast multi-angle QA renders.
- **Roblox QA Gate (`qa_check.py --profile roblox`):**
  - `2,463 verts`, `4,880 tris` across 3 material groups (`Glove_LeatherShell`, `Glove_LacesAndTrim`, `Glove_BrassEyelets`), `0 ngons`, `0 non-manifold edges`, `0 z-fighting`, `0 floating islands`.
- **Vertex-Color AO Baking:**
  - Bake crevice AO (palm fold, wrist crease, lace gutter, cuff seam) directly into EditableMesh vertex colors (`0.58..1.0`) so Roblox's native `Leather` / `Fabric` / `Metal` PBR materials hold deep studio-sculpted definition under any lighting.

---

## 4. Hand-Drawn 2D Roblox Classic Clothing (`585 × 559` RGBA)

### Official Template Geometry & Mirror Formula
- Canvas size: **`585 × 559`** RGBA PNG with 1px gutter bleed + 2px RGB alpha dilation (eliminates dark bilinear halo fringes on semi-transparent borders).
- **Critical `Torso UP <-> Torso B` Seam Formula:**
  $$\text{back\_x} = 785 - \text{up\_x}$$
  Required for seamless shoulder straps on the Female Y-Racerback Sports Bra across `Torso UP` (`x = 231..358`) and `Torso B` (`x = 427..554`).
- **R15 Vertical Splits:** `UpperTorso` covers the top ~75% of the torso height (`48/64` rows) and `LowerTorso` covers the bottom ~25% (`16/64` rows); align waistband piping across the exact `y = 43..47` (`UpperTorso`) -> `y = 0..7` (`LowerTorso`) seam.

### Universal Skin-Tone-Adaptive Warm Glaze (Zero Gray Mud)
- **Never paint muscle shading with desaturated gray/black** — gray turns dark skin tones ashy/muddy and pale skin tones bruised.
- **Verified warm glaze palette (alpha-composited directly over any avatar skin color from Pale to Espresso):**
  - Soft anatomy shadow: `RGB(36, 9, 7)` (warm terracotta-umber)
  - Deep crevice/under-pec/linea alba AO: `RGB(22, 5, 4)`
  - Warm specular highlight: `RGB(255, 242, 224)`
- Tested cleanly across Pale, Tan, Dark, and Espresso skin swatches with strong pectoral/clavicle/serratus/staggered-6-pack readability and zero gray muddiness.

### 4-Tier Female vs Male R15 Avatar Detector
1. Explicit player/character attribute override (`BoxerAttireOverride` / `BoxerAttire`, toggleable live with `M` key).
2. `HumanoidDescription.Torso` & limb ID lookup tables (Woman 3.0 `86499666`, ROBLOX Girl `48474356`, NeoClassic Female `13253939876`, City Life Woman `2492674027`, etc.).
3. Cached `MarketplaceService:GetProductInfo(desc.Torso)` keyword pattern classification.
4. Offline Studio mesh/proportion fallback (`UpperTorso.MeshId` / `Size.X / Size.Y < 1.05` and `Size.X < 1.72`).

---

## 5. Key Resources & References Used
- **Motion Capture Sources:** OSU ACCAD Male2 Combatives & Locomotion (CC-BY-3.0), CMU Graphics Lab Motion Capture Database `90_16` Boxing (Public Domain).
- **Animation Math:** Shoemake Cubic $S^3$ Quaternion Bezier interpolation, smallest-3 32-bit quaternion packing, Hermite root translation curves.
- **Roblox Official Specs:** Classic Clothing `585 × 559` UV template specification, `AssetService` EditableMesh / EditableImage + `CreateDataModelContentAsync` API, R15 `Humanoid.HipHeight` & `Motor6D.Transform` solver.
- **Clothing Craft:** Informed by existing repo 2D painterly engines (`people_brush.py`, `toy_clothes.py`, `looks_paint.py`) extended with warm anatomical glaze, satin fold sheen curves, V-slit boxing trunk cutouts, and Y-racerback strap continuity.
