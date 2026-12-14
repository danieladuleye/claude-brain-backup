STUDIED 2026-12-14
# Moon Animator polish: arcs, 6-pose linear blocking, FOV, M-smoothing, and keyframe splitting
6:24 long, 30 fps. Silent on-screen-text breakdown of the author's Moon Animator polish rules (openers, 6-pose anticipation-to-follow-through, camera FOV, and splitting keyframes).

## What the frames show
- **0:00–1:45 (arcs):** replays an aggressive punch animation (`0:00`), pauses on a baseball pitcher clip (`1:06`), and highlights that **"The arm followed a specific ARC — Arcs make movement look smoother"** (`1:16–1:30`).
- **1:57 (the 6-pose linear template):** lists on screen:
  1. `Anticipation`
  2. `drag`
  3. `middle`
  4. `exaggeration`
  5. `more drag`
  6. `follow through`
- **2:10–3:15 (blocking those 6 beats on R6):** shifts torso back and rotates slightly (`2:12` `Anticipation`), swings arm up with torso tilt (`2:37` `Follow through`), and nudges legs/feet slightly on follow-through (`3:13`) so the whole body absorbs momentum.
- **3:40–4:25 (camera FOV & `M` smoothing):** opens `Camera -> Add` (`3:59`), presses `+` or `=` to insert a keyframe (`4:07`), adjusts `FieldOfView`, and notes: **"To make camera buttery smooth, you can select the keyframes and then press M, and do this at least 2–3 times"** (`4:21`).
- **4:34–5:30 (`Splitting`):** shows two identical rigs side-by-side (`4:46`): one left raw, the other smoothed by selecting two keyframes and **splitting** (adding midpoint breakdowns) multiple times (`5:10–5:15` — **"You can select the 2 keyframes and split again if you want it to be smoother, like with cameras"**).

## Technique (my words)
1. **6-beat punch/throw recipe:** `Anticipation -> drag -> middle -> exaggeration -> more drag -> follow through` keeps even simple linear keyframes feeling snappy and weighted.
2. **Multi-pass `M` smoothing on cameras:** hitting `M` once helps, but running it 2–3 times across camera keyframes removes angular cornering.
3. **Splitting keyframes for arcs:** instead of praying easing curves guess an arc, split two poses and pull the midpoint along the curve, then split again if needed.

## What I take / fix
- **6-pose beat list (`Anticipation -> drag -> middle -> exaggeration -> more drag -> follow through`)** is a great sanity checklist whenever a swing or throw feels flat or robotic.
- **Press `+` / `=`** in Moon Animator to drop keyframes quickly without double-clicking parts.
