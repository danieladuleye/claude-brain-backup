---
tags: [animation, study, lesson-review]
status: active
date: 2026-12-09
---

# Animation Study - Smears and 2D FX (28 videos, folder tier4_smears_2dfx)

Review status: 18 reviewed from transcript, 2 from one contact sheet only, 8 no usable data (reels, silent timelapses or caption only). Transcripts were skimmed; the strongest ones (5v0IZSr9-j0, EMXSFQ4pdUM, VOYvgmqiCFI, mmKOizI73PM) were read in more depth.

## Rules to apply

1. A smear frame is an artificial motion blur for one fast frame. Three forms: elongated in-between (stretch along the path), multiples/doubles (duplicate the object at earlier positions), and blur lines (streaks along the path). Doubles plus blurs together read best.
2. Smears last 1 to 3 frames; as a beginner use one. Wobble the lines and vary the size and spacing of squiggles/action lines, never even spacing.
3. Smear spacing rule: tight prep frames, then a big jump to the smear frame, then optional gradual slow-out. Do not use normal slow-in into a smear; the sudden jump is what gives punch. If it still looks weak, make the gaps around the smear bigger.
4. Prep frames (cat about to pounce, wind-back before a punch) can move the same direction as the action or opposite like a spring, close together with little distortion.
5. Smears must stay inside the motion path (line, C curve or S curve). Draw the path or a boundary on a separate layer; a smear that leaves the arc looks janky.
6. Place smears right before the impact, animate smears on ones (they look best), and add stretch on approach plus squash on the hit.
7. Smear simplification: the smear itself can be a blob or a flat single colour; a whole action can be just start pose, smear, end pose.
8. Impact frame = one high-contrast frame (white, black, or inverted with jagged lines pointing at the focal point) in the middle of the action, effectively a drawn camera shake. Reserve black and white in the palette for it. Sequence: action, impact frame(s), follow-up action; push the following drawings later to make room.
9. Time impact frames to a beat: sound out the rhythm to find where they belong.
10. Stutter frames: after a slowdown, interlace a diminishing counter-motion copy of the pose (pushed back slightly) after each normal frame to get a shake.
11. Explosions and smoke: first few drawings on ones, then ease to twos, threes, fours as the smoke dissipates, which creates the "BOOM" contrast. Start with energy condensing and rotating to a point, then release fast.
12. Smoke and fire follow the wave principle (S shape morphing into Z shape); flames always want to rise even when they shoot sideways; use triangle, S and C shapes, not squares; the inner flame breaks off before the outer. A fire loop can be done in 4 poses (hook, stretch up and pinch, squash back, loop) and add in-betweens later.
13. Hot centre: the brightest colour sits inside and the colour darkens outward; the hotspot shrinks toward the interior of smoke clouds.
14. Water: a droplet wobbles from surface tension, more viscous = more stretch before breaking; a splash has two acts: crown of droplets on arcs, then a secondary splash from the air pocket.
15. Mindsets for FX (DucVu): drawings change constantly so design the shapes, avoid symmetry, get good at shape design, check spacing so a sharp-flat-sharp change over one frame does not jitter, study other FX artists, draw less (do not zoom in too far).
16. Game FX export: flipbook sprite sheets, e.g. 25 or 16 frames packed into a 4 x 4 grid and played via Unity sprite mode multiple; random start lifetimes so particles do not all spawn and die together; 9 frames of fire is enough for mobile.

## Apply to Roblox

- **Hit/impact feel:** build the sequence anticipation (a couple of keys), then a very short big move (1 to 3 keys), then hold. Use a ParticleEmitter or a quick stretched Part/Beam as the smear. Add a one-frame full-screen flash (white or inverted ColorCorrection, 1 to 3 frames at 60 fps) for heavy hits only.
- **Hit-stop:** a brief freeze (about 2 to 4 frames) on contact with an impact frame, then follow-up. Apply the "push later drawings back" idea as hit-stop on AnimationTrack speed.
- **Slashes (sword/weapon):** use a Trail or a Beam with a crescent texture sweeping along the weapon arc; a slash is a crescent mask that moves across a ring over a few frames (DucVu sheet). Keep it inside the arc of the swing.
- **Explosion VFX:** flipbook ImageLabel/Texture in ParticleEmitter (Texture sheet with Rows/Columns set, `FlipbookLayout` Grid4x4 or similar); first frames fast, slow the later frames (use a frame-rate or lifetime curve) so the start is sudden and the tail lingers. Randomise lifetime and rotation so particles do not die together.
- **Fire/smoke:** 4 to 9 frame flipbook loops on ParticleEmitters; upward bias (Acceleration up), wave-like wobble via noise, inner brighter core via ColorSequence.
- **Water:** droplet then crown splash then secondary splash as separate emitters; delay the secondary by a few frames.
- **Roblox limitation:** rigs do not stretch, so smears on characters are best faked with transparent duplicate Parts (afterimages, multiples) on the swing path for 1 to 3 frames, plus a Beam/Trail for blur lines.

## Per video

### Reviewed from transcript

**3p2kbKpKLeI - How To Animate SMOKE Using The Wave Principle (Micah Buzan)**
Draw an S-curve guide up from a funnel shape, then morph S into the opposing Z for billowing undulation. Seamless loop by pasting the first frame at the end; shown at 6 fps. Contrast bulgy complex sides with smoother simple sides; wind and fuel change the look.

**5v0IZSr9-j0 - Animate action with SMEAR FRAMES (Kuzillon)**
Smear = distortion mimicking motion blur; wobble lines, vary squiggle size. Structure: prep frames close together, one or two big jump smear frames (1 to 3 frames max), then slower out. Increase gaps around the smear. Keep smears on the motion path (draw a boundary layer). Duplicates (multiple eyes and ears) and extreme simplification (a blob in one colour; 3 frames total) both work.

**9nbb2DO9Ibk - Animating Clouds (Micah Buzan)**
Clouds are stylised but must move like clouds; do big, medium and small masses, plan the loop length (cel shading took 40 hours for one loop, so keep scope small). Movement identifies smoke, water or fire even if the design is wonky.

**BLeKEfn_zRg - Animating FIRE, Part 1 (Micah Buzan)**
Fire in any style (spiralling, crackling with interior flames, blocky low-poly) as long as it follows the flow of energy. Flames always want to rise even when shot sideways, avoid squares, use triangle, S and C shapes; add interior flames for a frantic fire; do one step at a time.

**EMXSFQ4pdUM - Types of Frames in Animation (NobleFrugal)**
Smears = long exposure; strategies doubles, blurs, or both, placed right before the impact; animate smears on ones, with stretch before and squash on the hit. Impact frames = drawn camera shake: redraw the scene with jagged lines pointing at the focal point, black and white, one high-contrast frame on the beat. Stutter frames = a regular slowdown with interlaced counter-motion frames pushed back slightly.

**fKzhJxAEkGM - How to Animate FIRE, course intro (Micah Buzan)**
Promo for a fire course: step-by-step flames, sparks, smoke, designing fire shapes, improvising from imagination, 22 looped fire animations as a pack. No technique detail in this clip.

**GQ33c-6FQ2k - Trying out different smear frames (LiterallyGem)**
Five smears on a baseball swing: elongated in-between (favourite, anime fight scenes), multiples (afterimages), elongated multiples, Alan Becker-style smear (stickman videos), and a crescent that appears before the big motion (games). Use them for fast swings and repeated attacks.

**JKi9pCBefKY - Unity 2D Stylized Explosion Effects (DucVu FX)**
Export the explosion as 25 frames and a 16-frame version, scale into a square canvas, build a 4 x 4 flipbook PNG, import into Unity as 2D sprite mode multiple, then slice in the sprite editor.

**jW0lT1kZlWA - I found the first impact frame ever (Zane Little)**
History of impact frames (high-contrast flashes before or during a punch or expression), from simple white or black frames to painted drawings; heavy use in One Piece fights; earliest examples traced to late 70s and 80s anime (Phoenix 2772, Fist of the North Star, He-Man).

**ktUPZ8m9rGk - Mastering Impact Frames (Ruben Schultze-Seehof)**
Action, then impact frame (white, black, or shadow/light silhouette, or painterly style), then follow-up. Insert the impact frame the moment after contact; make room by pushing later drawings back on a separate row.

**L-Uji2oiQSw - Water Animation 2D FX (SPA Studios)**
Droplet wobble from surface tension (like a bag of bouncing balls), viscosity = stretch before breaking, falling droplet makes a splash in two acts: a crown of droplets on arcs, then a secondary splash from the air pocket.

**mmKOizI73PM - Animate a 2D FX Magical Explosion (SPA Studios)**
Straight-ahead in Harmony. Energy loads, rotates and converges, then releases fast. First couple of drawings on ones, then increase exposure to twos, threes, fours as smoke slows. Then tones and highlights: hot spot shrinks toward the interior, graphic shapes, polish and clean.

**Tx6U84oM9Mo - Spine 2D: VFX #3 (Armanimation)**
Spine workflow: image sequences on linked meshes deformed to flow in perspective across surfaces, keep one root bone containing each effect so effects can be copied (with keys) and offset for overlapping bolts.

**u8cqbED-fdc - Animate FIRE using ONLY 4 frames (Micah Buzan)**
Four poses: hook shape, stretch up and pinch (nearly breaking off, base grounded), squash down toward a ball, then loop by copying frame 1 to the end. The flame disappears in 2 frames; the inner yellow flame breaks away before the outer; add in-betweens later to raise frame rate.

**Ue1wxBeKBZ4 - Unity Fire Impact VFX (DucVu FX)**
Plan textures first, then a particle system with a 9-frame fire flipbook (cheap for mobile). Randomise start lifetime so particles do not spawn and die together; small emitter radius for a hit effect.

**VOYvgmqiCFI - 2D FX: 6 Mindset Shifts (DucVu FX)**
Drawings keep changing so design shape sequences; avoid symmetry (make one side bigger); balance shape design with animation; control spacing so one-frame sharp-flat-sharp jumps do not jitter (add in-betweens or keep frames similar); study the rhythm/flow of FX you like weekly; draw less and do not zoom in too far.

**w8mHmW6GgHM - 2D Smoke and Explosions in After Effects (Ben Marriott)**
Procedural cartoon explosion (no frame-by-frame): two circles drive a cloud animation, then Extract and fractal noise remove or cut parts, with the project file free. Good if you want a frame-by-frame look from comps.

**YL8aNbkJN2U - Animate Fire, Water and Smoke on mobile (Garvit Bhatnagar)**
Fire methods: wave method (draw a wave, move it up each frame, flames from a base circle to a height line following the wave, keep volume equal) and ball method. Smoke and fire are straight-ahead, use plenty of reference. Colour: reddish orange outer, yellow inner because the centre is hotter.

### Reviewed from contact sheet only

**8pKR9drPfQ0 - Spine 2D: Weapon Slash Effect (DucVu FX)**
No narration. Sheet shows a slash built in Photoshop: a white crescent highlight layered over a blue ring, with the crescent mask offset across frames so the highlight sweeps around the ring; subtitle says brightest colour of the blue scale is light blue.

**HiqEBf-gn-I - impact frame test (FlipaClip, polyolk)**
18 s test: a character head held, then a cut to a differently drawn and posed frame as the impact frame (simple loose redraw, flat lines), with a smile in the last frame.

### No data (title or caption only)

- **1e_SEpzW_lw** - 2D Smoke and Explosions in Alight Motion: transcript garbage, not viewed.
- **Cw4jHMlwltM** - Animate 2D FX smoke with dynamic motion (DucVu FX): silent timelapse, caption says smoke flow and stylised movement frame by frame.
- **DJNIddM4jqY** - 2D FX Animation Reel (Micah Buzan): reel of water, fire, electricity, clouds, static, transitions and special attacks.
- **dTYsXQ-8Dcs** - Spine 2D slash FX (DucVu FX): 15 s reel, not viewed.
- **FBjZ9aotOSM** - 2D FX Animation Demo Reel: reel, no narration.
- **KEuD0s0qdl8** - Arcane 2DFX reel (WTFX): caption only; 2D hand-drawn VFX on Arcane season 1.
- **-t3Rp-dV1EM** - How to make VFX explosions in 2D (DucVu FX): timelapse, caption lists the stages: sketch, line work, colour, finishing.
- **u_eEcDjVpkg** - 2D FX Animation Reel 2024 (DucVu FX): reel, no narration.
