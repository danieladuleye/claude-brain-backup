# Trace one pack animal 1:1: autotrace mesh + projected paint + OriginalRef copy. Works headless and in the live bridge.
# set globals CODE, SRC, COLL, ROW_Y before exec (or defaults below).
import bpy, json
from mathutils import Matrix
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\autotrace.py").read())
CODE = globals().get("CODE", "PB"); SRC = globals().get("SRC", "Animalpolarbear1")
COLL = globals().get("COLL", "PolarBear_Trace"); ROW_Y = globals().get("ROW_Y", 528.0)
TEX = globals().get("TEX", 1024 if CODE == "JF" else 512)
orig = bpy.data.objects[SRC]
for n in (CODE + "_Traced", CODE + "_OriginalRef"):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
_ct = convex_ok
convex_ok = lambda c, tol=0.006: _ct(c, tol)          # stricter: twisted tentacle ribbons get rebuilt from their own polygons
# exact traces: match my island to the original island with the SAME bounding box (the 2-way score let a pupil steal its eye plate)
_src = open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\autotrace.py").read()
_pt = _src[_src.index("def project_texture"):]
_pt = _pt.replace("best = min(otrees, key=score)", """def _bb(P): return [min(q[i] for q in P) for i in range(3)] + [max(q[i] for q in P) for i in range(3)]
        mb = _bb(pts); cand = [T for T in otrees if max(abs(x - y) for x, y in zip(_bb(T[2]), mb)) < 0.004]
        best = min(cand or otrees, key=score)""")
exec(_pt)
# asymmetric pairs (jellyfish tentacles are NOT mirror copies): autotrace mirrors the +X piece and drops the -X one.
# build both sides from their own polygons instead.
_all = components(orig)
def _bb(c): return [min(q[i] for q in c["pts"]) for i in range(3)] + [max(q[i] for q in c["pts"]) for i in range(3)]
def _mirror_of(c):
    b = _bb(c); want = [-b[3], b[1], b[2], -b[0], b[4], b[5]]
    return [d for d in _all if max(abs(x - y) for x, y in zip(_bb(d), want)) < 0.004]
def _polys(p, c):
    vm = {}
    for poly, pc in zip(c["polys"], c["pcols"]):
        vs = []
        for co in poly:
            k = tuple(round(x, 4) for x in co)
            if k not in vm: vm[k] = p.bm.verts.new(k)
            vs.append(vm[k])
        try: f = p.bm.faces.new(vs); p._tag([f], pc)
        except ValueError: pass
ASYM = []
def _override(c, p):
    if min(q[0] for q in c["pts"]) <= 0.01 or _mirror_of(c): return False
    _polys(p, c)
    b = _bb(c); left = [d for d in _all if max(q[0] for q in d["pts"]) < -0.01 and not _mirror_of(d)]
    if left:
        d = min(left, key=lambda d: sum(abs(x - y) for x, y in zip(_bb(d), [-b[3], b[1], b[2], -b[0], b[4], b[5]])))
        _all.remove(d); _polys(p, d)
    ASYM.append(round(b[0], 2)); return True
ob, comps = autotrace(orig, CODE + "_Traced", COLL, 0.0, overrides=_override)
coll = bpy.data.collections[COLL]
def at(x):
    M = orig.matrix_world.copy(); M.translation.x = x; M.translation.y = ROW_Y; return M
ob.matrix_world = at(7.0)
ref = orig.copy(); ref.data = orig.data; ref.name = CODE + "_OriginalRef"; coll.objects.link(ref); ref.matrix_world = at(1.5)
for c in list(ref.users_collection):
    if c != coll: c.objects.unlink(ref)
img = uv_and_paint(ob, CODE + "_Painted", size=TEX, painted="flat", rim=False)
project_texture(ob, orig, CODE + "_Painted", S=TEX, rim=False)
img.pack()
err = measure(orig, ob)
result = {"err": err, "verts": len(ob.data.vertices), "faces": len(ob.data.polygons), "comps": len(comps), "asym_pairs": ASYM,
          "polyrebuilt": sum(1 for c in comps if not c.get("loop") and not convex_ok(c))}
