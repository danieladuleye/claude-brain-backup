STUDIED 2026-12-14
# One-click R15 -> R6 animation converter inside Moon Animator
1:49 long, 30 fps. Short official-style Moon/Megmo Animator demo showing built-in `Presets -> R15 to R6` conversion.

## What the frames show
- **0:00–0:27:** compares matching R15 and R6 dance/emote characters side by side, then opens the Moon/Megmo Animator window.
- **0:31.5–0:58.5:** clicks **`Presets -> R15 to R6`** (`0:36.0`), either pastes an R15 AnimationId or selects an existing `KeyframeSequence` in Explorer (`Use Selection`), and clicks **`Convert R6`** (`0:54.0`) — shows a live dual 3D preview inside the converter modal.
- **1:03–1:34.5:** assigns workspace preview rigs (`Set R15`, `Set R6`) to compare side-by-side (`1:07.5`), also shows converting from **`My Animations`** (`1:12.0`), then chooses **`Save Output`** (writes to `ServerStorage`) or **`Import R6 to Timeline`** (`1:30–1:34.5`) to drop the converted keys straight into the active R6 timeline for manual polish.

## Technique (my words)
1. **Convert inside Moon Animator's `Presets -> R15 to R6` modal** rather than hunting external plugins when adapting R15 emotes/mocap to R6 rigs.
2. **Use `Import R6 to Timeline` instead of publishing raw:** R15->R6 retargeting drops elbow/knee bends onto single R6 limbs, so always import into the timeline and tweak torso lean and arm clipping afterward.

## What I take / fix
- **`Presets -> R15 to R6 -> Import R6 to Timeline`** saves hours when prototyping R6 emotes/combat moves from existing R15 libraries.
