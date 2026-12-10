# render frames of one R6 rig: call shoot(name, frames, view) -> list of png paths
import bpy, math, os
from mathutils import Vector

OUT = r"C:\Users\Eriol\Videos\study_pipeline\r6_refs\frames"


def shoot(name, frames, view='front34', tag='', size=(260, 320), ortho=7.0, zoff=0.0):
    sc = bpy.context.scene
    os.makedirs(OUT, exist_ok=True)
    cam = bpy.data.objects['R6Cam']
    ob = bpy.data.objects['R6_' + name]
    saved = {o.name: o.hide_render for o in bpy.data.objects}
    st = (sc.camera, sc.render.engine, sc.render.resolution_x, sc.render.resolution_y, sc.render.filepath)
    for o in bpy.data.objects:
        o.hide_render = o.type == 'MESH' and o.name != ob.name
    sc.camera = cam; sc.render.engine = 'BLENDER_WORKBENCH'
    sc.render.resolution_x, sc.render.resolution_y = size
    arm = bpy.data.objects['R6Arm_' + name]
    tgt = Vector((arm.location.x, arm.location.y, 2.6 + zoff))
    d = {'front34': Vector((7, 11, 2.5)), 'side': Vector((14, 0, 1.0)), 'front': Vector((0, 14, 1.5))}[view]
    cam.location = tgt + d
    cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler()
    cam.data.type = 'ORTHO'; cam.data.ortho_scale = ortho
    paths = []
    for f in frames:
        sc.frame_set(f)
        p = os.path.join(OUT, f"{name}{tag}_{view}_{f:03d}.png"); sc.render.filepath = p
        bpy.ops.render.render(write_still=True); paths.append(p)
    for k, v in saved.items():
        bpy.data.objects[k].hide_render = v
    sc.camera, sc.render.engine, sc.render.resolution_x, sc.render.resolution_y, sc.render.filepath = st
    return paths
