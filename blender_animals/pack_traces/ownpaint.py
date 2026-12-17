# ownpaint.py - repaint a traced mesh with OUR OWN flat pack-style texture (per-face colour sampled once from the original,
# normal-based tone, rim lines, high-res bake). No projected / copied texels. exec in the live bridge.
import bpy, re, numpy as np
K = r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts"
_src = open(K + r"\autotrace.py").read()
# NaN-safe UV sampling (the 'NaN to integer' failures)
_src = _src.replace("cu = sum(uv[l].uv.x for l in p.loop_indices) / p.loop_total", "cu = float(np.nan_to_num(sum(uv[l].uv.x for l in p.loop_indices) / p.loop_total))")
_src = _src.replace("cv = sum(uv[l].uv.y for l in p.loop_indices) / p.loop_total", "cv = float(np.nan_to_num(sum(uv[l].uv.y for l in p.loop_indices) / p.loop_total))")
exec(_src, globals())
_up = open(K + r"\petlib.py").read()
# flat paint never uses the diffuse light pass: skip it, and emission bakes need no samples
_up2 = _up.replace('light = bake("DIFFUSE", False)', "light = base.copy()").replace("sc.cycles.samples = 96", "sc.cycles.samples = 4")
assert _up2 != _up
exec(_up2[_up2.index("def uv_and_paint"):_up2.index("def uv_and_paint") + 20000].split("\ndef ", 2)[0] if False else _up2, globals())
def pack_tone(ob):
    at = ob.data.attributes["partcol"]
    for poly in ob.data.polygons:
        n = poly.normal
        k = 1.0 + 0.07 * max(0.0, n.y) - 0.10 * max(0.0, -n.y) + 0.03 * max(0.0, -n.z) - 0.04 * abs(n.x)
        c = at.data[poly.index].color; at.data[poly.index].color = (c[0] * k, c[1] * k, c[2] * k, 1.0)
def repaint(traced, orig, size=1024, walk=None):
    sampled = traced.data.get("own_painted")
    transfer_colours(traced, orig); pack_tone(traced)
    img = uv_and_paint(traced, traced.name.replace("_Traced", "") + "_PaintedOwn", size=size, painted="flat", rim=True)
    img.pack()
    if walk is not None and len(walk.data.loops) == len(traced.data.loops):
        # give the walk copy the same UVs + material so both look identical
        src = traced.data.uv_layers.active.data; n = len(src); a = np.empty(n * 2); src.foreach_get("uv", a)
        wl = walk.data.uv_layers.active or walk.data.uv_layers.new(name="UVMap"); wl.data.foreach_set("uv", a)
        walk.data.materials.clear()
        for m in traced.data.materials: walk.data.materials.append(m)
    traced.data["own_painted"] = size
    return img.name
