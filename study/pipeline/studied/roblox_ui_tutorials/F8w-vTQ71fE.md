# F8w-vTQ71fE — How to Design Custom Roblox Shop UI (Figma to Studio)

- **URL:** https://www.youtube.com/watch?v=F8w-vTQ71fE
- **Tool:** Figma -> Roblox Studio
- **Subject:** Stud-textured Roblox Gamepass Shop modal (`x2 Wins`, `x2 Cash`, `x2 Speed`).

## Step-by-Step Blueprint
1. **Modal Container (`MainBG`):** Create a dark charcoal rectangle (`#353740`) with a thick `#000000` outer border (`6px`) and dark inner drop shadow.
2. **Header Bar (`Header`):** Top bar (`1080x100` proportion) filled with bright lime green (`#19FF19` -> `#0AD40A`), bottom dark green lip (`#008C00`), `#000000` stroke, and a subtle `Universal Stud` tile overlay (`50%` opacity). Left side has a red faceted gem icon + bold white `Shop` title (`Fredoka One` / rounded bold with thick black outline). Right side has a square red close button (`#D90000` with dark bottom lip and bold white `X`).
3. **Gamepass Cards (`Item1..3`):** Three vertical cards inside `Main`, each with `#000000` border, `Universal Stud` tile texture, and distinct gradient fills:
   - `x2 Wins`: warm yellow-gold (`#FFE02E` -> `#F58E0B`) with golden Trophy icon.
   - `x2 Cash`: bright green (`#3DFF3D` -> `#0BB80B`) with green Cash Stack icon.
   - `x2 Speed`: crimson red (`#E61C24` -> `#9E0B12`) with red/white Winged Shoe icon.
4. **Robux Price Pills:** Bottom of each card has a bright green pill button (`#24E624`, dark green bottom lip, `#000000` stroke) containing the white Robux icon and bold price (`299`, `199`, `49`).
