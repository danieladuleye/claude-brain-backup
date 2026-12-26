"""
Hand-Drawn Painterly 2D Roblox Classic Clothing Generator (Official 585x559 RGBA PNGs)
+ Live Studio EditableImage Face-Tile Exporter (`ClothingTextureData.luau`)
+ Multi-Skin-Tone Visual QA Sheet!

Produces:
  1. BoxingTrunks_Red_585x559.png   (Oxblood satin boxing trunks, 5-rib gold-piped waistband, woven emblem patch, side racing stripe & V-slit cutout + cast shadow, boxing ankle socks/boots)
  2. BoxingTrunks_Blue_585x559.png  (Heritage Navy satin boxing trunks for Sparring Partner / Blue Corner)
  3. SportsBra_Female_585x559.png   (Scoop-neck matte performance sports bra + exact mirrored Y-racerback straps across Torso UP <-> Torso B, elastic ribbed underband, skin-cast AO, subtle toned midriff)
  4. MuscularTorso_Male_585x559.png (Universal skin-tone-adaptive anatomical muscle painting: pecs, clavicles, serratus, staggered 6-pack abs, obliques, traps, scapulae, lats, spine, deltoid/bicep glaze)
  5. ClothingTextureData.luau       (Compact lossless-zlib/RLE or downsampled crisp RGBA face tiles for live EditableImage Decal projection in unsaved Place1!)
  6. clothing_qa_sheet.png          (Visual QA showing all 4 sheets + Pale/Tan/Dark/Espresso skin compositing check!)
"""
import os, math, struct, base64
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT_DIR = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2\clothing_2d"
os.makedirs(OUT_DIR, exist_ok=True)

W, H = 585, 559

# Verified official Roblox 585x559 Classic Clothing Face Rectangles (x, y, w, h)
RECTS = {
    "T_UP":   (231,   8, 128,  64),
    "T_R":    (165,  74,  64, 128),
    "T_F":    (231,  74, 128, 128),
    "T_L":    (361,  74,  64, 128),
    "T_B":    (427,  74, 128, 128),
    "T_DN":   (231, 204, 128,  64),

    "RL_UP":  (217, 289,  64,  64),
    "RL_L":   ( 19, 355,  64, 128),  # inner
    "RL_B":   ( 85, 355,  64, 128),  # back
    "RL_R":   (151, 355,  64, 128),  # outer (stripe + V-slit!)
    "RL_F":   (217, 355,  64, 128),  # front
    "RL_DN":  (217, 485,  64,  64),

    "LL_UP":  (308, 289,  64,  64),
    "LL_F":   (308, 355,  64, 128),  # front
    "LL_L":   (374, 355,  64, 128),  # outer (stripe + V-slit!)
    "LL_B":   (440, 355,  64, 128),  # back
    "LL_R":   (506, 355,  64, 128),  # inner
    "LL_DN":  (308, 485,  64,  64),
}

# Universal Skin-Agnostic Glaze Colors (warm terracotta-chocolate shadows, warm champagne sweat highlights)
SHAD_RGB = np.array([36.0, 9.0, 7.0])
DEEP_RGB = np.array([22.0, 5.0, 4.0])
SSS_RGB  = np.array([130.0, 34.0, 18.0])
SPEC_RGB = np.array([255.0, 242.0, 224.0])
GLINT_RGB = np.array([255.0, 250.0, 240.0])


def new_canvas():
    return np.zeros((H, W, 4), dtype=np.float32)  # RGBA in [0..255]


def over_blend(canvas, mask_alpha, rgb):
    """Straight-alpha Porter-Duff Source-Over blend of a soft brush stroke onto float32 canvas."""
    a_s = np.clip(mask_alpha, 0.0, 1.0)[..., None]
    a_d = canvas[..., 3:4] / 255.0
    a_out = a_s + a_d * (1.0 - a_s)
    safe = np.maximum(a_out, 1e-6)
    c_s = np.asarray(rgb, dtype=np.float32)[None, None, :]
    c_out = (c_s * a_s + canvas[..., :3] * a_d * (1.0 - a_s)) / safe
    canvas[..., :3] = np.where(a_out > 1e-5, c_out, canvas[..., :3])
    canvas[..., 3:4] = a_out * 255.0


def paint_gaussian_blob(canvas, cx, cy, rx, ry, angle_deg, alpha_peak, rgb, power=2.0, clip_rect=None):
    """Paints a smooth painterly rotated elliptical brush glaze."""
    x0, y0, w, h = clip_rect if clip_rect else (0, 0, W, H)
    yy, xx = np.mgrid[y0:y0+h, x0:x0+w].astype(np.float32)
    dx = xx - cx
    dy = yy - cy
    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    ux = (dx * ca + dy * sa) / max(rx, 0.5)
    uy = (-dx * sa + dy * ca) / max(ry, 0.5)
    r2 = ux * ux + uy * uy
    m = np.exp(-0.85 * (r2 ** (power * 0.5))) * alpha_peak
    m = np.where(r2 < 5.5, m, 0.0)
    sub = canvas[y0:y0+h, x0:x0+w]
    over_blend(sub, m, rgb)


def paint_stroke_curve(canvas, pts, width, alpha_peak, rgb, soft=0.65, clip_rect=None):
    """Paints a smooth tapered hand-drawn stroke along polyline `pts`."""
    x0, y0, w, h = clip_rect if clip_rect else (0, 0, W, H)
    yy, xx = np.mgrid[y0:y0+h, x0:x0+w].astype(np.float32)
    min_d = np.full((h, w), 1e6, dtype=np.float32)
    t_best = np.zeros((h, w), dtype=np.float32)
    n_seg = len(pts) - 1
    for i in range(n_seg):
        p0x, p0y = pts[i]
        p1x, p1y = pts[i + 1]
        vx, vy = p1x - p0x, p1y - p0y
        l2 = max(vx * vx + vy * vy, 1e-5)
        proj = np.clip(((xx - p0x) * vx + (yy - p0y) * vy) / l2, 0.0, 1.0)
        qx = p0x + proj * vx
        qy = p0y + proj * vy
        d = np.sqrt((xx - qx) ** 2 + (yy - qy) ** 2)
        t_cur = (i + proj) / max(n_seg, 1)
        better = d < min_d
        min_d = np.where(better, d, min_d)
        t_best = np.where(better, t_cur, t_best)
    # Taper tips smoothly
    taper = np.maximum(np.sin(np.clip(t_best, 0.0, 1.0) * math.pi), 0.0) ** 0.45
    hw = np.maximum(width * (0.45 + 0.55 * taper), 0.6)
    m = np.exp(-((min_d / hw) ** (2.0 / max(soft, 0.25)))) * alpha_peak * (0.35 + 0.65 * taper)
    m = np.where(min_d < hw * 2.8, m, 0.0)
    sub = canvas[y0:y0+h, x0:x0+w]
    over_blend(sub, m, rgb)


def add_gutter_bleed(canvas):
    """1px gutter bleed across adjacent opaque panels to prevent mipmap seam cracks."""
    # Torso ring horizontal gutters: 228|229,230|231 ; 358|359,360|361 ; 424|425,426|427
    for gx_l, gx_r in [(228, 231), (358, 361), (424, 427)]:
        canvas[74:202, gx_l + 1] = canvas[74:202, gx_l]
        canvas[74:202, gx_r - 1] = canvas[74:202, gx_r]
    # Torso vertical gutters (UP <-> F, F <-> DOWN)
    canvas[72, 231:359] = canvas[71, 231:359]
    canvas[73, 231:359] = canvas[74, 231:359]
    canvas[202, 231:359] = canvas[201, 231:359]
    canvas[203, 231:359] = canvas[204, 231:359]
    # Right limb gutters: 82|83,84|85 ; 148|149,150|151 ; 214|215,216|217
    for gx_l, gx_r in [(82, 85), (148, 151), (214, 217), (371, 374), (437, 440), (503, 506)]:
        canvas[355:483, gx_l + 1] = canvas[355:483, gx_l]
        canvas[355:483, gx_r - 1] = canvas[355:483, gx_r]
    # Limb vertical caps
    for x0 in (217, 308):
        canvas[353, x0:x0+64] = canvas[352, x0:x0+64]
        canvas[354, x0:x0+64] = canvas[355, x0:x0+64]
        canvas[483, x0:x0+64] = canvas[482, x0:x0+64]
        canvas[484, x0:x0+64] = canvas[485, x0:x0+64]


def dilate_alpha_rgb(img_u8, passes=2):
    """Copies nearest opaque fabric RGB into adjacent alpha=0 pixels to eliminate dark mipmap halos."""
    arr = img_u8.copy()
    for _ in range(passes):
        a = arr[..., 3]
        empty = a == 0
        rgb_acc = np.zeros((H, W, 3), dtype=np.float32)
        cnt = np.zeros((H, W), dtype=np.float32)
        for dy, dx in [(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]:
            shifted_a = np.roll(np.roll(a, dy, axis=0), dx, axis=1)
            shifted_rgb = np.roll(np.roll(arr[..., :3], dy, axis=0), dx, axis=1)
            valid = (shifted_a > 12).astype(np.float32)
            rgb_acc += shifted_rgb * valid[..., None]
            cnt += valid
        fill = empty & (cnt > 0)
        for c in range(3):
            arr[..., c] = np.where(fill, np.clip(rgb_acc[..., c] / np.maximum(cnt, 1.0), 0, 255), arr[..., c])
    return arr


# =============================================================================
# 1. HAND-DRAWN MALE SHIRTLESS MUSCULAR TORSO (Skin-Tone Adaptive Glaze!)
# =============================================================================
def build_muscular_torso():
    c = new_canvas()
    # --- TORSO FRONT (231..358, cx=295, y=74..161) ---
    tf = RECTS["T_F"]
    cx = 295.0

    # Subtle ambient torso side rounding shadow so blocky torso reads cylindrical & athletic
    paint_gaussian_blob(c, 234, 118, 12, 48, 0, 0.24, SHAD_RGB, clip_rect=tf)
    paint_gaussian_blob(c, 356, 118, 12, 48, 0, 0.24, SHAD_RGB, clip_rect=tf)

    # Suprasternal neck hollow + collarbones (y=75..86)
    paint_gaussian_blob(c, cx, 79, 8, 5, 0, 0.34, DEEP_RGB, clip_rect=tf)
    for s in (-1, 1):
        # Collarbone bright ridge + shadow tuck underneath
        paint_stroke_curve(c, [(cx + s*9, 82), (cx + s*28, 79.5), (cx + s*49, 79)], 2.1, 0.24, SPEC_RGB, clip_rect=tf)
        paint_stroke_curve(c, [(cx + s*10, 84.5), (cx + s*28, 82.5), (cx + s*46, 82)], 2.4, 0.26, SHAD_RGB, clip_rect=tf)
        # Upper trap slope near neck
        paint_gaussian_blob(c, cx + s*28, 75.5, 16, 4.5, s*8, 0.16, SPEC_RGB, clip_rect=tf)

    # Pectoralis Major slabs (y=87..119) — sculpted planes, crisp under-pec AO, sternum valley, sweat glints
    paint_stroke_curve(c, [(cx, 88), (cx, 102), (cx, 116)], 3.2, 0.34, DEEP_RGB, clip_rect=tf)
    for s in (-1, 1):
        # Upper-mid pec lit dome + warm gym-light sheen
        paint_gaussian_blob(c, cx + s*28, 97, 21, 10.5, s*-6, 0.21, SPEC_RGB, clip_rect=tf)
        paint_gaussian_blob(c, cx + s*25, 94, 10, 4.5, s*-8, 0.24, GLINT_RGB, clip_rect=tf)
        # Subtle warm SSS mid-transition along lower pec
        paint_stroke_curve(c, [(cx + s*8, 113), (cx + s*28, 115), (cx + s*49, 109)], 4.5, 0.09, SSS_RGB, clip_rect=tf)
        # Crisp sculptural under-pec shelf AO + curving outer pec-delt groove!
        paint_stroke_curve(c, [(cx + s*5, 115.5), (cx + s*26, 117.5), (cx + s*47, 112), (cx + s*55, 96)], 2.6, 0.44, DEEP_RGB, soft=0.55, clip_rect=tf)
        paint_stroke_curve(c, [(cx + s*6, 118.5), (cx + s*27, 120.0), (cx + s*47, 115)], 4.2, 0.22, SHAD_RGB, clip_rect=tf)
        # Anterior deltoid sweep at outer upper corners
        paint_gaussian_blob(c, cx + s*56, 88, 8, 12, s*12, 0.18, SPEC_RGB, clip_rect=tf)

    # Serratus Anterior (boxer's ribs, y=120..146 on outer front ribcage)
    for s in (-1, 1):
        for k, ry_pos in enumerate([124, 132, 140]):
            ox = cx + s * (49 - k * 2)
            paint_stroke_curve(c, [(ox + s*8, ry_pos - 3), (ox, ry_pos), (ox - s*7, ry_pos + 3)], 2.1, 0.17, SPEC_RGB, clip_rect=tf)
            paint_stroke_curve(c, [(ox + s*8, ry_pos), (ox, ry_pos + 2.8), (ox - s*7, ry_pos + 5.5)], 1.8, 0.26, SHAD_RGB, clip_rect=tf)

    # Rectus Abdominis (staggered anatomical 6-pack, y=121..160 — strictly fades by y=162!)
    # Linea alba center valley & semilunaris curved outer borders
    paint_stroke_curve(c, [(cx, 120), (cx, 140), (cx, 158)], 2.4, 0.30, SHAD_RGB, clip_rect=tf)
    for s in (-1, 1):
        paint_stroke_curve(c, [(cx + s*29, 120), (cx + s*31, 136), (cx + s*28, 154), (cx + s*24, 160)], 3.0, 0.28, SHAD_RGB, clip_rect=tf)

    # 3 ab rows per side with natural 1.5px organic asymmetry (not a rigid grid!)
    ab_rows = [
        (-1, [(126.5, 13.0, 5.2, 0.20), (140.5, 14.2, 5.6, 0.24), (154.0, 12.8, 4.8, 0.18)]),
        ( 1, [(128.0, 13.0, 5.2, 0.20), (142.0, 14.2, 5.6, 0.24), (155.0, 12.8, 4.8, 0.18)]),
    ]
    for s, rows in ab_rows:
        for (ay, aw, ah, sp) in rows:
            ax = cx + s * 14.5
            # Top-lit convex ab dome highlight
            paint_gaussian_blob(c, ax, ay - 1.4, aw * 0.78, ah * 0.65, s * -4, sp, SPEC_RGB, clip_rect=tf)
            paint_gaussian_blob(c, ax - s*1.5, ay - 2.3, aw * 0.35, ah * 0.32, 0, sp * 0.9, GLINT_RGB, clip_rect=tf)
            # Crisp tendinous intersection groove beneath each ab
            paint_stroke_curve(c, [(cx + s*3, ay + ah * 0.72), (ax, ay + ah * 0.92), (cx + s*26, ay + ah * 0.65)], 1.9, 0.35, DEEP_RGB, soft=0.55, clip_rect=tf)

    # Subtle navel pit at (cx, 156)
    paint_gaussian_blob(c, cx, 156.5, 2.5, 3.2, 0, 0.34, DEEP_RGB, clip_rect=tf)

    # External Obliques (athletic V-taper pads flanking abs)
    for s in (-1, 1):
        paint_gaussian_blob(c, cx + s*40, 147, 9, 13, s * -16, 0.17, SPEC_RGB, clip_rect=tf)
        paint_stroke_curve(c, [(cx + s*48, 144), (cx + s*42, 155), (cx + s*35, 161)], 2.8, 0.28, SHAD_RGB, clip_rect=tf)

    # --- TORSO SIDES (Torso R: 165..228, Torso L: 361..424) — Seamless serratus + lat wrap! ---
    for rname, side_dir in [("T_R", -1), ("T_L", 1)]:
        rc = RECTS[rname]
        rx0, ry0, rw, rh = rc
        # Front edge meets T_F, back edge meets T_B
        front_x = rx0 + rw - 1 if side_dir == -1 else rx0
        back_x  = rx0 if side_dir == -1 else rx0 + rw - 1
        mid_x   = rx0 + rw * 0.5
        # Underarm hollow shadow at top
        paint_gaussian_blob(c, mid_x, 86, 18, 12, 0, 0.30, SHAD_RGB, clip_rect=rc)
        # Lat bulge curving from back edge forward
        paint_gaussian_blob(c, 0.65 * back_x + 0.35 * front_x, 114, 16, 22, side_dir * 10, 0.19, SPEC_RGB, clip_rect=rc)
        # Serratus fingers wrapping across from front edge
        for k, ry_pos in enumerate([123, 131, 139]):
            paint_stroke_curve(c, [(front_x, ry_pos - 2), (mid_x, ry_pos + 1)], 2.2, 0.16, SPEC_RGB, clip_rect=rc)
            paint_stroke_curve(c, [(front_x, ry_pos + 1), (mid_x, ry_pos + 3.5)], 1.9, 0.24, SHAD_RGB, clip_rect=rc)
        # Lateral oblique pad
        paint_gaussian_blob(c, mid_x, 149, 16, 11, 0, 0.16, SPEC_RGB, clip_rect=rc)

    # --- TORSO BACK (427..554, cx=491, y=74..161) — Traps, scapulae, V-taper lats, spine furrow ---
    tb = RECTS["T_B"]
    bx = 491.0
    paint_gaussian_blob(c, 430, 118, 12, 48, 0, 0.22, SHAD_RGB, clip_rect=tb)
    paint_gaussian_blob(c, 552, 118, 12, 48, 0, 0.22, SHAD_RGB, clip_rect=tb)
    # Deep central spine valley
    paint_stroke_curve(c, [(bx, 80), (bx, 122), (bx, 159)], 3.4, 0.36, DEEP_RGB, clip_rect=tb)
    for s in (-1, 1):
        # Upper trapezius diamond highlight + border groove
        paint_gaussian_blob(c, bx + s*16, 86, 15, 9, s * 18, 0.21, SPEC_RGB, clip_rect=tb)
        paint_stroke_curve(c, [(bx + s*4, 108), (bx + s*22, 96), (bx + s*38, 84)], 2.4, 0.28, SHAD_RGB, clip_rect=tb)
        # Sculpted scapulae / rear delt ridge
        paint_gaussian_blob(c, bx + s*34, 101, 16, 11, s * -16, 0.20, SPEC_RGB, clip_rect=tb)
        paint_stroke_curve(c, [(bx + s*14, 114), (bx + s*36, 116), (bx + s*54, 104)], 2.5, 0.34, DEEP_RGB, clip_rect=tb)
        # Broad Latissimus Dorsi V-taper wing
        paint_gaussian_blob(c, bx + s*44, 124, 16, 18, s * 22, 0.22, SPEC_RGB, clip_rect=tb)
        paint_stroke_curve(c, [(bx + s*22, 144), (bx + s*40, 134), (bx + s*56, 118)], 2.8, 0.28, SHAD_RGB, clip_rect=tb)
        # Twin lower-back erector spinae columns ("Christmas tree" base)
        paint_gaussian_blob(c, bx + s*10, 144, 6.5, 14, 0, 0.19, SPEC_RGB, clip_rect=tb)

    # --- TORSO UP (231..358, y=8..71) — Trapezius shoulder cap highlights ---
    tu = RECTS["T_UP"]
    for s in (-1, 1):
        paint_gaussian_blob(c, 295 + s*36, 42, 22, 16, s * -10, 0.16, SPEC_RGB, clip_rect=tu)
        paint_gaussian_blob(c, 295 + s*24, 24, 14, 10, 0, 0.18, SHAD_RGB, clip_rect=tu)

    # --- ARMS (UpperArm y=355..414 only! Subtle deltoid cap + bicep/tricep definition) ---
    for rname, kind in [("RL_R","OUT"),("RL_F","FRT"),("RL_B","BCK"),("LL_L","OUT"),("LL_F","FRT"),("LL_B","BCK")]:
        rc = RECTS[rname]
        ax0, ay0, aw, ah = rc
        acx = ax0 + aw * 0.5
        if kind == "OUT":
            # Teardrop lateral deltoid cap + V-insertion shadow!
            paint_gaussian_blob(c, acx, 376, 18, 16, 0, 0.20, SPEC_RGB, clip_rect=rc)
            paint_stroke_curve(c, [(ax0 + 8, 386), (acx, 396), (ax0 + aw - 8, 386)], 2.5, 0.30, SHAD_RGB, clip_rect=rc)
        elif kind == "FRT":
            # Anterior delt + bicep dome peak
            paint_gaussian_blob(c, acx, 372, 16, 12, 0, 0.16, SPEC_RGB, clip_rect=rc)
            paint_gaussian_blob(c, acx, 396, 14, 12, 0, 0.20, SPEC_RGB, clip_rect=rc)
            paint_stroke_curve(c, [(ax0 + 12, 408), (acx, 411), (ax0 + aw - 12, 408)], 2.2, 0.24, SHAD_RGB, clip_rect=rc)
        elif kind == "BCK":
            # Horseshoe tricep highlight + central tendon groove
            paint_gaussian_blob(c, acx - 10, 390, 8, 14, 12, 0.17, SPEC_RGB, clip_rect=rc)
            paint_gaussian_blob(c, acx + 10, 390, 8, 14, -12, 0.17, SPEC_RGB, clip_rect=rc)
            paint_stroke_curve(c, [(acx, 380), (acx, 404)], 2.2, 0.26, SHAD_RGB, clip_rect=rc)

    # Strictly feather Torso alpha to 0 by y=162 so Pants waistband stays 100% pure!
    for y in range(156, 164):
        fade = max(0.0, 1.0 - (y - 156) / 7.0)
        c[y, 160:560, 3] *= fade
    c[164:270, :, :] = 0.0
    # Strictly fade Arms above elbow (y=414)
    for y in range(408, 416):
        fade = max(0.0, 1.0 - (y - 408) / 7.0)
        c[y, :, 3] *= fade
    c[416:, :, :] = 0.0

    add_gutter_bleed(c)
    out = np.clip(np.round(c), 0, 255).astype(np.uint8)
    return out


# =============================================================================
# 2. HAND-DRAWN FEMALE ATHLETIC SPORTS BRA (`Shirt` Template, Exact Racerback!)
# =============================================================================
def build_sports_bra(accent_primary=(158, 24, 34), accent_trim=(236, 224, 202)):
    c = new_canvas()
    base = np.array(accent_primary, dtype=np.float32)
    dark = np.clip(base * 0.56, 8, 255)
    hi   = np.clip(base * 1.28 + 18, 0, 255)
    trim = np.array(accent_trim, dtype=np.float32)
    trim_sh = np.clip(trim * 0.72, 0, 255)

    # Helper to draw smooth matte-jersey shaded cloth inside a boolean mask on a face rect
    def fill_bra_fabric(rect, mask, band_y0=124, band_y1=136):
        x0, y0, w, h = rect
        yy, xx = np.mgrid[y0:y0+h, x0:x0+w].astype(np.float32)
        # Soft vertical cylindrical lighting + micro-knit matte weave noise
        u = (xx - (x0 + w * 0.5)) / max(w * 0.5, 1.0)
        v = (yy - y0) / max(h, 1.0)
        knit = ((np.sin(xx * 2.4) * np.sin(yy * 2.4)) * 2.5 + np.sin(yy * 0.9) * 2.0)
        shade = 0.84 + 0.24 * np.cos(u * math.pi * 0.45) - 0.14 * (v - 0.3)
        rgb = np.clip(base[None, None, :] * shade[..., None] + knit[..., None], 0, 255)

        # Ribbed elastic underband (y = 124..136) with 2px contrast accent stripe at y=124..125
        in_band = (yy >= band_y0) & (yy <= band_y1)
        rib = 0.86 + 0.16 * (0.5 + 0.5 * np.sin(xx * 1.57))
        band_rgb = np.clip(base[None, None, :] * 0.78 * rib[..., None], 0, 255)
        rgb = np.where(in_band[..., None], band_rgb, rgb)
        in_pipe = ((yy >= band_y0) & (yy <= band_y0 + 1.5)) | ((yy >= band_y1 - 1.5) & (yy <= band_y1))
        pipe_shade = 0.88 + 0.12 * np.cos(u * math.pi * 0.4)
        rgb = np.where(in_pipe[..., None], np.clip(trim[None, None, :] * pipe_shade[..., None], 0, 255), rgb)

        sub = c[y0:y0+h, x0:x0+w]
        a_m = np.clip(mask, 0.0, 1.0)[..., None] * 255.0
        sub[..., :3] = np.where(a_m > 1.0, rgb, sub[..., :3])
        sub[..., 3:4] = np.maximum(sub[..., 3:4], a_m)

    # --- A. TORSO FRONT (231..358, cx=295, y=74..136) ---
    tf = RECTS["T_F"]
    x0, y0, w, h = tf
    yy, xx = np.mgrid[y0:y0+h, x0:x0+w].astype(np.float32)
    cx = 295.0
    # Scoop neckline cutout (dips cleanly to y=96 at cx, meets straps x=247..266 and x=324..343 at y=74)
    # Use smooth super-parabola centered at cx=295 with half-width 29 (x=266..324)
    neck_u = (xx - cx) / 29.0
    neck_y = 96.0 - 22.0 * np.clip(neck_u * neck_u, 0.0, 1.5)
    # Armhole cutouts curving smoothly from (247, 74) -> (231, 100) and (343, 74) -> (358, 100)
    arm_l_y = 74.0 + 26.0 * np.clip((247.0 - xx) / 16.0, 0.0, 1.0) ** 1.35
    arm_r_y = 74.0 + 26.0 * np.clip((xx - 343.0) / 15.0, 0.0, 1.0) ** 1.35
    top_bound = np.maximum(np.where(np.abs(xx - cx) < 29.0, neck_y, 74.0), np.maximum(arm_l_y, arm_r_y))
    # Anti-aliased cloth mask
    mask_f = np.clip(yy - top_bound + 0.5, 0.0, 1.0) * np.clip(136.5 - yy, 0.0, 1.0)
    fill_bra_fabric(tf, mask_f)

    # Subtle matte compression shading, bust contour highlights, diagonal strap tension folds & flatlock stitch
    for s in (-1, 1):
        # Sculpted athletic bust highlight dome (soft, condensed slightly for Woman torso stretch!)
        paint_gaussian_blob(c, cx + s*22, 109, 16, 8.5, s * -8, 0.22, hi, clip_rect=tf)
        # Curved under-bust support shadow right above elastic underband
        paint_stroke_curve(c, [(cx + s*6, 121), (cx + s*23, 122.5), (cx + s*44, 118)], 2.8, 0.42, dark, clip_rect=tf)
        # Diagonal tension fold creases radiating up toward straps
        paint_stroke_curve(c, [(cx + s*36, 114), (cx + s*39, 98), (cx + s*38, 82)], 1.6, 0.24, dark, clip_rect=tf)
        paint_stroke_curve(c, [(cx + s*33, 112), (cx + s*36, 97), (cx + s*35, 82)], 1.3, 0.16, hi, clip_rect=tf)
        # Crisp contrast trim edge along scoop neck & armhole
        paint_stroke_curve(c, [(cx + s*29, 75), (cx + s*22, 87), (cx + s*11, 95), (cx, 97)], 1.6, 0.85, trim, soft=0.35, clip_rect=tf)
        paint_stroke_curve(c, [(cx + s*48, 75), (cx + s*56, 90), (cx + s*63, 101)], 1.6, 0.85, trim, soft=0.35, clip_rect=tf)

    # Center sternum subtle compression dip & small crisp embroidered chest emblem on band (y=127..133)
    paint_gaussian_blob(c, cx, 111, 5.5, 8.0, 0, 0.28, dark, clip_rect=tf)
    c[128:133, 286:304, :3] = trim
    c[129:132, 288:302, :3] = base * 0.7
    c[128:133, 286:304, 3] = 255.0

    # --- B. TORSO SIDES (Torso R: 165..228, Torso L: 361..424 — y=100..136 clean seamless side band!) ---
    for rname in ("T_R", "T_L"):
        rc = RECTS[rname]
        rx0, ry0, rw, rh = rc
        ryy, rxx = np.mgrid[ry0:ry0+rh, rx0:rx0+rw].astype(np.float32)
        mask_s = np.clip(ryy - 99.5, 0.0, 1.0) * np.clip(136.5 - ryy, 0.0, 1.0)
        fill_bra_fabric(rc, mask_s)
        # Top armhole trim along y=100..101
        c[100:102, rx0:rx0+rw, :3] = trim
        c[100:102, rx0:rx0+rw, 3] = 255.0
        # Soft side-rib tension shadow
        paint_gaussian_blob(c, rx0 + rw * 0.5, 114, 22, 9, 0, 0.22, dark, clip_rect=rc)

    # --- C. TORSO UP (231..358, y=8..71 — Solid Straps x=247..266 and x=324..343!) ---
    tu = RECTS["T_UP"]
    ux0, uy0, uw, uh = tu
    uyy, uxx = np.mgrid[uy0:uy0+uh, ux0:ux0+uw].astype(np.float32)
    strap_l = (uxx >= 247) & (uxx <= 266)
    strap_r = (uxx >= 324) & (uxx <= 343)
    mask_u = (strap_l | strap_r).astype(np.float32)
    fill_bra_fabric(tu, mask_u, band_y0=999, band_y1=999)
    # Trim edges along both sides of each shoulder strap
    for sx in (247, 248, 265, 266, 324, 325, 342, 343):
        c[8:72, sx, :3] = trim
        c[8:72, sx, 3] = 255.0

    # --- D. TORSO BACK (427..554, cx=491, y=74..136 — EXACT MIRRORED Y-RACERBACK!) ---
    # Verified mirror formula: back_x = 785 - up_x -> straps enter y=74 at x=442..461 & x=519..538!
    tb = RECTS["T_B"]
    bx0, by0, bw, bh = tb
    byy, bxx = np.mgrid[by0:by0+bh, bx0:bx0+bw].astype(np.float32)
    bcx = 491.0
    # Smooth Y-racerback strap geometry:
    # From y=74 (strap centers at 451.5 and 528.5, half-width 9.5) converging inward to spine center 491 at y=104 (half-width 13),
    # then flaring out into full back band y=114..136!
    t_rb = np.clip((byy - 74.0) / 30.0, 0.0, 1.0)
    t_s = t_rb * t_rb * (3.0 - 2.0 * t_rb)
    center_l = 451.5 * (1.0 - t_s) + 491.0 * t_s
    center_r = 528.5 * (1.0 - t_s) + 491.0 * t_s
    half_w = 9.5 * (1.0 - t_s) + 13.5 * t_s
    in_strap_l = np.clip(half_w - np.abs(bxx - center_l) + 0.6, 0.0, 1.0)
    in_strap_r = np.clip(half_w - np.abs(bxx - center_r) + 0.6, 0.0, 1.0)
    # Lower back band curving smoothly from side edges (y=100) into racerback junction (y=114)
    side_dist = np.abs(bxx - bcx) / 64.0
    band_top_b = 114.0 - 14.0 * (side_dist ** 1.6)
    in_back_band = np.clip(byy - band_top_b + 0.5, 0.0, 1.0)
    mask_b = np.maximum(np.maximum(in_strap_l, in_strap_r), in_back_band) * np.clip(136.5 - byy, 0.0, 1.0)
    fill_bra_fabric(tb, mask_b)

    # Crisp piping outline along racerback straps & shoulder-blade cutouts
    for s in (-1, 1):
        # Inner neck edge + outer blade edge of Y-strap
        paint_stroke_curve(c, [(bcx + s*30, 75), (bcx + s*21, 86), (bcx + s*9, 95), (bcx, 97)], 1.5, 0.85, trim, soft=0.35, clip_rect=tb)
        paint_stroke_curve(c, [(bcx + s*49, 75), (bcx + s*34, 92), (bcx + s*16, 108), (bcx + s*44, 104), (bcx + s*63, 100)], 1.5, 0.85, trim, soft=0.35, clip_rect=tb)
    paint_gaussian_blob(c, bcx, 106, 9, 10, 0, 0.25, hi, clip_rect=tb)

    # --- E. WARM SKIN-CAST AO & SUBTLE ATHLETIC SKIN TONING (Fades strictly to 0 by y=158!) ---
    # Under-band skin shadow across all 4 torso faces (y=137..140)
    for rname in ("T_F", "T_R", "T_L", "T_B"):
        rx0, ry0, rw, rh = RECTS[rname]
        for k, a_sh in enumerate([0.32, 0.20, 0.09]):
            over_blend(c[137+k:138+k, rx0:rx0+rw], np.ones((1, rw), dtype=np.float32) * a_sh, SHAD_RGB)
    # Subtle toned collarbone + athletic midriff definition on front (y=77..92 & y=141..155)
    for s in (-1, 1):
        paint_stroke_curve(c, [(cx + s*9, 82), (cx + s*22, 80)], 1.6, 0.18, SPEC_RGB, clip_rect=tf)
        paint_stroke_curve(c, [(cx + s*10, 84.5), (cx + s*22, 82.5)], 1.8, 0.18, SHAD_RGB, clip_rect=tf)
        # Subtle toned midriff oblique lines (clean, athletic, NOT heavy bodybuilder blocks)
        paint_stroke_curve(c, [(cx + s*26, 141), (cx + s*24, 154)], 2.2, 0.16, SHAD_RGB, clip_rect=tf)
        paint_gaussian_blob(c, cx + s*12, 147, 10, 5.5, 0, 0.12, SPEC_RGB, clip_rect=tf)
    paint_stroke_curve(c, [(cx, 141), (cx, 155)], 1.8, 0.15, SHAD_RGB, clip_rect=tf)

    # Zero everything below y=158 so Pants waistband stays pure!
    for y in range(153, 159):
        c[y, 160:560, 3] *= max(0.0, 1.0 - (y - 153) / 5.0)
    c[159:, :, :] = 0.0

    add_gutter_bleed(c)
    out = np.clip(np.round(c), 0, 255).astype(np.uint8)
    return dilate_alpha_rgb(out, passes=2)


# =============================================================================
# 3. HAND-DRAWN CLASSIC PRO SATIN BOXING TRUNKS (`Pants` Template)
# =============================================================================
def build_boxing_trunks(theme="Red"):
    c = new_canvas()
    if theme == "Red":
        # Championship Oxblood Satin + Cream/Gold piping
        c_deep = np.array([62.0,  9.0, 14.0])
        c_mid  = np.array([148.0, 22.0, 28.0])
        c_hi   = np.array([204.0, 44.0, 48.0])
        c_spec = np.array([242.0, 118.0, 112.0])
        c_trim = np.array([232.0, 214.0, 178.0])  # vintage champagne gold-cream
        c_wb   = np.array([28.0, 28.0, 34.0])     # charcoal-black ribbed waistband
        c_wb_h = np.array([56.0, 56.0, 66.0])
        c_boot = np.array([34.0, 34.0, 40.0])
    else:
        # Heritage Navy Satin + Cream/Silver piping
        c_deep = np.array([12.0, 24.0, 52.0])
        c_mid  = np.array([28.0, 56.0, 108.0])
        c_hi   = np.array([52.0, 92.0, 156.0])
        c_spec = np.array([138.0, 176.0, 224.0])
        c_trim = np.array([232.0, 228.0, 218.0])
        c_wb   = np.array([22.0, 26.0, 36.0])
        c_wb_h = np.array([48.0, 56.0, 74.0])
        c_boot = np.array([28.0, 32.0, 42.0])

    def satin_ramp(val):
        """Maps scalar satin intensity [0..1] across 4 rich color stops."""
        v = np.clip(val, 0.0, 1.0)[..., None]
        col = np.where(v < 0.45,
            c_deep + (c_mid - c_deep) * (v / 0.45),
            np.where(v < 0.80,
                c_mid + (c_hi - c_mid) * ((v - 0.45) / 0.35),
                c_hi + (c_spec - c_hi) * ((v - 0.80) / 0.20)
            )
        )
        return np.clip(col, 0, 255)

    def fill_satin_rect(rect, y_start, y_end, phase_seed=0.0, darken=0.0):
        x0, y0, w, h = rect
        y1 = max(y0, y_start); y2 = min(y0 + h, y_end)
        if y2 <= y1: return
        yy, xx = np.mgrid[y1:y2, x0:x0+w].astype(np.float32)
        u = (xx - x0) / max(w, 1.0)
        v = (yy - y1) / max(y2 - y1, 1.0)
        # Anisotropic diagonal satin drape waves + silk micro-weave!
        wave1 = np.sin(u * math.pi * 4.5 + v * 1.4 + phase_seed) * 0.16
        wave2 = np.sin(u * math.pi * 9.0 - v * 2.2 + phase_seed * 1.7) * 0.08
        cyl   = np.sin(u * math.pi) * 0.14
        weave = np.sin(xx * 2.8) * np.cos(yy * 2.8) * 0.018
        val = 0.50 + wave1 + wave2 + cyl + weave - darken
        # Specular crease ribbon highlight
        ribbon = np.exp(-((np.sin(u * math.pi * 3.0 + v * 0.9 + phase_seed) - 0.75) / 0.22) ** 2) * 0.22
        rgb = satin_ramp(val + ribbon)
        c[y1:y2, x0:x0+w, :3] = rgb
        c[y1:y2, x0:x0+w, 3] = 255.0

    # --- A. TORSO WAISTBAND (y=160..186, 26px tall) & PELVIS SATIN (y=187..201) ---
    for idx, rname in enumerate(["T_R", "T_F", "T_L", "T_B"]):
        rc = RECTS[rname]
        x0, y0, w, h = rc
        # Skin-cast drop shadow directly above waistband (y=157..159)
        for k, a_sh in enumerate([0.10, 0.22, 0.34]):
            over_blend(c[157+k:158+k, x0:x0+w], np.ones((1, w), dtype=np.float32) * a_sh, SHAD_RGB)

        # 5-channel sewn gathered elastic waistband (y=160..186)
        yy, xx = np.mgrid[160:187, x0:x0+w].astype(np.float32)
        # 5 horizontal stitched elastic channels (~4.6px pitch) + vertical gather ripples!
        ch_phase = ((yy - 162.0) % 4.6) / 4.6
        puff = np.sin(ch_phase * math.pi) ** 0.75
        gather = 0.5 + 0.5 * np.sin(xx * 0.85 + np.sin(xx * 0.23) * 2.0)
        wb_t = np.clip(0.25 + 0.55 * puff + 0.20 * gather, 0.0, 1.0)[..., None]
        wb_rgb = c_wb * (1.0 - wb_t) + c_wb_h * wb_t
        # Top & bottom 2px champagne/cream satin piping (y=160..161 & 185..186)
        is_pipe = (yy <= 161.5) | (yy >= 184.5)
        pipe_lit = np.where((yy == 160) | (yy == 185), 1.06, 0.82)[..., None]
        wb_rgb = np.where(is_pipe[..., None], np.clip(c_trim * pipe_lit, 0, 255), wb_rgb)
        c[160:187, x0:x0+w, :3] = wb_rgb
        c[160:187, x0:x0+w, 3] = 255.0

        # Satin pelvis body below waistband (y=187..201)
        fill_satin_rect(rc, 187, 202, phase_seed=idx * 1.1)
        # Cast shadow right under waistband onto satin
        for k, f_dk in enumerate([0.62, 0.78, 0.90]):
            c[187+k, x0:x0+w, :3] *= f_dk

    # Woven center brand patch on Torso F waistband (x=275..315, y=164..182, 40x18 px)
    c[165:184, 276:316, :3] *= 0.45  # 1px drop shadow
    c[164:182, 275:315, :3] = c_trim
    c[164:182, 275:315, 3] = 255.0
    c[166:180, 277:313, :3] = c_mid * 0.85  # stitched inner crimson/navy patch field
    # Clean crisp geometric boxing-ring emblem + horizontal bar (reads sharply even at distance!)
    c[169:177, 283:307, :3] = c_trim
    c[171:175, 285:305, :3] = c_wb
    c[172:174, 289:301, :3] = c_trim

    # Side racing stripes continuing up onto Torso R (x=186..206) & Torso L (x=382..402)
    for sx0 in (186, 382):
        c[187:202, sx0:sx0+20, :3] = c_trim * 0.94
        c[187:202, sx0+2:sx0+18, :3] = c_wb * 1.15
        c[187:202, sx0+7:sx0+13, :3] = c_trim

    # Torso DOWN (pelvis underside, darkened with realistic crouch AO)
    fill_satin_rect(RECTS["T_DN"], 204, 268, phase_seed=2.0, darken=0.22)

    # --- B. LEGS: SATIN TRUNKS BODY (y=355..412, strictly above R15 knee y=419!) ---
    HEM_Y = 412
    for idx, rname in enumerate(["RL_L","RL_B","RL_R","RL_F","LL_F","LL_L","LL_B","LL_R"]):
        rc = RECTS[rname]
        x0, y0, w, h = rc
        is_inner = rname in ("RL_L", "LL_R")
        fill_satin_rect(rc, 355, HEM_Y + 1, phase_seed=idx * 0.8, darken=0.20 if is_inner else 0.0)
        # 3px contrast hem binding border (y=409..412)
        c[HEM_Y-3:HEM_Y+1, x0:x0+w, :3] = c_trim
        c[HEM_Y-3, x0:x0+w, :3] *= 0.80  # stitch shadow above hem
        c[HEM_Y, x0:x0+w, :3] *= 0.85
        # Soft warm skin-cast shadow on bare thigh directly under trunks hem (y=413..416)
        for k, a_sh in enumerate([0.30, 0.19, 0.09]):
            over_blend(c[HEM_Y+1+k:HEM_Y+2+k, x0:x0+w], np.ones((1, w), dtype=np.float32) * a_sh, SHAD_RGB)

    # Hip top caps (RL_UP & LL_UP) filled dark satin so hip rotation shows zero gaps
    fill_satin_rect(RECTS["RL_UP"], 289, 353, phase_seed=0.4, darken=0.18)
    fill_satin_rect(RECTS["LL_UP"], 289, 353, phase_seed=0.9, darken=0.18)

    # --- C. OUTER SIDE RACING STRIPE + ICONIC BOXING TRUNKS V-SLIT NOTCH (RL_R & LL_L) ---
    for rname in ("RL_R", "LL_L"):
        x0, y0, w, h = RECTS[rname]
        scx = x0 + w // 2  # 183 for RL_R, 406 for LL_L
        # Racing stripe with subtle satin fold modulation so it looks sewn into the cloth!
        yy_s, xx_s = np.mgrid[355:HEM_Y-2, scx-10:scx+10].astype(np.float32)
        fold_mod = (0.90 + 0.10 * np.sin((yy_s - 355) * 0.14 + (xx_s - scx) * 0.2))[..., None]
        c[355:HEM_Y-2, scx-10:scx+10, :3] = np.clip(c_trim * fold_mod, 0, 255)
        c[355:HEM_Y-2, scx-8:scx+8, :3] = np.clip(c_wb * 1.25 * fold_mod[:, 2:18, :], 0, 255)
        c[355:HEM_Y-2, scx-3:scx+3, :3] = np.clip(c_trim * fold_mod[:, 7:13, :], 0, 255)

        # Inverted-V / rounded athletic side slit notch (14px wide at hem, 15px tall: y=397..412)
        for y in range(395, HEM_Y + 4):
            t_slit = (y - 397.0) / 15.0  # 0 at apex, 1 at hem
            if t_slit >= -0.15:
                half_cut = max(0.0, 7.5 * (max(0.0, t_slit) ** 0.85))
                for x in range(scx - 12, scx + 13):
                    d = abs(x - scx)
                    if y <= HEM_Y:
                        if t_slit >= 0.0 and d < half_cut:
                            # Bare thigh cutout (alpha = 0, soft warm shadow right inside apex!)
                            c[y, x, :] = 0.0
                            if half_cut - d < 2.2:
                                over_blend(c[y:y+1, x:x+1], np.array([[0.22]], dtype=np.float32), SHAD_RGB)
                        elif t_slit >= -0.15 and d < half_cut + 2.8:
                            # Continuous contrast piping outlining the slit arch!
                            c[y, x, :3] = c_trim
                            c[y, x, 3] = 255.0

    # --- D. CLASSIC HIGH-TOP BOXING BOOTS & CREW SOCKS (y=444..482 + DOWN caps) ---
    for rname in ("RL_L","RL_B","RL_R","RL_F","LL_F","LL_L","LL_B","LL_R"):
        x0, y0, w, h = RECTS[rname]
        # Ribbed athletic sock cuff (y=442..452) with 2 vintage stripes
        c[442:453, x0:x0+w, :3] = np.array([234, 230, 222], dtype=np.float32)
        c[442:453, x0:x0+w, 3] = 255.0
        c[445:447, x0:x0+w, :3] = c_mid
        c[449:451, x0:x0+w, :3] = c_mid
        # Suede/leather mid-top boxing boot (y=453..482)
        yy_b, xx_b = np.mgrid[453:483, x0:x0+w].astype(np.float32)
        u_b = (xx_b - x0) / max(w, 1.0)
        b_sh = (0.82 + 0.24 * np.sin(u_b * math.pi))[..., None]
        c[453:483, x0:x0+w, :3] = np.clip(c_boot * b_sh, 0, 255)
        c[453:483, x0:x0+w, 3] = 255.0
        # Boot collar trim & rubber boxing sole (y=478..482)
        c[453:455, x0:x0+w, :3] = c_trim
        c[478:483, x0:x0+w, :3] = np.array([224, 218, 206], dtype=np.float32)
        # Front boot laces on RL_F & LL_F
        if rname in ("RL_F", "LL_F"):
            bc = x0 + w // 2
            for ly in (457, 461, 465, 469):
                c[ly:ly+2, bc-6:bc+6, :3] = c_trim
    # Boot soles (RL_DN & LL_DN)
    for rname in ("RL_DN", "LL_DN"):
        x0, y0, w, h = RECTS[rname]
        c[y0:y0+h, x0:x0+w, :3] = np.array([46, 46, 52], dtype=np.float32)
        c[y0:y0+h, x0:x0+w, 3] = 255.0

    add_gutter_bleed(c)
    out = np.clip(np.round(c), 0, 255).astype(np.uint8)
    return dilate_alpha_rgb(out, passes=2)


# =============================================================================
# 4. MULTI-SKIN-TONE VISUAL QA COMPOSITOR + LIVE STUDIO FACE-TILE PACKER
# =============================================================================
def composite_preview(pants_u8, shirt_u8, skin_rgb):
    """Composites Pants -> Shirt over a given skin tone to verify zero gray mud on all skin colors."""
    bg = np.zeros((H, W, 3), dtype=np.float32)
    bg[:, :] = np.array([34, 36, 42], dtype=np.float32)
    # Fill all active UV rectangles with the test skin color
    for (x0, y0, w, h) in RECTS.values():
        bg[y0:y0+h, x0:x0+w] = np.array(skin_rgb, dtype=np.float32)
    for layer in (pants_u8, shirt_u8):
        if layer is None: continue
        a = layer[..., 3:4].astype(np.float32) / 255.0
        bg = layer[..., :3].astype(np.float32) * a + bg * (1.0 - a)
    return np.clip(np.round(bg), 0, 255).astype(np.uint8)


def pack_rle_rgba(img_pil):
    """Compact RGBA4444 + RLE encoder so Luau decodes crisp EditableImage face tiles in <1ms!"""
    arr = np.array(img_pil.convert("RGBA"), dtype=np.uint8)
    hh, ww, _ = arr.shape
    # Pack each pixel into 2 bytes (R4G4, B4A4) -> clean 16 levels per channel, tiny footprint!
    p16 = (
        ((arr[..., 0].astype(np.uint16) >> 4) << 12)
        | ((arr[..., 1].astype(np.uint16) >> 4) << 8)
        | ((arr[..., 2].astype(np.uint16) >> 4) << 4)
        | (arr[..., 3].astype(np.uint16) >> 4)
    ).reshape(-1)
    buf = bytearray(struct.pack("<HH", ww, hh))
    i, n = 0, len(p16)
    while i < n:
        v = int(p16[i])
        run = 1
        while i + run < n and run < 127 and int(p16[i + run]) == v:
            run += 1
        if run >= 3:
            buf.append(0x80 | run)
            buf += struct.pack("<H", v)
            i += run
        else:
            start = i
            raw = []
            while i < n and len(raw) < 127:
                # stop if a run of >=3 starts here
                if i + 2 < n and p16[i] == p16[i+1] == p16[i+2]:
                    break
                raw.append(int(p16[i]))
                i += 1
            buf.append(len(raw))
            for rv in raw:
                buf += struct.pack("<H", rv)
    return base64.b64encode(bytes(buf)).decode("ascii")


def slice_r15_tiles(img_u8, is_shirt):
    """Slices the exact R15 face tiles from a 585x559 sheet for live EditableImage Decal projection."""
    im = Image.fromarray(img_u8, "RGBA")
    tiles = {}
    def grab(x, y, w, h, tw, th, flip_x=False):
        crop = im.crop((x, y, x + w, y + h))
        if flip_x:
            crop = crop.transpose(Image.FLIP_LEFT_RIGHT)
        if (w, h) != (tw, th):
            crop = crop.resize((tw, th), Image.Resampling.LANCZOS)
        return pack_rle_rgba(crop)

    if is_shirt:
        # UpperTorso (y=74..169 = 96px): Front, Back, Left, Right, Top (shoulders!)
        tiles["UpperTorso_Front"] = grab(231, 74, 128, 96, 64, 48)
        tiles["UpperTorso_Back"]  = grab(427, 74, 128, 96, 64, 48)
        tiles["UpperTorso_Right"] = grab(165, 74,  64, 96, 32, 48)
        tiles["UpperTorso_Left"]  = grab(361, 74,  64, 96, 32, 48)
        tiles["UpperTorso_Top"]   = grab(231,  8, 128, 64, 64, 32)
        # UpperArms (subtle deltoid/bicep glaze for male muscle; transparent for bra skipped if empty)
        if img_u8[355:415, 19:281, 3].max() > 8:
            tiles["RightUpperArm_Front"] = grab(217, 355, 64, 64, 32, 32)
            tiles["RightUpperArm_Right"] = grab(151, 355, 64, 64, 32, 32)
            tiles["RightUpperArm_Back"]  = grab( 85, 355, 64, 64, 32, 32)
            tiles["LeftUpperArm_Front"]  = grab(308, 355, 64, 64, 32, 32)
            tiles["LeftUpperArm_Left"]   = grab(374, 355, 64, 64, 32, 32)
            tiles["LeftUpperArm_Back"]   = grab(440, 355, 64, 64, 32, 32)
    else:
        # Pants waistband sits on LowerTorso (y=170..201 = 32px) + lower lip of UpperTorso (y=157..169)!
        # Put full Torso waistband overlap cleanly on UpperTorso_Lower & LowerTorso:
        tiles["UpperTorso_Front"] = grab(231, 74, 128, 96, 64, 48)
        tiles["UpperTorso_Back"]  = grab(427, 74, 128, 96, 64, 48)
        tiles["UpperTorso_Right"] = grab(165, 74,  64, 96, 32, 48)
        tiles["UpperTorso_Left"]  = grab(361, 74,  64, 96, 32, 48)

        tiles["LowerTorso_Front"]  = grab(231, 170, 128, 32, 64, 16)
        tiles["LowerTorso_Back"]   = grab(427, 170, 128, 32, 64, 16)
        tiles["LowerTorso_Right"]  = grab(165, 170,  64, 32, 32, 16)
        tiles["LowerTorso_Left"]   = grab(361, 170,  64, 32, 32, 16)
        tiles["LowerTorso_Bottom"] = grab(231, 204, 128, 64, 32, 16)

        # UpperLegs (y=355..418 = 64px — trunks body + racing stripe + side V-slit!)
        tiles["RightUpperLeg_Front"] = grab(217, 355, 64, 64, 32, 32)
        tiles["RightUpperLeg_Right"] = grab(151, 355, 64, 64, 32, 32)
        tiles["RightUpperLeg_Back"]  = grab( 85, 355, 64, 64, 32, 32)
        tiles["RightUpperLeg_Left"]  = grab( 19, 355, 64, 64, 32, 32)

        tiles["LeftUpperLeg_Front"]  = grab(308, 355, 64, 64, 32, 32)
        tiles["LeftUpperLeg_Left"]   = grab(374, 355, 64, 64, 32, 32)
        tiles["LeftUpperLeg_Back"]   = grab(440, 355, 64, 64, 32, 32)
        tiles["LeftUpperLeg_Right"]  = grab(506, 355, 64, 64, 32, 32)

        # LowerLegs & Feet (socks + boxing boots!)
        tiles["RightLowerLeg_Front"] = grab(217, 419, 64, 48, 32, 24)
        tiles["RightLowerLeg_Right"] = grab(151, 419, 64, 48, 32, 24)
        tiles["RightLowerLeg_Back"]  = grab( 85, 419, 64, 48, 32, 24)
        tiles["RightLowerLeg_Left"]  = grab( 19, 419, 64, 48, 32, 24)

        tiles["LeftLowerLeg_Front"]  = grab(308, 419, 64, 48, 32, 24)
        tiles["LeftLowerLeg_Left"]   = grab(374, 419, 64, 48, 32, 24)
        tiles["LeftLowerLeg_Back"]   = grab(440, 419, 64, 48, 32, 24)
        tiles["LeftLowerLeg_Right"]  = grab(506, 419, 64, 48, 32, 24)

        tiles["RightFoot_Front"] = grab(217, 467, 64, 16, 16, 8)
        tiles["RightFoot_Right"] = grab(151, 467, 64, 16, 16, 8)
        tiles["RightFoot_Back"]  = grab( 85, 467, 64, 16, 16, 8)
        tiles["RightFoot_Left"]  = grab( 19, 467, 64, 16, 16, 8)
        tiles["LeftFoot_Front"]  = grab(308, 467, 64, 16, 16, 8)
        tiles["LeftFoot_Left"]   = grab(374, 467, 64, 16, 16, 8)
        tiles["LeftFoot_Back"]   = grab(440, 467, 64, 16, 16, 8)
        tiles["LeftFoot_Right"]  = grab(506, 467, 64, 16, 16, 8)
    return tiles


def main():
    print("Hand-painting official 585x559 Roblox Classic Clothing sheets...")
    male_muscle = build_muscular_torso()
    female_bra_red = build_sports_bra((152, 24, 32), (234, 218, 184))
    trunks_red  = build_boxing_trunks("Red")
    trunks_blue = build_boxing_trunks("Blue")

    files = [
        ("MuscularTorso_Male_585x559.png", male_muscle),
        ("SportsBra_Female_585x559.png",   female_bra_red),
        ("BoxingTrunks_Red_585x559.png",   trunks_red),
        ("BoxingTrunks_Blue_585x559.png",  trunks_blue),
    ]
    for fn, arr in files:
        p = os.path.join(OUT_DIR, fn)
        Image.fromarray(arr, "RGBA").save(p)
        print(f"  Saved {fn:32s} ({arr.shape[1]}x{arr.shape[0]}, {os.path.getsize(p)/1024:.1f} KB)")

    # Build Visual QA Sheet showing Male & Female outfits composited across 4 diverse skin tones!
    skins = [
        ("Pale",     (242, 202, 174)),
        ("Tan",      (194, 138,  96)),
        ("Dark",     ( 96,  58,  38)),
        ("Espresso", ( 54,  34,  24)),
    ]
    qa_w, qa_h = 292 * 4, 280 * 2 + 28
    qa = Image.new("RGB", (qa_w, qa_h), (26, 28, 34))
    draw = ImageDraw.Draw(qa)
    draw.text((10, 6), "2D Roblox Classic Clothing QA (585x559) — Top: Male Muscular + Red Trunks | Bottom: Female Sports Bra + Red Trunks", fill=(235, 232, 224))
    for i, (sname, srgb) in enumerate(skins):
        m_comp = Image.fromarray(composite_preview(trunks_red, male_muscle, srgb)).resize((292, 279), Image.Resampling.LANCZOS)
        f_comp = Image.fromarray(composite_preview(trunks_red, female_bra_red, srgb)).resize((292, 279), Image.Resampling.LANCZOS)
        qa.paste(m_comp, (i * 292, 28))
        qa.paste(f_comp, (i * 292, 28 + 280))
        draw.text((i * 292 + 8, 34), f"Male ({sname})", fill=(255, 240, 210))
        draw.text((i * 292 + 8, 314), f"Female ({sname})", fill=(255, 240, 210))
    qa_path = os.path.join(OUT_DIR, "clothing_qa_sheet.png")
    qa.save(qa_path)
    print(f"  Saved Visual QA Sheet: {qa_path}")

    # Export compact Luau `ClothingTextureData.luau` for live EditableImage Decal projection in Place1!
    sets = {
        "MaleShirt":   slice_r15_tiles(male_muscle, True),
        "FemaleShirt": slice_r15_tiles(female_bra_red, True),
        "TrunksRed":   slice_r15_tiles(trunks_red, False),
        "TrunksBlue":  slice_r15_tiles(trunks_blue, False),
    }
    lines = [
        "--!strict",
        "-- Hand-Drawn 585x559 Roblox Boxing Clothing — Compact RGBA4444-RLE Face Tiles for Live EditableImage Projection.",
        "local ClothingTextureData = {",
    ]
    total_b64 = 0
    for sname, tiles in sets.items():
        lines.append(f"\t{sname} = {{")
        for tname, b64 in tiles.items():
            total_b64 += len(b64)
            lines.append(f'\t\t{tname} = "{b64}",')
        lines.append("\t},")
    lines += ["}", "return ClothingTextureData"]
    lua_out = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2\ClothingTextureData.luau"
    with open(lua_out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Wrote {lua_out} ({os.path.getsize(lua_out)/1024:.1f} KB total, {total_b64/1024:.1f} KB b64)")


if __name__ == "__main__":
    main()
