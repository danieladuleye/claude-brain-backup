---
tags: [animation, study, lesson-review]
status: active
date: 2026-12-09
---

# Animation Study: UI Logos tier (ui_logos, 2 videos)

Source: `D:\Assets\05 Guides and Research\Animation Study\studied\ui_logos\`
Evidence: both videos have a **transcript.txt** (read in full) plus 19 sheets each (one read each from the duplicate copies in `roblox_ui_tutorials`). Both IDs are also listed in the Roblox UI Tutorials note as duplicates. There are no loose, unanalysed `.mp4` files: the two plain `.mp4` files in the folder are the same videos as the two study sub-folders.

## (a) Rules to apply

1. Logo canvas: 3800 x 2000 px at 300 dpi gives room for a big wordmark and clean extrusion.
2. Background: radial gradient, black stop set to E9901C (orange), white stop to F5C92A (yellow), Reverse ticked, scale 250.
3. Font: Luckiest Guy, 600 px, tracking 45; use Warp Text, Style Arc, Horizontal, Bend +23%, Vertical distortion +1%.
4. Face fill: Layer Style, Gradient Overlay from FFB907 to FF85A (as spoken), scale 150, angle 90.
5. Stack the effect by copying the text layer below and nudging it with the arrow keys: first copy = colour overlay E55F00 (orange), nudged right and down one tick; second copy = colour FFFAC6 (cream) with an 18 px stroke in the same colour; third copy = navy 18104A with a 28 px stroke.
6. Group those layers (Ctrl+G) and then build the extrusion in a second group.
7. Extrusion method: duplicate a layer (Ctrl+J), Free Transform (Ctrl+T) with aspect ratio locked, scale horizontally to 99%, nudge down one tick, press Enter, then repeat with Ctrl+Alt+Shift+T five times; put all copies in a group, colour overlay and stroke E55F00.
8. Outline of the extrusion: copy that group, repeat the Ctrl+Alt+Shift+T steps another five times, change colour overlay and stroke to navy 18104A, stroke size 40 px, then copy the layer style and paste it onto the other group layers.
9. Shadow: copy the top extrusion layer, name it "shadow", move it below the group, scale horizontal to 83% and move down, opacity 90, fill 0, no stroke, colour overlay multiply 50% opacity colour 893700, drop shadow multiply 50%, angle 30, distance 0, spread 50, size 60.
10. Finish: group all effect layers, Ctrl+A, then align vertical and horizontal centres to the document.
11. For 2D game animation, use a base mesh in Blender as the drawing reference: rig it on mixamo.com (place markers, auto-rig), pick a walk cycle, download FBX, then trace it on a Grease Pencil layer.
12. Customise a Mixamo walk in the Graph Editor: lean the body by moving the spine rotation curve up or down; speed it up or down by selecting all keyframes and scaling horizontally (example: fit into 30 frames and animate on 3s); exaggerate arm swing by scaling the curve vertically.
13. Trace the key poses of a walk cycle first, then add the character design on top (a Batman example) and reuse lines with copy and scout mode.
14. Draw a rough pass, lower its opacity, then clean the lines on a new layer and close gaps before colouring.
15. Check the licence of any Mixamo or mocap animation before commercial use.

## (b) Apply to Roblox

- **Game logo**: use the cartoon text recipe at 3800 x 2000, export the finished logo as a transparent PNG, and import it as an ImageLabel (loading screen, title, thumbnail). Change the colours to match the game's palette (the scene's own palette, not generic yellow) by editing the colour overlays only.
- **Layers as assets**: keep the group structure so the face, outline and extrusion can be exported separately for animated title reveals (scale in the face, slide the extrusion).
- **Thumbnail text**: the same stacked-offset trick (copy layer, nudge, change colour) gives a fast sticker-style text for thumbnails.
- **2D animation for pets and cutscenes**: the Mixamo to Blender Grease Pencil flow is a cheap source of correct motion for a 2D animated intro or a trailer; apply 3s timing.
- **Cutscene acting**: the lean-the-spine curve edit is a quick way to give an NPC a "tired" or "aggressive" posture from one stock walk.

## (c) Per video

- CljGkkmH-Z0 — Easy 2D animation with Blender Grease Pencil, mocap and a base mesh (T, 332 s)
  Rig a base mesh on mixamo.com (FBX or OBJ upload, place markers, auto-rig), search for a walk cycle, preview, download FBX. In the Blender Graph Editor: move the spine rotation channel for a forward lean, scale keys horizontally to compress to 30 frames for animating on 3s, scale curves vertically for stronger arm swing. Add a Grease Pencil object, trace the key poses on a new layer, then dress it as a character; rough pass, lower opacity, clean pass on a new layer. Warns that mocap may be copyrighted and that learning traditional drawing still matters.
- TsOM3BVnp8c — Cartoon 3D text effect in Photoshop (T, 336 s)
  Full numeric recipe (document 3800 x 2000, 300 dpi; radial gradient E9901C to F5C92A, scale 250, reversed; Luckiest Guy 600 px tracking 45; Arc warp +23% horizontal, +1% vertical; gradient overlay FFB907 to FF85A, 150, 90 degrees; orange offset copy E55F00; cream copy FFFAC6 stroke 18 px; navy copy 18104A stroke 28 px; extrusion via Ctrl+Alt+Shift+T x 5 at 99% horizontal; navy outline group stroke 40 px; shadow layer at 83% horizontal, opacity 90, fill 0, multiply 893700 at 50%, drop shadow distance 0 / spread 50 / size 60, angle 30). The sheet shows the CARTOON result: yellow-orange gradient face, cream inner stroke, navy outer stroke and a stacked orange extrusion.
