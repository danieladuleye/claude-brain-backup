# Stylized Cel-Shaded Game Icons & Vector Art in Figma — Study Note

- **Video**: [How to Design Game UI and Assets for Steam Games Using Figma](https://www.youtube.com/watch?v=Ow2h6s11xjo)
- **Creator**: Game Art Tales (Lead Game Artist, creator of *Cozy Garden* & *Tiny Vending Machines* on Steam) (20:02)
- **Studied Via**: 720p & 360p video inspection (`Ow2h6s11xjo.mp4`), full English transcript, 2 ffmpeg contact sheets (`fps=1/24`), 15 full-resolution 720p Inspector captures, and 2 cropped final icon closeups.
- **Final Reference Closeups**:
  - [Ow2h6s11xjo_final_strawberry_closeup.png](file:///C:/Users/Eriol/.gemini/antigravity/brain/bd045711-cdcd-4f94-99e0-0d0cef27883b/scratch/vector_hunt/set1/closeups/Ow2h6s11xjo_final_strawberry_closeup.png) (`191x233`)
  - [Ow2h6s11xjo_final_potion_closeup.png](file:///C:/Users/Eriol/.gemini/antigravity/brain/bd045711-cdcd-4f94-99e0-0d0cef27883b/scratch/vector_hunt/set1/closeups/Ow2h6s11xjo_final_potion_closeup.png) (`103x127`)

---

## 1. Exact Canvas & Dimensions (Observed in 720p Inspector)

- **Canvas**: Dark infinite Figma canvas (`#1E1E1E`) surrounded by 3–4 reference images (flat vector icon, painterly 3D render, photo reference) for silhouette & color inspiration.
- **Icon Scales Demonstrated**:
  - **Radish Icon (`radish_lv_04`)**: `W 45 × H 63` px (small inventory/crop icon)
  - **Final Strawberry Icon (`Group 393`)**: `W 142.42 × H 186.17` px (outer `Union` outline `W 147 × H 188.41` px)
  - **Seed Component (`Component 209`)**: `W 10 × H 14` px body with `W 3 × H 4` px specular dot
  - **Leaf Component (`Vector 365`)**: `W 37.24 × H 33.9` px (leaf shadow crescent `W 17.15 × H 32.04` px)

---

## 2. Step-by-Step Replication Blueprint

### Step 1: Base Silhouette from Primitive `Ellipse` + Node Tweaking (`05:22–06:30`)
- Start with a standard **Ellipse (`O`)** (`#D9D9D9` -> filled `#D3144E`).
- Press `Enter` (double-click) to enter **Vector Edit Mode** (`No mirroring`):
  - Pull the **top anchor point slightly downward** with wide horizontal Bézier handles to form a plump top dimple.
  - Slightly taper the **bottom anchor point** for an organic, chunky icon silhouette that still reads cleanly at 48–64 px.
- *(For organic stems/leaves/radish roots)* Use Pen tool (`P`) with **Round Stroke Caps & Joins** so every tip is soft and toy-like.

### Step 2: Razor-Sharp Cel Shading & Rim Light via Boolean `Subtract` (`06:30–08:25`)
- **Shadow Layer (`Ellipse 343` vs `Ellipse 346`)**:
  1. Duplicate the base body (`Ctrl+D`).
  2. Scale/nudge the inner copy slightly up-left (`#D3144E` / `#D5144E`) over the darker base (`#A7143E` / `#6F0928`) so a crisp **right-and-bottom cel-shadow crescent** remains exposed!
- **Specular Rim Light (`Subtract`)**:
  1. Duplicate the base body twice (`Ctrl+D`, `Ctrl+D`).
  2. Offset the top duplicate slightly right-up and apply **Boolean `Subtract`** to carve a smooth left-belly crescent highlight.
  3. Fill with bright pastel pink (`#F069BA` / `#F779AE`) — instantly sells a glossy, rounded volume without soft airbrush blurs.
  4. *(Optional)* Press `Ctrl+E` (Flatten) on Boolean results to clean stray nodes.

### Step 3: Modular Calyx Leaves & Stem via Components (`08:29–12:20`)
- Draw one stylized heart/bilobed leaf (`Vector 365`, `37.24 × 33.9` px):
  - **Leaf Base**: Vibrant lime-green `#74D418` (`100%`).
  - **Leaf Inner Highlight**: Bright yellow-green blob `#B9EC13` (`100%`).
  - **Leaf Edge Shadow (`Vector 367`, `17.15 × 32.04` px)**: Deep forest green `#0C6B2B` (`100%`) along the inner curve.
- Convert to a **Component (`Ctrl+Alt+K`)**, duplicate & mirror horizontally for left/right leaves (`Component 206`), and add a tapered stem (`Group 392`) between them (`#5DA02F` / `#74D418` with darker `#0C6B2B` left shadow strip).
- Add a subtle dark shadow shape behind the leaves (`#A7143E`) so the green calyx feels seated *on top of* the berry.

### Step 4: Recessed 3D Seeds via Reusable Master Component (`12:21–15:10`)
- Build **one master Seed Component (`Component 209`)** from 3 stacked ellipses:
  1. **Outer Dimple Ring (`Ellipse 348`)**: Dark crimson `#A7143E` (creates recessed socket contrast).
  2. **Seed Body (`Ellipse 349`, `W 10 × H 14` px)**: Warm golden amber `#F9A938` (`100%`) + **`Inner shadow`** (`X: 0, Y: 4, Blur: 0, Spread: 0, #000000 @ 25%` for crisp cel-shaded depth).
  3. **Specular Seed Glint (`Ellipse 350`, `W 3 × H 4` px, `X: 4, Y: 5`)**: Cream-yellow `#FFE674` (`100%`) at top-left.
- Scatter instances across the strawberry body, subtly scaling/rotating along the silhouette curvature. Updating the master seed updates every seed simultaneously.

### Step 5: Double-Outline Sticker Finish via `Union` (`15:25–16:38`)
- **Problem**: Stroking individual sub-layers creates ugly intersecting borders where leaves meet body.
- **Exact Solution**:
  1. Duplicate the outer silhouette layers (`Ellipse 343` + leaves + stem — omit seeds & inner crescents), **Detach Instance** on any duplicated components, and apply **Boolean `Union`** (`W 147 × H 188.41`).
  2. Send `Union` behind the icon group (`[`).
  3. **Inner Colored Outline**: Apply **`Stroke` -> `Outside`, Weight `7`, `#6F0928`** (dark berry-wine border that grounds the leaves + body together without harsh pure `#000000` black).
  4. **Outer White Game-Icon Sticker Border**: Wrap/duplicate the silhouette behind with **`Stroke` -> `Outside`, Weight `3`, `#FFFFFF` (`100%`)** (exact same white sticker treatment seen on the Star Potion bottle `#2CC2A5`–`#FFF4B2`!).

---

## 3. Why It Looks Pro Instead of Amateur Clip-Art
1. **Colored Dark Outlines (`#6F0928`) Instead of Pure `#000000` Black**: Harmonizing the `7px` inner outline with deep crimson keeps the icon vibrant and edible instead of heavy comic-book ink.
2. **Curvature-Matched Boolean Crescents**: Subtracting offset copies of the *exact* body path guarantees highlight & shadow bands hug the silhouette curvature with zero wobble.
3. **Component-Driven Micro-Contrast**: Each `10x14` seed has its own 3-value stack (dark cavity `#A7143E` + mid `#F9A938` + `3x4` glint `#FFE674`), giving tiny details jewel-like crunch.
4. **Dual-Stroke Sticker Pop (`#6F0928` 7px + `#FFFFFF` 3px)**: Separates the icon cleanly against any Roblox UI card, inventory slot, or dark/bright background.
