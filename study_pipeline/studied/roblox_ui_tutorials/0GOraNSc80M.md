# Stylized 3D-Extruded Vector Notepad Game Icon in Figma — Study Note

- **Video**: [Game UI. HOW TO DRAW. A vector icon using FIGMA.](https://www.youtube.com/watch?v=0GOraNSc80M)
- **Creator**: Ilya Petrov (IP LAB / *State of the Buttons*) (12:22)
- **Studied Via**: Full 360p screen-capture walkthrough (`0GOraNSc80M.mp4`, music-only pure visual workflow), 2 full-timeline 4×6 ffmpeg contact sheets (`step1`, `step2`), 3 high-detail 2×2 stage sheets (`detail_base`, `detail_curve_rings`, `detail_polish_final`), 2 zoomed Figma Inspector sheets (`inspectors_1`, `inspectors_2`), and 2 cropped final reference PNGs.
- **Final Reference Closeups**:
  - [0GOraNSc80M_final_ref.png](file:///C:/Users/Eriol/.gemini/antigravity/brain/bd045711-cdcd-4f94-99e0-0d0cef27883b/scratch/vector_hunt/set2/0GOraNSc80M_final_ref.png) (`620×480` crisp finished pink checklist & cobalt notepad icons)
  - [0GOraNSc80M_final_canvas_ref.png](file:///C:/Users/Eriol/.gemini/antigravity/brain/bd045711-cdcd-4f94-99e0-0d0cef27883b/scratch/vector_hunt/set2/0GOraNSc80M_final_canvas_ref.png) (`130×130` clean Figma canvas final notepad)

---

## 1. Style & Construction Philosophy (Lineless 3D Vector Craft)

- **Zero Black Outlines**: Depth comes entirely from **planar value separation** (front face vs. side thickness vs. bottom thickness), **curved directional gradients**, **contact shadows (`Layer blur`)**, and **crisp white specular rim arcs**.
- **2.5D Isometric-Lite Skew**: The icon tilts slightly in 3/4 perspective so both the **right thickness wall** and **bottom stack thickness** remain visible, turning a flat 2D card into a tactile game inventory/quest item.
- **Dual Colorway Variants Shown**:
  - **Cobalt-Blue Quest Notepad** (built step-by-step on canvas): cream/peach curled paper + cobalt-blue top header + white/lavender spiral rings.
  - **Magenta-Pink Checklist Variant** (shown in final showcase): warm blush paper + hot-pink header (`#EB5EAA` / `#F93994`) + bold red-coral checkbox & checkmark.

---

## 2. Step-by-Step Replication Blueprint

### Step 1: 2.5D Skewed Paper Block & Extruded Thickness (`00:15–01:45`)
1. **Front Paper Face**: Start with a tilted trapezoid/skewed rectangle (narrower at top or tapered slightly for dynamic perspective) filled with warm cream-peach (`#FCEECC` / `#FEDACF`).
2. **3D Thickness Planes**: Duplicate and offset nodes down-right to form two distinct beveled thickness planes (zero stroke):
   - **Right Side Thickness Plane**: `#ECC0A8` (warm mid-peach)
   - **Bottom Stack Thickness Plane**: `#D99672` (warm terracotta-salmon, darkest paper value)
3. **Fake Text Lines & Wax/Stamp Seal**:
   - Add 3–4 horizontal rounded/skewed bar strips (`#F3AAAC` / `#E1A27F`) aligned to the paper's perspective angle, plus a circular bottom-right stamp/seal (`#F7ADAD` / `#E1A27F` at low contrast) so the item reads as a quest scroll/task pad even at 48 px.

### Step 2: 3D-Beveled Cobalt Header Bar (`01:45–03:15`)
1. **Header Front Slab**: Draw a slightly wider beveled rectangle overlapping the top edge of the paper (`Vector 246`), rounding the corners subtly (`Corner radius` ~4–6 px) so it feels like thick molded plastic/leather binding.
   - Fill with a vertical/diagonal cobalt **`Linear`** gradient (`#6898D0` / `#5D84DD` top-left light -> `#4473C6` lower front).
   - Add a thin bright top-edge highlight rim (`#43B1F8` / `#B1CCFF`) along the upper bevel crease.
2. **Header Right Side Bevel**: Draw the right-facing 3D cap (`Vector 256`) with a darker **`Linear`** gradient (`#607DC2` -> `#2953B5` / `#375AA7`).
3. **Under-Header Cast Shadow**: Place a thin dark shadow strip directly beneath the header overhang across the top of the cream page so the binding visually sits *above* the paper stack.

### Step 3: Recessed Ring Holes & 3D Spiral Binding Loops (`03:15–06:20`)
1. **Dark Socket Holes**: Place 3 evenly spaced small circles along the header front (`#375AA7` deep cobalt-navy) representing punched binding holes.
2. **Spiral Ring Back-Halves (`Vector 248`)**:
   - Behind the header top edge, draw the subtle rear-curving ring tips protruding upward (`#915386` / muted rose-plum at **`30%` opacity**, or `#B8C6E8` lavender-white on cool variant) to anchor the 3D loop continuity.
3. **Front Curved Ring Loops (`Vector 253..254`)**:
   - Draw thick arched C-hooks emerging from each cobalt hole and curving over the top of the header.
   - Shade with a cool white-to-periwinkle **`Linear`** gradient (`#FFFFFF` top-left arch -> `#D2D5FF` / `#A1C3F0` -> `#98A8D9` lower inner bend) so each ring looks cylindrical.
4. **Blurred Ring Contact Shadows (`Vector 255`)**:
   - Beneath each ring where it crosses the blue header face, place a soft diagonal shadow shape filled `#5976DA` at **`40%` opacity** with **`Layer blur`** enabled.

### Step 4: Curving the Paper Silhouette & Multi-Plane Gradients (`06:20–09:45`)
*(Crucial step that elevates the icon from rigid boxy 3D to lively cartoon game art!)*
1. **Bézier Page Curl (`Vector Edit Mode`)**:
   - Select the bottom-left and side edges of both the front paper face, text bars, right thickness wall, and bottom thickness plane.
   - Pull the vertical edges into a gentle **inward-then-outward S-curve** (flaring out toward the bottom-left corner as if the top page is curling forward toward the viewer!).
2. **Curvature-Matched Linear Gradients**:
   - Replace flat fills on the front paper with a warm diagonal **`Linear`** gradient: bright sunlit cream (`#FCEECC` / `#FEDACF`) in the upper-left/curled belly -> soft peach-blush (`#FDBEB7` / `#F1C7AD`) toward the right shadow fold.
   - Shade the **bottom stack edge** with a warm terracotta **`Linear`** gradient (`#E5815E` / `#D99672` -> `#DD84A8`) to emphasize page-stack depth under the curl.

### Step 5: Specular Ring Highlights & Ground/Cast Shadow (`09:45–12:22`)
1. **Crisp Ring Specular Slices (`Vector 253` highlight)**:
   - On the top-front crest of each spiral ring, Pen-trace a tight curved white highlight patch (`#FFFFFF`, `100%`) conforming to the cylindrical bend of the ring.
2. **Behind-Icon Cast Shadow (`Vector 262`)**:
   - Behind the entire notepad group, draw a slightly offset silhouette cast shadow (`#7A7A9C` / `#537BDE` at low opacity) or soft ground ellipse (`#537BDE`) to lift the item cleanly off the UI background.

---

## 3. Exact Color Palette Summary

| Component | Highlight / Light Stop | Mid / Base | Shadow / Dark Stop | Effects / Opacity |
|---|---|---|---|---|
| **Paper Front Face** | `#FCEECC` / `#FEDACF` | `#F9C7C0` | `#FDBEB7` / `#F1C7AD` | Linear gradient across curl |
| **Paper Side & Bottom Stack** | `#ECC0A8` (right wall) | `#DDB19E` | `#D99672` / `#E5815E` (bottom) | Linear gradient |
| **Fake Text Bars & Stamp** | `#FBC4BA` | `#F3AAAC` / `#E1A27F` | `#DF85A0` | Zero stroke |
| **Cobalt Header (Blue)** | `#43B1F8` / `#B1CCFF` (rim) | `#6898D0` / `#5D84DD` | `#375AA7` / `#2953B5` (side & holes) | Linear gradient |
| **Pink Header (Variant)** | `#FA689E` | `#EB5EAA` | `#F93994` / `#D22174` (side) | Linear gradient |
| **Spiral Rings** | `#FFFFFF` (specular cap) | `#E8F0FD` / `#A1C3F0` | `#915386` (`30%` back), `#5976DA` (`40%` blur) | `Layer blur` on cast shadow |
| **Backdrop / Cast Shadow** | `#5286E4` (showcase bg) | `#7A7A9C` (silhouette shadow) | `#537BDE` (ground ellipse) | Pass-through low opacity |

---

## 4. Key Takeaways for Stylized 3D Game Icons in Figma
1. **Build Boxy First, Curl Second**: Constructing the skewed 2.5D planes straight first guarantees perspective alignment; curving the Bézier edges afterward adds organic charm without breaking symmetry.
2. **Planar Contrast Beats Outlines**: Separating front (`#FEDACF`), side (`#ECC0A8`), and bottom (`#D99672`) values creates crisp readability at small game-icon sizes with zero outline clutter.
3. **3-Part Cylindrical Rings**: Back-tip (`30%` opacity) + main arched gradient + blurred `#5976DA` contact shadow (`40%`) + `#FFFFFF` top highlight crescent = instant tactile 3D hardware in pure vector.
