STUDIED 2026-12-14
# Skewed Anime HP & Mana Bars in Photoshop (`RobloxVisuals`): trapezoid slice, clipped `Overlay` gloss, and notches
3:24 (204.2s) long, 59.9 fps. Quick Photoshop tutorial designing angled segmented anime-RPG Health (`100/100`) and Mana (`300/300`) HUD bars.

## What the frames show
- **0:00–1:14 (Trapezoid bar + outline border):** draws a sharp slanted horizontal polygon (`0:29.8–0:59.7`), fills dark outline (`1:14.6`), duplicates (`Ctrl+J`), fills red, and scales (`Ctrl+T`) inside the border to create crisp uniform frame edges (`1:29.5`).
- **1:29–2:44 (`Overlay` sheen, segmented Mana bar & live HUD preview):** creates a black lower-half shading strip clipped (`Alt+Click`) above the red fill set to **`Overlay`** (`1:44.4`), groups + duplicates + shrinks underneath for the cyan Mana bar, slices clean segmentation lines matching frame dark (`1:59.4`), adds stroked `100/100` + `300/300` readouts (`2:14.3`), and tests over an anime game viewport (`2:44.1`).

## Technique (my words)
1. **Create angled HUD bars by duplicating the outer black trapezoid and scaling slightly inward for the fill (`Ctrl+T`)** — keeps stroke thickness crisp at sharp corners without rounded blur.
2. **Use a `Clipping Mask` (`Alt+Click`) + black bottom strip in `Overlay` blend mode for instant anime glossy bar shading**, and slice mana/stamina bars with matching background-colored divider ticks.

## What I take / fix
- For animated in-engine Roblox fills on slanted/trapezoid HP bars, export the white outer border + white slanted fill mask cleanly (using `UIGradient.Transparency` step cutoff or `ClipsDescendants`!) rather than stretching static red rectangles inside Studio.
