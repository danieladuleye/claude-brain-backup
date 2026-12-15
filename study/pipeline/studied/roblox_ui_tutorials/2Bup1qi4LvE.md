# Glossy 3D-Beveled Coin / Rune Medallion Icon in Figma — Study Note

- **Video**: [Game assets in Figma](https://www.youtube.com/watch?v=2Bup1qi4LvE)
- **Creator**: Agatha Richards (`@thedesignely`) (8:52)
- **Studied Via**: 480p video download (`2Bup1qi4LvE.mp4`, `836x480`), 2 step-by-step ffmpeg contact sheets (`fps=1/12`), 16 full-frame Inspector captures, and cropped final closeup (`2Bup1qi4LvE_final_medallion_closeup.png`, `431x409`).
- **Final Reference Closeup**: [2Bup1qi4LvE_final_medallion_closeup.png](file:///C:/Users/Eriol/.gemini/antigravity/brain/bd045711-cdcd-4f94-99e0-0d0cef27883b/scratch/vector_hunt/set1/closeups/2Bup1qi4LvE_final_medallion_closeup.png)

---

## 1. Exact Canvas & Layer Stack (`Frame 2043684903`)

Everything lives inside a square Figma Frame (`~430 x 430` px; coin outer silhouette spans `~316 x 301` px, slightly non-circular `316 x 301` for a subtle 3/4 coin tilt!).

**Bottom-to-top layer order inside `Frame 2043684903`:**
1. `back ring` — Extruded 3D side-edge ellipse (`W 316, H 301`, `X 70, Y 67`)
2. `purple ring` — Front beveled metallic rim (`Subtract` donut `W 295, H 292`, `X 67, Y 69`, inner cutout `240 x 240` -> ~`27.5 px` rim width)
3. `purple ring texture` — Clipped grunge/stone texture + `Glass` rim shader (`W 295, H 292`, `X 67, Y 69`)
4. `Mask group main` — Iridescent gradient overlay (`image 1539`, rotated `180°`, `Overlay` blend mode) masked by `Union` of coin rings
5. `middle` — Recessed inner coin face (`Ellipse`, `W 240, H 240`, `X 94, Y 98`)
6. `middle glass` — Soft radial inner dome highlight inside `middle`
7. `lights` — Masked specular glass sheen group (`Union` Mask + tilted `Rectangle 40163..40167`)
8. `purple ring texture 2` — Final subtle stone/grain surface pass (`W 295, H 292`, `X 67, Y 69`, `85%` opacity)
9. `Vector 265` — Carved/glowing center rune spiral (`W 120, H 129`, `X 152, Y 159`)

---

## 2. Step-by-Step Replication Blueprint

### Step 1: 3D Coin Base & Extruded Side Rim (`00:00–00:39`)
- Draw front base ellipse `Ellipse 71362` (`W 295, H 292`, `X 67, Y 69`, initial fill `#884DC7` -> later `#BBADEF`).
- Duplicate & offset down-right to create the 3D coin thickness (`back ring` / `Ellipse 71361`, `W 316, H 301`, `X 70, Y 67`) so the right & bottom edge peeks out like an extruded 3D cylinder/coin.
- Punch out the center of the front ring using an inner ellipse (`W 240, H 240`, `X 94, Y 98`) via **Boolean `Subtract`** -> creates `purple ring` (~`27.5 px` ring thickness).
- Add a soft neutral placeholder `middle` circle (`W 240, H 240`) inside the cutout.

### Step 2: Hand-Drawn Textured Rune Emblem (`00:39–01:10`)
- Switch to **Figma Draw** brush tool inside `middle` and draw a chunky geometric spiral/rune (`Vector 265`, `W 120, H 129`, `X 152, Y 159`, slightly tilted `-15°` visually).
- **Stroke settings**: `Center`, **Weight `18`**, initial `#000000` (later recolored to pale lavender `#E5CCFF` / `#EAD6FF`).
- **Brush / Texture**: Enable `Effects -> Texture` on the stroke so the edges feel hand-carved/painterly rather than sterile vector lines.
- **Emboss / Glow**: Add two `Inner shadow` passes (including `X: 0, Y: 0, Blur: 10, Spread: 0, Color: #FFFFFF @ 25%`) + subtle drop shadow so the rune looks carved/raised on the coin face.

### Step 3: Rim Texture, 3D Extrude Gradient & Depth (`01:10–03:10`)
- **`back ring` (3D side wall)**:
  - Layer 1 (bottom): **Linear Gradient** angled `~35°` (top-right to bottom-left):
    - `0%`: `#7051BB` (`100%`)
    - `42–50%`: `#4A26A0` (`100%`)
    - `100%`: `#AFACFC` (`100%`)
  - Layer 2 (top): Stone/metal **Image texture** fill at **`50%` opacity** so the side edge has realistic metallic wear.
  - **Effects**: `Inner shadow` to darken the contact crease behind the front ring.
- **`purple ring` (Front Bevel Rim)**:
  - Initial Linear Gradient stops: `0% #E5CCFF (100%)` -> `50% #B7A3CC (100%)` -> `100% #897A99 (100%)`.
  - Refined base fill `#BBADEF` (`100%`) with **two `Inner shadow` effects**:
    - Bright top-left rim bevel: `X: 0, Y: 0, Blur: 10, Spread: 0, Color: #FFFFFF @ 25%`
    - Dark inner lip shadow for crisp bevel separation.
- **`purple ring texture` (`Subtract` layer on top of `purple ring`, `W 295, H 292`)**:
  - Fill: `#FFFFFF` at **`5%` opacity**
  - **`Effects -> Glass`** (Figma's native Glass shader):
    - **Light**: `-45°`, `80%`
    - **Refraction**: `0`
    - **Depth**: `20`
    - **Dispersion**: `50`
    - **Frost**: `4`
    - **Splay**: `0`
  - **`Effects -> Drop shadow`**: `X: 0, Y: 4, Blur: 4, Spread: 0, Color: #000000 @ 25%` (casts depth onto `middle` & `back ring`)
  - **`Effects -> Inner shadow`**: adds crisp metallic specular lip around the rim.

### Step 4: Iridescent Color Shift & Recessed Center Face (`03:10–06:16`)
- **`Mask group main`**: Place a colorful radial/aurora gradient texture (`image 1539`, `W 652, H 265`, rotated `180°`) inside a `Union` mask of the coin, set its **Layer Blend Mode to `Overlay`**. This injects rich rose-lavender on the top-left rim (`#E5D9EE` / `#FFF7FF`) and icy cyan-blue on the bottom-right (`#8EB4F9` / `#BBADEF`)—no flat single-hue purple!
- **`middle` (`W 240, H 240`, `X 94, Y 98`)**:
  - **Radial Gradient** Fill: luminous violet center (`#9D74D6` / `#C1B4D1` upper-left glow) fading to deep plum-indigo (`#3C1D64` / `#311459`) on the bottom-right.
  - **`Effects -> Inner shadow`**: `X: 0, Y: 4, Blur: 4, Spread: 0, Color: #000000 @ 25%` (makes the center disc feel recessed inside the rim!).

### Step 5: Diagonal Glass Sheen & Final Surface Grain (`06:16–08:52`)
- **`lights` group** (masked to the coin silhouette):
  - **`Rectangle 40167`** (main wide diagonal shine): `W 109.44, H 172.84`, rotated **`120.31°`**, Layer Opacity **`70%`**, **Radial Gradient** Fill: `0% #FFFFFF (100%)` -> `100% #A292AF (0%)`.
  - **Secondary thin streak** (`Rectangle 40166` / `40165`): parallel narrow rectangle beside the main sheen for the classic dual-stripe game-icon glass glare.
  - **Curved dome glint** (`middle glass`): soft top-left curved highlight (`#D3CADE` / `#FFFFFF` fading to `0%`) tucked just inside the inner bezel.
- **`purple ring texture 2`**: Final subtle noise/grain image cropped across the coin (`W 295, H 292`, `85%` opacity, low saturation) so the surface has tactile micro-detail instead of plastic gradients.

---

## 3. Why It Looks Pro Instead of Amateur Clip-Art
1. **True 3D Silhouette Offset (`316x301` vs `295x292`)**: An off-axis extruded back ring immediately turns a flat 2D circle into a physical coin/medallion with thickness.
2. **Multi-Temperature Iridescent Rim (`Overlay` blend)**: Instead of shading purple with darker purple, overlaying a cool-cyan-to-warm-magenta gradient map makes the bevel read like anodized fantasy metal.
3. **Recessed Cavity Hierarchy**: `Drop shadow (Y:4, Blur:4)` on the rim + `Inner shadow (Y:4, Blur:4)` on `middle` creates unmistakable depth between raised bezel and sunken emblem face.
4. **Dual-Band Glass Specular + Micro-Texture**: Combining one wide soft diagonal glare (`120.31°`, `70%`) + one thin parallel streak + subtle `Glass` dispersion (`50`) + `50–85%` grunge grain eliminates the sterile "MS Paint gradient" look.
