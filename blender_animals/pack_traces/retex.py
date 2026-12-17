# retex.py - re-bake a STUDY trace's texture at higher resolution (projected from the original, crisp 'Closest' filtering),
# keep the walk copy's UVs/material identical. Shipped pets get their own paint instead (see SKILL.md).
import bpy, numpy as np
K = r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts"
_src = open(K + r"\autotrace.py").read()
_src = _src.replace("cu = sum(uv[l].uv.x for l in p.loop_indices) / p.loop_total", "cu = float(np.nan_to_num(sum(uv[l].uv.x for l in p.loop_indices) / p.loop_total))")
_src = _src.replace("cv = sum(uv[l].uv.y for l in p.loop_indices) / p.loop_total", "cv = float(np.nan_to_num(sum(uv[l].uv.y for l in p.loop_indices) / p.loop_total))")
_src = _src.replace("out[y, x] = TP[", "w.x = 0.0 if w.x != w.x else w.x; w.y = 0.0 if w.y != w.y else w.y; out[y, x] = TP[")
exec(_src, globals())
_up = open(K + r"\petlib.py").read()
exec(_up.replace('light = bake("DIFFUSE", False)', "light = base.copy()").replace("sc.cycles.samples = 96", "sc.cycles.samples = 4"), globals())
def retex(traced, orig, size=1024, walk=None, rim=False):
    base = traced.name.replace("_Traced", "")
    for im in [i for i in bpy.data.images if i.name.startswith(base + "_Painted")]: im.name = im.name + "_old"
    img = uv_and_paint(traced, base + "_Painted", size=size, painted="flat", rim=rim)
    project_texture(traced, orig, base + "_Painted", S=size, rim=False)
    img.pack()
    for m in traced.data.materials:
        if m and m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == "TEX_IMAGE": n.interpolation = "Closest"
    if walk is not None and len(walk.data.loops) == len(traced.data.loops):
        src = traced.data.uv_layers.active.data; a = np.empty(len(src) * 2); src.foreach_get("uv", a)
        wl = walk.data.uv_layers.active or walk.data.uv_layers.new(name="UVMap"); wl.data.foreach_set("uv", a)
        walk.data.materials.clear()
        for m in traced.data.materials: walk.data.materials.append(m)
    traced.data["tex_size"] = size
    return img.name
