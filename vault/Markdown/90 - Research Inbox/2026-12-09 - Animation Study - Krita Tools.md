---
tags: [animation, study, lesson-review]
status: active
date: 2026-12-09
---

# Animation Study: Krita Tools tier (tier5_krita_tools, 37 videos)

Source: `D:\Assets\05 Guides and Research\Animation Study\studied\tier5_krita_tools\<id>\`
Evidence: all 37 are **sheets-only** (no transcript, no title in summary.md, one contact sheet read per video, 9 frames each). Titles below are inferred from what is on screen, so treat details as "what the screen showed", not what the narrator said. Where a number is given it was read off a sheet. Despite the folder name, many videos are not Krita: roughly 17 are Krita, 7 are Blender Grease Pencil, 8 are Tahoma2D / OpenToonz, 1 is a Clip Studio-style app, 4 are mixed or unclear.

## (a) Rules to apply

1. Rough on one layer, clean on another: drop the rough layer's opacity, then draw the clean pass on a new layer (the standard Krita and Grease Pencil flow in these videos).
2. Turn the Onion Skin docker on while animating (Krita shows previous frames red, next frames green), so each drawing is judged against its neighbours, not on its own.
3. Label each rough drawing's job in a corner of the frame: K = key, B = breakdown, 0.5 = inbetween, Antic = anticipation (seen on the head-turn practice).
4. Use "Hold frames" from the timeline right-click Keyframes menu instead of re-drawing a pose that does not move.
5. For motion that is not hand-drawn (camera moves, bounces, spins), add a Transform Mask and key Position / Scale / Rotation in the Animation Curves docker.
6. Never leave curves linear: ease them. Seen: rotation channel running 0 to about -20 over 24 frames, a Y channel with a sharp peak for a bounce, X channel with a soft ease-out for a camera pan.
7. Fake a camera move by moving the background layer through its Transform Mask, and move the foreground layers at a different speed for parallax.
8. Put a stretched "smear" drawing between two extreme poses on fast moves (a widened, stretched head frame sits between two normal poses in the girl character test).
9. Keep layers split by job: roughs, clean line, colour, background, sound or lip-sync. Every tutorial that ends well has this stack.
10. Add line boil in Blender Grease Pencil with the Noise modifier: Randomize ticked, Position about 0.5, strength / thickness / noise scale / noise seed to taste, and step the seed on twos.
11. Set a smoothing stabilizer on ink brushes (tool options showed Sample count about 30 and a small Delay) so hand wobble does not read as animation wobble.
12. Check frame rate first. 12 fps with drawings on twos is the default hand-drawn rhythm; for a custom clip, scale the keys horizontally to fit 24 or 30 frames and animate on 3s.
13. Reference, then trace: a Mixamo walk cycle in Blender under a Grease Pencil layer gives correct structure; the drawing only has to carry the character design.
14. FX (smoke, puffs, swirls) are small shapes redrawn each frame and moved a little each time; draw them on their own layer so they can be recoloured or retimed.
15. Spend the first minutes on setup: canvas size, fps, brush preset, onion-skin range. The long videos all open with a blank setup before any drawing.

## (b) Apply to Roblox

- **Pet and character animation**: use the K / B / 0.5 / Antic labelling when planning a 3 to 5 pose pet idle or hop, then place those poses as keyframes in the Roblox Animation Editor with the same spacing. Easing styles in the Animation Editor map straight onto the "ease the curve" rule.
- **UI motion in Studio**: the Animation Curves idea is the TweenService idea. Pop-in: scale 0 to 1.1 to 1 (overshoot, settle). Bounce: Y curve with a sharp peak then ease. Never Linear for UI.
- **Cutscene camera**: build a camera move as two or three keyed CFrames with eased interpolation and a different speed on foreground props for parallax.
- **Thumbnails and logos**: a hand-drawn rough, then a clean line pass on a separate layer, is the same workflow for GFX line work in Krita before importing to Roblox.
- **Rig reference**: Mixamo or a base mesh as the trace reference carries over to Roblox R15 pet or NPC animation planning.

## (c) Per video

Mark: S = sheets-only. App is my guess from the UI.

- oXMCmiT_wxA — Krita animation basics (S, wingedcanvas.com watermark, 855 s)
  Krita with Animation Timeline and Onion Skins docker open; a single red brush stroke is redrawn across frames and the previous frame shows faint green ghosting. Teaches turning onion skins on and filtering by frame colour (red previous, green next). Longest still stretch is 58 s, so it is mostly talking over a static screen.
- -B3LDBlkFWU — Krita head-turn and expression practice (S, 1538 s)
  Rough character face on twos; each drawing carries a corner label "K", "B", "0.5", "Antic". Teaches that you mark the role of every drawing, and shows anticipation as its own drawing (eyes widen, mouth opens) before the key.
- T8QNN3NGFpE — Krita character rough animation with brush presets (S, 1769 s)
  A cartoon girl animated in Krita with the brush preset tag palette on the left and the Stabilizer options (sample count about 30, small delay) in tool options. At about 11:12 one frame is a horizontally stretched head/body, a clear smear between two normal poses.
- RWIyB27vA6Q — Krita FX puff / smoke (S, 90 s)
  A small outlined scribble cloud is redrawn from lower-left to upper-right across frames, then a teal soft-brush wash appears behind it. Teaches drawing FX as tiny shapes moved each frame, with a soft colour layer added under the line.
- S8yHDOXCIMI — storyboard / animatic shot cut (S, 23 s)
  Close-up of a tired face, then a low-angle view of the same man leaning over a ledge with a city behind him, then back to a harder face. Teaches a close-up to wide to close-up beat and background lines kept grey so the character line reads black.
- EHFEBZ-W3wY — Krita timeline: keyframes and hold frames (S, 562 s)
  A rough thumbs-up hand; at about 3:41 the timeline right-click menu opens with Set Start Time, Set End Time, Keyframes and Hold Frames entries, then red onion-skin drawing appears over the black pass. Teaches inserting hold frames and removing keyframes from the timeline context menu.
- l47vgwz2od4 — long Krita animation course by munkaa.net (S, 3054 s)
  Title card "Advanced version for download, link in the description", then a potato character with a headband on layers named sketches / animatic / background. A full course (about 51 min) built around a downloadable advanced Krita animation setup (brushes and workspace). Follow-up: open the description link on the source video if the brush set is wanted.
- vru5pSWHVGk — Krita camera movement test (S, 1029 s)
  A night forest background with the file name CAMERA MOVEMENT.kra and a Transform Mask on the background layer; the Animation Curves docker below shows position channels. Teaches moving a painted background with a Transform Mask for a pan or push-in.
- 9QmUWdG7PEY — Krita Animation Curves editor (S, 844 s)
  Zoomed into the curves panel: red channel dropping from 640 to about 353 with a handle pulled out for an ease, green channel rising slowly, blue flat. Teaches pulling Bezier handles on the X curve for an ease-out; value field shows exact numbers.
- OmltgJfacgo — Krita transform tool and Transform Mask setup (S, 924 s)
  Toolbar zoomed in as the Transform tool is picked on a background layer (file CAM TEST.kra), a Totoro character composited on a forest. Teaches choosing the Transform tool, creating the mask, and compositing a character over a moving background.
- QTCw45A9774 — finished example: character waking in bed (S, 38 s)
  A fully coloured anime-style bedroom shot where the character rolls over and sits up, over about 4 seconds. A showcase of what the technique produces, not a lesson. Content is adult-leaning anime; treat as reference for motion only.
- wCeIrwkvP68 — Krita superhero action roughs (S, 775 s)
  Many pose roughs of a muscular hero with blue and red onion-skin colours and a timeline dense with single-frame keys. Teaches fast pose-to-pose roughing with big gesture lines and thrown objects drawn as simple tubes.
- 84X47nFCR8Q — filmed-screen Krita colour fill pass (S, 4530 s, 75 min)
  Phone-filmed monitor showing flat pink fill on a line-drawn character. A very long timelapse-style cleanup and fill session; low-value for lessons because it is filmed off a screen. Skim only.
- c8j5MMoryIc — Krita rough animation with layer stack (S, 2811 s)
  A girl crouching in magenta line, with layers named roughs merged / keyboard / lipsync-like and a dense timeline. Teaches a lean layer set and drawing the rough in a coloured line so the clean pass stands out.
- yRfypDLO5jE — "Adding inbetweens" (S, 585 s)
  Title bar says ADDING INBETWEENS over a pink ball's bounce path: key positions are dots, spacing tightens near the top and widens near the floor, and a lighter dot marks the new inbetween. Teaches spacing: close together at the apex, wide at the fastest point.
- Iq5VnJ2c-eY — light-table drawing (S, 230 s; app not Krita)
  A hair-and-head outline drawn with a red and blue light table (previous/next frames) and a Light Table panel with a bar slider. Teaches using a light-table slider to set how many neighbouring frames show.
- o4Dge4pm4rU — Krita bounce with a Transform Mask (S, 153 s)
  A teal ellipse on a white square canvas, Animation Curves docker showing a green Y curve with one sharp peak at the top and a squashed shape on the floor frame. Teaches keying scale as well as position for squash and stretch.
- KgUNxszaqMs — Krita rotation curve on a face (S, 491 s)
  A black-outline cartoon face with a Transform Mask; the Rotation channel is selected and runs from 0 down to about -20 across 24 frames, with a mouse-click overlay. Teaches animating a head tilt purely with the curve.
- EJcDSt29FHw — Krita keyed ring (S, 503 s)
  A yellow ring moves around a cream canvas while the cursor drags a pointer and the timeline has an orange cell range. Teaches keying a simple object and previewing the loop.
- bbOd6WMhH-Y — Krita transform with guides (S, 156 s)
  A fighter sketch under a rectangle with transform handles at the corners and centre, grid and guides docker open, "3" overlay. Teaches framing and scaling a layer with the Transform handles for a camera crop.
- ELkewKErOI0 — silhouette devil loop (S, 14 s)
  A black demon bust with red and cyan horns and two coloured ribbons that swirl around his arms in a loop. A short finished loop; shows a strong two-colour FX swirl on a flat black silhouette.
- ZkqZRe9IXQ8 — Blender Grease Pencil line boil (S, 747 s)
  A Sonic sketch with the Noise modifier panel open (Position 0.50, Strength / Thickness / UV 0, Noise Scale, Noise Offset, Noise Seed 1, Randomize ticked), then a thick-line eye redrawn on frames and a green-blue gradient eye render. Teaches line boil via Noise plus frame stepping.
- 5epzCprCdGc — Blender Grease Pencil bouncing ball with onion skin (S, 3005 s)
  A black circle with two faint green onion-skin copies below it, Blender Properties showing 24 fps and ffmpeg output. A full Grease Pencil intro course; teaches onion skin in Blender and exporting to video.
- yaOEsAOnq7s — Blender Grease Pencil frog line art (S, 163 s)
  A frog on a rock outlined with brown line; red arrows point at the top-right modifier / layer buttons. Teaches the Draw mode setup for line art with a rock sketched in lighter strokes as the guide.
- ngmHw0apHsI — Blender Grease Pencil frog colouring (S, 571 s)
  A green frog with a red arc under it and a layer context menu with a red arrow. Teaches layer menu options (merge, mask) when colouring.
- sB2dH7WciiQ — Blender Grease Pencil flying bird course (S, 1659 s)
  A cyan bird with a light-blue wing fill layer being drawn with an Ink Pen; ghost wings in grey show the previous poses. Teaches drawing the wing as its own layer so it can be animated separately.
- cprYwZ9sFSo — Blender Grease Pencil anime eye (S, 1816 s)
  A purple anime eye in a 2D frame with the editor-type menu open. Teaches switching editor panels to Shader / Compositor for a colour pass.
- 8fMj429jL2s — Blender compositing nodes for Grease Pencil (S, 588 s)
  Render Layers node to Composite with a single added effect node dropped between. Teaches adding a glow or colour node in the compositor.
- i38307sEZKY — Blender Geometry Nodes on drawn shapes (S, 920 s)
  A white blob with hatching and a node graph with an integer input named like "emotion". Teaches driving a drawn object with geometry nodes.
- 6nYkPkssAes — Tahoma2D / OpenToonz rough bounce (S, 1029 s)
  A snowman-like blob drawing and its squashed and stretched poses on a frame strip, red playhead and many keys on the timeline. Teaches drawing a squash and stretch sequence on a frame strip.
- PDcddYKM5cI — Tahoma2D face roughing with tablet inset (S, 509 s)
  A boxy bird face drawn with a hexagon colour picker and a hand-on-tablet picture-in-picture. Teaches roughing a character head with a wide construction shape first.
- QWW0mSGIJbA — Tahoma2D chibi walk rough (S, 969 s)
  A tiny walking character drawn in grey construction lines and a hand/tablet inset. Teaches a walk-cycle rough in grey before inking.
- H_Btu8QpceQ — Tahoma2D camera capture of paper drawings (S, 640 s)
  A paper drawing on a light box with a pink capture frame and a Capture panel (histogram, upside-down, BG reduction, Onion skin, Interval timer). Teaches capturing hand-drawn paper pages straight into the timeline.
- -PhFx0hFyyc — Tahoma2D vector squash ball (S, 913 s)
  A pink filled circle with a black outline stretches tall, then wide, then squashes small and returns. Teaches a four-pose squash and stretch with the Geometric tool.
- pqzrBA2k7tw — Tahoma2D blank setup (S, 531 s)
  An empty white canvas, hexagon colour picker, bare timeline. Setup-only screen; the lesson is not visible on the sampled sheet.
- 9SLhbSD0Yqg — brush pack download (S, 443 s)
  A blurred GitHub page for "Dieterle-Brushes-v4.zip" and a Downloads folder window. Teaches fetching a community brush pack and installing it. Treat the source as untrusted until scanned.
- wouSLP3AI88 — Tahoma2D FX schematic glow (S, 643 s)
  A chibi hooded character; a node schematic of FX is built and the result glows white. Teaches adding a glow via the FX schematic.
