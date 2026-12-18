# Tiger v2 - built ON the pack lion's construction (our LN_Traced trace): same chamfered head, C-hoop ears, framed eyes,
# split muzzle + nose cap + mouth block, chest/neck piece, chamfered body, haunch+shank hind legs, tapered front legs, slab paws.
# Own design on top (real geometry): no mane, body +0.5 longer with a lower belly, head x1.1 wider, wider muzzle + nose,
# white chin block (jaw bone, opens for the roar), chamfered white cheek ruffs, ear fill plates, thick ringed tail that
# droops and curls up, bigger paws. Colour = knife cuts: wedge stripes, white belly/chest/cheeks/brows/inner legs.
# Pack frame: local Y up, -Z forward, +X = right. Ground Y = G.
import bpy, bmesh, math
from mathutils import Vector
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())

G = -3.1
ORANGE = "#de7a2c"; DARK = "#2a201b"; WHITE = "#f3ece0"; CREAM = "#eee0c9"; PINK = "#d98a86"; AMBER = "#e8b03a"
PUPIL = "#17120f"; MOUTH = "#3b2419"
HW = 1.1            # head widen
REAR = 0.5          # body stretch (rear parts move back)
FSH = 0.2           # front legs pushed out (they clipped into the chest)
RGN = dict(head=1, body=2, chest=2, fleg=3, bleg=4)   # face layer "rgn": which brush-stripe set paints this face

# ---------------------------------------------------------------- tail path (y, z) and sections
TP = [(0.15, 2.55), (0.4, 3.1), (0.2, 3.55), (-0.35, 3.95), (-0.95, 4.35), (-1.35, 4.85), (-1.4, 5.35), (-1.1, 5.75), (-0.7, 5.92)]
_seg = [math.dist(TP[i], TP[i + 1]) for i in range(len(TP) - 1)]; _L = sum(_seg)


def path_at(s):
    d = max(0.0, min(1.0, s)) * _L
    for i, l in enumerate(_seg):
        if d <= l or i == len(_seg) - 1:
            u = min(1.0, d / l); a, b = TP[i], TP[i + 1]
            p = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
            # smooth tangent: blend neighbouring segment directions near the joints
            t = Vector((b[0] - a[0], b[1] - a[1])).normalized()
            if u > 0.7 and i + 1 < len(_seg):
                t2 = Vector((TP[i + 2][0] - b[0], TP[i + 2][1] - b[1])).normalized(); t = t.lerp(t2, (u - 0.7) / 0.6).normalized()
            if u < 0.3 and i > 0:
                t0 = Vector((a[0] - TP[i - 1][0], a[1] - TP[i - 1][1])).normalized(); t = t.lerp(t0, (0.3 - u) / 0.6).normalized()
            return p, t
        d -= l


def tail_r(s):
    return 0.27 - 0.07 * s


RINGS = [(0.30, 0.35), (0.45, 0.51), (0.60, 0.66), (0.73, 0.79), (0.85, 0.89), (0.93, 1.01)]
SPLIT = (0.38, 0.69)
TZ = [path_at(s)[0][1] for s in SPLIT]


def tail_col(s):
    return DARK if any(a <= s < b for a, b in RINGS) else ORANGE


def section(s, r):
    (py, pz), t = path_at(s); n = Vector((t.y, -t.x))      # perpendicular in the yz plane, "up" side
    k = 0.3
    q = [(r, r * (1 - k)), (r * (1 - k), r), (-r * (1 - k), r), (-r, r * (1 - k)), (-r, -r * (1 - k)), (-r * (1 - k), -r), (r * (1 - k), -r), (r, -r * (1 - k))]
    return [(x, py + v * n.x, pz + v * n.y) for v, x in q]


def loft(p, ss):
    """one closed tube island through sections at ss (each segment coloured by its midpoint)"""
    rings = []
    for i, s in enumerate(ss):
        r = tail_r(s) * (0.55 if i == len(ss) - 1 and s >= 0.999 else 1.0) * (0.94 if i == 0 and s > 0 else 1.0)   # tucked start: no coplanar overlap
        rings.append([p.bm.verts.new(c) for c in section(s, r)])
    faces = []
    for i in range(len(rings) - 1):
        col = tail_col((ss[i] + ss[i + 1]) / 2); A, B = rings[i], rings[i + 1]
        for j in range(8):
            f = p.bm.faces.new((A[j], A[(j + 1) % 8], B[(j + 1) % 8], B[j])); faces.append(f); p.cols.append((f, hexcol(col)))
    for rr, s in ((rings[0], ss[0]), (rings[-1], ss[-1])):
        f = p.bm.faces.new(rr); faces.append(f); p.cols.append((f, hexcol(tail_col(min(s, 0.999)))))
    bmesh.ops.recalc_face_normals(p.bm, faces=faces)
    return faces


# ---------------------------------------------------------------- copy the lion's islands
def lion_islands():
    # group islands by edges + PROXIMITY (0.003) but never merge vertices: welding fused touching surfaces of the trace
    # into non-manifold / flipped edges (QA). topology is copied exactly as the lion has it.
    from mathutils.kdtree import KDTree
    src = bpy.data.objects["LN_Traced"].data
    sbm = bmesh.new(); sbm.from_mesh(src); sbm.verts.ensure_lookup_table()
    par = list(range(len(sbm.verts)))
    def fnd(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for e in sbm.edges: par[fnd(e.verts[0].index)] = fnd(e.verts[1].index)
    kd = KDTree(len(sbm.verts))
    for v in sbm.verts: kd.insert(v.co, v.index)
    kd.balance()
    for v in sbm.verts:
        for _, j, _ in kd.find_range(v.co, 0.003): par[fnd(v.index)] = fnd(j)
    groups = {}
    for f in sbm.faces: groups.setdefault(fnd(f.verts[0].index), []).append(f)
    out = []
    for comp in groups.values():
        vs = list({v for g in comp for v in g.verts})
        mn = Vector([min(v.co[i] for v in vs) for i in range(3)]); mx = Vector([max(v.co[i] for v in vs) for i in range(3)])
        out.append(dict(verts=vs, faces=comp, mn=mn, mx=mx, c=(mn + mx) / 2))
    return sbm, out


def role(I):
    mn, mx, c = I["mn"], I["mx"], I["c"]; n = len({tuple(round(x, 3) for x in v.co) for v in I["verts"]})
    xs, ys = mx.x - mn.x, mx.y - mn.y
    if xs > 3.0 or (ys > 3.0 and abs(c.x) < 0.1 and c.z < 0): return "mane"
    if abs(c.x) < 0.3 and c.z > 2.0: return "tail"
    if mx.y < -2.6: return "fpaw" if c.z < 0 else "bpaw"
    if abs(c.x) > 0.45 and mn.y < -1.2: return "fleg" if c.z < 0 else "bleg"      # shank AND upper leg / haunch
    if mn.y > 1.7 and abs(c.x) > 0.5: return "ear"
    if n == 8 and mn.z < -5.0: return "nose"
    if n == 8 and mn.z < -3.8: return "eye" if ys > 0.7 else "pupil"
    if n == 20 and c.z < -3.8: return "muzzle"
    if n == 16 and c.z < -3.8: return "mouth"
    if c.z < -2.5 and mn.y > -0.1: return "head"
    if mn.y < -1.7 and c.z < 0 and abs(mx.x) > 1.2: return "chest"
    return "body"


def xf(r, co, cen):
    x, y, z = co
    if r in ("head", "ear", "eye", "pupil"): x *= HW
    elif r in ("muzzle", "mouth"): x *= HW * 1.04
    elif r == "nose": x *= 1.35
    elif r in ("bleg", "bpaw"): z += REAR
    if r in ("fleg", "fpaw"): x += FSH if cen.x > 0 else -FSH
    elif r == "body" and z > 0:
        z += REAR
        if y < -1.0: y = -1.32          # lower, heavier belly at the rear
        elif y > 0.4: y = 0.6           # level back
    if r in ("fpaw", "bpaw"):            # bigger paws (ground stays)
        cx = cen.x + ((FSH if cen.x > 0 else -FSH) if r == "fpaw" else 0); x = cx + (x - cx) * 1.08; z = (cen.z + (REAR if r == "bpaw" else 0)) + (z - cen.z - (REAR if r == "bpaw" else 0)) * 1.1
    return (x, y, z)


# ---------------------------------------------------------------- paint functions (by face centre, after knife cuts)
def stripe_hit(c, stripes, yt, yb):
    """wedge stripes: full width 2w on the back, narrowing to a point at the belly line yb (pack-style tapered stripe)"""
    if c.y <= yb: return False
    u = min(1.0, (c.y - yb) / (yt - yb))
    for zc, w, s in stripes:
        zl = zc + s + u * (-w - s); zr = zc + s + u * (w - s)
        if zl < c.z < zr: return True
    return False


BODY_STRIPES = [(-1.6, 0.13, 0.1), (-0.95, 0.12, -0.12), (-0.3, 0.13, 0.12), (0.35, 0.12, -0.1), (1.0, 0.13, 0.12), (1.65, 0.12, -0.12), (2.3, 0.11, 0.1)]
YB = -1.05


def stripe_cuts(stripes, yt, yb):
    cuts = []
    for zc, w, s in stripes:
        for e in (-w, w):            # line from (yb, zc+s) to (yt, zc+e): normal (0, -(dz), dy)
            dy, dz = yt - yb, e - s
            cuts.append(((0, yb, zc + s), (0, -dz, dy)))
    return cuts


def body_col(c):
    return WHITE if c.y < YB else ORANGE


def chest_col(c):
    return WHITE if c.y < -1.35 else ORANGE             # only the underside; the chest front stays orange (a white front read as an apron)


def head_col(c):
    ax = abs(c.x)
    if c.z < -3.9:                                       # face
        if c.y < 0.95: return WHITE
        if 1.98 < c.y < 2.2 and 0.33 < ax < 1.16: return WHITE       # white brows
        return ORANGE
    if c.y < 0.95 and c.z < -2.7: return WHITE           # cheeks
    if c.y < 0.25: return WHITE                          # underside
    return ORANGE


HEAD_CUTS = ([((0, y, 0), (0, 1, 0)) for y in (0.95, 1.98, 2.2, 0.25)] +
             [((x, 0, 0), (1, 0, 0)) for x in (-1.16, -0.33, 0.33, 1.16)] + [((0, 0, -2.7), (0, 0, 1))])


def fleg_col(c):
    ax = abs(c.x)
    return WHITE if ax < 0.8 + FSH else ORANGE


def bleg_col(c):
    ax = abs(c.x)
    return WHITE if ax < 0.6 else ORANGE


# ---------------------------------------------------------------- build
def build(coll, matrix, name):
    p = Pet(); rl = p.bm.faces.layers.int.new("rgn")
    sbm, isl = lion_islands()
    groups = {}
    for I in isl:
        r = role(I)
        if r in ("mane", "tail"): continue
        vmap = {v: p.bm.verts.new(xf(r, v.co, I["c"])) for v in I["verts"]}
        if r == "bleg":     # the shank sub-piece: tuck 3% inside the haunch (the lion's haunch + shank back faces are coplanar -> z-fight)
            left = set(I["verts"])
            while left:
                st = [left.pop()]; sub = [st[0]]
                while st:
                    v = st.pop()
                    for e in v.link_edges:
                        o = e.other_vert(v)
                        if o in left: left.discard(o); st.append(o); sub.append(o)
                if min(v.co.y for v in sub) < -2.5 and max(v.co.y for v in sub) < -0.5:
                    qs = [vmap[v] for v in sub]; ctr = sum((q.co for q in qs), Vector()) / len(qs)
                    for q in qs: q.co.x = ctr.x + (q.co.x - ctr.x) * 0.97; q.co.z = ctr.z + (q.co.z - ctr.z) * 0.97
        fs = [p.bm.faces.new([vmap[v] for v in f.verts]) for f in I["faces"]]
        col = dict(fpaw=CREAM, bpaw=CREAM, ear=DARK, nose=PINK, eye=AMBER, pupil=PUPIL, muzzle=WHITE, mouth=MOUTH).get(r, ORANGE)
        p._tag(fs, col); groups.setdefault(r, []).append((fs, I))
        for f in fs: f[rl] = RGN.get(r, 0)
    # ear fill plates (white inside the C hoop): hull of the hoop's inner opening
    for fs, I in groups["ear"]:
        inner = [xf("ear", v.co, I["c"]) for v in I["verts"] if abs(v.co.z + 3.37) < 0.02]
        cx = sum(q[0] for q in inner) / len(inner); cy = sum(q[1] for q in inner) / len(inner)
        pts = [(cx + (x - cx) * 0.97, cy + (y - cy) * 0.97, z) for x, y, _ in inner for z in (-3.42, -3.17)]
        p.hull(pts, WHITE)
    sbm.free()
    # chin block = jaw (white), sits under the muzzle; the dark mouth block shows when it drops
    p.box((-0.62, 0.62), (-0.36, 0.06), (-4.45, -3.72), WHITE)
    # cheek ruffs: chamfered tufts fanning out + down from the cheeks, set back from the face (pack mane-block grammar)
    for s in (1, -1):
        for prof, z0, z1 in (([(1.38, 0.98), (1.72, 0.62), (1.8, 0.22), (1.56, 0.0), (1.38, 0.1)], -3.5, -2.6),
                             ([(1.34, 0.38), (1.62, 0.08), (1.56, -0.22), (1.32, -0.14)], -3.2, -2.4)):
            p.hull([(s * x, y, z) for x, y in prof for z in (z0, z1)], WHITE)
            for f in p.last: f[rl] = 5
    # tail: three tube islands (one per bone), slightly overlapping so no caps sit face to face
    corners = [sum(_seg[:i]) / _L for i in range(1, len(_seg))]          # sections at every bend of the path
    stops = sorted({0.0, 1.0, *SPLIT, *[a for a, b in RINGS], *[min(1.0, b) for a, b in RINGS], 0.97, *corners})
    stops = [s for i, s in enumerate(stops) if i == 0 or s - stops[i - 1] > 0.012]
    bounds = [(0.0, SPLIT[0]), (SPLIT[0] - 0.02, SPLIT[1]), (SPLIT[1] - 0.02, 1.0)]
    prev = 0.0
    for a, b in bounds:
        # sections only past the previous piece's end: a shared section (e.g. a path bend inside the overlap) welds pieces together
        mid = [s for s in stops if max(a, prev) < s < b and all(abs(s - x) > 1e-6 for x in SPLIT)]; prev = b
        p.last_tail = loft(p, [a] + mid + [b])
    # knife cuts + paint
    # knife cuts = only the WHITE areas now; the stripes are painted brush strokes (paint_stripes), never geometry
    for fs, I in groups["head"]: p.knife(fs, HEAD_CUTS, head_col)
    for fs, I in groups.get("body", []): p.knife(fs, [((0, YB, 0), (0, 1, 0))], body_col)
    for fs, I in groups.get("chest", []): p.knife(fs, [((0, -1.35, 0), (0, 1, 0))], chest_col)
    for fs, I in groups["fleg"]: p.knife(fs, [((s * (0.8 + FSH), 0, 0), (1, 0, 0)) for s in (1, -1)], fleg_col)
    for fs, I in groups["bleg"]: p.knife(fs, [((s * 0.6, 0, 0), (1, 0, 0)) for s in (1, -1)], bleg_col)
    bmesh.ops.dissolve_degenerate(p.bm, edges=p.bm.edges[:], dist=1e-4)
    return p.build(name, coll, matrix)


def clean(ob):
    """after add_joint: its zone cuts can land on existing vertex rows -> zero-length edges / sliver faces. dissolve them."""
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges[:], dist=1e-4)
    bm.to_mesh(ob.data); bm.free(); ob.data.update()


def pack_tone(ob):
    at = ob.data.attributes["partcol"]
    for poly in ob.data.polygons:
        n = poly.normal
        k = 1.0 + 0.07 * max(0.0, n.y) - 0.10 * max(0.0, -n.y) + 0.03 * max(0.0, -n.z) - 0.04 * abs(n.x)
        c = at.data[poly.index].color
        at.data[poly.index].color = (c[0] * k, c[1] * k, c[2] * k, 1.0)


def paint(ob, name, size=2048):
    """own UV + bake (emission only, 8 samples - fast), flat pack tones + rim, then PAINTED brush-stroke stripes.
    stripes follow a real tiger photo (Commons 'Walking tiger female', 'Dierenpark Emmen portrait of a tiger'):
    thick at the spine, tapering to points down the sides, wavy, uneven spacing, forks and short doubles,
    long curved strokes on the thigh, broken marks on the forehead/crown, black streaks on the white cheeks."""
    import numpy as np
    pack_tone(ob)
    me = ob.data
    for nm, dom in (("tpos", "POINT"), ("tnrm", "FACE"), ("rgnc", "FACE")): me.attributes.new(nm, "FLOAT_COLOR", dom)
    # fetch AFTER creating: adding an attribute invalidates earlier attribute references
    tp, tn, rc, rg = (me.attributes[n_] for n_ in ("tpos", "tnrm", "rgnc", "rgn"))
    for v in me.vertices: tp.data[v.index].color = ((v.co.x + 8) / 16, (v.co.y + 8) / 16, (v.co.z + 8) / 16, 1)
    for poly in me.polygons:
        n = poly.normal; tn.data[poly.index].color = (n.x * .5 + .5, n.y * .5 + .5, n.z * .5 + .5, 1)
        r = rg.data[poly.index].value / 8.0; rc.data[poly.index].color = (r, r, r, 1)
    sc = bpy.context.scene
    for o in bpy.context.selected_objects: o.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.01)
    try:
        bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.pack_islands(rotate=True, margin=0.004)
    except Exception:
        pass
    bpy.ops.object.mode_set(mode="OBJECT")
    saved = {o.name: o.hide_render for o in bpy.data.objects}
    for o in bpy.data.objects:
        if o.type == "MESH": o.hide_render = o is not ob
    eng = sc.render.engine; sc.render.engine = "CYCLES"; old_s = sc.cycles.samples; sc.cycles.samples = 8
    b = sc.render.bake; b.margin = 8
    buf = np.empty(size * size * 4, np.float32)

    def bake(attr):
        m = bpy.data.materials.get("TG_Bake") or bpy.data.materials.new("TG_Bake"); m.use_nodes = True
        nt = m.node_tree; nt.nodes.clear(); out = nt.nodes.new("ShaderNodeOutputMaterial")
        at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = attr
        e = nt.nodes.new("ShaderNodeEmission"); nt.links.new(at.outputs["Color"], e.inputs[0]); nt.links.new(e.outputs[0], out.inputs[0])
        im = bpy.data.images.new("_tg_" + attr, size, size, float_buffer=True)
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = im; nt.nodes.active = t
        ob.data.materials.clear(); ob.data.materials.append(m)
        bpy.ops.object.bake(type="EMIT")
        im.pixels.foreach_get(buf); a = buf.reshape(size, size, 4).copy(); bpy.data.images.remove(im); return a
    try:
        base = bake("partcol")[..., :3]; hl = bake("hloc")[..., 0]
        P = bake("tpos")[..., :3] * 16 - 8; N = bake("tnrm")[..., :3] * 2 - 1
        R = np.rint(bake("rgnc")[..., 0] * 8).astype(int)
    finally:
        sc.render.engine = eng; sc.cycles.samples = old_s
        for n_, h in saved.items():
            if n_ in bpy.data.objects: bpy.data.objects[n_].hide_render = h
    to_srgb = lambda a: np.where(a <= 0.0031308, a * 12.92, 1.055 * np.power(np.clip(a, 0, None), 1 / 2.4) - 0.055)
    base = to_srgb(base)
    rgb = base * (0.93 + 0.12 * np.clip(hl, 0, 1))[..., None]
    # texel size in world units (for anti-aliasing + rim width)
    dP = np.linalg.norm(P[:, 1:] - P[:, :-1], axis=-1); ok = (R[:, 1:] == R[:, :-1]) & (dP > 0) & (dP < 0.2)
    texel = float(np.median(dP[ok])) if ok.any() else 0.01
    ink = paint_stripes(P, N, R, base, texel)
    k = (1.0 + 0.07 * np.clip(N[..., 1], 0, None) - 0.10 * np.clip(-N[..., 1], 0, None) - 0.04 * np.abs(N[..., 0]))[..., None]
    dark = np.array([int(DARK[i:i + 2], 16) / 255 for i in (1, 3, 5)]) * k * (0.93 + 0.12 * np.clip(hl, 0, 1))[..., None]
    rgb = rgb * (1 - ink[..., None]) + dark * ink[..., None]
    # pack rim, same WORLD width as petlib's 1024 bakes (13.3 texels at ~16.5% coverage)
    area = sum(p_.area for p_ in me.polygons)
    rim_w = 13.3 * math.sqrt(area / (0.165 * 1024 * 1024)); rm = rim_mask(ob, size, max(1.8, rim_w / texel))
    warm = np.minimum(1, rgb * np.array([1.55, 1.42, 1.25]) + 0.05)
    rgb = np.clip(rgb * (1 - 0.45 * rm[..., None]) + warm * (0.45 * rm[..., None]), 0, 1)
    img = bpy.data.images.get(name)
    if img: bpy.data.images.remove(img)
    img = bpy.data.images.new(name, size, size)
    img.pixels.foreach_set(np.concatenate([rgb, np.ones((size, size, 1))], -1).astype(np.float32).ravel())
    mat = bpy.data.materials.get(name + "_Mat") or bpy.data.materials.new(name + "_Mat"); mat.use_nodes = True
    nt = mat.node_tree; bs = nt.nodes.get("Principled BSDF")
    tn_ = nt.nodes.get("Atlas") or nt.nodes.new("ShaderNodeTexImage"); tn_.name = "Atlas"; tn_.image = img
    nt.links.new(tn_.outputs[0], bs.inputs["Base Color"]); bs.inputs["Roughness"].default_value = 0.8
    ob.data.materials.clear(); ob.data.materials.append(mat)
    for a_ in ("tpos", "tnrm", "rgnc"): me.attributes.remove(me.attributes[a_])
    return img


# ---------------------------------------------------------------- brush strokes
def _noise(np, P, seed, freq, n=7):
    rng = np.random.default_rng(seed)
    d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); ph = rng.uniform(0, 6.283, n)
    out = np.zeros(P.shape[:-1], np.float32)
    for i in range(n): out += np.sin(freq * (P @ d[i]) + ph[i])
    return out / math.sqrt(n / 2)


def _smooth(np, ctrl, n=20):
    """catmull-rom through control points"""
    c = np.asarray(ctrl, float)
    if len(c) == 2: return np.linspace(c[0], c[1], n)
    E = np.vstack([2 * c[0] - c[1], c, 2 * c[-1] - c[-2]]); out = []; segs = len(c) - 1; per = max(3, n // segs)
    for i in range(segs):
        p0, p1, p2, p3 = E[i], E[i + 1], E[i + 2], E[i + 3]
        for t in np.linspace(0, 1, per, endpoint=(i == segs - 1)):
            out.append(0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    return np.array(out)


def _prof(np, n, kind, rng):
    """brush pressure along the stroke: 'blunt' = full at the start, tapering to a point; 'point' = pointed both ends"""
    t = np.linspace(0, 1, n)
    if kind == "blunt": s = np.clip((1 - t) / 0.6, 0, 1) ** 0.8 * (0.85 + 0.15 * np.minimum(1, t / 0.15))   # holds its weight, then tapers
    else: s = np.minimum(1, np.minimum(t / 0.3, (1 - t) / 0.45)) ** 0.7
    return s * (1 + 0.12 * np.sin(6.283 * (t * rng.uniform(1.2, 2.2) + rng.uniform(0, 1))))


def _field(np, Q, pts, ws, pad):
    """signed distance (dist - halfwidth) of points Q to a tapered polyline; only inside the stroke's bbox"""
    lo = pts.min(0) - ws.max() - pad; hi = pts.max(0) + ws.max() + pad
    sel = np.all((Q >= lo) & (Q <= hi), axis=1); idx = np.nonzero(sel)[0]
    if not len(idx): return idx, None
    q = Q[idx]; best = np.full(len(q), 9.0, np.float32)
    for i in range(len(pts) - 1):
        a, b_ = pts[i], pts[i + 1]; e = b_ - a; L2 = max(float(e @ e), 1e-9)
        t = np.clip(((q - a) @ e) / L2, 0, 1)
        d = np.linalg.norm(q - (a + t[:, None] * e), axis=1) - (ws[i] + t * (ws[i + 1] - ws[i]))
        np.minimum(best, d, out=best)
    return idx, best


def _draw(np, ink, mask_idx, Q, wob, strokes, aa):
    """strokes: [(ctrl, halfwidth, kind, seed)] in the same 2D space as Q"""
    for ctrl, w, kind, sd in strokes:
        rng = np.random.default_rng(sd); pts = _smooth(np, ctrl); ws = w * _prof(np, len(pts), kind, rng)
        idx, f = _field(np, Q, pts, ws, 0.06)
        if f is None: continue
        a = np.clip(0.5 - (f + wob[idx]) / aa, 0, 1)
        g = mask_idx[idx]; ink.flat[g] = np.maximum(ink.flat[g], a)


def _body_strokes(np, side):
    """dorsal stripes in (u = z along the body, v = arc down from the spine). crossing ones share their spine point
    on both sides (they meet as a chevron), the rest start a little off the spine. forks + short doubles."""
    rng = np.random.default_rng(11); out = []; z = -2.25; k = 0
    while z < 2.5:
        cross = rng.random() < 0.7; k += 1
        r2 = np.random.default_rng(1000 * k + (7 if side > 0 else 3))
        v0 = 0.0 if cross else r2.uniform(0.2, 0.45); v1 = r2.uniform(2.35, 2.95) if r2.random() < 0.75 else r2.uniform(1.6, 2.0)
        lean = r2.uniform(-0.1, 0.1) + (0.12 if z > 1.3 else 0.0) - (0.06 if z < -1.5 else 0.0)
        vs = np.linspace(v0, v1, 5); bow = r2.uniform(-0.12, 0.12) * np.sin(np.linspace(0, 3.1416, 5))   # gentle S/bow, not a zig-zag
        us = z + lean * (vs - v0) + bow + np.concatenate([[0], r2.normal(0, 0.03, 4).cumsum()])
        w = r2.uniform(0.1, 0.15); ctrl = np.stack([us, vs], 1)
        out.append((ctrl, w, "blunt" if cross else "point", 50 * k + side))
        if r2.random() < 0.4:                        # fork off the lower half
            j = r2.integers(1, 3); sgn = r2.choice([-1, 1]); L = r2.uniform(0.45, 0.8)
            out.append((np.array([ctrl[j], ctrl[j] + (sgn * 0.1, L * 0.5), ctrl[j] + (sgn * 0.2, L)]), w * 0.6, "point", 77 * k + side))
        if r2.random() < 0.35:                       # short double beside it
            off = r2.choice([-1, 1]) * r2.uniform(0.15, 0.2); va = r2.uniform(0.6, 1.0)
            out.append((np.array([(z + off, va), (z + off + lean * 0.4, va + 0.45), (z + off + lean * 0.8 + 0.03, va + 0.9)]), w * 0.55, "point", 91 * k + side))
        z += rng.uniform(0.42, 0.56)
    return out


def paint_stripes(P, N, R, base, texel):
    import numpy as np
    H, W = R.shape; ink = np.zeros((H, W), np.float32); aa = max(1.3 * texel, 0.006)
    wob = 0.012 * _noise(np, P, 1, 9) + 0.005 * _noise(np, P, 2, 26)        # slightly uneven brush edge (more read as drips)
    orange = (base[..., 0] - base[..., 2]) > 0.3
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    def runq(mask, U, V, strokes):
        mi = np.flatnonzero(mask)
        if not len(mi): return
        Q = np.stack([U.ravel()[mi], V.ravel()[mi]], 1); wv = wob.ravel()
        for ctrl, w, kind, sd in strokes:
            rng = np.random.default_rng(sd); pts = _smooth(np, ctrl); ws = w * _prof(np, len(pts), kind, rng)
            idx, f = _field(np, Q, pts, ws, 0.06)
            if f is None: continue
            g = mi[idx]; a = np.clip(0.5 - (f + wv[g]) / aa, 0, 1); ink.flat[g] = np.maximum(ink.flat[g], a)
    # --- body + chest
    theta = np.arctan2(np.abs(x), y + 0.35)
    for side in (1, -1):
        m = (R == 2) & orange & ((x >= 0) if side > 0 else (x < 0))
        runq(m, z, theta * 1.25, _body_strokes(np, side))
    # --- front legs: thin broken bands round the outer/back of the leg (u = arc around the leg, 0 = outward, + = back)
    for side in (1, -1):
        xl = side * (1.05 + FSH); m = (R == 3) & orange & ((x > 0) if side > 0 else (x < 0))
        U = np.arctan2(z + 1.55, side * (x - xl)) * 0.35
        rr = np.random.default_rng(5 + side); S = []
        for i, (yy, u0, u1) in enumerate(((-0.45, 0.55, -0.05), (-0.95, 0.6, 0.0), (-1.45, 0.5, 0.05), (-2.1, 0.55, 0.3))):
            us = np.linspace(u0, u1, 4); vs = yy + np.array([0, -0.04, 0.03, -0.05]) + rr.normal(0, 0.03, 4) + (us - u1) * 0.25
            S.append((np.stack([us, vs], 1), rr.uniform(0.04, 0.055), "point", 300 + 10 * i + side))
        runq(m, U, y, S)
    # --- hind legs: long curved thigh strokes (side view z,y) on the outward faces, short bands on the shank
    for side in (1, -1):
        m = (R == 4) & orange & ((N[..., 0] * side) > 0.1) & ((x > 0) if side > 0 else (x < 0))
        rr = np.random.default_rng(21 + side); j = lambda a: np.asarray(a) + rr.normal(0, 0.035, np.shape(a))
        S = [(j([(3.2, 0.45), (2.9, 0.2), (2.5, -0.08), (2.08, -0.22)]), 0.11, "blunt", 401 + side),
             (j([(3.25, -0.02), (2.95, -0.35), (2.55, -0.62), (2.2, -0.75)]), 0.1, "blunt", 402 + side),
             (j([(3.2, -0.55), (2.9, -0.88), (2.6, -1.12), (2.38, -1.2)]), 0.08, "point", 403 + side),
             (j([(2.7, 0.0), (2.45, -0.3), (2.3, -0.42)]), 0.04, "point", 404 + side),
             (j([(2.4, -1.85), (2.2, -1.9), (1.95, -1.86)]), 0.045, "point", 405 + side),
             (j([(2.4, -2.3), (2.2, -2.33), (2.0, -2.3)]), 0.04, "point", 406 + side)]
        runq(m, z, y, S)
    # --- head: by face orientation (argmax normal axis) project to that plane
    ax = np.argmax(np.abs(N), -1); hd = (R == 1) | (R == 5)
    front = hd & (ax == 2) & (N[..., 2] < 0) & orange
    F = [(np.array([(0.0, 2.3), (0.02, 1.98), (-0.01, 1.62)]), 0.055, "blunt", 501)]
    for s_ in (1, -1):
        F += [(np.array([(s_ * 0.13, 2.3), (s_ * 0.21, 2.02), (s_ * 0.17, 1.76)]), 0.035, "blunt", 502 + s_),
              (np.array([(s_ * 0.25, 1.66), (s_ * 0.31, 1.47), (s_ * 0.27, 1.33)]), 0.028, "point", 504 + s_)]
    runq(front, x, y, F)
    top = hd & (ax == 1) & (N[..., 1] > 0) & orange
    T = []; rr = np.random.default_rng(61)
    for i, zc in enumerate((-3.72, -3.3, -2.86, -2.42, -1.98)):
        for s_ in (1, -1):
            x0 = rr.uniform(0.05, 0.18); x1 = rr.uniform(0.7, 1.3); xs = np.linspace(x0, x1, 4) * s_
            zs = zc + np.array([0.06, 0.0, -0.03, 0.02]) + rr.normal(0, 0.035, 4) + (np.abs(xs) - x0) * 0.08
            T.append((np.stack([xs, zs], 1), rr.uniform(0.04, 0.062), "point", 600 + 10 * i + s_))
        if rr.random() < 0.6:
            xc = rr.uniform(-0.5, 0.5); T.append((np.array([(xc - 0.2, zc + 0.2), (xc + 0.2, zc + 0.22)]), 0.03, "point", 690 + i))
    runq(top, x, z, T)
    side_m = hd & (ax == 0)
    for s_ in (1, -1):
        msk = side_m & ((N[..., 0] * s_) > 0)
        S = [(np.array([(-3.95, 1.62), (-3.6, 1.45), (-3.15, 1.25)]), 0.05, "blunt", 701 + s_),     # from the eye corner back
             (np.array([(-3.35, 2.3), (-3.05, 1.88), (-2.78, 1.42), (-2.7, 1.12)]), 0.055, "blunt", 702 + s_),
             (np.array([(-2.82, 2.3), (-2.52, 1.9), (-2.28, 1.4)]), 0.05, "blunt", 703 + s_),
             (np.array([(-2.25, 2.25), (-2.0, 1.8), (-1.86, 1.38)]), 0.042, "blunt", 704 + s_),
             (np.array([(-3.85, 0.88), (-3.45, 0.66), (-3.0, 0.52), (-2.6, 0.58)]), 0.05, "point", 705 + s_),   # cheek streaks (on the white ruffs)
             (np.array([(-3.6, 0.34), (-3.2, 0.16), (-2.75, 0.1)]), 0.045, "point", 706 + s_)]
        runq(msk, z, y, S)
    return ink


def _tail_bones():
    pts = [path_at(s)[0] for s in (0.02, SPLIT[0], SPLIT[1], 1.0)]
    out = {}; par = "body"
    for i in range(3):
        n = "tail_%d" % (i + 1); out[n] = ((0, pts[i][0], pts[i][1]), (0, pts[i + 1][0], pts[i + 1][1]), par); par = n
    return out


BONES = dict({
    "root": ((0, G, 0), (0, G + 1, 0), None),
    "body": ((0, -0.45, 0.3), (0, 0.65, 0.3), "root"),
    "neck": ((0, 0.25, -1.65), (0, 0.9, -2.75), "body"),
    "head": ((0, 0.9, -2.75), (0, 0.85, -4.75), "neck"),
    "jaw": ((0, 0.04, -3.75), (0, 0.04, -4.55), "head"),
    "ear_L": ((-1.15 * HW, 2.0, -3.28), (-1.45 * HW, 2.75, -3.28), "head"),
    "ear_R": ((1.15 * HW, 2.0, -3.28), (1.45 * HW, 2.75, -3.28), "head"),
    "fleg_L": ((-1.05 - FSH, -0.45, -1.55), (-1.05 - FSH, G, -1.51), "body"),
    "fleg_R": ((1.05 + FSH, -0.45, -1.55), (1.05 + FSH, G, -1.51), "body"),
    "bleg_L": ((-1.02, -0.35, 1.45 + REAR), (-1.02, G, 1.6 + REAR), "body"),
    "bleg_R": ((1.02, -0.35, 1.45 + REAR), (1.02, G, 1.6 + REAR), "body"),
}, **_tail_bones())
CUTS = {"fleg": -1.585, "bleg": -1.535}      # off the lion legs vertex rows (-1.48/-1.55/-1.62): no sliver faces at the joint cuts


def owner(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]
    side = "L" if c[0] < 0 else "R"
    if mx[1] < G + 0.5: return ("fleg_" if c[2] < 0.3 else "bleg_") + side
    if abs(c[0]) < 0.4 and c[2] > 2.5 and mn[1] > -2.2: return "tail_1" if c[2] < TZ[0] else ("tail_2" if c[2] < TZ[1] else "tail_3")
    if abs(c[0]) > 0.5 and mn[1] < -1.2 and mx[1] < 0.6: return ("fleg_" if c[2] < 0.3 else "bleg_") + side   # shank AND upper piece (split at the lion's knee ring)
    if mn[1] > 1.7 and abs(c[0]) > 0.5 and c[2] < -2.5: return "ear_" + side
    if c[2] < -3.5 and mx[1] < 0.2 and mn[1] < -0.2: return "jaw"
    if c[2] < -1.5 and mn[1] > -0.65: return "head"
    return "body"
