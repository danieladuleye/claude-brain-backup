---
name: antigravity-lessons-2026-12-14
description: "Antigravity post-mortem 2026-12-14: one track at a time, no over-beveling, Figma = real Roblox UI screens, verify animations multi-frame"
metadata:
  type: feedback
---

## 1. Splitting focus across 4+ parallel tracks ruined quality
Trying to run Animals + Structures + Cars + Figma all at once led to rushed checks, skipped visual gates, and slop slipping into live scenes. Focus on ONE task at a time until 100% verified.

## 2. Figma: layout lie + wrong target (vectors instead of real Roblox UI)
- Bridge `set_properties` silently ignored top-level `x`/`y`, causing `clean_layout_figma_page.js` to report success while frames stayed stacked on top of each other (`move_nodes` + readback verification fixed it).
- Built generic SaaS/vector icons and ugly square stud-grid UI (`Stud Shop`, `Stud Buttons`) instead of following `roblox-ui-styles` (`cartoony.md`, `simulator-cartoony.md`), `ui-resources.com`, and real UI channels.
- **Next UI direction from Daniel:** Stop focusing on standalone vectors — focus on **actual Roblox UI screens** from `@Kekuzav`, `@Develu-j1b`, `@ryvnstudios-x5f`, `@RoXplode`, `@gfxcomet`, `ui-resources.com`, and Gofile packs (`P9jhiJSg`, `xpuLhPxe`, `yV9Dt8hl`).

## 3. Blender Animals: generic slop, over-beveling, side-eyes, and reused/broken animations
- **Invented slop (`Custom_Capybara`, `Custom_RedPanda`, `Custom_Raccoon`, `Custom_Hippo`)**: Ignored `pack-pet-design-rules.md`, beveled every cube into puffy generic blocks, and ignored the pack's crisp sharp-block + front-facing eye grammar.
- **Broken traces (`Zebra_Trace` & `Horse_Trace` v1)**: Built guessed meshes with side-facing eyes and muddy baked textures instead of `0.0000` topology + exact `*_diff.png` UVs.
- **Reused/broken animations**: Mass-templated sine walks caused 9 meshes to stretch/tear (up to 14.32x) and shook/stiffened rigs. Always inspect Claude's live rigs/actions in `brainrot_study.blend` and verify multi-frame playback strips visually.
- **Elephant 4 feet**: `convex_ok` bridged toenail notches and wrong IK pole angle twisted front legs 180°.

## 4. YouTube 403/429 blocker on `iKz-6yIIjLc`
- `yt-dlp` hit HTTP 403/429 on `iKz-6yIIjLc` (freshly uploaded video) and timedtext captions, so we could only read metadata/description. Need a reliable fallback (browser/cookies or local download) before claiming full video analysis.
