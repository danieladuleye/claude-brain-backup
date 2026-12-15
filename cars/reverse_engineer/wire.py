# Wireframe + topology study for chosen cars: per part islands, open edges, tris, size; wire renders in 3 views
import bpy, bmesh, sys, os, math, json
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; src, out = a[0], a[1]; names = a[2:]; os.makedirs(out, exist_ok=True)
rep = {}
for name in names:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.wm.obj_import(filepath=os.path.join(src, name + ".obj"), use_split_groups=True)
    obs = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    parts = []
    for o in obs:
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
        seen = set(); isl = 0
        for f in bm.faces:
            if f.index in seen: continue
            isl += 1; st = [f]; seen.add(f.index)
            while st:
                g = st.pop()
                for e in g.edges:
                    for h in e.link_faces:
                        if h.index not in seen: seen.add(h.index); st.append(h)
        op = sum(1 for e in bm.edges if e.is_boundary)
        tris = sum(len(f.verts) - 2 for f in bm.faces); quads = sum(1 for f in bm.faces if len(f.verts) == 4)
        d = o.dimensions
        parts.append({"n": o.name, "tris": tris, "quadfrac": round(quads / max(1, len(bm.faces)), 2), "islands": isl, "open": op,
                      "dim": [round(d.x, 2), round(d.y, 2), round(d.z, 2)], "mat": [m.name for m in o.data.materials][:3]})
        bm.free()
    rep[name] = sorted(parts, key=lambda p: -p["tris"])
    # wire render: workbench, wireframe overlay via wireframe modifier-free approach -> use workbench with outline + wire shading
    sc = bpy.context.scene; sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "MATERIAL"; sc.display.shading.show_object_outline = True
    sc.render.resolution_x = 1000; sc.render.resolution_y = 600
    for o in obs:
        m = o.modifiers.new("W", "WIREFRAME"); m.thickness = 0.02; m.use_replace = False; m.material_offset = 50
    wm = bpy.data.materials.new("wire"); wm.diffuse_color = (0, 0, 0, 1)
    for o in obs:
        while len(o.data.materials) < 51: o.data.materials.append(None)
        o.data.materials[50] = wm
    mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
    for o in obs:
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c); mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
    ctr = (mn + mx) / 2; size = mx - mn; R = size.length
    cam = bpy.data.cameras.new("C"); co = bpy.data.objects.new("C", cam); sc.collection.objects.link(co); sc.camera = co
    long_y = size.y > size.x
    for k, d in {"wq": Vector((1, -1, .5)), "wside": Vector((1, 0, .02)) if long_y else Vector((0, -1, .02)),
                 "wfront": Vector((0, -1, .05)) if long_y else Vector((1, 0, .05))}.items():
        d = d.normalized(); co.location = ctr + d * R * 1.2; co.rotation_euler = (ctr - co.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(out, f"{name}_{k}.png"); bpy.ops.render.render(write_still=True)
json.dump(rep, open(os.path.join(out, "topology.json"), "w"), indent=1)
for k, v in rep.items():
    print("CAR", k, "parts", len(v), "tris", sum(p["tris"] for p in v))
    for p in v[:14]: print("  ", p)
