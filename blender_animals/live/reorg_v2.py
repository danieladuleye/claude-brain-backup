# reorg_v2.py - collision-free layout of the study scene. Replaces reorg_scene.py's placement (v1 only packed whole units:
# copies inside a unit overlapped, labels were never sized, rebuilt models sat under the floor, labels repeated).
# globals in: DRY (True = plan + estimate only). Idempotent: works from current positions.
#  * units = collection + (for the big split collections) name prefix; items = rig+mesh groups inside a unit (orig / idle / walk copies)
#  * every item gets its own slot (gap 2.0), every unit a slot sized max(unit, label) + a label band, blocks are shelf-packed
#  * each unit is grounded (lowest mesh vertex -> z 0); labels are measured, never guessed
#  * after applying it MEASURES every item/label box in the scene and reports overlaps (must be 0)
import bpy, math
from mathutils import Vector
DRY = globals().get("DRY", True)
sc = bpy.data.scenes["Scene"]; vl = sc.view_layers[0]
CATS = ["01_Pack_Animals", "02_Custom_Animals", "03_Brainrots", "04_Source_Models", "05_Archive"]
ARCH = {"AG_old", "Rebuilt_1to1", "Rebuild_TungSahur", "HandBuilt_TungSahur", "HandBuilt_Capybara", "Casita_Practice",
        "Stag_Follow", "Eggs_Study", "Collection", "R6_Study"}
SPLIT = {"Brainrot_Traces", "StudioModels", "Rebuilt_1to1", "AG_old"}
SUFFIX = {"StudioModels": " (source)", "Rebuilt_1to1": " (rebuilt)", "AG_old": " (old)"}
GX, GY, IG, GAP = 3.0, 3.0, 2.0, 16.0          # unit gap x/y, gap between items inside a unit, gap between blocks
LAB_SIZE, LAB_BAND = 1.2, 2.6                  # label text size, band reserved above each unit
rep = {}
sc.frame_set(0)
dg = bpy.context.evaluated_depsgraph_get()

def cat_of_coll(n):
    if n in ARCH: return "05_Archive"
    if n == "StudioModels": return "04_Source_Models"
    if n == "Brainrot_Traces": return "03_Brainrots"
    if n.startswith("Custom_") or n.endswith("_Design") or n == "RedPanda": return "02_Custom_Animals"
    return "01_Pack_Animals"
def leaf(o):
    for c in o.users_collection:
        if c.name not in CATS: return c.name
    return "?"
def is_r6(o): return o.name.startswith(("R6_", "R6Arm_"))
def unit_key(o):
    ln = leaf(o)
    if is_r6(o): return ("R6_Study", "R6")
    if ln in SPLIT:
        k = o.name.split("_")[0]
        if k.endswith("1") and len(k) > 3: k = k[:-1]
        return (ln, k)
    return (ln, ln)
def cat_of(o): return "05_Archive" if is_r6(o) else cat_of_coll(leaf(o))
def label_of(key):
    ln, n = key
    if n == "R6": return "R6 Study"
    for a, b in (("_Traced_Study", " (study)"), ("_Trace", ""), ("Custom_", ""), ("_Design", ""), ("_", " ")): n = n.replace(a, b)
    if ln in SPLIT and n.startswith("Animal") and len(n) > 6: n = n[6:]
    n = n[:1].upper() + n[1:]
    return n + SUFFIX.get(ln, "")

obs = [o for o in sc.objects if o.type not in ("CAMERA", "LIGHT") and leaf(o) not in ("00_Labels", "?")]
# ---- items (link groups) and units (link groups + same key)
def mk_uf(names):
    par = {n: n for n in names}
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    def union(a, b):
        if a in par and b in par: par[find(a)] = find(b)
    return par, find, union
def obj_refs(o):
    """objects this one depends on besides its parent: modifier pointers (mirror/array/curve axes...), constraint targets, driver targets.
    they MUST move together (v1 moved a mirror's *_axis empty on its own and stretched the mirrored copy across the scene)"""
    out = set()
    for m in getattr(o, "modifiers", []):
        for p_ in m.bl_rna.properties:
            if p_.type == "POINTER" and p_.identifier != "rna_type":
                v = getattr(m, p_.identifier, None)
                if isinstance(v, bpy.types.Object) and v != o: out.add(v.name)
    for c in o.constraints:
        t = getattr(c, "target", None)
        if isinstance(t, bpy.types.Object): out.add(t.name)
    ad = o.animation_data
    if ad:
        for d in ad.drivers:
            for var in d.driver.variables:
                for t in var.targets:
                    if isinstance(t.id, bpy.types.Object) and t.id != o: out.add(t.id.name)
    return out
ip, ifind, iunion = mk_uf([o.name for o in obs])
for o in obs:
    for r_ in obj_refs(o): iunion(o.name, r_)
for o in obs:
    if o.parent: iunion(o.name, o.parent.name)
    for m in getattr(o, "modifiers", []):
        if m.type == "ARMATURE" and m.object: iunion(o.name, m.object.name)
up, ufind, uunion = mk_uf([o.name for o in obs])
for o in obs:
    for r_ in obj_refs(o): uunion(o.name, r_)
first = {}
for o in obs:
    k = unit_key(o)
    if k in first: uunion(o.name, first[k])
    else: first[k] = o.name
    if o.parent: uunion(o.name, o.parent.name)
    for m in getattr(o, "modifiers", []):
        if m.type == "ARMATURE" and m.object: uunion(o.name, m.object.name)
def obox(o):
    e = o.evaluated_get(dg)
    return [e.matrix_world @ Vector(c) for c in e.bound_box]
def box_of(group):
    P = []
    for o in group:
        if o.type in ("MESH", "CURVE", "FONT", "SURFACE", "META"): P += obox(o)
    if not P:
        for o in group: P += obox(o)
    return (Vector([min(p[i] for p in P) for i in range(3)]), Vector([max(p[i] for p in P) for i in range(3)]))
items_by = {}
for o in obs: items_by.setdefault(ifind(o.name), []).append(o)
units = {}
for root, grp in items_by.items():
    u = ufind(grp[0].name); mn, mx = box_of(grp)
    roots = [o for o in grp if not (o.parent and o.parent in grp)]
    units.setdefault(u, dict(items=[], key=unit_key(grp[0]), cat=cat_of(grp[0])))["items"].append(dict(objs=grp, roots=roots, mn=mn, mx=mx))
STRICT = {"Rebuild_TungSahur", "R6_Study", "HandBuilt_Capybara", "Casita_Practice"}      # assembled from loose parts: any overlap = same figure
def merge_parts(its, strict=False):
    """loose parts of ONE assembled figure (R6 limbs, Tung Sahur body pieces) overlap heavily in plan view -> one item.
    separate copies of an animal only graze each other (ears, tails), so the 30% footprint rule keeps them apart"""
    its = list(its)
    while True:
        hit = None
        for i in range(len(its)):
            for j in range(i + 1, len(its)):
                a, b = its[i], its[j]
                ox = min(a["mx"].x, b["mx"].x) - max(a["mn"].x, b["mn"].x); oy = min(a["mx"].y, b["mx"].y) - max(a["mn"].y, b["mn"].y)
                if ox <= 0 or oy <= 0: continue
                small = min((a["mx"].x - a["mn"].x) * (a["mx"].y - a["mn"].y), (b["mx"].x - b["mn"].x) * (b["mx"].y - b["mn"].y))
                if strict or ox * oy >= 0.3 * max(small, 1e-9): hit = (i, j); break
            if hit: break
        if not hit: return its
        i, j = hit; a, b = its[i], its[j]
        m = dict(objs=a["objs"] + b["objs"], roots=a["roots"] + b["roots"],
                 mn=Vector([min(a["mn"][k], b["mn"][k]) for k in range(3)]), mx=Vector([max(a["mx"][k], b["mx"][k]) for k in range(3)]))
        its = [t for k, t in enumerate(its) if k not in (i, j)] + [m]
for u in units.values():
    u["items"] = merge_parts(u["items"], u["key"][0] in STRICT); u["label"] = label_of(u["key"])
def shelf(sizes, W, gx, gy):
    x = y = rowd = 0.0; pos = []; maxw = 0.0
    for w, d in sizes:
        if x > 0 and x + w > W: x = 0; y -= rowd + gy; rowd = 0
        pos.append((x, y)); x += w + gx; rowd = max(rowd, d); maxw = max(maxw, x - gx)
    return pos, (maxw, -y + rowd)
# ---- inside each unit: slots for its items; ground the unit
for u in units.values():
    its = sorted(u["items"], key=lambda t: (round(t["mn"].x, 1), t["mn"].y))
    sizes = [(t["mx"].x - t["mn"].x, t["mx"].y - t["mn"].y) for t in its]
    if len(its) <= 8:
        D = max(d for _, d in sizes); x = 0.0; pos = []
        for w, d in sizes: pos.append((x, -(D - d) / 2)); x += w + IG
        W, D = x - IG, D
    else:
        area = sum((w + IG) * (d + IG) for w, d in sizes)
        pos, (W, D) = shelf(sizes, max(max(w for w, _ in sizes), math.sqrt(area * 1.6)), IG, IG)
    zmin = min(t["mn"].z for t in its)
    u.update(its=its, pos=pos, W=W, D=D, dz=(-zmin if zmin < -0.02 else 0.0))
# ---- labels (real widths when applying)
lab = bpy.data.collections.get("00_Labels") or bpy.data.collections.new("00_Labels")
if lab.name not in [c.name for c in sc.collection.children]: sc.collection.children.link(lab)
mat = bpy.data.materials.get("LBL_White") or bpy.data.materials.new("LBL_White"); mat.diffuse_color = (0.95, 0.95, 0.95, 1)
def mk_text(body, size, tag):
    cu = bpy.data.curves.new("LBL_" + body[:50], "FONT"); cu.body = body; cu.size = size; cu.materials.append(mat)
    o = bpy.data.objects.new("LBL_" + body[:50], cu); lab.objects.link(o); o.hide_select = True; return o
if not DRY:
    for o in list(lab.objects):
        cu = o.data; bpy.data.objects.remove(o, do_unlink=True)
        if cu and cu.users == 0: bpy.data.curves.remove(cu)
    for u in units.values(): u["lobj"] = mk_text(u["label"], LAB_SIZE, "u")
    bpy.context.view_layer.update()
    for u in units.values(): u["LW"] = u["lobj"].dimensions.x
else:
    for u in units.values(): u["LW"] = 0.66 * LAB_SIZE * len(u["label"])
# ---- blocks
blocks = {}
for cat in CATS:
    us = sorted([u for u in units.values() if u["cat"] == cat], key=lambda u: u["label"].lower())
    if not us: continue
    sizes = [(max(u["W"], u["LW"]), u["D"] + LAB_BAND) for u in us]
    area = sum((w + GX) * (d + GY) for w, d in sizes)
    pos, (bw, bd) = shelf(sizes, max(max(w for w, _ in sizes), math.sqrt(area * 1.3)), GX, GY)
    blocks[cat] = dict(us=us, pos=pos, W=bw, D=bd)
order = [["01_Pack_Animals", "02_Custom_Animals", "03_Brainrots"], ["04_Source_Models", "05_Archive"]]
origins = {}; y0 = 0.0
for row in order:
    x0 = 0.0; depth = 0
    for cat in row:
        if cat not in blocks: continue
        origins[cat] = (x0, y0); x0 += blocks[cat]["W"] + GAP; depth = max(depth, blocks[cat]["D"])
    y0 -= depth + GAP + 8
rep["blocks"] = {c: dict(units=len(b["us"]), size=(round(b["W"]), round(b["D"])), origin=tuple(round(v) for v in origins[c])) for c, b in blocks.items()}
rep["extent"] = (round(max(origins[c][0] + blocks[c]["W"] for c in blocks)), round(-min(origins[c][1] - blocks[c]["D"] for c in blocks)))
rep["n_units"] = len(units); rep["n_items"] = sum(len(u["items"]) for u in units.values())
rep["grounded"] = sorted([(u["label"], round(u["dz"], 1)) for u in units.values() if u["dz"]], key=lambda t: -t[1])[:6]
rep["n_grounded"] = sum(1 for u in units.values() if u["dz"])
if not DRY:
    for cat, b in blocks.items():
        ox, oy = origins[cat]
        t = mk_text(cat[3:].replace("_", " ").upper(), 4.5, "b"); t.location = (ox, oy + 3.0, 0)
        for u, (sx, sy) in zip(b["us"], b["pos"]):
            top = oy + sy
            u["lobj"].location = (ox + sx, top - 2.0, 0)
            for t_, (px, py) in zip(u["its"], u["pos"]):
                d = Vector((ox + sx + px - t_["mn"].x, top - LAB_BAND + py - t_["mx"].y, u["dz"]))
                for o in t_["roots"]: o.matrix_world.translation += d
    bpy.context.view_layer.update()
    # ---- verification: measure every item and label box in the live scene
    dg2 = bpy.context.evaluated_depsgraph_get()
    boxes = []
    for t_ in [t for u in units.values() for t in u["its"]]:
        P = []
        for o in t_["objs"]:
            if o.type in ("MESH", "CURVE", "FONT", "SURFACE", "META"):
                e = o.evaluated_get(dg2); P += [e.matrix_world @ Vector(c) for c in e.bound_box]
        if not P: continue
        boxes.append((t_["objs"][0].name, min(p.x for p in P), max(p.x for p in P), min(p.y for p in P), max(p.y for p in P), min(p.z for p in P)))
    for o in lab.objects:
        w, d = o.dimensions.x, o.dimensions.y
        boxes.append(("LBL:" + o.data.body, o.location.x, o.location.x + w, o.location.y - 0.35 * d, o.location.y + d, 0.0))
    boxes.sort(key=lambda b: b[1]); bad = []
    for i, a in enumerate(boxes):
        for b in boxes[i + 1:]:
            if b[1] >= a[2] - 0.01: break
            if a[3] < b[4] - 0.01 and b[3] < a[4] - 0.01: bad.append((a[0], b[0]))
    rep["overlaps"] = len(bad); rep["overlap_examples"] = bad[:12]
    rep["below_floor"] = [(b[0], round(b[5], 2)) for b in boxes if b[5] < -0.05 and not b[0].startswith("LBL")][:10]
    rep["n_boxes"] = len(boxes)
result = rep
