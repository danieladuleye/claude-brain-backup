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

## 2D animation (frame by frame, pixel art, cutout and skeletal)
- **The keys make it.** Strong extreme poses matter more than smoothness; if the keys aren't great, it still looks shoddy ([5 tips for 2D game animation](https://gamedeveloper.com/art/5-tips-for-making-great-animations-for-2d-games)).
- **Animate on twos** (one drawing held 2 frames) to get the flow, then add **ones** only for fast actions. Threes suit a choppy or anime feel ([ones, twos, threes](https://publish.obsidian.md/mister-chad/animation/animating+on+the+ones%2C+two%2C+and+threes)).
- **Smear frames**: one or two stretched or multiple-image frames along the motion path replace motion blur on fast swings ([smear frame](https://en.wikipedia.org/wiki/Smear_frame)). Blender Grease Pencil works for this (Sprite Fright).
- **Sprite frame counts** (common practice, not sourced): idle 4–8 frames, walk 8, run 6–8, attack 3–6 (anticipation 1–2, strike 1 with a smear, recovery 2–3), at **8–12 fps** for pixel art or 12–24 fps for HD.
  - Planted feet must not slide. Keep the distance per frame regular ([Cornell game design lecture](https://www.cs.cornell.edu/courses/cs5152/2026sp/lectures/lecture7/slides-07.pdf)).
- **Pixel art specifics:**
  - Keep sub-pixel motion via colour shifts, not moving shapes.
  - Keep silhouettes readable at 1×.
  - Limit the palette.
  - Don't let the outline change thickness between frames (it "boils").
- **Cutout/skeletal 2D (Spine, Unity 2D Animation, Godot Skeleton2D)**:
  - Split the character into parts (cutout) first. Use mesh deformation only as an *extension* where bending is needed; parts handle overlap better ([Godot 2D skeletal deform](https://godotengine.org/article/godot-gets-2d-skeletal-deform)).
  - Bind meshes in the setup pose. Auto-weight, then smooth by hand. Keep vertex counts low, since they are CPU-skinned ([Spine mesh weight workflows](https://esotericsoftware.com/blog/Mesh-weight-workflows)).
  - Overlapping parts (a shirt over the body) need matching vertices and weights where they overlap, so the seams don't split.
  - Use linked meshes and skins for mix-and-match outfits ([Spine mix and match](https://en.esotericsoftware.com/spine-examples-mix-and-match)).
- Same principles as 3D: anticipation, squash and stretch, arcs, overlap. 2D can exaggerate more, because there's no volume to break.
- Our tools: Krita MCP (`animation_contact_sheet`, `for_each_frame`, `slice_sheet`), Blender Grease Pencil, ffmpeg tile for sheets.

## Any rig: Roblox R6/R15, custom creatures, realistic humanoids
- **Retarget rules:**
  - **Matching rest poses**: A-pose to A-pose or T-pose to T-pose. A mismatch is the number-one cause of weird retargets (Rokoko and iClone reports).
  - **Scale and proportion mismatch** breaks more than rotation differences.
  - Keep consistent bone naming and hierarchy, and map bones by tags.
  - Retarget in **local joint space**.
  - **Bake to the target's controls at 60–120 fps**, then clean the curves ([retargeting for marketplace rigs](https://www.tripo3d.ai/blog/explore/animation-retargeting-considerations-for-marketplace-rigs); [Houdini KineFX retarget](https://sidefx.com/docs/houdini/character/kinefx/retargeting.html)).
- **Mocap cleanup:**
  - fix foot slide with foot-lock IK during contacts;
  - fix limb penetration with IK effectors on the target;
  - fingers usually need a manual pass unless both rigs share a template;
  - reduce keys (Blender: Decimate F-curve) and then add the performance back by hand. Raw mocap is floaty, so push the key poses.
- **One mocap clip, many characters**: put per-character tweaks on animation layers (Blender 5.x layered actions).
- **Realistic humanoids:**
  - weight shift before each step;
  - hips lead, with the counter-rotation of shoulders against hips;
  - the head stabilises;
  - realistic timing is slower than stylized, with subtler anticipation.
- **Creatures (quadrupeds, birds, fish):** study reference gait patterns (lateral-sequence walk, pace, gallop, wing beat). Our pet skill already covers these per species.
- **Roblox rigs:** R6 has 6 parts with Motor6D, R15 has 15 parts, and custom rigs use Bones and skinned meshes.
  - Check the new AnimationConstraint joints and Animation Graphs in best practices.
  - Deep reference: vault `80 - Imported Libraries/fwjelaa vault/08 Animation`. It has 131 notes, including retargeting, R15 run key poses, swing biomechanics, timing charts, IK math, a mocap licensing note, and locomotion and melee reference numbers.

## Automatic checks (Claude can verify these numerically)
- Lowest point = 0 on every frame for planted characters.
- Foot slide during contact frames < 5 mm.
- Loop seam: pose difference between first and last frame ≈ 0.
- Anticipation frames ≤ N for player moves; hit stop present.
- Arc smoothness: second difference of the hand/head paths, flagging spikes.
