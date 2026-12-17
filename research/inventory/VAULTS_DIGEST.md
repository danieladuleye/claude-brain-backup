# Vaults digest (2026-12-16)

Paths below are relative to each vault root unless absolute.

## 1. Roblox Sauce (main Obsidian vault)

Root: `C:\Users\Eriol\Documents\Assets\Roblox Sauce` (NOT under D:\Assets; README there confirms it lives on C:). 2,347 notes.
Mirror: `C:\Users\Eriol\claude-brain-backup\vault` (2,306 notes). Same sections; the mirror is behind on `33 - Craft Deep Dives` (14 vs 17), `90 - Research Inbox` (133 vs 135), `92 - Game Library` (39 vs 74), Research Libraries (3 vs 4). Re-run the robocopy before relying on the mirror.
Skill that reads it: `roblox-sauce`.

Top-level: `Markdown\00-33` numbered sections (most are 1-9 notes; 12, 13, 14, 19, 28 Recipes, 29, 30 are empty), `80 - Imported Libraries` (1,901 notes: fwjelaa vault 1,633, cutscene skill 84, roblox ui references 101, Roblox-Maps 27, Porcelain-Line 15, Story-Shorts 15, Animations 11, Picture-to-Model 5, claude-eyes 4), `90 - Research Inbox` (135 dated study notes), `92 - Game Library` (74 game teardowns), `91 - Chart Tracker` (json snapshots), `Context Packs` (6), `Research Libraries` (design bible, chart snapshots, master library v3 as csv/json).

What it teaches: Daniel's field-tested Roblox laws (UI, building, economy, input, cutscenes), craft pro tips per discipline, AI agent and MCP workflow, game-design research, and dated study notes from videos.

UI styles coverage:
- Cartoony: strongest. `Cartoony UI Recipe` (five laws, 9-slice painted buttons are the real answer, 4-layer fallback: shell, lip 42% darker, face with white bg + UIGradient, gloss, rim, shadow offset down).
- Stud: `UI Craft Laws` (stud texture id 3014551673, TileSize = 2x stud, two-instance chunk with shadow sliver), `Stud Ground Technique`.
- Anime: `90 - Research Inbox\2026-12-09 - Kekuzav Anime UI Tutorial (transcript pass)` (dark purple panel, overflowing swoosh header with pink halftone, three white diagonal slash shines, Montserrat ExtraBold, inverted title). Marked transcript-only, frames not yet studied.
- Pixel / simplistic: no dedicated note. Use `roblox-ai\ui-styles\57-59` refs and fwjelaa `UI Style Directions`.
- Glimmer/shine: gloss = white Frame with UIGradient transparency `{0:s, 0.44:s+0.14, 0.45:1, 1:1}`, s 0.7-0.85 (hard cutoff reads as plastic). Icons: two faint diagonal white bands at 6-8% opacity, clipped (12-16% looks like stripes). The only "glimmer" hit is a VFX handoff note.
- Halftone: white halftone PNG, blendMode OVERLAY ~0.5 opacity, clipped to the face; corner piece bottom-left of buttons/cards, dot-fade strip along header bottom.

20 most useful notes (all under `Markdown\`):
1. `28 - Field-Tested Laws\Cartoony UI Recipe.md`
2. `28 - Field-Tested Laws\UI Craft Laws.md` (verified image ids, gloss gradient, stud tile, UIListLayout trap)
3. `28 - Field-Tested Laws\UI Design Principles.md`
4. `28 - Field-Tested Laws\UI Scale Laws.md`
5. `90 - Research Inbox\2026-11-26 - Cartoony vector icons, halftones and spin wheel (Figma).md`
6. `90 - Research Inbox\2026-12-09 - Kekuzav Anime UI Tutorial (transcript pass).md`
7. `07 - UI UX\Roblox Interface Art Direction and Quality Gate.md`
8. `07 - UI UX\UI Polish Checklist.md`
9. `07 - UI UX\AI UI Skills Research (Figma and Roblox).md`
10. `07 - UI UX\Responsive Roblox UI.md`
11. `07 - UI UX\Tackle Soccer Stars UI Study.md`
12. `28 - Field-Tested Laws\Cross-Place GUI Transfer.md`
13. `28 - Field-Tested Laws\ViewportFrame 3D Preview Laws.md`
14. `28 - Field-Tested Laws\Stud Ground Technique.md`
15. `31 - Craft Pro Tips\05_ui_gfx_sound.md`
16. `33 - Craft Deep Dives\05_ui_ux.md`
17. `Context Packs\UI Development Context.md`
18. `24 - Tooling & Workflow\Open Cloud Image Asset Upload Safety.md`
19. `28 - Field-Tested Laws\Ultimate Success Formula.md`
20. `00 - Vault Navigation\START HERE.md` and `Topic Map.md`

## 2. claude-brain-backup vault

`C:\Users\Eriol\claude-brain-backup\vault` is a robocopy mirror of Roblox Sauce, not a separate vault (same `Markdown\00-92` tree, `.obsidian` with importer plugin). Use it for git history and grep in the backup repo; use the C: original for current content. Top 20 = same as above.

## 3. fwjelaa vault

Copies: imported into Roblox Sauce at `C:\Users\Eriol\Documents\Assets\Roblox Sauce\Markdown\80 - Imported Libraries\fwjelaa vault` (1,633 notes), and the original download at `D:\Assets\05 Guides and Research\fwjelaa Guides and Kits\fwjelaa-vault-0.1.0-new\fwjelaa` (1,748 md incl. plugin skills). Zips in `D:\Assets\05 Guides and Research\Source Archives 2026-12-14 (Discord)`. Related kits beside it: cutscene skill, Picture-to-Roblox-Model, Roblox-Animations, Roblox-Maps, Story-Shorts kit, `fwjelaa_vfx_method.md`. Skill `gamedev-veteran` draws on it.

What it is: ~1,300 original senior-level notes covering every Roblox discipline (sections 01-62: Studio, Luau, architecture, data, UI/UX, world building, VFX, animation, gameplay, design, monetization, performance, 3D modelling, AI tools, MCP agents, pipelines, rigs, a UI design system, security, worked builds, physics, case studies, game feel, economy, voxel and stylised modelling, teardowns, thumbnails, engine reference cards), plus 9 rigs, 10 concept sheets, a Resource Library of vetted links, and 10 `Skill - Roblox *.md` agent skills. Entry points: `00 Start Here.md`, `ROUTER.md`, `SYMPTOMS.md`, `INDEX_SLIM.md`.

UI styles coverage: `05 UI and UX\UI Style Directions - A Visual Vocabulary for Briefs.md` (style vocabulary), `21 fwjelaa UI Design System\Glossy Icon Style - Owner Reference.md` (glossy icon rules), Figma-to-Roblox mapping notes. No halftone-specific note.

20 most useful notes (relative to the fwjelaa vault root):
1. `00 Start Here.md`
2. `ROUTER.md` (which note answers which question)
3. `SYMPTOMS.md` (bug symptom -> note)
4. `05 UI and UX\UI Style Directions - A Visual Vocabulary for Briefs.md`
5. `21 fwjelaa UI Design System\Glossy Icon Style - Owner Reference.md`
6. `21 fwjelaa UI Design System\fwjelaa UI Design System.md`
7. `21 fwjelaa UI Design System\fwjelaa UI Spec.md`
8. `21 fwjelaa UI Design System\UI Icon Pack - Third-Party Icons.md`
9. `05 UI and UX\Figma Property Mapping for Roblox UI.md`
10. `05 UI and UX\Figma to Roblox UI - Pipeline and Handoff.md`
11. `05 UI and UX\Designing Roblox UI in Figma - Frames, Safe Areas and Tokens.md`
12. `05 UI and UX\Menu Archetypes - Shop Settings Codes Rewards.md`
13. `05 UI and UX\HUD Design.md`
14. `05 UI and UX\UI Motion Language and Timing.md`
15. `05 UI and UX\Responsive UI for Phone Tablet Console and PC.md`
16. `05 UI and UX\Text Fonts and Rich Text.md`
17. `47 Game Feel and Juice\Reward Moments and Celebrations.md`
18. `47 Game Feel and Juice\Squash Stretch and Anticipation in UI and Characters.md`
19. `Skill - Roblox UI Builder.md`
20. `46 Resource Library\05 Ui` (vetted UI resources) and `70 fwjelaa Packs\UI Kit (WIP)`

## 4. Other small vaults and libraries

- `C:\Users\Eriol\Documents\Assets\Creative Studio` (3 notes: navigation, 2D/anime animation, Krita/KritaPilot) and `UEFN Sauce` (a few notes).
- `roblox ui references` library (101 notes, imported in vault section 80; files at `D:\Assets\04 Asset Library\UI and Icons\Roblox UI References\roblox ui references`): the roblox-ui skill design spec and plan (`docs\superpowers\specs\2026-10-25-roblox-ui-skill-design.md`, mentions halftone and shine), style-ref READMEs per style, Luau UIKit.
- `D:\Assets\06 Libraries\Roblox\roblox-ai` (isaiahagi/roblox-ai): README per folder explains ui-styles, style-refs, visual-refs, game-refs, vfx, thumbnails.
- `D:\Assets\05 Guides and Research\README.md` explains each study folder.
