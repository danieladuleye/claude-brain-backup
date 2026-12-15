# strip(rig, out_png_prefix, frames, view) - render a playback strip of one rig in the live scene with a temp ortho camera,
# then restore everything. view: "side" (left side) or "front" or "q" (three-quarter).
import bpy, math
from mathutils import Vector


def strip(rig, prefix, frames, view="side", res=360):
    scn = bpy.context.scene
    keep = dict(engine=scn.render.engine, cam=scn.camera, x=scn.render.resolution_x, y=scn.render.resolution_y,
                pct=scn.render.resolution_percentage, f=scn.frame_current, fp=scn.render.filepath, film=scn.render.film_transparent)
    import gaitlib
    meshes = gaitlib.meshes_of(rig)
    hidden = []
    for o in scn.objects:                       # solo the animal
        if o.type in ("MESH", "CURVE", "EMPTY") and o not in meshes and not o.hide_render:
            o.hide_render = True; hidden.append(o)
    pts = [me.matrix_world @ Vector(c) for me in meshes for c in me.bound_box]
    c = sum(pts, Vector()) / len(pts)
    size = max((max(p[i] for p in pts) - min(p[i] for p in pts)) for i in range(3))
    fwd = gaitlib.forward_of(rig); side = Vector((0, 0, 1)).cross(fwd)
    d = {"side": -side, "front": fwd, "q": (fwd - side * 1.3).normalized()}[view]
    cd = bpy.data.cameras.new("_strip_cam"); cd.type = "ORTHO"; cd.ortho_scale = size * 1.35
    cam = bpy.data.objects.new("_strip_cam", cd); scn.collection.objects.link(cam)
    cam.location = c + d * size * 3 + Vector((0, 0, size * 0.15))
    cam.rotation_euler = (c - cam.location).to_track_quat("-Z", "Y").to_euler()
    ld = bpy.data.lights.new("_strip_sun", "SUN"); ld.energy = 3; sun = bpy.data.objects.new("_strip_sun", ld)
    scn.collection.objects.link(sun); sun.rotation_euler = (math.radians(50), 0, math.radians(30))
    scn.camera = cam; scn.render.engine = "BLENDER_WORKBENCH"
    sh = scn.display.shading; old_sh = (sh.light, sh.color_type)
    sh.light = "STUDIO"; sh.color_type = "TEXTURE"
    scn.render.resolution_x = scn.render.resolution_y = res; scn.render.resolution_percentage = 100
    out = []
    try:
        for f in frames:
            scn.frame_set(f); scn.render.filepath = f"{prefix}_{f:03d}.png"
            bpy.ops.render.render(write_still=True); out.append(scn.render.filepath)
    finally:
        sh.light, sh.color_type = old_sh
        for o in hidden: o.hide_render = False
        bpy.data.objects.remove(cam); bpy.data.cameras.remove(cd); bpy.data.objects.remove(sun); bpy.data.lights.remove(ld)
        scn.render.engine = keep["engine"]; scn.camera = keep["cam"]; scn.render.resolution_x = keep["x"]
        scn.render.resolution_y = keep["y"]; scn.render.resolution_percentage = keep["pct"]; scn.render.filepath = keep["fp"]
        scn.frame_set(keep["f"])
    return out
