---
tags: [modeling, style-guide, blender, learning-resources, brainrot, stud-style]
status: active
date: 2026-12-09
---

# Brainrot Block + Mini Stud Style — Learning Resources

## Style 1: Brainrot Block Style (Blender UGC)

No tutorial is branded "brainrot character Blender" — the style is standard blocky UGC workflow applied to meme characters.

### Blender UGC character modelling tutorials
- [How To Model Roblox Characters In Blender (Fast Beginner Guide)](https://www.youtube.com/watch?v=3N5_ni8euzI) — cube + Edit Mode + Mirror workflow
- [Intro to modeling for UGC (feat. Reverse_Polarity)](https://www.youtube.com/watch?v=b0ugFLxrPIU) — official Roblox tutorial with a pro UGC creator
- [How to Make Roblox UGC in Blender](https://www.youtube.com/watch?v=SrM2n_j8vPc) — full character from scratch
- [HOW TO CREATE YOUR OWN UGC (BLENDER + SUBSTANCE PAINTER)](https://www.youtube.com/watch?v=o5wlReREG3M) — full pipeline with texturing
- [Blender retopology Roblox UGC concept](https://www.youtube.com/watch?v=Iep-yLjrU64) — clean topology
- [How to Make Your Own Roblox UGC Dominus](https://www.youtube.com/watch?v=CtCtCLsjOIE) — specific item style
- [DevForum: Modeling 101 in Blender (Box Modeling)](https://devforum.roblox.com/t/modeling-101-in-blender-box-modeling/2963814) — foundation

### Key techniques for the blocky look
- Box modeling: cube primitive → loop cuts → segments for head/torso/limbs
- Mirror modifier X axis — one half, auto-mirrored
- Flat shading (not smooth) = hard seams
- Pixel face: UV map a 4×4 or 8×8 flat-color texture
- Tri count < 4000 for UGC avatar items
- Official Roblox character templates: https://create.roblox.com/docs/art/characters/creating

### Stud-surface addons (LEGO bumps on character)
- [UBrick (free GPL)](https://blenderartists.org/t/ubrick-generator-procedural-lego-compatible-brick-add-on-for-blender/1633902) — parametric LEGO brick addon with correct stud dimensions
- [ldr_tools_blender](https://github.com/ScanMountGoat/ldr_tools_blender) — LDraw importer, Blender 4.1+
- [ExportLdraw](https://github.com/cuddlyogre/ExportLdraw) — LDraw import/export, exact stud proportions (1 stud = 12 LDU ≈ 0.012m)
- Bricker (paid, Blender Market) — converts mesh to photorealistic bricks

**For Daniel's workflow:** Use UBrick to generate stud geometry → bake to normal map → apply on low-poly R15 character. Keeps poly budget low, gets the stud bumps.

---

## Style 2: Mini Stud Style (Roblox Studio building)

### Tutorials
- [ROBLOX'S BEST BUILDING STYLE (and how you build it)](https://www.youtube.com/watch?v=27tSXhADgXA) — directly targets cartoony stud-based style
- [How to get stud texture in Roblox Studio (SurfaceType)](https://www.youtube.com/watch?v=kP6xpH_ZWds)
- [How To Build Stud Assets QUICK](https://www.youtube.com/watch?v=fpPpb_edVgY) — fast stud workflow
- [How to Add Studs (2025)](https://www.youtube.com/watch?v=s37_aPDOR98)
- [Stud Texture Application (2024)](https://youtube.com/watch?v=ZuCBDGkEklY)
- [How to Make Stud Style Roblox Models Using Claude](https://www.youtube.com/watch?v=Rq0Gzt7aTu8) — uses Claude for the workflow, worth watching
- [DevForum: Classic Building Guide](https://devforum.roblox.com/t/roblox-classic-building-guide/3297677) — form factors

### The technique (matches existing memory [[stud-ground-technique]])
- Body: `SurfaceType = Universal` (smooth sides)
- Top: `SurfaceType = Studs` (bumps on top only)
- 1-stud grid snapping
- Classic form factors:
  - **Plate** = 1 stud tall
  - **Brick** = 1.2 studs tall
  - **Regular part** = 2 studs tall

### Builders to search directly on YouTube
- Luke_o_0 (no indexed channel in search — try direct)
- baig_shaya (same)

---

## Next steps
1. Watch Daniel's brainrot models in Studio (reverse engineer the actual meshes)
2. Try UBrick addon on a cube in Blender — see if it bakes to a normal-mappable stud surface
3. Watch the "stud style with Claude" video — pipeline could be auto-applicable
