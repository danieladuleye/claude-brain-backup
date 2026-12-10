---
tags: [animation, study, lesson-review]
status: active
date: 2026-12-09
---

# Animation Study - Roblox Rigs and Editors tier (rbx_rigs_editors, 28 videos)

Source: `D:\Assets\05 Guides and Research\Animation Study\studied\rbx_rigs_editors\`.
Method: no transcripts and no info.json titles in this tier. Each video got one contact sheet (about 4.5s at 2 fps; 135s for the 0.067 fps ones), so notes are partial and titles are inferred from on-screen text/UI.

Reviewed from transcript: 0. Sheets only: 28. No data: 0.

## (a) Rules to apply

1. Name custom rig parts to R15 names (Head, UpperTorso, LowerTorso, LeftHand, RightFoot, etc.) before creating joints; split a single torso into UpperTorso and LowerTorso so it can bend.
2. For joints use RigEdit Lite (Create Joints / Create Welds / Reset Joints, with Step and Align Po/P1/Wd options). Select the main part, then Ctrl-select the others, then Create Joints.
3. Use a regular Block as the root/primary part; it keeps PrimaryPart and pivot work simple.
4. Before animating, set pivots, then weld and mark parts Animatable (Easy Weld).
5. Moon Animator hotkeys speed everything up: R toggles rotation/position, B toggles onion skin, Ctrl or K, J jumps between keyframes, M adds a middle key to remove sharp turns.
6. Onion skin on while animating to judge spacing and arcs.
7. Pose with exaggeration across keys: "Forward" then "Forward More" then "Middle" (spacing by steps), instead of one big jump.
8. Arcs: arcs are invisible lines an object follows; arcs make movement look smoother. Check limb tips travel along arcs.
9. Blender graph editor fixes bland animation: do not accept stepped/linear keys; open the graph editor and shape the curves ("trust the process").
10. Animation Editor/Blender curves for weapons: the recoil of a gun has a different curve per axis (orange curve in a gun recoil clip); shape each track, not only keyframe poses.
11. FloatCurve model: each key has Time, Value, Interpolation (Constant / Linear / Cubic), LeftTangent and RightTangent; low tangent bends the curve down into the key, high tangent bends it up and speeds it out. Use it for procedural curves.
12. Use unparented (world space) keyframes when a limb must stay planted while the body moves (Eclipse animator: press P to unparent).
13. Camera animation: key the camera item with FieldOfView, CFrame and LookAtPart (Moon Animator camera).
14. Convert and share: R15 to R6 animation conversion plugin; publish the KeyframeSequence to get an AnimationId; animation assets can be downloaded from the Creator Store.
15. Ragdoll-style or creature rigs: add BallSocketConstraints at the joints between named parts (e.g. spider with legs).

## (b) Apply to Roblox

- Rig building: model parts in Studio, rename to R15 names, RigEdit Lite to create joints (Motor6D), set the root as a plain Block, set PrimaryPart. Then Moon Animator for keys, publish.
- Moon Animator workflow: keyframes with onion skin on; use the M key for a mid-key; use camera item with LookAtPart for cinematic camera moves; export to a KeyframeSequence.
- Eclipse animator (purple "Eclipse Project" timeline): F2 opens keyframe edit; context menu has Handle Type, Interpolation Mode, Easing Mode; P unparents a limb key.
- Curves: use FloatCurve (Instance) for tunable ease and shake profiles in code; sample with `GetValueAtTime` (verify in the docs/MCP before relying on it).
- Blender route: armature + Roblox animation add-on, graph editor for easing, then export animation.
- Weapon recoil: build a per-axis curve (position Z, rotation X), apply as a tween or spring in Luau.
- Ragdoll/creature: BallSocketConstraint at UpperTorso connections (see the spider rig).

## (c) Per video

All entries: sheets only (one sheet each, title inferred).

1bTQDw-tex4 — Splitting a blocky torso for a custom rig [1 sheet]
Caption "I'm gonna split the torso to upper and lower torso parts", then plugin toolbar (RigEdit). Tool: RigEdit plugin, Studio part editing.

267aFypaeWU — Moon Animator on a stylised red/black blocky character [1 sheet]
Moon Animator panel open (Events, Rig, Torso, Right Arm, Right Leg, Head, Left Arm, Left Leg), rotation rings, keyframe dots at 0 and later frames. Tool: Moon Animator.

3BsXEUXd-IM — Blender animation of a Roblox rig with graph editor [1 sheet]
Blender action editor with a red "FRONT" blocky rig; captions "boom", "Pretty bland... right? Well now it's time to trust the process and use graph editor!". Tool: Blender graph editor.

5CwwDMHVWow — Downloading an animation from the Creator Store [1 sheet]
Creator Hub page for an animation asset named "push" with Open in Studio and a download icon. Teaches getting animation assets/rbxm into Studio.

7cMjUAtkB8k — Built-in Animation Editor punch on a white R15-like rig [1 sheet]
Animation Editor timeline with diamond keyframes at 5 time points; arm swung forward; toolbox shows HD Admin. Tool: Roblox Animation Editor.

BBdqX86Egfs — Naming body parts on a custom rig [1 sheet]
Rig with yellow head, red torso, blue feet; Explorer lists Left Eye, RightHand, RightFoot, UpperTorso, Left Hand, Head, LeftFoot, LowerTorso, Right Eye; caption "Now, all our body parts are named!". Tool: RigEdit, Explorer.

Cu7Xl-cZVBU — Straight-ahead animation example (not Roblox) [1 sheet]
Caption "too lazy to get more footage for this, you got the idea of straight ahead from the first recording hopefully" over DS game footage of a drawing being traced. Principle video on straight-ahead vs pose-to-pose.

DPpAsjUr278 — RigEdit Lite interface [1 sheet]
RigEdit Lite panel: Create Joints, Create Welds, Reset Joints, Step, Align Po/P1/Wd; plugins like AutoScale Lite, Archimedes, Terrain Saver visible. Tool: RigEdit Lite.

FlkMmKmyXUA — Manual joint setup on a blocky dummy [1 sheet]
White limbs with joint gizmos (blue/red/green) at the knee/ankle; a Humanoid with parts selected in Explorer. Tool: Studio joint gizmos, RigEdit.

ILaV0JYHzwY — Principle of arcs [1 sheet]
Caption "Arcs are invisible lines that an object follows", then "Arcs make movement look smoother" with a body diagram and a check mark on an arc path. Principle video (12 principles style).

L3NSd5dP9cg — Moon Animator camera tutorial [1 sheet]
Steps "2. The Camera", "Select LookAtPart", "Add a keyframe". Camera properties list: FieldOfView, CFrame, AttachToPart, LookAtPart. Tool: Moon Animator.

LkM9WpXf8MY — Moon Animator onion skin on a pink rig [1 sheet]
Pink blocky rig mid-crouch with red onion-skin ghosts of the previous pose; keys on Upper Torso, Arms, Head, Overlay, Mouth, Eye, Legs. Tool: Moon Animator.

MLzFG-J9e4A — Primary part / root block advice [1 sheet]
Captions: "I would just say use a regular Block for this, since this will also help with the Primary Part business. Plus, it's easy." Resizing a part with handles. Tool: Studio Move/Scale.

MUvY0VM_tP8 — FloatCurve explained [1 sheet]
Slide "A FloatCurve is made of FloatCurveKeys": Time, Value, Interpolation (Constant, Linear, Cubic), LeftTangent, RightTangent; notes on low/high/zero tangents. API: FloatCurve, FloatCurveKey, Enum.KeyInterpolationMode.

NTozMAiqm38 — Moon Animator arm pose spacing [1 sheet]
Labels "Forward", "Forward More", "Middle" over the arm moving across the torso with arrows. Tool: Moon Animator.

OLMgwlzPsxs — Animation Converter plugin (R15 to R6) [1 sheet]
"Successfully submitted!" then Plugins list, "Open the plugin and go to Animation Converter", KeyframeSequence "Smooth Moves" in the Explorer. Tool: Animation Converter plugin.

PjrUlyRiP-M — Easy Weld and onion skin with Moon Animator [1 sheet]
Captions: "then weld and make sure animatable is selected, when you are finished"; "make sure you have onion skin on when you're animating". Tool: Easy Weld, Moon Animator.

Rm0rGajT5e4 — Animation Editor graph curves on a gun [1 sheet]
Curves view for a pistol animation (Left Arm, Right Arm, Handle, Magazine, Slide tracks); label "ORANGE CURVE". Tool: Roblox Animation Editor curve view.

V_eAgUjjX0A — Moon Animator: remove sharp turns [1 sheet]
Captions "Middle keyframe and click M", "Now all the sharp turns are removed". Tool: Moon Animator (M hotkey).

WR6VH4x5VTw — Combat ability VFX showcase [1 sheet]
A Roblox clip with a flying fist ability: bright energy orb, dark metallic fist, explosion with flying red bricks and white line shards. Example of hit VFX style (star lines + debris).

Yubs06JgYJM — Setting pivots/PrimaryPart on a model [1 sheet]
A bounding box with a green handle on a small model (weapon/turret), Part properties open. Tool: Studio Pivot editor.

d2Tgk7Japp4 — Moon Animator tip: Jump to Keyframe [1 sheet]
Caption "#2 - Jump to Keyframe, Hold Ctrl or K, J"; part with a Color keyframed. Tool: Moon Animator.

h-POiqC120Y — Luau basics (long, about 8 h at 0.067 fps) [1 sheet]
Script editor: `game:GetService("RunService")`, `local Part = game.Workspace`. General scripting course for animation code.

kBKwmw2hcSk — Eclipse animator: unparented keyframes [1 sheet]
Captions "to add an unparented keyframe", "you can head over to the target limb", "click P and it should no longer follow its parent". Tool: Eclipse (plugin timeline).

q8tGNMo_jHg — Moon Animator hotkeys [1 sheet]
Labels "R - Toggle Rotation/Position", "B - Toggle Onion Skin" on a character with a Fried Chicken shirt. Tool: Moon Animator.

s3ScAAWGd6k — Eclipse animator keyframe options [1 sheet]
Caption "Press F2 to open keyframe edit (you can see all keybinds in settings/keybinds)"; context menu with Handle Type, Interpolation Mode, Easing Mode, Copy/Paste. Tool: Eclipse.

sTLrmOQgsDs — RigEdit Lite on a cannon [1 sheet]
Models "Cannon" with Main/Base/Primary/Hole parts and the RigEdit panel; semi-transparent preview shows lid parts moving. Tool: RigEdit Lite.

x2MFFBvIF6Y — Spider rig with BallSocketConstraints [1 sheet]
Black spider with red eyes; Explorer lists Head, Eye, Fang, LowerTorso, Legs; Part selection and Insert Object search "ball". API: BallSocketConstraint.
