---
tags: [modeling, blender, brainrot, skinned-mesh, rigging, animation, reverse-engineered]
status: active
date: 2026-12-09
source: KaLB + BrainrotPack (New game idea place)
---

# Brainrot Style — The Actual Recipe (Reverse-Engineered)

**Source:** Inspected live in Studio via `BrainrotPack` folder (87 characters × 7 rarities = 609 assets) + Kick a Lucky Block's `ReplicatedStorage.Items.{Rarity}.{Name}` (TralaleroTralala / BonecaAmbalabu / TungTungTungSahur / BallerinaCappuccina across Normal/Golden/Diamond/Ruby/Neon)

## THE KEY FINDING

**Brainrot models are SKINNED MESHES, not part-based LEGO assemblies.**

Pi3mnt's blocky-looking Roblox characters on X are actually one sculpted mesh with internal bones — they LOOK blocky because of how they're modelled in Blender (low-poly chunky silhouette), not because they're assembled from Roblox parts.

## Anatomy of one brainrot (Tung Sahur)

```
Model "Tung Sahur"
├── AnimationController           -- NOT Humanoid, NOT R15/R6
│   └── Animator                  -- handles animation playback
├── Anims (Folder)
│   └── Idle (Animation)          -- animation id, loaded by a server/client script
└── Mesh (MeshPart)               -- the ONE and ONLY visible part
    ├── Size: 3.84 x 5.59 x 2.73 studs
    ├── MeshId: rbxassetid://137108822293648
    ├── TextureID: rbxassetid://135379403285598   (classic texture)
    ├── Material: Plastic
    └── Bone (root)                              -- 14-bone armature
        ├── Bone.001 (hips/spine)
        │   ├── Bone.002 (chest)
        │   ├── Bone.003 → Bone.004 → Bone.005   (one arm, 3 segments)
        │   └── Bone.006 → Bone.007 → Bone.008   (other arm, 3 segments)
        ├── Bone.009 → Bone.010 → Bone.011       (one leg, 3 segments)
        └── Bone.012 → Bone.013 → Bone.014       (other leg, 3 segments)
```

Bone count per character: ~12–22 depending on complexity. Default Blender bone names kept (`Bone`, `Bone.001` etc) — these were exported straight from Blender with no renaming.

## Measured from the real mesh (Tung Sahur, exported OBJ, 2026-12-09)
- 1,819 verts / **1,290 triangles**, **276 separate loose pieces** joined into one object. Most pieces are 12-tri boxes = **cubes**. The original Blender object names in the texture export (`Cube0357`, `Plane0027`, `Mesh420`) confirm it: each character is many scaled/placed cubes, then joined. Part-assembly modelling, not sculpting.
- Pieces come in mirrored ±X pairs: build one half, Mirror modifier.
- **One 512x512 texture** holds all the detail: the studs, wood grain, shading and face are PAINTED in the texture, not modelled. Use Closest interpolation to keep it crisp.
- Import fix in Blender: the OBJ comes in rotated (X 180 was upright here); the texture must be wired as an Image Texture into a Principled BSDF by hand.
- Exporting from Studio: select the MeshPart, right-click > Export Selection (File > Export as .obj exports the whole place).

## Piece breakdown of all 129 (BrainrotPack Normal + Animals, 2026-12-09)
Every model split into its loose pieces and classified (stats file: `C:\Users\Eriol\Videos\brainrot_reverse_engineer\re_stats.json`). Correction to the "cubes" claim above: **zero full closed cubes in all 129 models.**
- Brainrots (87): median **1,696 tris** (max 4,544), median **475 pieces**. Pieces: 17,362 rectangular planes, 10,027 skewed/tapered planes, 22,980 open shells (plane strips, boxes with hidden faces deleted).
- Animals (42): median **592 tris** (max 1,819), median **234 pieces**. 4,730 planes, 2,988 skewed planes, 3,242 open shells.
- Textures: mostly 1024 (74) and 512 (39), some 2048 (48, the detailed ones), small 256/128 for simple parts.
- **The method:** build from planes and open boxes, delete every face that will never be seen, taper plane corners to shape silhouettes, layer panels (rim offsets) for depth, mirror one half, paint ALL detail (studs, grain, faces) into the texture.
- Tung Sahur: 276 pieces = 86 planes + 67 skewed planes + 123 shells, 1,290 tris, one 512 texture.

## Hand-build of Tung Sahur from scratch (2026-12-09, `brainrot_study.blend`, shots in `Videos\brainrot_reverse_engineer\build_steps\`)
Built without reading the original's vertices, then compared side by side each step.
1. **Body** = 4-sided shell (top/bottom deleted) + 2 extra layers of planes per side at 1.11 and 1.17 half-widths with different heights = fake stepped bevel from flat planes; lid = 3 stacked planes (2.05 / 2.47 / 2.35).
2. **Limbs** built on +X only, Mirror modifier (clip off for parts away from center). Shells with the faces hidden against the body deleted. Arms must touch the body (center x 1.45, width 0.56); legs 0.74 wide at x ±0.51; feet dark, 0.78 x 1.12 x 0.54.
3. **Face** sits on the front panel (+Y), every part protruding a little more than the one behind it: eye outline (black plane) → white → pupil → 0.11 white shine square; brows = thin dark shells; **nose = tapered wedge from skewed planes** (narrow/shallow top, wide/deep bottom); **jaw plate wider than the body** (2.45) under the nose.
4. **Texture** = painted, not modelled: 256 px wood base + grain + square studs on a 32 px grid (light top/left edge, dark bottom/right edge), Closest filtering, cube-projected at cube_size 3.0 so studs are ~6 across the body. Flat parts (eyes) need tiny solid images too.
5. **Rig** = root > body > upper/lower arm x2, root > leg > foot x2. Each rigid part weighted 100% to one bone (vertex groups by part + height), no auto weights.
6. **Idle** = 24-frame loop: body bob 0.08 + 3 degree sway, opposite arm swing 14 degrees, lower arm bend 10 degrees.
Gaps still vs original: 168 tris vs 1,290 (missing small detail panels: face recess, cuffs, sandal straps, side trims), eye/brow shapes simpler, texture is procedural not hand-painted.

## Second from-scratch build: Capybara (animal style)
Animals are flat colour (tiny solid textures), no studs. Recipe that matched the pack's capybara in 2 iterations: body shell 2.0 x 2.3 x 1.6 with hidden faces deleted; **octagon side plates** (rectangle with 0.28 corner cuts = skewed-plane trick) in a lighter brown, mirrored; head block 1.9 x 1.6 x 1.4 overlapping the body front; darker snout panel on the front with two grey front-eye rects; white 0.46 square side-eyes + black 0.28 pupil; ear plates 0.34 tilted 28 degrees outward; 4 legs 0.56 x 0.6; two grey toe blocks per foot. Still to match: longer legs, bigger head with layered side panels, mouth line.

## How to make one in Blender

### Step 1 — Sculpt/model the character
- Start with box primitives, loop cuts, extrudes — standard low-poly workflow
- Keep polycount under ~3000 tris per character
- **Shade smooth** or **flat shade with hard edges** depending on the aesthetic
- The "blocky look" comes from boxy silhouette + few smoothed curves, NOT from assembling cubes
- Characters are hero-view sized: 3-6 studs tall, 2-4 studs wide typically

### Step 2 — Add armature
- Add a bone from root up through body
- Create child bones for: head, chest, each arm (3 segments: shoulder→elbow→wrist), each leg (3 segments: hip→knee→ankle)
- For props (bat, sword, floats, tail): add a bone at that geometry's root
- Parent all bones to the root bone
- Use Blender's default bone names or rename them to `Bone`, `Bone.001` etc — Roblox doesn't care

### Step 3 — Skin weights
- Select mesh then armature, Ctrl+P → Armature Deform → With Automatic Weights
- Edit weights in Weight Paint mode so each bone deforms only its region
- Smooth transitions at joints (shoulder, hip) by painting falloff

### Step 4 — Textures
- Paint directly in Blender or UV-unwrap to Krita/Substance
- Simple characters: one 512×512 or 1024×1024 PNG as Diffuse
- Advanced (what KaLB uses for Golden/Diamond/Neon rarities): full PBR set — ColorMap + NormalMap + RoughnessMap on a SurfaceAppearance

### Step 5 — Export FBX
- File → Export → FBX
- Settings:
  - Scale 1.0, Apply Scalings: FBX All
  - Armature: tick "Only Deform Bones"
  - Mesh: triangulate
- Import to Roblox: right-click Workspace → Insert → 3D Importer → select FBX

### Step 6 — Roblox setup
- The importer creates a Model with one MeshPart + bones inside
- Add an `AnimationController` + `Animator` as children of the Model (NOT Humanoid)
- Add an `Anims` Folder with `Animation` instances for each pose/motion
- Animate via Blender's Dope Sheet or via Roblox's Animation Editor, then save and upload

## Rarity variants (the mutation system)

KaLB uses 5 rarity tiers; your BrainrotPack uses 7. The pattern is:

- **Normal:** base texture, plain diffuse
- **Golden / Oro:** gold PBR SurfaceAppearance (normal map + metalness high)
- **Diamond / Diamante:** clear/crystalline SurfaceAppearance, high roughness + translucency
- **Ruby:** red crystal SurfaceAppearance
- **Neon:** glowing emissive
- **Galaxia:** space/galaxy texture replacement
- **Lava:** fire SurfaceAppearance with emissive
- **Arcoiris (rainbow):** this is the only variant in BrainrotPack with 85 unique SurfaceAppearances — one per character — because rainbow needs a custom texture per silhouette
- **Hacker:** green matrix-style texture

Same MeshPart + same bones; just swap the SurfaceAppearance (or the Texture on the MeshPart) per variant. This is huge for scope — model ONCE, re-skin for every rarity.

## The 87 characters from BrainrotPack

Full Italian brainrot roster — if you ship a game with these, you cover the current meta. Names include:
- **Classics:** Tralalero Tralala, Tung Sahur, Bombardiro Crocodilo, Chimpanzini Bananini, La Vacca Saturno Saturnita, Bombombini Gusini, Boneca Ambalabu, Brr Brr Patapim, Cappuccino Assassino, Ballerina Cappuccina
- **Deep cuts:** Agarrini La Pallini, Avocadini Guffo, Lirili Larila, Glorbo Fruttodrillo, Pakrahmatmamat, Trippi Troppi Troppa Trippa, Zibra Zubra Zibralini
- **Memes:** 1x1x1x1, Six Seven, W Or L, Swag Soda

## What to reverse-engineer FIRST in Blender

Start with **Tung Sahur** — simplest geometry (basically a wooden stick figure with a bat):
1. Import its MeshId (137108822293648) to Blender
2. Study the topology — count the loops, see where edges concentrate
3. Rebuild from scratch with matching proportions
4. Add 14-bone armature matching the pattern above
5. Export and re-import to Studio
6. Compare side-by-side

Then do **Tralalero Tralala** (the shark with sneakers) — teaches animal + accessory combo.

Then do **Bombardiro Crocodilo** — teaches multi-element rigging (body + wings).

## Scope for Daniel

Making ONE brainrot = probably half a day in Blender once the workflow is down.  
Making 20 brainrots for a game = 10 days of modelling.  
**Better approach:** use the existing BrainrotPack as launch content, make 1-2 custom brainrots per week to differentiate, build the GAME SYSTEMS (economy, gacha, social loop) as the real work. The meshes are commoditised; the loops aren't.
