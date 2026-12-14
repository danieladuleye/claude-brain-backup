STUDIED 2026-12-14
# Modular Glossy Play Button (`Photoshop -> Studio`): white-layer export for live `UIGradient` & scale control
23:18 (1398.3s) long, 30 fps. Detailed workflow (`gfxcomet.com`) building a skewed anime glowing `Play` button in Photoshop, then breaking it into white tintable component PNGs for dynamic styling in Roblox Studio.

## What the frames show
- **0:00–11:11 (Photoshop layered anatomy):** starts from rounded rectangle (`Corner Radius = 5`, `Control+Shift` skew `13px`, `2:14.3`), adds `Gradient Overlay` (`1–2 o'clock`, `4:28.6`), duplicated inner `Ring` stroke (`3px`, `8:57.3`), clipped checkerboard texture erased softly at edges (`Opacity 60 / Flow 40`), Gaussian Blur `Glow` behind (`50%`), diagonal white `Shine` strips (`Overlay` `30–45%`, `6:42.9–11:11.6`), and angled backing `Shadow` + accent `Color` plate (`20:08.9`).
- **11:11–13:25 (Pure-White Modular Asset Export):** converts **`Button_Main`**, **`Button_Ring`**, **`Button_Shine`**, **`Button_Texture`**, **`Button_Glow`**, **`Button_Shadow`**, and **`Button_Color`** to **pure white** (knocking ring/shine outside borders via inverse marquee + contract `5px`) instead of baking fixed purple pixels (`11:11.6`).
- **13:25–20:08 (Roblox Studio dynamic assembly):** imports all 7 white PNGs via `Asset Manager`, sizes parent frame (`557x201`) and glow (`768x410`) with **`Anchor (0.5, 0.5)`** + **`Scale`** + **`UIAspectRatioConstraint`**, re-applies `ImageColor3` + `UIGradient` (`-65°`) per layer in Studio (`15:40.2–17:54.6`), and converts main container into an `ImageButton`.

## Technique (my words)
1. **ALWAYS export custom UI layers (`Main`, `Ring`, `Shine`, `Texture`, `Glow`, `Backing`) as pure white (`#FFFFFF`) alpha PNGs from Photoshop/Figma:** baking purple or green pixels prevents recoloring buttons for Buy/Confirm/Cancel/Locked variants in Studio without uploading 10x more image assets.
2. **Use exact Photoshop bounding-box pixel ratios (`557x201` root, `768x410` glow) -> convert to `Scale` + attach `UIAspectRatioConstraint` inside Studio:** preserves slanted edges and glow alignment cleanly across phones and 4K monitors.
3. **Contract texture cutout masks by `~5px` (`Select -> Modify -> Contract`) before inverting/erasing:** prevents checkerboard/halftone dots from poking past anti-aliased borders.

## What I take / fix
- **7-layer Pure-White Modular UI Export (`Main`, `Ring`, `Shine`, `Texture`, `Glow`, `Shadow`, `Color`) -> Studio `ImageColor3` + `UIGradient` + `UIAspectRatioConstraint`** is the #1 Photoshop-to-Roblox production pattern in this entire UI folder!
- Works identically from Figma or Photopea — zero re-exports needed when changing button rarities or themes!
