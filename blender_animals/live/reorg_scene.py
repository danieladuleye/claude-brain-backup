# reorg_scene.py - make everything visible and lay the study scene out compactly, labelled, by category.
# globals in: DRY (True = only report the plan). Keeps every existing collection NAME (scripts look them up by name);
# nests them under numbered category parents and moves whole units (mesh + rig + parented children together).
# Layout: row 1 = Pack Animals | Custom Animals | Brainrots ; row 2 = Source Models | Archive. Each block is shelf-packed
# (units left to right in alphabetical order, wrap at the block width), with a text label above every unit.
import bpy, math
from mathutils import Vector
DRY = globals().get("DRY", True)
sc = bpy.data.scenes["Scene"]; vl = sc.view_layers[0]
CATS = ["01_Pack_Animals", "02_Custom_Animals", "03_Brainrots", "04_Source_Models", "05_Archive"]
ARCH = {"AG_old", "Rebuilt_1to1", "Rebuild_TungSahur", "HandBuilt_TungSahur", "HandBuilt_Capybara", "Casita_Practice",
        "Stag_Follow", "Eggs_Study", "Collection", "R6_Study"}
def cat_of_coll(n):
    if n in CATS or n == "00_Labels": return None
    if n in ARCH: return "05_Archive"
    if n == "StudioModels": return "04_Source_Models"
    if n == "Brainrot_Traces": return "03_Brainrots"
    if n.startswith("Custom_") or n.endswith("_Design") or n == "RedPanda": return "02_Custom_Animals"
    return "01_Pack_Animals"
rep = {}
# ------------------------------------------------ 1. everything visible
if not DRY:
    for c in bpy.data.collections: c.hide_viewport = False
    def lc_walk(lc):
        lc.exclude = False; lc.hide_viewport = False
        for ch in lc.children: lc_walk(ch)
    lc_walk(vl.layer_collection)
    for o in sc.objects:
        o.hide_viewport = False
        try: o.hide_set(False, view_layer=vl)
        except Exception: pass
# ------------------------------------------------ 2. collection tree
parents = {}
for n in CATS + ["00_Labels"]:
    c = bpy.data.collections.get(n)
    if c is None and not DRY:
        c = bpy.data.collections.new(n); sc.collection.children.link(c)
    parents[n] = c
r6 = [o for o in sc.collection.objects if o.name.startswith(("R6_", "R6Arm_"))]
if not DRY and r6:
    c = bpy.data.collections.get("R6_Study") or bpy.data.collections.new("R6_Study")
    if c.name not in [x.name for x in sc.collection.children]: sc.collection.children.link(c)
    for o in r6: c.objects.link(o); sc.collection.objects.unlink(o)
n_nest = 0
for c in list(sc.collection.children):
    cat = cat_of_coll(c.name)
    if cat:
        n_nest += 1
        if not DRY: parents[cat].children.link(c); sc.collection.children.unlink(c)
rep["nested"] = n_nest
# ------------------------------------------------ 3. units
def leafname(o):
    for c in o.users_collection:
        if c.name not in CATS: return c.name
    return "?"
SPLIT = {"Brainrot_Traces", "StudioModels", "Rebuilt_1to1", "AG_old"}
def unit_key(o):
    ln = leafname(o)
    if ln in SPLIT:
        k = o.name.split("_")[0]
        if k.endswith("1") and len(k) > 3: k = k[:-1]
        return (ln, k)
    return (ln, ln)
def is_r6(o): return o.name.startswith(("R6_", "R6Arm_"))
def catof(o):
    if is_r6(o): return "05_Archive"
    return cat_of_coll(leafname(o)) or "05_Archive"
obs = [o for o in sc.objects if o.type not in ("CAMERA", "LIGHT") and leafname(o) != "00_Labels"
       and (leafname(o) != "?" or is_r6(o))]
par = {o.name: o.name for o in obs}
def find(a):
    while par[a] != a: par[a] = par[par[a]]; a = par[a]
    return a
def union(a, b):
    if a in par and b in par: par[find(a)] = find(b)
first = {}
for o in obs:
    k = ("R6", "R6") if is_r6(o) else unit_key(o)
    if k in first: union(o.name, first[k])
    else: first[k] = o.name
for o in obs:
    if o.parent: union(o.name, o.parent.name)
    for m in getattr(o, "modifiers", []):
        if m.type == "ARMATURE" and m.object: union(o.name, m.object.name)
comps = {}
for o in obs: comps.setdefault(find(o.name), []).append(o)
def wbb(o):
    if o.type in ("MESH", "ARMATURE", "EMPTY", "CURVE", "FONT"):
        return [o.matrix_world @ Vector(c) for c in o.bound_box]
    return [o.matrix_world.translation.copy()]
def bbox(group, off=None):
    P = [p for o in group for p in wbb(o)]
    mn = Vector([min(p[i] for p in P) for i in range(3)]); mx = Vector([max(p[i] for p in P) for i in range(3)])
    if off is not None: mn = mn + off; mx = mx + off
    return mn, mx
def desc(o, group):
    out = [o]
    for q in group:
        p = q.parent
        while p is not None:
            if p == o: out.append(q); break
            p = p.parent
    return out
def roots(group):
    s = set(group); return [o for o in group if not (o.parent and o.parent in s)]
def label_of(group):
    if is_r6(group[0]): return "R6 Study"
    n = unit_key(group[0])[1]
    for a, b in (("_Traced_Study", " (study)"), ("_Trace", ""), ("Custom_", ""), ("_Design", ""), ("_", " ")):
        n = n.replace(a, b)
    return n
def shelf(items, W, gx, gy):
    x = y = rowd = 0.0; pos = []; maxw = 0.0
    for w, d in items:
        if x > 0 and x + w > W: x = 0; y -= rowd + gy; rowd = 0
        pos.append((x, y)); x += w + gx; rowd = max(rowd, d); maxw = max(maxw, x - gx)
    return pos, (maxw, -y + rowd)
units = {c: [] for c in CATS}
for root, group in comps.items():
    u = dict(name=label_of(group), group=group, subs=[])
    rs = roots(group)
    subs = {}
    for o in rs:
        key = o.name
        for m in getattr(o, "modifiers", []):
            if m.type == "ARMATURE" and m.object and m.object in rs: key = m.object.name
        subs.setdefault(key, []).append(o)
    mn, mx = bbox(group)
    if (mx.x - mn.x > 40 or mx.y - mn.y > 30) and len(subs) > 1:
        items = []
        for key in sorted(subs):
            sg = subs[key]; allo = [q for r in sg for q in desc(r, group)]
            smn, smx = bbox(allo); items.append((sg, smn, smx))
        isz = [(b.x - a.x, b.y - a.y) for _, a, b in items]
        pos, _ = shelf(isz, max(40, max(w for w, _ in isz), math.sqrt(sum((w + 2) * (d + 2) for w, d in isz) * 1.3)), 2, 2)
        for (sg, smn, smx), (px, py) in zip(items, pos):
            u["subs"].append((sg, Vector((px - smn.x, py - smx.y, 0))))
        u["repacked"] = True
    else:
        u["subs"] = [(rs, Vector((0, 0, 0)))]
    P = []
    for sg, d in u["subs"]:
        a, b = bbox([q for r in sg for q in desc(r, group)], d); P += [a, b]
    u["mn"] = Vector([min(p[i] for p in P) for i in range(3)]); u["mx"] = Vector([max(p[i] for p in P) for i in range(3)])
    units[catof(group[0])].append(u)
# ------------------------------------------------ 4. shelf-pack each category
GX, GY = 3.0, 4.5
blocks = {}
for cat in CATS:
    us = sorted(units[cat], key=lambda u: u["name"].lower())
    if not us: continue
    sizes = [(u["mx"].x - u["mn"].x, u["mx"].y - u["mn"].y) for u in us]
    area = sum((w + GX) * (d + GY) for w, d in sizes)
    W = max(max(w for w, _ in sizes), math.sqrt(area * 1.5))
    pos, (bw, bd) = shelf(sizes, W, GX, GY)
    blocks[cat] = dict(us=us, pos=pos, W=bw, D=bd)
GAP = 30
order = [["01_Pack_Animals", "02_Custom_Animals", "03_Brainrots"], ["04_Source_Models", "05_Archive"]]
origins = {}; y0 = 0.0
for row in order:
    x0 = 0.0; depth = 0
    for cat in row:
        if cat not in blocks: continue
        origins[cat] = (x0, y0); x0 += blocks[cat]["W"] + GAP; depth = max(depth, blocks[cat]["D"])
    y0 -= depth + GAP + 10
rep["blocks"] = {c: dict(units=len(b["us"]), size=(round(b["W"]), round(b["D"])), origin=tuple(round(v) for v in origins[c]))
                 for c, b in blocks.items()}
rep["extent"] = (round(max(origins[c][0] + blocks[c]["W"] for c in blocks)), round(-min(origins[c][1] - blocks[c]["D"] for c in blocks)))
rep["repacked"] = [u["name"] for c in CATS for u in units[c] if u.get("repacked")]
rep["big"] = sorted([(u["name"], round(u["mx"].x - u["mn"].x), round(u["mx"].y - u["mn"].y)) for c in CATS for u in units[c]], key=lambda t: -t[1] * t[2])[:8]
# ------------------------------------------------ 5. apply + labels
if not DRY:
    lab = parents["00_Labels"]
    for o in list(lab.objects):
        cu = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if cu and cu.users == 0: bpy.data.curves.remove(cu)
    mat = bpy.data.materials.get("LBL_White") or bpy.data.materials.new("LBL_White")
    mat.diffuse_color = (0.95, 0.95, 0.95, 1)
    def text(body, loc, size):
        cu = bpy.data.curves.new("LBL_" + body[:50], "FONT"); cu.body = body; cu.size = size
        cu.materials.append(mat)
        ob = bpy.data.objects.new("LBL_" + body[:50], cu); lab.objects.link(ob); ob.location = loc; ob.hide_select = True
    for cat, b in blocks.items():
        ox, oy = origins[cat]
        text(cat[3:].replace("_", " ").upper(), (ox, oy + 5, 0), 4.5)
        for u, (px, py) in zip(b["us"], b["pos"]):
            g = Vector((ox + px - u["mn"].x, oy + py - u["mx"].y, 0))
            for sg, d in u["subs"]:
                for o in sg: o.matrix_world.translation += d + g
            text(u["name"], (ox + px, oy + py + 0.8, 0), 1.2)
    bpy.context.view_layer.update()
    try:
        for win in bpy.context.window_manager.windows:
            for area in win.screen.areas:
                if area.type == "VIEW_3D":
                    reg = [r for r in area.regions if r.type == "WINDOW"][0]
                    with bpy.context.temp_override(window=win, area=area, region=reg):
                        area.spaces[0].clip_end = max(area.spaces[0].clip_end, 5000)
                        bpy.ops.view3d.view_all(center=False)
    except Exception as e:
        rep["view_err"] = str(e)
result = rep
