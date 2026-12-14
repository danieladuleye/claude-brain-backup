STUDIED 2026-12-14
# Fast R6 walk cycle in Moon Animator: seconds mode, onion skin, bob, and foot-slide tuning
10:56 long, 30 fps. Beginner-friendly walk cycle walkthrough covering timing landmarks, opposing arm swing, easing styles, `Repeat`, and syncing root `CFrame` travel so feet don't skate.

## What the frames show
- **0:00–1:30 (setup & stride poses):** sets timeline to 1 second, turns on **Looping**, enables **`Options -> Show Seconds`** (`0.300s` = 300 ms marks), and toggles **`B` (Onion Skin)**. Poses stride A at `0.000s` (leaned slightly forward, one leg forward, one back), then mirrors/swaps legs at `0.300s` and copies `0.000s` (`Shift+C` -> `0.600s` `Shift+V`? / `Ctrl+C` -> `Ctrl+V`).
- **1:43–2:51 (passing lift + torso bob):** at the halfway points (`0.150s` and `0.450s`), raises the swinging leg so the foot clears the ground, and adds a subtle **torso bounce/bob** on each passing step.
- **3:36–5:28 (opposing arms + in-betweens):** keys **inverted arms** (left arm forward when right leg is forward, and vice versa), then adds subtle mid-frame adjustments so the swing isn't stiff.
- **5:51–6:13 (easing test):** tests `Quad InOut` (cartoony/punchy) vs `Back Out` (bouncy/silly) vs `Bounce` (broken/terrible for walks) vs `Linear` (grounded/realistic).
- **6:58–9:30 (making the rig actually walk forward):** extends timeline, selects the 1-cycle keys -> **`Frame -> Repeat`** for a **round integer number of cycles** (warned: non-integer repeats glitch the loop), enables **`Rig.CFrame`**, and keys start -> end world translation while tuning distance until **feet stick to the ground instead of sliding**.
- **9:45–10:30 (speed control):** selects all keyframes -> **`Stretch`** to slow down into a casual NPC stroll (`250` stretch) or speed up (notes fast runs need wider limb extension, not just sped-up walk poses).

## Technique (my words)
1. **0.600s 4-beat R6 walk grid:** `0.000s` Contact A -> `0.150s` Passing A (lift swinging leg + torso bob up) -> `0.300s` Contact B (mirrored) -> `0.450s` Passing B -> `0.600s` Contact A loop.
2. **Eliminate moonwalking by matching `Rig.CFrame` distance to stride length:** preview with `CFrame` enabled and adjust forward distance until the planted foot stays pinned to a baseplate grid tile during stance.
3. **Never speed up a walk into a run:** runs require bigger torso lean and wider arm/leg swing arcs, not just `Stretch = 50`.

## What I take / fix
- **Checking foot placement against baseplate grid lines while tuning `CFrame` travel** is the easiest Moon Animator version of the foot-slide check.
- **Always use whole-number cycle counts in `Frame -> Repeat`** to avoid loop hitches.
