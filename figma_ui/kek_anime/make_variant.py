# Usage: py -3 make_variant.py <name> <target_hue_deg> -> build_variant_<name>.js
# Rotates the theme purples (hue 255-330) to a new hue; buttons, tiers, black and white stay.
import re, sys, colorsys
name, tgt = sys.argv[1], float(sys.argv[2])
s = open("build_kek_anime.js", encoding="utf-8").read()
def sh(m):
    h = m.group(1); a = h[6:] if len(h) == 8 else ""
    r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    hh, l, sat = colorsys.rgb_to_hls(r, g, b)
    if sat < 0.12 or not (255 <= hh * 360 <= 330): return m.group(0)
    r, g, b = colorsys.hls_to_rgb(((hh * 360 - 290 + tgt) % 360) / 360, l, sat)
    return "#" + "".join(f"{round(v*255):02X}" for v in (r, g, b)) + a
s = re.sub(r"#([0-9A-Fa-f]{8}|[0-9A-Fa-f]{6})\b", sh, s)
s = s.replace("Kek Anime Inventory", "Anime Variant " + name)
open(f"build_variant_{name}.js", "w", encoding="utf-8").write(s)
print("ok")
