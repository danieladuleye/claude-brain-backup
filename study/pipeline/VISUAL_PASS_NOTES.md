# Visual pass: the 218 "silent" clips (reviewed by Claude, 2026-12-10)

These are from the frame pages in `visual\page_01..37.jpg`; `visual\index.tsv` maps #numbers to folders.
Most of these clips are spoken tutorials whose downloads had no audio track. For those, captions are being
pulled, and the AI notes will supersede what's here. Clips that are truly silent are reels and exercises,
so the frames below are the real lesson.

The broken files (no frames): #91 EOb1BijMBjU, #92 mLNpqL8Q9Ao, #105 xNQUGUFtmpU, #106 8vdmpBppo4M,
#210 hx1rF9Hh0iM.

## Fundamentals exercise ladder (#2-#10, #48, #64, #87, #88)
The classic order, which every course follows:
1. Bouncing ball. Arcs shrink each bounce, spacing is tight at the top and wide at the bottom, squash on contact and stretch on the fall.
2. Ball with a tail (#9). The tail is overlap: it lags behind the ball and whips past it on direction changes.
3. Pendulum and flag (#7, #10). These cover drag and follow-through.
4. Flour sack (#8). It shows the full range of emotion with no face, through volume preserved under squash and stretch, and a cast shadow to ground it.
5. Walk cycle (#87). The passing position is the high point and the contact position is the low point. The head bobs, so draw the head-height curve first.

Key ideas:
- **Timing is set by how many frames a drawing is held for** (#3, #48):
  - on ones = 24 drawings a second, smooth and fast;
  - on twos = 12 a second, the anime and hand-drawn default;
  - on threes = 8 a second, choppy and stylised.
  Mixing them is a style choice: ones for fast action, twos for acting.
- **Anticipation (#48):** a pose against the direction of the action, before the main action.
- **Offset and follow-through (#88):**
  - Stiff vs tail/feather on a pendulum shows that soft parts keep moving after the body stops.
  - "Without offset" (everything moves at once) reads as robotic; "with offset", where parts start on different frames, reads alive.
  - **This is exactly the fix my pet walks needed:** ears, tails and bellies should lag the body by a few frames. They must not lock to it.

## Hand-drawn anime / sakuga workflow (#21-#47, #54, #61-#63)
- **Order:**
  1. rough keys;
  2. clean keys;
  3. inbetweens;
  4. clean line on a separate layer;
  5. flat colour;
  6. one shadow tone (#34: key poses → rough line-art → camera move → background → deep shadow).
- **Solve problems as early as possible (#21).** Fix the pose in the rough, never in clean-up.
- **Anime production sheets (#22, #24, #31):**
  - Colour-coded lines: red and blue for shadow and highlight boundaries, drawn in the line pass.
  - Timing sheet numbers sit in the margins.
- **Impact frames (#11, #29, #39):**
  - 1–3 frames of inverted black/white or high-contrast flat graphic shapes at the hit.
  - Then cut straight back to normal.
  - Camera pushes in to the extreme close-up the frame before the hit.
- **Smears and multiples:** fast arms and weapons are drawn as stretched smear shapes or several overlapping copies on a single frame, never as a motion blur.
- **Line settings (#23):** pressure-tapered pen and no anti-aliasing for colour fills. Smooth the line with a morphological filter, not a blur.

## 2D effects / VFX (#12-#20, #38, #40)
- **Shape language:** effects are flat graphic shapes with 2–3 tones and a hard edge between them (#14, #19, #20). Smoke and fire are built as solid blobs that break apart and dissipate in chunks; they don't fade.
- **Smoke (#15):** draw the big mass first, then break it into smaller curling chunks that shrink and lighten as they drift. Dynamic motion means fast at the start, then a long slow ease-out.
- **Slash (#17, #18, #207):**
  - The effect is a crescent with a thick leading edge that tapers to a thin tail.
  - It appears on one frame at full size, then thins and dissolves over 3–5 frames.
  - The colour runs from white at the core to saturated at the edge.
- **Explosion (#14):** anticipation (a small bright point), then a big frame, then the shapes break up and the smoke lingers.
- **Debris (#40):** debris is drawn as hard geometric chunks with no detail. Motion and spacing do the work.

## Drawing and figure fundamentals (#49, #93-#102, #195-#201)
This is the "learn how to draw" part.
- **Build the figure from simple forms:**
  - line of action first, then shoulder and hip angles;
  - then masses: boxes and cylinders, as in "Using boxes to build pose" (#100);
  - only then contour and detail.
- **Gesture drawing:**
  - silhouette the photo, then pull the gesture lines;
  - then the construction blocks (#94);
  - quick poses, many of them (#95).
- **Foreshortening (#96):** overlap plus scale. Near forms overlap far ones and get larger, and cylinder ellipses get rounder as they turn toward you.
- **Character design (#199), five steps:**
  1. idea;
  2. thumbnails;
  3. research;
  4. final sketch;
  5. ink and colour.
  - The design is defined by a dominant shape: a square, triangle or circle.
  - Use a complementary-colour accent.
  - Silhouette lineups (#195): the cast must read from silhouette and one signature colour alone.
- **Learning loop (#99):** fundamentals, then imitation (copy masters), then experimentation; repeat the loop.

## Expression and lip sync (#107-#112)
- **Mouth shapes:** the core set is "Aw/Ah/Eh" open, "P/B/M" closed, "Ee" wide and "Oo" round.
  - Animate the jaw and the shape changes, not every letter.
  - Opera singers (#111) are the Disney reference for clear, held shapes.
- **Emotion change (#112):** start from a HAPPY pose and a SAD pose. The ears drop and the brows tilt, and the in-between changes the silhouette first, then the details.

## Roblox animation (#114-#170)
- **Moon Animator / Studio animator:**
  - Easing styles make animation better. Most beginners leave everything linear.
  - Add smear frames on the fast swing (#114).
  - Key the camera with the action (#117).
  - Stretch the limbs a little on the fastest frame.
- **Graph editor on the torso / root (#118):**
  - The root is the centre of gravity. Polish its curve first; everything else follows.
- **Attack phases (#163):** idle, then anticipation, then strike, then follow-through, then recovery back to idle. Weapon trails appear only on the strike.
- **Rigging:**
  - RigEdit Lite: create joints, align, then a step of 0.25 (#129).
  - The model must be unanchored (#130).
  - Every part needs a Motor6D to the root.
  - Custom rigs for vehicles, guns and weapons (#170-#172).
- **Blender to Roblox (#137-#149):**
  - Import the R6 or R15 rig with the Roblox add-on.
  - Animate in Blender, export FBX, then use the Studio Animation Editor's import from FBX and publish to Roblox.
  - Mixamo mocap retargets onto R15 through Blender (#145-#149).
- **IK in Roblox (#150, #159, #160):** IKControl or the IK Rig plugin for planted feet. #150 is literally Claude Code making a sword slash on an R6 rig, with a plotted check of how far the planted foot moves. **That is the same foot-slide test I should run on my pet walks.**
- **Catmull-Rom splines (#162):** smooth camera and VFX paths through points, with the curve drawn between p1 and p2.
- **Pet / creature rigs (#151-#153):**
  - The cat rig is in Blender with a bone chain along the spine and a tail chain.
  - The sheep is imported to Studio with code-driven walking.
  - The voxel chick has a pivot set at the joint, "important for animating".

## Game feel / hitstop (#180-#192), Sakurai's channel and others
- Hitstop freezes both attacker and target for a few frames on a hit, and the bigger the hit, the longer the freeze.
- Don't move the hitbox during the freeze.
- Interpolate into the damage pose.
- Screen shake is tuned per hit, shakes vertically for landings, and never so much it hurts readability (#184).
- Hit marks are bright, but must not obscure the characters (#186).
- Stop, shake and slow motion are reserved for big moments (#181).
- "Too much is just right" for game exaggeration (#182).
- Attacks have frame data: startup, active and recovery, with the total listed (#187: Side Smash 52 frames).

## Roblox UI craft in Photoshop (#205-#218)
- Panels are built from a slanted base shape:
  - a stroke;
  - an inner pattern: diagonal stripes, a dot halftone or sparkles at low opacity (#213, #214);
  - a header tab in an accent colour.
- Buttons are parallelograms with a glow (#209, #211).
- Banner titles use a ribbon shape with notched ends (#215).
- Cartoon text (#218) is stacked layers: fill gradient, inner stroke, thick outer stroke, drop extrusion, then highlight.
- Export each piece separately, 9-slice the frames, and assemble them in Studio.

## What I take from this for the pet work
1. Secondary parts (ears, tail, cheeks, belly) need **offset/overlap**, lagging the body by 2–4 frames, instead of rigid locking.
2. **Polish the root/body curve first** in the graph editor: the arcs, then the drop on contact.
3. **Measure foot slide numerically**, as in #150, before calling a walk done.
4. Design custom animals from a **dominant shape and silhouette first**, then detail. That is what my hedgehog and axolotl skipped.
