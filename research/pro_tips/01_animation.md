---
tags: [pro-tips, animation, game-feel]
status: findings
date: 2026-12-15
---
# Animation: pro workflow and game-specific tricks

## Workflow (film and game animators agree)
1. **Reference first.** Film yourself or find footage. Thumbnail the key poses before touching the rig.
2. **Block in STEPPED.** Key poses only, with no in-betweens interpolated. Juniors spline too early (Hjalti Hjalmarsson, Blender Studio).
3. **Blocking plus.** Keep adding breakdowns, entry/exit poses and favouring poses while still stepped. Judge timing and energy at real speed.
4. **Key every control on every pose, even holds.** This stops key drift when you spline ([Navone, Splinophilia](http://www.navone.org/HTML/Tutorial_Splines2_3.htm)).
5. **Spline in chunks** of 15–30 frames from the start. Leave stepped mode via **flat tangents**; auto tangents water down the timing.
6. **Polish arcs on purpose.** Step through the head and hand paths frame by frame. Fix spacing by **moving existing keys a pixel at a time, not adding keys** ([AnimSchool](https://blog.animschool.edu/2025/08/22/blocking-plus-workflow-breakdowns/)).
7. Add "performance texture" (small shakes and settles) during blocking so it survives to the final pass (Keith Lango).

## Game-specific rules (these differ from film)
- **Anticipation competes with responsiveness.** Keep the windup short. Even **one frame of anticipation** improves readability (GDC, 2D fighters). Enemy attacks get **long** telegraphs; the player's attacks get **short** ones.
- **Follow-through can be long, but hand back control early.** Let the player cancel on a set frame while the tail keeps playing ([12 principles in games](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)).
- **Crossfades eat anticipation.** A long blend hides the windup, so blend into attacks in 0.05–0.1 s.
- **Floaty usually means timing, not physics.** Shorten input → visible response and impact → recovery.
- **Hit stop:** freeze the attacker and target for a few frames on contact. Match the reaction to the hit's direction and strength and to the target's size.
- **The pose holds on the hit.** One Roblox reviewer: "the strike should stay for a bit, otherwise it feels weak". **Slow the whole move slightly** when the weapon is heavy.
- **Secondary motion goes procedural:** capes, hair and fat are handled by engine physics or springs, not keys ([common mistakes](https://www.gamedeveloper.com/programming/common-mistakes-in-game-animation)).
- **Readability:** state, hitbox and timing must read at small on-screen size. Silhouette test: the key poses should read as solid black shapes.
- Feedback on hit: briefly flash the target's colour or material as the strike lands.

## Locomotion, root motion and feet
- **Hybrid:** use in-place clips for core locomotion (code moves the character) and **root motion for moves that relocate the body** (lunges, dashes, vaults).
- Foot sliding happens when root velocity and foot contact disagree. A planted foot must not slide; a hard contact lasts about **3 frames**. Fix: lock feet during contact, and match root speed to stride length × cadence.
- Turn in place by blending several turn clips (0–180°) instead of rotating the root under a planted foot.
- Our pet rules already cover this: FK walk, legs straight while planted, the lower joint folds only in the air, lowest point = 0 on every frame.

## Roblox specifics
- **Priority before weight.** `AnimationPriority` (Core < Idle < Movement < Action...). Weight only blends tracks *of the same priority*. If an animation looks fine in the editor but broken in game, check priorities first ([priority guide](https://devforum.roblox.com/t/animation-priority-guide-fix-for-your-animations/4597074)).
- Moon Animator is fine for simple work; Blender (aeresei R6 rig, our `blender-r6-animation` skill) for serious work. Export with Action priority for attacks.
- Combat starter: a 4–5 hit combo with knockback on the last hit, then iterate ([smooth combat](https://devforum.roblox.com/t/how-to-make-a-smooth-combat-system/1640766)).
- Check the Animation Graphs and AnimationConstraint joint upgrade in Roblox best practices; they replace Motor6D C0/C1 edits.

## Automatic checks (Claude can verify these numerically)
- Lowest point = 0 on every frame for planted characters.
- Foot slide during contact frames < 5 mm.
- Loop seam: pose difference between first and last frame ≈ 0.
- Anticipation frames ≤ N for player moves; hit stop present.
- Arc smoothness: second difference of the hand/head paths, flagging spikes.
