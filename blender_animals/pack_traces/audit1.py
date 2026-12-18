# audit1.py - one-character audit. globals in: CODE. Renders 6 angles original (top) vs trace (bottom) in REST pose and lists original
# parts (welded components) that have no matching island in the trace. result = dict(sheet=path, missing=[...], iou=...)
import bpy, mathutils, numpy as np
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\autotrace.py").read())
exec(open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\anim_audit\fixes\islandlib.py").read().split("def scan")[0])
SD = r"C:/Users/Eriol/AppData/Local/Temp/claude/s/489354335513/scratchpad/"
def _src(code): return bpy.data.objects.get(code + "1") or bpy.data.objects.get("Animal" + code + "1")
def audit(code, src=None, traced=None):
    o = src or _src(code); t = traced or bpy.data.objects[code + "_Traced"]
    arms = [a for a in bpy.data.objects if a.type == "ARMATURE"]; old = {a.name: a.data.pose_position for a in arms}
    for a in arms: a.data.pose_position = "REST"
    bpy.context.view_layer.update()
    sc = bpy.data.scenes["_score"]; cam = bpy.data.objects["_scorecam"]
    sc.render.resolution_x = sc.render.resolution_y = 360; sc.render.film_transparent = False
    sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "TEXTURE"
    views = [(0, 0, -1), (0, 0, 1), (-1, 0, 0), (1, 0, 0), (0, 1, 0), (0.6, 0.45, -0.6)]
    cen0 = None; files = []
    for ob in (o, t):
        sc.collection.objects.link(ob)
        pts = [ob.matrix_world @ mathutils.Vector(c) for c in ob.bound_box]; cen = sum(pts, mathutils.Vector()) / 8
        ext = max(max(p[i] for p in pts) - min(p[i] for p in pts) for i in range(3)); cam.data.ortho_scale = ext * 1.15
        for k, d in enumerate(views):
            v = ob.matrix_world.to_3x3().normalized() @ mathutils.Vector(d).normalized()
            cam.location = cen + v * 60; cam.rotation_euler = (-v).to_track_quat("-Z", "Y").to_euler()
            p = SD + "_a_%s_%d_%d.png" % (code, 0 if ob is o else 1, k); sc.render.filepath = p
            bpy.ops.render.render(write_still=True, scene="_score"); files.append(p)
        sc.collection.objects.unlink(ob)
    for a in arms: a.data.pose_position = old[a.name]
    sc.render.resolution_x = sc.render.resolution_y = 256; sc.render.film_transparent = True
    # missing parts: original components with no trace island of nearly the same bbox
    cs = components(o); G, co = islands(t.data)
    # orig is in orig-local, trace is in its own local with same orientation (offset only via matrix); compare in local coords
    tb = [(co[g].min(0), co[g].max(0)) for g in G]
    miss = []
    for c in cs:
        P = np.array(c["pts"]); mn, mx = P.min(0), P.max(0)
        if not any(np.abs(a - mn).max() < 0.04 and np.abs(b - mx).max() < 0.04 for a, b in tb):
            # maybe merged into a bigger island: contained?
            inside = any((a <= mn + 0.04).all() and (b >= mx - 0.04).all() for a, b in tb)
            if not inside: miss.append(dict(bb=[[round(x, 2) for x in mn], [round(x, 2) for x in mx]], n=len(P)))
    return dict(files=files, missing=miss, orig_parts=len(cs), trace_islands=len(G))
