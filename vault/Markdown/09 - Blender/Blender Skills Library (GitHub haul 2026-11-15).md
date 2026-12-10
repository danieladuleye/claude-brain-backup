---
tags: [blender, modelling, ai-workflow, skills]
date: 2026-11-15
---

# Blender skills library (GitHub haul 2026-11-15)

Started from a supplied Discord thread claiming that a Net a Fish asset creator uses Claude and Blender to make rigged, animated fish under 5k triangles after extensive workflow development. Those authorship, triangle-count, animation, earnings and training claims were not independently established by the supplied recording. This is a discovery library, not proof that every package works.

## General modeling scope and retrieval

Daniel clarified that the library is for general modeling across subjects and styles; the animal example must not narrow future tasks. Choose subject/function, visual grammar, deliverable/engine and evidence/budget independently. Do not turn the earlier creature's 5k target, rigs or texture treatment into universal defaults.

An original `blender-library` router is now available for Codex at `C:\Users\Eriol\.codex\skills\blender-library\SKILL.md`; the existing Claude router at `C:\Users\Eriol\.claude\skills\blender-library\SKILL.md` uses the same broader guidance. The previous Claude entry was backed up in the research supplement. This installs original local retrieval/workflow guidance, not the third-party plugins. Source presence and schema validation do not establish Blender execution or model quality.

Use the existing research supplement at `C:\Users\Eriol\OneDrive\Documents\Assets\05 Guides and Research\Blender AI Skills Research 2026-11-15`:

- `DOMAIN COVERAGE.md`: 12 subject/workflow routes with exact local paths, functional and visual checks, and unresolved gaps. Includes props/products/furniture, weapons/tools/machinery, vehicles, architecture/kits, scenes, terrain/procedural systems, vegetation, people, clothing/hair, creatures, VFX and animation.
- `STYLE COVERAGE.md`: 25 look families, including classic/neo-classic Roblox, flat/smooth economical meshes, cartoon/chunky, painted/painterly, realistic/PBR, anime/cel/comic, voxel/pixel/PS1, clay/paper/toy, industrial/sci-fi and specific world/mood treatments. Depth varies: a two-line style cue is not a production curriculum.
- `GENERAL MODELING PLAYBOOK.md`: stage selection and broad benchmark shelf. Budgets follow the actual screen size, density and output. Static props do not inherit a rig requirement; cinematic shaders/simulations do not prove portable game assets.
- `EXPANSION INDEX.md`: eight new archived sources and 245 verified selected files: ifBars, ellmos-ai, zq940222, itsjavi, claymation, RoClicks Studify, hyperrealism and MengTo material studies. These complement the earlier shelf. MengTo examples are Three.js material concepts, not Blender helpers. Root/source licenses, pins and limitations are retained. Prok's tree retrieval was incomplete and vendored rights remain unresolved; it is a discovery lead only.
- `LIBRARY AUDIT.md`: read-only state before the router correction; distinguishes installed clients, mirrors and name/text counts. `ROUTING EVALUATION.md` records the separate planning-only forward check when available.

No new third-party installer/helper was run, no modeling benchmark was completed, and no scene, bridge, Blender version or live Roblox place was changed by this expansion. Approved visual examples and actual Blender/engine/device checks remain separate evidence to gather through use.

## Where it lives

- Every repo: `C:\Users\Eriol\blender-skills-library` (36 repos, 819 SKILL.md files). `INDEX.md` lists each one with its description.
- Installed globally in `~/.claude/skills`: the full EL4CTEO `blender-*` pack (28 skills), `hybrid-creature-modeling`, `roblox-blender-export`, `roblox-blender-modelling`, `blender-lpm-skill`, `concept-target-visual-gate`, plus the `blender-library` router skill.

## Community advice from the thread

- Training means the md files plus a record of lessons. If lessons aren't written down, "the training is out the window in 30 mins".
- Optimisation is where most people fail: triangle counts, texture atlasing, light vs heavy texture sheets, topology. A game that looks great but can't run on mobile is dead.
- Quality gate over more training: the agent checks its own work, then a fresh-context subagent reviews it, three cycles at most, then human review.
- Bought vaults may not suit your game. Build your own on top of these, and use `skillblend` to turn your own good .blend files into a skill.

## Repos

Roblox-specific: WildCake/roblox-blender-modelling, JoCoding-Inc/roblox-skills, gogolumo/rbsmithy-roblox-claude-skill, 1nird/roblox-vfx-v2, alexmercier25/roblox-blender-skill.
Creatures: phumrapee47/hybrid-creature-modeling, majidmanzarpour/blender-game-skills, HUNGPHAM789/claude-blender-lowpoly-humanoid.
Big packs: arjun988/blender-skills (94 skills), EL4CTEO/blender-skills, scenario-labs/skills, MAX-786/claude-3d-harness, SamuelAsherRivello/ai-skills-blender, full-aigc-skills/blender-skills, RobLe3/cc-blender-skill, ra100/blender-claude-plugin, kevinbadi/blender-skills, mromidev/claude-blender-skills.
Low poly and topology: ozanzeng/blender-LPM-skill, rafadesuyo/Blender-Claude-Skills, MartinRapcan/blender-claude-skill.
Workflow and gates: oh-ashen-one/blender-agent-skills, powerhouse90/Blender-Superskill, HabrielStark/brilliant-blender-skill, kajisho5/blender-skill, thanhdongnguyen/Blender-Skill, LevyBytes/AI-SKILL-blender.
Others: 1337VIPER/skillblend, elithril/blender-kiln, jithinolickal/blender, davo20019/building-3d-replicas, benhardaway77/blender-mcp-skills, flxnsee/gamedev-toolkit, freshtechbro/claudedesignskills, composio-community/opencode-skills, TerminalSkills/skills (trimmed to the 3D ones).

## Source review supplement — November 15, 2026

The existing 36-folder library was preserved; a fresh inspection found 820 physical SKILL.md files (mirrors and bundled copies are included). A separately pinned research supplement covers 25 repositories, 387 skill-entry files, 1,511 Markdown documents and selected supporting code. Across both collections there are 52 distinct repository labels, not 52 independent proven capabilities.

Start with the [review and adoption guide](<C:/Users/Eriol/OneDrive/Documents/Assets/05 Guides and Research/Blender AI Skills Research 2026-11-15/START HERE.md>), its SKILL INDEX, REPOSITORY REVIEW and EXISTING LIBRARY CROSSWALK. Source snapshots retain repository metadata, commit SHA, licenses and checksums. Selected entry files, references and QA implementations were inspected; downloaded scripts were not run and no asset benchmark or Studio import was performed in this supplement.

- Windows uninstall metadata reports Blender **4.5.4**. EL4CTEO currently targets **5.2+**, and MartinRapcan explicitly targets 5.x; an installed folder does not demonstrate compatibility. Majid's image-to-3D workflow declares 4.2+ and is a better initial compatibility trial, still untested locally.
- Closest creature-specific lead: phumrapee47/hybrid-creature-modeling. Its published 32k body / 4K texture example does not satisfy an under-5k mobile target; no top-level license was found locally. Arjun's creature/retopology/texture/rig stages and Majid's measured gates are useful complementary references.
- Primary platform facts checked: [general mesh specifications](https://create.roblox.com/docs/art/modeling/specifications) specify 20,000 triangles per individual mesh, at most four bone influences per vertex and no Root influences. A 5,000-total-triangle creature budget is a project target. Custom creatures do not require R15 avatar anatomy, cages or budgets.
- EL4CTEO's mesh_stats.py Roblox preset mixes an avatar character budget with general mesh limits. Its draw-call/texture-memory output is an estimate, not runtime profiling. Majid's validator defaults its triangle budget to zero (disabled), so supply an explicit nonzero target. Recheck required Roblox geometry conditions separately.
- Keyframe Coach explicitly leaves Roblox custom rigs untested. Loops need playback and visual review; technical audits alone cannot certify motion or mobile performance.
- Blender node materials need engine-compatible baking/conversion. Unity MaskMaps and glTF ORM maps are not direct Roblox SurfaceAppearance inputs. [Official FBX export guidance](https://create.roblox.com/docs/art/modeling/export-requirements) remains the delivery reference.
- License gaps: edemaistre and kevinbadi have no clear license in the inspected snapshots. drjzlyan's MIT repository includes an optional generation stack whose README identifies a non-commercial model dependency. Do not infer commercial permission from the top-level repository license.

The proposed trial is one fish, measured multi-view blockout, explicit full-creature triangle/texture/bone budgets, UV/weight checks, stress poses, a swim-loop contact sheet, fresh review with at most three repair cycles, export round trip and a separate Studio/mobile test. This is a proposed workflow, not a completed model or benchmark.

### Broad router validation

A separate reviewer planned four jobs through the new router: held hand-painted sword, realistic open-door car product still, 2008 Roblox house kit, and mobile forest generator. The plans chose different domain/style/delivery paths. Review exposed two useful guards, now applied: do not inherit generic mandatory maps/LODs/rigs from unrelated sources, and preserve procedural generators/shared prototypes instead of flattening repeated scenes by default. Both Codex and Claude skill structures validated. This is planning and structural evidence only, not a Blender or engine benchmark.

