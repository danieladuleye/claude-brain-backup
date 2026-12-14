# XrHkRSWjFXI — Amazing Isometric Illustrations in Figma Made Easy!

- **URL:** https://www.youtube.com/watch?v=XrHkRSWjFXI
- **Duration:** 21:55
- **Style Category:** Isometric 3D Hardware Plinth + Floating Iridescent Extruded Emblem
- **Reference Closeup:** `C:\Users\Eriol\.gemini\antigravity\brain\bd045711-cdcd-4f94-99e0-0d0cef27883b\scratch\vector_hunt\set3\ref_XrHkRSWjFXI.png`

## Core Techniques Learned
1. **Isometric Projection via Skew + Rotate (`30°` / `-30°`):**
   - Start with a flat rounded square (`cornerRadius: 36`) and project it into isometric top plane (`scaleY: 0.577` after `45°` rotation, or SVG/Figma diamond with `2:1` width-to-height ratio, ~`30°` isometric angles).
2. **3D Extrusion Wall Construction:**
   - Duplicate the isometric top plate, shift down along `+Y` by extrusion height (`~46px` at 400x400), bridge left and right extreme tangent points with vertical edges, and union into a clean side-wall body.
   - Apply a multi-stop **horizontal brushed-aluminum linear gradient** across the side wall: cool medium slate `#585D63` on the left shoulder -> deep charcoal `#2E3238` along the left-front plane -> bright vertical specular ridge `#6D737B` wrapping the front corner -> deep shadow `#262A30` on the right-front plane -> medium metallic `#484D54` on the far right edge.
3. **Top Bevel & Recessed Dark Plate:**
   - Top rim bezel uses a subtle bright-to-dark metallic gradient (`#868C94` -> `#4A4F57` -> `#6D747E`) inset by `5px` with a dark matte inner plate (`#181B20` -> `#111317`).
   - Add a **multi-layered soft blurred radial glow** (`#9C5CE0` / `#5088F5` at low opacity, heavy blur) directly onto the top plate to simulate bounced ambient light from the floating emblem above.
4. **Isometric Recessed Ports (Front-Right Wall):**
   - Center pill port (USB-C / vent slot): isometric angled pill (`~30°` upward-right slope), filled with deep `#0B0D10`, flanked by a thin inner bottom-right metallic catchlight (`#5E646C`) to give recessed depth.
   - Three circular ports on each side of the pill (6 total): skewed ellipses matching the right-wall isometric plane, filled `#0B0D10` with crescent lower-right metallic rim highlight (`#5A6068`).
5. **Floating 3D Iridescent Emblem (Apple Silhouette):**
   - Isometric-tilted Apple silhouette (`~30°` perspective) duplicated vertically (`dy = +18px`) for the 3D extruded wall.
   - **Extruded Wall Gradient:** Deep saturated mirror of the top face colors — crimson-ruby `#A10E2E` on the left -> deep royal violet `#58168C` at the bottom -> deep sapphire `#2236A8` on the right, and warm burnt-amber `#8C3A12` under the leaf.
   - **Mesh-Like Iridescent Top Face (Layered Radial/Linear Blends inside Clip Mask):**
     - Base diagonal gradient: vivid coral-pink `#FF4B6E` (bottom-left) -> magenta-violet `#C942E6` (center) -> electric blue `#3A6BFF` (right) -> sky cyan `#48C6FF` (upper-right).
     - Warm peach-gold radial bloom `#FFB85C` -> `#FF8A5C` over the top-left crown & leaf (`#FFE082` -> `#F59B62`).
     - Subtle `1px` luminous top-edge rim stroke (`#FFFFFF` at 35% opacity) catching the bevel.

## Exact Layer Stack (400x400)
1. **Canvas Backdrop (`#111317`):** Clean dark studio surface matching tutorial frame.
2. **Base Soft Contact Shadow:** Blurred dark ellipse beneath the plinth (`#050608`, blur `18`).
3. **Plinth Extruded Side Wall:** Isometric 3D wall with 6-stop horizontal metallic gradient + front-corner highlight.
4. **Plinth Front-Right Ports:** 1 recessed pill slot + 6 recessed circular ports (3 left, 3 right), each with inner rim catchlight.
5. **Plinth Top Bevel & Matte Top Plate:** Outer silver-slate bevel ring + recessed matte `#16191E` top plate.
6. **Top Plate Bounced Light Reflection:** Blurred magenta-violet + cyan-blue radial glows clipped to the top plate.
7. **Floating Emblem Extruded 3D Wall (Body + Leaf):** Dark saturated crimson -> violet -> cobalt extrusion + amber leaf wall.
8. **Floating Emblem Iridescent Top Face (Body + Leaf):** Clipped multi-radial mesh blend (coral-pink, violet, cobalt, cyan, warm amber-gold) + crisp `1px` specular bevel edge.

## Roblox UI & Game Asset Transferability
- Ideal for **premium isometric gamepass pedestals, futuristic sci-fi shop tiles, floating relic/pet showcases, and glowing mythic item badges**.
