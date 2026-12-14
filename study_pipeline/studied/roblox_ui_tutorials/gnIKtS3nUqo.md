# Stud UI Tutorial on Roblox (w/ Figma) — Study Note

- **Video**: [The Greatest Stud UI Tutorial on Roblox (w/ Figma)](https://www.youtube.com/watch?v=gnIKtS3nUqo)
- **Creator**: Kek (voiced/authored by Hamudi) (1:01:51)
- **Tools & Assets Used**: Figma (`Slide 16:9 - 1` 1920×1080), **UI Resources / ResourceHub** (4×4 stud tile texture, sunburst PNG, Robux white icon, gem & shop/rebirth/index/settings icons), **Vectorize Bitmap** (Photopea) plugin, **Montserrat ExtraBold** font.
- **Studied Via**: 480p video download, full English auto-transcript (`gnIKtS3nUqo.transcript.txt`), 7 contact sheets (`fps=1/30`), and 18 full-resolution Figma inspector & color-picker frame captures.

---

## 1. Core Architecture & Repeatable Stud UI Recipe

Unlike Cartoony UI (rounded corners, halftone dots, white outer border), Stud UI uses **sharp `0px` corners**, **tiled 4×4 stud overlays**, a **bright inside bevel stroke**, and **hard 0-blur cel drop shadows**:

### Standard 3D Stud Panel / Button Stack (`MainShape` + `GroupMask` + `StudTexture`)
1. **`Vector` (Outer Black Outline — bottom of `MainShape`)**
   - Duplicate the top face + bottom 3D lip, **Flatten (`Ctrl+E`)**, delete Fill, apply Stroke `#000000` **Outside**:
     - `5px` on `MainFrame`, `Header`, `HeroFrame`, `DevProducts`, `TopButtons`, `LeftSideButtons` (`Shop`/`Rebirth`/`Index`/`Settings`), `SlowMode`.
     - `3px` on small `+` cash button and `Robux` vector icon.
2. **`Rectangle 2 / Rectangle 11` (Bottom 3D Bevel Lip)**
   - Same width as `TopFace`, shifted down `4–8px`, **Solid** darker shade of the element's hue.
3. **`Rectangle 3 / Rectangle 12` (Main Top Face)**
   - `Corner radius: 0`.
   - Vertical `Linear` gradient (bright top → slightly deeper bottom).
   - **Inside Highlight Stroke** (key Stud UI bevel secret!): **Inside**, `Weight: 3–5px` (`4px` on `Header` & `ExitButton`, `5px` on `RobuxShop`/`Index`, `3px` on `+` button) in a bright cyan/lime/pink/white highlight color.
4. **`GroupMask` (Diagonal Gloss + Optional FX)**
   - Copy of `TopFace` set as mask + 2 angled `#FFFFFF` diagonal gloss stripes (`Overlay` / low opacity).
   - Optional background accents inside mask:
     - **Featured Bundle (`HeroFrame`)**: duplicate of `Gem` icon enlarged & rotated behind at low opacity.
     - **Left HUD Buttons (`RobuxShop`, `Rebirth`, `Index`, `Settings`)**: **Sunburst** PNG from UI Resources set to **`Overlay`** blend mode.
5. **`StudTexture` (`Rectangle 4`)**
   - 4×4 white/grey Roblox Stud tile PNG pasted into Image Fill, **Fill mode: `Tile`**, **Tile scale: `50%`** (or resized in Edit mode / Crop so studs sit evenly in rows).
   - Blend mode: **`Overlay`** (or `Normal` with balanced brightness when `Overlay` is too harsh).

---

## 2. Exact Component & Typography Specs

### A. Background & Main Window (`ShopFrame`)
- **Game Background (`image 1`)**: Locked, `Effects -> Layer blur` (heavy blur so UI pops).
- **Main Panel (`Rectangle 1`)**: `W 875 × H 687`, `Corner radius: 0`, Fill `#000000` at **`50%` opacity**, Stroke `#000000` **Outside** `5px`.
- **Header (`Header` + `ExitButton`)**:
  - Header width `763 × 105` (with `ExitButton` `107 × 105` flush on the right, sharing the `5px` outer black stroke).
  - Header Blue Gradient: bright cyan-blue `#3BD3E9` → `#21BBFF`, `4px` bright cyan **Inside** stroke, `4px`+ dark blue bottom lip, 4×4 stud tile.
  - Exit Button Red: red linear gradient, `4px` bright pink-red **Inside** stroke, dark red bottom lip, `Overlay` stud tile.

### B. Typography & Hard 3D Drop Shadow Recipe
- **Font**: **Montserrat — ExtraBold** everywhere!
  - `SHOP!` Header: `64px`, Fill `#FFFFFF`, Stroke `#000000` **Outside** `4px` (**Round** stroke join!), Drop shadow `X: 0, Y: 4, Blur: 0, Spread: 0, Color: #000000 @ 100%`.
  - `X` Exit: `64px` (centered in `107 × 105`), same `4px` stroke + `Y: 4` hard shadow.
  - `BUNDLE` Title: Fill `#FFFF00` / bright yellow, `Montserrat ExtraBold`, black **Outside** stroke + hard shadow.
  - `Short Description`: `Montserrat ExtraBold`, `#FFFFFF`, **Outside** stroke `2px`.
  - `+50 Cash` / `Base` / `Shop` / `Sell`: `Montserrat ExtraBold` (`45px` on `TopButtons` `265 × 64`, `36px` on `DevProducts`).
  - Left HUD labels (`Shop`, `Rebirth`, `Index`, `Settings`): `Montserrat ExtraBold` `25px`, stroke `2–3px`, drop shadow `Y: 2–3, Blur: 0, #000000 100%`.
  - Currency Counter (`$9,999,999`): `Montserrat ExtraBold` `46px`, Fill `#00FF09`, **Outside** **Round** stroke `3px`, Drop shadow `X: 0, Y: 3, Blur: 0, #000000 @ 100%`.

### C. Vectorizing Bitmap Icons inside Figma
- Figma cannot apply clean contours to bitmap PNGs directly (`Vector` stroke outlines the bounding box).
- Workaround taught at `14:41`: Select PNG → `Actions -> Plugins -> Vectorize Bitmap` (Photopea) → `OK` → `Ctrl+S` → inserts grouped SVG vector → drag `Vector` out of group → set Fill `#FFFFFF`, Stroke `#000000` **Outside** `3px` (opacity `100%`), Drop shadow `Y: 3, Blur: 0, #000000 @ 100%`. (Note: for production icons, Hamudi recommends adding strokes directly in Photopea/Photoshop or drawing native vectors).

### D. Color Palettes & Layout Metrics Observed
- **Padding Discipline**: Use `Alt` + hover pixel measurement; Hamudi enforces **uniform `30px` margins** around `HeroFrame` & `DevProducts` (`24px` horizontal gap between the 3 currency cards).
- **Top Teleport Buttons (`TopButtons`, `265 × 64`)**:
  - `Sell`: Red gradient + bright red inside stroke + dark red lip.
  - `Base`: Bright green gradient + bright lime inside stroke + dark green lip.
  - `Shop`: Cyan-blue gradient + `#63E2FF` `3px` **Inside** stroke + dark blue lip.
- **Left HUD Grid (`144 × 147.26` squares + `Slow mode: ON` pill above)**:
  - `Shop`: Cyan (`#00D0FF` top, `#76E6FF` `5px` **Inside** stroke) + Sunburst `Overlay`.
  - `Rebirth`: Pink-magenta (`#FF92AC` → `#DD30B5`) + Sunburst `Overlay`.
  - `Index`: Vibrant green + bright lime inside stroke + Sunburst `Overlay`.
  - `Settings`: Silver-grey (`#FFFFFF` top → grey bottom, bright white inside stroke, dark grey lip) + Sunburst `Overlay`.
- **Currency `+` Button**: `3px` **Inside** bright green stroke, `3px` **Outside** black `Vector` stroke, `+` text with `2px` round stroke + `Y: 2` hard shadow.

---

## 3. Chapters & Workflow Timeline
- `00:00` Intro & `00:47` Figma Basics (`Slide 16:9 - 1`)
- `01:25` Blurred Game Background (`Layer blur`)
- `02:33` Main Frame (`875 × 687`, `#000000 @ 50%`, `5px` Outside stroke)
- `03:50` Header 3D Stack (`Ctrl+D` + `Ctrl+E` flattened `Vector` outline)
- `07:30` Exit Button & `09:29` 4×4 Stud Tile (`Tile 50%`, `Overlay`, `4px` Inside highlight stroke)
- `14:27` `HeroFrame` (`BUNDLE`) & `Vectorize Bitmap` Robux icon (`3px` stroke, `Y: 3` shadow)
- `20:06` Gem Icon + Low-Opacity Background Gem inside `GroupMask`
- `22:00` `DevProducts` (`+50 Cash`, Scale tool `K` to resize buttons without distorting strokes, `30px` padding)
- `34:04` `TopButtons` (`Sell`, `Base`, `Shop` `265 × 64`)
- `39:15` `LeftSideButtons` (`144 × 147`, Sunburst `Overlay`, `Shop`, `Rebirth`, `Index`, `Settings`)
- `51:25` Bottom Currency (`$9,999,999` `#00FF09`, `46px`, `3px` Round stroke + `+` button)
- `56:30` `Slow mode: ON` pill & final alignment (`1:01:30`).
