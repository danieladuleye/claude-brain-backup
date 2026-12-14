# Cartoony UI Tutorial on Roblox (w/ Figma) — Study Note

- **Video**: [The Greatest Cartoony UI Tutorial on Roblox (w/ Figma)](https://www.youtube.com/watch?v=z16zs2v-FNI)
- **Creator**: Kek (41:53)
- **Tools & Assets Used**: Figma (`Slide 16:9 - 1` 1920×1080 canvas), **ResourceHub** (halftone dot textures & pet icon), **Fredoka One** font.
- **Studied Via**: 480p video download, 7 contact sheets (`fps=1/20`), and 20 full-resolution Figma inspector & color-picker frame captures.

---

## 1. Core Architecture & Repeatable Cartoony Recipe

Every interactive panel/button/card in Kek's Cartoony Simulator style shares the exact same **5-layer depth sandwich** (bottom to top in Figma's layer stack):

1. **`WhiteStroke` (Optional Outer Glow/Sticker Rim — used on Pet Cards & Main Frame)**
   - Flattened vector silhouette (`Ctrl+E`) of the outer bounds.
   - Fill: None · Stroke: `#FFFFFF` (or `#83AFAF` draft), **Outside**, Weight `6px`.
   - Effect: `Drop shadow` `X: 0, Y: 0, Blur: 7.5, Spread: 0, #000000 @ 25%` (Pet Cards) or `X: 0, Y: 4, Blur: 0, #000000 @ 25%` (Main Frame).
2. **`BlackStroke` (`Vector`)**
   - Flattened (`Ctrl+E`) combined silhouette of `TopFace` + `BottomLip`.
   - Fill: None · Stroke: `#000000` 100%, **Outside**, Weight `3px` (cards/buttons/header).
3. **`BottomLip` (`Rectangle 2` / `Rectangle 7`)**
   - Same width & `Corner radius: 10`, shifted `4–8px` down (`Y + 4..8`) to form the 3D bottom bevel.
   - Solid darker shade of the main color (e.g., `#C08414` under gold cards).
4. **`TopFace` (`Rectangle 3` / `Rectangle 8` / `Rectangle 14`)**
   - `Corner radius: 10`.
   - Vertical `Linear` gradient (bright top → richer/deeper bottom).
   - **Inner Bevel Highlight Stroke**: **Inside** stroke `Weight: 4px` in a bright highlight tint of the same hue (e.g., `#FFE658` on gold cards).
5. **`GroupMask` / `MaskGroup` (Surface Gloss + Halftone Texture)**
   - First child (`Rectangle 4` / `Rectangle 9`): duplicate of `TopFace` set to **Use as mask** (`Ctrl+Alt+M`).
   - **Diagonal Gloss Stripes** (2× thin/medium rectangles, e.g., `W 57 × H 198`, `Rotation: -30.02°`, `#FFFFFF` / `#D9D9D9` at reduced opacity ~25–40%).
   - **Halftone Dot Overlay** (`image 1` / `image 2` from ResourceHub Effects, e.g. `244 × 225`): **Blend mode `Soft light`**, Opacity `100%` (gives subtle comic-dot shading at the bottom/corners).

---

## 2. Component-by-Component Exact Specs

### A. Main Container (`MainBackground`)
- **Canvas**: `Slide 16:9 - 1` (`1920 × 1080`).
- **`WhiteOutline` (bottom layer)**: `W 1198 × H 680`, `Corner radius: 10`, Fill `#FFFFFF` 100%, Stroke `#FFFFFF` **Outside** `6px`, `Drop shadow` (`X: 0, Y: 4, Blur: 0, #000000 @ 25%`).
- **`BaseFrame` (top layer)**: `W 1198 × H 668`, `Corner radius: 10`, Fill `#FFFFFF` 100%, Stroke `#1F90C0` **Inside** `6px`, **Dashed stroke** (via Stroke `...` settings).

### B. Header Banner (`INVENTORY!`)
- **Dimensions**: `W 620 × H 115` (`Rectangle 14`), `Corner radius: 10`, anchored overlapping top-left corner of `MainBackground`.
- **Fill**: Vertical `Linear` gradient — `0% #478CCD` → deeper sky blue `#2C3D77` / `#3E76D5` bottom lip.
- **Mask Stack**: 2 diagonal gloss bars + halftone dot texture (`Blend mode: Soft light`, `100%`, rotated/mirrored at edges).
- **Outline**: Flattened `Vector` black stroke (`#000000`, **Outside**, `3px`) + soft drop shadow.
- **Title Text**: `INVENTORY!`, **Fredoka One**, white fill `#FFFFFF`, black **Outside** stroke, hard drop shadow (`Blur: 0`).

### C. Search Bar (`SearchBar`)
- **Box (`Rectangle 1`)**: Rounded white rectangle (`#FFFFFF`), `Corner radius: 10`, subtle **Inner shadow** along top/left edges to read as an inset input field.
- **Placeholder Text (`Search...`)**: **Fredoka One**, Regular, `40px`, Fill `#000000` lowered to muted grey opacity (~30–40%).

### D. Action Buttons (`EquipButton` group)
- **Dimensions**:
  - `Equip Best`: `W 229 × H 66`, `Corner radius: 10`.
  - `Delete Mode`: `W 167 × H 66`, `Corner radius: 10`.
  - `Filter`: `W 167 × H 66`, `Corner radius: 10`.
  - Close (`X`) button: square rounded (`Corner radius: 10`), overlapping top-right corner of `MainBackground`.
- **Gradients Observed**:
  - **Green (`Equip Best`)**: Bright lime top `#2CFF19` → `#459934` / `#0BB700` bottom, dark green 3D lip.
  - **Red (`Delete Mode` & `X`)**: `0% #FB5151` → `100% #E81717`, dark red 3D lip.
  - **Grey (`Filter`)**: Light grey `#E6E6E6` → `#7D7D7D`, darker grey 3D lip.
- **Mask Contents**: 2 tilted gloss bars (`W 57 × H 198`, `Rotation: -30.02°`) + 2 halftone dot images (`Soft light`).
- **Button Label**: **Fredoka One**, `#FFFFFF`, black **Outside** stroke + hard drop shadow.

### E. Pet Inventory Cards (`GoldenPetFrames` / `PetFrame`)
- **Grid**: 5 columns × 2 rows inside `MainBackground` (`1127 × 217` per row, `Spacing: 58px` horizontal).
- **Card Dimensions**:
  - Outer `WhiteStroke` / `BlackStroke` vector bounds: `W 179 × H 217`.
  - `TopFace` (`Rectangle 3`): `W 179 × H 209`, `Corner radius: 10`.
- **Gold / Common Variant**:
  - `TopFace` Fill: Vertical `Linear` gradient `0% #FFEA00` → warm gold `#FFA600`.
  - `TopFace` Inside Stroke: `#FFE658` 100%, **Inside**, Weight `4px`.
  - `BottomLip` (`Rectangle 2`): `#C08414`.
- **Purple / Rare Variant**:
  - `TopFace` Fill: Vertical `Linear` gradient `0% #D556FF` → magenta/pink-purple `#E848E1` (tested `#F88B00` sunset stop at 36:25 before finalizing purple-pink).
  - `BottomLip`: dark purple, plus `Drop shadow` (`X: 0, Y: 4, Blur: 4, #000000 @ 25%`) on the frame group.
- **Card Typography**:
  - `Doggy` (top) & `Level 1` (bottom): **Fredoka One**, Regular, `36px`, Fill `#FFFFFF` 100%, Stroke `#000000` 100% **Outside** `3px` + hard drop shadow.
- **Pet Icon**: `Pet Brown Outline 256` placed centered between `Doggy` and `Level 1`.

---

## 3. Chapters & Workflow Timeline
- `00:00` Intro & Figma setup (`Slide 16:9 - 1`)
- `00:37` Main Frame (`BaseFrame` dashed `#1F90C0` + `WhiteOutline` drop shadow)
- `05:30` Search Bar (inset inner shadow + `Fredoka One` `40px`)
- `08:47` Pet Frame (`179 × 217`, double outline `WhiteStroke` + `BlackStroke`, 3D lip, `#FFEA00` gradient, `-30°` gloss bars, `Soft light` halftone, `Doggy` / `Level 1`)
- `19:32` Main Action Buttons (`Equip Best`, `Delete Mode` `#FB5151 → #E81717`, `Filter` `#7D7D7D`)
- `29:03` Close `X` Button
- `31:27` `INVENTORY!` Header (`620 × 115`, `#478CCD` gradient + gloss + halftone)
- `34:58` Final polish: `WhiteOutline` drop shadow (`Blur: 0`), `Purple` rarity row, `#FFE658` `4px` inside highlight stroke on pet cards.
