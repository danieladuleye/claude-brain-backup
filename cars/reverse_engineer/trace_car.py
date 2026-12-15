# Section tracer (study only): rebuild a reference car body as a clean quad ring mesh by ray casting
# inward from outside at N stations x K angles, colour zones from the hit face's material. Wheels re-made as our own cylinders.
import bpy, bmesh, sys, os, math, json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
a = sys.argv[sys.argv.index("--") + 1:]; src, out = a[0], a[1]; NS = int(a[2]) if len(a) > 2 else 48; K = int(a[3]) if len(a) > 3 else 28
os.makedirs(out, exist_ok=True); name = os.path.splitext(os.path.basename(src))[0]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.obj_import(filepath=src, use_split_groups=True)
use = {}
for m in bpy.data.materials:
    if m.use_nodes:
        for n in m.node_tree.nodes:
            if n.type == "TEX_IMAGE" and n.image: use[n.image.name] = use.get(n.image.name, 0) + 1
for m in bpy.data.materials:
    if not m.use_nodes: continue
    for n in list(m.node_tree.nodes):
        if n.type == "TEX_IMAGE" and n.image and use[n.image.name] > 2:
            for l in list(n.outputs[0].links): m.node_tree.links.remove(l)
            bs = m.node_tree.nodes.get("Principled BSDF")
            if bs: bs.inputs["Base Color"].default_value = (*m.diffuse_color[:3], 1)
import re
MTLD = {}; _cur = None
for _l in open(os.path.join(os.path.dirname(os.path.dirname(src)), "cars reverse engineer.mtl"), encoding="utf-8", errors="replace"):
    if _l.startswith("newmtl"): _cur = _l.split()[1]
    elif _l.startswith("d ") and _cur: MTLD[_cur] = float(_l.split()[1])
def zone_of(oname, col):
    n = oname.lower()
    if isinstance(col, str): return ("glass", (.02, .025, .035))
    if any(k in n for k in ("glass", "window", "windshield", "windscreen")): return ("glass", (.02, .025, .035))
    if any(k in n for k in ("light", "lamp", "led", "reflect")):
        return ("light_red", (.6, .02, .02)) if col[0] > .3 and col[1] < .2 else ("light", (.85, .85, .8))
    if "chrome" in n: return ("chrome", (.7, .7, .72))
    col = tuple(col)
    return ("c_%d_%d_%d" % tuple(round(x * 24) for x in col), col)
obs = [o for o in bpy.context.scene.objects if o.type == "MESH"]
# orientation: length axis
mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
for o in obs:
    for c in o.bound_box: w = o.matrix_world @ Vector(c); mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
LA = 0 if (mx.x - mn.x) > (mx.y - mn.y) else 1; WA = 1 - LA
def isw(o):
    d = o.dimensions; dia = max(d[LA], d.z)
    lo = min((o.matrix_world @ Vector(c)).z for c in o.bound_box)
    return abs(d[LA] - d.z) < .12 * dia and dia > 1.6 and d[WA] < .7 * dia and lo < mn.z + .4
wheels = [o for o in obs if isw(o)]; body = [o for o in obs if o not in wheels]
# one BVH over body polys, remembering material colour per poly
verts = []; polys = []; pcol = []
for o in body:
    me = o.data; M = o.matrix_world; base = len(verts)
    verts += [M @ v.co for v in me.vertices]
    def mcol(m):
        if not m: return (.5, .5, .5)
        b = m.node_tree.nodes.get("Principled BSDF") if m.use_nodes else None
        if MTLD.get(m.name.split(".")[0], 1) < .95: return "GLASS"
        return m.diffuse_color[:3]
    mats = [mcol(m) for m in me.materials] or [(.5, .5, .5)]
    for p in me.polygons:
        polys.append([base + i for i in p.vertices]); pcol.append(zone_of(o.name, mats[min(p.material_index, len(mats) - 1)]))
bvh = BVHTree.FromPolygons(verts, polys)
Bmn = Vector((min(v[i] for v in verts) for i in range(3))); Bmx = Vector((max(v[i] for v in verts) for i in range(3)))
cw = (Bmn[WA] + Bmx[WA]) / 2
H = Bmx.z - Bmn.z; L = Bmx[LA] - Bmn[LA]; R = max(H, Bmx[WA] - Bmn[WA]) * 2
zc = Bmn.z + H * .45
def P(l, w, z):
    v = Vector((0, 0, z)); v[LA] = l; v[WA] = w; return v
eps = L * .004
stations = [Bmn[LA] + eps + (L - 2 * eps) * (0.5 - 0.5 * math.cos(math.pi * i / (NS - 1))) for i in range(NS)]  # denser at ends
rings = []; cols = []
for l in stations:
    ring = []; rc = []
    for k in range(K):
        th = math.pi * k / (K - 1)            # 0 = top, pi = bottom, sweep on +W side
        dirn = P(0, math.sin(th), math.cos(th)); org = P(l, cw, zc) + dirn * R
        hit = bvh.ray_cast(org, -dirn, R * 1.2)
        if hit[0] is None: ring.append(None); rc.append(None); continue
        ring.append(hit[0]); rc.append(pcol[hit[2]])
    rings.append(ring); cols.append(rc)
# median filter radius over (station, angle) neighbours to kill grille/vent spikes
import statistics
def ax(l, k):
    th = math.pi * k / (K - 1); return P(l, cw, zc), P(0, math.sin(th), math.cos(th))
rad = [[((r[k] - ax(stations[i], k)[0]).length if r[k] is not None else None) for k in range(K)] for i, r in enumerate(rings)]
for i in range(len(rings)):
    for k in range(K):
        nb = [rad[j][q] for j in range(max(0, i - 1), min(len(rings), i + 2)) for q in range(max(0, k - 1), min(K, k + 2)) if rad[j][q] is not None]
        if rad[i][k] is None or len(nb) < 4: continue
        md = statistics.median(nb)
        if abs(rad[i][k] - md) > H * .06:
            o, dv = ax(stations[i], k); rings[i][k] = o + dv * md
for i in range(len(rings)):
    fr = (stations[i] - Bmn[LA]) / L
    if fr > .09 and fr < .91: continue
    for k in range(K):
        nb = [rad[j][k] for j in range(max(0, i - 3), min(len(rings), i + 4)) if rad[j][k] is not None]
        if rad[i][k] is None or not nb: continue
        # only close inward dents (recesses), never push past the local surface envelope much
        m = max(nb)
        if m - rad[i][k] > H * .015 and m - rad[i][k] < H * .12:
            o, dv = ax(stations[i], k); rings[i][k] = o + dv * m; rad[i][k] = m
# fill misses: nearest valid in the same ring, else collapse toward centre line
for r in rings:
    for k in range(K):
        if r[k] is None:
            near = [r[j] for j in sorted(range(K), key=lambda j: abs(j - k)) if r[j] is not None]
            r[k] = near[0].copy() if near else None
rings = [r for r in rings if all(v is not None for v in r)]
cols = cols[:len(rings)]
# build half mesh (W >= centre), mirror
me = bpy.data.meshes.new(name + "_trace"); bm = bmesh.new()
G = [[bm.verts.new(P(v[LA], max(v[WA], cw), v.z) - P(0, cw, 0)) for v in r] for r in rings]
for v in G[0] + G[-1]: pass
zkeys = {}; pal = {}
def hit_at(l, kf):
    th = math.pi * kf / (K - 1); dv = P(0, math.sin(th), math.cos(th)); org = P(l, cw, zc) + dv * R
    return bvh.ray_cast(org, -dv, R * 1.2)
def key_at(l, kf):
    h = hit_at(l, kf); return pcol[h[2]][0] if h[0] is not None else None
moved = set()
for i in (range(len(G)) if 'snap' in a else []):
    l = stations[i]; ks = [key_at(l, k) for k in range(K)]
    for k in range(K - 1):
        if ks[k] == ks[k + 1] or ks[k] is None or ks[k + 1] is None: continue
        a0, a1 = float(k), float(k + 1)
        for _ in range(7):
            mid = (a0 + a1) / 2
            if key_at(l, mid) == ks[k]: a0 = mid
            else: a1 = mid
        kb = (a0 + a1) / 2; tgt = k if kb - k < .5 else k + 1
        if (i, tgt) in moved or tgt in (0, K - 1): continue
        h = hit_at(l, kb)
        if h[0] is not None:
            G[i][tgt].co = P(h[0][LA], max(h[0][WA], cw), h[0].z) - P(0, cw, 0); moved.add((i, tgt))
def zone_face(i, k):
    a = G[i][k].co + P(0, cw, 0); b = G[i + 1][k + 1].co + P(0, cw, 0)
    # angle of face centre from the ring centre
    c = (a + b) / 2; l = c[LA]; v = c - P(l, cw, zc)
    th = math.atan2(v[WA], v.z); kf = th / math.pi * (K - 1)
    h = hit_at(l, max(0, min(K - 1, kf)))
    return pcol[h[2]] if h[0] is not None else ("c_g", (.5, .5, .5))
def zone_at(l, kf):
    th = math.pi * kf / (K - 1); dv = P(0, math.sin(th), math.cos(th)); org = P(l, cw, zc) + dv * R
    h = bvh.ray_cast(org, -dv, R * 1.2)
    return pcol[h[2]] if h[0] is not None else ("c_g", (.5, .5, .5))
for i in range(len(G) - 1):
    for k in range(K - 1):
        try: f = bm.faces.new((G[i][k], G[i + 1][k], G[i + 1][k + 1], G[i][k + 1]))
        except ValueError: continue
        key, col = zone_face(i, k)
        if key not in pal: pal[key] = (len(pal), col)
        f.material_index = pal[key][0]
# end caps: fan the first and last ring to their centre line
for ring in (G[0], G[-1]):
    for k in range(K - 1):
        c0 = bm.verts.new(P(ring[k].co[LA], 0, ring[k].co.z)); c1 = bm.verts.new(P(ring[k + 1].co[LA], 0, ring[k + 1].co.z))
        try: bm.faces.new((ring[k], ring[k + 1], c1, c0))
        except ValueError: pass
for v in bm.verts:
    if abs(v.co[WA]) < 1e-3: v.co[WA] = 0
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-3)
bm.to_mesh(me); bm.free()
ob = bpy.data.objects.new(name + "_trace", me); bpy.context.scene.collection.objects.link(ob)
for key, (ix, col) in sorted(pal.items(), key=lambda kv: kv[1][0]):
    m = bpy.data.materials.new("Z_" + key); m.diffuse_color = (*col, 1); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Roughness"].default_value = .05 if key == "glass" else .25
    try: b.inputs["Coat Weight"].default_value = .6 if key != "glass" else 0
    except KeyError: pass
    if key == "chrome": b.inputs["Metallic"].default_value = 1
    me.materials.append(m)
tree = BVHTree.FromPolygons(verts, polys)
mm = ob.modifiers.new("M", "MIRROR"); mm.use_axis[0] = WA == 0; mm.use_axis[1] = WA == 1; mm.use_clip = True; mm.use_mirror_merge = True
ob.location[WA] = cw
for p in me.polygons: p.use_smooth = True
# our own wheels at the detected spots
for w in wheels:
    d = w.dimensions; dia = max(d[LA], d.z); c = sum((w.matrix_world @ Vector(cc) for cc in w.bound_box), Vector()) / 8
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=dia / 2, depth=d[WA] * .9, location=c, rotation=(math.pi / 2, 0, 0) if WA == 1 else (0, math.pi / 2, 0))
    t = bpy.context.object; t.name = "OurWheel"; tm = bpy.data.materials.get("tyre") or bpy.data.materials.new("tyre"); tm.use_nodes = True; tm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.03, .03, .03, 1); t.data.materials.append(tm)
    bpy.ops.object.shade_smooth()
# score: mean & 95th percentile distance from our evaluated surface verts to theirs, as % of length
dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg).to_mesh()
ourtree = BVHTree.FromObject(ob, dg)
skin = [h[0] for r in rings for h in [(v,) for v in r]]
ds = sorted(tree.find_nearest(ob.matrix_world @ v.co)[3] for v in ev.vertices)
score = {"name": name, "rings": len(rings), "K": K, "tris": sum(len(p.vertices) - 2 for p in ev.polygons), "zones": len(pal),
         "mean_err_pctL": round(100 * sum(ds) / len(ds) / L, 3), "p95_err_pctL": round(100 * ds[int(len(ds) * .95)] / L, 3)}
ob.evaluated_get(dg).to_mesh_clear()
print("SCORE", json.dumps(score))
# render ours (left) vs theirs (right): theirs moved aside
off = (Bmx[WA] - Bmn[WA]) * 1.4
for o in obs: o.location[WA] += off
sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = 1400; sc.render.resolution_y = 560; sc.view_settings.view_transform = "AgX"
wd = bpy.data.worlds.new("W"); sc.world = wd; wd.use_nodes = True; wd.node_tree.nodes["Background"].inputs[0].default_value = (.8, .82, .85, 1)
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), 0, math.radians(30))); bpy.context.object.data.energy = 3
cam = bpy.data.cameras.new("C"); co = bpy.data.objects.new("C", cam); sc.collection.objects.link(co); sc.camera = co; cam.lens = 40
ctr = (Bmn + Bmx) / 2; ctr[WA] += off / 2
for kname, dv in {"q": P(-1, 1.0, .5), "side": P(0, 1, .03), "front": P(-1, .0, .1)}.items():
    if kname == "side": dv = P(.0, -1, .03); 
    dv = dv.normalized(); co.location = ctr + dv * L * 1.35; co.rotation_euler = (ctr - co.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(out, f"{name}_trace_{kname}.png"); bpy.ops.render.render(write_still=True)
for o in obs: o.location[WA] -= off
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, f"{name}_trace.blend"))
