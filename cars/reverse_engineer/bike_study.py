# Import each downloaded bike GLB (data only), measure construction + proportions, render side and 3/4 views.
import bpy, sys, os, glob, math, json
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; src, out = a[0], a[1]; os.makedirs(out, exist_ok=True)
res = {}
for f in sorted(glob.glob(os.path.join(src, "*.glb"))):
    name = os.path.splitext(os.path.basename(f))[0]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=f)
    obs = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    # apply transforms into a copy-free measurement: split loose parts
    bpy.ops.object.select_all(action="DESELECT")
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    if len(obs) > 1: bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    me = ob.data
    tris = sum(len(p.vertices) - 2 for p in me.polygons); quads = sum(1 for p in me.polygons if len(p.vertices) == 4)
    mats = {}
    for p in me.polygons:
        m = me.materials[p.material_index] if me.materials else None
        k = m.name if m else "none"; mats[k] = mats.get(k, 0) + len(p.vertices) - 2
    mcol = {}
    for m in me.materials:
        if m and m.use_nodes:
            b = m.node_tree.nodes.get("Principled BSDF")
            if b: mcol[m.name] = [round(x, 2) for x in b.inputs["Base Color"].default_value[:3]]
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.separate(type="LOOSE"); bpy.ops.object.mode_set(mode="OBJECT")
    parts = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    def box(o):
        ws = [o.matrix_world @ v.co for v in o.data.vertices]
        return Vector([min(w[i] for w in ws) for i in range(3)]), Vector([max(w[i] for w in ws) for i in range(3)])
    B = [box(o) for o in parts]
    mn = Vector([min(b[0][i] for b in B) for i in range(3)]); mx = Vector([max(b[1][i] for b in B) for i in range(3)])
    size = mx - mn; L_ax = 0 if size.x > size.y else 1; W_ax = 1 - L_ax; L = size[L_ax]; H = size.z
    # wheels: roughly round in the length/height plane, thin across, reaching the ground; merge parts sharing a centre
    cands = []
    for (lo, hi) in B:
        d = hi - lo; dl, dh, dw = d[L_ax], d.z, d[W_ax]
        if dl > 0.12 * L and abs(dl - dh) < 0.15 * max(dl, dh) and dw < 0.6 * dl and lo.z - mn.z < 0.08 * H:
            cands.append(((lo[L_ax] + hi[L_ax]) / 2, max(dl, dh)))
    wheels = []
    for c, dia in sorted(cands):
        if wheels and abs(c - wheels[-1][0]) < 0.1 * L: wheels[-1] = (wheels[-1][0], max(dia, wheels[-1][1]))
        else: wheels.append((c, dia))
    r = {"tris": tris, "quad_faces": quads, "loose_parts": len(parts), "materials": len(mats),
         "tris_per_material": dict(sorted(mats.items(), key=lambda x: -x[1])), "colors": mcol,
         "size_LWH": [round(L, 3), round(size[W_ax], 3), round(H, 3)]}
    if len(wheels) >= 2:
        f_, b_ = wheels[0], wheels[-1]; dia = max(f_[1], b_[1])
        r.update({"wheel_dia/L": round(dia / L, 3), "wheelbase/L": round((b_[0] - f_[0]) / L, 3),
                  "H/L": round(H / L, 3), "W/L": round(size[W_ax] / L, 3), "wheel_dia/H": round(dia / H, 3),
                  "front_rear_dia": [round(f_[1] / L, 3), round(b_[1] / L, 3)]})
    res[name] = r; print("BIKE", name, json.dumps({k: v for k, v in r.items() if k not in ("tris_per_material", "colors")}))
    sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = 700; sc.render.resolution_y = 500
    sc.view_settings.view_transform = "AgX"
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.8, .82, .85, 1)
    bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), 0, math.radians(30))); bpy.context.object.data.energy = 3
    cam = bpy.data.cameras.new("C"); co = bpy.data.objects.new("C", cam); sc.collection.objects.link(co); sc.camera = co
    ctr = (mn + mx) / 2; R = size.length
    side = Vector((0, -1, .05)) if L_ax == 0 else Vector((1, 0, .05))
    for k, d in {"side": side, "q": Vector((1, -1, .45))}.items():
        d = d.normalized(); co.location = ctr + d * R * 1.7
        co.rotation_euler = (ctr - co.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(out, f"{name}_{k}.png"); bpy.ops.render.render(write_still=True)
json.dump(res, open(os.path.join(out, "bikes.json"), "w"), indent=1)
