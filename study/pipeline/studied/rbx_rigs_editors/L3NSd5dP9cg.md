STUDIED 2026-12-14
# 3 Moon Animator power tips: Rig CFrame ("second torso"), LookAtPart camera, and Stretch
0:49 long, 30 fps. Rapid-fire 3-tip short showing three hidden Moon Animator features that speed up animating and camera work.

## What the frames show
- **0:04–0:13 (Tip 1 — Rig `CFrame` = "Second Torso"):** clicks the `...` button on the Rig track -> `Edit Item` -> checks **`CFrame`** (`0:06–0:07`), then moves/rotates the whole rig track independently: **"It will work as a Second Torso"** (`0:10–0:11`).
- **0:18–0:31 (Tip 2 — Camera `LookAtPart`):** clicks `...` on `Camera` -> `Edit Item` -> checks **`LookAtPart`** (`0:18–0:19`), adds a keyframe (`0:21`), presses **`7`** (`0:22`), and picks the target part/torso (`0:27`) so the camera automatically tracks the character as it moves.
- **0:36–0:41 (Tip 3 — `Frame -> Stretch...`):** selects all keyframes, opens `Frame -> Stretch...` (`0:36.5`), and changes `Stretch Factor` from `100` to `200` (`0:39`) to double the spacing / slow the whole animation cleanly without dragging keys one by one.

## Technique (my words)
1. **Enable `Rig.CFrame` in `Edit Item`:** gives you a global root layer above `Torso` for leaps, knockbacks, flips, or whole-body bounce without dirtying local torso keys.
2. **Use `Camera.LookAtPart` (`7` -> pick part):** locks camera aim onto a character during fast dashes or flips instead of manually counter-rotating camera CFrames every 5 frames.
3. **Use `Frame -> Stretch...` to retime:** scale timing uniformly (`100` = 1x, `200` = 2x slower, `50` = 2x faster) after blocking poses.

## What I take / fix
- **Turning on `Rig.CFrame` as a "second torso"** cleanly separates world-space travel/knockback from local-space pose animation in Moon Animator.
- **`Frame -> Stretch...`** is the one-click timing fix when a whole combo or walk cycle plays slightly too fast or slow.
