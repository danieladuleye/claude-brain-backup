# score_traces.py - silhouette IoU (6 object-local views) of every traced mesh vs its original. Runs in the live bridge.
# globals in: PAIRS = [(label, orig_name, traced_name)], optional OUT json path. sets result.
import bpy, numpy as np, json, mathutils, os
RES = 256
VIEWS = [("front", (0,0,-1)), ("back", (0,0,1)), ("left", (-1,0,0)), ("right", (1,0,0)), ("top", (0,1,0)), ("iso", (0.6,0.5,-0.6))]
sc0 = bpy.context.scene
sc = bpy.data.scenes.get("_score") or bpy.data.scenes.new("_score")
sc.render.engine = "BLENDER_WORKBENCH"; sc.render.film_transparent = True
sc.render.resolution_x = sc.render.resolution_y = RES; sc.render.image_settings.file_format = "PNG"
sc.display.shading.light = "FLAT"; sc.display.shading.color_type = "TEXTURE"
cam = bpy.data.objects.get("_scorecam") or bpy.data.objects.new("_scorecam", bpy.data.cameras.new("_scorecam"))
cam.data.type = "ORTHO"
if cam.name not in sc.collection.objects: sc.collection.objects.link(cam)
sc.camera = cam
TMP = os.path.join(bpy.app.tempdir, "_sc.png")
def bbox(ob):
    dg = bpy.context.evaluated_depsgraph_get(); e = ob.evaluated_get(dg)
    pts = [ob.matrix_world @ mathutils.Vector(c) for c in e.bound_box]
    mn = mathutils.Vector([min(p[i] for p in pts) for i in range(3)]); mx = mathutils.Vector([max(p[i] for p in pts) for i in range(3)])
    return (mn + mx) / 2, mx - mn
def masks(ob, ref_scale, rot):
    sc.collection.objects.link(ob); cen, dim = bbox(ob); out = []
    for nm, d in VIEWS:
        v = rot @ mathutils.Vector(d).normalized()
        cam.location = cen + v * 50; cam.rotation_euler = (-v).to_track_quat("-Z", "Y").to_euler()
        cam.data.ortho_scale = ref_scale; cam.data.clip_end = 200
        sc.render.filepath = TMP; bpy.ops.render.render(write_still=True, scene=sc.name)
        im = bpy.data.images.load(TMP); px = np.array(im.pixels[:]).reshape(RES, RES, 4); bpy.data.images.remove(im); out.append((px[:, :, 3] > 0.5, px[:, :, :3]))
    sc.collection.objects.unlink(ob); return out
res = {}
for label, on, tn in PAIRS:
    try:
        o, t = bpy.data.objects[on], bpy.data.objects[tn]
        cen, dim = bbox(o); scale = max(dim) * 1.2
        rot = o.matrix_world.to_3x3().normalized()
        ma = masks(o, scale, rot); mb = masks(t, scale, o.matrix_world.to_3x3().normalized())
        ious = [float((a[0] & b[0]).sum() / max(1, (a[0] | b[0]).sum())) for a, b in zip(ma, mb)]
        cols = []
        for a, b in zip(ma, mb):
            m = a[0] & b[0]
            cols.append(float(1 - np.abs(a[1][m] - b[1][m]).mean()) if m.sum() else 0.0)
        res[label] = dict(mean=round(sum(ious) / 6, 3), min=round(min(ious), 3), col=round(sum(cols) / 6, 3), views=[round(x, 3) for x in ious], vo=len(o.data.vertices), vt=len(t.data.vertices))
    except Exception as e:
        res[label] = dict(error=str(e)[:150])
result = res
