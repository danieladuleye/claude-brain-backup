---
tags: [roblox, first-person, viewmodel, animation, melee, field-tested]
---

# First-Person Melee Viewmodel Poses

Found by posing real weapon meshes and arms in Edit and screenshotting from the camera, 2026-11-14 (Ruin Christmas weapons). These are layout rules, checked by eye on stills. The motion itself was not playtested.

**Rules that fixed broken frames:**

- **A resting weapon must stand inside the view.** Leaning a bat back over the shoulder looks natural in third person, but in first person it leaves the frame and only the handle shows. Grip in the lower right at about 2.6 studs out, weapon pointing up into the frame.
- **Lean two-handed weapons over the right shoulder, not across the body.** If the head leans left, the handle runs down-right, which is where the right sleeve is, and the lower (left) fist disappears behind it. Leaning right sends the handle down-left, so each arm comes in from its own side and both fists show.
- **Contact has to cross the crosshair.** The hit is aimed at screen centre, so the weapon should sweep through it at the contact frame, not along the bottom edge.
- **Overhead strikes go diagonal and finish with the hands low.** A straight-down slam seen from behind is a pillar with the handle hidden. If the hands finish high, the handle's end tips up at the camera and you stare at the knob. Hands low (about y -1.0 in camera space), handle running forward and slightly left: the head lands near the crosshair in profile and the knob drops out of the bottom of the frame.
- **Long arms read as arms, short blocks read as floating hands.** Roblox's Blaster template uses 4-stud arms. A fist plus a 3.4-stud sleeve running back toward an off-screen shoulder point works. Keep the fist about 0.4 to 0.5 studs at this distance or it dominates the frame.

**Motion setup that worked in code:**

- Key poses (grip position, the direction the weapon points, the direction its face looks) on a Catmull-Rom spline. Easing each key-to-key segment separately makes the weapon stop at every key, which looks robotic.
- Ease by phase: wind up (ease out), strike (ease in, accelerating into contact), follow through (ease out), recover (ease in-out).
- Hitstop on contact (0.06 to 0.13 s), camera shake on trauma squared, a small FOV punch, and a spring kick on the weapon. Shake the camera first, then place the weapon relative to the shaken camera, so the world kicks while the weapon stays steady on screen.

**Second pass, 2026-11-14 (checked on offline renders of the exact poses, still not playtested):**

- **Key the weapon, solve the arms.** Easing each arm joint on its own lets the weapon twist out of the swing plane and lets the hands drift off the handle mid-swing. Key only where the weapon is (grip spot, the way it points, the way its head faces). Each frame, put both fists on the handle and reach each arm back to its shoulder.
- **Two keys pointing nearly opposite ways need a key between them.** The shortest rotation between them flips the weapon up and over the top. For a flat swing, add a launch key with the weapon pointing straight out.
- **When a key starts, ease everything to that moment first.** Otherwise the new tween starts from last frame's value, and the end of every key gets skipped (contact poses never show).
- **A third-person-feeling reference swing can be useless in first person.** A classic keyframed Roblox bat winds up behind the camera and follows through below the screen, so the player sees a three-frame flash. Copy the method (keyed poses, a root that follows the camera on a springy lag, a body turn), not the numbers.
- **Hands read as hands when the forearms come in from the sides.** Shoulders placed wide and low (about 2.4 right, 1.2 left, under the camera) make the forearms angle in from the screen's edges. Arms that start straight below the camera show as big blocks seen end on.

## Third pass (2026-11-14): the weapon is welded, the arms do the work

Daniel rejected the "key the weapon, IK the arms" version: "the bat rotates too much", "it's the arms that do 90% of the work", "positions not achievable normally". Laws that replaced the second pass's IK rule:

- **The weapon never turns in the fist.** Weld it at one fixed grip (the reference bat's RightGrip C0) and key only the right ARM. The weapon goes wherever the arm goes. Key a weapon and IK the arms onto it, and the weapon visibly swivels in the hand: that's the "pivot rotates too much" look.
- **Author keys as (fist position, which way the weapon points on screen) and solve the arm.** Turn the whole arm, with the forearm kept within a cone of the line back to the shoulder (25 degrees for a bat, 55 for heavy tools), until the welded weapon points there. Bake the result as literal CFrames, the reference's format. This is what keeps every frame anatomically possible.
- **A locked grip can't point a weapon at the camera's target.** The weapon sits roughly across the forearm, so bat swings live in the screen plane (up, across, down-left). Pointing a bat into the screen makes it a stub; Daniel circled every such frame.
- **Heavy two-handed tools get a cocked wrist.** The same grip turned 25 degrees out along the forearm puts an axe or hammer head out in front at contact, which is how people actually hold them. Give the axe a diagonal chop (broad blade visible) and the hammer an overhead (its chunky head reads from any angle). Never hold a heavy head flat out sideways at arm's length.
- **The left fist rides the handle under the right one, and both stay in frame.** Daniel's eye goes straight to a fist hanging alone or a fist popping in and out at the screen edge. Keep follow-throughs up where both fists show.
- **Don't sweep back across the screen to the hold.** A swing that finishes on the far side reads as a second swing backwards. Dip both hands below the screen and come back up into the hold.
- **Straight-line tweens, like TweenService on a weld C0.** Orbiting joints about a shoulder or chest point makes arms "fling everywhere".
- **Simulate before shipping.** Replay the exact tween chain at 60 fps offline. Flag rotation spikes, arm flips, and frames where a fist or the weapon head is off screen. Then render filmstrips of the motion, not just the keys. Static key renders hid every one of the problems above.

## Fourth pass (2026-11-14): "copy it 1:1" means every weld, not just the arms

Daniel finally said "copy the fists and the bat 1:1 from guns.rbxl". Copying only the arm keys was not 1:1, and it was the reason "the viewmodel moves, not the hand" never landed.

- **Copy the hidden body layers too.** Rufus's fists add the torso's yaw (`hrpY`, read off the keyed `rootweld`) into the view root's turn, so every punch swings both arms round by about 110 degrees one way, then 120 the other. The bat's arms hang off a head that is welded to a keyed torso, which is welded to the root, and the head tips with your aim at two thirds of the camera's pitch. Read the render loop as well as the keyframe table.
- **Ground truth beats reasoning.** Pose an R6 dummy in the reference place with the extracted keys, put the edit camera where their first-person camera sits (head + 0.4, FOV 70), and screenshot. It settled "is the reference really mostly off screen" in one image: yes, the bat idle rests on the shoulder with the fists at the bottom edge.
- **A tool with a working edge needs per-swing measuring.** A round bat can be gripped any way; an axe can't. Replay each swing, sample the head's travel in the tool's own frame through the hit window, and turn the tool in the hand by the measured angle for that swing (re-grip during the windup). One fixed roll was 54 degrees off on the forehand.
- **Two-handed overhead tools: lead with the tool, not the arm.** Animate the hammer itself along one vertical arc with its faces in that plane (measured sideways travel: zero), and put both fists on the handle every frame, each fist turned so the handle leaves the front of it. A forearm-locked grip forces the forearms to point at the camera.
- **Where the forearm reaches decides whether sleeves fill the screen.** Hands out in front reach back to low shoulders. Hands overhead, or up above head height, reach to elbows out beside the head. Judge by both depth and height: the lower hand on a hammer hanging behind you is still in front of your face.
- **When Studio stops drawing frames, dump the real part CFrames over the localhost bridge and render them in Blender.** You can then iterate on what the actual Lua produces, without guessing.

## Fifth pass (2026-11-14): on screen, and how a sledgehammer is really held

- **A 1:1 reference can still be wrong for the player.** The reference's fists twist the body by 110 to 150 degrees per punch, and the bat rests over the shoulder. Measured per frame, the fists and the axe head spent most of their time off screen or behind the camera. Daniel: "can't even see them", "I have to look down to see my axe". **Measure what's on screen every frame, not just what the keys say.** Fixes:
  - Author the rest pose in view: weapon upright in the lower right, whole weapon visible, clear of the crosshair.
  - Follow 0.9 of the camera's pitch, not two thirds.
- **First-person fists:** a guard at about 2.1 studs out, in the lower corners. Punches: jab, cross, hook and uppercut with a 10 to 20 degree body turn, all within the frame. Closer than 1.6 studs, the elf fists fill half the screen.
- **A sledgehammer is held with the hands far apart** (Daniel's photos, confirmed by how-to guides).
  - At rest: the bottom hand a little way up from the end, the top hand up near the head, the handle diagonal across the body.
  - The lift: the hammer goes up over the right shoulder.
  - The strike: the top hand slides down to meet the bottom hand as the head comes down, so the arms and handle are one line at impact.
  - In code: lead with the handle, keep the bottom fist fixed on it, and key how far up the top fist is.
  - In first person, swing in a plane tipped about 20 degrees, and turn the head side-on while it's held so it reads as a T. A head in the swing plane is seen end-on, like a pillar.
- **Rejected along the way:** a fully rigid arms+hammer piece pivoting at the shoulder. Pivoting next to the eye means the hammer always points away from the camera, and the fists pass within a stud of it.
- **Let the floor stop a heavy swing.** Key the slam past the floor. When the sweep hits a surface, pin every joint at the fraction of the frame where it hit (`Halt`), wait, then recover. The face lands exactly on the floor at any look angle.
- **Guard shortest-turn blends.** An axis-angle can come back as more than pi. Wrap it to `angle - 2*pi`, or a big swing goes the long way round. Seen in lune's CFrame implementation; the guard costs nothing.
- **Offline harness:** `lune` (Roblox CFrame maths in plain Luau) runs the real animation modules with a few shims. It prints per-frame screen positions and dumps scenes for Blender. It turned hours of guessing into minutes.
- **Carry poses should read as the tool from behind.** A sledgehammer held upright with its head side-on reads as a T. Holding it with the head in the swing's plane reads as a pillar. An axe carried upright with the blade turned toward the screen centre shows the flat of the head; Daniel rejected a blade pointing at the camera.
- **Blade-leading swings from a plane:** give each swing a plane normal and set the face to `along × normal` for every key. The blade then leads through the whole arc, and the sign of the normal sets which way it travels.
- **One click, one swing.** Holding the button must not repeat a melee swing. Keep a "pressed" flag per click and consume it. Queue a click only while a swing is winding down; ignore one mid-swing.

Related: [[Imported Mesh PivotOffset Can Be Rotated]]

Sources: Roblox Blaster template (ViewModelController, CameraRecoiler); procedural weapon animation write-up https://www.devunallocated.com/projects/project-killhouse/procedural-weapon-animations-condensed ; first-person animation guide https://mocaponline.com/blogs/mocap-news/first-person-animation-guide
