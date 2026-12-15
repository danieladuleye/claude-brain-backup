"""Draws the SkitKit face set and effect sprites as transparent PNGs.

Style matches the reference channel: thick black outlines, white eyes with small pupils,
heavy brows, big teeth. Faces are composed on a 100x100 grid and supersampled.

    python tools/faces.py            -> assets/faces/*.png, assets/fx/*.png, assets/sheet.png
"""
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = 512          # final texture size
SS = 4             # supersampling factor
S = OUT * SS / 100.0  # grid unit -> px

INK = (17, 17, 17, 255)
WHITE = (255, 255, 255, 255)
MOUTH = (58, 14, 18, 255)
TONGUE = (236, 104, 122, 255)
SWEAT = (120, 196, 255, 255)
LW = 2.8           # default line width in grid units


class Face:
    def __init__(self):
        self.im = Image.new("RGBA", (OUT * SS, OUT * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    # --- primitives (grid units) ---
    def p(self, x, y):
        return (x * S, y * S)

    def line(self, pts, w=LW, fill=INK):
        px = [self.p(*q) for q in pts]
        self.d.line(px, fill=fill, width=int(w * S), joint="curve")
        r = w * S / 2
        for x, y in (px[0], px[-1]):
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    def curve(self, p0, p1, p2, w=LW, fill=INK, n=24):
        pts = []
        for i in range(n + 1):
            t = i / n
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
            pts.append((x, y))
        self.line(pts, w, fill)
        return pts

    def ellipse(self, cx, cy, rx, ry, fill=WHITE, outline=INK, w=LW):
        box = [(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S]
        self.d.ellipse(box, fill=fill, outline=outline, width=int(w * S) if outline else 0)

    def poly(self, pts, fill=WHITE, outline=INK, w=LW):
        px = [self.p(*q) for q in pts]
        self.d.polygon(px, fill=fill)
        if outline:
            self.line(px_to_grid(px) + [px_to_grid(px)[0]], w, outline)

    # --- features ---
    def eye(self, cx, cy, rx=6.5, ry=7.5, look=(0, 0), pr=2.3, lid=None, lid_tilt=0.0):
        """White eye, pupil offset by look (-1..1). lid: 0..1 how much the upper lid covers."""
        self.ellipse(cx, cy, rx, ry)
        px = cx + look[0] * (rx - pr - 1.2)
        py = cy + look[1] * (ry - pr - 1.2)
        if lid is not None:
            py = max(py, cy - ry + lid * 2 * ry + pr * 0.6)
        self.ellipse(px, py, pr, pr, fill=INK, outline=None)
        if lid is not None:
            # skin-coloured lid is drawn as a cut: clear the top then draw the lid line
            top = cy - ry + lid * 2 * ry
            mask = Image.new("L", self.im.size, 0)
            md = ImageDraw.Draw(mask)
            md.polygon([self.p(cx - rx - 2, cy - ry - 3), self.p(cx + rx + 2, cy - ry - 3),
                        self.p(cx + rx + 2, top - lid_tilt), self.p(cx - rx - 2, top + lid_tilt)], fill=255)
            eye_mask = Image.new("L", self.im.size, 0)
            ImageDraw.Draw(eye_mask).ellipse([(cx - rx - LW) * S, (cy - ry - LW) * S, (cx + rx + LW) * S,
                                              (cy + ry + LW) * S], fill=255)
            from PIL import ImageChops
            cut = ImageChops.multiply(mask, eye_mask)
            clear = Image.new("RGBA", self.im.size, (0, 0, 0, 0))
            self.im.paste(clear, (0, 0), cut)
            # redraw the lower outline and the lid edge
            self.d = ImageDraw.Draw(self.im)
            self.line(lid_edge(cx, rx, ry, cy, top, lid_tilt), LW)

    def dot_eye(self, cx, cy, rx=2.6, ry=3.6):
        self.ellipse(cx, cy, rx, ry, fill=INK, outline=None)

    def closed(self, cx, cy, w=6.5, up=True, h=3.2):
        dy = -h if up else h
        self.curve((cx - w, cy - dy * 0.2), (cx, cy + dy), (cx + w, cy - dy * 0.2))

    def squeeze(self, cx, cy, right=True, w=5.5, h=4.0):
        s = 1 if right else -1
        self.line([(cx - s * w, cy - h), (cx + s * w * 0.6, cy), (cx - s * w, cy + h)])

    def brow(self, x1, y1, x2, y2, w=3.2):
        self.line([(x1, y1), (x2, y2)], w)

    def spiral(self, cx, cy, r=7.6, turns=2.6):
        pts = []
        n = 80
        for i in range(n + 1):
            t = i / n
            a = t * turns * 2 * math.pi
            rr = r * t
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        self.line(pts, 2.0)

    def teeth_box(self, x0, y0, x1, y1, cols=5, rows=2, w=LW):
        self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=WHITE)
        for i in range(1, cols):
            x = x0 + (x1 - x0) * i / cols
            self.line([(x, y0 + 0.6), (x, y1 - 0.6)], 1.4)
        if rows == 2:
            self.line([(x0 + 0.6, (y0 + y1) / 2), (x1 - 0.6, (y0 + y1) / 2)], 1.4)

    def open_mouth(self, pts, top_teeth=True, tongue=True, bottom_teeth=False):
        self.poly(pts, fill=MOUTH, outline=None)
        xs = [q[0] for q in pts]
        ys = [q[1] for q in pts]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        layer = Image.new("RGBA", self.im.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        h = y1 - y0
        if top_teeth:
            ld.rectangle([x0 * S, y0 * S, x1 * S, (y0 + h * 0.24) * S], fill=WHITE)
        if bottom_teeth:
            ld.rectangle([x0 * S, (y1 - h * 0.2) * S, x1 * S, y1 * S], fill=WHITE)
        if tongue:
            ld.ellipse([(x0 + (x1 - x0) * 0.22) * S, (y1 - h * 0.42) * S, (x1 - (x1 - x0) * 0.22) * S,
                        (y1 + h * 0.18) * S], fill=TONGUE)
        mask = Image.new("L", self.im.size, 0)
        ImageDraw.Draw(mask).polygon([self.p(*q) for q in pts], fill=255)
        self.im.paste(layer, (0, 0), Image.composite(layer.split()[3], Image.new("L", self.im.size, 0), mask))
        self.d = ImageDraw.Draw(self.im)
        self.line(pts + [pts[0]], LW)

    def sweat(self, cx, cy, r=2.6):
        self.poly([(cx, cy - r * 2.2), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=SWEAT, outline=INK, w=1.6)
        self.ellipse(cx, cy + 0.2, r, r, fill=SWEAT, outline=None)

    def nose_l(self, x, y):
        self.line([(x, y), (x - 0.4, y + 6.5), (x + 3.2, y + 6.5)], 2.0)

    def save(self, path, zoom=1.0):
        im = self.im
        if zoom != 1.0:
            # crop the middle and blow it up: features (and line weights) grow together
            half = OUT * SS / (2 * zoom)
            c = OUT * SS / 2
            im = im.crop((int(c - half), int(c - half), int(c + half), int(c + half)))
        im = im.resize((OUT, OUT), Image.LANCZOS)
        im.save(path)
        return im


def px_to_grid(px):
    return [(x / S, y / S) for x, y in px]


def lid_edge(cx, rx, ry, cy, top, tilt):
    # straight lid line clipped to the eye's width at that height
    def half_w(y):
        v = 1 - ((y - cy) / ry) ** 2
        return rx * math.sqrt(max(v, 0))
    yl, yr = top + tilt, top - tilt
    return [(cx - half_w(yl) - 0.4, yl), (cx + half_w(yr) + 0.4, yr)]


def arc_pts(cx, cy, rx, ry, a0, a1, n=30):
    return [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a)))
            for a in [a0 + (a1 - a0) * i / n for i in range(n + 1)]]


# Eye centres. Features sit in the middle of the canvas where the R6 head's front face shows.
LX, RX, EY = 38.0, 62.0, 42.0
MY = 64.0


def neutral(f):
    f.dot_eye(LX, EY); f.dot_eye(RX, EY)
    f.curve((42, MY), (50, MY + 4), (58, MY))


def deadpan(f):
    f.dot_eye(LX, EY, 2.4, 3.4); f.dot_eye(RX, EY, 2.4, 3.4)
    f.nose_l(51, 46)
    f.line([(50, MY + 2), (59, MY + 2)])


def smug(f):
    f.eye(LX, EY + 1, 6.0, 6.0, look=(0.7, 0.4), lid=0.48)
    f.eye(RX, EY + 1, 6.0, 6.0, look=(0.7, 0.4), lid=0.48)
    f.brow(31, 31, 44, 33); f.brow(56, 31, 69, 28)
    f.curve((41, MY + 1), (52, MY + 4), (60, MY - 2))


def grin(f):
    f.eye(LX, EY - 1, 5.6, 6.6, look=(0, -0.1)); f.eye(RX, EY - 1, 5.6, 6.6, look=(0, -0.1))
    f.brow(31, 30, 44, 29); f.brow(56, 29, 69, 30)
    pts = [(33, MY - 3)] + arc_pts(50, MY - 3, 17, 11, 0, 180)[::-1][::-1]
    pts = [(33, MY - 3), (67, MY - 3)] + arc_pts(50, MY - 3, 17, 11, 0, 180)
    f.poly(pts, fill=WHITE)
    for x in (39, 45, 50, 55, 61):
        f.line([(x, MY - 2.5), (x, MY + 4.2)], 1.4)
    f.line([(35, MY + 2), (65, MY + 2)], 1.4)


def shocked(f):
    f.eye(LX, EY, 7.2, 8.4, pr=1.6); f.eye(RX, EY, 7.2, 8.4, pr=1.6)
    f.brow(31, 27, 44, 26); f.brow(56, 26, 69, 27)
    f.ellipse(50, MY + 3, 3.6, 4.6, fill=MOUTH)


def scream(f):
    f.eye(LX, EY - 3, 6.8, 8.4, pr=1.4); f.eye(RX, EY - 3, 6.8, 8.4, pr=1.4)
    f.brow(30, 25, 44, 22); f.brow(56, 22, 70, 25)
    f.open_mouth(arc_pts(50, MY + 4, 11, 14, 0, 360, 40))


def angry(f):
    f.eye(LX, EY + 1, 6.0, 6.4, look=(0.2, 0), lid=0.38, lid_tilt=-2.2)
    f.eye(RX, EY + 1, 6.0, 6.4, look=(-0.2, 0), lid=0.38, lid_tilt=2.2)
    f.brow(30, 29, 45, 36, 3.6); f.brow(55, 36, 70, 29, 3.6)
    f.teeth_box(38, MY - 1, 62, MY + 7, cols=6)


def glare(f):
    f.eye(LX, EY + 2, 5.6, 5.0, look=(0, 0.2), lid=0.5)
    f.eye(RX, EY + 2, 5.6, 5.0, look=(0, 0.2), lid=0.5)
    f.brow(31, 34, 45, 36, 4.2); f.brow(55, 36, 69, 34, 4.2)
    f.curve((43, MY + 3), (50, MY + 1.5), (57, MY + 3))


def yell(f):
    f.eye(LX, EY, 5.8, 6.6, look=(0.15, 0), lid=0.3, lid_tilt=-2.6)
    f.eye(RX, EY, 5.8, 6.6, look=(-0.15, 0), lid=0.3, lid_tilt=2.6)
    f.brow(29, 28, 45, 35, 4.0); f.brow(55, 35, 71, 28, 4.0)
    f.open_mouth([(36, MY - 2), (64, MY - 2), (59, MY + 12), (41, MY + 12)], bottom_teeth=True, tongue=False)


def sneeze_windup(f):
    f.closed(LX, EY + 1, 5.5, up=False, h=2.4); f.closed(RX, EY + 1, 5.5, up=False, h=2.4)
    f.brow(31, 31, 44, 27); f.brow(56, 27, 69, 31)
    f.line([(47, 51), (45.5, 54)], 1.6); f.line([(53, 51), (54.5, 54)], 1.6)
    f.ellipse(50, MY + 3, 4.4, 5.6, fill=MOUTH)


def sneeze(f):
    f.squeeze(LX + 1, EY, right=True); f.squeeze(RX - 1, EY, right=False)
    f.brow(31, 33, 44, 30); f.brow(56, 30, 69, 33)
    f.open_mouth([(37, MY - 2), (44, MY - 4), (50, MY - 2), (56, MY - 4), (63, MY - 2), (58, MY + 8), (42, MY + 8)],
                 top_teeth=False, tongue=True)


def dizzy(f):
    f.spiral(LX, EY); f.spiral(RX, EY)
    pts = [(38 + i * 1.2, MY + 2 + 2.0 * math.sin(i * 0.9)) for i in range(21)]
    f.line(pts, 2.2)


def terrified(f):
    f.eye(LX, EY, 7.0, 8.6, pr=1.3, look=(0.1, -0.1)); f.eye(RX, EY, 7.0, 8.6, pr=1.3, look=(-0.1, -0.1))
    f.brow(31, 28, 44, 24); f.brow(56, 24, 69, 28)
    zig = [(37, MY + 3)]
    for i in range(1, 9):
        zig.append((37 + i * 3.25, MY + (0 if i % 2 else 5)))
    f.line(zig, 2.2)
    f.sweat(72, 30)


def happy(f):
    f.closed(LX, EY, 6.0, up=True); f.closed(RX, EY, 6.0, up=True)
    pts = [(37, MY - 2), (63, MY - 2)] + arc_pts(50, MY - 2, 13, 10, 0, 180)
    f.open_mouth(pts, top_teeth=True, tongue=True)


def goofy(f):
    f.eye(LX, EY, 6.4, 7.2, look=(0.85, 0.2), pr=2.4); f.eye(RX, EY, 6.4, 7.2, look=(-0.85, 0.2), pr=2.4)
    f.brow(32, 31, 44, 32); f.brow(56, 30, 68, 28)
    pts = [(35, MY - 3), (65, MY - 3)] + arc_pts(50, MY - 3, 15, 9, 0, 180)
    f.open_mouth(pts, top_teeth=False, tongue=False)
    f.poly([(44, MY - 3), (50, MY - 3), (50, MY + 3.5), (44, MY + 3.5)], fill=WHITE, w=1.8)
    f.poly([(50, MY - 3), (56, MY - 3), (56, MY + 3.5), (50, MY + 3.5)], fill=WHITE, w=1.8)
    f.ellipse(57, MY + 7.5, 4.2, 5.6, fill=TONGUE, w=2.0)
    f.line([(57, MY + 4.5), (57, MY + 9)], 1.2)


def suspicious(f):
    f.eye(LX, EY + 1, 5.6, 5.4, look=(0.7, 0), lid=0.55)
    f.eye(RX, EY, 6.0, 6.8, look=(0.7, 0), lid=0.25)
    f.brow(31, 36, 45, 35, 3.6); f.brow(55, 27, 69, 30, 3.6)
    f.line([(46, MY + 2), (58, MY + 1)])


def cry(f):
    f.closed(LX, EY + 1, 6.0, up=False, h=2.6); f.closed(RX, EY + 1, 6.0, up=False, h=2.6)
    f.brow(31, 31, 44, 28); f.brow(56, 28, 69, 31)
    for x in (LX - 2, RX + 2):
        f.poly([(x - 1.6, EY + 4), (x + 1.6, EY + 4), (x + 2.2, 80), (x - 2.2, 80)], fill=SWEAT, outline=None)
    top = [(38 + i * 3.0, MY - 1 + (1.6 if i % 2 else -1.0)) for i in range(9)]
    f.open_mouth(top + arc_pts(50, MY, 12, 10, 0, 180), top_teeth=True, tongue=True)


def relieved(f):
    f.closed(LX, EY + 1, 6.0, up=False, h=2.4); f.closed(RX, EY + 1, 6.0, up=False, h=2.4)
    f.brow(31, 31, 44, 33); f.brow(56, 33, 69, 31)
    f.curve((43, MY + 1), (50, MY + 5), (57, MY + 1))


def laugh(f):
    f.squeeze(LX + 1, EY, right=True, w=5, h=3.2); f.squeeze(RX - 1, EY, right=False, w=5, h=3.2)
    f.brow(31, 30, 44, 31); f.brow(56, 31, 69, 30)
    pts = [(35, MY - 3), (65, MY - 3)] + arc_pts(50, MY - 3, 15, 13, 0, 180)
    f.open_mouth(pts, top_teeth=True, tongue=True)


FACES = {
    "neutral": neutral, "deadpan": deadpan, "smug": smug, "grin": grin, "shocked": shocked,
    "scream": scream, "angry": angry, "glare": glare, "yell": yell, "sneeze_windup": sneeze_windup,
    "sneeze": sneeze, "dizzy": dizzy, "terrified": terrified, "happy": happy, "goofy": goofy,
    "suspicious": suspicious, "cry": cry, "relieved": relieved, "laugh": laugh,
}


# --------------------------------------------------------------------------- effect sprites
def sprite_star(path, n=8, fill=(255, 221, 0, 255)):
    """Puffy 8-point cartoon star (dizzy / pain stars)."""
    f = Face()
    cx, cy = 50, 50
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n - math.pi / 2
        r = 44 if i % 2 == 0 else 27
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    f.poly(pts, fill=fill, outline=None)
    f.save(path)


def sprite_glint(path):
    """White sparkle: 4 long rays + 4 short, soft core (bald-head shine)."""
    f = Face()
    for i, (r, w) in enumerate([(48, 3.4), (30, 2.4)] * 4):
        a = math.pi / 4 * i
        f.line([(50 - r * math.cos(a), 50 - r * math.sin(a)), (50 + r * math.cos(a), 50 + r * math.sin(a))], w, WHITE)
    f.ellipse(50, 50, 7, 7, fill=WHITE, outline=None)
    f.save(path)


def sprite_bubble(path, text="..."):
    f = Face()
    f.ellipse(50, 42, 44, 32, fill=WHITE, outline=None)
    f.poly([(30, 62), (44, 70), (22, 92)], fill=WHITE, outline=None)
    for x in (36, 50, 64):
        f.ellipse(x, 42, 4.6, 4.6, fill=INK, outline=None)
    f.save(path)


def sprite_crack(path):
    f = Face()
    import random
    rnd = random.Random(7)
    for k in range(9):
        a = 2 * math.pi * k / 9 + rnd.uniform(-0.2, 0.2)
        x, y = 50, 50
        pts = [(x, y)]
        r = 0
        while r < 46:
            r += rnd.uniform(6, 11)
            a += rnd.uniform(-0.35, 0.35)
            pts.append((50 + r * math.cos(a), 50 + r * math.sin(a)))
        f.line(pts, 2.2 - k * 0.05)
        if k % 3 == 0:
            bx, by = pts[2]
            f.line([(bx, by), (bx + 10 * math.cos(a + 0.9), by + 10 * math.sin(a + 0.9))], 1.6)
    f.save(path)


def sprite_anger(path):
    """Black spiky 'shake' marks drawn around an angry character."""
    f = Face()
    for (x, y, a) in [(18, 30, -40), (82, 30, 40), (12, 58, -10), (88, 58, 10)]:
        for k in (-1, 0, 1):
            aa = math.radians(a + k * 18)
            f.line([(x, y), (x + 12 * math.sin(aa), y - 12 * math.cos(aa))], 2.4)
    f.save(path)


def sprite_wisp(path, fill=(92, 220, 80, 255)):
    """Green smell trail segment."""
    f = Face()
    pts = [(8 + i * 2.1, 50 + 14 * math.sin(i * 0.33)) for i in range(41)]
    f.line(pts, 7.0, fill)
    f.save(path)


def sprite_hoodie(path):
    """Front of the narrator's black zip hoodie (goes on the Torso front)."""
    im = Image.new("RGBA", (OUT * SS, OUT * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    w = OUT * SS
    d.line([(w * 0.5, 0), (w * 0.5, w)], fill=(225, 225, 230, 255), width=int(w * 0.012))
    for x in (0.44, 0.56):
        d.line([(w * x, 0), (w * (x - 0.004), w * 0.3)], fill=(200, 200, 205, 255), width=int(w * 0.01))
    d.line([(w * 0.18, w * 0.66), (w * 0.45, w * 0.66)], fill=(40, 40, 44, 255), width=int(w * 0.012))
    d.line([(w * 0.55, w * 0.66), (w * 0.82, w * 0.66)], fill=(40, 40, 44, 255), width=int(w * 0.012))
    im.resize((OUT, OUT), Image.LANCZOS).save(path)


def main():
    fdir = ROOT / "assets" / "faces"
    xdir = ROOT / "assets" / "fx"
    fdir.mkdir(parents=True, exist_ok=True)
    xdir.mkdir(parents=True, exist_ok=True)
    tiles = []
    for name, fn in FACES.items():
        f = Face()
        fn(f)
        tiles.append((name, f.save(fdir / f"{name}.png", zoom=1.35)))
    sprite_star(xdir / "star.png")
    sprite_glint(xdir / "glint.png")
    sprite_bubble(xdir / "bubble.png")
    sprite_crack(xdir / "crack.png")
    sprite_anger(xdir / "anger.png")
    sprite_wisp(xdir / "wisp.png")
    sprite_hoodie(xdir / "hoodie.png")

    # contact sheet on a skin-tone square so the faces read as they will on a head
    cols = 5
    cell = 220
    rows = math.ceil(len(tiles) / cols)
    sheet = Image.new("RGB", (cols * cell, rows * (cell + 26)), (30, 30, 30))
    try:
        font = ImageFont.truetype("arialbd.ttf", 18)
    except OSError:
        font = ImageFont.load_default()
    dd = ImageDraw.Draw(sheet)
    for i, (name, im) in enumerate(tiles):
        x, y = (i % cols) * cell, (i // cols) * (cell + 26)
        bg = Image.new("RGBA", (cell - 10, cell - 10), (245, 205, 160, 255))
        bg.alpha_composite(im.resize((cell - 10, cell - 10), Image.LANCZOS))
        sheet.paste(bg.convert("RGB"), (x + 5, y + 5))
        dd.text((x + 8, y + cell - 2), name, fill=(240, 240, 240), font=font)
    sheet.save(ROOT / "assets" / "sheet_faces.png")
    print(len(tiles), "faces ->", fdir)


if __name__ == "__main__":
    main()
