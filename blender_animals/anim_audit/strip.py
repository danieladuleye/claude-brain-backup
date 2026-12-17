# strip.py - 6-frame side-view strips (textured EEVEE) of animated pet meshes, one PNG per object.
# blender -b copy.blend --python strip.py -- outdir res view OBJ[@f,f,f,...] [OBJ...]
# view: side | front | q | close (side, framed on the lower 45% = legs). Frames default to 6 evenly across the action.
import bpy, sys, math, os
import numpy as np
from mathutils import Vector

a = sys.argv[sys.argv.index("--") + 1:]
outdir, res, view, specs = a[0], int(a[1]), a[2], a[3:]
scn = bpy.context.scene
scn.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
scn.render.resolution_x = scn.render.resolution_y = res
scn.render.resolution_percentage = 100
scn.view_settings.view_transform = "Standard"
w = scn.world or bpy.data.worlds.new("W"); scn.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.44, 0.48, 1)
sun = bpy.data.objects.new("_sun", bpy.data.lights.new("_sun", "SUN")); scn.collection.objects.link(sun)
sun.data.energy = 2.5; sun.rotation_euler = (math.radians(45), 0, math.radians(-35))


def unexclude(lc):
    lc.exclude = False; lc.hide_viewport = False
    for c in lc.children: unexclude(c)


unexclude(bpy.context.view_layer.layer_collection)
# the audit copy lives in another folder: point '//' image paths at the original scene's folder (read only)
SRC = "C:/Users/Eriol/Videos/brainrot_reverse_engineer/"
for im in bpy.data.images:
    if im.filepath.startswith("//") and not im.packed_file:
        im.filepath = SRC + im.filepath[2:].replace("\\", "/")
        im.reload()
cd = bpy.data.cameras.new("c"); cd.type = "ORTHO"
cam = bpy.data.objects.new("c", cd); scn.collection.objects.link(cam); scn.camera = cam
# ground line
bpy.ops.mesh.primitive_plane_add(size=1)
gnd = bpy.context.active_object; gnd.name = "_ground"
gm = bpy.data.materials.new("_g"); gm.use_nodes = True
gm.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (0.25, 0.27, 0.3, 1); gnd.data.materials.append(gm)

for spec in specs:
    name, _, fr = spec.partition("@")
    o = bpy.data.objects[name]
    rig = next(m.object for m in o.modifiers if m.type == "ARMATURE")
    ad = rig.animation_data
    act = ad.action or next(s.action for t in ad.nla_tracks for s in t.strips if s.action)
    for t in ad.nla_tracks: t.mute = True
    ad.action = act
    if hasattr(ad, "action_slot") and ad.action_slot is None and len(act.slots): ad.action_slot = act.slots[0]
    f0, f1 = int(act.frame_range[0]), int(act.frame_range[1])
    frames = [int(x) for x in fr.split(",")] if fr else [round(f0 + (f1 - f0) * i / 6) for i in range(6)]
    for x in scn.objects:
        x.hide_render = x not in (o, sun, cam, gnd)
    o.hide_viewport = False; o.hide_set(False)
    # framing: union of evaluated bounds over the chosen frames
    mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
    for f in frames:
        scn.frame_set(f)
        ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
        for v in ev.data.vertices:
            p = o.matrix_world @ v.co
            mn = Vector(map(min, mn, p)); mx = Vector(map(max, mx, p))
    mn.z = min(mn.z, 0.0)  # always show the world floor (z=0) so floating/sinking is visible
    if view == "close":
        mx.z = mn.z + (mx.z - mn.z) * 0.45
    c = (mn + mx) / 2; size = max(mx - mn)
    gnd.location = (c.x, c.y, mn.z - 0.002 if view != "close" else 0); gnd.scale = (size * 4, size * 4, 1)
    gnd.location.z = 0.0
    d = {"side": Vector((-1, 0, 0.05)), "close": Vector((-1, 0, 0.05)), "q": Vector((-0.8, 1, 0.35)), "front": Vector((0, 1, 0.15))}[view]
    cd.ortho_scale = size * 1.15
    cam.location = c + d.normalized() * size * 4
    cam.rotation_euler = (c - cam.location).to_track_quat("-Z", "Y").to_euler()
    cd.clip_end = size * 10
    tiles = []
    for f in frames:
        scn.frame_set(f)
        p = f"{outdir}/_tmp_{name}_{f:03d}.png"
        scn.render.filepath = p
        bpy.ops.render.render(write_still=True)
        im = bpy.data.images.load(p)
        px = np.array(im.pixels[:], dtype=np.float32).reshape(res, res, 4)
        px[:, :2] = (0.9, 0.2, 0.2, 1)  # red divider
        tiles.append(px); bpy.data.images.remove(im); os.remove(p)
    strip = np.concatenate(tiles, axis=1)
    out = bpy.data.images.new("strip", res * len(frames), res, alpha=True)
    out.pixels = strip.ravel(); out.filepath_raw = f"{outdir}/{name}_{view}.png"; out.file_format = "PNG"; out.save()
    bpy.data.images.remove(out)
    print("STRIP", name, frames, flush=True)
