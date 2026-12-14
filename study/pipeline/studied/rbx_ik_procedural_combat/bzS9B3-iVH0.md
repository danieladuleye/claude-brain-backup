STUDIED 2026-12-14
# R6 sword light attack in Blender: 5-stage melee pacing, `Alt+F` Flip Quat, and arm lag
3:50 long, 30 fps. Blender R6 sword-swing tutorial referencing Elden Ring light-attack footage to block and polish weight, arc, and quaternion continuity.

## What the frames show
- **0:00–0:45 (Elden Ring reference breakdown):** studies a knight light attack (`0:13.5–0:45.0`), calling out the core poses: `1. IDLE`, `2. ANTICIPATION`, `3. STRIKE`, followed by Follow Through and Recovery.
- **0:54–1:25 (Idle & Anticipation):** starts from a color-coded R6 Blender rig (`0:54.0`), twists torso and shoulders back while raising the sword behind the head/back (`1:03.0–1:25.5`) for slow-in windup.
- **1:34–2:19 (Strike arc, Follow Through & `Flip Quat`):** checks swing plane from top view (`Numpad 7`, `1:34.5`), snaps torso and blade across the front (`1:39.0–1:57.0`), extends into Follow Through (`2:06.0`), and uses `Pose -> Flip Quat (Alt+F)` (`2:19.5`) when quaternion interpolation flips a limb the long way around.
- **2:28–3:40 (Secondary motion & torso-lead lag):** keeps the heavy sword arm lagging slightly behind torso rotation during the swing (`3:13.5–3:31.5`), matching the Elden Ring reference timing (`2:42.0–2:51.0`).

## Technique (my words)
1. **Lead melee swings with torso rotation and delay the sword arm:** a heavy weapon trails behind the chest turn by a couple of frames, immediately selling blade weight instead of stiffly rotating the arm and torso together.
2. **Check swing paths from `Numpad 7` (top view):** guarantees clean straight horizontal/diagonal arcs rather than accidental wobble.
3. **Fix backwards 360-degree bone twists with `Pose -> Flip Quat (Alt+F)`:** flips the quaternion sign (`q` -> `-q`) on the offending keyframe so Blender interpolates the shortest rotation path.

## What I take / fix
- **5-stage combat blockout (`Idle -> Anticipation -> Strike -> Follow Through -> Recovery`)** plus `Numpad 7` arc checks and `Alt+F` quaternion cleanup is the exact Blender melee checklist.
- Export sword swings as tight snappy strikes (`Anticipation` held just enough to read, explosive `Strike`, brief `Follow Through` overshoot).
