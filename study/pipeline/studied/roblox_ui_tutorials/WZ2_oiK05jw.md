# WZ2_oiK05jw — How to Design One Letter 3D Coin in Figma

- **URL:** https://www.youtube.com/watch?v=WZ2_oiK05jw
- **Duration:** 8:16
- **Style Category:** Glossy 3D Beveled Game Coin / Currency Badge
- **Reference Closeup:** `C:\Users\Eriol\.gemini\antigravity\brain\bd045711-cdcd-4f94-99e0-0d0cef27883b\scratch\vector_hunt\set4\ref_WZ2_oiK05jw.png`

## Core Techniques Learned
1. **3-Ellipse Stacked 3D Coin Depth System:**
   - **Bottom Extrusion Rim (`Ellipse 3`):** Slightly offset downward (`dy = +12px` at 400x400), filled with rich burnt-bronze/gold gradient (`#E89828` -> `#A85E12`) to create the coin's 3D cylindrical thickness edge.
   - **Main Outer Bevel Ring (`Ellipse 1`):** Centered circle (`r = 148px` at 400x400) with a bright top-to-bottom specular gold linear gradient: creamy ivory-gold `#FFFDF0` (top) -> soft butter-gold `#FCE08B` (mid) -> warm honey-gold `#F5B742` (bottom).
   - **Recessed Inner Coin Well (`Ellipse 2`):** Concentric inner circle (`r = 112px` at 400x400) with an **inverted** vertical linear gradient (`#CD8518` dark inner upper shadow -> `#F2A72A` warm amber mid -> `#FAAC28` bright bottom bounce) plus a crisp dark-amber upper bevel crescent (`#C98212`, `stroke-width: 8` inside) to make the well feel deeply stamped!
2. **Embossed 3D Rounded Letter ("W"):**
   - Uses a plump rounded geometric `"W"` (Gotham Rounded Bold style) built as two stacked vector paths:
     - **3D Shadow/Extrusion Copy:** Shifted `dy = +6px` down, filled with warm burnt-caramel `#C97812` (so the letter casts a crisp 3D raised thickness onto the recessed well).
     - **Top Specular Face Copy:** Centered on top, filled with creamy bright lemon-white vertical gradient (`#FFFFFF` top -> `#FFF3A8` bottom) so it pops with glossy candy-gold sheen!
3. **Color-Way Modularity:**
   - The tutorial proves this exact 5-layer architecture scales instantly to **Gold (`W`)**, **Amethyst Purple (`G`)**, and **Coral Ruby (`Q`)** currency tiers by swapping only the 3 gradient stops.

## Exact Layer Stack (400x400)
1. **Card Backdrop (`#44466B`):** Rich muted indigo-slate canvas from the Figma tutorial frame.
2. **Soft Drop Shadow:** Subtle dark radial shadow beneath the coin.
3. **Coin 3D Extruded Bottom Rim (`Ellipse 3`):** Offset `+11px` down, warm bronze-gold gradient `#E39420` -> `#A65B0E`.
4. **Coin Outer Bevel Face (`Ellipse 1`):** Centered `r = 148`, bright ivory-cream `#FFFCEB` -> warm gold `#F6BA44`.
5. **Coin Inner Recessed Well (`Ellipse 2`):** Centered `r = 112`, dark-top to bright-bottom recessed gradient `#D48A18` -> `#F5AA2A` + top inner shadow crescent `#C27B10`.
6. **Embossed 3D Letter `"W"` Shadow Layer:** Rounded bold `"W"` shifted `+6px` down, `#C97812`.
7. **Embossed 3D Letter `"W"` Specular Face:** Rounded bold `"W"` with `#FFFFFF` -> `#FFF2A0` linear gradient.

## Roblox UI & Game Asset Transferability
- Direct blueprint for **Roblox simulator coins, gems, robux/currency HUD icons, VIP badges, and tier-colored reward tokens**.
