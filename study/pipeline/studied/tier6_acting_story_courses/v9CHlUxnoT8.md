STUDIED 2026-12-14
# Animating Transformations in Style (Morph Principles & Pose Alignment) — `16:37, 23.00 fps, Howard (Animator Guild)`

## What the frames show
- **02:46.1–04:59.0 (`8 Square-to-Circle Morph Variations`):** Studies 8 ways to transition the exact same two keyframes: `#1` direct boring linear morph -> `#2` sweeping scanner edge (`03:19.3`) -> `#3/#4` rotating pivot + **easing (`03:52.5` tear-drop transition)** -> `#5` breaking volume into 4 detached lines -> `#6` shedding corners + scale anticipation -> `#7` **1-frame pop flash (`04:25.8`)** -> **`#8` rotating 3D cube (`04:59.0`)** with slight counter-rotation anticipation, ease-pause to show full cube, exponential speedup + motion blur compensating for `12 fps` twos.
- **05:32.2–08:51.5 (`Anatomy Linking & Devices`):** Aligns silhouettes via shared pose geometry (`human T-pose arms = bird wings/head`, `05:32.2`; diving swimmer arms overhead morphing straight into diving bird `06:03.4–06:30.1`), shows **particle disintegration (`08:18.3` bird dive)**, **hair/cloth cocoons**, trigger-object contact (`water drop/ripple`, `08:51.5`), and **Motion-Linked Morphing (`don't morph standing stiffly—move hero across space while changing`)**.
- **11:04.4–15:30.1 (`Hybrid Planning + Pro Examples`):** Demonstrates his *Sam Kolder* intro sequence (`water droplet -> blooming flower -> bird -> diver`, `11:04.4–12:44.0`) using a **faint transparent target-pose overlay (`12:44.0`) while drawing straight-ahead in between**, avoiding misshapen drift (`11:37.6`); breaks down *Glen Keane's Duet* (`age-up mid-leap`), *Howl's Moving Castle*, *Ponyo* (`13:50.5` close proximity heightening tension), *Transformers*, and monthly challenge winners (`Meru` arm-twisting tree loop `14:23.7` & `Digital Pops` hand-first comedic loss-of-control `15:30.1`).

## Technique (my words)
1. **Morph *through Motion*, never static idle poses (`07:11.8`):** Place Keyframe A and Keyframe B separated across the screen/arc (jumping, diving, spinning, falling) so kinetic momentum disguises intermediate anatomy shifts and amplifies excitement.
2. **Match Limb Geometry Before Tweening (`T-Pose / Dive-Pose` rule):** Find shared silhouette anchors (`arms = wings`, `fingers = branches`, `spine = trunk`) or hide complex swaps behind a spinning cloak/hair/particle burst.
3. **Hybrid Straight-Ahead Over Ghost Target (`12:44.0`):** Pure straight-ahead morphs miss the final on-model proportions; pure pose-to-pose stiffens lines—leave Keyframe B permanently visible at 10–15% opacity on a locked guide layer above while improvising wild straight-ahead shapes toward it.

## What I take / fix
- Always try the `#8` trick (`brief counter-rotation anticipation + 3D volume twist + exponential snap + motion blur`) before settling for a flat 2D linear shape morph.
- Keep final silhouette thumbnail drawings mapped *before* starting frame 1 (`water -> plant -> bird`) so multi-stage sequence morphs connect thematically and spatially.
