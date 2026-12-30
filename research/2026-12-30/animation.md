# Animation 2D/3D (2026-12-30)

## Core principles (apply everywhere)
12 principles: squash & stretch, anticipation, staging, straight-ahead vs pose-to-pose, follow-through/overlap, slow in/out, arcs, secondary action, timing, exaggeration, solid drawing, appeal.
Game-specific: responsiveness beats realism - anticipation on player actions short (0-3 frames), keep it on enemy attacks (telegraph 10-30 frames).

## Workflow
Blocking (key poses, stepped) -> breakdowns -> spline/polish (curves, overlap, arcs) -> polish (holds, contact, noise).
- Keys on 2s/4s for stylized snap; moving holds instead of dead holds (tiny drift).
- Offset limbs 1-3 frames for overlap; root/hips lead, extremities follow.
- Check arcs with motion trails; check silhouette in flat black.

## Numeric timings (30 fps)
- Walk cycle 24-32 frames (stylized 20-24); run 14-20; idle 60-120 looping.
- Light attack: windup 3-6, active 2-4, recovery 8-15. Heavy: windup 12-20.
- Hit reaction 8-15 frames; hitstop 2-6 frames (50-100 ms) sells impact.
- Jump: anticipation 3-5, airborne driven by physics, land squash 3-6.

## Roblox specifics
- Tools: Animation Editor (built-in, now with curve editor), Moon Animator 2 (plugin, cameras/props/lights, easing), Blender -> FBX import for R15/rigs.
- AnimationPriority: Core < Idle < Movement < Action(1-4); weight/blend with AdjustWeight or Animation Graphs (newer; check best practices).
- Loop idle/run; leave actions non-loop; use KeyframeMarkers (GetMarkerReachedSignal) to sync VFX/SFX/hitboxes.
- Upload under group if game is group-owned or animations will not play.

## 2D (Spine/sprites)
- Spine: bones + meshes + weights; use IK and path constraints; skins for variants; export JSON/binary + atlas.
- Sprite frame counts: run 6-8, idle 4-6, attack 4-8 at 12 fps; smear frames for fast swings.

## Links
- https://devforum.roblox.com/t/getting-started-with-moon-animator-2-unofficial/476330 - Moon Animator 2 starter guide.
- https://devforum.roblox.com/t/jespones-guide-to-animations/225752 - 12 principles + easing in Roblox Studio.
- https://create.roblox.com/docs/animation - official Roblox animation docs (editor, priorities, events).
- https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation - principles summary.
- https://www.youtube.com/@AlanBeckerTutorials - 12 principles video series (2D, applies to 3D).
- http://esotericsoftware.com/spine-user-guide - Spine official user guide.
- https://www.gameanim.com/ - Jonathan Cooper (Game Anim book/blog): game-specific animation rules.
- https://docs.blender.org/manual/en/latest/animation/ - Blender animation, graph editor, NLA.
