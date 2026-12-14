STUDIED 2026-12-14
# Full 1-handed & 2-handed R6 sword slash in Moon Animator 2: Easy Weld, 5-frame blocking, and eye-line
24:36 long, 30 fps. Thorough Moon Animator sword-slash tutorial covering weapon rigging, layered limb passes (`Torso -> Head -> Sword Arm -> Sword -> Off-hand -> Legs`), and 2-hand grip cleanup.

## What the frames show
- **0:00–2:45 (sword rigging via `Easy Weld`):** creates an invisible `Handle` part (`Increment = 0`) around the grip, groups into `Sword`, selects `Sword` -> `Ctrl` + `Handle` -> **`Easy Weld` (`Animatable` checked, `Join in Place`)**, parents `Sword` inside the character rig, and welds **`Right Arm -> Ctrl + Handle`** in that exact order (`Animatable`, `Join in Place`).
- **3:04–9:50 (Torso first, 5-frame spacing + `B` Ghost Rig):** blocks every 5 frames (`0 -> 5 -> 10` wind-up twist -> `15` shoulder-tilt weight-shift midpoint -> `20` snappy slash snap -> `25` follow-through -> `30 -> 35` overshoot/rebound bounce), then switches **`R` (Move)** to add forward lunge translation on the slash and **`+`/`=`** for snappy 1-frame strike transitions.
- **10:34–12:04 (Head eye-line rule):** keeps the head **locked on the target opponent** throughout the wind-up pullback (`11:19.5`) and snaps head tilt only at the exact frame the shoulders reverse (`12:04.5`).
- **12:54–17:30 (Sword arm + Sword rotation + Off-hand counterbalance):** raises sword to apex at frame `15`, snaps through target at `20`, tweaks `Handle` rotation per arm keyframe so the blade doesn't hang awkwardly, and uses the left arm for guard -> thrown-back counterbalance (`16:43.5`).
- **18:18–21:22 (R6 Legs with Ghost Rig):** keeps planted feet fixed on the ground via `B` Ghost Rig while taking one quick in-place lunge step (`19:03.0` step -> `20:33.0` wide planted stance); accepts tiny studio foot slide since it's a combat swing, not a walk. Uses **Time Stretch (`115%`)** (`21:22.5`) to give heavy blade weight.
- **22:07–24:27 (2-handed conversion):** deletes left-arm keys, tracks the left hand onto the handle across every wind-up/slash/follow-through frame (`22:52.5`), letting the off-hand leave the hilt naturally on recovery.

## Technique (my words)
1. **Strict `Easy Weld` order:** `WeaponParts -> Handle` (or `Sword -> Handle`), then `Right Arm -> Handle`, both `Animatable + Join in Place`.
2. **Eyes stay on target during wind-up:** turning the head away with the shoulders kills combat readability; counter-rotate the head to stare at the target until the strike commits.
3. **Key the weapon `Handle` on every arm keyframe** so the blade angle follows wrist momentum cleanly.

## What I take / fix
- **Counter-rotating the head to lock onto the target during wind-up** is a huge polish upgrade over moving torso+head as one rigid block.
- **115% global stretch after blocking** easily adds greatsword weight without re-keying every pose.
