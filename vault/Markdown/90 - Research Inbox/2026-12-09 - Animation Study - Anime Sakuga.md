---
tags: [animation, study, lesson-review]
status: active
date: 2026-12-09
---

# Animation Study - Anime Sakuga tier (tier3_anime_sakuga, 42 videos)

Source: `D:\Assets\05 Guides and Research\Animation Study\studied\tier3_anime_sakuga\`.
Method: 13 videos had a transcript (read in part); 29 had none, so I looked at 1 or 2 contact sheets each (a sheet covers only about 4.5s of footage, so those notes are partial and titles are inferred from on-screen text). No info.json titles exist for this tier except via the transcripts/captions.

Reviewed from transcript: 13. Sheets only: 29. No data: 0.

## (a) Rules to apply

1. Impact frame: 1-2 frames (about 0.03-0.08s) of a stylized, high-contrast frame (black with white scratch lines, or inverted colours) exactly on contact, then straight into the debris burst. Seen in a rough where a black scratch-line frame sits 0.5s in, right before the debris explodes.
2. Hold, then release. Anticipation hold on the wind-up pose, then the hit frames come with almost no in-betweens. Impact feels strong because of the contrast in spacing, not the number of drawings.
3. Vary timing inside one move. Dong Chang's example: wind-up on 3s (8 fps), faster section on 2s (12 fps), peak frames on 1s or consecutive extremes with no in-between (his A8-A10 are back to back), then ease out. Anime default is 2s, big moments get 1s.
4. Fewer, more extreme drawings (Kanada style): aggressive pose, strong perspective, big foreshortening, instead of smooth even in-betweening.
5. Smears: stretch/morph the limb or weapon along its path for 1-3 frames instead of in-betweens. Spiky for hard hits, wobbly for loose ones.
6. Cubic debris: debris as chunky angular cubes, not realistic fragments. "Yutapon cubes" are timing-driven (hold, then release); plain cubic debris just flies everywhere.
7. Treat the camera as a performer (sakuga track-up/track-back): pull out on the wind-up to reveal the body, push tight onto the projectile on release, then track it away. Camera move is keyed to the pose beats, not a generic move.
8. Speed ramp: slow down briefly then resume speed (seen as a "character slows then resumes" note on a fight clip). Use ramps to sell weight.
9. Split layers when things detach: once the ball/projectile leaves the hand it goes on its own layer (B) so it gets its own timing and path.
10. Spend frames where it matters: static poses + camera moves + parallax + looped cycles on filler shots; full animation on the fight beats.
11. Use real reference (pitcher footage, tricking/martial arts clips) for the rough; limbs in the air act as counterweights that carry the body's momentum through the throw.
12. Telegraph with a close-up of the eye/face before a big hit (Umakoshi-eye) or a flash of the weapon, then cut to the wide for the hit.
13. Flat/shadowless shading (kagenashi) frees the animator to push movement; for a game, flat readable colour on fast-moving rigs beats detailed shading.
14. Pipeline order: layout/blockout, rough key poses, tie-down (clean on-model poses), then in-betweens. Fix poses and timing before polishing.
15. Effects (lightning, aura, impact) are drawn with zig-zag, irregular, non-looping shapes; avoid smooth symmetrical VFX.

## (b) Apply to Roblox

- Rig and tools: Moon Animator or the built-in Animation Editor on an R15/blocky rig; Blender with a Roblox armature for heavy poses. Key extremes first, polish later.
- "On 2s/3s" look: Roblox animations play at up to 60 fps. For a stepped anime feel use Constant (stepped) interpolation on the key poses in Moon Animator / Animation Editor and key every 3-5 frames, then add 1-frame extremes at the hit.
- Impact frame (client): spawn a full-screen Frame (or ColorCorrectionEffect with Saturation -1, Contrast high, Brightness up) for 1-2 frames, plus an ImageLabel of radial scratch lines, then destroy it. Drive it from an animation marker.
- Hitstop (server+client): on the hit marker set both attacker and victim `AnimationTrack:AdjustSpeed(0)` for 3-6 frames (0.05-0.10s), then restore. Shake the victim more than the attacker.
- Debris: ParticleEmitter with a plain square/cube texture, `Emit(n)` at the hit, or short-lived anchored Parts tweened outward and cleaned with Debris. Hold a beat, then release (delay the emit by 1-2 frames after the freeze).
- Smear: 1-2 frame scale-stretched mesh/trail (Beam or Trail on the weapon) aligned to velocity; do not keep it on for the whole swing.
- Camera: script the camera as a performer: FOV pull (70 to 78) on the wind-up, push (to 60) on release, CFrame offset shake with decay 0.15-0.3s. Use TweenService, not instant sets.
- Speed ramp: `track:AdjustSpeed()` ramps (0.3 on anticipation, 1.5 on strike) from marker events via `GetMarkerReachedSignal`.

## (c) Per video

### Transcript-reviewed

06HpVWJ6Iqk — RJ Animations Too: colours used in genga (key) drawings [transcript]
Black = outline, blue lines = shadow boundaries, red lines = highlight boundaries; light-blue/yellow fills mark shadow/highlight zones; white or light yellow for the rest so it separates from the background. Studio-specific variations (separate shadow colours for hair/skin/clothes). Takeaway: colour-code your keyframes so the colourist/cleaner knows intent; maps to labelling key poses in your rig timeline.

2Gklh2Z3p78 — Dong Chang: what a 2nd key animator does [transcript]
Pipeline: layout, rough genga, director draw-over, tie-down (genga), cleanup + in-between (douga). Japanese animators are layout artists first. Second key = putting roughs on model. Useful as a staged-review workflow: blockout pose, review, clean-up pose.

7jmrUpEFpRc — Dong Chang: how to animate in Clip Studio Paint (head turn, 4 drawings) [transcript, first part read]
Setup (EX version for the frame limit), rough, tie-down, in-between and clean-up, colour, export. 24 fps timeline, head turn with only 4 drawings exposed. Lesson: a head turn reads with very few drawings if the arc and timing are right.

8tDcizzdN4g — Dong Chang: 2D animation software comparison [transcript, first part read]
Clip Studio Paint, OpenToonz, Krita, TVPaint, Toon Boom Harmony, Adobe Animate on the same scene; CSP dominant in Japan for layout/rough. Low value for Roblox, except Krita/OpenToonz are free tools for drawing smear/VFX frames.

AtJ38axsaTo — Dong Chang: Sakuga track-up/track-back (TU/TB) [transcript, most read]
Hand-animating the camera move: plan start/end framing, then draw each pose at a different scale. Beats: neutral tight face, pull back on anticipation, push in on the ball as it is thrown, tight on the ball as it flies away. Timing: first half on 3s (2,3,2,1 in-betweens), then 2s as pace rises, 0 in-betweens on peak drawings, 2 in-betweens as camera pulls away. Foreshorten the throwing arm and use the raised leg as counterweight. This is the best camera-as-animation lesson in the tier.

D0tux0QoeUE — Dong Chang: how anime is made [transcript, intro read]
Planning, script, design, storyboards, layout, genga, douga, backgrounds, 3DCG, compositing, editing, audio. Context only; the layout-before-animation point is worth keeping (plan camera and character position first).

Q-KSts1WAXE — Dong Chang: tips for drawing genga / tie-down [transcript, intro read]
Genga is the step between rough and cleanup: put the acting on model, using the timesheet and director notes. Process point: keep the acting from the roughs, fix proportions.

cob2P5UJ5B4 — Dong Chang: timesheets / exposure sheets [transcript, intro read]
How to write camera moves (pans, skip pans, memory pans, track up/back, quick track, follow, slide) on a timesheet; 24 frames per second block, key drawings circled, in-betweens as dashes. Useful mental model for a per-frame action list (frame, pose, camera move).

iMV9Tlpo1wY — SinChi: 12 anime techniques [transcript, read]
Impact frames (black/white or colour, a few ms, sometimes many), Kutsuna lightning (zig-zag), smears (spiky Nakamura vs wobbly Tanzard), cubic debris, Yutapon cubes (hold and release timing), rotoscoping, Kanada style (fewer drawings, aggressive poses/perspective), background animation, Itano circus (many projectiles with trails), character acting, kagenashi (no shadows), Ebata walk (bouncy angular walk with hand swing), Umakoshi eye (eye zoom before a charged hit), timing (ones=24 fps, twos=12, threes=8; big moments get more frames), Obari punch (exaggerated perspective punch). Highest-density source in this tier; most of the rules above come from it.

iOB7t6KtIFE — Dong Chang: how to draw genga [transcript, read]
Rough, then director draw-overs in different paper colours (pink, blue, yellow, green) for increasing seniority, then tie-down. Lesson: iterate in layers of review and keep the same character on model; useful for a review checklist.

mR7FJ8wxn7U — Dong Chang: Clip Studio Paint complete animating workflow [transcript, intro read]
Sponsored 44-minute walkthrough: set up 1920x1080 at 24 fps, rough, tie-down, cleanup, in-between, cel paint, export. Mostly software workflow.

rXFvmRMQiMw — Spywi's Mind Palace: shortcuts anime uses (static + camera + overlays) [transcript, read]
Static images with camera moves, parallax, scrolling, looping effects, wind/rain/hair overlays to fake motion; balance with fluid animation for fights. Direct game rule: animate the beats that matter and fake the rest with camera and overlays.

s1yY4Z27dHs — Dong Chang: animating a NegaPosi Angler shot start to finish [transcript, intro read]
Storyboard (econte) first, act out the scene before drawing, gesture drawing, then rough to tie-down. Lesson: act it out and shoot reference before keying.

### Sheets only

-IWSJamdVp4 — (title inferred) 2D character colour/lighting tutorial [sheets: 2]
Opens with a "there is a big difference" title over a finished stylized character on a train; mid-video is Clip Studio colour work on a blue-tinted base then a yellow shift. Teaches colour flatting and tint variants; low relevance.

0VmpeKf8dDM — (title inferred) Cleanup/in-betweening tutorial using a Lion King cub [sheets: 2]
Presenter with "CLEANUP" then "FIX THE ROUGH" cards; Disney-style cleanup of a rough. Rule: fix structure in the rough, do not carry roughness into cleanup.

0hctRBEPjAo — (title inferred) Animator Guild "Sakuga Studies": Yutaka Nakamura breakdown (FMA Brotherhood OP2 clip) [sheets: 2]
Presenter overlay with frame-by-frame breakdown in a timeline: heavy smear lines, effects drawn as spiky shapes, coloured highlight overlay on a mech. Study of how Nakamura builds an effect out of a few harsh drawings.

2nAga9s8aRg — (title inferred) Animator Guild Nakamura breakdown, part 2 [sheets: 2]
Surfer on a wave drawn in a few magenta drawings of dense sweeping lines; shows how motion lines carry the shape with very few frames.

44CJdqTjnqM — (title inferred) How to clean up and colour your animations (One Piece Nami example) [sheets: 1]
Title card then keyframe clean-up and flat colouring workflow. Low relevance for Roblox.

C-XJx5zp4P8 — (title inferred) Yutaka Nakamura sakuga compilation, 4K [sheets: 1]
Title card then a rapid montage (358s, 102 cuts, 81% moving). Reference reel for effects timing; needs a full watch for details.

C09ZMD9_D9I — (title inferred) rough parkour run/jump to a dust puff [sheets: 1]
Black lead-in, a low-angle run, jump away from camera, dust poof on the ground then an extreme long shot. Short clip (23s). Good staging reference: low-angle shot with the camera on the foot at take-off.

CtO_XE2Nrho — (title inferred) rough action cut with a sword and shattered buildings [sheets: 1]
Blue-line rough: head close-up, sword swing, character thrown across a building with dense small debris. Debris size scales with distance and the character gets tiny in frame.

EMsX-mj_8ZA — (title inferred) Animator Guild lesson (intro card only) [sheets: 1]
Only the Animator Guild logo seen; content not verified.

F4Z2DpUveUw — (title inferred) key poses study with Flipaclip [sheets: 1]
A martial arts move shown in colour and then as red key poses on white ("Key Poses"). Three key poses are enough to describe a forearm-block to strike.

IlSRyPgceAo — (title inferred) timing/spacing tips with a fighter character [sheets: 1]
Overlay "1. TIMING SPACING", note on screen: "character then slows down then resumes normal speed", i.e. speed ramp. Fighter charges a fist with a glow then holds the pose.

JzWZGVfn9nM — (title inferred) My Hero Academia style layout/rough [sheets: 1]
Burst-line frame, then Deku running in the camera with strong speed lines, then thrown across debris; speed lines and burst frame lead the cut.

LYXRGBOSSPI — (title inferred) very long Clip Studio rough/tie-down session (9350s) [sheets: 1]
Zoomed-in foot drawing and a rough with a timesheet in view. Real-time workflow; low value per minute.

Qa0U194FHPo — (title inferred) Jujutsu Kaisen genga/rough pages with timing numbers [sheets: 1]
Frames with A/B cel numbers, colour-coded shadow/highlight lines, a camera move from low angle to face; shows that keys are numbered and every drawing has a place in the timesheet.

SHTOTDWvkZo — (title inferred) Animator Guild course clip [sheets: 1]
Only the Animator Guild logo and "Learn the art of animation" seen.

V3rZRyzC3Qg — (title inferred) very long Clip Studio session on a fight scene (7872s) [sheets: 1]
Two figures running at each other on a slope, then a black starburst frame and a radial-line impact frame. Confirms: hit frames are a separate bold black shape with speed lines.

VzL_8MY4bjw — (title inferred) genga showcase (hair flowing) [sheets: 1]
Genga pages A/B/C of a girl turning with long hair; the hair has its own layer and its own timing, lagging behind the head.

ZeqrStH6laQ — (title inferred) high-energy sakuga montage with a photosensitivity warning [sheets: 1]
422s, 306 cuts. Warning card then flashing red/black scenes. Use sparingly: flashing frames are a real accessibility concern in Roblox too.

e2_ReXZHsUE — (title inferred) After Effects compositing of an anime cel [sheets: 1]
Close-up on an eye with selective colour effects in a comp. Shows colour-keyed layers recoloured in compositing (basis for in-engine hue/shade tricks).

gf8nrq_Rpx0 — (title inferred) Nakamura-style animation exercise [sheets: 1]
A character face with an angry eye lined up for a slow take; "consider supporting me on Patreon" overlay. Studying a still-heavy action beat.

i6Z9m_0-DVo — (title inferred) tricking reference to rough animation [sheets: 1]
Real martial arts tricking footage playing next to a rough. Direct example of rotoscope-style reference gathering.

jv4axtpnZps — (title inferred) After Effects compositing session, 2686s [sheets: 1]
Pink-haired girl in a spaceship with layered passes in AE; a layers-over-flat-art composite. Relevant to building comp passes (colour grade, glow).

lWTNI5mFDX0 — (title inferred) MHA #134 / Kekkai Sensen montage [sheets: 1]
Red aura around a character against black; 190s. Shows aura as a saturated blobby edge, hard silhouette.

myr32dNNihk — (title inferred) how Japanese studios colour (Violet Evergarden behind the scenes) [sheets: 1]
Hands-on colour fill with tablet. Low relevance.

ptmtIPtGQvU — (title inferred) anime head-turn tutorial with a presenter [sheets: 1]
Frame-by-frame head turn with construction lines. Low relevance.

q51kVH4XDRU — (title inferred) figure drawing basics [sheets: 1]
Whiteboard "How to draw human body: head, line of action, midpoint, shoulder & hip line, upper body". The line of action first rule is directly usable for choosing key poses.

vOV7qjcnLpE — (title inferred) rough superhero landing with debris [sheets: 1]
4s: empty ground, a black scratch-line impact frame, then a kneeling figure with cube debris, with alternating frames (shock, then dust rings, then debris). The best single reference for impact frame plus cubic debris plus shockwave ring.

wNSudTF1EAI — (title inferred) rough sword duel [sheets: 1]
Green and blue colour-coded characters; cuts from a high-angle to feet in a jump; the swing leaves a faint arc. Colour-code characters in roughs so cuts stay readable.

Z8Hzg7uvpIc — (title inferred) One Piece genga (Toei) [sheets: 1]
Frame-by-frame kick pages with numbered keys and red effect lines on the strike; 12.5s. Effect lines (red) are drawn separately from the character lines.
