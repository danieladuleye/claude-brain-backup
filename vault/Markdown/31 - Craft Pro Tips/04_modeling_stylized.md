---
tags: [pro-tips, modeling, stylized, clothing, topology]
status: findings
date: 2026-12-15
---
# Stylized modelling and clothing: pro rules

Sources:
- [80.lv stylized character production tips](https://80.lv/articles/stylized-character-production-tips-and-tricks) and [part 2](https://80.lv/articles/stylized-character-production-tips-and-tricks-2)
- [Building stylized characters for games](https://80.lv/articles/building-stylized-characters-for-games-tips-and-tricks)
- [Cartoony characters production tips](https://80.lv/articles/cartoony-characters-production-tips)
- [Creative Bloq: 18 character tips](https://www.creativebloq.com/how-create-character-models-games-18-top-tips-9113050)
- [Blender Studio stylized character workflow](https://studio.blender.org/training/stylized-character-workflow/5d7f808f9bc439fdf7f65b38)
- [Game character clothes and materials](https://80.lv/articles/game-characters-modeling-clothes-materials/)
- [Roblox modeling best practices](https://create.roblox.com/docs/art/characters/creating/modeling-best-practices)

## Order of work
1. **Blockout from primitives** to set proportions and feel, matched against the concept. Use camera projection or an ortho reference overlay to check proportions numerically.
2. **Silhouette is king**, both the outer outline and the **internal shape breaks** (where one form overlaps another). Test it as a black fill from 3–4 angles.
3. **Primary → secondary → tertiary.** Big forms first, then secondary shapes (trims, straps, cuffs, collars, belts), then tertiary (studs, stitches, small folds).
4. Refine iteratively. Don't detail before the blockout reads.

## Stylized rules
- **Don't over-round.** Soft-everything forms lose the read. Keep some **crisp edges against soft ones**, the same idea as the edge hierarchy in painting.
- **Exaggerate thickness** on everything stylized: cloth edges, trims, collars, cuffs. Thin realistic cloth reads as paper.
- **Few, big folds.** Stylized clothing has sparse, designed folds that follow tension points (shoulder, elbow, waist), not noise.
- **Build from how the garment is made**: panels, seams, hems, facings, the way a tailor would. The GPO coat tutorial did exactly this (shell, facing strip, frogs, cuffs as separate pieces).
- **Separate the pieces that make up the read** (trim, facing, cuff, studs) as their own meshes, shrinkwrapped or solidified onto the base. Big readable chunks beat one mesh with painted detail.
- Proportions: heroic stylized figures run about 9 heads tall, versus 7.5 for academic proportions. Roblox blocky rigs have fixed proportions, so the clothing must add the style through volume (puffy sleeves, flared coats, big collars).
- **Cohesion:** one bevel/softness language and one trim width family across the outfit.

## Topology
- Line up garment topology with the body under it on form-fitting pieces, so they deform together.
- Model **important folds into the low-poly** so they survive at the lowest LOD and deform with the rig (Blender Studio).
- Topology decides where UV seams can go, so plan seams under the arm, at the inner leg, and behind.
- Leave out thickness that is never seen (inside hems) on tight budgets, but **do** show thickness on visible edges (the stylized read).
- Hard edges: set sharp edges or a split where the smoothing angle exceeds about 40–60°, and put the UV seam there too, for clean bakes.
- Roblox: never add or delete vertices on templated body meshes. Custom rigs (GPO style) have no such limit, but keep each mesh at or under 20k tris.

## How my coat follow should have used these
- Silhouette and internal-shape check from the 3 views in his reference, as an IoU score.
- Primary pass (shell and sleeves) scored before any trims.
- Trim widths taken from his frames in studs: facing about 0.1, tabs about 0.09 × 0.25, and so on. Measure them, never guess.
