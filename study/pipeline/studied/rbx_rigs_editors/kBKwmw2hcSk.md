STUDIED 2026-12-14
# Eclipse Animator full walkthrough: Blender-style hotkeys, IK/FK, ragdolls, dynamic parenting, and FX
13:11 long, 30 fps. Complete feature tour of the Eclipse Animator plugin (`86116556258301`) in Roblox Studio.

## What the frames show
- **0:00–1:42 (keying & kinematics):** `V` insert keyframe, `X` delete, `J` scale keyframes, `F` split keyframes, `Double-click` keyframe to edit, `N`/`U`/`P` reset CFrame/Orientation/Position; **`IR`** toggles inherited rotation, **`P`** adds an unparented keyframe (limb stops following parent), and **`FK`** switches to forward kinematics.
- **1:43–2:20 (Blender-style transform tools):** `T` cycle axis, `Shift+T` scale axis, `Y` global/local toggle, **`G`** Blender-style grab, **`R`** Blender-style rotate, center circle = trackball rotate, `J` uniform part scale.
- **3:06–4:04 (cameras):** `Ctrl+B` enter camera view, `L` camera rule-of-thirds grid, `R` adjusts FOV, `Tracking` keyframe targets a rig, `AttachToPart` locks camera to a moving part.
- **4:07–7:21 (utilities, `RAGDOLLS`, and paths):**
  - `Rig -> Master Control` (global rig mover); `B` onion skin;
  - `View -> Dynamic Parent Tool` (`4:34`) — parents a prop/wand to `Right Arm` mid-animation;
  - `View -> Animation Layers` (`5:01`) for additive motion; `Rig -> Edit Pivot` (`5:15`) to change joint pivot in-place;
  - `Live Session` (`5:33`) for real-time collaborative animating (`Follow` / `Sync`);
  - `Library` (`5:59`) to store reusable poses, faces, and sounds;
  - `Annotate` (`6:14–6:22`) — **draw a freehand curve with your mouse and click `Apply Path`** to snap a limb along it;
  - **Ragdoll Simulator (`12:04–12:54`):** clicks `Simulate` to bake physics ragdoll falls directly into keyframes!
- **6:33–11:42 (effects, events, and Blender bridge):** built-in `Subtitles` (simple/advanced position, typewriter entrance, presets), `Vignette`, `Letterbox`, `Camera Shake`, `Screen Cover`, `Animation Events` (`VFX`, `Sound`, `Begin` code), and **exporting as an `.fbx` armature (`10:52–11:42`)** via Eclipse's Blender add-on.

## Technique (my words)
1. **Eclipse brings Blender ergonomics + Moon Animator effects into one Roblox plugin:** `G`/`R` modal transforms, `V`/`X`/`F`/`J` timeline editing, `Dynamic Parent Tool` for picking up/dropping props mid-clip, and `Animation Layers`.
2. **Standout time-savers:** `Annotate -> Apply Path` (sketch an arc with the mouse and snap a limb to it) and `Ragdoll Simulate` (drop a rig physically and bake the fall to keyframes instead of hand-posing knockbacks).

## What I take / fix
- **Physics ragdoll baking + `Dynamic Parent Tool` + `Apply Path`** are huge workflow upgrades over stock Moon Animator when doing weapon throws, knockdowns, or Blender handoffs.
- Watch out for Eclipse's built-in `Subtitles`/`Vignette` effects — great for renders/cutscenes, not exported inside `KeyframeSequence`s.
