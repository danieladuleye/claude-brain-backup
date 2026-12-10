---
tags: [animation, study, lesson-review]
status: active
date: 2026-12-09
---

# Animation Study - Tier 1 Foundations (38 videos)

Review status: 28 reviewed from transcript, 4 from one contact sheet only, 6 no usable data (title only). Transcripts were skimmed (head plus middle), not read end to end, so a few details (for example the third spacing method in 6UXjRCORV44) are not captured.

## Rules to apply

1. Pose first, then timing, then spacing, then polish. Pose-to-pose is the default for any action where the end position matters; straight-ahead only for chaotic stuff (fire, smoke, floppy ears, tails).
2. Work in this order: key poses, then breakdowns, then timing, then in-betweens. Fix the timing with the breakdowns before filling the gaps.
3. Ease = bunched frames. Put in-betweens close to the start and end poses and few in the middle. Slow in/out is the spacing, not an extra effect.
4. Cheap ease recipe (Kuzillon): add one frame right after the start pose and one right before the end pose, both almost identical to their neighbours. Four frames can already read as an eased move.
5. Do not ease where it would kill impact: no slow-out into a ground hit or a bullet leaving a gun; do ease the rebound up and the gun lifting.
6. Timing charts (24 fps reference): charts show the relationship between drawings, not direction or speed. Halves give even in-betweens (1, 3, 5, 7 style), favouring one side gives slow in or slow out.
7. In-between order: draw the one the other in-betweens must refer to first (do frame 15 before 17 when 15 is the mid of 13 to 19). Slow-in of 6 frames on twos = about 2 new drawings.
8. Everything alive travels on arcs. Midpoint in-betweens shrink and stiffen shapes; draw the arc first and place drawings on it. In 3D/curves: keep X linear, ease Y to get the arc for free.
9. Squash and stretch scales with softness: more deformation = softer, less = stiffer (water balloon vs bowling ball). Stretch on the fast part, squash on contact, keep volume constant.
10. Overlap and follow-through: a main body stops, the attached thing (tail, hair, cape, ears) keeps going 1 to 2 frames later, base 1 frame behind, tip 2 frames behind. Animate it as a separate pass, often straight-ahead.
11. Follow-through shapes go straight, then C, then S as they settle. Wave principle: S morphs into the opposite Z shape, same volume in every drawing.
12. Hold or favour: spend drawings on the pose that matters and use large gaps where speed is high. For a weapon swing do not draw every angle; a couple of frames reads crunchier than a full sweep.
13. Smear or stretch a fast frame (elongated in-between, wobbly lines) and make the spacing around it clearly larger than the spacing before and after.
14. On ones vs twos vs threes: ones (24 drawings/s) is smoothest, twos (12/s) is the film default, threes and fours read as snappy or limited. Mix: fast hits on ones, slow parts on twos or threes.
15. Keep forms solid: build from spheres, cubes, cylinders; avoid symmetry and twinning (arms and legs doing the same thing); keep volumes and lengths consistent across drawings (check by flipping).
16. Loops: copy the first frame to the end and work on the seam. Anticipation pose and a tiny bounce before the final position add life to small moves.
17. Appeal: vary shapes, play with proportions, keep simple because every detail gets drawn hundreds of times.

## Apply to Roblox

- **Animation Editor / Moon Animator keyframes = key poses.** Pose first on a few keyframes, then set easing per segment. Do not rely on one global ease: pick Cubic/Quad In or Out per move so frames bunch near the ends (rule 3). A linear key for a hit or snap, a slow Out for settling.
- **Hit reaction:** anticipation pose (2 to 4 frames, opposite direction at 60 fps rig time is about 3 to 6 keys), fast snap with a stretched pose, settle with follow-through on the extremities. Remember Roblox rigs can not squash; fake it with a one-key head or torso scale or a posed exaggeration.
- **Jump / land:** arc on HumanoidRootPart or torso (Y eased, X linear). Land = a short down pose then settle; arms and head overshoot one or two keys behind the torso.
- **Idle:** tiny loop, first key copied at end. Offset the head and arms by 1 to 2 keys from the torso so nothing stops at the same time.
- **Run/walk:** see Tier 2 for the cycle. Tier 1 contribution: arms are the follow-through chain, keep the legs on arcs, offset keys instead of mirroring pose-for-pose (avoid twinning).
- **Attack:** wind-up, a very fast swing with 1 to 3 smeared frames (use a trail or a stretched weapon part for the smear), a hold on the contact pose, then slow settle. Gaps big around the smear, tight around the endpoints.
- **Game feel:** hold the contact pose for a few frames (hit pause) rather than easing out; ease out of recovery. Props and accessories (capes, tails, hair) should get their own offset keys.
- Moon Animator can animate Parts/Attachments directly, so cape and tail chains can be keyed straight-ahead as a separate pass over the pose-to-pose body.

## Per video

### Reviewed from transcript

**_SplEuWp0Yw - 12. Appeal - 12 Principles of Animation (Alan Becker)**
Appeal = interesting, not just pretty. Three steps: vary shape language, exaggerate the proportions you care about, keep it simple because each detail is redrawn hundreds of times. Example: turn a generic king into an egg shape.

**0rp3zXBEhCE - SBW Inbetweening and Timing Charts Demo (Toniko Pantoja, 58 min)**
Full demo: time the animation in the timeline, apply a timing chart, use point-to-point technique and flipping to keep drawings consistent. Do the reference drawing first (15 before 17), keep form and arcs, handle two charts in one drawing. Slow-in of 6 frames = 2 new drawings on twos.

**-32EGr19amE - All About Timing Charts for Beginners (NobleFrugal)**
Plot the chart between two keys or key-extreme: 1 to 13 with breakdown 7, then 3 and 5 as halves, giving even spacing. Charts only describe relationships, not speed or direction; the same chart can be a cube moving either way.

**4kS9mKvDk-c - The Animator's Survival Kit: A Valuable Lesson (Into Animation)**
Motivation piece, not technique: Richard Williams was at about 40 with 18 years of experience when he hired Ken Harris and started learning again. Lesson: keep seeking mentors and knowledge, do not settle on a bag of tricks.

**5sn_Gxdox3g - Procreate Dreams frame by frame (James Hance)**
Software workflow: split the track, draw the extremes, add a middle frame in flipbook mode with onion skin, then move the frames closer together near the end to ease in. Add loops by repeating the sequence.

**6UXjRCORV44 - The #1 Animation Principle: How To In-Between (NobleFrugal)**
Timing = when a drawing appears; spacing = where. 24 fps standard. Build ease-in/out by halving the distance repeatedly (1, 7, then 4, then 2, 3 and so on). Three common ways of dividing space (halves, thirds and more) give different amounts of ease; thirds increase the easing.

**7An0jukOkCI - 11. Solid Drawing (Alan Becker)**
Think in volumes (spheres, cubes, cylinders), lines that follow contours, add overlap lines to show surfaces recede, avoid symmetrical lines and twinning in poses. Applies to 3D pose weight and balance too.

**86tqKH3zxuM - The Art of Inbetweening: Timing Charts (Toniko Pantoja)**
Charts as the language between animator and in-betweener. Demonstrates chart types on a bee with three poses (start, breakdown, end): slow in, slow out, even, and so on. Same drawings, different chart, different feel.

**9ytf-Ujpr9g - How to Make Hand-Drawn Animation: Straight-Ahead and Keyframing (MoMA)**
Persistence of vision intro (zoetrope). Straight-ahead vs pose-to-pose on paper with a dragonfly; follow-through on legs; smear on legs when turning; working small makes more drawings in less time.

**Al_k9hmd4ws - Basic Animation from a beginner to a beginner (Bluebiscuits)**
Beginner shortcuts: you do not need great drawing, use a small pull-back and release bounce, shift the object up slightly in the frames before the final position to give a bounce on expression changes or sounds.

**b2c581ioISw - Bouncing Ball Along a Motion Path in Flash (Animation Juice)**
Ball across the screen: use a motion guide, squash on contact, stretch right after, and reduce the squash each bounce because the ball loses energy and momentum. Onion skin for checking arcs.

**C7M75FSwOsg - The 12 Principles of Animation Explained (Draw like a Sir)**
Overview checklist of the 12 principles. Core: overlap is a delay between separately moving parts; follow-through is what keeps moving after the main action stops; same applies to head vs body.

**E-sF_1FgpJw - How to Keyframe Like a Pro (Alex Grigg)**
Process: posing, then timing, then spacing. Key, breakdown (with smear frames for speed), favour the last pose with the final breakdown to show slowing down, then time the scene. Works in any software.

**HOkQYYJsJig - Smoother Animation With Fewer Frames (Kuzillon)**
Same frame count can look smoother depending on placement. Push slow in/out far: put one near-duplicate frame just after the start and one just before the end. A 4-frame version can read as a complete move for fast short actions.

**I1_tZ9LhJD4 - 7. Arcs (Alan Becker)**
Midpoint in-betweens look mechanical and shrink shapes. Draw an arc reference. In 3D keep X constant and ease Y. Arcs apply to landing, shock reaction, a step (body dips and rises on an arc), and a kick.

**-IRHVx5zBD0 - How I approach Dialogue in Animation (Toniko Pantoja)**
Lay out only 3 to 4 storytelling poses first, ignore mouth shapes and timing at the start, then flesh out acting within those poses so it stays controlled instead of constantly moving.

**iWAwfXsYMrA - Richard Williams: Animating Movement (Royal Ocean Film Society)**
Aim for believability, not realism. Character is expressed in action; Williams also used a moving camera in perspective (Roger Rabbit), drawing every frame in perspective.

**JxgmJanVR2U - The best practice for beginning animators (Toniko Pantoja)**
Suggests effects animation (fire, smoke, water, ripples) as an exercise beyond the bouncing ball. Ripple example: one layer per ring, each starting a frame or two later, then merged and duplicated to make rain on a pond.

**KEdcOR179_Q - UNPLUG!**
Short comedic film, transcript is only dialogue. Not instructional.

**Or-5fyMG7ek - How to Animate on Paper for Beginners (Jesse J. Jones)**
Peg bar paper workflow. In-between example: eye closed holds for 3 frames, then 2 in-betweens back to open: first is 50%, the last favours the open pose for a soft ease-out. Spacing chart before drawing.

**QJ6aXaCJu6c - How to Animate on Paper (STICKy MATIONS)**
Light pad as onion skin. Falling ball: drawings spaced further apart each frame = acceleration, stretch as it falls. Applies to all organic movement.

**sKHCl7yoQpE - Inbetweening lesson (Scott T. Petersen)**
How to follow timing charts with flipping rhythm: bend back two top sheets, release, flip the top one, and so on until it becomes automatic. Put the in-between paper on top and flip to compare. Many animators begin as in-betweeners; you must be able to in-between your own work.

**tYc1yUt0IeA - The 12 Principles of Animation Explained (StudioBinder)**
History plus principles. Slow in/out: more in-betweens near start and end, an S-curve for computer animators. Arcs for believable motion; "foundation of fact" quote from Disney.

**uDqjIdI4bF4 - 12 Principles of Animation, Official Full Series (Alan Becker)**
All 12 principles. Squash and stretch amount shows mass; slow in/out by drawing keys, then one in-between, then more only near the extremes; spline curves in 3D. Do not slow-out into a collision.

**v8quCbt4C-c - 4. Straight Ahead & Pose to Pose (Alan Becker)**
Pose-to-pose gives control (decide where they end up from the start); straight-ahead for unpredictable things like fire. Hybrid: pose-to-pose the body, then add floppy ears straight-ahead as a second pass.

**vsZCr0xcke0 - Keep your 2D Animation Consistent and Solid (Toniko Pantoja)**
Three top tips: break complex shapes into primitives, flip constantly to spot issues, use place-and-trace (paste a reference drawing into place and move the head to the centre) to keep heads and forms consistent between drawings.

**wdPbiy-8BRo - PWOW Workshop: Intro to Animation Breakdowns (Toniko Pantoja)**
Same two keys (no cookie, has cookie) can be solved many ways. Breakdown drawing choices define the action: example cross punch with a safe breakdown vs more anticipation. Make a bunch of breakdown options and pick the clearest.

**Xg5Cq5c5gvA - The Bouncing Ball With A Tail (Cullan Sanders)**
Secondary action: the tail follows the ball 1 to 2 frames behind (base 1, tip 2). Overlap shapes go straight, then C, then S. Anchor the tail at one end and let the path lead.

**ynBENQJBQbE - How to Start Animating Your Characters: 4 Principles (BaM Animation)**
Reference the movement, not the images. Rough keys and breakdowns first, adjust timing in the timeline, then polish. To loop, move the beginning frames to the end and work on the seam. Overshoot and easing come after the rough.

### Reviewed from contact sheet only

**0r3d2eMw8Ws - Animation on ONES, TWOS and THREES compared (David Nethery)**
Same Disney rope-spin footage shown at 24 drawings/s (ones), 12 (twos), at 24 fps. Ones is smoothest, twos is still readable; lets you see what you lose. Only on-screen labels, no commentary.

**NilxCCPrYoA - Animation exercises for Beginners level 1 (Marc'll'n)**
Bouncing ball on a drawn arc: stretched in the air near the ground, squashed flat at contact, hops get smaller each time with spacing marks on the arc.

**vbbnXqwDuQU - pendulum, bouncing ball, flour sack, waving flag 2D**
Student exercise reel: a pendulum swinging with a shadow and a bouncing ball that stretches before landing. Nothing instructional.

**VMr5p3iWW4Q - Flour Sack Animation Assignment (T-Pac)**
Student flour sack shot (sack peeking around a box). Only a few frames reviewed; no technique narration.

### No data (title only)

- **gmOiTG8CUe0 - Animator's Survival Kit logo in 4k**: logo animation, no narration, not viewed.
- **H6zogr_1NsM - Traditional 2D Hand Drawn Morph Animation**: 15 s showreel clip, not viewed.
- **-Kd0XVB8zkI - Animator's Survival Kit Animated (Richard Williams)**: no usable transcript, not viewed.
- **SNI3cW0z-GI - 2D animation exercises #2: bouncing ball with tail**: 11 s student clip, no transcript, not viewed.
- **vRAF-bqPtjA - Animator's survival kit lessons that I studied**: 40 s student clip, no transcript, not viewed.
- **KEdcOR179_Q** is listed above as dialogue-only; counted here as no instructional data.
