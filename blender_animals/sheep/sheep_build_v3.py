"""Sheep v1 - custom pack-style animal on the goat/llama construction. Loaded by install_sheep.py (exec into a namespace)."""
import bpy, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
G = -2.0
WOOL = "#f0e5cc"; CAP = "#faf3e1"; PUFF = "#e9dcbf"; FACE = "#2f2a2a"; HOOF = "#4d4540"; EARIN = "#9a7470"; MOUTH = "#160f0f"
EYEW = "#f6f6f6"; PUPIL = "#120e0d"; NOSTRIL = "#1b1515"
def tuft(x0, x1, yc, zc, ry, rz, c=0.32):
    """octagonal wool puff (chamfered rectangle in Y-Z) extruded along X"""
    a, b = ry * c, rz * c
    return [(yc - ry + a, zc - rz), (yc + ry - a, zc - rz), (yc + ry, zc - rz + b), (yc + ry, zc + rz - b),
            (yc + ry - a, zc + rz), (yc - ry + a, zc + rz), (yc - ry, zc + rz - b), (yc - ry, zc - rz + b)], x0, x1
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

def build(coll, matrix, name):
    p = Pet()
    # --- legs (bottom first): black columns, top hidden inside the wool; knee knife ring for the joint
    LZ = {'f': (-1.12, -0.72), 'b': (0.86, 1.26)}
    for k, (z0, z1) in LZ.items():
        for s in (1, -1):
            p.box((s * 0.32, s * 0.72), (G + 0.17, -0.7), (z0, z1), FACE)
            p.knife(p.last, [((0, -1.4, 0), (0, 1, 0))], lambda c: FACE)
        # split hooves: two toes per foot, sticking forward a touch
        p.box((0.30, 0.505), (G, G + 0.19), (z0 - 0.09, z1 + 0.01), HOOF, mirror=True)
        p.box((0.525, 0.74), (G, G + 0.19), (z0 - 0.09, z1 + 0.01), HOOF, mirror=True)
    # --- wool body: chamfered barrel
    p.prism_x([(-1.05, -1.2), (-0.8, -1.5), (0.5, -1.5), (0.75, -1.2), (0.75, 1.3), (0.5, 1.6), (-0.8, 1.6), (-1.05, 1.3)], -1.0, 1.0, WOOL)
    # top fleece cap: overhangs the sides, jagged hem (llama trick)
    p.prism_x([(0.58, -1.38), (0.93, -1.27), (0.99, -0.6), (1.0, 0.4), (0.93, 1.38), (0.58, 1.5), (0.72, 1.12), (0.52, 0.8),
               (0.71, 0.45), (0.5, 0.1), (0.71, -0.26), (0.5, -0.62), (0.71, -0.98)], -1.06, 1.06, CAP)
    # belly skirt hanging over the leg tops, jagged hem
    p.prism_x([(-0.7, -1.42), (-0.7, 1.52), (-1.02, 1.48), (-1.2, 1.12), (-1.0, 0.8), (-1.24, 0.46), (-1.02, 0.1), (-1.24, -0.26),
               (-1.02, -0.62), (-1.22, -0.96), (-1.04, -1.32)], -1.05, 1.05, WOOL)
    # chest collar round the neck, jagged front
    p.prism_x([(0.85, -1.4), (0.98, -1.8), (0.72, -2.12), (0.45, -1.98), (0.2, -2.16), (-0.05, -1.98), (-0.32, -2.12), (-0.55, -1.86),
               (-0.75, -1.6), (-0.75, -1.4)], -0.86, 0.86, WOOL)
    # wool puffs on each side (break up the box), second cap tier, rump puff
    for yc, zc, ry, rz in ((0.12, -0.78, 0.42, 0.5), (-0.38, 0.28, 0.4, 0.52), (0.16, 1.05, 0.4, 0.42)):
        prof, x0, x1 = tuft(0.0, 0.0, yc, zc, ry, rz); p.prism_x(prof, 0.94, 1.12, PUFF, mirror=True)
    for xc, zc, rx, rz in ((-0.42, -0.72, 0.4, 0.42), (0.38, -0.1, 0.42, 0.46), (-0.3, 0.82, 0.4, 0.4)):      # top puffs (y up)
        prof, _, _ = tuft(0, 0, xc, zc, rx, rz); p.hull([(a, y, b) for a, b in prof for y in (0.9, 1.08)], CAP)
    for xc, yc, rx, ry in ((-0.3, 0.05, 0.42, 0.45), (0.38, -0.45, 0.4, 0.4)):                                # rump puffs
        prof, _, _ = tuft(0, 0, xc, yc, rx, ry); p.hull([(a, b, z) for a, b in prof for z in (1.52, 1.72)], PUFF)
    # --- head (black), Roman-nose muzzle, jaw gap
    p.box((-0.53, 0.53), (0.2, 1.32), (-2.86, -1.86), FACE)
    p.hull(sym([(0.44, 1.18, -2.84), (0.44, 0.38, -2.84), (0.4, 1.04, -3.22), (0.35, 0.78, -3.48), (0.35, 0.38, -3.46)]), FACE)
    for f in p.last:
        if f.normal.y < -0.8: p._tag([f], MOUTH)
    p.hull(sym([(0.34, 0.1, -2.86), (0.34, 0.31, -2.86), (0.3, 0.13, -3.3), (0.3, 0.3, -3.32)]), FACE)
    for f in p.last:
        if f.normal.y > 0.8: p._tag([f], MOUTH)
    p.box((0.11, 0.27), (0.58, 0.7), (-3.5, -3.45), NOSTRIL, mirror=True)
    # wool forelock on the crown, jagged top
    p.prism_x([(1.22, -2.8), (1.46, -2.78), (1.6, -2.55), (1.47, -2.42), (1.66, -2.2), (1.5, -2.06), (1.56, -1.9), (1.22, -1.84)], -0.47, 0.47, CAP)
    # eyes on the head sides: white plate + horizontal pupil (sheep)
    p.box((0.52, 0.6), (0.6, 1.06), (-2.78, -2.28), EYEW, mirror=True)
    p.box((0.58, 0.645), (0.72, 0.9), (-2.72, -2.34), PUPIL, mirror=True)
    # ears: flat sideways plates drooping ~15 deg, inner (front) face inset pink-grey
    for s in (1, -1):
        p.hull([(s * 0.48, 1.0, -2.24), (s * 0.48, 1.2, -2.24), (s * 0.48, 1.0, -2.06), (s * 0.48, 1.2, -2.06),
                (s * 1.2, 0.78, -2.28), (s * 1.2, 0.95, -2.28), (s * 1.2, 0.78, -2.14), (s * 1.2, 0.95, -2.14)], FACE)
        front = [f for f in p.last if f.normal.y < -0.6 or f.normal.z < -0.8]
        bottom = [f for f in p.last if f.normal.y < -0.6]
        if bottom: p.inset(bottom, 0.035, 0.015, EARIN, FACE)
    # tail: short wool stub
    p.box((-0.22, 0.22), (-0.2, 0.45), (1.55, 1.92), WOOL)
    return p.build(name, coll, matrix)

def pack_tone(ob):
    at = ob.data.attributes["partcol"]
    for poly in ob.data.polygons:
        n = poly.normal
        k = 1.0 + 0.07 * max(0.0, n.y) - 0.12 * max(0.0, -n.y) + 0.03 * max(0.0, -n.z) - 0.05 * abs(n.x)
        c = at.data[poly.index].color
        at.data[poly.index].color = (c[0] * k, c[1] * k, c[2] * k, 1.0)

def paint(ob, name):
    pack_tone(ob)
    return uv_and_paint(ob, name, size=512, painted="flat", rim=True)
