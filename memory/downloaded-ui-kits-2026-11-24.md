---
name: downloaded-ui-kits-2026-11-24
description: Daniel's Downloads holds 14 free UI/system kits (mostly UIverse) plus a decompiled Throw Food For Animals place; scanned with lune 2026-11-24, safety verdict per file.
metadata:
  type: reference
---

Daniel downloaded these on 2026-11-24 to use for UI and systems (`C:\Users\Eriol\Downloads`). Scanned without opening Studio, via lune (`~/.rokit/tool-storage/lune-org/lune/0.10.5/lune.exe`; the `lune` shim needs a rokit project). Scan scripts were in the session scratchpad, so they may be gone.

**Clean.** No remote code, no webhooks, no getfenv or loadstring, and the only network use is DataStore and JSON:
- Shop Index UI, Square Shine Button, Roll Animation & Reward Reveal Kit
- UIverse Main Menu, Limited Store, Skill Tree, Top Donators, Nametag Kit
- UIverse Steal Egg UI Kit (x2), Ready to Use HUD Kit (x2), Christmas UI Kit
- The HUD Kit is LIVE, StudAnimalPack_100 (no scripts), UGG Gun System.rbxl (32 scripts, nothing risky)

**Caution:**
- **UIverse Admin V1** bundles HD Admin. Its Loader `require`s a MainModule by asset id and falls back to `InsertService:LoadAsset(857927023)`, which is remote code that can change after you ship. It also posts the game id to charts.nanoblox.com. Verify the id is the official HD Admin one before using it; we already have owner `!reset` and `!tutorial`, so the UI alone may be enough.
- **Throw Food For Animal Fully Scripted V2.rbxl** (792 scripts, 140k lines): decompiler-style names (`v3`, `p5`) and a `UserGenerated` folder, which is almost certainly a leaked copy of the real game. No backdoor was found, but publishing its code or assets risks DMCA and moderation. **Study only, never ship from it.**

UIverse kits ship numbered "drag into X then Ungroup" folders. Port them the serialise-and-rebuild way ([[cross-place-gui-transfer]]), restyle to his style, and keep scripts in human style ([[human-code-style]]).

**Monster prompts (also in Downloads, 2026-11-24):** `voxel-monster-image-prompt.txt` (makes the AI reference image), `monster-model-build-prompt.txt` (image to a Blender model) and `monster-prompt-guide.txt` (the "Hexmoon Runewolf" template). Daniel isn't convinced by their results. Worth keeping: a W/H/D ratio, colour roles as hex codes, at most 5-6 hero features, a clean front, silhouette first, then render, compare and fix. Why they disappoint as GAME assets:
- They target a showcase render (grey grid floor, bloom) and say "never export to Roblox".
- No triangle budget, UVs, rig or skinning, so random decimated facets deform badly once rigged.
- Blender Emission plus bloom doesn't carry into Roblox (needs Neon or a SurfaceAppearance emissive).
- The two files contradict each other (subdivided spheres vs "never subdivision").
- A single 3/4 AI image instead of an orthographic front/side/back sheet.
- Creature pets only, useless for humanoid anime characters.
Prefer our blender skills (blockout, `concept-target-visual-gate`, `blender-asset-qa`, rigging and export skills) and borrow only the blueprint discipline.
