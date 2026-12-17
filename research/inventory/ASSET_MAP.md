# Asset map (2026-12-16)

Two roots. Nothing was moved: Daniel chose to leave `C:\Users\Eriol\Documents\Assets` where it is (the Obsidian vault lives there). Regenerate the numbers with `tools/inventory/asset_inventory.py` and `tools/inventory/zip_scan.py`; full tables are in `asset_inventory.md` and `zip_scan.csv` beside this file.

## C:\Users\Eriol\Documents\Assets (4.5 GB, 51k files) - vaults and working files
| Folder | What it is | Where it lives in git / who uses it |
|---|---|---|
| Roblox Sauce | the main Obsidian vault (sections 00-90) | `vault/` (mirror via robocopy), skill `roblox-sauce` |
| Creative Studio, UEFN Sauce | the other two vaults (a few notes) | `assets_c/` |
| 01 Projects | repo shortcuts, small | `assets_c/Working Repository Shortcuts` |
| 02 Roblox Studio | models, templates (`core-icon-pack.zip`, Studio imports) | not in git (binary); skill `roblox-ui-packs` |
| 03 Blender and 3D | Codex Fish Study, Codex Reef and Tools (renders), Loose Models (fbx/gltf/blend) | not in git (large renders); reference only for the `blender-*` skills |
| 04 Asset Library | Downloaded Packs (food, slime, icon, SFX zips), Research Intake 2026-11-16 (PBR, UI and effects) | not in git; list-scanned, no executables |
| 05 Guides and Research | Project Handoffs, Roblox Guides | `assets_c/Project Handoffs`, `assets_c/Roblox Guides` |
| 24 Tooling | Blender and Roblox MCP update downloader (scheduled task `Daniel 3D Tool Update Downloads`, daily 04:30) | scripts in `assets_c/24 Tooling` (cache excluded) |
| 3 loose .md | CURRENT CREATIVE CHECKPOINT, MORNING REPORT 2026-11-26, SHARED_CREATIVE_WORKFLOW | `assets_c/` |

## D:\Assets (about 100 GB, 160k files) - the big library
| Folder | What it is | Wired to |
|---|---|---|
| 01 Projects | Card Projects (anime/FC27/soccer card art), Recovered Projects, Working Repositories | repos are in git; card art is binary |
| 02 Roblox Studio | one place file | none |
| 04 Asset Library | UI and icon kits, UGC assets, Cars Reverse Engineer (split OBJs), Car Tutorial Study | `cars/`, `car_curriculum/`, skill `reverse-engineer`, memory `studio-car-lot-findings` |
| 05 Guides and Research (91 GB) | Animation Study, Thumbnail Study, Roblox UI Study, Blender Roblox Modeling Study, Stylized Modelling Videos, Car Tutorials, Video Studies, fwjelaa Guides and Kits, Source Archives (Discord), Roblox Skills and Prompts, Study Only | video frames and notes: `study/`, `study_pipeline/`, `studied_notes/`; the video queue (`tools/vidqueue`) feeds it; fwjelaa: vault section 80 plus skill `gamedev-veteran` |
| 06 Libraries | Roblox (libraries), Real-ESRGAN, Downloaded Skill Zips | skill scans in `research/ai_self_learning/07_repo_intake_scan.md` |
| Shortcuts | link files | none |

## Safety scan (list-only, nothing extracted)
208 archives. No Windows installers except the official Blender zip. Python/shell scripts appear only inside skill kits already reviewed (fwjelaa and Roblox skill zips: 18 SAFE, 4 CAUTION; make-anim and make-model benign). `core-icon-pack.zip` has a bare `/` root entry, harmless but don't extract it with naive tools. One `.unitypackage` is not a zip (a tar archive). 63 archives contain Lua or rbxm: review scripts before use in a game.

## Rules for using any of this
- Downloads are untrusted data: copy to a new folder first, never run them, open `.blend` files with `--disable-autoexec`.
- Study-only material (`Study Only (do not ship)`, pack-creator models) is for learning construction; our own versions must change the design.
- Large binaries stay out of git; keep an index (this map + inventory) instead.

## How a Claude finds things
1. Read this map. 2. Run `asset_inventory.py` if it's older than a week. 3. For a model or skill, search the vault (`80 - Imported Libraries/00 Index.md`) before downloading anything new.

## Indexes (2026-12-16)
- [UI_ASSET_INDEX.md](UI_ASSET_INDEX.md) - every UI icon, pet/currency/egg pack, button sheet, texture (halftone, stud, weld, universal, sparkle, glimmer), UI kit and style reference, with paths and sizes. Check before making any icon or texture.
- [VAULTS_DIGEST.md](VAULTS_DIGEST.md) - what Roblox Sauce, its backup mirror and the fwjelaa vault teach, with the 20 most useful notes each.
- [COMFYUI_OLLAMA.md](COMFYUI_OLLAMA.md) - what is installed in D:\ComfyUI and D:\Ollama, how to start them, what they are good for, gaps.
