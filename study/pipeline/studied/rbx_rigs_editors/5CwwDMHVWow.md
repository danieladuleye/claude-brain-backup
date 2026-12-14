STUDIED 2026-12-14
# Importing and exporting animations in Moon Animator and Roblox Studio
3:57 long, 30 fps. Quick troubleshooting guide answering how to bring external/Toolbox `.rbxm` animations into Moon Animator and export them back out.

## What the frames show
- **0:00–1:15 (Toolbox / file import):** shows Creator Hub and BTool/Toolbox animation model packs. Warns **"don't put this in plugins folder"** — drag downloaded `.rbxm` animation saves directly into Workspace, grab the `KeyframeSequence` inside, and delete the wrapper junk.
- **1:20–2:20 (Moon Animator import):** open Moon Animator with your character rig -> `File -> Import` -> select the `KeyframeSequence` in Explorer -> choose **`Replace`** (or `Paste`) -> click `OK` to load keyframes onto the rig.
- **2:25–3:45 (export options):** `File -> Export Files` creates an `AnimSaves` `KeyframeSequence` inside the rig in Explorer; right-click it -> `Save/Export -> Save to Roblox` (to get an `AssetId`), or `Save to File` (`.rbxm` for sharing). Also notes searching Toolbox -> `Models` for `"animation"` / `"punch animation"` yields pre-made `KeyframeSequence` models you can drag in and import.

## Technique (my words)
1. **External `.rbxm` animations go into Workspace, never Plugins:** drag the file into Studio, point Moon Animator's `Import` (`Replace`) at the `KeyframeSequence`, and delete the leftover dummy model.
2. **Exporting from Moon Animator is a two-step:** `Export Files` writes the `KeyframeSequence` into `Rig.AnimSaves`; right-click *that* object to `Save to Roblox` or `Save to File`.

## What I take / fix
- Keep this handy when debugging why an animation asset won't load in Moon Animator: you need a `KeyframeSequence` instance inside the place (via `InsertService`/Toolbox model or `.rbxm`), not a published `AnimationId` URL.
