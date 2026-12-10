---
tags: [animation, study, lesson-review]
status: active
date: 2026-12-09
---

# Animation Study - Tier 2 Body Mechanics (43 videos)

Review status: 23 reviewed from transcript, 16 from one contact sheet only (mostly identifying topic, no technique detail), 4 no data. This tier has no titles or info.json; titles below are inferred from the transcript or sheet and are marked (inferred). Note the tier is mixed: walk/run cycles and wave/follow-through, plus a lot of drawing-perspective and foreshortening lessons that matter little for Roblox rigs.

## Rules to apply

1. A walk cycle is two poses, not twelve: contact (feet furthest apart, body lowest-ish) and passing (legs cross). Add down and up poses after. Order of work: contact, passing, down/up, then arms.
2. Four key poses: contact, down, passing, up. Eight to twelve frames total per step cycle is the natural-looking sweet spot (24 fps hand-drawn), and the cycle loops when pose 1 repeats mirrored.
3. Head and body bob: lowest at the down pose just after contact, highest at the up pose, on a smooth wave. Feet apart = body lower; one leg lifting and stepping = body at max height.
4. Arms oppose legs. Arms are furthest apart at the down/contact pose and closest at passing. Right leg forward means right arm back.
5. Torso and pelvis rotate in opposition (run cycle): at contact torso turns one way, pelvis the other; at passing both face forward in line.
6. Run vs walk: arms and legs swing in arcs pivoting from shoulder and hip; the run has a flight phase (both feet off the ground) and a stronger forward lean.
7. Quadruped walk pattern: back left, front left, back right, front right, a heartbeat rhythm (two quick steps, a gap, two quick steps). Swap far and near legs on the second half.
8. Review the loop for foot slides, they are the most common walk bug.
9. Wave principle: things that bend or trail (tail, hair, cloth, a hand at the end of an arm) move in S-to-Z waves, so an impulse travels from the base to the tip and the tip drags and lags. The "peak" of the wave moves one step per frame and a looping wave puts the peak halfway at the halfway frame.
10. Keep the amount of material constant when a flag or hair changes direction, only the direction changes; hair clumps keep similar volume and length between drawings.
11. Overlap: the head moves, the hair keeps going, reverses at the top of the action and settles after the head slows. Cape or hair follows through and settles after the body stops.
12. Short hair or fur: two keys (all one way, all the other way), slow in/slow out with most in-betweens near the keys; longer hair uses the wave.
13. Action posing: freeze the animation at any time and it must be a strong readable pose: believable (use reference), a simple side and a complex side, a clear line of action, avoid tangents (limbs overlapping silhouettes).
14. Foreshortening: the closest part is drawn biggest and shows overlap; use proximity (hand near the lens) and overlap (limbs in front of body) to push depth; build forms from circles and cylinders going big to small.
15. 2D camera moves are depth: closer = bigger; a background or secondary object at a different distance sells speed and approach (far objects change slowly, near ones grow fast). Perspective does not change when the camera pans, only what you see.
16. Weapon attacks: do not draw every frame, a couple of unique frames keep it crunchy.

## Apply to Roblox

- **Walk/run in the Animation Editor:** keyframe contact, down, passing, up on 4 keys of an 8 to 12 key loop (about 0.5 to 0.75 s at 24 key rate, scale to your animation speed). Mirror the first half for the second step. Arms oppose legs, HumanoidRootPart or LowerTorso does the vertical wave (lowest after contact, highest at up).
- Set the animation `Priority` to Movement and loop it; make the first and last key identical so the loop does not hitch. Foot slide: match leg stride to WalkSpeed (stride distance per cycle = speed x cycle time) or the feet will skate.
- **Run:** add a flight phase (feet off ground for 1 to 2 keys), lean the torso forward, counter-rotate upper body vs hips (torso and pelvis opposition from rule 5).
- **Four-legged pets (Rodeo):** use the back left, front left, back right, front right order and the heartbeat timing; far legs swap with near legs on the second half. Good for horse, dog, cow rigs.
- **Idle/secondary:** tails, ears, hair, capes and straps as bone chains: delay each segment 1 to 2 keys behind its parent (wave principle) and let the tip overshoot. Moon Animator can offset keys per part so you can paint these delays in.
- **Jump / hit:** hair and cape continue after the body stops (follow-through), reverse at the peak, settle 3 to 6 keys later. Put the settle on its own easing (Quad Out or Elastic if the rig is bouncy).
- **Attack posing:** the pose at the contact key has to read in silhouette; check by scrubbing the timeline to the key and looking at the silhouette only, with a clear line of action through the body and no limbs hiding in the torso.
- **Camera:** for cutscenes or ability cam, move a secondary object closer or farther at a different rate than the subject to sell speed (parallax).

## Per video

### Reviewed from transcript

**0hUJSdSmSCM - Dynamic poses, Dutch angles and perspective (inferred; anime animator "Don")**
Use a posable action figure (2,000 to 6,000 yen) for hard angles, later the 3D mannequin in Clip Studio Paint for low-angle foreshortened faces. Study before freehand.

**18WH1xjC4TU - Fisheye perspective (inferred)**
Use curvilinear grid brushes, practise by stacking cubes in the grid, study how pros handle fisheye. Drawing-skill video, little animation relevance.

**2y6aVz0Acx0 - Walk cycles (inferred)**
Cycle = two poses, contact and passing, repeated and reversed; then down and up. Order: contacts, passings, down/up. Arms opposite legs; furthest apart on the down pose, closest on passing. Run cycles are in the next video.

**8kXOxtjoOFY - The Wave Principle (inferred; Flying Panda)**
Wave principle for hair, cloth, fire. Two ways to animate it: the common one and the author's drag method where the tip drags behind the force and the subject. Hair strands in his own work use both methods.

**cd_mL8ZcLu4 - 2D camera movement (inferred)**
Number one rule: depth, closer = bigger. Horizon line and vanishing point; the cube follows the vanishing lines as the camera moves, perspective itself does not change. When following a subject, a background or secondary object shows speed: far slow, near grows fast.

**cwX0Z1GB5rg - Human walk cycle (inferred)**
Feet farther apart = shorter figure; max height when a foot steps forward. Build head and body bob on two frames, then four leg positions with head up at both lifts, then arms swinging opposite. In-betweens last.

**ddKwkqNG-Uc - Perspective like a manga pro (inferred)**
Seven progression levels from cubes to cylinders and figures; 95% of the scenes are cube or cuboid constructions. Practice drills for rotating forms in 3D.

**eIgIaHXnG8U - Animating hair (inferred; "Dong", Japanese industry)**
Hair flares outward from centrifugal force, the ends trail then settle. Draw hair on a separate layer over the traced face with onion skin; clumps keep similar volume and length across drawings; add secondary action after the head turn.

**FdrnsmDNOwY - Animating hair and fur (inferred)**
Short stylised hair: two key poses, slow in/out in-betweens close to the keys. Long hair: a pull travels outward and down, the tail trails, then a C curve and a new pull from the top. Reconnect to the start for a loop. Same motion reuses for many other things.

**fzaSRNTbJX8 - Four-legged animal walk cycle (inferred)**
Step order back left, front left, back right, front right with a heartbeat rhythm. Rework frames by making far legs near and near legs far for the second half, play and fix foot slides, add in-betweens by speed and smoothness.

**G9ufRhWNeB8 - Foreshortening (Draw like a Sir)**
Foreshortening = things look smaller, bigger or deformed by viewpoint. Exercise: circles of varying size connected into a tube, biggest (closest) first.

**gEdgDsmXaMQ - Wave animation peak/trough chart (inferred; Tip Top)**
Track the wave with a chart: peak on frame 1 moves to frame 2, 3, 4, 5... and when the loop is halfway the peak is halfway across. Helps keep loops and tails consistent.

**GKe4jc25Dj8 - Basic walk cycle in Adobe Animate (inferred)**
24 fps, 1920 x 1080. Step by step: contact, down, passing, up, extend frames for timing, shade the far limbs, rear arm swings back as the front arm swings forward.

**J1sFBDQt8J0 - What is animation / frame rate / tips (inferred)**
Frame rate explained. Tip for weapon attacks: do not draw every angle of the swing, an axe swing shows only a couple of angles for impact because something that fast would not be seen in between.

**kLPqW3g9yPs - The Wave Principle (Preston Blair)**
Things bend and sway in waves, almost nothing moves in a straight line. Examples: flying ghost, cat tail. Wave cycle: high point moves into the next high point, with even spacing, until it loops. Applies to limbs, torso, clothing and hair.

**lKScqfdcN_s - Two principles for good action animation (inferred; P2 Design)**
Great posing: freeze at any time and the pose must read. Rules: believability (references), a simple side and a complex side to the pose, avoid tangents. (The second principle is cut off in the skim.)

**LXjSduaOXEk - Drawing humans in perspective (Draw like a Sir)**
Do not draw the figure and then add perspective; build the perspective gaps first and adjust the segment gaps for the view (upper parts smaller). Practise with reference images.

**MNA1oBmWRY4 - Rotating a box in space (Dr Draw Alex, inferred)**
The science of rotating a box: a centre of rotation line and a perpendicular line guiding vanishing points. Rotating a figure requires visualising the box around it.

**nKvBYXzRszw - Run cycles (inferred)**
Same process as the walk video: rough, tighter line, ink, colour. Arms and legs swing on arcs; torso and pelvis rotate opposite to each other; passing pose has both aligned. Studies sakuga run cycles.

**qDLfYpzrniI - Overlapping action (Aaron Blaise)**
Overlapping action vs follow-through. Hair drags behind the head, billows out, reverses at the peak of the action and keeps moving as the head slows. Think of the hair as a big shape first, then add strands for form and twist.

**qGs8-xBForM - Depth illusion: foreshortening and perspective (inferred)**
Five depth tricks: overlap, atmosphere, foreshortening, diminution, convergence. One skill solves them: draw a simple form (box, wedge, cylinder) in many positions from imagination.

**rCuAM5q-lUY - Intro to the wave principle (Tip Top)**
Also called the beauty curve: S shape warps into the opposite Z shape. Use for cloth, hair, cape, tail wag, flag, hand at the end of an arm, a leg in a walk. The amount of fabric stays constant, only the direction changes, then the flag curls and returns the other way.

**tsDtF1IXPyQ - Stick figure walk cycle in 4 minutes (inferred)**
Twelve poses in a full cycle, four essential: contact, down, passing, up. In-betweens: 8 to 12 frames is the sweet spot. Three guidelines (head top, body middle, feet) keep it consistent; the cycle should follow a wave.

### Reviewed from contact sheet only (topic identified, little technique)

- **19dIqWdgpzY** - Environment/room layout: floor plan sketched first, then an isometric draft view of a cluttered room. Drawing, not animation.
- **3yh9zZHeRjA** - Title card "Line of Action". Presumably a line-of-action lesson; no content seen.
- **5bUZc45wtXw** - Talking head in a studio (looks like Aaron Blaise). Topic not identifiable.
- **GQtQFWGr0m4** - Film-style footage with CNC/Talent credit, a man in a red and yellow jacket in a projection room. Likely a short film reference. Topic unknown.
- **pUsTaB8iZg8** - The StringBing Channel storyboard/animatic: rough grey boards with an intro sequence. Suggests a storyboard/animatic workflow video.
- **qO1DZCi27Xg** - Disney artist drawing character designs on a Photoshop tablet (Big Hero 6 style faces). Character-drawing demo.
- **S1eR1rcPlHc** - "Tension points" diagram: a box hanging with a gravity force arrow and an opposing tension force. Physics of weight and balance for posing.
- **sXgaNuxf1vk** - Drawing a mech design (Brian Sum) over a grey underlay. Design drawing, not animation.
- **vVg9fM0I2bA** - Stick figure with cape: caption reads that the cape follows through and settles after the body comes to a stop (jump onto a step). Follow-through example.
- **WWVD7pwDpJA** - AnimSchool-style comparison of a posed 3D character next to the live reference actor (bent-forward pose). Use video reference and match the pose.
- **wnjet_kvkUo** - Presenter at a Proko booth sketching a gorilla in Procreate Dreams flipbook, then placing it over a background in the timeline. Tablet animation workflow, no spoken detail.
- **vkfXzY_KnJ4** - Two-hour drawing session (lion character, promo for an art school). Not enough sheets reviewed to say more.
- **WZwp5y875ns** - FlipaClip clip: five circles on an arc showing spacing along a path, then two stick figures walking with ground and impact lines. Spacing and walk arc example (20 s).
- **x-EHFaGoMKI** - Rough action animation: sword fight with blue slash streaks, extreme foreshortened poses and speed lines. Reference for dynamic action posing and speed-line smears.
- **xGhYfLQWbp0** - Gesture Drawing, Even Amundsen part 2: placing a figure in a perspective box and tilting the camera vertically. Camera/perspective drawing.
- **ZqIZZkATs1w** - Foreshortening, "overlap" vs "proximity" side by side (gun pointed at the camera vs figure overlapping the background). Depth via scale and overlap.

### No data

- **8vdmpBppo4M**: empty folder (0 s, no sheets).
- **EOb1BijMBjU**: empty folder.
- **mLNpqL8Q9Ao**: empty folder.
- **xNQUGUFtmpU**: empty folder.
