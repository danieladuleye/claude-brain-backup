# T11: Praize3d low-poly BMW M8 series (exterior + interior), followed second by second

The series starts at `IJFd6qSwhHQ`, #6 in Daniel's 26-tutorial list. It has 15 episodes, about 8 hours in total:
- **Exterior:** episodes 1–6, plus the taillight and the rim.
- **Interior:** episodes 1–6, plus the seat.

How the study runs:
- `prep_series.py` downloads every episode and transcribes it.
- `frames_1fps.sh` pulls **every second** (CUDA AV1 decode).
- `second_sheets.py` merges seconds where the screen did not change and lays the rest out as 4×3 sheets in time order.
- Episode 1 is 3,548 seconds, which gives 2,896 distinct seconds on 242 sheets.

This is a study build: it follows his steps to learn the method. Our own car comes later, built with the same method.

## Episode 1: roof, hood, front bumper (59:08)

### 0:00–0:11 Finished model preview (seen)
- Random object colours show every panel as its **own object**:
  - hood, roof
  - front door, rear door, rear quarter
  - front and rear bumpers
  - fenders
  - lights, wheels
- That is the same construction as car_18.
- Outliner collections: `blueprint`, `body`, `trash`, `wheel`, `interior`, `door 1`.
- Status bar for the finished scene: **Verts 15,562, Faces 12,070, Tris 27,268, 59 objects**, nearly twice car_18's 14.4k tris.
- The body object has a Mirror modifier: axis X, **Clipping on, Merge 0.001 m**.

### 0:12–1:42 Blueprint setup (seen)
- He uses a single blueprint sheet (`bmw-m8-gran-coupe-…sketch.jpg`). It is grey grid paper with four views:
  - front (top left)
  - side (top right)
  - rear (bottom left)
  - top view (bottom right)
- Dimensions printed on the sheet (mm), which match BMW's own figures for the M8 Competition Gran Coupe:
  - length 5098, wheelbase 3027, front overhang 950, rear overhang 1121
  - width 1943, 2137 with mirrors
  - track 1626 front, 1660 rear
  - height labels 1031 / 940 / 1420
- **Four Image Empties, all showing the same sheet** (Add > Image > Reference, then the Empty settings):
  - Size 5 m, Offset X −0.50 / Y −0.50
  - Depth: Default; Side: Both
  - Show in Orthographic and Perspective
  - **Opacity 0.615** (dropped from 1.0)
- Each empty is rotated to its view axis: top lies flat; side stands in the XZ plane; front and back stand in the YZ plane.
- Each empty is slid so its own drawing sits centred on the origin (side view: the car centred, wheels on the ground line).
- The front and back empties are then pushed away along Y so they don't block the car.
- He checks each one in its ortho view (numpad 1, 3, 7, Ctrl+1).
- All four empties go into a new collection, `blueprint` (M > New Collection).

### 1:42 Roof (in progress)
- **1:43–1:46** Top view: Add > Plane and scale it over the roof area, inside the roof outline.
- **1:47** Edit mode: select the left half and Delete > Vertices.
- **1:49–1:51** Add a **Mirror** modifier: X axis, **Clipping**, Merge 0.001.
- **1:53–2:31** Top view, zoomed on the roof:
  - He moves vertices and edges onto the roof outline: the front edge to the windshield header line, the side edges to the roof rail, the rear edge to the backlight top.
  - At 1:59 he glances at a real reference photo (green M8 roof and mirror).
  - Around 2:29 the status bar shows "scroll wheel for number of cuts", so he adds loop cuts across the roof.
- **2:31–2:42** Top view: loop cuts across the length (about 5 cross loops) and one lengthwise loop. Each new edge is slid onto a blueprint line (`G` then `X`/`Y` constrained).
- **2:43–2:44** Orbit to check: still a flat plane.
- **2:45–3:36** **Side view (numpad 3)**. He works through every cross loop of the roof, front to back. He selects each loop and moves it **only in Z** (`G Z`) onto the roof line of the side blueprint.
  - The front loops go down the windshield header curve and the rear loops down the backlight curve.
  - He also slides loops in Y so the front edge sits on the windshield top line.
  - **3:29** He zooms out and checks the whole profile.
- **3:37–3:38** Perspective check: the roof now has its side profile.
- **3:39–3:41** **Front or back view (numpad 1)**. He drops the outer vertices to give the cross section its **crown**: the outer column goes down to the roof rail line, the middle stays high. He checks against the 1943 width.
- **3:43–4:25** Side view again, refining loop by loop: the roof front corner, A-pillar start, the "1031" B-pillar mark, the "940" rear door mark.
  - He keeps the cross loops lined up with features: windshield top, B-pillar, C-pillar.
  - **3:47** He checks the green reference photo.
- **4:26–4:28** Perspective: the roof is a curved grid of about 6×4 quads per half.
- **4:29–4:44** Top view: the outer edge column gets an **extra lengthwise loop near the edge** (the roof-rail band). He slides it onto the roof rail outline that curves in at the front and rear.
- **4:45–4:49** Perspective (object mode, smooth shade off): one curved roof sheet, still no thickness.
- **4:50–5:26** Top view, then side view: **extrude the front outer corner edge down the A-pillar**.
  - He extrudes (`E`) and steps down along the A-pillar line, checking top, side and the photo at each step.
  - The A-pillar is part of the roof object, **not** a separate piece.
- **5:27–6:13** He alternates side and top view and adds loops along the A-pillar strip.
  - **5:50** He selects the whole strip (orange), then refines it so its outer edge follows the A-pillar (the windshield side line) in top view and its height follows the side view.
  - **6:11** Photo check.
- **6:14–7:00** He snaps verts with **Shift+S (Selection to Cursor / Cursor to Selected)**, then refines the A-pillar strip in side view down to the mirror and door corner.
  - **6:36** Perspective: the roof and A-pillar strip form one L-shaped sheet.
  - **6:37–6:50** Top view: the A-pillar bottom is extended forward to where the hood, fender and windshield meet (the cowl corner).
- **7:01–7:02** Perspective check.
- **7:03–7:11** Top view and photo checks of the A-pillar base.
- **7:12–7:36** **Front view**, then **back view**: the roof cross-section edge drops onto the windshield-top and backlight-top curves (crown). At **7:28 and 7:36**, the back view shows the roof's rear edge with the C-pillar side going down.
- **7:37** Perspective: roof plus A-pillar strip running down to the cowl.
- **7:38–7:44** Top view with a solid roof. He compares it with a reference photo board (several photos of the M8 from all sides).

### Transcript, episode 1 (whisper `small.en`, VAD)
The narration is sparse; most of the video is music. The text that is narrated:
- 0:25 "Go to the top orthographic view and add the blueprint… line up at the center of the Y axis."
- 0:33 "duplicate the reference for the side and let the wheel line up with the green horizontal line."
- 0:39 "duplicate for the front and back, then match it with the axis."
- 1:31 "turn on opacity in the image properties and also uncheck perspective so the reference won't show in the perspective view, but only the orthographic view."
- 1:40 "Add a plane… add a loop cut at the center using CTRL R." 1:52 "Delete the vertices at the side and add a mirror modifier."
- 1:58 "start moving out vertices to line up with the roof." 2:02 "Add two loop cut at the center and match it up with the reference." 2:14 "Add extra loop and place the vertices according to the blueprint."
- 2:26 "go to the side and move the plane up and start pulling out vertices."
- 2:48 "the blueprint is not perfect, but I am trying to get it right by following the reference pictures."
- 8:20 "Remember to save your file. For the hood, pull out a single vertex to the left and make it clip."
- 9:06 "add extra vertices and match the blueprint." 9:09 "Pull out vertices to the end and position it too by switching views." 9:30 "add extra vertices and place it to match the blueprint."
- 9:34 "This blueprint lacks details, so I am following my reference picture to get the right shape."
- **7:45–8:15** He switches between top view and a photo board of real M8s from every angle (top shot of a blue M8, green M8, grey M8). In front view (7:54–7:57) he sets the crown. In top view (7:58–8:15) he **adds a lengthwise loop near the centre line** for the roof's double bubble.
- **8:16–8:48** Perspective, edit mode, comparing with the top photo:
  - He selects the **lengthwise face strip just off centre and drops it slightly in Z**. That gives the carbon roof's two-channel "double bubble".
  - Front view (8:19–8:36): he checks the dip against the blueprint's windshield-top line.
  - 8:42 Smooth shading shows two shallow channels.
- **8:49–8:51** Object-mode check: **roof done**. It is a single sheet with no thickness and no solidify. The A-pillars run down to the cowl corners (full frame `full/roof_543.png`).
- **8:52–9:01** Ctrl+S: saved as `bmw m8.blend`.

**Roof summary.**
- Grid of about 7 cross loops × 5 lengthwise loops per half: centre, the double-bubble channel pair, mid, and the rail band.
- A two-quad-wide A-pillar strip is extruded from the front outer corner down to the cowl.
- Every vertex was placed by eye in top, side and front views, with constant checks against photos.

### 9:03 Hood (in progress)
- **9:04–9:15** Top view:
  - He selects the vertex at the A-pillar base (cowl corner) and **extrudes single vertices toward the centre** along the windshield-base line, the bottom curve of the windshield in the top blueprint.
  - The last vertex snaps to the centre with mirror clipping ("pull out a single vertex to the left and make it clip").
  - That gives an edge chain: the hood's rear edge, in the same mesh as the roof.
  - Front view (9:06): he sets the heights of those verts on the cowl curve.
- **9:16–9:49** He switches between top, side and front views, extruding **single vertices** from the cowl corner forward along the **hood shut line** (where the hood meets the fender) to the nose. Each new vertex is placed in top view, then its height is set in side view (and front view at 9:30–9:35), so the chain follows the 3D shut line. Photo checks at 9:41 and 9:42 (blue M8 from the front at three-quarters height).
- **9:50–10:33** Side view: sets the heights of the shut-line chain along the fender top. Front and top views: the **front edge of the hood** is extruded from the nose corner inward, just above the kidney grille, and clipped to the centre. Photo checks of the hood creases (10:11–10:20).
- **10:34** Perspective: the hood is so far **only an outline of edges** (cowl edge, shut line, nose edge).
- **10:35–11:25** Top view:
  - From the cowl edge he extrudes another vertex chain forward along the hood's **inner character line**, the raised "power dome" crease that runs from the cowl to the top of the kidney.
  - He does side-view height passes (11:00–11:25).
- **11:26–11:27** The perspective frame (`full/hood_687.png`) shows the cage per half: cowl edge, outer shut line, inner crease line. The shut line and crease meet in a point at the nose. **Outline and character lines come first; faces come later.**
- **11:28–12:10** Top view with many photo checks (blue M8 top-down, photo board):
  - He adds a **third chain between the shut line and the crease**, plus more verts on each chain, and slides them onto the blueprint's hood lines.
  - 11:49: **Merge menu (M > At Last / At Center)** to join chain ends.
- **12:11–12:47** Side and front views: height passes on the three hood chains (crease, mid, shut line). 12:26, 12:43 and 12:48 show the perspective cage. Photo checks of the grey M8 front.
- **12:48–12:52** Object mode: the hood cage is complete (3 chains per half, joined at the nose).
- **12:53–12:56** Top view: **fill the centre panel**. He selects the inner crease chain plus its mirror side (the clip) and presses `F` / fill, giving the big centre face between the creases (12:55, grey).
- **12:57–13:14** Front view: he sets heights of the centre panel's edges so the dome rises toward the centre.
- **13:15–13:21** Perspective, then top view: **loop cuts on the filled centre panel**. One lengthwise cut down the middle and about 6 cross cuts (13:20 shows a 2×7 grid).
  - 13:16 and 13:24: **Merge (M) At Last** to snap a cut's end vert onto a chain vert.
- **13:22–13:32** Top view: **connect each cross loop of the centre panel to the matching vertex on the crease chain** (vertex pair, then `J` / connect, or by merging), so the cross loops continue to the crease.
- **13:33–13:45** Front view: fix heights.
- **13:46–13:52** Perspective: the centre panel is a smooth dome. The outer strips (crease to shut line) are still open.
- **13:53–14:06** Top view:
  - **Fill the strip between the crease and the shut line** (13:54).
  - The cross loops are carried through: each cross loop now runs from the centre to the shut line.
  - He moves verts at the nose so the strip ends in a point at the kidney corner.
- **14:07–14:17** Perspective checks: **the hood is one continuous quad sheet**, still in the same object as the roof, with a gap at the cowl. He compares it with the photo board (14:15).
- **14:18–14:47** Perspective, front and side views:
  - 14:23: he selects the outer strip (orange) and drops it so the hood **falls off toward the shut line**.
  - 14:28–14:36: front-view heights.
  - 14:39–14:43: he adjusts the nose corner verts in perspective.
  - Photo checks throughout.
- **14:48–15:22** Top view: he slides verts so every lengthwise loop follows a blueprint hood line, then checks the hood in perspective (14:49–14:58: a smooth hood, with the cowl edge separate from the roof).
- **15:23–15:36** Side view: a height pass on the shut-line chain and the cross loops.
- **15:37–15:48** Top view. 15:38: he selects the outer front corner face. **15:43, the hood topology** (`full/hood_943.png`, one half):
  - **6 vertex rows** from the cowl to the nose and **6 vertex columns**: centre, mid, crease pair (two close columns that make the crease sharp), mid-outer, shut line.
  - That is about 5×5 quads per half. The outer strip tapers to a point at the nose corner beside the kidney grille.
  - The crease is two columns about 4 cm apart: **a sharp crease made from two close loops, not a cut groove.**
  - 15:45–15:47: the hood checked as solid in top view. Saved (15:46 status bar).
- **15:49–16:43** Top view, then front view. Lots of photo checks of the hood nose and the kidney top (green M8 three-quarter front, 16:17–16:34). The hood's front edge is brought down onto the kidney-grille top line in front view; the centre verts sit just above the BMW badge.
- **16:44–16:45** Perspective: the hood seen from the front shows the dome and creases.
- **16:46–17:13** Top and side views: the nose of the hood is pulled forward and down (a hood lip over the kidneys). The nose corner verts follow the headlight top line in side view (17:02–17:11).
- **17:14–17:43** Front view, then top view:
  - 17:22: he **fills the triangle gap** between the outer strip and the nose (an orange face).
  - 17:24–17:25 and 17:35–17:36: perspective checks. The hood now has a front lip and corners down to the headlight line.
  - 17:39: underside view (the sheet is single-sided).
- **17:44–18:12** Front view and perspective:
  - The front edge row is **extruded down** to form the nose panel above the kidneys.
  - 17:58–18:09: perspective from below. The nose lip verts are adjusted; he extrudes the nose edge (orange at 18:06) and merges it.
- **18:13–18:29** Front view. Merge menu (18:21, 18:24 "At Last"): the hood corner verts are merged to tidy triangles. 18:24 shows the faces of the outer strip selected. 18:27–18:29: perspective, hood done.
- **18:30–18:44** Top view, wireframe: he moves the nose verts (the hood front tip by the badge) so the cross loops run evenly into the nose.
- **18:45–19:33** Top view and front views: he carries the cross loops through to the nose and sets the nose height in side view (19:02, 19:13–19:18). 19:25: outer strip faces are selected and **Merge By Distance** clears doubles ("Removed 1 vertices" in the status bar).
- **19:34–20:15** Side view (19:34: the shut-line strip is selected and its height checked), then top and front views. The hood edge verts are moved onto the headlight top line. 20:08–20:15: perspective, the hood surface with its edge row (20:10: all of it selected, smooth check).
- **20:16–21:23** **Fender top strip**:
  - Top view: from the hood shut-line edge he **extrudes the edge outward (`E`, then X)** to make a narrow strip along the fender crest, from the nose corner back to the A-pillar base.
  - Side view (20:44–21:23): each vertex of the new outer edge goes onto the fender crest line, the long line from the headlight to the mirror. The rear end meets the A-pillar strip's bottom.
  - Front view (21:05): the crest's height and width.
- **21:24** Perspective: roof, A-pillars, hood and fender-top strip are **all one mesh** at this point.
- **21:25–21:39** Top view: he refines the outer verts of the fender strip, connecting the strip's rear end to the A-pillar base. Side view check (21:28–21:39).
- **21:40–21:43** Perspective, object mode. Saved. Photo check.
- **21:44–22:07** Fender crest strip: more vertex fixing in side, top and front views.
- **22:08–22:34** Long PureRef reference check: blue and green M8 photos of the fender crest and the area where the headlight meets the hood. Several times per chapter he stops and studies photos, not the blueprint.
- **22:35–23:11** Side view. He **extrudes the fender strip down a second row** along the lower line, the shoulder line running from the headlight corner to the front door.
  - Each vertex goes onto that blueprint line one by one (G Z, G Y).
  - 23:02: the rear faces near the A-pillar base get the same treatment.
  - 23:11: both rows selected (orange). The fender is now a 2-row strip wrapping down from the hood edge.
- **23:12–23:31** Perspective checks (23:25: the side outline). Photo checks.
- **23:32–23:58** Top and front views: the outer edge near the mirror and A-pillar base is pulled out to the body width. Front-view check at 23:38–23:48.
- **24:00–24:03** **X-ray / wireframe top view** to see every hidden edge, then the outer column is fixed.
- **24:04–24:10** Side view; 24:10: the outer loop is selected (orange) along the fender.
- **24:11–24:22** Object-mode perspective and top views. One mesh so far: roof, A-pillar, hood and a 2-row fender crest.
- **24:23–24:38** Side view vertex tidy. **24:37: right-click > LoopTools** (Bridge, Circle, Curve, Flatten, Gstretch, Loft, Relax, Space). He uses **Space** or **Relax** to even out a loop's vertex spacing, not placing each by hand.

### Front fender side and wheel arch (24:39–27:33)
- **24:39–24:52** Side view: LoopTools again (24:42). Front view (24:46): the crest edge matches the headlight top. **Rear view (24:51)**: the body silhouette is checked against the rear blueprint width (1943 overall, 1626 track).
- **24:53–24:59** Rear and front views: the outer column is pulled out to the 1943 mm body width.
- **25:00–25:18** **Wheel guide cylinder**:
  - Snap the cursor to the wheel centre (Shift+S > Cursor to Selected, or the cursor is placed on the wheel hub).
  - Add a **Mesh > Cylinder** (Shift+A); in side view rotate it 90° on X and scale it to the **tyre outline** on the blueprint (25:06–25:16).
  - Perspective (25:17): a flat disk, about 0.27 m wide, at the front wheel. A separate object ("Cylinder"), used only as a modelling guide, **not** part of the body.
- **25:19–25:28** Top and rear views: the cylinder's width and outer face are set to the track (1660/1626 dims). The tyre's outer face is the target for the arch lip.
- **25:29–25:46** Side view: **from the fender's lower edge he extrudes single vertices down around the tyre** (E, then place), so a vertex chain hugs the top of the wheel arch with a small gap above the tyre (arch radius about 1.1 × tyre radius). Photo check at 25:42.
- **25:47–26:03** **Rear view**: the arch-chain verts are pushed in or out (G X) so the arch edge sits **just outside the tyre's outer face**. The fender bulges out over the wheel; the M8 has wide hips.
- **26:04–26:32** Side view: photo checks (grey M8, red calipers). Then **knife/connect** so the arch chain links up to the fender rows; faces are filled (F) between the 2-row fender strip and the arch chain. 26:13–26:32: each new vertex is set by eye.
- **26:33–26:42** Wireframe top view: the arch verts stay inside the body outline.
- **26:43–26:50** Side and perspective: **fender rows 1–3 now reach the top of the arch**. The faces over the arch are a fan of quads radiating from the arch.
- **26:51–27:04** Perspective: the cylinder sits inside the arch. Photo checks of the fender over the wheel. 26:58–27:03: an extra **cut loop** between the fender rows and the arch, placed at the arch's shoulder line.
- **27:05–27:22** Perspective and top view: arch-lip verts go out to the tyre face. 27:14–27:15: **the strip right over the arch is selected (orange)**, the arch "eyebrow" faces.
- **27:23–27:33** Side view: the arch row is relaxed; 27:32–27:33 the outer loops are selected and checked in the side outline.
- Lesson: **the wheel arch is shaped from a guide cylinder at the real tyre size.** The arch lip is a vertex chain kept about 4–6 cm off the tyre, in both side and rear views.
- **27:34–27:47** Perspective orbit. Saved ("Saved 'bmw m8.blend'" in the status bar).
- **27:48–28:00** Side view: **an arch-lip band**. The arch chain is extruded outward (a 1-quad-deep strip about 6–8 cm wide) all the way round the wheel opening, from the front bumper line to the sill behind the wheel. It is a flat flange that follows the arch.
- **28:01–28:17** He fills the area **between the rear of the arch and the door's front edge**:
  - Extrude a vertex from the fender's rear corner down to the arch band.
  - **Merge** (M) > At Last / At Center at 28:04 to weld it to the existing vertex.
  - Faces are filled one at a time (F).
- **28:18–28:36** The arch-lip band is continued down behind the wheel to the **sill line** (28:22–28:29), each vertex snapped to the blueprint arch.
- **28:37–28:39** Perspective: fender, arch band and rear fender patch are all one sheet with the hood and roof.
- **28:40–29:03** **The fender rear panel** (the area between the arch and the door, under the M8 side gill):
  - A face is built by extruding the fender's lower edge (28:41–28:47); it is the grey triangle and quad visible.
  - It is extended down to the sill (28:50–28:58) and back to the **door shut line** (28:59–29:03). The face's rear edge sits exactly on the door gap line on the blueprint.
- **29:04–29:21** Perspective, top view and photo checks. The fender's rear panel is pushed out in top view to the body width, so the side is not flat.
- **29:22–29:33** Side view: **the side gill** (the M8 vent behind the front wheel). Verts are placed on the gill outline and **knife-cut / connected** so its outline exists as edges inside the fender panel. It is not cut out yet.
- **29:34–29:57** Perspective, top and photo views: the panel's width is checked against the tyre. The bottom edge stays just outside the tyre.
- **29:58–30:14** Side view: **the triangle at the A-pillar base, above the gill** (between the fender crest, the door line and the mirror) is filled with quads and the verts are aligned.
- **30:15–30:29** Photo check of the green M8's front quarter. Top and perspective: the vertex at the mirror base / fender rear corner is pushed in or out so the surface turns the corner smoothly into the door.
- **30:30–30:40** Side view: the last fender faces are tidied. 30:37–30:40 perspective: **the front quarter is complete**: roof, A-pillar, hood, fender crest, fender side, arch-lip band and the fender's rear panel up to the door line, all one mirrored sheet.
- **30:41–30:54** Perspective and photo checks. Rear view: the arch-lip band's outer edge is checked against the tyre face.

**Body mesh stats at the end of the hood and fender chapter** (full-res frame at 30:56): object "Plane" (roof + A-pillar + hood + fender crest + fender side + arch band + fender rear panel).
- **157 verts, 277 edges, 121 faces, 237 tris for the half**; the mirror doubles it. Blender 4.1.0.
- The scene holds blueprint (4 empties), Cylinder (wheel guide, hidden), Plane.
- That is very light: about 240 quads for the whole front body skin. car_18's body is in the same range.

## Front bumper (30:55 onward)
- **30:55–30:58 Start of the bumper. It is a SEPARATE OBJECT** (car_18 rule confirmed):
  - Front view, zoomed into the headlight. He selects the hood's **front-lip edge above the headlight** (2 verts, 1 edge, from the grille corner to the headlight's inner corner).
  - **Shift+D** duplicates it, then **P > Selection**. The new object "Plane.001" keeps the Mirror modifier (Clipping, Merge 0.001).
  - The bumper starts exactly on the hood's front edge, so the two panels **meet with no gap and no overlap** (a fixed seam, like car_18).
- **30:58–31:10** Front view, editing Plane.001: single verts are extruded along the **headlight's lower outline** and the **bumper's upper edge**, around the headlight's inner corner toward the grille.
- **31:11–31:23** Photo check. Side view (31:15–31:20): the new verts are placed on the headlight's underside line. Front view: each vertex is fixed.
- **31:24–31:47** Side and front views: the bumper's top chain runs **along the headlight's lower edge**, from the grille corner around the headlight's outer corner, then up the fender's front edge to meet the fender. The headlight hole is left **open**; the headlight is a separate part later. 31:38 and 31:48 perspective: the chain is a wire with no faces yet.
- **31:48–32:22** Perspective and side views: the chain's verts are moved onto the **fender's front edge** so the bumper chain sits exactly under the fender's lowest row (fixed seam, no gap). 32:01–32:17: front view, the outer-corner verts pushed out to the fender's width.
- **32:23–32:39** Side view, object then edit mode: **a vertex chain is extruded down the front of the wheel arch** (the bumper's rear edge), from the headlight corner to the bumper bottom. It follows the arch curve, about 5 cm in front of the tyre.
- **32:40–33:07** Front view: that chain's verts are pushed out (G X) to the **bumper's outer silhouette**. In front view the bumper side is a near-vertical line just inside the tyre's outer face.
- **33:08–33:29** Photo checks (dark grey M8 front three-quarter). Side view (33:22–33:29): a chain along the **outline of the side air intake's rear edge** (the vertical line behind the big corner intake).
- **33:30–33:46** Front view: the intake's rear edge is set in X. Side view: **a chain along the bumper's lower edge** (the line just above the splitter) runs forward from the arch.
- **33:47–34:01** Side and front views: bottom chain verts placed. Faces filled between the arch chain, the intake-edge chain and the bottom chain: a **narrow vertical side-corner panel** (dark faces at 34:07–34:17).
- **34:02–34:04** Perspective: the bumper so far is the headlight-under chain plus the side corner panel, a separate object (orange outline only on Plane.001).
- **34:05–34:29** Photo checks. Front view: verts are placed along the **headlight's lower edge from the inside**: the bumper's top edge between the grille and the headlight (34:13–34:27). Side-view check at 34:28.
- **34:30–34:40** Top view: the bumper chain under the headlight curves in plan, following the hood's front curve. Side check.
- **34:41–35:09** Many photo checks (grey M8 headlight close-ups). Front view: **a chain along the line that runs from under the headlight's inner corner down and out toward the corner intake** (the "fang" line of the M8 bumper). It is placed on the blueprint, then corrected against the photos.
- **35:10–35:34** Side view: the fang-line chain's depth is set; it bends back toward the arch. Front view: more chain verts.
- **35:35–35:36** Perspective: **the bumper is still an edge cage** (orange wires): headlight-under chain, fang chain and corner chain. Only the side corner panel has faces.
- **35:37–36:09** Long photo study of the intake shape. Front view: a chain is extruded **from the headlight's inner corner horizontally to the kidney grille's outer lower corner** (the line under the headlight that frames the top of the bumper).
- **36:10–36:39** Top view: the chain under the grille runs **to the centre line** (36:17: clipped to x=0). In top view it follows the nose curve, slightly behind the hood lip.
- **36:40–36:54** Perspective of the cage. Photo checks. Side view: the **lower edge of the side corner** is set.
- **36:55–37:24** Front and side views: the corner intake's rear edge and the outer bumper edge are refined. 37:07–37:12: new edges join the arch-front chain to the fang chain, setting out the **quads of the bumper side** (the area in front of the wheel).
- **37:25–37:47** **Back on the body object "Plane"**: the **arch-lip band continues in front of the wheel, down to the bumper bottom** (37:33–37:47), as a vertical flange strip. The bumper's side then meets this flange. The arch flange belongs to the body/fender, not the bumper.
- **37:48–38:28** Side view, Plane.001: the **bumper side quads** are filled (F), between the arch flange, the corner chain and the headlight-under chain. 38:24–38:26: a grid of about 3 × 3 quads in front of the wheel.
- **38:29–38:41** Perspective and front views: the side faces are checked for their bulge. 38:40: underside view: the bumper's bottom edge.
- **38:42–38:57** Top and front views. Photo check of the gold M8's corner.
- **38:58–39:17** Front view: **the faces between the headlight-under chain and the fang line** are filled (39:14: a quad, selected in orange). It is the narrow "cheek" strip under the headlight's outer half.
- **39:18–39:36** Long photo study (gold, grey and red M8s) of the headlight-to-intake transition. Perspective: the cage (orange) shows the fang line dropping to the intake.
- **39:37–40:12** Front, side and perspective views: the cheek faces are filled toward the grille corner. 39:44–39:47: side view, the bumper side quads (about 3 rows × 4 columns) between the arch flange and the intake's rear edge are tidied. 40:06 perspective: the bumper side wraps round the corner, with the arch flange beside it.
- **40:13–40:30** Front view: a triangle/quad fan fills **the space between the headlight's inner corner, the grille corner and the fang line** (40:25–40:30).
- **40:31–40:44** Perspective: **the bumper's upper "cheek" surface is now filled from the grille corner to the wheel arch**. The intake hole and the centre under the grille are still open.
- **40:45–41:12** Front and side views: the vertex grid of the side (in front of the wheel) and of the cheek is refined; a **vertical loop runs from the headlight corner down to the bumper bottom**. Photo checks.
- **41:13–41:28** Side and perspective views: the bumper's outer surface. 41:19–41:20: the bumper wraps round the front-quarter corner; the separate object's outline is orange.
- **41:29–41:57** Front view, zoomed to the lower corner: **the bumper's lower outer corner** is built down to the splitter line (41:32–41:41). Its faces bend out at the bottom: the **lip flare**. Side view: the bottom row of the side quads (41:43–41:55). 41:57: perspective of the bumper so far, separate from the body.
- **41:58–42:21** Perspective and front views. Long photo study (grey, red and gold M8s) of the **corner intake's inner edge**, the blade between it and the centre intake.
- **42:22–42:51** Front view: a **chain along the corner intake's inner edge**, from the cheek down to the bottom. Side view: its depth (42:27–42:31), sloping back toward the bottom.
- **42:52–43:20** Front and side views: **the splitter / lower lip**. A chain along the bumper's bottom edge (43:13–43:20: highlighted green edge at the splitter line), from the side corner forward and in toward the centre.
- **43:21–43:46** Photo study of the red M8's splitter. Top view: **the bottom chains run across to the centre** (43:24–43:30), following the nose curve in plan.
- **43:47–43:59** Side view: the lower chain is fixed. Perspective (43:54–43:59): **the lower bumper is wire outlines**: the corner intake's inner edge, the centre-intake outline, the splitter line and the centre-line connections. Faces only on the upper cheek and the side.
- **44:00–44:19** Front view: **the blade between the corner intake and the centre intake** is filled: one long slanted quad strip (44:11–44:14), with its inner edge on the centre intake's outline.
- **44:20–44:31** Side view: the blade's depth; it slopes back toward the bottom. Front view check.
- **44:32–44:48** Front view: the blade's quads are split (44:35: the selected face), the strip is connected to the cheek above. Perspective (44:47–44:48): the bumper side is a 4 × 4 quad patch that wraps from the arch to the intake, all one sheet.
- **44:49–45:02** Side view: a vertex at the front-corner fang tip (44:49–44:51). Perspective under the nose (44:52–44:59): the **blade strip** (the corner intake's inner edge) is a separate-looking vertical quad strip hanging under the cheek. Its top vert is merged to the cheek's lower edge (44:58–44:59: the green edge runs across).
- **45:00–45:25** Top view (looking down at the nose): the **splitter chain follows the nose plan curve**, a thin dark band just inside the blueprint's outer bumper line. Vertices are slid along it to match (45:03–45:05, 45:09–45:16). Perspective (45:07–45:08, 45:12–45:13): **a horizontal shelf strip (the upper intake lip) runs from the blade inward toward the centre**, one quad deep. 45:19–45:20: underside view. The shelf is a flat strip running into the centre, and the blade hangs from its outer end.
- **45:26–45:43** Perspective: the whole front bumper. Upper cheek, side, blade and shelf are faces; the lower splitter is still a wire chain. Side and front views: the shelf's outer end is merged into the cheek's inner corner (45:35–45:41).
- **45:44–46:14** Photo check (gold M8). Front-view zoom on **the corner where the shelf, the blade and the grille's lower corner meet**: a small quad is added at the grille's inner-lower corner (45:59–46:14). It is extruded from the shelf end and its vertices are moved to the blueprint line. 46:13 tooltip: "Move selected items" (G).
- **46:15–46:58** Long photo study (grey, red, green and gold M8s) of the **lower front: the splitter blade, the centre-intake shape and the licence plate recess**. Front view: the corner intake's outer edge (46:42–46:45). Side view: the side quads' bottom row (46:37–46:41).
- **46:59–47:12** Perspective (47:01–47:03): **the corner-intake frame** has the blade on its inner side, the side panel on its outer side and the cheek above. The bottom is still open. 47:04: the whole bumper is selected (orange). A **Merge menu** (At First / At Last / At Center / At Cursor / Collapse / By Distance) is open: **Merge by Distance** cleans doubled verts after the extrusions. Status bar: "Removed 2 vertices". 47:05: front view, all selected.
- **47:06–47:29** Front view: **the bottom bar under the corner intake** (the strip from the blade's foot out to the side panel's foot) is built. Verts are added at the blade bottom (47:07–47:12), then edges are extruded across under the intake (47:19–47:24). 47:25: all selected again, Merge by Distance ("Removed 1 vertices").
- **47:30–47:43** Photo check (gold M8). Front view: the **intake bottom bar is closed to the outer side** (47:32–47:39). A thin quad strip now runs right round the corner intake, so **the intake is a hole framed by the bumper**; the mesh grille sits behind it later.
- **47:44–48:00** Side view: the lower bar's depth. Front view in wireframe/X-ray (47:50–47:59): **the full bumper cage around the intake** is shown. The bottom-outer corner vert is moved to the blueprint's bumper corner.
- **48:01–48:28** Object mode: front and side checks. Long photo study of the red M8's lower corner (**the splitter's side end and the intake's bottom lip**).
- **48:29–48:41** Front-view zoom: **the intake's lower inner corner** (where the bottom bar meets the blade). Verts are slid onto the blueprint's rounded corner (48:36–48:41). Photo check of the gold car's splitter in between.
- **48:42–49:00** Front-view zoom: **the intake's bottom bar has two rows of verts**. The upper row is the intake's lower lip; the lower row is the splitter's top edge. The outer bottom corner vert is pulled out to the blueprint's corner (48:47–48:49). 48:56: **Delete menu > Vertices** removes a stray vert. 48:59–49:00: the corner vert is moved again. Photo checks of the gold car's splitter.
- **49:01–49:11** Side view in wireframe: the **side panel's bottom row runs back to the arch flange's foot** (49:02–49:05). A vertical cut through the side quads, then verts are slid onto the blueprint's lower bumper line.
- **49:12–49:33** Front view, wireframe: **the intake frame's bottom-outer corner is rounded with 2 extra verts** following the blueprint's radius (49:14–49:28).
- **49:34–49:43** Side and top views: the splitter chain under the nose (49:36: top view, a thin band hugging the nose curve). Perspective (49:37–49:43): **the shelf and splitter are both quad strips that wrap the nose in plan**. The splitter chain (orange, 49:40–49:43) runs from the centre round to the side panel's foot.
- **49:44–49:55** Perspective under the corner: the **bottom corner vert of the side panel** is merged onto the splitter chain (49:44–49:49). Side view: the corner is aligned (49:50–49:51). Front view: the intake frame's lower corner (49:54–49:55).
- **49:56–50:11** Front-view wireframe and photo checks: the intake frame's bottom bar is aligned to the blueprint's double line. 50:10–50:11: object mode, solid view of the finished corner intake frame.
- **50:12–50:31** Front view: the intake bottom bar is aligned. Perspective under the corner (50:18–50:31): **the bottom bar is a thin horizontal quad strip** from the blade's foot to the side panel's foot. It reads as a flat shelf **at the intake's bottom edge** (the intake lip). Its outer end is connected up to the side panel (50:19–50:20).
- **50:32–50:51** Front view: the side panel's lower verts beside the intake are moved (50:32–50:34). Perspective (50:36–50:46): **the splitter blade under the bar is its own thin strip, with a gap above it**. 50:40–50:47: object mode, orange outline of the whole bumper: **upper frame, intake hole, lower bar and splitter in one object**.
- **50:52–51:21** The splitter's outer end is tied into the side panel's bottom corner (51:00–51:06). Perspective checks (51:07–51:21): the side panel's bottom corner wraps down to meet the splitter end.
- **51:22–51:33** Front view: a **small triangular face fills the gap between the bar's outer end, the side panel and the splitter corner** (51:26–51:27: the selected face shows in orange). Verts are moved to close it (51:29–51:32).
- **51:34–51:52** Front view: the intake bar's inner verts are moved. Perspective (51:38): the splitter's outer corner flares out. Object mode (51:44–51:46): the bumper's orange outline seen from below and from the side; **the bumper surface sits just in front of the hood's front lip**. Underside views (51:47–51:52): the shelf (the intake's top lip) and the splitter strip run in parallel, the splitter longer and further forward.
- **51:53–52:11** Perspective of the corner intake (51:53–52:01): the frame is closed on all four sides. The lower outer corner is pulled down and out into a **small flared foot** that meets the splitter (52:02–52:06). 52:10: from below, the side panel's foot and the splitter form one continuous lower edge.
- **52:12–52:30** Front-view zoom: the **intake's lower-inner corner, where the blade meets the bar**, gets a triangle fill (52:15–52:20). Verts are moved onto the blueprint's line (52:22–52:27). Perspective (52:28–52:29): the complete corner-intake frame, a closed ring of quads.
- **52:31–53:02** Front view: **a second, inner ring is cut inside the intake frame** (52:39: the face loop is selected). The **blade's lower inner corner gets a small triangle** where it meets the centre-intake edge (52:41–52:50). Side view (52:52–52:56): the blade sits inset behind the side surface. Perspective (52:57–53:02): the finished corner-intake frame is one continuous loop.
- **53:03 (full-resolution frame menu_3183.5.png)**: corner-intake faces selected. Right-click, **Normals > Recalculate Outside (Shift+N)**. Extrusions and fills had left normals mixed, so recalc on the whole selection. Status bar for the bumper half, **Plane.001: 81 verts, 137 edges, 56 faces, 106 tris** (edit mode, before the mirror). Outliner: blueprint, Cylinder (hidden wheel guide), Plane (body), Plane.001 (bumper).
- **53:06 (menu_3186.5.png)**: object mode, right-click, **Shade Smooth** on the bumper to read the forms. Scene totals with the mirror: **458 verts, 354 faces, 686 tris** (body plus bumper). The smooth preview shows the intake frame as a clean ring.
- **53:07–53:16** Front view: the intake frame is all selected (53:08, orange) and its inner verts slid. Front and side views of the whole bumper.
- **53:17–53:46** Photo study (gold car) of the **splitter's outer end, the "fang" under the intake**. Front view: **a small splitter tip is extruded from the bar's outer corner** (53:35: tooltip "Move selected items"). Side view (53:38–53:40): **the splitter tip sticks forward**, a dark wedge at the bumper's bottom front. Top view (53:41–53:42): the splitter's outer edge sits further forward than the bumper face. Front view (53:43–53:46): the bar's inner corner.
- **53:47–54:00** Front view: the splitter tip is placed. Perspective (53:49–53:51): **the bumper is back to flat shading** (the smooth was only a preview). Front view: blueprint check.
- **54:01–54:13** Front view: **a long horizontal strip along the bumper's bottom edge, from the intake bar to the centre line** (54:06–54:13), the **lower lip / splitter top** under the centre intake. Verts are placed along the blueprint's lower line.
- **54:14–54:26** Side view: **the splitter's front end is extruded forward into a dark wedge** that sticks out in front of the bumper (54:14–54:20). Verts are slid along it. 54:16: wireframe view of the side grid.
- **54:27–54:41** Front view: the intake's lower inner corner verts are tied to the lower strip. Side-view close-up: **the splitter is a thin blade two quads deep**, its front tip flared down (54:37–54:41).
- **54:42–54:58** Front view: the lower strip is selected. Perspective (54:45–54:49): the whole front bumper, with the intake framed, the splitter sticking out and the centre still open. Side-view tweaks.
- **54:59–55:07** Object mode: overall views. 55:01 status bar: **"Saved 'bmw m8.blend'"**: he saves here. 55:02: the bumper selected (orange outline). 55:03: a wireframe check. 55:04–55:07: front view, the lower centre.
- **55:08–55:15** Front view: the blade between the intakes is refined, with photo checks.
- **55:16–55:37** Perspective **from behind and inside the front arch**: the bumper's side panel wraps round to the wheel opening, and the arch flange (on the body) sits beside it. **The bumper's rear edge at the arch** is lined up to meet the body's arch-lip band (55:26–55:31). 55:32–55:33: the side-panel patch is selected (orange). 55:37 tooltip "Move selected items". 55:38–55:39 status bar: **"Removed 2 vertices"**, another Merge by Distance.
- **55:38–55:57** Front view: **the shelf (the intake's top lip) is continued across under the grille to the centre line**, a horizontal band (55:46–55:55). Top view (55:56–55:57): the shelf and splitter bands as rings in plan.
- **55:58–56:12** Top view: the centre verts of the lower bands are snapped to x=0 so the mirror closes them. Side view: the shelf's depth matches the intake's top edge.
- **56:13–56:24** Front view: **the band under the grille gets faces** (56:17: the selected face shows in orange). Perspective (56:18–56:24): **the horizontal shelf now runs right across the front**, from intake to intake under the grille; the blades hang from it. Above it (grille opening) and below it (centre intake) the bumper is still open.
- **56:25–56:37** Front view: the whole bumper is orange (object mode). Perspective from below (56:28–56:37): **the shelf band under the grille has two rows of faces and curves round the nose in plan**. Its centre verts on the mirror line are lifted so the band arcs.
- **56:38–56:54** Front view: **where the shelf meets the blade top**, a vert is merged (56:49: **Merge menu > At Last**, the last-selected vert). Verts are slid onto the blueprint's line.
- **56:55–57:10** Side and perspective views: the full bumper, orange. Underside (57:02–57:05): **the splitter band's centre verts are moved so it arcs** like the shelf. 57:09–57:10: the arch-side end of the splitter.
- **57:11–57:30** Front-view zoom: the shelf, blade and grille corner junction is tidied. 57:17–57:22: **from inside**, the bumper's return behind the headlight hole and the arch side (the orange outline shows the bumper's inner edge). 57:23–57:28: from below, the blade and shelf junction. 57:30: the object context menu (Shade Smooth / Shade Flat).
- **57:31–57:34** Object mode, **front 3/4 views of the finished bumper**: grille opening, two corner intakes, centre-intake opening, shelf, splitter and side panels, all one mirrored object.
- **57:35–57:51** Front-view wireframe: verts round the grille's lower corner are tidied. 57:45: "Move selected items". **57:49–57:50: a large face selection (orange) across the shelf and blades, then Merge by Distance**: status bar "Removed 3 vertices" (57:50–57:51).
- **57:52–58:34** Front-view wireframe: verts at the grille's lower corner and the blade top are merged and tidied. Status bar "Removed 3 vertices". Shaded front views. 58:10–58:14: perspective, the splitter's outer end.
- **58:35–58:58** From below and inside: the **side panel's inner return at the arch** and the splitter end. **Merge menu > At Center** closes a gap (58:38, 58:51). 58:53–58:55: front-view zoom, the shelf's lower edge.
- **59:00–59:07** End orbit. **Final full-resolution frame (end_3546.5.png)**, status bar in object mode: **Verts 532, Faces 428, Tris 834** (scene totals, mirror evaluated). Objects: blueprint (4 image empties), Cylinder (hidden wheel guide), **Plane (body: roof, A-pillar, hood, fenders, arch band)**, **Plane.001 (front bumper)**. Blender 4.1.0. Transcript last line: next part coming.

### Episode 1 in one page (what to copy)
1. **Order:** roof → A-pillar → hood → fender crest → front fender side and arch band → rear fender panel and door shut line → separate the front bumper (Shift+D the hood's front-lip edge, then P) → bumper edge cage → fill faces → intake frames → shelf → splitter.
2. **Two objects so far:** body and front bumper. The bumper meets the hood lip with no gap (car_18 fixed seam); the headlight hole and grille opening are left OPEN for separate parts later (car_18: lights and grille are separate pieces).
3. **Every vertex is placed by eye in 3 ortho views** against the blueprint, with photo checks about every 10–20 s. He trusts the photos over the blueprint (the blueprint "has a lot of hidden details").
4. **Bumper build trick:** edge CAGE first (outline chains of each feature: headlight bottom, fang line, grille bottom, intake outline, splitter line), THEN F-fill faces between chains, then Merge by Distance to clean up. Normals recalc (Shift+N) after fills.
5. **Features are thin quad strips, not boxes:** intake frame = a ring one quad wide around a HOLE; shelf = one strip, two rows; splitter = a thin strip that sticks forward; blades = 1×3 quad strips. Single-sided sheets throughout (car_18 rule matches).
6. **Arch band:** a one-quad flange ring around the wheel opening on the body; the bumper side panel wraps to meet it.
7. **Density:** the whole front half of the car (body plus bumper, mirrored) is about 834 tris. The bumper half is about 81 verts / 56 faces before the last third of the work; final bumper is roughly 120 verts per half.
8. **Flat shading** stays on: Shade Smooth is only a temporary preview to read forms.

## Episode 1 rebuild (step 4, study only, never shipped)
Code:
- `build/m8_body.py`: roof, A-pillar, hood, fender, arch band.
- `build/m8_bumper.py`: the separate bumper.
- `build/m8_all.py`.
- `build/blender_ep1.py`: headless Blender build.
- `build/overlay.py` and `build/ov_bump.sh`: draw my mesh over his calibrated frames.
- `build/review.sh`: asset-QA review sheets plus the QA json.

The blend and renders are in `D:/Assets/05 Guides and Research/Car Tutorials/T11_Praize3d_M8/build/`.

**Method**
- His vertex positions come from his own edit-mode frames:
  - `tools/dots.py` finds the vertex dots.
  - Each frame is calibrated to the blueprint in mm by hand: pin the X = 0 mirror line, read the scale off a crisp blueprint feature (the centre-intake mesh rows), then confirm with `tools/cal_check.py`, which paints the mm canvas back over the frame in red.
  - Template-matching registration failed on zoomed frames (score 0.16–0.21): his mesh covers the lines and the blueprint is pixelated at that zoom.
- The front and side views he toggles between share one zoom (0.756 mm/px at 54:56). Use the same scale for both and anchor each on a known vertex (the hood nose corner). A two-point fit from a blurry blueprint line was 10% off in height.
- I build structured panels, not his triangle fans. Rows and columns copy his loop counts, and his verts are the anchors.
- Fixed seams come from shared chains, `bumper_top()` and `arch_front_chain()`, used by the fender, the bumper and the band. That gives no gap, no overlap and no T-junction. The arch vertex at 62° needed an extra vertex in the bumper's rear column.
- Front-facing bumper verts take their depth from `Y = nose + plan setback(X) + profile setback(Z) + inset`:
  - The plan curve comes from the top view and the profile from the side view.
  - Recessed parts (blade, intake ring) get a 20–35 mm inset.
  - Side-panel verts are read in side view and take X from the front view.
- Normals: each sheet is flipped if its area-weighted normals point toward an inside point. This replaces his Shift+N.

**Result vs his 59:00 frame**

| | Verts | Faces | Tris |
|---|---|---|---|
| Mine, scene with mirror | 599 | 430 | 846 |
| His episode 1 final | 532 | 428 | 834 |

- My half counts: roof 54 v, hood 56 v, fender 76 v, arch band 30 v, bumper 93 v / 126 tris. His bumper at 54:57 was 99 v / 136 tris.
- QA (render profile): pass with 0 errors. No z-fighting, floating parts, inverted islands, degenerate faces or duplicate verts.
- Warnings: no UVs, and the lowest point is 0.141 m because the wheels come in a later episode.

**Lessons**
1. Calibrate each zoomed tutorial frame on its own; never trust one global registration.
2. Seams between separate panels must be one shared chain of points in code, not two chains that look alike.
3. A bumper at this level is about 90–100 verts per half:
   - cheek (2 rows)
   - grille lip
   - blade (2 × 4)
   - one-quad intake ring
   - 4 × 4 side panel
   - shelf (2 rows)
   - a splitter that sticks out 30–40 mm
4. The arch band continues in front of the wheel as a vertical flange down to the bumper bottom. The bumper's rear edge is that flange's edge.
