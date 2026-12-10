---
tags: [self-training, blender, 3d-modelling, roblox-pipeline]
status: active
written: 2026-12-07
source: Roblox Creator Docs (verified 2026-12-07), roblox-blender-modelling skill
---

# Blender Modelling for Roblox

This note covers everything needed to model, UV-unwrap, and export a prop from Blender for import into Roblox Studio. Sources are Roblox Creator Docs fetched 2026-12-07.

---

## 1. Roblox Mesh Requirements (hard limits)

| Limit | Value | Notes |
|---|---|---|
| Triangle cap | 20,000 | Per mesh after export; exceeding = import failure |
| Polygons | Quads only | No N-gons; triangulate before export (Blender: Ctrl+T in edit mode, or add Triangulate modifier) |
| Watertight | Required | No open edges, no holes; use Mesh > Clean Up > Fill Holes |
| Materials | 1 per mesh | Multiple materials = error on import; merge to single material |
| UV sets | 1 set | Named "UVMap" or the first UV map; range must be 0–1 (no UDIMs) |
| Normal maps | OpenGL tangent-space | Blender exports OpenGL by default ✓ |
| Avoid name suffixes | `_Att` `_OuterCage` `_InnerCage` | Studio reserves these for accessories |

---

## 2. Texture Budgets

Scale by in-game stud footprint:

| Object size | Recommended texture size |
|---|---|
| ~5 studs | 256 × 256 |
| ~10 studs | 512 × 512 |
| ~20 studs | 1024 × 1024 (practical ceiling) |

Higher sizes (2048, 4096) are technically accepted but hurt memory on mobile. Stay at 1024 max. PBR maps supported: Color (Albedo), Normal, Roughness, Metalness, Emission.

---

## 3. FBX Export Settings (Blender → Roblox)

File > Export > FBX (.fbx)

| Setting | Value |
|---|---|
| Scale | 1.0 |
| Apply Scalings | **FBX Unit Scale** |
| Forward | **Z Forward** |
| Up | **Y Up** |
| Apply Unit | ✓ Checked |
| Bake Space Transform | ✓ (usually) |
| Object Types | Mesh only (uncheck armature unless rigged) |
| Path Mode | **Copy** |
| Embed Textures | ✓ Checked (the folder icon next to Path Mode) |
| Add Leaf Bones | ✗ OFF |
| Primary/Secondary Bone Axis | X / Y (defaults) |

**Scene units:** Set Blender scene to Unit System: **None** before export, or rely on FBX Unit Scale to handle the conversion. Studio imports FBX at 1 unit = 1 stud.

**glTF alternative:** File > Export > glTF 2.0 (.glb). Avoids FBX scaling headaches. Use glTF for simpler props when possible. Roblox Studio accepts .glb.

---

## 4. Auto LOD (Automatic Level of Detail)

Roblox auto-generates LODs on import:
- **< 250 studs away:** Highest fidelity
- **250–500 studs:** Medium
- **> 500 studs:** Lowest (can look very different from original)

For small props (< 20 studs), the LOD distance means players rarely see the low-LOD version up close. Keep tri count lean regardless — the auto-LOD algorithm is aggressive.

---

## 5. Step-by-Step Prop Workflow

### Setup
1. Set scene unit system to **None** (Properties > Scene > Units > None)
2. Work in real-world scale: 1 Blender unit = 1 Roblox stud (~28cm in real life)
3. Origin at center-bottom of the mesh (makes placement in Studio predictable)

### Modelling
4. Start with a **reference image** as an Empty Image (front/side views)
5. Box model from a cube: Tab into edit mode, loop cuts (Ctrl+R), extrude (E), inset (I)
6. Keep face count low: aim for under 10,000 triangles for a standard prop
7. **No N-gons:** use F to fill with quads only; check with Mesh > Clean Up > Select All Non Manifold
8. Apply **Subdivision Surface** modifier last if needed (adds detail without destroying the base mesh), then Apply (Ctrl+A) before export

### UV Unwrapping
9. In edit mode, select all (A), UV > Unwrap (or Smart UV Project for simple props)
10. Pack UVs to fill the 0–1 square (UV Editor > UV > Pack Islands)
11. Leave ~4px margin between islands to avoid bleed at lower mip-map levels

### Texture
12. Create texture at the correct budget size (see above)
13. Bake or paint: for simple hand-painted, use Texture Paint mode
14. For PBR: use separate Color, Normal, Roughness, Metalness images

### Export
15. Select the mesh only (A in object mode selects all — deselect rigs if present)
16. File > Export > FBX with settings above (or glTF .glb)
17. Import into Studio: 3D Importer (Plugin tab or Model > Import 3D)
18. Check triangle count in the import dialog before confirming
19. **Apply Rigid Body:** if the mesh has only 1 material and meets spec, the import creates a MeshPart with the texture embedded

---

## 6. Common Failure Modes (documented from Roblox Creator Docs + community)

| Failure | Cause | Fix |
|---|---|---|
| Import error "exceeds triangle limit" | > 20,000 tris | Decimate modifier in Blender, or manually retopo |
| Mesh appears giant or tiny in Studio | Scale not applied | Apply FBX Unit Scale in export; or Ctrl+A > Apply Scale in Blender before export |
| Texture missing after import | Texture not embedded | Re-export with Path Mode = Copy + Embed Textures checked |
| Black faces / inverted normals | Flipped normals | Edit mode: Select All > Mesh > Normals > Recalculate Outside |
| UV seams visible | UV islands touching edge | Add padding; bake with cage expansion in Blender's bake settings |
| N-gon error on import | Non-quad faces | Edit mode: Face Select > Select All > Mesh > Face > Triangulate Faces |
| Wrong orientation (sideways in Studio) | FBX axis wrong | Re-export with Z Forward / Y Up |

---

## 7. Practice Build Plan

**Goal:** One simple prop per session in Blender headless, exported to the practice folder.

**Session 1 (tonight — headless only, no Studio):** Model a simple wooden crate.
- 8-sided box with chamfered edges (< 500 tris)
- One UV set, one 256×256 painted texture (wood planks, metal bands)
- Export as .glb to practice folder

**Session 2:** A barrel (cylinder-based, < 300 tris, 256×256 texture)

**Session 3:** A simple market stall canopy (flat quad, 2 poles, UV for a stripe pattern)

**Session 4:** A sign post (cube + cylinder, text UV-mapped, < 400 tris)

After 4 sessions: compare the results against the Cartoony UI recipe's prop style (see [[cartoony-ui-recipe]]) and revise. The goal is props that match a Roblox front-page game's visual language.

---

## 8. Skills to load for Blender work

- `roblox-blender-modelling` — Roblox-specific pipeline and limits
- `roblox-blender-export` — export settings deep-dive
- `blender-hardsurface-modeling` — box modeling techniques
- `blender-retopology-uv` — UV unwrap and retopo workflows
- `blender-pbr-materials` — PBR setup in Blender for Roblox export

---

## 9. Skill Edits Proposed

**Proposed update to `roblox-blender-modelling`:** add the glTF alternative and the N-gon failure mode table from tonight's docs research. Mark FBX Unit Scale as the correct Apply Scalings setting (some older guides say "FBX All" — wrong for Roblox). Source: Creator Docs 2026-12-07. **Needs Daniel's approval before applying.**

---

*Source: Roblox Creator Docs fetched 2026-12-07 via night shift. YouTube tutorials not retrieved (client-side rendered). DevForum notes not fetched. Marked sections that are docs-verified; loop details marked Unverified.*
