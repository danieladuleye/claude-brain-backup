---
tags: [animation, study, lesson-review]
status: active
date: 2026-12-09
---

# Animation Study - Roblox IK / Procedural / Combat tier (rbx_ik_procedural_combat, 25 videos)

Source: `D:\Assets\05 Guides and Research\Animation Study\studied\rbx_ik_procedural_combat\`.
Method: this tier has NO transcripts and NO info.json titles (all `transcript: skipped`, caption none). Each video got exactly one contact sheet taken 20-40% in (a sheet covers only about 4.5s of footage), so lessons are partial and titles are inferred from on-screen text. Treat everything below as a lead, not a full summary.

Reviewed from transcript: 0. Sheets only: 25. No data: 0.

## (a) Rules to apply

1. Rig a prop in a fixed order: name parts, select the main part first, Ctrl-select the rest, then Create Joints (RigEdit Lite) or Join in Place (Easy Weld). Mark parts Animatable so Moon Animator can key them.
2. Animate the torso with rotation and up/down only unless the scripter says otherwise (on-screen "Extra Info" in a Moon Animator combat tutorial).
3. Recoil can follow the same direction as the hit regardless of the pose, and recoil must decelerate (ease out), not move at constant speed.
4. Keep onion skin on while animating (Moon Animator, hotkey B).
5. Use an IK Rig plugin / IKControl for hands on weapons: set a target part and a pole part; move the Pole to bend the elbow the right way. Hands stay glued to a moving gun/sword without keying every frame.
6. Drive IK from code with a real IKControl instance: `Instance.new("IKControl")`, ChainRoot, EndEffector, Target, Pole, parented to the character/Humanoid.
7. Use Catmull-Rom splines for curved paths (projectiles, camera rails, whips): feed 4 control points and sample t from 0 to 1 in steps (0.05 in the video).
8. Flipbook VFX: a sprite sheet is read left to right, row by row; an 8x8 grid of 128x128 frames = 1024x1024. Use ParticleEmitter FlipbookLayout (Grid8x8), FlipbookMode (OneShot for hit sparks), Lifetime = animation length.
9. ParticleEmitter details that sell a hit: Squash, a Transparency NumberSequence that fades out, and a short Lifetime; a hit spark should be one star frame that pops and fades, not a long smoke.
10. Build abilities as a timeline of events (wait, then particle emitter at a limb, with "lock to part" and a limb picker). An in-game VFX editor with Timeline/Conditions/Properties tabs is a good model for how to structure your own ability data.
11. Bring animation in from other DCCs: Blender armature with a blocky rig exported via a Roblox-animation add-on; or export per-bone transforms from an Unreal clip to JSON with a Python script (AnimPoseExtensions) and rebuild as keyframes.
12. Use real game footage as reference for melee swings (a light attack referenced against Elden Ring footage, then posed in Blender with a sword on the rig).
13. Weapon tool structure: a Tool containing a part named exactly Handle, with the blade/guard/hilt welded to it; name the tool so input scripts can find it.
14. Input for attacks: `UserInputService.InputBegan` with the `gameProcessed` check first, and a debounce/cooldown flag (as seen in a tool script with `canUse`).
15. Do not trust the gun/mag/slide rig until each moving part has its own joint; slide, mag, trigger and hammer should each be separate animated parts.

## (b) Apply to Roblox

- Weapon rigging: RigEdit Lite then Moon Animator 2. Parts: Handle, Barrel, Slide, Magazine, Trigger, Hammer. For gun viewmodels create Motor6D/joints per part; for melee, sword Handle with Blade/Guard/Hilt welded.
- IKControl: place the plugin-made or scripted IKControl with Type set for a position or transform target and add a Pole part. For arms on weapons, target a grip attachment on the weapon so the hand follows it.
- Procedural recoil in Luau: tween a spring (position + rotation) on the viewmodel, kick on shot, return with ease-out; keep the camera kick smaller than the weapon kick.
- Melee combo: Animation Editor/Moon Animator keys with markers on the hit frame; on the marker fire the hit check, hitstop (`AdjustSpeed(0)` for 3-6 frames), a 1-2 frame hit flash, and a ParticleEmitter burst.
- Flipbook hit spark: make an 8x8 sheet (spritesheet maker in a browser works), ParticleEmitter Texture = sheet, FlipbookLayout = Grid8x8, FlipbookMode = OneShot, Lifetime about 0.2-0.3s.
- Curved projectile: Catmull-Rom between 4 anchors for a boomerang/whip path; sample at the Heartbeat rate rather than building all parts at once.
- Animation pipeline from Unreal/Blender: export per-bone transforms (CFrames) to JSON, rebuild a KeyframeSequence by script, publish; keep the rig's bone names identical to the R15 joint names.
- Always add the input handler guards: gameProcessed, cooldown, server-side validation of the hit.

## (c) Per video

All entries: sheets only (one sheet each, title inferred).

1AYMuNefJzY — Rigging a pistol (9mm) with RigEdit Lite and Moon Animator 2 [1 sheet]
Parts Barrel, Catch, Frame, Hammer, Magazine, Slide, Trigger, Handle. Steps on screen: turn on RigEdit Lite, select the first main part, hold Ctrl and select the remaining parts, click Create Joints. Tool: RigEdit Lite (plugin), Moon Animator 2.

2FwaIG87LYo — Moon Animator tips for combat poses [1 sheet]
Blocky rig with "Extra Info" overlays: torso only rotation and up/down; recoil pose can follow the hit direction regardless; recoil needs a deceleration in speed. Tool: Moon Animator.

8fV-XOOj6O4 — IKControl with a Pole on a blocky character (about 59 min) [1 sheet]
A pole cube is moved around a character holding a prop; output shows `workspace.Humanoid.IKControl.Pole = workspace.Pole`. Teaches pole/target placement to steer the elbow. Tool: IKControl (Humanoid), Studio command bar.

Dg-SRAZZJqg — Catmull-Rom spline module [1 sheet]
Luau: `Spline.CatmullRom(P1, P2, P3, P4, t)` in a `for t = 0, 1, 0.05` loop placing balls along four control points. API: ReplicatedStorage module, WaitForChild on control points.

HqzW8OD8s-c — Easy Weld on gun parts [1 sheet]
Easy Weld dialog (Cleaner/Parts/Model): Base Part Mag2, target part varied, "Join" / "Join in Place". Used to build a gun from separate parts before rigging. Tool: Easy Weld plugin.

HuI4YK3JjkY — Building a first-person ViewModel rig [1 sheet]
Model named ViewModel with Humanoid, HumanoidRootPart, LeftLeg, RightLeg (as arms) parts; Pivot/PivotOffset properties edited. Teaches the minimal viewmodel structure.

KneO6y3FebM — Moon Animator sword slash on a blocky rig [1 sheet]
Rotating the torso with gizmo handles to swing a sword, Moon Animator window with a few keys. Tool: Moon Animator.

LeMQfVy-YC8 — Creating an IKControl by script [1 sheet]
`local character = script.Parent; local ikControl = Instance.new("IKControl")`. Start of a code-driven IK tutorial. API: IKControl.

QKuk_Mau09I — Flipbook ParticleEmitter sprite sheet [1 sheet]
Slide: "8x8 = 64 frames of 128x128", rows read left to right, columns down. Emitter in Studio with Properties panel. API: ParticleEmitter FlipbookLayout/FlipbookMode, Texture.

R6vt5UkPxEE — Installing the IK Rig plugin [1 sheet]
Creator Store search "IK Rig Plugin", Install, then find it under Plugins. Tool: IK Rig Plugin (Creator Store).

TdU0A8etl1o — UGC group store page (off-topic) [1 sheet]
Group Store page with note "Roblox keeps changing the price floor, so the price might be 75, 95". Not an animation video; ignore for this study.

TkNZETIu0CM — ParticleEmitter property walkthrough (VHS styled) [1 sheet]
Numbered list: "7) Squash", "8) Transparency". Shows sparkles from a part with Squash and Transparency NumberSequences edited in the number sequence editor. API: ParticleEmitter Squash, Transparency (NumberSequence).

UURYhAVph5g — Moon Animator torso/limb posing with gizmo [1 sheet]
Blocky rig leaning in a melee pose, rotation gizmo on the torso, two keys at frames 0 and about 13. Tool: Moon Animator.

VO7-xDXWP2Y — In-game ability VFX editor with a timeline [1 sheet]
Tabs Timeline / Conditions / Properties; entries "[1] WAIT", "[0] PARTICLE EMITTER" with TEXTURE, EMIT COUNT, RATE, DURATION, COLOR; a light beam effect in the world; FPS counter on screen. Useful architecture for a data-driven ability editor.

X8L-mP92zcA — Getting animation out of Unreal with a Python script [1 sheet]
"STEP 2: GET THEM OUT": `export_clip.py` runs in Unreal with no window, loops every bone of one clip frame by frame (AnimPoseExtensions, reference pose, num frames) and writes JSON. Used for a sword combo clip. Tool: Unreal Python API + JSON for Roblox import.

XMaO0TJs9ug — VFX editor lock-to-part setting and spritesheet maker [1 sheet]
Same ability-VFX editor: "LOCK TO PART" toggle, Limbs list (HumanoidRootPart, Head, Torso, Right Arm, Left Arm), emitter attached; then a browser spritesheet maker ("Make spritesheets in your browser"). 

ba5HC3V6eqA — Rigging an M4 rifle [1 sheet]
Part-by-part selection (Mag, etc.) on a detailed rifle model in Studio with transform gizmos for pivots. Tool: Studio pivot editing, rigging plugin.

bzS9B3-iVH0 — Blender melee pose with Elden Ring reference [1 sheet]
Game footage labelled "Light Attack" next to a Blender armature of a Roblox blocky rig holding a sword, keys on arm and torso. Tool: Blender, Roblox rig add-on.

ccIma-C9Smw — Ragdoll/rig constraints on a custom creature or mech [1 sheet]
Explorer shows Body/Head/Jaw (WeldConstraint), LowerTorso, UpperTorso with Attachments, adding BallSocketConstraint. API: BallSocketConstraint, WeldConstraint.

iWRlgOw8fW4 — IKControl on a custom character [1 sheet]
Eyeball-and-antlers character on a stage; Properties show an IKControl and its Pole/Offset; Output has plugin messages. Tool: IKControl plus a Pole part.

mT0CuN_qULE — Short IK Rig plugin install walkthrough [1 sheet]
Creator Store IK Rig Plugin and then Plugins tab with the plugin icon; captions in a purple background. Tool: IK Rig Plugin.

qnqUiSYm4rk — 2D UI particle effect (button sparkle) [1 sheet]
A GUI "Button" with a sparkle burst; Explorer shows ScreenGui, a frame with ParticleImages and a 2DVFX emitter object. Useful for UI feedback on purchase/hit.

u5PSBEUan_8 — Flipbook hit sparks in different FlipbookModes [1 sheet]
Star-shaped sparks on tiles, Properties panel on FlipbookMode dropdown (Loop, OneShot, PingPong, Random). API: ParticleEmitter.FlipbookMode.

vPHa4poXS7I — Tool input scripting (27 min) [1 sheet]
Luau: `local UIS = game:GetService("UserInputService")`, `UIS.InputBegan:Connect(function(input, gpe)`, a `canUse` style flag. API: UserInputService.

x4lyeA72mDU — Building a sword Tool [1 sheet]
Tool containing Blade, Bottom, Guard, Hilt, Handle (all in the tool), weld constraints; renames the tool. Tool: Studio Explorer/Properties.
