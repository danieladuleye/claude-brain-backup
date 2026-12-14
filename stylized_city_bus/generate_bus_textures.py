import os
import math
import random
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\stylized_city_bus\textures"
os.makedirs(OUT_DIR, exist_ok=True)

FONT_BOLD = r"C:\Windows\Fonts\GOTHICB.TTF"
FONT_FALLBACK = r"C:\Windows\Fonts\YuGothB.ttc"


def get_font(size):
    for p in (FONT_BOLD, FONT_FALLBACK):
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def draw_centered(draw, box, text, font, fill, stroke_width=0, stroke_fill=None):
    x0, y0, x1, y1 = box
    bb = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_width)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = x0 + (x1 - x0 - tw) / 2 - bb[0]
    ty = y0 + (y1 - y0 - th) / 2 - bb[1]
    draw.text((tx, ty), text, font=font, fill=fill, stroke_width=stroke_width, stroke_fill=stroke_fill)


def make_led_destination():
    w, h = 1024, 220
    img = Image.new("RGB", (w, h), (14, 16, 20))
    draw = ImageDraw.Draw(img)
    draw.rectangle([8, 8, w - 8, h - 8], outline=(48, 52, 60), width=6)
    # Route number box on left
    draw.rounded_rectangle([24, 24, 230, h - 24], radius=14, fill=(255, 168, 28))
    draw_centered(draw, (24, 24, 230, h - 24), "42", get_font(124), (18, 16, 14), stroke_width=2, stroke_fill=(18, 16, 14))
    # Glowing amber destination text
    draw_centered(draw, (250, 20, w - 28, h - 20), "DOWNTOWN", get_font(112), (255, 186, 46), stroke_width=2, stroke_fill=(200, 110, 12))
    # Subtle LED dot-matrix grid overlay
    for y in range(0, h, 8):
        draw.line([(0, y), (w, y)], fill=(12, 14, 16), width=2)
    for x in range(0, w, 8):
        draw.line([(x, 0), (x, h)], fill=(12, 14, 16), width=1)
    img.save(os.path.join(OUT_DIR, "led_destination.png"))


def make_license_plate():
    w, h = 512, 220
    img = Image.new("RGB", (w, h), (242, 244, 246))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([10, 10, w - 10, h - 10], radius=18, fill=(244, 246, 248), outline=(28, 76, 148), width=10)
    draw.rectangle([18, 18, w - 18, 66], fill=(28, 76, 148))
    draw_centered(draw, (18, 18, w - 18, 66), "METRO TRANSIT", get_font(34), (248, 248, 250))
    draw_centered(draw, (24, 68, w - 24, h - 18), "BUS-420", get_font(96), (22, 34, 58), stroke_width=2, stroke_fill=(22, 34, 58))
    img.save(os.path.join(OUT_DIR, "license_plate.png"))


def make_bus_stop_sign():
    w, h = 512, 640
    img = Image.new("RGB", (w, h), (24, 96, 168))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([14, 14, w - 14, h - 14], radius=34, fill=(24, 96, 168), outline=(245, 248, 252), width=14)
    # Vector stylized front bus icon
    bx0, by0, bx1, by1 = 136, 62, 376, 302
    draw.rounded_rectangle([bx0, by0, bx1, by1], radius=28, fill=(248, 250, 252))
    draw.rounded_rectangle([bx0 + 22, by0 + 46, bx1 - 22, by0 + 148], radius=14, fill=(24, 96, 168))
    draw.rectangle([bx0 + 68, by0 + 16, bx1 - 68, by0 + 34], fill=(24, 96, 168))
    draw.ellipse([bx0 + 28, by1 - 62, bx0 + 68, by1 - 22], fill=(245, 178, 36))
    draw.ellipse([bx1 - 68, by1 - 62, bx1 - 28, by1 - 22], fill=(245, 178, 36))
    draw.rectangle([bx0 + 28, by1, bx0 + 68, by1 + 26], fill=(248, 250, 252))
    draw.rectangle([bx1 - 68, by1, bx1 - 28, by1 + 26], fill=(248, 250, 252))
    # Text below
    draw_centered(draw, (30, 345, w - 30, 445), "BUS STOP", get_font(76), (250, 252, 255))
    draw.rounded_rectangle([68, 468, w - 68, 578], radius=18, fill=(245, 172, 34))
    draw_centered(draw, (68, 468, w - 68, 578), "ROUTE 42", get_font(62), (20, 24, 30))
    img.save(os.path.join(OUT_DIR, "bus_stop_sign.png"))


def make_shelter_route_map():
    w, h = 512, 768
    img = Image.new("RGB", (w, h), (238, 242, 246))
    draw = ImageDraw.Draw(img)
    # Header bar
    draw.rectangle([0, 0, w, 128], fill=(24, 82, 146))
    draw.rectangle([0, 128, w, 142], fill=(242, 166, 36))
    draw_centered(draw, (20, 14, w - 20, 74), "CITY TRANSIT", get_font(44), (250, 252, 255))
    draw_centered(draw, (20, 70, w - 20, 120), "ROUTE 42 MAP", get_font(34), (255, 214, 110))
    # Stylized transit map lines
    # Blue line
    draw.line([(72, 220), (190, 320), (340, 320), (435, 440)], fill=(28, 108, 198), width=16)
    # Coral red line
    draw.line([(85, 510), (220, 420), (340, 320), (430, 210)], fill=(224, 62, 48), width=16)
    # Green line
    draw.line([(110, 360), (260, 520), (420, 520)], fill=(42, 164, 82), width=14)
    # Station nodes
    stations = [(72, 220), (190, 320), (340, 320), (435, 440), (85, 510), (220, 420), (430, 210), (260, 520), (420, 520)]
    for sx, sy in stations:
        draw.ellipse([sx - 14, sy - 14, sx + 14, sy + 14], fill=(252, 252, 254), outline=(28, 34, 42), width=5)
    # Schedule footer box
    draw.rounded_rectangle([32, 588, w - 32, h - 32], radius=16, fill=(24, 34, 46))
    draw_centered(draw, (40, 600, w - 40, 665), "EVERY 10 MIN", get_font(44), (255, 196, 56))
    draw_centered(draw, (40, 665, w - 40, h - 40), "DOWNTOWN <-> HARBOR", get_font(28), (220, 232, 244))
    img.save(os.path.join(OUT_DIR, "shelter_route_map.png"))


def make_road_bus_only():
    w, h = 1024, 256
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw_centered(draw, (16, 12, w - 16, h - 12), "BUS ONLY", get_font(176), (242, 188, 36, 235))
    img.save(os.path.join(OUT_DIR, "road_bus_only.png"))


def make_bus_side_badge():
    w, h = 512, 160
    img = Image.new("RGB", (w, h), (22, 86, 148))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, w, 16], fill=(242, 168, 36))
    draw.rectangle([0, h - 16, w, h], fill=(228, 72, 46))
    draw_centered(draw, (16, 18, w - 16, h - 18), "METRO  42", get_font(78), (248, 250, 252))
    img.save(os.path.join(OUT_DIR, "bus_side_badge.png"))


if __name__ == "__main__":
    make_led_destination()
    make_license_plate()
    make_bus_stop_sign()
    make_shelter_route_map()
    make_road_bus_only()
    make_bus_side_badge()
    print("Generated all City Bus textures in:", OUT_DIR)
