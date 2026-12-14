STUDIED 2026-12-14
# Converting R15 Roblox animations to R6 using Animation Converter plugin
1:31 long, 30 fps. Silent on-screen text guide showing how to convert an existing R15 animation AssetId into an R6 animation automatically.

## What the frames show
- **0:00–0:04.5:** split-screen comparison of an `R15 Example` dance/emote side-by-side with the converted `R6 Example` result.
- **0:09.0:** introduces **Drone's Public Plugins -> Animation Converter** (`ID 4417977954`).
- **0:13.5–0:31.5:** acquires an R15 animation (`R15 Dance Animation` from Toolbox or saved in Studio Animation Editor -> `Successfully submitted` -> copies the R15 AssetId).
- **0:40.5–0:45.0:** opens the **Animation Converter** plugin window (`R15` -> `R6`), pastes the R15 ID (`94676693337162`), and clicks convert.
- **0:49.5–1:07.5:** finds the newly generated converted R6 animation rig/save in Workspace, publishes it via `Save to Roblox` (`My Converted R6 Animation`), and plays the converted R6 result.

## Technique (my words)
1. **Use Animation Converter (`4417977954`) instead of re-keying R15 assets by hand** when adapting Toolbox/catalog R15 emotes or mocap onto an R6 game.
2. **Pipeline:** obtain R15 AnimationId -> paste into Animation Converter (`R15 -> R6`) -> re-publish the generated R6 `KeyframeSequence` to your group/account.

## What I take / fix
- Useful shortcut when grabbing R15 Mixamo imports or Roblox catalog dances and needing an instant R6 baseline to polish afterward.
