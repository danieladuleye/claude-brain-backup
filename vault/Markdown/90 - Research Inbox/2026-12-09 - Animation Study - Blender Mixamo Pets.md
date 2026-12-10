---
tags: [animation, study, lesson-review]
status: active
date: 2026-12-09
---

# Animation Study: Blender / Mixamo / Roblox pets tier (rbx_blender_mixamo_pets, 19 videos)

Source: `D:\Assets\05 Guides and Research\Animation Study\studied\rbx_blender_mixamo_pets\<id>\`
Evidence: all 19 are **sheets-only** (no transcript, no titles; one sheet read each, 9 frames of about 4.5 s apart, so only what was on screen at that moment). Several videos have burned-in captions, which gave the clearest steps. Titles are inferred.

## (a) Rules to apply

1. Mixamo for body animation: search the animation library by name (the idle search shows many variants: Idle, Action Idle To Fight Idle, Defeated, Capoeira), preview on your own character, then download. Check the licence before commercial use.
2. Blender FBX export for animation: in the Export FBX panel untick NLA Strips and All Actions, keep Bake Animation and Key All Bones ticked, then press Export FBX (captioned steps in the sheets).
3. Blender to Roblox via the animation add-on: export a `.rbxanim` (the file name shown is "Blender R6 Anim.rbxanim") and import it in Studio's Animation Editor; the exporter also has a UGC validation tick.
4. Older workflow: Blender can export baked animation data to the system clipboard (a 480-keyframe example); paste it into Studio through a plugin to get a KeyframeSequence.
5. R15 to R6: use the R15 -> R6 Converter plugin: load the animation ID, convert, save output, import into the timeline; use its preview window before saving.
6. Retargeting scale: when an imported rig is a different size, use an animation translation resizer plugin that finds the rig scale difference, sets the scale, and applies it so animation positions match.
7. Play an animation from script: put a KeyframeSequence in the workspace, publish or load it, and use an Animator with the loaded track (captioned "Play Animation with script").
8. Auto-rigging blocky pets in Studio: insert a Humanoid in the Model, make sure Head, Torso, wings, tail and eyes parts are present and Unanchored, and set everything Unanchored before the rig builder runs.
9. Rigify for animal rigs in Blender: place the metarig bones inside the body in edit mode (spine, tail, legs), then press Generate Rig.
10. Measure foot sliding: a kick animation's planted foot moved 0.72 studs in pass 1 and 0.09 studs in pass 2 after cleanup; target below 0.1 studs over 24 frames at 30 fps.
11. Keep the exported frame rate matched: 30 fps was the number visible in the foot-slide chart; 60 fps shows in some Blender scenes.
12. Pose Library: build a small library of pose assets for a rig and apply them while animating (a Blender action editor with "Create Pose Asset" visible).
13. Paint textures flat first and edit edges after (the texture painting example shows a brown fill with a lighter beveled border block).
14. When a plugin fails to load (a red error appears in Output), do not keep retrying: check the Output for the file path and fix permissions first.

## (b) Apply to Roblox

- **Pet pipeline**: model in Blender or Studio parts, rig with Rigify (organic) or a Humanoid-style part rig (blocky), animate idle/hop/eat as 3 to 5 pose loops, export `.rbxanim`, import via the Animation Editor, play by script using an Animator.
- **R6 vs R15**: if a pet uses fewer bones than a player rig, build for the smaller rig and convert; do not try to port a 15-bone animation onto a 5-bone pet.
- **Foot slide**: pets that walk need ground contact; apply the measure (studs of drift) as a gate in the animation checklist.
- **Mixamo for NPC bodies**: Mixamo clips work for humanoids; for pets, hand-key.
- **Thumbnails**: the kinetic captioned video example is useful as a style reference for trailer text, not for animation technique.
- **UGC route**: the UGC validation tick in the exporter shows a Roblox validator exists; use it before upload.

## (c) Per video

All S (sheets-only).

- g2hUOvvGsX8 — Mixamo idle on a Roblox character (S, 275 s)
  Mixamo's site with a Roblox rig previewed; searching "idle" lists many; a "Download Idle Anim" banner. Teaches searching Mixamo for idle variants and previewing them on a Roblox-style character.
- X140xvLc_Rs — importing an animation into Studio's Animation Editor (S, 680 s)
  A Jujutsu-style avatar on a Rig with the Blender-animations plugin panel open ("Import animation from clipboard / from file", Loop, Playback, Saved Animations, Bone Toggles). Output panel says animation loaded successfully with a duplicate-part warning. Teaches the clipboard import path.
- NI7GXKLwk6U — Blender action editor, pose library for a mech rig (S, 2307 s, 38 min)
  A grey mech with its action editor and a key overlay (Middle x 4, Left x 2, SPACE) while posing; "Create Pose Asset" visible. A long pose-by-pose animation session, useful for pacing.
- EMIgcjLVafU — rigging a blocky R6 body in Blender (S, 551 s)
  A face-cam presenter, a Roblox block body next to its armature rotated to fit, with keyframes on a left foot. Teaches matching the armature to blocky parts and keying rotation.
- MBZMdyVEh8A — Roblox Studio rig basics (S, 716 s)
  Avatar tab with a default rig and the Rig Builder style toolbar; the viewport zooms to a selected rig. Teaches creating a standard rig to animate.
- 5opE-bOD16c — R15 to R6 animation converter (S, 109 s)
  Captioned: "YOU CAN SEE THAT THERE'S A PREVIEW OF IT SO TO CHANGE IT TO R6 ALL I NEED TO DO IS CLICK CONVERT". Panel buttons: Load ID Preview, My Animations, Use Selection, Convert -> R6, Save Output, Import R6 to Timeline, Loop, Set R15 Rig / Set R6 Rig. Fast, exact conversion recipe.
- P7FblStzmTo — Studio rig edit on a character (S, 844 s)
  A red-capped character in Play mode with the Explorer expanded through StarterCharacter / Humanoid / Animate and parts, with only the Explorer panel changing. Teaches finding the Animate script and Animation children on a character.
- eo365FXAMO4 — Blender add-on: export `.rbxanim` (S, 391 s)
  Blender File View with "Blender R6.rbxanim", a Roblox animation add-on panel with UGC Smoke Validation tick, "Bake to File". The file name is edited to "Blender R6 Anim.rbxanim". Teaches saving a named rbxanim and the validation toggle.
- WI6adMt2aUY — kinetic-caption Roblox video (S, 338 s)
  Blurred Roblox characters with orange streamers, big white captions ("PEOPLE ON THE PLANET", "You wana know why"), then a topographic black-and-white background. Not a rig tutorial; a caption-style reference for Roblox trailers.
- rplF-mKRX2A — Blender FBX export settings (S, 154 s)
  Captioned steps: "Remove the check mark from the NLA Scripts" and "After that, click on Export FBX" with Bake Animation, Key All Bones, All Actions, Sampling Rate 1.00 and Simplify 1.00 highlighted. File names like Fast Run.fbx and Hip Hop Dancing.fbx are listed.
- fZyjs5YgISY — import FBX and play it via script (S, 351 s)
  A Studio rig "Rumba Dancing" built from imported FBX in an Explorer with RobloxCharacterRig parts; caption "Play Animation with script". Teaches the Avatar Import then script playback.
- 2YOjyt_iQGE — older Blender to Studio clipboard export (S, 720 s)
  A Blender 2.7-era scene with the status line "Baked animation data exported to the system clipboard (480 keyframes, 15.97 seconds)", then Studio on a grass baseplate with "Hello World". Teaches the paste to KeyframeSequence flow.
- PxJVmfZXWj8 — importing a mesh character into Studio (S, 171 s)
  A T-posed suit character with move gizmo then placed on the baseplate; the Output says Place1 auto-recovery. Teaches checking scale after import (it starts tiny).
- V0AtCS4wmig — rig scale difference finder plugin (S, 1205 s)
  Studio with a plugin toolbar and the Animation Translation Resizer panel ("Delete Original", "Rig Scale Difference Finder", "Apply Difference to Animation", "Apply Scale"); the model has Idle, Jump and Run animation children. Teaches fixing scale mismatches between a source rig and the Roblox rig.
- dlx_kf6jT08 — foot-slide measurement chart (S, 666 s)
  A chart "Kick: how far the planted foot moves" showing pass 1 slide 0.72 studs vs pass 2 max 0.09 over 24 frames at 30 fps. A quantified cleanup target for foot locking.
- x7mb93MN_bg — Rigify bones in a cat body (S, 331 s)
  A purple textured cat in Blender 4.3, edit-mode bones through the spine and tail, a Generate Rig button in the Rigify panel. Teaches placing a metarig in an animal mesh.
- R6YItpiE3HI — Studio import of a sheep with brush plugin (S, 644 s)
  A white sheep model in Studio with a dark file dialog open and a "Welcome to Brushtool!" plugin panel; a red Output error about failing to load a plugin. A reminder to read Output errors.
- qUGQf9x_BR8 — Humanoid onto a blocky duck pet (S, 621 s)
  A yellow voxel duck with the Model expanded; captions "humanoid into it so let me do it real quick. I need to set everything ..." as the Humanoid is added and all parts are selected. Teaches adding a Humanoid and normalising part properties.
- AO_1dhoYtPQ — painted texture pass (S, 1700 s, 28 min)
  A paint app with a flat red-brown fill and a pale pink rounded square with a lighter border; palette of oranges and pinks; brush size 21. Teaches filling flat shapes first then softening edges, for pet or cube textures.
