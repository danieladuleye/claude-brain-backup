"""
Pro 10oz Lace-Up Boxing Glove Generator v2 for Blender 4.5+/5.x + Roblox Studio EditableMesh Export.
True Cleto Reyes / Winning teardrop boxing-glove silhouette:
  - Full, smoothly rounded dorsal-to-fingertip fist dome (wider & fuller than the wrist cuff!)
  - Graceful continuous C-curve backhand rolling cleanly over the knuckle crown into a tucked fingertip pillow
  - Concave ergonomic palm pocket + padded horizontal finger-grip bar
  - Sleek tapered wrist cuff hugging the R15 1.0x1.0 LowerArm tightly (rounded-square cuff, zero poke-through)
  - Smoothly curved, tightly tucked regulation attached thumb + thumb-lock strap hugging the palm/index side
  - Rolled cream cuff piping, 4 criss-cross woven laces in a recessed lace gutter, 8 metallic brass eyelets,
    and a curved stitched wrist brand patch
"""
import os
import sys
import math
import json
import bpy
import bmesh
from mathutils import Vector

OUT_DIR = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2\blender_gloves"
os.makedirs(OUT_DIR, exist_ok=True)


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = 'NONE'
    scene.unit_settings.scale_length = 1.0


def clamp(v, lo, hi):
    return lo if v < lo else (hi if v > hi else v)


def smoothstep(edge0, edge1, x):
    t = clamp((x - edge0) / max(edge1 - edge0, 1e-6), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


# Roblox RightHand-local (rx, ry, rz):
#   -ry = distal (knuckles/fist top), +ry = proximal (wrist cuff up to +0.52)
#   -rz = thumb side, +rz = pinky side
#   +rx = dorsal back of hand, -rx = palm & lace channel
# Blender upright display (bx, by, bz) — det = +1 proper rotation!
def rblx_to_blender(v):
    return Vector((v.x, v.z, 0.55 - v.y))


def blender_to_rblx(v):
    return Vector((v.x, 0.55 - v.z, v.y))


def superellipse_pt(a, b, p, theta):
    ct = math.cos(theta)
    st = math.sin(theta)
    sx = 1.0 if ct >= 0 else -1.0
    sz = 1.0 if st >= 0 else -1.0
    ex = 2.0 / p
    return sx * a * (abs(ct) ** ex), sz * b * (abs(st) ** ex)


def eval_catmull_rom(pts, n_samples):
    """Smooth Catmull-Rom spline evaluation through control points."""
    m = len(pts)
    ext = [pts[0] + (pts[0] - pts[1])] + list(pts) + [pts[-1] + (pts[-1] - pts[-2])]
    out = []
    for k in range(n_samples):
        u_all = (k / max(n_samples - 1, 1)) * (m - 1)
        seg = min(int(math.floor(u_all)), m - 2)
        t = u_all - seg
        p0, p1, p2, p3 = ext[seg], ext[seg + 1], ext[seg + 2], ext[seg + 3]
        t2 = t * t
        t3 = t2 * t
        val = 0.5 * (
            (2.0 * p1)
            + (-p0 + p2) * t
            + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t2
            + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t3
        )
        out.append(val)
    return out


def build_leather_shell_bm():
    """Creates true teardrop pro boxing glove shell + tucked regulation thumb + thumb-lock bridge."""
    bm = bmesh.new()
    v_ao = {}

    # 1. Main Glove Loft from fist crown (y = -0.74) down to wrist cuff hem (y = +0.52)
    # Use cosine-clustered parameter near the top dome so the rounded crown is silky smooth!
    n_cap = 10   # y from -0.74 to -0.44 (smooth rounded hemispherical knuckle crown)
    n_body = 14  # y from -0.44 to +0.08 (full padded fist chamber -> wrist pinch)
    n_cuff = 10  # y from +0.08 to +0.52 (sleek tapered wrist cuff)

    y_vals = []
    for i in range(n_cap):
        # Angle phi from 0.12 rad (near pole) to pi/2 (equator of fist dome)
        phi = 0.14 + (math.pi * 0.5 - 0.14) * (i / n_cap)
        y_vals.append(-0.48 - 0.34 * math.cos(phi))
    for i in range(n_body):
        t = i / n_body
        y_vals.append(-0.48 + 0.56 * t)
    for i in range(n_cuff + 1):
        t = i / n_cuff
        y_vals.append(0.08 + 0.44 * t)

    n_u = len(y_vals)
    n_t = 32
    rings = []

    for i, y in enumerate(y_vals):
        # Determine smooth cross-section radii (rx, rz), center shift (cx, cz), and superellipse power p
        if y < -0.48:
            # Plump hemispherical knuckle dome (elongated 10oz Mexican pro glove silhouette!)
            cos_p = clamp((-0.48 - y) / 0.34, 0.0, 0.999)
            sin_p = math.sqrt(max(1.0 - cos_p * cos_p, 1e-4))
            s = sin_p ** 0.88
            rx = 0.560 * s
            rz = 0.615 * s
            p = 2.25
            cx = -0.11 * (cos_p ** 1.25) + 0.04 * (1.0 - cos_p)
            cz = 0.015 * (1.0 - cos_p)
        elif y < 0.08:
            # Main padded fist body -> graceful ergonomic wrist pinch around y = +0.08
            t = (y - (-0.48)) / 0.56
            swell = math.sin(clamp(t * 0.85 + 0.15, 0.0, 1.0) * math.pi)
            pinch = smoothstep(0.55, 1.0, t)
            rx = (0.560 + 0.042 * swell) * (1.0 - 0.16 * pinch)
            rz = (0.615 + 0.020 * swell) * (1.0 - 0.16 * pinch)
            p = 2.25 + 0.85 * pinch
            cx = 0.04 * (1.0 - pinch)
            cz = 0.015 * (1.0 - t)
        else:
            # Sleek leather cuff hugging the 1.0x1.0 R15 LowerArm tightly (superellipse p=5.4, a=b=0.565 -> diag 0.502!)
            t = (y - 0.08) / 0.44
            w_ease = smoothstep(0.0, 0.40, t)
            rx = 0.480 * (1.0 - w_ease) + (0.558 + 0.012 * t) * w_ease
            rz = 0.515 * (1.0 - w_ease) + (0.562 + 0.010 * t) * w_ease
            p = 3.1 + 2.3 * w_ease
            cx = 0.0
            cz = 0.0

        ring_verts = []
        for j in range(n_t):
            th = (j / n_t) * 2.0 * math.pi
            px, pz = superellipse_pt(rx, rz, p, th)
            ct = math.cos(th)
            st = math.sin(th)
            ao = 1.0

            # Smooth subtle dorsal padding arch (+X side across fist chamber, ZERO sharp beak!)
            if ct > 0.0 and -0.64 <= y <= 0.04:
                kn_env = math.sin(clamp((y + 0.64) / 0.68, 0.0, 1.0) * math.pi)
                px += 0.048 * (ct ** 1.4) * (kn_env ** 1.2)
                ao += 0.04 * kn_env * ct

            # Subtle stitched top-seam crease across the palmar knuckle fold (-X/top transition)
            if ct < 0.35 and -0.62 <= y <= -0.44:
                seam = math.exp(-((y + 0.52) / 0.032) ** 2) * smoothstep(0.35, -0.35, ct)
                px -= 0.018 * seam * ct
                ao -= 0.20 * seam

            # Ergonomic concave palm pocket (-X side, y in [-0.46, +0.06]) + raised finger grip bar
            if ct < 0.0 and -0.48 <= y <= 0.08:
                palm_env = math.sin(clamp((y + 0.48) / 0.56, 0.0, 1.0) * math.pi)
                pocket = ((-ct) ** 1.35) * palm_env * (1.0 - 0.25 * st * st)
                px += 0.165 * pocket  # scoops palm side nicely inward
                ao -= 0.24 * pocket
                # Padded horizontal grip bar tucked inside curled fingers (y ~ -0.26)
                grip = math.exp(-((y + 0.27) / 0.060) ** 2) * ((-ct) ** 1.6) * (1.0 - 0.55 * st * st)
                px -= 0.062 * grip
                ao += 0.08 * grip

            # Wrist crease subtle shadow line around y = +0.08..+0.12
            w_crease = math.exp(-((y - 0.095) / 0.038) ** 2)
            ao -= 0.20 * w_crease

            # Twin padded wrist splints flanking recessed inner-wrist lace channel (-X side, y in [0.18, 0.51])
            if y >= 0.16 and ct < -0.25:
                cuff_env = smoothstep(0.16, 0.22, y) * (1.0 - smoothstep(0.49, 0.525, y))
                gutter = math.exp(-((st) / 0.22) ** 2) * ((-ct) ** 2) * cuff_env
                bolster = math.exp(-((abs(st) - 0.38) / 0.15) ** 2) * ((-ct) ** 1.5) * cuff_env
                px += 0.026 * gutter   # stays outside -0.52 so LowerArm stays hidden
                px -= 0.038 * bolster
                ao -= 0.28 * gutter
                ao += 0.05 * bolster

            rv = Vector((cx + px, y, cz + pz))
            v = bm.verts.new(rblx_to_blender(rv))
            v_ao[v] = clamp(ao, 0.56, 1.0)
            ring_verts.append(v)
        rings.append(ring_verts)

    # Stitch main loft quads
    for i in range(n_u - 1):
        r0 = rings[i]
        r1 = rings[i + 1]
        for j in range(n_t):
            jn = (j + 1) % n_t
            bm.faces.new((r0[j], r0[jn], r1[jn], r1[j]))

    # Smooth closed top crown pole (tiny radius -> zero pinch!)
    v_tip = bm.verts.new(rblx_to_blender(Vector((-0.11, -0.822, 0.0))))
    v_ao[v_tip] = 0.96
    for j in range(n_t):
        jn = (j + 1) % n_t
        bm.faces.new((v_tip, rings[0][jn], rings[0][j]))

    # Closed cuff underside cap (hidden inside forearm)
    v_cuff = bm.verts.new(rblx_to_blender(Vector((0.0, 0.50, 0.0))))
    v_ao[v_cuff] = 0.58
    for j in range(n_t):
        jn = (j + 1) % n_t
        bm.faces.new((rings[-1][j], rings[-1][jn], v_cuff))

    # 2. Silky-Smooth Tightly Tucked Regulation Boxing Thumb (16 spline rings x 18 segs!)
    # Sweeps naturally from the wrist-thumb web along the -Z / -X palm edge and curls snugly over the fingertips!
    ctrl_centers = [
        Vector((-0.17,  0.14, -0.32)),  # embedded smoothly into wrist-palm junction
        Vector((-0.26, -0.02, -0.43)),  # thumb base pad
        Vector((-0.34, -0.20, -0.49)),  # mid thumb knuckle curving neatly along glove profile
        Vector((-0.35, -0.38, -0.46)),  # upper thumb curving inward toward fingers
        Vector((-0.29, -0.52, -0.34)),  # thumb tip hugging curled fingertip rollover
        Vector((-0.19, -0.56, -0.20)),  # tucked snugly against index finger pocket!
    ]
    ctrl_rads = [
        Vector((0.18, 0.17, 0.0)),
        Vector((0.20, 0.19, 0.0)),
        Vector((0.21, 0.19, 0.0)),
        Vector((0.19, 0.17, 0.0)),
        Vector((0.15, 0.14, 0.0)),
        Vector((0.09, 0.09, 0.0)),
    ]
    n_tu = 16
    n_tt = 18
    sm_centers = eval_catmull_rom(ctrl_centers, n_tu)
    sm_rads = eval_catmull_rom(ctrl_rads, n_tu)

    t_rings = []
    for k in range(n_tu):
        c = sm_centers[k]
        ra, rb = sm_rads[k].x, sm_rads[k].y
        if k == 0:
            tang = (sm_centers[1] - sm_centers[0]).normalized()
        elif k == n_tu - 1:
            tang = (sm_centers[-1] - sm_centers[-2]).normalized()
        else:
            tang = (sm_centers[k + 1] - sm_centers[k - 1]).normalized()
        ref = Vector((1.0, 0.0, 0.0))
        b1 = tang.cross(ref).normalized()
        b2 = b1.cross(tang).normalized()
        ring = []
        for j in range(n_tt):
            th = (j / n_tt) * 2.0 * math.pi
            off = b1 * (math.cos(th) * ra) + b2 * (math.sin(th) * rb)
            rv = c + off
            v = bm.verts.new(rblx_to_blender(rv))
            # Soft crease AO where thumb tucks into palm/fist
            seam = 0.22 if (off.x > 0.0 and off.z > 0.0) else 0.0
            v_ao[v] = clamp(0.95 - seam, 0.65, 1.0)
            ring.append(v)
        t_rings.append(ring)

    for k in range(n_tu - 1):
        for j in range(n_tt):
            jn = (j + 1) % n_tt
            bm.faces.new((t_rings[k][j], t_rings[k][jn], t_rings[k + 1][jn], t_rings[k + 1][j]))

    v_t0 = bm.verts.new(rblx_to_blender(sm_centers[0] + Vector((0.04, 0.04, 0.04))))
    v_t1 = bm.verts.new(rblx_to_blender(sm_centers[-1] + Vector((0.04, 0.0, 0.04))))
    v_ao[v_t0] = 0.72; v_ao[v_t1] = 0.80
    for j in range(n_tt):
        jn = (j + 1) % n_tt
        bm.faces.new((v_t0, t_rings[0][jn], t_rings[0][j]))
        bm.faces.new((t_rings[-1][j], t_rings[-1][jn], v_t1))

    # 3. Regulation Attached Thumb-Lock Leather Bridge Strap (clean weld from thumb to index knuckle side)
    bridge_pts = [
        (Vector((-0.30, -0.35, -0.46)), 0.045, 0.085),
        (Vector((-0.24, -0.37, -0.39)), 0.040, 0.080),
        (Vector((-0.14, -0.38, -0.30)), 0.048, 0.085),
    ]
    b_rings = []
    n_bt = 10
    for center, rx_b, ry_b in bridge_pts:
        ring = []
        for j in range(n_bt):
            th = (j / n_bt) * 2.0 * math.pi
            rv = center + Vector((math.cos(th) * rx_b, math.sin(th) * ry_b, 0.0))
            v = bm.verts.new(rblx_to_blender(rv))
            v_ao[v] = 0.76
            ring.append(v)
        b_rings.append(ring)
    for k in range(len(b_rings) - 1):
        for j in range(n_bt):
            jn = (j + 1) % n_bt
            bm.faces.new((b_rings[k][j], b_rings[k][jn], b_rings[k + 1][jn], b_rings[k + 1][j]))
    v_b0 = bm.verts.new(rblx_to_blender(bridge_pts[0][0] + Vector((0, 0, -0.02))))
    v_b1 = bm.verts.new(rblx_to_blender(bridge_pts[-1][0] + Vector((0, 0, 0.02))))
    v_ao[v_b0] = 0.72; v_ao[v_b1] = 0.72
    for j in range(n_bt):
        jn = (j + 1) % n_bt
        bm.faces.new((v_b0, b_rings[0][jn], b_rings[0][j]))
        bm.faces.new((b_rings[-1][j], b_rings[-1][jn], v_b1))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm, v_ao


def add_tube_to_bm(bm, pts_rblx, rad_a, rad_b, n_seg, color_rgb, v_col, closed_loop=False):
    n_p = len(pts_rblx)
    rings = []
    for k in range(n_p):
        p = pts_rblx[k]
        if closed_loop:
            tang = (pts_rblx[(k + 1) % n_p] - pts_rblx[(k - 1) % n_p]).normalized()
        elif k == 0:
            tang = (pts_rblx[1] - pts_rblx[0]).normalized()
        elif k == n_p - 1:
            tang = (pts_rblx[-1] - pts_rblx[-2]).normalized()
        else:
            tang = (pts_rblx[k + 1] - pts_rblx[k - 1]).normalized()
        ref = Vector((0.0, 1.0, 0.0)) if abs(tang.y) < 0.9 else Vector((1.0, 0.0, 0.0))
        b1 = tang.cross(ref).normalized()
        b2 = b1.cross(tang).normalized()
        ring = []
        for j in range(n_seg):
            th = (j / n_seg) * 2.0 * math.pi
            rv = p + b1 * (math.cos(th) * rad_a) + b2 * (math.sin(th) * rad_b)
            v = bm.verts.new(rblx_to_blender(rv))
            v_col[v] = color_rgb
            ring.append(v)
        rings.append(ring)

    n_conn = n_p if closed_loop else (n_p - 1)
    for k in range(n_conn):
        r0 = rings[k]
        r1 = rings[(k + 1) % n_p]
        for j in range(n_seg):
            jn = (j + 1) % n_seg
            bm.faces.new((r0[j], r0[jn], r1[jn], r1[j]))

    if not closed_loop:
        v0 = bm.verts.new(rblx_to_blender(pts_rblx[0]))
        v1 = bm.verts.new(rblx_to_blender(pts_rblx[-1]))
        v_col[v0] = color_rgb; v_col[v1] = color_rgb
        for j in range(n_seg):
            jn = (j + 1) % n_seg
            bm.faces.new((v0, rings[0][jn], rings[0][j]))
            bm.faces.new((rings[-1][j], rings[-1][jn], v1))


def build_laces_and_trim_bm():
    bm = bmesh.new()
    v_col = {}
    CREAM = (0.91, 0.88, 0.82)
    LACE_COL = (0.95, 0.93, 0.88)
    PATCH_BG = (0.91, 0.87, 0.80)
    PATCH_TRIM = (0.58, 0.14, 0.16)

    # 1. Rolled cream piped cuff collar matching sleek cuff superellipse p=5.4 at y=0.522
    n_pipe = 36
    pipe_pts = []
    for i in range(n_pipe):
        th = (i / n_pipe) * 2.0 * math.pi
        px, pz = superellipse_pt(0.576, 0.578, 5.4, th)
        pipe_pts.append(Vector((px, 0.522, pz)))
    add_tube_to_bm(bm, pipe_pts, 0.028, 0.028, 8, CREAM, v_col, closed_loop=True)

    # 2. Criss-cross woven cream laces inside the -X inner wrist lace gutter (y=0.21..0.44)
    ys = [0.22, 0.295, 0.37, 0.445]
    z_e = 0.120
    x_l = -0.564
    add_tube_to_bm(bm, [
        Vector((x_l + 0.012, ys[0], -z_e)),
        Vector((x_l - 0.012, ys[0], 0.0)),
        Vector((x_l + 0.012, ys[0],  z_e)),
    ], 0.014, 0.020, 6, LACE_COL, v_col)
    for k in range(len(ys) - 1):
        y0, y1 = ys[k], ys[k + 1]
        ym = 0.5 * (y0 + y1)
        add_tube_to_bm(bm, [
            Vector((x_l + 0.012, y0, -z_e)),
            Vector((x_l - 0.018, ym, 0.0)),
            Vector((x_l + 0.012, y1,  z_e)),
        ], 0.013, 0.019, 6, LACE_COL, v_col)
        add_tube_to_bm(bm, [
            Vector((x_l + 0.015, y0,  z_e)),
            Vector((x_l - 0.002, ym, 0.0)),
            Vector((x_l + 0.015, y1, -z_e)),
        ], 0.013, 0.019, 6, LACE_COL, v_col)

    # 3. Curved woven wrist brand patch hugging the sleek outer dorsal wrist (+X side)
    def add_curved_patch(y0, y1, z0, z1, x_lift, thick, col):
        ny, nz = 4, 7
        front_grid, back_grid = [], []
        for iy in range(ny):
            y = y0 + (y1 - y0) * (iy / (ny - 1))
            t_y = clamp((y - 0.08) / 0.44, 0.0, 1.0)
            a_x = 0.558 + 0.012 * t_y
            b_z = 0.562 + 0.010 * t_y
            f_row, b_row = [], []
            for iz in range(nz):
                z = z0 + (z1 - z0) * (iz / (nz - 1))
                frac = clamp(abs(z) / b_z, 0.0, 0.98)
                x_surf = a_x * ((1.0 - frac ** 5.4) ** (1.0 / 5.4))
                vf = bm.verts.new(rblx_to_blender(Vector((x_surf + x_lift + thick, y, z))))
                vb = bm.verts.new(rblx_to_blender(Vector((x_surf + x_lift, y, z))))
                v_col[vf] = col; v_col[vb] = col
                f_row.append(vf); b_row.append(vb)
            front_grid.append(f_row); back_grid.append(b_row)
        for iy in range(ny - 1):
            for iz in range(nz - 1):
                bm.faces.new((front_grid[iy][iz], front_grid[iy][iz + 1], front_grid[iy + 1][iz + 1], front_grid[iy + 1][iz]))
                bm.faces.new((back_grid[iy][iz], back_grid[iy + 1][iz], back_grid[iy + 1][iz + 1], back_grid[iy][iz + 1]))
        for iz in range(nz - 1):
            bm.faces.new((back_grid[0][iz], back_grid[0][iz + 1], front_grid[0][iz + 1], front_grid[0][iz]))
            bm.faces.new((front_grid[-1][iz], front_grid[-1][iz + 1], back_grid[-1][iz + 1], back_grid[-1][iz]))
        for iy in range(ny - 1):
            bm.faces.new((front_grid[iy][0], front_grid[iy + 1][0], back_grid[iy + 1][0], back_grid[iy][0]))
            bm.faces.new((back_grid[iy][-1], back_grid[iy + 1][-1], front_grid[iy + 1][-1], front_grid[iy][-1]))

    # Embed back face cleanly into cuff leather so zero floating gap exists in QA!
    add_curved_patch(0.24, 0.44, -0.20, 0.20, -0.012, 0.036, PATCH_BG)
    add_curved_patch(0.31, 0.37, -0.15, 0.15,  0.014, 0.018, PATCH_TRIM)

    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm, v_col


def build_brass_eyelets_bm():
    bm = bmesh.new()
    v_col = {}
    BRASS = (0.86, 0.73, 0.42)
    ys = [0.22, 0.295, 0.37, 0.445]
    z_e = 0.120
    x_e = -0.564
    for y in ys:
        for sz in (-z_e, z_e):
            pts = []
            for i in range(10):
                th = (i / 10) * 2.0 * math.pi
                pts.append(Vector((x_e, y + math.cos(th) * 0.022, sz + math.sin(th) * 0.022)))
            add_tube_to_bm(bm, pts, 0.009, 0.009, 6, BRASS, v_col, closed_loop=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm, v_col


def create_mesh_object(name, bm, v_data, is_ao_scalar, mat):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    bm.to_mesh(mesh)
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))

    col_attr = mesh.color_attributes.new(name="Col", type='BYTE_COLOR', domain='CORNER')
    bm.verts.ensure_lookup_table()
    vert_cols = {}
    for v in bm.verts:
        val = v_data.get(v, 1.0 if is_ao_scalar else (1.0, 1.0, 1.0))
        if is_ao_scalar:
            vert_cols[v.index] = (val, val, val, 1.0)
        else:
            vert_cols[v.index] = (val[0], val[1], val[2], 1.0)

    for poly in mesh.polygons:
        for li in poly.loop_indices:
            vi = mesh.loops[li].vertex_index
            col_attr.data[li].color = vert_cols[vi]

    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(mat)

    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(66.0), island_margin=0.02)
    bpy.ops.object.mode_set(mode='OBJECT')
    obj.select_set(False)

    tri_mod = obj.modifiers.new("Triangulate", 'TRIANGULATE')
    tri_mod.quad_method = 'BEAUTY'
    tri_mod.keep_custom_normals = True
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=tri_mod.name)

    bm.free()
    return obj


def make_leather_material():
    mat = bpy.data.materials.new("M_Glove_Leather")
    if hasattr(mat, "use_nodes"):
        mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    vc = nt.nodes.new("ShaderNodeVertexColor")
    vc.layer_name = "Col"
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = 'RGBA'
    mix.blend_type = 'MULTIPLY'
    mix.inputs["Factor"].default_value = 1.0
    mix.inputs[6].default_value = (0.34, 0.022, 0.026, 1.0)
    nt.links.new(vc.outputs["Color"], mix.inputs[7])
    nt.links.new(mix.outputs[2], bsdf.inputs["Base Color"])

    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 48.0
    nt.links.new(tex_coord.outputs["Object"], vor.inputs["Vector"])

    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 14.0
    noise.inputs["Detail"].default_value = 6.0
    nt.links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])

    ramp_r = nt.nodes.new("ShaderNodeMapRange")
    ramp_r.inputs["To Min"].default_value = 0.34
    ramp_r.inputs["To Max"].default_value = 0.54
    nt.links.new(noise.outputs["Fac"], ramp_r.inputs["Value"])
    nt.links.new(ramp_r.outputs["Result"], bsdf.inputs["Roughness"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.14
    bump.inputs["Distance"].default_value = 0.007
    nt.links.new(vor.outputs["Distance"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    bsdf.inputs["Coat Weight"].default_value = 0.22
    bsdf.inputs["Coat Roughness"].default_value = 0.28
    return mat


def make_fabric_material():
    mat = bpy.data.materials.new("M_Glove_Fabric")
    if hasattr(mat, "use_nodes"):
        mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    vc = nt.nodes.new("ShaderNodeVertexColor")
    vc.layer_name = "Col"
    nt.links.new(vc.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.86
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_brass_material():
    mat = bpy.data.materials.new("M_Glove_Brass")
    if hasattr(mat, "use_nodes"):
        mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (0.72, 0.52, 0.18, 1.0)
    bsdf.inputs["Metallic"].default_value = 0.95
    bsdf.inputs["Roughness"].default_value = 0.26
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def export_roblox_editable_json(objs, out_json):
    payload = {}
    for obj in objs:
        mesh = obj.data
        verts_rblx = []
        for v in mesh.vertices:
            rv = blender_to_rblx(v.co)
            verts_rblx.append([round(rv.x, 4), round(rv.y, 4), round(rv.z, 4)])

        col_attr = mesh.color_attributes.get("Col")
        v_col_acc = [[0.0, 0.0, 0.0, 0] for _ in range(len(mesh.vertices))]
        if col_attr:
            for poly in mesh.polygons:
                for li in poly.loop_indices:
                    vi = mesh.loops[li].vertex_index
                    c = col_attr.data[li].color
                    v_col_acc[vi][0] += c[0]
                    v_col_acc[vi][1] += c[1]
                    v_col_acc[vi][2] += c[2]
                    v_col_acc[vi][3] += 1
        colors = []
        for acc in v_col_acc:
            n = max(acc[3], 1)
            rgb = [int(clamp(round((acc[k] / n) ** (1.0 / 2.2) * 255.0), 0, 255)) for k in range(3)]
            colors.append(rgb)

        tris = []
        for poly in mesh.polygons:
            if len(poly.vertices) == 3:
                tris.append([poly.vertices[0], poly.vertices[1], poly.vertices[2]])

        payload[obj.name] = {
            "verts": verts_rblx,
            "colors": colors,
            "tris": tris,
            "tri_count": len(tris),
            "vert_count": len(verts_rblx),
        }

    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(payload, f)


def setup_studio_render(objs):
    scene = bpy.context.scene
    for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE', 'CYCLES'):
        try:
            scene.render.engine = eng
            break
        except TypeError:
            pass
    scene.render.resolution_x = 512
    scene.render.resolution_y = 512
    scene.render.image_settings.file_format = 'PNG'
    try:
        scene.view_settings.view_transform = 'AgX'
    except TypeError:
        pass

    world = bpy.data.worlds.new("StudioWorld")
    if hasattr(world, "use_nodes"):
        world.use_nodes = True
    scene.world = world
    bg = world.node_tree.nodes.get("Background") if world.node_tree else None
    if bg:
        bg.inputs["Color"].default_value = (0.14, 0.145, 0.16, 1.0)
        bg.inputs["Strength"].default_value = 0.85

    def add_light(name, loc, energy, size, color):
        ld = bpy.data.lights.new(name, type='AREA')
        ld.energy = energy
        ld.size = size
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        bpy.context.collection.objects.link(lo)
        lo.location = loc
        direction = Vector((0.0, 0.0, 0.66)) - Vector(loc)
        lo.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()

    add_light("KeyLight",  (2.8, -2.5, 2.4), 140.0, 1.8, (1.0, 0.96, 0.91))
    add_light("FillLight", (-2.9, -1.8, 1.4), 60.0, 2.4, (0.86, 0.91, 1.0))
    add_light("RimLight",  (-0.5, 3.0, 2.2),  95.0, 1.5, (1.0, 0.95, 0.88))

    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=2.2, depth=0.06, location=(0, 0, -0.02))
    floor = bpy.context.active_object
    floor.name = "StudioPedestal"
    fm = bpy.data.materials.new("M_Pedestal")
    if hasattr(fm, "use_nodes"):
        fm.use_nodes = True
    bsdf = next(n for n in fm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    bsdf.inputs["Base Color"].default_value = (0.09, 0.095, 0.11, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.72
    floor.data.materials.append(fm)

    cam_d = bpy.data.cameras.new("QACam")
    cam_d.lens = 50.0
    cam_o = bpy.data.objects.new("QACam", cam_d)
    bpy.context.collection.objects.link(cam_o)
    scene.camera = cam_o

    target = Vector((0.0, -0.04, 0.66))
    angles = [
        ("Dorsal34", (2.45, -1.85, 1.10)),
        ("PalmLaces", (-2.55, -1.45, 0.96)),
        ("ThumbSide", (-0.10, -2.85, 0.86)),
        ("TopKnuckles", (0.75, -0.95, 2.65)),
    ]
    pngs = []
    for tag, pos in angles:
        cam_o.location = pos
        cam_o.rotation_euler = (target - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        p = os.path.join(OUT_DIR, f"glove_{tag}_v2.png")
        scene.render.filepath = p
        bpy.ops.render.render(write_still=True)
        pngs.append((tag, p))

    for nm in ("StudioPedestal", "KeyLight", "FillLight", "RimLight", "QACam"):
        o = bpy.data.objects.get(nm)
        if o:
            bpy.data.objects.remove(o, do_unlink=True)
    return pngs


def main():
    clear_scene()
    m_leather = make_leather_material()
    m_fabric = make_fabric_material()
    m_brass = make_brass_material()

    bm_l, ao_l = build_leather_shell_bm()
    bm_f, col_f = build_laces_and_trim_bm()
    bm_b, col_b = build_brass_eyelets_bm()

    obj_l = create_mesh_object("Glove_LeatherShell", bm_l, ao_l, True, m_leather)
    obj_f = create_mesh_object("Glove_LacesAndTrim", bm_f, col_f, False, m_fabric)
    obj_b = create_mesh_object("Glove_BrassEyelets", bm_b, col_b, False, m_brass)
    objs = [obj_l, obj_f, obj_b]

    # Run blender-asset-qa --profile roblox!
    qa_dir = r"<USER_HOME>\.agents\skills\blender-asset-qa\scripts"
    if qa_dir not in sys.path:
        sys.path.insert(0, qa_dir)
    import qa_check
    qa_res = qa_check.run(objects=[o.name for o in objs], profile="roblox")
    with open(os.path.join(OUT_DIR, "qa_report.json"), "w", encoding="utf-8") as f:
        json.dump(qa_res, f, indent=2)

    export_roblox_editable_json(objs, os.path.join(OUT_DIR, "glove_mesh_v2.json"))

    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obj_l

    bpy.ops.export_scene.gltf(
        filepath=os.path.join(OUT_DIR, "ProBoxingGlove_R.glb"),
        use_selection=True,
        export_format='GLB',
        export_apply=True,
        export_vertex_color='ACTIVE',
        export_all_vertex_colors=False,
    )
    bpy.ops.export_scene.fbx(
        filepath=os.path.join(OUT_DIR, "ProBoxingGlove_R.fbx"),
        use_selection=True,
        object_types={'MESH'},
        global_scale=1.0,
        apply_unit_scale=True,
        apply_scale_options='FBX_SCALE_UNITS',
        axis_forward='-Z',
        axis_up='Y',
        bake_space_transform=True,
        use_mesh_modifiers=True,
        mesh_smooth_type='FACE',
        use_triangles=True,
        colors_type='SRGB',
        add_leaf_bones=False,
        bake_anim=False,
    )
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT_DIR, "ProBoxingGlove_R.blend"))
    setup_studio_render(objs)


if __name__ == "__main__":
    main()
