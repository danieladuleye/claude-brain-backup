# Builds shapes.json + shapes_overlay.png for the Kek stud UI (ref_1920 coords).
# Run: py -I shapes_src.py  (from this folder)
# All stud-UI shapes are straight-edged: rectangles (plates, 3D strips, outlines) and
# diagonal shine bands cut to their plate. Corners are the only anchors, so no bezier fit.
import json, os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
S = 1.3675  # ref px per Figma px (slide = ref/S + (10, 8))
SW = lambda figma_px: round(figma_px * S, 1)

def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

def clip(poly, x0, y0, x1, y1):
    def cut(pts, inside, inter):
        out = []
        for i in range(len(pts)):
            a, b = pts[i - 1], pts[i]
            if inside(b):
                if not inside(a): out.append(inter(a, b))
                out.append(b)
            elif inside(a): out.append(inter(a, b))
        return out
    def ix(xc):
        return lambda a, b: (xc, a[1] + (b[1] - a[1]) * (xc - a[0]) / (b[0] - a[0]))
    def iy(yc):
        return lambda a, b: (a[0] + (b[0] - a[0]) * (yc - a[1]) / (b[1] - a[1]), yc)
    p = poly
    p = cut(p, lambda q: q[0] >= x0, ix(x0))
    p = cut(p, lambda q: q[0] <= x1, ix(x1))
    p = cut(p, lambda q: q[1] >= y0, iy(y0))
    p = cut(p, lambda q: q[1] <= y1, iy(y1))
    return p

def band(plate, xb, w, k):
    """Parallelogram: bottom edge starts at xb (abs), horizontal width w, leans right by k px per px of height."""
    x0, y0, x1, y1 = plate
    h = y1 - y0
    p = [(xb, y1), (xb + w, y1), (xb + w + k * h, y0), (xb + k * h, y0)]
    return clip(p, x0, y0, x1, y1)

def svg(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"

shapes = []
def add(name, pts, fill, stroke=None, sw=0, **extra):
    d = dict(name=name, fill=fill, stroke=stroke, strokeWidth=sw, svg=svg(pts))
    d.update(extra); shapes.append(d)

BLACK = "#000000"
K_BTN = 0.69   # tan(34.7 deg): Figma Rectangle 15/16 rotation -34.7
K_HERO = 0.39  # hero/card bands (Rectangle 9/10), measured off the ref
BAND = dict(blend="SOFT_LIGHT", opacity=0.68, note="white shine band, pre-cut to its plate")

def stud_box(name, outer, depth, top, bottom, d3, inner, inner_w, bands=None, k=K_BTN, outline_w=5):
    """outer = outline bbox (incl. black stroke) measured on ref. Builds the Kek 3-layer box:
    Vector (outline, stroke only, outside) / Rectangle 11 (3D strip, solid dark) /
    Rectangle 12 (top plate, gradient + inner stroke)."""
    ow = SW(outline_w)
    x0, y0, x1, y1 = outer[0] + ow, outer[1] + ow, outer[2] - ow, outer[3] - ow
    plate = (x0, y0, x1, y1 - depth)
    add(f"{name}/Vector(outline)", rect(x0, y0, x1, y1), None, BLACK, ow, strokeAlign="OUTSIDE")
    add(f"{name}/Rectangle 11 (3D strip)", rect(x0, y1 - depth, x1, y1), d3)
    add(f"{name}/Rectangle 12 (plate)", rect(*plate), f"linear top->bottom {top} -> {bottom}",
        inner, SW(inner_w), strokeAlign="INSIDE")
    for i, (fx, fw) in enumerate(bands or []):
        W = plate[2] - plate[0]
        add(f"{name}/Shine {i+1}", band(plate, plate[0] + fx * W, fw * W, k), "#FFFFFF", **BAND)
    return plate

# ---- top teleport buttons (outline bboxes measured on ref) ----
stud_box("SellButton", (696, 10, 1071, 119), 12, "#E86264", "#D92C2E", "#8A1A1C", "#FF8080", 4, [(0.10, 0.10), (0.62, 0.10)])
stud_box("BaseButton", (1090, 11, 1511, 131), 13, "#73F25C", "#1DE435", "#138A22", "#9BFF8A", 4, [(0.10, 0.10), (0.62, 0.10)])
stud_box("ShopButton", (1529, 11, 1904, 119), 12, "#11D1F7", "#14A1F1", "#0A5E8C", "#7FE9FF", 4, [(0.10, 0.10), (0.62, 0.10)])

# ---- shop frame ----
ow = SW(5)
add("BaseBackground (main frame)", rect(697 + ow, 207 + ow, 1904 - ow, 1299 - ow), "#000000 @ ~50%", BLACK, ow, strokeAlign="OUTSIDE")
stud_box("Header", (697, 207, 1752, 378), 16, "#37C9DA", "#0B9AF4", "#196179", "#5FE3F0", 4)
stud_box("ExitButton", (1745, 207, 1904, 378), 16, "#EF6862", "#E63334", "#861914", "#FF8080", 4)
stud_box("HeroFrame", (737, 413, 1864, 784), 12, "#FDD202", "#F5B700", "#937208", "#FBDA49", 4, [(0.42, 0.15), (0.60, 0.04)], k=K_HERO)
for i, x in enumerate((737, 1119, 1500)):
    stud_box(f"CurrencyProduct{i+1}", (x, 796, x + 365, 1258), 11, "#01CBF9", "#16A8E8", "#075054", "#6FE3FF", 4, [(0.62, 0.30)], k=K_HERO)
stud_box("HeroFrame/Button", (763, 639, 1135, 744), 9, "#68ED50", "#19E935", "#3C9A23", "#9BFF8A", 3, [(0.12, 0.08), (0.62, 0.08)])
for i, x in enumerate((771, 1152, 1534)):
    stud_box(f"CurrencyProduct{i+1}/Button", (x, 1149, x + 298, 1211), 7, "#6FE34E", "#28DC35", "#3C9A23", "#9BFF8A", 3, [(0.12, 0.08), (0.62, 0.08)])

# ---- left side buttons ----
stud_box("SlowMode", (34, 437, 429, 560), 13, "#4AE648", "#0FBE16", "#0C3D15", "#9BFF8A", 5, [(0.10, 0.10), (0.62, 0.10)])
stud_box("RobuxShop", (34, 573, 224, 786), 13, "#03E9F7", "#02B9F4", "#05607E", "#7FF3FF", 5, [(0.05, 0.16), (0.60, 0.16)])
stud_box("Rebirth", (240, 573, 429, 786), 13, "#C458E3", "#DF4CD1", "#6A1C7A", "#F5A3FF", 5, [(0.05, 0.16), (0.60, 0.16)])
stud_box("Index", (32, 792, 224, 1004), 13, "#6EDD66", "#17BE21", "#0D4110", "#9BFF8A", 5, [(0.05, 0.16), (0.60, 0.16)])
stud_box("Settings", (238, 792, 432, 1004), 13, "#EBEBEB", "#B6B6B6", "#67637E", "#FFFFFF", 5, [(0.05, 0.16), (0.60, 0.16)])

# ---- currency plus button ----
stud_box("Currency/PlusButton", (543, 1366, 610, 1438), 6, "#3AE62F", "#25B01B", "#11570C", "#9BFF8A", 3, outline_w=3)

json.dump(shapes, open(os.path.join(HERE, "shapes.json"), "w"), indent=1)

# ---- overlay ----
ref = Image.open(os.path.join(HERE, "ref_1920.png")).convert("RGBA")
ov = Image.new("RGBA", ref.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for s in shapes:
    pts = [tuple(map(float, p.split(","))) for p in s["svg"][1:-2].split(" L")]
    col = (255, 0, 255, 255) if "Shine" in s["name"] else (0, 255, 0, 255) if "plate" in s["name"] else (255, 255, 0, 255) if "3D" in s["name"] else (255, 40, 40, 255)
    d.line(pts + [pts[0]], fill=col, width=2)
Image.alpha_composite(ref, ov).save(os.path.join(HERE, "shapes_overlay.png"))
print(len(shapes), "shapes")
