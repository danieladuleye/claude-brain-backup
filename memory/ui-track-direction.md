---
name: ui-track-direction
description: Daniel's 2026-12-16 brief for the Figma UI track: trace real Roblox UI tutorials in every style, use texture sites, pen tool, iterate
metadata:
  type: feedback
---

Figma UI track (Daniel, 2026-12-16): follow the studied UI tutorials (`Videos/study_pipeline/studied/roblox_ui_tutorials/`)
and UI showcases, trace them 1:1 in Figma, and reiterate until it's the perfect version. Styles to cover: cartoony (Kek
z16zs2v-FNI first), anime (next), stud, blocky, non-blocky, pixel.

**Why:** He wants real Roblox UI screens, not loose vectors (see Antigravity post-mortem in claude-brain-backup/memory).
**How to apply:**
- Textures: he OK'd pulling halftone, weld, stud, universal and inlay textures from UI resource sites (ResourceHub,
  ui-resources.com etc.) for this work. Images only; scan any zip before opening.
- Use the pen tool / vector paths for shapes that need tracing (badges, icons, silhouettes), not just rectangles.
- Work in my own Figma file/page; Claude Duet may be using another Figma file at the same time, so leave it alone.
- Load roblox-ui-styles first; it holds his grading rules.
Related: [[review-all-angles]].

Kek cartoony lessons (2026-12-16, from his frames, Daniel's corrections):
- Glimmer = two white bars in the GroupMask, blend Soft light: left one thick, right one visibly skinny, both slanted
  (cards ~22 deg and centred; buttons ~35 deg; header ~40 deg). Place bars by their centre: Figma rotation pivots on
  the top-left corner, so x-only placement drifts them sideways.
- Header layering left to right: halftone (behind the title) | glimmer bars | denser halftone.
- His card halftone = KekUIEssentials/kek_circle_halftone_3.png at 244x225 on a 179x209 card, top at mid-card, Soft light.
  kek_zoomed_halftone_1 is a speed-line burst, not a halftone.
- Pet icons: use pasted refs or ResourceHub Free Icon Pack (D:\Assets\04 Asset Library\BuiltByBit\Roblox UI\Free Icon Pack);
  Antigravity's 1:1 vectors are in claude-brain-backup/figma_vectors_1to1/build_ugc_batch5_8icons.js. Never hand-draw these.
- Show progress fast: build, export, send; don't spend turns searching before anything is on screen.
- Irregular shapes (anime panels, jagged headers, ribbons) are pen-tool drawn: trace their outline point by point
  from the reference frame as a vector path, never approximate with a neat skewed rectangle. (Daniel, 2026-12-16)
- Prefer Kek's tutorials (with transcript) over silent ones; gfxcomet's are dated.
- TODO after Kek anime: go back to the gfxcomet Units panel (figma_ui/anime_inventory) and redo its base, rim and tab as 1:1 pen-traced paths, using what Kek's tutorial shows about pen tracing.

- 2026-12-17 (Kek anime): never hand-fake a texture or effect that the tutorial shows. First tear down the video for the exact asset files he places (ui-resources page, file name) and match them locally, and copy button and layer-style stacks from his on-screen dialogs. Daniel rejected my invented button shine/rim and a blue squares halftone as "AI slop".

- Figma page layout (page 2:184), set 2026-12-17 after Daniel asked for it organised: one row per project, each with a big white label above it, the locked REF at x 0, then versions left to right with a 2120 px pitch (latest on the right).
  - Kek cartoony: y 0.
  - gfxcomet anime: y 1600.
  - Kek anime: y 3200; next version goes at x 19080.
  - Pet icons: y 4700.
  - Keep new builds in their row; never scatter frames.

- Kek anime inventory: v16 FINAL approved by Daniel ("perfect") on 2026-12-17. Script `claude-brain-backup/figma_ui/kek_anime/build_kek_anime.js`; page 2:184, Kek anime row.
  - The choices he made: the v7-style header (not the metallic one) on polished pen paths; our own cartoony close button instead of Kek's splat; one white glimmer across the full width of each button; empty slots; diamond halftone in both corners.
  - Lessons:
    - Pre-cut textures to shapes in Python (premask.py); Figma masks through the bridge are unreliable.
    - Auto-fitted traces read as "pencil"; redraw with few deliberate anchors.
    - Treat create timeouts as landed (look the node up), because the page is heavy.

- **Time-box every task** (Daniel, 2026-12-17): about 45 min per item. If it isn't done by then, note where it stopped in figma_ui/QUEUE.md and move on.
- Sources aren't only tutorials. Also remix finished styles into new frames and colour schemes (`kek_anime/make_variant.py`), and recreate showcases from X (Daniel's account is available) and the Roblox DevForum.
- gfxcomet is dropped for good: outdated, and the trace was poor.
