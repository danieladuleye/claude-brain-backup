STUDIED 2026-12-14
# The 3 animation workflows: Straight Ahead, Pose-to-Pose, and Layered (Roblox R6/R15)
4:13 long, 30 fps. Essay/tutorial breaking down Straight Ahead, Pose-to-Pose, and Layered animation workflows, common failure modes, and posing rules for blocky rigs.

## What the frames show
- **0:00–1:30 (Straight Ahead):** explains animating frame 1 -> 2 -> 3 in order; great for short, flowy/organic motion, but warns about hitting **"the wall"** (getting lost mid-action without knowing how to end it) — solved by planning + studying reference first.
- **1:35–2:35 (Pose-to-Pose):** compares it to sculpting (big simple blocks -> medium -> fine detail). Workflow: block key storytelling poses in **Constant (stepped) easing** first so you judge poses without floaty interpolation -> add windup/recoil breakdowns -> switch to Linear/Spline and polish arcs and acceleration (**"if a transition is too linear, add a breakdown; if a punch is weak, exaggerate the extension; if too straight, add an arc"**).
- **2:40–3:40 (Layered + posing rules):** explains animating one layer at a time (e.g., torso first, then arms/legs; or ball bounce first, then travel). Warns it causes **detached limbs and stiff/unappealing poses** unless you follow 6 rig rules:
  1. Don't lift the torso too high (prevents legs detaching from hips);
  2. For low poses, spread feet apart in a **box stance** for a strong base;
  3. Treat the top edge of R6 legs as **knees** and top of arms as **elbows**;
  4. Use arms as **counterbalance**;
  5. Don't pull limbs too far past their joints;
  6. Torso acts as shoulders + hips — extreme limb poses **must bend/twist the torso**.
- **3:45–4:13 (homework):** animate the same 5-second action three times, once with each workflow, using reference/storyboards first.

## Technique (my words)
1. **Block in Constant (Stepped) easing first:** locks your eye onto silhouette, spacing, and timing without getting fooled by automatic linear tweening.
2. **Roblox R6 anatomy hacks:** treat upper leg/arm tops as knees/elbows, keep limbs anchored close to their joints, spread feet into a box base on low crouches, and always drive torso tilt with big limb reaches.
3. **Hybridize workflows:** block key story beats Pose-to-Pose, then run Straight Ahead or Layered for hair/tails/cloth follow-through.

## What I take / fix
- **Constant-easing blocking pass** prevents floaty "Roblox moon-walk" animations — never judge timing in Linear before your key poses read cleanly in Stepped.
- **Never pull R6 limbs away from torso sockets** unless it's a 1-frame smear; keep joints seated and twist the torso instead.
