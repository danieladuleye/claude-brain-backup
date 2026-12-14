STUDIED 2026-12-14
# Manual linear-keyframe smear & spacing trick in Moon Animator (vs easing presets)
0:29 long, 30 fps. Short Moon Animator comparison showing when hand-placed Linear keyframes with smears beat built-in easing styles.

## What the frames show
- **0:00–0:03:** demonstrates a standard arm swing using Moon Animator's easing styles (`Normally, Easing Styles Make Animations Better`).
- **0:03.5–0:06.5:** switches to **"But in Some Cases, Linear is Better to use"** and previews a super snappy arm swing/punch built strictly with Linear keys.
- **0:07.0–0:24.5 (exact beat breakdown on timeline):**
  - `0:07.5` (`Smear`): stretches/snaps the arm forward 1 frame;
  - `0:08.5` (`Forward`) -> `0:10.5` (`Forward More`): tight 2-step deceleration into extension;
  - `0:12.5` (`Middle`): holds/peaks;
  - `0:14.0` (`Smear Back`) -> `0:16.0` (`Move Back`): 1-frame return smear + ease back;
  - `0:18.0` (`Smear Forward`) -> `0:20.0` (`Move Forward`) -> `0:22.5` (`End Keyframe`) -> `0:23.5` (`A tiny bit forward`): micro-overshoot settle at the very end.

## Technique (my words)
1. **Manual spacing > easing presets for snappy strikes:** when a punch or flick needs an instant snap without rubber-banding, keep keys on **Linear** and control acceleration directly with **1-frame Smear jumps + tight deceleration keys + a tiny 1-frame overshoot at the end**.
2. **Symmetric smear-and-settle:** `Smear -> Forward -> Forward More -> Middle -> Smear Back -> Move Back -> End + tiny settle`.

## What I take / fix
- **Micro-overshoot ("A tiny bit forward" at `0:23.5`)** after a linear stop keeps a punch from feeling abruptly dead without needing Elastic/Back easing curves.
