# L01 - "ULTIMATE 10 Minute Guide to Blender Basics" (3DGreenhorn, Be_9yovWwWA)
Studied: full transcript + sheets at the key beats (navigation 0:24-0:38, edit tools ~5:00-5:21, lights 9:28-9:41). Not every sheet read; the transcript is narration-led and complete.
Ignore: the outro (11:36 on) is an affiliate course ad. Not part of the lesson.

| Time | Topic | Keys / UI | Python equivalent (headless) |
|---|---|---|---|
| 0:23 | Orbit / pan / zoom | MMB / Shift+MMB / Ctrl+MMB or wheel; no 3-button mouse: Prefs > Input > Emulate 3 Button Mouse (Alt+LMB) | n/a (viewport only) |
| 1:22 | Select | click, Shift+click add, drag box, Ctrl+drag removes, A all, Alt+A none | `obj.select_set(True)`, `bpy.ops.object.select_all(action='SELECT'/'DESELECT')` |
| 1:46 | Delete | X > Delete, or right-click | `bpy.data.objects.remove(o)` |
| 2:00 | Add | Shift+A (Mesh > Cube...) | `bpy.ops.mesh.primitive_cube_add(location=...)` |
| 2:15 | 3D cursor = where new objects spawn | Shift+RMB places it; Shift+S > Cursor to World Origin | `scene.cursor.location = (...)` |
| 2:57 | Duplicate | Shift+D then click | `bpy.ops.object.duplicate()` |
| 3:12 | Move/Rotate/Scale | G / R / S, then X, Y or Z to lock an axis. Axis colours: X red, Y green, Z blue | set `location`, `rotation_euler`, `scale` |
| 3:58 | Edit mode | Tab; 1/2/3 = vertex/edge/face | `bpy.ops.object.mode_set(mode='EDIT')`, bmesh |
| 4:40 | Extrude | E, click confirms. Right-click only cancels the MOVE: the duplicate geometry stays; Ctrl+Z | `bmesh.ops.extrude_face_region` |
| 5:15 | Inset | I (~ extrude, cancel, scale) | `bmesh.ops.inset_region` |
| 5:35 | Bevel | Ctrl+B, wheel = segments, vertex bevel Ctrl+Shift+B | `bpy.ops.mesh.bevel(offset=..., segments=...)` |
| 6:22 | Loop cut | Ctrl+R, wheel = cuts, G G slides | `bpy.ops.mesh.loopcut_slide` (needs a 3D view) or `bmesh.ops.subdivide_edgering` / bisect |
| 7:00 | Wireframe / X-ray | Shift+Z / Alt+Z | `shading.type`, `shading.show_xray` |
| 7:37 | Materials | Properties > Material > New; base colour; metallic (1 = metal), roughness. Solid mode does NOT show them; Z picks view | `bpy.data.materials.new`, `use_nodes`, Principled inputs |
| 8:23 | Per-face material | Edit mode: select faces, + slot, New, Assign | `obj.data.materials.append`, `poly.material_index` |
| 8:41 | Material Preview lighting = built-in HDRI, not in final render | | |
| 9:03 | Lights | default Point; Spot (cone), Area (one direction), Sun (strength first, distance irrelevant, only direction) | `bpy.data.lights.new(type='POINT'/'SPOT'/'AREA'/'SUN')` |
| 9:55 | Camera | Shift+A > Camera; Numpad 0 / camera icon; N panel > View > Lock Camera to View stops exiting when orbiting | `scene.camera` |
| 10:29 | Output | Output props: resolution. Render props: Eevee (real-time) vs Cycles (accurate) | `scene.render.resolution_x`, `scene.render.engine` |
| 10:54 | Render + save | F12; Image > Save As; File > Save As = Ctrl+Shift+S; new file Ctrl+N | `bpy.ops.render.render(write_still=True)`, `wm.save_as_mainfile` |

Gotchas worth keeping: scaling in Object mode changes `scale` (not the mesh) - apply with Ctrl+A before modifiers; new objects spawn at the cursor, not the origin.

**Lesson learned by the test:** `bmesh.ops.extrude_face_region` keeps the original face (11 faces, hidden internal face). Pressing E in the UI deletes it (10). Always `bmesh.ops.delete(faces=[src], context='FACES_ONLY')` after extruding, or QA reports non-manifold edges.
