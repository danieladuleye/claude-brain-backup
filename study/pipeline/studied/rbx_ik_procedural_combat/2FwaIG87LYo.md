STUDIED 2026-12-14
# M1 combat combo grammar: 4 core poses (Idle, Wind-up, Hit, Recoil), speed scaling, and clip splitting
2:06 long, 30 fps. Punchy Moon Animator combat lesson (`Academy 79`) breaking down how to block, time, split, and reference-check a multi-hit M1 melee combo.

## What the frames show
- **0:00–0:27 (the 4 M1 core poses + rules):**
  1. `Idle` (default guard/stance — *"match whether your hit goes up or down"*);
  2. `Wind up` (twist torso *opposite* the attack direction);
  3. `Hit` (full extended strike — *"when animating torso, only animate rotation and up/down unless scripter says otherwise"*);
  4. `Recoil` (decelerate/snap back opposite the strike, or follow through past it).
  - Notes **`Meh Pose` checklist (`0:31.5`)**: limbs/torso not fully extended, torso not twisted enough into the punch, off-hand unclear, head staring at the floor.
- **0:40.5–1:25.5 (combo blocking & splitting for scripters):** blocks all M1 hits back-to-back on one timeline keeping **each hit the same frame count**, uses **key `3` / Stretch Factor** (`0:45.0`) to tune overall speed, mirrors/pastes later hits, then splits each hit cleanly: key the frame right before the next hit's idle -> delete the other hits -> `Save As` (`Hit1`, `Hit2`, ...) -> press **`5`** to export into `AnimSaves` -> undo -> repeat, then select all `KeyframeSequence`s and `Save to File` (`1:25.5`).
- **1:43.5–1:57.0 (real-world fight references):** emphasizes using martial arts breakdowns (boxing jabs, HEMA cuts, tornado kicks) rather than guessing poses from memory.

## Technique (my words)
1. **4-pose M1 loop:** `Idle -> Wind-up -> Hit -> Recoil`, exaggerated for silhouette first (never leave the off-hand dangling or head looking down).
2. **Don't translate root X/Z on torso in M1s unless requested:** let combat scripts handle dash lunges while torso animation only rotates and bobs Y.
3. **Author combo end-to-end, then slice:** keeps combo flow consistent before exporting separate `Hit1/Hit2/Hit3` `KeyframeSequence`s (`5`).

## What I take / fix
- **The 4-item `Meh Pose` audit (`0:31.5`)** — check extension, torso twist, off-hand pose, and eye-line on every melee strike.
- **Keep torso horizontal translation clean** unless the scripter explicitly expects root-motion attacks.
