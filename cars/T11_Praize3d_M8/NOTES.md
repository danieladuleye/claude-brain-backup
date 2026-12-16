# T11: Praize3d low-poly BMW M8 series (exterior + interior), followed second by second

The series starts at `IJFd6qSwhHQ`, #6 in Daniel's 26-tutorial list. It has 15 episodes, about 8 hours in total:
- **Exterior:** episodes 1â€“6, plus the taillight and the rim.
- **Interior:** episodes 1â€“6, plus the seat.

How the study runs:
- `prep_series.py` downloads every episode and transcribes it.
- `frames_1fps.sh` pulls **every second** (CUDA AV1 decode).
- `second_sheets.py` merges seconds where the screen did not change and lays the rest out as 4Ã—3 sheets in time order.
- Episode 1 is 3,548 seconds, which gives 2,896 distinct seconds on 242 sheets.

This is a study build: it follows his steps to learn the method. Our own car comes later, built with the same method.

## Episode 1: roof, hood, front bumper (59:08)

### 0:00â€“0:11 Finished model preview (seen)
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

### 0:12â€“1:42 Blueprint setup (seen)
- He uses a single blueprint sheet (`bmw-m8-gran-coupe-â€¦sketch.jpg`). It is grey grid paper with four views:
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
  - Size 5 m, Offset X âˆ’0.50 / Y âˆ’0.50
  - Depth: Default; Side: Both
  - Show in Orthographic and Perspective
  - **Opacity 0.615** (dropped from 1.0)
- Each empty is rotated to its view axis: top lies flat; side stands in the XZ plane; front and back stand in the YZ plane.
- Each empty is slid so its own drawing sits centred on the origin (side view: the car centred, wheels on the ground line).
- The front and back empties are then pushed away along Y so they don't block the car.
- He checks each one in its ortho view (numpad 1, 3, 7, Ctrl+1).
- All four empties go into a new collection, `blueprint` (M > New Collection).

### 1:42 Roof (in progress)
- **1:43â€“1:46** Top view: Add > Plane and scale it over the roof area, inside the roof outline.
- **1:47** Edit mode: select the left half and Delete > Vertices.
- **1:49â€“1:51** Add a **Mirror** modifier: X axis, **Clipping**, Merge 0.001.
- **1:53â€“2:31** Top view, zoomed on the roof:
  - He moves vertices and edges onto the roof outline: the front edge to the windshield header line, the side edges to the roof rail, the rear edge to the backlight top.
  - At 1:59 he glances at a real reference photo (green M8 roof and mirror).
  - Around 2:29 the status bar shows "scroll wheel for number of cuts", so he adds loop cuts across the roof.
- **2:31â€“2:42** Top view: loop cuts across the length (about 5 cross loops) and one lengthwise loop. Each new edge is slid onto a blueprint line (`G` then `X`/`Y` constrained).
- **2:43â€“2:44** Orbit to check: still a flat plane.
- **2:45â€“3:36** **Side view (numpad 3)**. He works through every cross loop of the roof, front to back. He selects each loop and moves it **only in Z** (`G Z`) onto the roof line of the side blueprint.
  - The front loops go down the windshield header curve and the rear loops down the backlight curve.
  - He also slides loops in Y so the front edge sits on the windshield top line.
  - **3:29** He zooms out and checks the whole profile.
- **3:37â€“3:38** Perspective check: the roof now has its side profile.
- **3:39â€“3:41** **Front or back view (numpad 1)**. He drops the outer vertices to give the cross section its **crown**: the outer column goes down to the roof rail line, the middle stays high. He checks against the 1943 width.
- **3:43â€“4:25** Side view again, refining loop by loop: the roof front corner, A-pillar start, the "1031" B-pillar mark, the "940" rear door mark.
  - He keeps the cross loops lined up with features: windshield top, B-pillar, C-pillar.
  - **3:47** He checks the green reference photo.
- **4:26â€“4:28** Perspective: the roof is a curved grid of about 6Ã—4 quads per half.
- **4:29â€“4:44** Top view: the outer edge column gets an **extra lengthwise loop near the edge** (the roof-rail band). He slides it onto the roof rail outline that curves in at the front and rear.
- **4:45â€“4:49** Perspective (object mode, smooth shade off): one curved roof sheet, still no thickness.
- **4:50â€“5:26** Top view, then side view: **extrude the front outer corner edge down the A-pillar**.
  - He extrudes (`E`) and steps down along the A-pillar line, checking top, side and the photo at each step.
  - The A-pillar is part of the roof object, **not** a separate piece.
- **5:27â€“6:13** He alternates side and top view and adds loops along the A-pillar strip.
  - **5:50** He selects the whole strip (orange), then refines it so its outer edge follows the A-pillar (the windshield side line) in top view and its height follows the side view.
  - **6:11** Photo check.
- **6:14â€“7:00** He snaps verts with **Shift+S (Selection to Cursor / Cursor to Selected)**, then refines the A-pillar strip in side view down to the mirror and door corner.
  - **6:36** Perspective: the roof and A-pillar strip form one L-shaped sheet.
  - **6:37â€“6:50** Top view: the A-pillar bottom is extended forward to where the hood, fender and windshield meet (the cowl corner).
- **7:01â€“7:02** Perspective check.
- **7:03â€“7:11** Top view and photo checks of the A-pillar base.
- **7:12â€“7:36** **Front view**, then **back view**: the roof cross-section edge drops onto the windshield-top and backlight-top curves (crown). At **7:28 and 7:36**, the back view shows the roof's rear edge with the C-pillar side going down.
- **7:37** Perspective: roof plus A-pillar strip running down to the cowl.
- **7:38â€“7:44** Top view with a solid roof. He compares it with a reference photo board (several photos of the M8 from all sides).

### Transcript, episode 1 (whisper `small.en`, VAD)
The narration is sparse; most of the video is music. The text that is narrated:
- 0:25 "Go to the top orthographic view and add the blueprintâ€¦ line up at the center of the Y axis."
- 0:33 "duplicate the reference for the side and let the wheel line up with the green horizontal line."
- 0:39 "duplicate for the front and back, then match it with the axis."
- 1:31 "turn on opacity in the image properties and also uncheck perspective so the reference won't show in the perspective view, but only the orthographic view."
- 1:40 "Add a planeâ€¦ add a loop cut at the center using CTRL R." 1:52 "Delete the vertices at the side and add a mirror modifier."
- 1:58 "start moving out vertices to line up with the roof." 2:02 "Add two loop cut at the center and match it up with the reference." 2:14 "Add extra loop and place the vertices according to the blueprint."
- 2:26 "go to the side and move the plane up and start pulling out vertices."
- 2:48 "the blueprint is not perfect, but I am trying to get it right by following the reference pictures."
- 8:20 "Remember to save your file. For the hood, pull out a single vertex to the left and make it clip."
- 9:06 "add extra vertices and match the blueprint." 9:09 "Pull out vertices to the end and position it too by switching views." 9:30 "add extra vertices and place it to match the blueprint."
- 9:34 "This blueprint lacks details, so I am following my reference picture to get the right shape."
- **7:45â€“8:15** He switches between top view and a photo board of real M8s from every angle (top shot of a blue M8, green M8, grey M8). In front view (7:54â€“7:57) he sets the crown. In top view (7:58â€“8:15) he **adds a lengthwise loop near the centre line** for the roof's double bubble.
- **8:16â€“8:48** Perspective, edit mode, comparing with the top photo:
  - He selects the **lengthwise face strip just off centre and drops it slightly in Z**. That gives the carbon roof's two-channel "double bubble".
  - Front view (8:19â€“8:36): he checks the dip against the blueprint's windshield-top line.
  - 8:42 Smooth shading shows two shallow channels.
- **8:49â€“8:51** Object-mode check: **roof done**. It is a single sheet with no thickness and no solidify. The A-pillars run down to the cowl corners (full frame `full/roof_543.png`).
- **8:52â€“9:01** Ctrl+S: saved as `bmw m8.blend`.

**Roof summary.**
- Grid of about 7 cross loops Ã— 5 lengthwise loops per half: centre, the double-bubble channel pair, mid, and the rail band.
- A two-quad-wide A-pillar strip is extruded from the front outer corner down to the cowl.
- Every vertex was placed by eye in top, side and front views, with constant checks against photos.

### 9:03 Hood (in progress)
- **9:04â€“9:15** Top view:
  - He selects the vertex at the A-pillar base (cowl corner) and **extrudes single vertices toward the centre** along the windshield-base line, the bottom curve of the windshield in the top blueprint.
  - The last vertex snaps to the centre with mirror clipping ("pull out a single vertex to the left and make it clip").
  - That gives an edge chain: the hood's rear edge, in the same mesh as the roof.
  - Front view (9:06): he sets the heights of those verts on the cowl curve.
- **9:16â€“9:49** He switches between top, side and front views, extruding **single vertices** from the cowl corner forward along the **hood shut line** (where the hood meets the fender) to the nose. Each new vertex is placed in top view, then its height is set in side view (and front view at 9:30â€“9:35), so the chain follows the 3D shut line. Photo checks at 9:41 and 9:42 (blue M8 from the front at three-quarters height).
- **9:50â€“10:33** Side view: sets the heights of the shut-line chain along the fender top. Front and top views: the **front edge of the hood** is extruded from the nose corner inward, just above the kidney grille, and clipped to the centre. Photo checks of the hood creases (10:11â€“10:20).
- **10:34** Perspective: the hood is so far **only an outline of edges** (cowl edge, shut line, nose edge).
- **10:35â€“11:25** Top view:
  - From the cowl edge he extrudes another vertex chain forward along the hood's **inner character line**, the raised "power dome" crease that runs from the cowl to the top of the kidney.
  - He does side-view height passes (11:00â€“11:25).
- **11:26â€“11:27** The perspective frame (`full/hood_687.png`) shows the cage per half: cowl edge, outer shut line, inner crease line. The shut line and crease meet in a point at the nose. **Outline and character lines come first; faces come later.**
- **11:28â€“12:10** Top view with many photo checks (blue M8 top-down, photo board):
  - He adds a **third chain between the shut line and the crease**, plus more verts on each chain, and slides them onto the blueprint's hood lines.
  - 11:49: **Merge menu (M > At Last / At Center)** to join chain ends.
- **12:11â€“12:47** Side and front views: height passes on the three hood chains (crease, mid, shut line). 12:26, 12:43 and 12:48 show the perspective cage. Photo checks of the grey M8 front.
- **12:48â€“12:52** Object mode: the hood cage is complete (3 chains per half, joined at the nose).
- **12:53â€“12:56** Top view: **fill the centre panel**. He selects the inner crease chain plus its mirror side (the clip) and presses `F` / fill, giving the big centre face between the creases (12:55, grey).
- **12:57â€“13:14** Front view: he sets heights of the centre panel's edges so the dome rises toward the centre.
- **13:15â€“13:21** Perspective, then top view: **loop cuts on the filled centre panel**. One lengthwise cut down the middle and about 6 cross cuts (13:20 shows a 2Ã—7 grid).
  - 13:16 and 13:24: **Merge (M) At Last** to snap a cut's end vert onto a chain vert.
- **13:22â€“13:32** Top view: **connect each cross loop of the centre panel to the matching vertex on the crease chain** (vertex pair, then `J` / connect, or by merging), so the cross loops continue to the crease.
- **13:33â€“13:45** Front view: fix heights.
- **13:46â€“13:52** Perspective: the centre panel is a smooth dome. The outer strips (crease to shut line) are still open.
- **13:53â€“14:06** Top view:
  - **Fill the strip between the crease and the shut line** (13:54).
  - The cross loops are carried through: each cross loop now runs from the centre to the shut line.
  - He moves verts at the nose so the strip ends in a point at the kidney corner.
- **14:07â€“14:17** Perspective checks: **the hood is one continuous quad sheet**, still in the same object as the roof, with a gap at the cowl. He compares it with the photo board (14:15).
- **14:18â€“14:47** Perspective, front and side views:
  - 14:23: he selects the outer strip (orange) and drops it so the hood **falls off toward the shut line**.
  - 14:28â€“14:36: front-view heights.
  - 14:39â€“14:43: he adjusts the nose corner verts in perspective.
  - Photo checks throughout.
- **14:48â€“15:22** Top view: he slides verts so every lengthwise loop follows a blueprint hood line, then checks the hood in perspective (14:49â€“14:58: a smooth hood, with the cowl edge separate from the roof).
- **15:23â€“15:36** Side view: a height pass on the shut-line chain and the cross loops.
- **15:37â€“15:48** Top view. 15:38: he selects the outer front corner face. **15:43, the hood topology** (`full/hood_943.png`, one half):
  - **6 vertex rows** from the cowl to the nose and **6 vertex columns**: centre, mid, crease pair (two close columns that make the crease sharp), mid-outer, shut line.
  - That is about 5Ã—5 quads per half. The outer strip tapers to a point at the nose corner beside the kidney grille.
  - The crease is two columns about 4 cm apart: **a sharp crease made from two close loops, not a cut groove.**
  - 15:45â€“15:47: the hood checked as solid in top view. Saved (15:46 status bar).
- **15:49â€“16:43** Top view, then front view. Lots of photo checks of the hood nose and the kidney top (green M8 three-quarter front, 16:17â€“16:34). The hood's front edge is brought down onto the kidney-grille top line in front view; the centre verts sit just above the BMW badge.
- **16:44â€“16:45** Perspective: the hood seen from the front shows the dome and creases.
- **16:46â€“17:13** Top and side views: the nose of the hood is pulled forward and down (a hood lip over the kidneys). The nose corner verts follow the headlight top line in side view (17:02â€“17:11).
- **17:14â€“17:43** Front view, then top view:
  - 17:22: he **fills the triangle gap** between the outer strip and the nose (an orange face).
  - 17:24â€“17:25 and 17:35â€“17:36: perspective checks. The hood now has a front lip and corners down to the headlight line.
  - 17:39: underside view (the sheet is single-sided).
- **17:44â€“18:12** Front view and perspective:
  - The front edge row is **extruded down** to form the nose panel above the kidneys.
  - 17:58â€“18:09: perspective from below. The nose lip verts are adjusted; he extrudes the nose edge (orange at 18:06) and merges it.
- **18:13â€“18:29** Front view. Merge menu (18:21, 18:24 "At Last"): the hood corner verts are merged to tidy triangles. 18:24 shows the faces of the outer strip selected. 18:27â€“18:29: perspective, hood done.
- **18:30â€“18:44** Top view, wireframe: he moves the nose verts (the hood front tip by the badge) so the cross loops run evenly into the nose.
- **18:45â€“19:33** Top view and front views: he carries the cross loops through to the nose and sets the nose height in side view (19:02, 19:13â€“19:18). 19:25: outer strip faces are selected and **Merge By Distance** clears doubles ("Removed 1 vertices" in the status bar).
- **19:34â€“20:15** Side view (19:34: the shut-line strip is selected and its height checked), then top and front views. The hood edge verts are moved onto the headlight top line. 20:08â€“20:15: perspective, the hood surface with its edge row (20:10: all of it selected, smooth check).
- **20:16â€“21:23** **Fender top strip**:
  - Top view: from the hood shut-line edge he **extrudes the edge outward (`E`, then X)** to make a narrow strip along the fender crest, from the nose corner back to the A-pillar base.
  - Side view (20:44â€“21:23): each vertex of the new outer edge goes onto the fender crest line, the long line from the headlight to the mirror. The rear end meets the A-pillar strip's bottom.
  - Front view (21:05): the crest's height and width.
- **21:24** Perspective: roof, A-pillars, hood and fender-top strip are **all one mesh** at this point.
- **21:25â€“21:39** Top view: he refines the outer verts of the fender strip, connecting the strip's rear end to the A-pillar base. Side view check (21:28â€“21:39).
- **21:40â€“21:43** Perspective, object mode. Saved. Photo check.
- **21:44â€“22:07** Fender crest strip: more vertex fixing in side, top and front views.
- **22:08â€“22:34** Long PureRef reference check: blue and green M8 photos of the fender crest and the area where the headlight meets the hood. Several times per chapter he stops and studies photos, not the blueprint.
- **22:35â€“23:11** Side view. He **extrudes the fender strip down a second row** along the lower line, the shoulder line running from the headlight corner to the front door.
  - Each vertex goes onto that blueprint line one by one (G Z, G Y).
  - 23:02: the rear faces near the A-pillar base get the same treatment.
  - 23:11: both rows selected (orange). The fender is now a 2-row strip wrapping down from the hood edge.
- **23:12â€“23:31** Perspective checks (23:25: the side outline). Photo checks.
- **23:32â€“23:58** Top and front views: the outer edge near the mirror and A-pillar base is pulled out to the body width. Front-view check at 23:38â€“23:48.
- **24:00â€“24:03** **X-ray / wireframe top view** to see every hidden edge, then the outer column is fixed.
- **24:04â€“24:10** Side view; 24:10: the outer loop is selected (orange) along the fender.
- **24:11â€“24:22** Object-mode perspective and top views. One mesh so far: roof, A-pillar, hood and a 2-row fender crest.
- **24:23â€“24:38** Side view vertex tidy. **24:37: right-click > LoopTools** (Bridge, Circle, Curve, Flatten, Gstretch, Loft, Relax, Space). He uses **Space** or **Relax** to even out a loop's vertex spacing, not placing each by hand.

### Front fender side and wheel arch (24:39â€“27:33)
- **24:39â€“24:52** Side view: LoopTools again (24:42). Front view (24:46): the crest edge matches the headlight top. **Rear view (24:51)**: the body silhouette is checked against the rear blueprint width (1943 overall, 1626 track).
- **24:53â€“24:59** Rear and front views: the outer column is pulled out to the 1943 mm body width.
- **25:00â€“25:18** **Wheel guide cylinder**:
  - Snap the cursor to the wheel centre (Shift+S > Cursor to Selected, or the cursor is placed on the wheel hub).
  - Add a **Mesh > Cylinder** (Shift+A); in side view rotate it 90Â° on X and scale it to the **tyre outline** on the blueprint (25:06â€“25:16).
  - Perspective (25:17): a flat disk, about 0.27 m wide, at the front wheel. A separate object ("Cylinder"), used only as a modelling guide, **not** part of the body.
- **25:19â€“25:28** Top and rear views: the cylinder's width and outer face are set to the track (1660/1626 dims). The tyre's outer face is the target for the arch lip.
- **25:29â€“25:46** Side view: **from the fender's lower edge he extrudes single vertices down around the tyre** (E, then place), so a vertex chain hugs the top of the wheel arch with a small gap above the tyre (arch radius about 1.1 Ã— tyre radius). Photo check at 25:42.
- **25:47â€“26:03** **Rear view**: the arch-chain verts are pushed in or out (G X) so the arch edge sits **just outside the tyre's outer face**. The fender bulges out over the wheel; the M8 has wide hips.
- **26:04â€“26:32** Side view: photo checks (grey M8, red calipers). Then **knife/connect** so the arch chain links up to the fender rows; faces are filled (F) between the 2-row fender strip and the arch chain. 26:13â€“26:32: each new vertex is set by eye.
- **26:33â€“26:42** Wireframe top view: the arch verts stay inside the body outline.
- **26:43â€“26:50** Side and perspective: **fender rows 1â€“3 now reach the top of the arch**. The faces over the arch are a fan of quads radiating from the arch.
- **26:51â€“27:04** Perspective: the cylinder sits inside the arch. Photo checks of the fender over the wheel. 26:58â€“27:03: an extra **cut loop** between the fender rows and the arch, placed at the arch's shoulder line.
- **27:05â€“27:22** Perspective and top view: arch-lip verts go out to the tyre face. 27:14â€“27:15: **the strip right over the arch is selected (orange)**, the arch "eyebrow" faces.
- **27:23â€“27:33** Side view: the arch row is relaxed; 27:32â€“27:33 the outer loops are selected and checked in the side outline.
- Lesson: **the wheel arch is shaped from a guide cylinder at the real tyre size.** The arch lip is a vertex chain kept about 4â€“6 cm off the tyre, in both side and rear views.
- **27:34â€“27:47** Perspective orbit. Saved ("Saved 'bmw m8.blend'" in the status bar).
- **27:48â€“28:00** Side view: **an arch-lip band**. The arch chain is extruded outward (a 1-quad-deep strip about 6â€“8 cm wide) all the way round the wheel opening, from the front bumper line to the sill behind the wheel. It is a flat flange that follows the arch.
- **28:01â€“28:17** He fills the area **between the rear of the arch and the door's front edge**:
  - Extrude a vertex from the fender's rear corner down to the arch band.
  - **Merge** (M) > At Last / At Center at 28:04 to weld it to the existing vertex.
  - Faces are filled one at a time (F).
- **28:18â€“28:36** The arch-lip band is continued down behind the wheel to the **sill line** (28:22â€“28:29), each vertex snapped to the blueprint arch.
- **28:37â€“28:39** Perspective: fender, arch band and rear fender patch are all one sheet with the hood and roof.
- **28:40â€“29:03** **The fender rear panel** (the area between the arch and the door, under the M8 side gill):
  - A face is built by extruding the fender's lower edge (28:41â€“28:47); it is the grey triangle and quad visible.
  - It is extended down to the sill (28:50â€“28:58) and back to the **door shut line** (28:59â€“29:03). The face's rear edge sits exactly on the door gap line on the blueprint.
- **29:04â€“29:21** Perspective, top view and photo checks. The fender's rear panel is pushed out in top view to the body width, so the side is not flat.
- **29:22â€“29:33** Side view: **the side gill** (the M8 vent behind the front wheel). Verts are placed on the gill outline and **knife-cut / connected** so its outline exists as edges inside the fender panel. It is not cut out yet.
- **29:34â€“29:57** Perspective, top and photo views: the panel's width is checked against the tyre. The bottom edge stays just outside the tyre.
- **29:58â€“30:14** Side view: **the triangle at the A-pillar base, above the gill** (between the fender crest, the door line and the mirror) is filled with quads and the verts are aligned.
- **30:15â€“30:29** Photo check of the green M8's front quarter. Top and perspective: the vertex at the mirror base / fender rear corner is pushed in or out so the surface turns the corner smoothly into the door.
- **30:30â€“30:40** Side view: the last fender faces are tidied. 30:37â€“30:40 perspective: **the front quarter is complete**: roof, A-pillar, hood, fender crest, fender side, arch-lip band and the fender's rear panel up to the door line, all one mirrored sheet.
- **30:41â€“30:54** Perspective and photo checks. Rear view: the arch-lip band's outer edge is checked against the tyre face.

**Body mesh stats at the end of the hood and fender chapter** (full-res frame at 30:56): object "Plane" (roof + A-pillar + hood + fender crest + fender side + arch band + fender rear panel).
- **157 verts, 277 edges, 121 faces, 237 tris for the half**; the mirror doubles it. Blender 4.1.0.
- The scene holds blueprint (4 empties), Cylinder (wheel guide, hidden), Plane.
- That is very light: about 240 quads for the whole front body skin. car_18's body is in the same range.

## Front bumper (30:55 onward)
- **30:55â€“30:58 Start of the bumper. It is a SEPARATE OBJECT** (car_18 rule confirmed):
  - Front view, zoomed into the headlight. He selects the hood's **front-lip edge above the headlight** (2 verts, 1 edge, from the grille corner to the headlight's inner corner).
  - **Shift+D** duplicates it, then **P > Selection**. The new object "Plane.001" keeps the Mirror modifier (Clipping, Merge 0.001).
  - The bumper starts exactly on the hood's front edge, so the two panels **meet with no gap and no overlap** (a fixed seam, like car_18).
- **30:58â€“31:10** Front view, editing Plane.001: single verts are extruded along the **headlight's lower outline** and the **bumper's upper edge**, around the headlight's inner corner toward the grille.
- **31:11â€“31:23** Photo check. Side view (31:15â€“31:20): the new verts are placed on the headlight's underside line. Front view: each vertex is fixed.
- **31:24â€“31:47** Side and front views: the bumper's top chain runs **along the headlight's lower edge**, from the grille corner around the headlight's outer corner, then up the fender's front edge to meet the fender. The headlight hole is left **open**; the headlight is a separate part later. 31:38 and 31:48 perspective: the chain is a wire with no faces yet.
- **31:48â€“32:22** Perspective and side views: the chain's verts are moved onto the **fender's front edge** so the bumper chain sits exactly under the fender's lowest row (fixed seam, no gap). 32:01â€“32:17: front view, the outer-corner verts pushed out to the fender's width.
- **32:23â€“32:39** Side view, object then edit mode: **a vertex chain is extruded down the front of the wheel arch** (the bumper's rear edge), from the headlight corner to the bumper bottom. It follows the arch curve, about 5 cm in front of the tyre.
- **32:40â€“33:07** Front view: that chain's verts are pushed out (G X) to the **bumper's outer silhouette**. In front view the bumper side is a near-vertical line just inside the tyre's outer face.
- **33:08â€“33:29** Photo checks (dark grey M8 front three-quarter). Side view (33:22â€“33:29): a chain along the **outline of the side air intake's rear edge** (the vertical line behind the big corner intake).
- **33:30â€“33:46** Front view: the intake's rear edge is set in X. Side view: **a chain along the bumper's lower edge** (the line just above the splitter) runs forward from the arch.
- **33:47â€“34:01** Side and front views: bottom chain verts placed. Faces filled between the arch chain, the intake-edge chain and the bottom chain: a **narrow vertical side-corner panel** (dark faces at 34:07â€“34:17).
- **34:02â€“34:04** Perspective: the bumper so far is the headlight-under chain plus the side corner panel, a separate object (orange outline only on Plane.001).
- **34:05â€“34:29** Photo checks. Front view: verts are placed along the **headlight's lower edge from the inside**: the bumper's top edge between the grille and the headlight (34:13â€“34:27). Side-view check at 34:28.
- **34:30â€“34:40** Top view: the bumper chain under the headlight curves in plan, following the hood's front curve. Side check.
- **34:41â€“35:09** Many photo checks (grey M8 headlight close-ups). Front view: **a chain along the line that runs from under the headlight's inner corner down and out toward the corner intake** (the "fang" line of the M8 bumper). It is placed on the blueprint, then corrected against the photos.
- **35:10â€“35:34** Side view: the fang-line chain's depth is set; it bends back toward the arch. Front view: more chain verts.
- **35:35â€“35:36** Perspective: **the bumper is still an edge cage** (orange wires): headlight-under chain, fang chain and corner chain. Only the side corner panel has faces.
- **35:37â€“36:09** Long photo study of the intake shape. Front view: a chain is extruded **from the headlight's inner corner horizontally to the kidney grille's outer lower corner** (the line under the headlight that frames the top of the bumper).
- **36:10â€“36:39** Top view: the chain under the grille runs **to the centre line** (36:17: clipped to x=0). In top view it follows the nose curve, slightly behind the hood lip.
- **36:40â€“36:54** Perspective of the cage. Photo checks. Side view: the **lower edge of the side corner** is set.
- **36:55â€“37:24** Front and side views: the corner intake's rear edge and the outer bumper edge are refined. 37:07â€“37:12: new edges join the arch-front chain to the fang chain, setting out the **quads of the bumper side** (the area in front of the wheel).
- **37:25â€“37:47** **Back on the body object "Plane"**: the **arch-lip band continues in front of the wheel, down to the bumper bottom** (37:33â€“37:47), as a vertical flange strip. The bumper's side then meets this flange. The arch flange belongs to the body/fender, not the bumper.
- **37:48â€“38:28** Side view, Plane.001: the **bumper side quads** are filled (F), between the arch flange, the corner chain and the headlight-under chain. 38:24â€“38:26: a grid of about 3 Ã— 3 quads in front of the wheel.
- **38:29â€“38:41** Perspective and front views: the side faces are checked for their bulge. 38:40: underside view: the bumper's bottom edge.
- **38:42â€“38:57** Top and front views. Photo check of the gold M8's corner.
- **38:58â€“39:17** Front view: **the faces between the headlight-under chain and the fang line** are filled (39:14: a quad, selected in orange). It is the narrow "cheek" strip under the headlight's outer half.
- **39:18â€“39:36** Long photo study (gold, grey and red M8s) of the headlight-to-intake transition. Perspective: the cage (orange) shows the fang line dropping to the intake.
- **39:37â€“40:12** Front, side and perspective views: the cheek faces are filled toward the grille corner. 39:44â€“39:47: side view, the bumper side quads (about 3 rows Ã— 4 columns) between the arch flange and the intake's rear edge are tidied. 40:06 perspective: the bumper side wraps round the corner, with the arch flange beside it.
- **40:13â€“40:30** Front view: a triangle/quad fan fills **the space between the headlight's inner corner, the grille corner and the fang line** (40:25â€“40:30).
- **40:31â€“40:44** Perspective: **the bumper's upper "cheek" surface is now filled from the grille corner to the wheel arch**. The intake hole and the centre under the grille are still open.
- **40:45â€“41:12** Front and side views: the vertex grid of the side (in front of the wheel) and of the cheek is refined; a **vertical loop runs from the headlight corner down to the bumper bottom**. Photo checks.
- **41:13â€“41:28** Side and perspective views: the bumper's outer surface. 41:19â€“41:20: the bumper wraps round the front-quarter corner; the separate object's outline is orange.
- **41:29â€“41:57** Front view, zoomed to the lower corner: **the bumper's lower outer corner** is built down to the splitter line (41:32â€“41:41). Its faces bend out at the bottom: the **lip flare**. Side view: the bottom row of the side quads (41:43â€“41:55). 41:57: perspective of the bumper so far, separate from the body.
- **41:58â€“42:21** Perspective and front views. Long photo study (grey, red and gold M8s) of the **corner intake's inner edge**, the blade between it and the centre intake.
- **42:22â€“42:51** Front view: a **chain along the corner intake's inner edge**, from the cheek down to the bottom. Side view: its depth (42:27â€“42:31), sloping back toward the bottom.
- **42:52â€“43:20** Front and side views: **the splitter / lower lip**. A chain along the bumper's bottom edge (43:13â€“43:20: highlighted green edge at the splitter line), from the side corner forward and in toward the centre.
- **43:21â€“43:46** Photo study of the red M8's splitter. Top view: **the bottom chains run across to the centre** (43:24â€“43:30), following the nose curve in plan.
- **43:47â€“43:59** Side view: the lower chain is fixed. Perspective (43:54â€“43:59): **the lower bumper is wire outlines**: the corner intake's inner edge, the centre-intake outline, the splitter line and the centre-line connections. Faces only on the upper cheek and the side.
- **44:00â€“44:19** Front view: **the blade between the corner intake and the centre intake** is filled: one long slanted quad strip (44:11â€“44:14), with its inner edge on the centre intake's outline.
- **44:20â€“44:31** Side view: the blade's depth; it slopes back toward the bottom. Front view check.
- **44:32â€“44:48** Front view: the blade's quads are split (44:35: the selected face), the strip is connected to the cheek above. Perspective (44:47â€“44:48): the bumper side is a 4 Ã— 4 quad patch that wraps from the arch to the intake, all one sheet.
- **44:49â€“45:02** Side view: a vertex at the front-corner fang tip (44:49â€“44:51). Perspective under the nose (44:52â€“44:59): the **blade strip** (the corner intake's inner edge) is a separate-looking vertical quad strip hanging under the cheek. Its top vert is merged to the cheek's lower edge (44:58â€“44:59: the green edge runs across).
- **45:00â€“45:25** Top view (looking down at the nose): the **splitter chain follows the nose plan curve**, a thin dark band just inside the blueprint's outer bumper line. Vertices are slid along it to match (45:03â€“45:05, 45:09â€“45:16). Perspective (45:07â€“45:08, 45:12â€“45:13): **a horizontal shelf strip (the upper intake lip) runs from the blade inward toward the centre**, one quad deep. 45:19â€“45:20: underside view. The shelf is a flat strip running into the centre, and the blade hangs from its outer end.
- **45:26â€“45:43** Perspective: the whole front bumper. Upper cheek, side, blade and shelf are faces; the lower splitter is still a wire chain. Side and front views: the shelf's outer end is merged into the cheek's inner corner (45:35â€“45:41).
- **45:44â€“46:14** Photo check (gold M8). Front-view zoom on **the corner where the shelf, the blade and the grille's lower corner meet**: a small quad is added at the grille's inner-lower corner (45:59â€“46:14). It is extruded from the shelf end and its vertices are moved to the blueprint line. 46:13 tooltip: "Move selected items" (G).
- **46:15â€“46:58** Long photo study (grey, red, green and gold M8s) of the **lower front: the splitter blade, the centre-intake shape and the licence plate recess**. Front view: the corner intake's outer edge (46:42â€“46:45). Side view: the side quads' bottom row (46:37â€“46:41).
- **46:59â€“47:12** Perspective (47:01â€“47:03): **the corner-intake frame** has the blade on its inner side, the side panel on its outer side and the cheek above. The bottom is still open. 47:04: the whole bumper is selected (orange). A **Merge menu** (At First / At Last / At Center / At Cursor / Collapse / By Distance) is open: **Merge by Distance** cleans doubled verts after the extrusions. Status bar: "Removed 2 vertices". 47:05: front view, all selected.
- **47:06â€“47:29** Front view: **the bottom bar under the corner intake** (the strip from the blade's foot out to the side panel's foot) is built. Verts are added at the blade bottom (47:07â€“47:12), then edges are extruded across under the intake (47:19â€“47:24). 47:25: all selected again, Merge by Distance ("Removed 1 vertices").
- **47:30â€“47:43** Photo check (gold M8). Front view: the **intake bottom bar is closed to the outer side** (47:32â€“47:39). A thin quad strip now runs right round the corner intake, so **the intake is a hole framed by the bumper**; the mesh grille sits behind it later.
- **47:44â€“48:00** Side view: the lower bar's depth. Front view in wireframe/X-ray (47:50â€“47:59): **the full bumper cage around the intake** is shown. The bottom-outer corner vert is moved to the blueprint's bumper corner.
- **48:01â€“48:28** Object mode: front and side checks. Long photo study of the red M8's lower corner (**the splitter's side end and the intake's bottom lip**).
- **48:29â€“48:41** Front-view zoom: **the intake's lower inner corner** (where the bottom bar meets the blade). Verts are slid onto the blueprint's rounded corner (48:36â€“48:41). Photo check of the gold car's splitter in between.
- **48:42â€“49:00** Front-view zoom: **the intake's bottom bar has two rows of verts**. The upper row is the intake's lower lip; the lower row is the splitter's top edge. The outer bottom corner vert is pulled out to the blueprint's corner (48:47â€“48:49). 48:56: **Delete menu > Vertices** removes a stray vert. 48:59â€“49:00: the corner vert is moved again. Photo checks of the gold car's splitter.
- **49:01â€“49:11** Side view in wireframe: the **side panel's bottom row runs back to the arch flange's foot** (49:02â€“49:05). A vertical cut through the side quads, then verts are slid onto the blueprint's lower bumper line.
- **49:12â€“49:33** Front view, wireframe: **the intake frame's bottom-outer corner is rounded with 2 extra verts** following the blueprint's radius (49:14â€“49:28).
- **49:34â€“49:43** Side and top views: the splitter chain under the nose (49:36: top view, a thin band hugging the nose curve). Perspective (49:37â€“49:43): **the shelf and splitter are both quad strips that wrap the nose in plan**. The splitter chain (orange, 49:40â€“49:43) runs from the centre round to the side panel's foot.
- **49:44â€“49:55** Perspective under the corner: the **bottom corner vert of the side panel** is merged onto the splitter chain (49:44â€“49:49). Side view: the corner is aligned (49:50â€“49:51). Front view: the intake frame's lower corner (49:54â€“49:55).
- **49:56â€“50:11** Front-view wireframe and photo checks: the intake frame's bottom bar is aligned to the blueprint's double line. 50:10â€“50:11: object mode, solid view of the finished corner intake frame.
- **50:12â€“50:31** Front view: the intake bottom bar is aligned. Perspective under the corner (50:18â€“50:31): **the bottom bar is a thin horizontal quad strip** from the blade's foot to the side panel's foot. It reads as a flat shelf **at the intake's bottom edge** (the intake lip). Its outer end is connected up to the side panel (50:19â€“50:20).
- **50:32â€“50:51** Front view: the side panel's lower verts beside the intake are moved (50:32â€“50:34). Perspective (50:36â€“50:46): **the splitter blade under the bar is its own thin strip, with a gap above it**. 50:40â€“50:47: object mode, orange outline of the whole bumper: **upper frame, intake hole, lower bar and splitter in one object**.
- **50:52â€“51:21** The splitter's outer end is tied into the side panel's bottom corner (51:00â€“51:06). Perspective checks (51:07â€“51:21): the side panel's bottom corner wraps down to meet the splitter end.
- **51:22â€“51:33** Front view: a **small triangular face fills the gap between the bar's outer end, the side panel and the splitter corner** (51:26â€“51:27: the selected face shows in orange). Verts are moved to close it (51:29â€“51:32).
- **51:34â€“51:52** Front view: the intake bar's inner verts are moved. Perspective (51:38): the splitter's outer corner flares out. Object mode (51:44â€“51:46): the bumper's orange outline seen from below and from the side; **the bumper surface sits just in front of the hood's front lip**. Underside views (51:47â€“51:52): the shelf (the intake's top lip) and the splitter strip run in parallel, the splitter longer and further forward.
- **51:53â€“52:11** Perspective of the corner intake (51:53â€“52:01): the frame is closed on all four sides. The lower outer corner is pulled down and out into a **small flared foot** that meets the splitter (52:02â€“52:06). 52:10: from below, the side panel's foot and the splitter form one continuous lower edge.
- **52:12â€“52:30** Front-view zoom: the **intake's lower-inner corner, where the blade meets the bar**, gets a triangle fill (52:15â€“52:20). Verts are moved onto the blueprint's line (52:22â€“52:27). Perspective (52:28â€“52:29): the complete corner-intake frame, a closed ring of quads.
- **52:31â€“53:02** Front view: **a second, inner ring is cut inside the intake frame** (52:39: the face loop is selected). The **blade's lower inner corner gets a small triangle** where it meets the centre-intake edge (52:41â€“52:50). Side view (52:52â€“52:56): the blade sits inset behind the side surface. Perspective (52:57â€“53:02): the finished corner-intake frame is one continuous loop.
- **53:03 (full-resolution frame menu_3183.5.png)**: corner-intake faces selected. Right-click, **Normals > Recalculate Outside (Shift+N)**. Extrusions and fills had left normals mixed, so recalc on the whole selection. Status bar for the bumper half, **Plane.001: 81 verts, 137 edges, 56 faces, 106 tris** (edit mode, before the mirror). Outliner: blueprint, Cylinder (hidden wheel guide), Plane (body), Plane.001 (bumper).
- **53:06 (menu_3186.5.png)**: object mode, right-click, **Shade Smooth** on the bumper to read the forms. Scene totals with the mirror: **458 verts, 354 faces, 686 tris** (body plus bumper). The smooth preview shows the intake frame as a clean ring.
- **53:07â€“53:16** Front view: the intake frame is all selected (53:08, orange) and its inner verts slid. Front and side views of the whole bumper.
- **53:17â€“53:46** Photo study (gold car) of the **splitter's outer end, the "fang" under the intake**. Front view: **a small splitter tip is extruded from the bar's outer corner** (53:35: tooltip "Move selected items"). Side view (53:38â€“53:40): **the splitter tip sticks forward**, a dark wedge at the bumper's bottom front. Top view (53:41â€“53:42): the splitter's outer edge sits further forward than the bumper face. Front view (53:43â€“53:46): the bar's inner corner.
- **53:47â€“54:00** Front view: the splitter tip is placed. Perspective (53:49â€“53:51): **the bumper is back to flat shading** (the smooth was only a preview). Front view: blueprint check.
- **54:01â€“54:13** Front view: **a long horizontal strip along the bumper's bottom edge, from the intake bar to the centre line** (54:06â€“54:13), the **lower lip / splitter top** under the centre intake. Verts are placed along the blueprint's lower line.
- **54:14â€“54:26** Side view: **the splitter's front end is extruded forward into a dark wedge** that sticks out in front of the bumper (54:14â€“54:20). Verts are slid along it. 54:16: wireframe view of the side grid.
- **54:27â€“54:41** Front view: the intake's lower inner corner verts are tied to the lower strip. Side-view close-up: **the splitter is a thin blade two quads deep**, its front tip flared down (54:37â€“54:41).
- **54:42â€“54:58** Front view: the lower strip is selected. Perspective (54:45â€“54:49): the whole front bumper, with the intake framed, the splitter sticking out and the centre still open. Side-view tweaks.
- **54:59â€“55:07** Object mode: overall views. 55:01 status bar: **"Saved 'bmw m8.blend'"**: he saves here. 55:02: the bumper selected (orange outline). 55:03: a wireframe check. 55:04â€“55:07: front view, the lower centre.
- **55:08â€“55:15** Front view: the blade between the intakes is refined, with photo checks.
- **55:16â€“55:37** Perspective **from behind and inside the front arch**: the bumper's side panel wraps round to the wheel opening, and the arch flange (on the body) sits beside it. **The bumper's rear edge at the arch** is lined up to meet the body's arch-lip band (55:26â€“55:31). 55:32â€“55:33: the side-panel patch is selected (orange). 55:37 tooltip "Move selected items". 55:38â€“55:39 status bar: **"Removed 2 vertices"**, another Merge by Distance.
- **55:38â€“55:57** Front view: **the shelf (the intake's top lip) is continued across under the grille to the centre line**, a horizontal band (55:46â€“55:55). Top view (55:56â€“55:57): the shelf and splitter bands as rings in plan.
- **55:58â€“56:12** Top view: the centre verts of the lower bands are snapped to x=0 so the mirror closes them. Side view: the shelf's depth matches the intake's top edge.
- **56:13â€“56:24** Front view: **the band under the grille gets faces** (56:17: the selected face shows in orange). Perspective (56:18â€“56:24): **the horizontal shelf now runs right across the front**, from intake to intake under the grille; the blades hang from it. Above it (grille opening) and below it (centre intake) the bumper is still open.
- **56:25â€“56:37** Front view: the whole bumper is orange (object mode). Perspective from below (56:28â€“56:37): **the shelf band under the grille has two rows of faces and curves round the nose in plan**. Its centre verts on the mirror line are lifted so the band arcs.
- **56:38â€“56:54** Front view: **where the shelf meets the blade top**, a vert is merged (56:49: **Merge menu > At Last**, the last-selected vert). Verts are slid onto the blueprint's line.
- **56:55â€“57:10** Side and perspective views: the full bumper, orange. Underside (57:02â€“57:05): **the splitter band's centre verts are moved so it arcs** like the shelf. 57:09â€“57:10: the arch-side end of the splitter.
- **57:11â€“57:30** Front-view zoom: the shelf, blade and grille corner junction is tidied. 57:17â€“57:22: **from inside**, the bumper's return behind the headlight hole and the arch side (the orange outline shows the bumper's inner edge). 57:23â€“57:28: from below, the blade and shelf junction. 57:30: the object context menu (Shade Smooth / Shade Flat).
- **57:31â€“57:34** Object mode, **front 3/4 views of the finished bumper**: grille opening, two corner intakes, centre-intake opening, shelf, splitter and side panels, all one mirrored object.
- **57:35â€“57:51** Front-view wireframe: verts round the grille's lower corner are tidied. 57:45: "Move selected items". **57:49â€“57:50: a large face selection (orange) across the shelf and blades, then Merge by Distance**: status bar "Removed 3 vertices" (57:50â€“57:51).
- **57:52â€“58:34** Front-view wireframe: verts at the grille's lower corner and the blade top are merged and tidied. Status bar "Removed 3 vertices". Shaded front views. 58:10â€“58:14: perspective, the splitter's outer end.
- **58:35â€“58:58** From below and inside: the **side panel's inner return at the arch** and the splitter end. **Merge menu > At Center** closes a gap (58:38, 58:51). 58:53â€“58:55: front-view zoom, the shelf's lower edge.
- **59:00â€“59:07** End orbit. **Final full-resolution frame (end_3546.5.png)**, status bar in object mode: **Verts 532, Faces 428, Tris 834** (scene totals, mirror evaluated). Objects: blueprint (4 image empties), Cylinder (hidden wheel guide), **Plane (body: roof, A-pillar, hood, fenders, arch band)**, **Plane.001 (front bumper)**. Blender 4.1.0. Transcript last line: next part coming.

### Episode 1 in one page (what to copy)
1. **Order:** roof â†’ A-pillar â†’ hood â†’ fender crest â†’ front fender side and arch band â†’ rear fender panel and door shut line â†’ separate the front bumper (Shift+D the hood's front-lip edge, then P) â†’ bumper edge cage â†’ fill faces â†’ intake frames â†’ shelf â†’ splitter.
2. **Two objects so far:** body and front bumper. The bumper meets the hood lip with no gap (car_18 fixed seam); the headlight hole and grille opening are left OPEN for separate parts later (car_18: lights and grille are separate pieces).
3. **Every vertex is placed by eye in 3 ortho views** against the blueprint, with photo checks about every 10â€“20 s. He trusts the photos over the blueprint (the blueprint "has a lot of hidden details").
4. **Bumper build trick:** edge CAGE first (outline chains of each feature: headlight bottom, fang line, grille bottom, intake outline, splitter line), THEN F-fill faces between chains, then Merge by Distance to clean up. Normals recalc (Shift+N) after fills.
5. **Features are thin quad strips, not boxes:** intake frame = a ring one quad wide around a HOLE; shelf = one strip, two rows; splitter = a thin strip that sticks forward; blades = 1Ã—3 quad strips. Single-sided sheets throughout (car_18 rule matches).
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
  - Template-matching registration failed on zoomed frames (score 0.16â€“0.21): his mesh covers the lines and the blueprint is pixelated at that zoom.
- The front and side views he toggles between share one zoom (0.756 mm/px at 54:56). Use the same scale for both and anchor each on a known vertex (the hood nose corner). A two-point fit from a blurry blueprint line was 10% off in height.
- I build structured panels, not his triangle fans. Rows and columns copy his loop counts, and his verts are the anchors.
- Fixed seams come from shared chains, `bumper_top()` and `arch_front_chain()`, used by the fender, the bumper and the band. That gives no gap, no overlap and no T-junction. The arch vertex at 62Â° needed an extra vertex in the bumper's rear column.
- Front-facing bumper verts take their depth from `Y = nose + plan setback(X) + profile setback(Z) + inset`:
  - The plan curve comes from the top view and the profile from the side view.
  - Recessed parts (blade, intake ring) get a 20â€“35 mm inset.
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
3. A bumper at this level is about 90â€“100 verts per half:
   - cheek (2 rows)
   - grille lip
   - blade (2 Ã— 4)
   - one-quad intake ring
   - 4 Ã— 4 side panel
   - shelf (2 rows)
   - a splitter that sticks out 30â€“40 mm
4. The arch band continues in front of the wheel as a vertical flange down to the bumper bottom. The bumper's rear edge is that flange's edge.

## Episode 2: shading, gill area behind the front wheel, doors, rear (45:35)

Read at 1 fps: 2,193 distinct seconds in 183 contact sheets, plus the transcript. Full-resolution frames for key seconds are in `02_ext2/full/`.

**0:00â€“2:10: shading pass**
- 0:00â€“0:11: preview of the finished car. Every part is its own object, shown in its own colour.
- 0:12â€“0:28: the roof is now a separate object. In edit mode he selects the loops along the roof's bubble channel, runs Edge > Mark Sharp (cyan lines), then Object > Shade Smooth at 0:28.
- 0:29â€“1:02: hood and fender object. He marks sharp the hood crease, the fender crest and the shoulder line, then Shade Smooth.
- 1:07â€“1:57: bumper object (Plane.001), which now has a modelled kidney grille with vertical slats. He marks sharp the intake frame edges, the fang line, the blade and the shelf (Edge menu, 1:57). Shade Smooth at 1:41.
- 1:58â€“2:10: orbits the front to check the shading. At 2:08 he marks a few more sharp edges on the lower cheek.
- **Rule:** model flat, then Shade Smooth plus Mark Sharp only on character lines. Smooth shading hides the low poly count; the sharp edges keep the creases crisp.

**2:11â€“7:44: fender rear and gill opening**
- 2:11â€“2:17: side view. He works on the fender behind the front arch, down to the door's front shut line.
- 2:18â€“2:21, 2:41, 2:48, 3:20, 3:32, 3:37, 4:05â€“4:08, 4:18â€“4:21, 4:28, 4:46, 5:01â€“5:03, 5:08â€“5:11, 5:32â€“5:42, 6:27â€“6:49, 7:06â€“7:09, 7:21â€“7:23: he opens reference photos (a PureRef-style board) again and again. Mostly close-ups of the side gill behind the front wheel, from several angles. Transcript 8:15: "the blueprint is not detailed, so I use reference pictures".
- 2:22â€“2:30: zooms out to check the whole body in side and front views, then in perspective with the blueprint hidden.
- 2:31â€“2:40, 3:50â€“3:51, 7:40: **rear view**. He sets the X (width) of the fender-rear strip against the widest part of the rear blueprint outline. A side panel's width is read from the front or rear view, never guessed.
- 2:44â€“3:12: extrudes verts down from the arch band and the shoulder to the sill line. Uses M > Merge (At Last / By Distance) at 2:59, 7:03 and 7:20 to close gaps.
- 3:14â€“3:25, 3:31â€“3:41, 4:44â€“4:51, 6:05â€“6:23: perspective checks of the strip behind the arch. He pushes its verts in X so the surface turns in toward the gill.
- 4:11â€“4:43: cuts a diagonal edge from the shoulder down to the sill, following the gill's leading edge in the photo.
- 4:52â€“5:27: refines where the top of the gill meets the shoulder line. Joins the strip to the fender crest (5:22â€“5:27).
- 5:44â€“6:02: the bottom of the gill. He selects the face behind the arch at sill height (5:52).
- 5:56 (full frame `f_356.5`): the fender rear is a framed **hole**. The arch strip is on the left, the shoulder ledge on top, a diagonal leading edge, and a small foot at the bottom. The gill opening stays empty for a separate vent part (car_18 rule: holes for separate parts).
- 6:59â€“7:01 (`f_421.5`): extrudes a **door-shut column** along the door's front line. It is 3 quads tall, from the shoulder ledge down to the foot, and closes the hole into a triangle-like frame.
- 7:36 (`f_456.5`): the body object ("Plane") in perspective. Roof, A-pillar, hood, fender, arch band and framed gill hole. Status bar: **Verts 256, Faces 184, Tris 364**.

**Topology of the fender rear at 7:01**
- The arch band (cyan sharp loop on the lip) carries on down behind the wheel as 2 columns of quads.
- The hole frame has 4 sides:
  - the shoulder ledge, 1 quad deep
  - the diagonal leading edge, 5 verts
  - the door-shut column, 3 quads
  - the foot, 2 quads
- The bottom edge of the fender is flat at the sill-top line.

**7:45â€“11:29: gill slot**
- 7:45â€“7:56: perspective. He selects an inner edge ring inside the gill frame (orange, 7:53â€“7:55) and slides it so the frame gets an inner lip.
- 7:57â€“8:04: **top view**. Sets the X of the door-shut column verts against the plan outline at the door's front edge.
- 8:06â€“8:37: perspective checks against photos (8:30, 8:34). The frame now has two strips, and the inner one is turned in to make the vent's depth.
- 8:38â€“9:04: side view. He fills most of the big triangle and leaves only a narrow slanted **slot**, the real gill opening (8:52). The slot runs from just under the shoulder ledge down to the foot. Its front edge follows the gill's diagonal; its back edge runs parallel, about 60â€“80 mm behind.
- 9:05â€“9:08: selects the whole fender and runs Merge (M menu) to weld.
- 9:13â€“9:37: cleans the slot's bottom corner. The header shows "Removed N vertices" (Merge by Distance) at 9:15 and 9:16.
- 9:38: Delete menu (X) removes 1â€“2 faces at the bottom of the door-shut column, which opens a small rectangular notch.
- 9:39â€“10:19: reshapes the notch and closes it again with F (10:13â€“10:14), then selects all (10:19).
- 10:21â€“10:29: object-mode checks. The fender, the gill slot and the separate roof.
- 10:30â€“11:14: side view, then perspective. Moves verts around the top of the slot where it meets the shoulder line (10:32â€“10:47). Then sets the slot's depth in X in perspective (10:48â€“11:14). The slot's rear wall is a thin quad strip that steps inward.
- 11:15â€“11:26: final perspective check of the gill strip.
- 11:27â€“11:29: object mode, side view. The fender with the finished slanted gill slot.

**11:30â€“14:59: belt line (top edge of the doors)**
- 11:30â€“11:36: selects the verts of the door's front shut line and **duplicates them** (Shift+D, "Move selected items" at 11:36). Transcript 11:35: "duplicate verts to make the doors".
- 11:37â€“11:51: the duplicated edge now lies along the door's front line, from the belt line down to the sill.
- 11:52â€“12:10: extrudes the top vert back along the **belt line** (the window sill line) from the A-pillar base past the B-pillar (11:59â€“12:08).
- 12:11â€“12:21: checks a side photo of the car (12:11, 12:16) and the whole side view.
- 12:22â€“12:31: **top view**. Sets each belt-line vert's X against the plan outline; the belt line curves in toward the rear.
- 12:32â€“12:49: extrudes on past the rear door and **up around the rear quarter window** to the roof's back edge (the kink at the C-pillar). Checks rear three-quarter photos (12:42â€“12:48).
- 12:50â€“13:03: top view again, fitting the C-pillar curve.
- 13:05â€“13:08: perspective. A long single edge (wire) runs from the A-pillar base along the belt line and up the C-pillar.
- 13:09â€“13:21: side view. He slides belt-line verts onto the blueprint line.
- 13:22â€“13:34: top and perspective. Extrudes the edge sideways into a **thin strip** (13:31â€“13:34), the window-sill ledge.
- 13:43â€“13:51: front view. Sets the X of the strip's start at the A-pillar base.
- 13:52â€“14:36: joins the strip to the body at the A-pillar base. Merges at 14:06 ("Removed 1 vertices" at 14:12 and 14:16), then slides the verts where they meet (14:17â€“14:32).
- 14:37â€“14:51: perspective. The belt strip meets the A-pillar foot and the shoulder corner. He matches the corner to a photo (14:39â€“14:40).
- 14:52â€“14:59: object mode. The body has the roof, A-pillar, fender, gill, and a thin belt-line ribbon running back along the whole side to the C-pillar.
- **Method:** the door is not boxed out. He first lays the door's **outline edges**: the front shut line (duplicated from the fender), then the belt line. Each edge is fitted in side view and then in top view. The surface gets filled between them later.

**15:00â€“25:15: the doors (a separate object)**
- 15:00â€“15:12: side view, comparing against photos (15:01â€“15:03, 15:08). Extrudes the belt strip down by one row (15:11â€“15:17), giving the doors' upper band under the window sill.
- 15:23: M > Merge At Last.
- 15:28: right-click menu > **LoopTools** (Bridge / Circle / Curve / Flatten / Gstretch / Loft / Relax / **Space**). He evens out the spacing of the belt-line verts.
- 15:31â€“15:47: object mode. The door strip is its own object (orange outline), next to the fender. Top view (15:34â€“15:39, 15:52â€“16:05) sets X along the tumblehome.
- 16:06â€“16:11: perspective. The belt strip runs from the A-pillar foot to the C-pillar.
- 16:12â€“16:20: top view at the front of the door.
- 16:21â€“17:18: perspective. He reshapes the fender's **door-shut column** (selected, 16:29â€“16:50) so its back edge lines up with the door's front edge, with an even gap. 16:41 is a wireframe check.
- 16:53â€“17:08: front view (16:56â€“17:07). Lines up the X of the shut column with the door edge.
- 17:19â€“17:29: photo check. **Unhides the tyre guide cylinder** (17:25â€“17:29, rear view) to check that the fender's back edge clears the tyre.
- 17:32â€“17:45: the A-pillar foot. Joins the belt strip, the fender crest and the mirror-sail corner.
- 17:46â€“18:00: the foot of the fender and the sill line, checked against the tyre in perspective.
- 18:01â€“18:20: extrudes the door object down a second row to the shoulder crease at door-handle height (18:10â€“18:19).
- 18:22â€“18:40: top view, then perspective. The door surface follows the plan curve.
- 18:41â€“19:15: close perspective of the front-door/fender shut line (18:48â€“19:10). Moves single verts so the two edges run parallel.
- 19:16â€“19:39: side view. Extrudes the door down to the sill (19:17â€“19:31). Puts a vertical cut at the **B-pillar line** (19:20), the front door's rear edge.
- 19:40â€“19:43: object mode. The front door is a panel from the belt line to the sill, between the front shut line and the B-pillar.
- 19:44â€“19:57: perspective. The door was filled as a fan (long triangles). He cleans it into rows.
- 19:58â€“20:10 (`f_1207.5`): side view. Plane.006 is the front door: **25 verts, 10 faces, 20 tris**. It is 1 column with 6 horizontal rows: belt strip, 4 body rows following the side crease lines, and a sill row. The belt-line wire continues as loose verts back to the C-pillar.
- 20:11â€“20:39: extrudes the door's rear edge back to the **rear door**'s rear shut line, ahead of the rear wheel arch (20:24â€“20:38).
- 20:41 (`f_1241.5`): Plane.006 now has **35 verts, 19 faces, 38 tris**. The front door has 2 columns (a vertical loop mid-door) Ã— 5 rows. The rear door is growing from the B-pillar.
- 20:42â€“20:56: perspective, checked against photos. Merge At Last at 20:50 ("Removed N vertices").
- 20:57â€“21:28: object mode, then top view. Sets X of the door edges against the plan.
- 21:29â€“22:09: side view. Shapes the rear door's rear edge, which curves around the front of the rear wheel arch and up to the C-pillar, plus the window line.
- 22:10â€“23:00: wireframe side view. Moves single verts onto the blueprint's shut lines. Merge by Distance at 22:23.
- 23:01â€“23:12: object mode. Front and rear door are one object, separate from the body.
- 23:13â€“24:17: the rear door's lower rear corner. It wraps around the front of the rear arch (24:14). Under the lowest crease the bottom row angles inward, which shows as a darker band in side view (23:36).
- 24:18â€“25:03: rear door's top rear corner at the C-pillar. Uses top view (24:31â€“24:37, 24:44â€“24:49) and photos.
- 25:04â€“25:15: perspective with the tyre visible. Then he selects the tyre guide cylinder (25:15) to reuse it at the rear axle.
- **Lessons:**
  1. A door is just **2 columns Ã— 5 rows** of quads (about 20 tris per door per side). The rows follow the side's horizontal character lines: belt, shoulder crease, handle line, lower crease, sill.
  2. The fender's shut column is shaped **to** the door edge, so the gap between them is even.
  3. The door's outline comes from the blueprint's shut lines. Its width comes from the top view.

**25:15â€“28:44: second tyre guide and door cleanup**
- 25:15â€“25:19: duplicates the tyre guide cylinder to the rear axle (Cylinder.001, Shift+D then G Y), set in side view on the 3027 wheelbase.
- 25:20â€“26:06: perspective from behind the rear wheel. Moves the door's lower rear corner so it clears the rear tyre, checking photos at 25:21, 25:29, 25:55 and 26:06.
- 26:07â€“26:17: side view. Moves the rear door's rear edge verts onto the shut line, which curves round the front of the rear arch.
- 26:18â€“27:04: perspective. The bottom row of the rear door tucks inward under the lower crease. Tyre check.
- 27:05â€“27:46: wireframe side view. Lines the rear door's rear shut line up with the blueprint's curve (27:11â€“27:16 and 27:42â€“27:59).
- 28:01â€“28:21: object mode, then top view (28:07â€“28:10). Sets the X of the rear door's rear edge against the plan, then fixes the C-pillar foot.
- 28:22â€“28:31: orbits the whole car.
- **28:33 (`f_1713.5`):** Edge > **Mark Sharp** on the door's lower crease row (5 edges). The door object (Plane.006) is **58 v / 41 f / 82 t**.
- **28:38 (`f_1718.5`):** after cleanup the door is **52 v / 36 f / 72 t**. He selects the shoulder-crease loop (orange) to mark it as well.

**28:45â€“32:09: rear quarter (part of the door object to start with)**
- 28:45â€“29:03: side view. Extrudes the rear door's top edge back along the **belt line** over the rear wheel, from the C-pillar foot to the taillight's front tip.
- 29:04â€“29:16: top view (29:06â€“29:07) and the camera view. Checks a photo of the rear three-quarter (29:12).
- 29:17â€“29:38: side view. Puts single verts on the **shoulder line** from the rear door to the taillight tip.
- 29:39â€“30:00: rear view (29:40, 29:45â€“29:59). Sets the shoulder verts' X, so the quarter's widest line is the rear outline.
- 30:01: a loose wire runs from the door top to the taillight tip.
- 30:02â€“30:47: side, rear (30:23â€“30:35) and top views (30:36â€“30:42), checked against photos of the rear quarter at 30:08, 30:09, 30:15 and 30:31.
- 30:48â€“31:22: extrudes the shoulder wire down to the **arch top**: the band above the rear arch. 31:20 fills a face (F).
- 31:23â€“31:49: side view. Adds a second band from the shoulder down to the arch edge. Its rear end tapers to a point at the taillight's lower front corner.
- **31:51â€“31:54 (`f_1912.5`):** viewport shading > **MatCap**. He picks a beige matcap, then a shiny red one, and orbits to read the surface flow from the highlights. Scene totals: **548 v / 370 f / 844 t**.
- **31:57 (`f_1917.5`):** the door + quarter object is **69 v / 46 f / 92 t**. The quarter is 2 rows: a shoulder band, and an arch band that ends in a point at the taillight.
- 32:02â€“32:19: orbits the whole car. The front is already detailed (bumper, grille, headlight hole).

**32:20â€“37:18: roof down the C-pillar and the sail**
- 32:20â€“32:51: selects the roof (`Plane`, Mirror with Clipping on and Merge 0.001). The roof channel shows **cyan** because it is marked sharp. He extends the roof's back edge down the rear window and the C-pillar toward the decklid, in side view.
- 32:52â€“33:37: top view. Sets the X of the C-pillar and rear-window verts against the plan. 33:32: Delete > Dissolve Vertices.
- 33:38â€“34:13: side view. The roof's outer edge strip runs down past the rear window to the decklid point.
- 34:14â€“34:37: photo check (34:14, 34:25, 34:39), top view (34:22â€“34:27), then perspective of the C-pillar's back corner.
- 34:38â€“35:04: side, top (34:50â€“34:58) and photo views. The sail's outer edge meets the quarter's shoulder line.
- 35:05â€“36:04: **fills the triangle** between the roof's C-pillar edge, the quarter's shoulder and the rear-window base. He extrudes and merges it in side view. Merge > By Distance at 35:50 ("Removed N vertices").
- 36:05â€“36:12: perspective from the inside. The C-pillar strip is a separate fold.
- **36:13 (`f_2173.3`):** Edge > **Mark Sharp** on the C-pillar's outer edge. Roof Plane: **216 v / 156 f / 307 t**.
- 36:15 (`f_2175.5`): object mode. Scene totals **1579 v / 1072 f / 2254 t**, mirrored, with both tyre guides.
- 36:16â€“37:08: side view. Fills the sail between the C-pillar and the quarter. Merges single verts (Merge > At Last, 36:47). Rebuilds a fan of tris into quads (36:53â€“37:07).
- **37:11â€“37:13:** selects the door/quarter object together with the roof and **joins them**. The right-click Object menu shows Shade Smooth at 37:13.
- **37:12 (`f_2232.5`):** the joined roof Plane is **222 v / 165 f / 325 t**, and now includes the rear quarter. The doors stay as their own object.
- 37:19â€“37:45: tidies the sail and quarter rows. Merge by Distance at 37:40 ("Removed 14 vertices").

**37:46â€“41:15: shoulder and crease sharps, rear arch lip**
- 37:46â€“38:02: side view of the whole car, checked against the green photo.
- **38:04 (`f_2284.3`):** multi-object edit with 2 objects. Plane is **250 v / 183 f / 359 t**. He selects the **shoulder line** across the fender and the doors, then Edge > Mark Sharp. The front arch is already cyan.
- 38:05â€“39:15: side view. Moves single verts around the rear arch and the quarter's lower rows. Merge by Distance at 38:45 and 39:03.
- 39:16â€“39:44: side and perspective views. Adds a **row around the rear arch**: a band following the arch curve, like the front arch.
- 39:45â€“39:49: top view. Sets the arch band's X.
- 39:50â€“39:55: perspective. **Extrudes the rear arch edge inward**, giving a lip strip like the front arch lip.
- 40:00â€“40:06: side view. Edge > **Mark Sharp** on the rear arch edge.
- 40:07â€“40:21: object mode, then orbits.
- 40:22â€“40:32: shapes the decklid's back corner tip.
- 40:33â€“40:47: object mode, then side view against the green photo.
- **40:48â€“40:56:** Edge > Mark Sharp on the **door crease rows**: shoulder and lower crease, on both the doors object and the body.
- 40:57: the door object (`Plane.007`, renamed) is selected.

**41:01â€“45:35: gill rim sharps, belt-line cleanup, last pass**
- 41:01â€“41:14: gill in side view with photos (41:08, 41:09). 41:12â€“41:14: Edge > **Mark Sharp** on the **gill slot rim**.
- 41:16â€“41:45: orbits and looks down into the gill from above. The gill rim is a sharp ring. He moves its rear wall verts.
- 41:46â€“42:03: orbits the whole car. It reads as a low-poly M8 shell with no glass.
- 42:04â€“42:14: side view. Selects the **belt line** (the window sill edge), then Edge > Mark Sharp at 42:12â€“42:13.
- 42:15â€“42:25: perspective. Marks the A-pillar foot edges sharp (42:23â€“42:24).
- 42:26â€“42:43: the door object in side view. Marks its crease rows sharp (42:39, 42:42) to match the body.
- 42:44â€“42:53: body side view. More Mark Sharp at 42:49â€“42:51, then Clear Sharp on one wrong edge at 42:50.
- 42:54â€“43:42: orbits with sharps on and off (43:05, 43:29, 43:35: blue lines are sharp edges in object mode). Checks the green photo at 43:06 and 43:39.
- 43:43â€“44:10: top view. Last X fitting of the door's top edge and the B-pillar.
- 44:11â€“44:41: perspective close-ups of the gill foot and the sill under the door. Mark Sharp at 44:34â€“44:35 on the gill's lower edge.
- 44:42â€“45:27: gill corner topology at the sill. He moves single verts so the gill's lower lip meets the door shut line, checking photos at 44:49 and 45:19. Mark Sharp at 45:04.
- **45:30 (`f_2729.5`), final:** whole scene **1637 v / 1134 f / 2372 t**, mirrored, with 2 tyre guide cylinders and the blueprint planes.
- **Transcript** (it is only 5 lines):
  - 22:45: "be careful as to where you add loop cut" to keep the count low.
  - 22:51: Shift+N recalculates normals so the "sharp weird edge" disappears.
  - 37:15: "Use the knife tool to add extra vertices to the fenders."

**Episode 2 lessons for the rebuild**
1. **The car is three objects at 45:30.**
   - One mirrored body: roof + A/C pillars + hood + fender + **rear door** + rear quarter + sail.
   - The **front door** on its own (`Plane.007`, measured at 42:29 in `f_2549.5`): **18 v / 8 f / 16 t**, 1 column Ã— 8 rows plus a belt-ledge strip.
   - The bumper (episode 1).

   The quarter is built as an extrusion of the door rows, then joined into the body, so its rows line up with the doors. The front door was split off with P, so its edges sit exactly on the body's shut line: no gap, the seam shows only as a shading break. (An earlier read of 41:15 said one object held both doors. The 42:29 edit-mode frame shows only the front door is separate.)
2. **Smooth with marked sharp lines:**
   - roof channel and roof edge
   - C-pillar edge
   - belt line
   - shoulder line, running across the fender, doors and quarter
   - lower door crease
   - both arch edges
   - gill rim
   - A-pillar foot

   Everything else is smooth. Edges are marked from the Edge menu; he never uses auto smooth by angle.
3. **Rows follow character lines** across all the panels, so a crease reads as one line on fender, door and quarter: belt, shoulder, handle line, lower crease, sill.
4. **Rear quarter:** a shoulder band from the C-pillar foot to the taillight's front tip, then an arch band down to the arch edge, tapering to a point at the taillight. The arch gets a band row plus an inward lip strip, as at the front.
5. **The sail** (the triangle between the C-pillar, the shoulder and the rear-window base) is filled after both edges exist. A fan of tris gets rebuilt into quads.
6. **Checks he repeats:**
   - side, then top, then rear view for every new edge chain
   - a photo after every few moves
   - tyre guides at both axles
   - a matcap pass to read the highlights
7. **Budget:** the whole mirrored scene is about 2.4k tris at the end of episode 2. The doors are under 100 tris per side.

## Episode 2 rebuild (study only, never shipped)
Code:
- `build/m8_ep2.py`: the episode 2 parts, with every chain he built written down in mm.
- `build/m8_body.py`: `build(ep)`. `Sheet.mark()` records sharp chains. With ep 2, the fender's rear panel is replaced by `m8_ep2.fender_rear`.
- `build/m8_all.py`: `build(ep)` (run it to print the counts). `build/m8_all2.py` feeds `overlay.py`.
- `build/blender_build.py`: headless build, `-- OUT.blend EP`.

Tools added for the measuring (`tools/`):
- `reg_ep2.py`: registers frames to the blueprint master.
- `reg_paint.py`: paints the master's lines over a frame, to check the registration.
- `dots_mm.py`: converts vertex dots to mm.
- `plan_edge.py`: reads the mesh outline in a top view, giving X per Y.

**Measuring his final** (`bp_cal.json` frames: side2549, side2566, side2445, top2627, top2650)
- `f_2566.5` (42:46, body side) registered at the right zoom but read 3% short: the wheel centres landed at Y âˆ’1498 / +1442. I re-anchored it directly on the two hub centres: x0 694.5, y0 888.1, 2.3231 mm/px. After that, the roof verts agree with episode 1 and with `f_2445.5` to within ~10 mm. **Check every registration against a known pair of points (the hubs) before reading verts.**
- The front-door frame (2549) and the body frame (2566) disagree by ~12 mm in Y, so measured shut edges never coincide exactly. Since the door was cut from the body, I snapped the door's front edge onto the fender's shut-column verts (902 / 844 / 792 / 703 / 639 / 492 / 349 / 257). His door rows continue the fender rows one for one.
- Widths come from his top views. The widest line runs 935 at the front door, 948 at the B-pillar, 963 at the rear haunch, then tapers: 902 at Y 2106, 862 at the quarter tip. Each row's X is the widest line plus a fixed section offset (the tumblehome):

  | Row | Offset (mm) |
  |---|---|
  | Ledge | âˆ’125 |
  | Belt | âˆ’110 |
  | Row 2 | âˆ’84 |
  | Row 3 | âˆ’43 |
  | Shoulder crease | âˆ’8 |
  | Body | 0 |
  | Lower crease | âˆ’6 |
  | Sill | âˆ’28 |

  This matches his top-view door section (838 / 864 / 905 / 940 / 948).
- The rear door's rear edge runs straight from the lower crease (1152, 586) to the sill (1099, 293). It passes inside a 405 mm arch circle at Z 440, so his rear arch is not a true circle at its front foot. The lip there keeps an 18 mm band, which brings its radius to ~382.

**What was built**

| Part | Half v | Half tris | Notes |
|---|---|---|---|
| front_door | 18 | 16 | his count exactly; sharp belt, shoulder crease, lower crease |
| rear_door | 36 | 48 | 3 columns Ã— 8 rows; separate object (car_18 rule; he keeps it in the body) |
| fender (with gill frame) | 98 | 140 | shoulder ledge, open slanted gill slot, filled frame behind it, shut column, foot |
| gill_vent | 16 | 22 | black insert: walls from the slot rim 45 mm in, plus a back |
| quarter | 66 | 97 | trunk line, 2 upper rows, shoulder, arch-top row, sail, body band round the rear arch |
| rear_arch_band | 18 | 16 | black flange into the rear well |
| roof (+ C-pillar rail) | 69 | 96 | rail columns 4â€“6 carried 5 rows down the C-pillar to the decklid corner |

- Scene with mirror: **985 v / 688 f / 1350 tris**. His 45:30 scene was 1637 / 1134 / 2372, but that includes 2 tyre cylinders, the blueprint planes, a kidney grille and denser fan topology.
- Shading: every panel is Shade Smooth. His character lines are marked sharp from the code's chains (132 sharp edges per half, folds included), plus any fold over 60Â°. Hidden tyre guides sit at both axles.
- Overlays: `02_ext2/full/ov2_side.png` (2566 and 2445) and `ov2_top.png` (2627 and 2650) put my wires on his. Doors, quarter rows, C-pillar rail, rear arch and gill slot land on his verts.
- QA (render profile): **pass, 0 errors**. The first pass flagged both doors as floating, because of a 10 mm shut gap I had added. Snapping them onto the shared shut line fixed it.
- Warnings accepted: no UVs (he has none yet either), and the lowest point is 0.141 m (wheels come later).

**Lessons**
1. A door that is split from the body shares the body's shut-line verts. Build the shut line once and use it in both parts (`FENDER_SHUT`, `shut_rear()`), like the episode 1 seams.
2. Every calibration needs a two-point check against known geometry: hub to hub for the side, the mirror line plus one body edge for the top. A good registration score did not catch a 3% scale error.
3. Measure widths as a widest-line table plus row offsets. That one rule gives the tumblehome on the doors and the quarter, and the rows stay level across panels.
4. A gill is a frame round a hole plus a separate black insert. The paint panel never gets a black face painted on.

## Episode 2 fixes after Daniel's review (2026-12-15)
He circled six spots on the episode 2 render. All six were real; QA passed every time because open edges are allowed in the render profile. What each was, and the fix:

| Spot | Cause | Fix |
|---|---|---|
| splitter corner (bottom of bumper) | the splitter row had one vert fewer than the row above it, so every quad past the blade foot was skewed one step and the outer corner had a triangle hole; a hard-coded `s2[6]` then pointed at the wrong vert | one splitter vert under each vert above (`face(540,196,-30)` added), `assert len(s2) == len(s1b)`, `s2[-1]` |
| side notch at the bumper's front corner | the quad between the cheek's outer column and the side panel's front edge was never made | `quad(Hi[6], Mi[6], Ti[6], RX[1])` |
| headlight / intake notches | every opening was see-through to the inner arch flange and the backs of panels | his kidney grille (episode 2, 1:07-1:57): surround turning 26 mm into the opening, a 28 mm centre divider, a 60 mm tunnel, 7 ridged slats; dark recesses (walls + back) behind the headlight and both intakes. Each is its own part (`m8_ep2_front.py`), placed on the hole's rim found by walking the panels' open edges between anchor points, so it follows any panel change |
| block at the C-pillar | my sail filled the whole quad from the C-pillar foot to the rail. His side window runs on to a rear corner (Y 1484, Z 1059) and two triangles carry the shut line up into it | window corner vert + 2 triangles; his rear door top rises to the C-pillar foot (987 at Y 1128 to 1037 at Y 1407), so the door's top rear corner is now the foot itself: no step in the sill |
| (found by the audit) fender ledge | the triangle T0-T1-B1 at the ledge's front end was missing, and the ledge's lower row stepped in at the door, leaving a sliver gap | the face was added; B4 now sits on the door's shut edge |

New check: `build/hole_audit.py [EP]`, run after every build. For each part and each island it finds boundary loops that are not the island's own border, plus pinch verts (two holes touching). Every hole must be on the `INTENDED` list (gill slot, corner intake) or it is a defect. Exit code 1 on defects.

After the fixes: hole audit 0 defects, QA pass (0 errors, 0 z-fighting, 0 back-to-back). The scene with mirror is 1310 v / 940 f / 1766 tris; his 45:30 scene was 2372 tris, which includes the tyre guides and blueprint planes.

**Lessons**
1. QA "pass" in the render profile says nothing about missing faces. Run the hole audit too, and look at close-ups of every corner where three or more panels meet.
2. Building a strip from two rows needs equal lengths. Assert it. A silent off-by-one skews every quad after it.
3. Never hard-code an index into a list that can grow (`s2[6]`). Use `[-1]` or a named vert.
4. An opening with nothing behind it reads as broken, even when the real car has a hole there. Give every opening its part (grille, housing, duct), even a simple dark recess, before showing a render.
5. Window outlines: trace the window opening's own verts (the corner where the sill meets the pillar). Filling between the pillar foot and the rail makes a block.

## Episode 3: the rear (47:49), in progress, paused 2026-12-15
Frames are ready at 1 fps: `03_ext3/f1` has 2869 frames; `03_ext3/sheets` has 194 sheets covering 2309 distinct seconds. The transcript is in `03_ext3/transcript.txt`. Chapters: 0:00 intro, 0:12 modelling, 7:52 rear modelling.

Read so far (sheets 1–6, 0:00–1:23):
- 0:00–0:11: finished-car preview in clay: rear diffuser, quad exhausts, trunk lid with a spoiler lip, taillights.
- 0:12–0:37, top view: he extrudes single verts (E, transcript 0:13) along the rear window's base, which is the trunk lid's front edge, from the centre line out to the C-pillar.
- 0:16–0:22: the blueprints are image Empties (Empty, Empty.001–.003 in the `blueprint` collection). At 0:17–0:19 he checks the roof shell from the front.
- 0:39–1:00, rear blueprint view: the quarter and C-pillar rows seen from behind, with cyan sharps on the quarter's outer edge. He places the decklid edge verts against the rear view. At 0:48–0:49 he checks that edge in side view against the spoiler-lip line.
- 1:01–1:13: alternates top and rear views, refining the rear-window base and the trunk's front edge.
- 1:14–1:19, side view: the chain runs from the C-pillar to the tail tip along the trunk shut line and spoiler lip.
- 1:20–1:22: perspective check of the quarter and C-pillar shell from behind. 1:23: rear view.

**Resume at `03_ext3/sheets/sheet_007.jpg` (1:24).**

Daniel's verdict on the episode 2 rebuild (2026-12-15): "still looks like a low quality version of the video". The gap against his 45:30 frame:
- His hood has strong crease highlights; mine are faint.
- His fender flares out over a wide, rounded arch; mine is flatter.
- His side shows one continuous shoulder highlight from the fender to the haunch.
- He has 2372 tris against my 1766, with tyres in place.

Close these when the build resumes, before going on to episode 3's rear.
