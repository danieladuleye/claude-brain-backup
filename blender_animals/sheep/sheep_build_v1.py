"""Sheep v1 - custom pack-style animal on the goat/llama construction. Loaded by install_sheep.py (exec into a namespace)."""
import bpy, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
G = -2.0
WOOL = "#efe7d6"; CAP = "#f8f3e7"; FACE = "#2f2a2a"; HOOF = "#4d4540"; EARIN = "#9a7470"; MOUTH = "#160f0f"
EYEW = "#f6f6f6"; PUPIL = "#120e0d"; NOSTRIL = "#1b1515"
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
    p.prism_x([(0.85, -1.4), (0.95, -1.75), (0.7, -2.02), (0.45, -1.9), (0.2, -2.05), (-0.05, -1.9), (-0.32, -2.02), (-0.55, -1.8),
               (-0.75, -1.6), (-0.75, -1.4)], -0.82, 0.82, WOOL)
    # --- head (black), Roman-nose muzzle, jaw gap
    p.box((-0.46, 0.46), (0.12, 1.1), (-2.62, -1.78), FACE)
    p.hull(sym([(0.38, 0.98, -2.6), (0.38, 0.3, -2.6), (0.34, 0.86, -2.95), (0.3, 0.64, -3.18), (0.3, 0.3, -3.16)]), FACE)
    for f in p.last:
        if f.normal.y < -0.8: p._tag([f], MOUTH)
    p.hull(sym([(0.3, 0.05, -2.62), (0.3, 0.23, -2.62), (0.26, 0.08, -3.02), (0.26, 0.22, -3.04)]), FACE)
    for f in p.last:
        if f.normal.y > 0.8: p._tag([f], MOUTH)
    p.box((0.1, 0.24), (0.5, 0.6), (-3.2, -3.15), NOSTRIL, mirror=True)
    # wool forelock on the crown, jagged top
    p.prism_x([(1.0, -2.5), (1.2, -2.48), (1.32, -2.3), (1.22, -2.18), (1.4, -2.02), (1.25, -1.9), (1.32, -1.76), (1.0, -1.74)], -0.4, 0.4, CAP)
    # eyes on the head sides: white plate + horizontal pupil (sheep)
    p.box((0.46, 0.5), (0.5, 0.9), (-2.5, -2.08), EYEW, mirror=True)
    p.box((0.49, 0.54), (0.6, 0.78), (-2.45, -2.13), PUPIL, mirror=True)
    # ears: flat sideways plates drooping ~15 deg, inner (front) face inset pink-grey
    for s in (1, -1):
        p.hull([(s * 0.42, 0.86, -2.0), (s * 0.42, 1.02, -2.0), (s * 0.42, 0.86, -1.86), (s * 0.42, 1.02, -1.86),
                (s * 1.08, 0.66, -2.04), (s * 1.08, 0.8, -2.04), (s * 1.08, 0.66, -1.94), (s * 1.08, 0.8, -1.94)], FACE)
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
