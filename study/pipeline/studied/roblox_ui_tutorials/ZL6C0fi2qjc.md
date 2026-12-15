# Fantasy RPG Ornate Bell Crest, Lilies & Beveled Banner in Figma — Study Note

- **Video**: [I Made AAA Game UI in Figma (Full Tutorial)](https://www.youtube.com/watch?v=ZL6C0fi2qjc)
- **Creator**: Agatha Richards (19:20)
- **Studied Via**: 480p video (`ZL6C0fi2qjc.mp4`), 2 full-timeline 4×6 ffmpeg contact sheets (`step1`, `step2`), 4 high-detail 2×2 stage sheets (`detail_banner`, `detail_crest`, `detail_bell`, `detail_lily_final`), 2 zoomed Figma Inspector panels (`inspectors_1`, `inspectors_2`), and 4 cropped final reference PNGs.
- **Final Reference Closeups**:
  - [ZL6C0fi2qjc_final_ref.png](file:///C:/Users/Eriol/.gemini/antigravity/brain/bd045711-cdcd-4f94-99e0-0d0cef27883b/scratch/vector_hunt/set2/ZL6C0fi2qjc_final_ref.png) (`1000×480` full emblem + banner)
  - [ZL6C0fi2qjc_bell_closeup_ref.png](file:///C:/Users/Eriol/.gemini/antigravity/brain/bd045711-cdcd-4f94-99e0-0d0cef27883b/scratch/vector_hunt/set2/ZL6C0fi2qjc_bell_closeup_ref.png) (`340×330` golden fantasy bell + 5-petal star-flower crest)
  - [ZL6C0fi2qjc_lily_closeup_ref.png](file:///C:/Users/Eriol/.gemini/antigravity/brain/bd045711-cdcd-4f94-99e0-0d0cef27883b/scratch/vector_hunt/set2/ZL6C0fi2qjc_lily_closeup_ref.png) (`330×240` golden/cyan lilies + flowing ribbons)
  - [ZL6C0fi2qjc_final_canvas_ref.png](file:///C:/Users/Eriol/.gemini/antigravity/brain/bd045711-cdcd-4f94-99e0-0d0cef27883b/scratch/vector_hunt/set2/ZL6C0fi2qjc_final_canvas_ref.png) (`620×360` Figma canvas view)

---

## 1. Exact Canvas, Layout & Measured Dimensions (Observed in Figma Inspector)

- **Canvas & Grid**: White/light canvas (`Frame 1`) with an active square pixel/layout grid for symmetrical point placement.
- **Observed Vector Dimensions**:
  - **Banner Outer Bevel Rim (`Vector 1`)**: `W 618.5 × H 32.64` px (top half mirrored to bottom), Corner radius `5`
  - **Banner Inner Dark Body (`Union`)**: `W 562.11 × H 61` px, Spacing `-2`, Corner radius `4.17`
  - **Banner Stipple Texture Stroke (`Vector 3..6`)**: Bounding box `W 558.44 × H 150.23` px inside an Alpha Mask
  - **Crest Single Petal (`Subtract`)**: `W 47.95 × H 42.56` px, Spacing `-41`
  - **Crest Radial Repeat (`Repeat group 2`)**: `W 150 × H 150` px, Spacing `-21`
  - **Bell Group (`bell`)**: `W 107.85 × H 117.28` px
  - **Bell Petal (`Vector 17`)**: `W 17.53 × H 23.52` px
  - **Bell Top Diamond (`Vector 21`)**: `W 9.5 × H 11.5` px
  - **Flowing Bottom Ribbon (`Vector 24`)**: `W 296.5 × H 69.96` px
  - **Lily Base Body (`Vector 28`)**: `W 85 × H 93.02` px; smaller inner petal (`Vector 32`) `W 40.21 × H 29.15` px

---

## 2. Step-by-Step Replication Blueprint

### Step 1: Beveled Jade-Teal Banner with Stippled Alpha Mask (`01:00–06:00`)
1. **Half-Silhouette + Mirror**: Draw one horizontal half of a pointed, octagonal-end ribbon bar on the grid using **Pen (`P`)** / **Rectangle** with pointed chamfered ends (`Corner radius: 5`), duplicate and flip vertically (`Union` / grouped `BASE`).
2. **Double-Rim Chamfer**:
   - Outer base silhouette filled deep teal (`#208D8F`).
   - Top/outer beveled light-teal highlight rim (`Vector 1`, `W 618.5 × H 32.64`): `#5FCCBB` (`100%`), `Corner radius: 5`.
   - Inner recessed panel (`Union`, `W 562.11 × H 61`): `#287079` (`100%`), `Corner radius: 4.17`, `Spacing: -2`.
3. **Stippled Painterly Texture via Figma Draw (`Mask group`)**:
   - Duplicate the inner teal body (`BASE-MASK`) and set **Mask type: `Alpha`**, Fill `#208D8F` (`100%`), `Corner radius: 16`.
   - Inside the mask, use **Figma Draw** freehand wave strokes (`Vector 3..6`) across the banner with:
     - **Stroke**: `#FFFFFF` (`100% Solid`), **Weight: `68`**, **Width profile**: tapered lens/oval
     - **Brush scatter settings**: **Gap: `25%`**, **Size jitter: `0%`**, **Angular jitter: `95°`** — converts vector paths into organic, granular painterly speckles clipped cleanly inside the teal panel.

### Step 2: 5-Petal Fantasy Star-Flower Crest (`06:30–10:15`)
1. **Single Symmetrical Petal**: Draw half a pointed leaf/petal with Pen (`P`), mirror horizontally, and apply Boolean **`Union`** / **`Subtract`** (`Subtract` W `47.95 × H 42.56`, Spacing `-41`) with Fill `#3F9997` (`100%`).
2. **Radial Repeat Emblem (`Repeat group 2`)**:
   - Set Layout to **`Repeat` (Radial)** (`W 150 × H 150`, Spacing `-21`, Fill `#3F9997`) to generate 5 symmetrical petals with a subtle pentagonal center cutout.
3. **Layered Depth & Diamond Facets**:
   - Place a larger darker teal outer backing flower (`#208D8F` / `#287079`) behind the `#3F9997` flower and a recessed mid-dark inner flower (`#2E8891` / `#337C8D`) on top so the crest reads like carved jade tiers.
   - Add 5 small diamond bevel notches (`Rectangle` rotated/anchored at each petal valley, `W 9 × H 19` px, `#4987A6` / `#5FCCBB` highlight & `#287079` shadow split) pointing inward toward the center.

### Step 3: Sculpted Golden Fantasy Bell (`10:20–14:00`)
*(Reference image placed behind at low opacity for proportion guide, then every piece traced cleanly with Pen `P`.)*
1. **Base Silhouette & Flared Lobes (`Vector 9..19`)**:
   - Trace the tilted bell skirt in overlapping curved segments: left curled lobe, center main bell belly, and right flared rim lobe.
   - Initially fill all shapes flat `#D9D9D9` while perfecting anchor curves (`1px` Center stroke `#4C463B`) so every seam aligns cleanly.
2. **Crowning Lotus Collar & Hanging Rings**:
   - Draw overlapping teardrop collar petals (`Vector 12..17`, e.g. `17.53 × 23.52` px) radiating below a top torus ring (`Ellipse` subtraction / thick stroke ring).
   - Cap the top ring with a crisp 4-point diamond finial (`Vector 21`, `9.5 × 11.5` px) and hang a matching smaller clapper ring + stem at the bell's bottom lip.
3. **Warm Antique-Gold Shading & Outline**:
   - **Universal Bell Outline**: **`Stroke: #4C463B`**, **Weight: `1`**, **Position: `Center`** on every bell sub-shape (warm dark sepia ink instead of harsh `#000000` black).
   - **Gradient Fills**:
     - Bell petals & skirt lobes: **`Linear`** gradient angled along each lobe's curvature from warm highlight cream-gold (`#EADBB5` / `#E4D8C2` / `#E7C895`) through antique brass (`#CDB478` / `#BE9F5B`) down to bronze-olive shadow (`#9F8E75` / `#766B59`).
     - Top diamond finial (`Vector 21`): **`Angular`** gradient for crisp metallic 4-facet light catch (`#EADBB5` -> `#766B59` / `#4C463B`).

### Step 4: Glowing Fantasy Lilies & Flowing Ribbons (`14:15–17:20`)
1. **Flowing S-Curve Ribbons (`Vector 24..27`)**:
   - Trace sweeping ribbon tails tucking behind the crest and banner using Pen (`P`) with smooth wide Bézier handles.
   - Apply **`Linear`** gradient across the ribbon fold: **`0% #FFEC60` -> `45% #FFFFFF` -> `100% #FFEC60`** for the gold ribbon, and **`#85F2FE` -> `#FFFFFF` -> `#B0F1F9`** for the secondary cyan ribbon.
   - Add fine internal silk-fold vein strokes inside a `Mask` (`leaf-mask`).
2. **Multi-Petal Fantasy Lilies (`Vector 28..38`)**:
   - Build a trumpet throat (`85 × 93.02` px) topped with 5–6 curling pointed petals (`40.21 × 29.15` px), overlapping in front/back depth order.
   - **Fill**: **`Linear`** gradient (`#FFEC60` -> `#FFFFFF` -> `#FFEC60` on golden lilies; `#AEE9F5` -> `#FFFFFF` -> `#85F2FE` on cool accent lilies).
   - **Outer Stroke**: **`#208D8F`**, **Position: `Outside`**, **Weight: `1`** (`0.5` on smaller nested petals) — keeps the luminous yellow/white petals crisp against light backgrounds while harmonizing with the jade banner!
   - **Effects Stack (3 Effects)**: **`Drop shadow`** (soft outer glow) + **`Inner shadow`** + **`Inner shadow`** (warm golden/peach throat bounce at the base of petals, seen as `#F4DE88` / `#EFDC3F` -> `#FFFFFF`).

---

## 3. Exact Color & Stroke Specification

| Element | Fill / Gradient | Stroke | Effects / Notes |
|---|---|---|---|
| **Banner Outer Rim** | `#208D8F` / `#5FCCBB` (top highlight) | None | Corner radius `5` |
| **Banner Inner Panel** | `#287079` (100%) | None | Union, Corner radius `4.17`, Spacing `-2` |
| **Banner Stipple Texture** | Mask `#208D8F` (Alpha) | `#FFFFFF`, Weight `68` | Figma Draw brush: Gap `25%`, Angular jitter `95°` |
| **Star-Flower Crest** | `#3F9997` (mid), `#2E8891` (inner), `#208D8F` (rim) | None | Radial `Repeat` (`150×150`, Spacing `-21`) |
| **Fantasy Bell** | `Linear` & `Angular`: `#EADBB5` -> `#CDB478` -> `#BE9F5B` -> `#9F8E75` | `#4C463B`, `1px` Center | Warm sepia ink unifies overlapping petals |
| **Golden Lily & Ribbon** | `Linear`: `0% #FFEC60` -> `45% #FFFFFF` -> `100% #FFEC60` | `#208D8F`, `0.5–1px` Outside | `Drop shadow` + 2× `Inner shadow` |
| **Cyan Accent Lily & Ribbon** | `Linear`: `#85F2FE` -> `#D6F7FC` -> `#FFFFFF` | `#208D8F`, `0.5–1px` Outside | Cool contrast behind main crest & right tip |

---

## 4. Key Takeaways for Fantasy/RPG Vector Items
1. **Stipple Brushes Inside Alpha Masks Replace Photoshop Painting**: Using Figma Draw's scattered brush (`Gap 25%`, `Angular jitter 95°`) inside an `Alpha` mask gives rich painterly surface grain on flat vector banners without raster exports.
2. **Hue-Matched Outlines**: Warm sepia (`#4C463B`) on antique gold and deep teal (`#208D8F`) on luminous yellow/cyan lilies make the illustration feel cohesive and AAA-grade rather than flat black-inked clip art.
3. **3-Stop Specular Ribbon Gradients (`Color -> #FFFFFF -> Color`)**: Placing a bright `#FFFFFF` stop at `45%` across curved ribbons and petals instantly creates folded silk and translucent magical glow.
