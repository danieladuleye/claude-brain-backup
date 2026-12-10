---
tags: [ui, figma, studio, pipeline, hexagon, textscaled, animation]
status: Built and screenshotted in Edit mode on 2026-11-26 in "roblox shi" (StarterGui.DesignShowcase). The animation controller compiles but hasn't been playtested; Daniel decides when.
---

# Figma designs to native Studio UI

Related: [[2026-11-25 - Kekuzav Stud UI in Figma and Vector Icon Teardown]], [[Cartoony UI recipe]]

## The pipeline
1. A recipe in `C:\Users\Eriol\figma-mcp\recipes` prints a design as figma-mcp `create_nodes` specs:
   - `stud_shop.py`
   - `cartoony_inventory.py`
   - `hex_tree.py`
2. The same spec goes either to Figma (the bridge) or through `spec2luau.py` into a Luau data table.
3. `ServerStorage.DesignBuilder` (Edit mode) turns the table into instances: Frame, UIStroke, UIGradient, UICorner, TextLabel, ScrollingFrame and TextButton. **Every part is native; there are no images,** so everything stays editable and animatable piece by piece.
4. Each recipe's `check()` refuses a layout where a child leaves its parent's padding or overlaps a sibling. That stops the "buttons hugging the bottom" problem before anything is built.

## Laws confirmed in Studio
- **Native hexagon:** a full-width bar (height = half the hexagon's height) plus the same bar rotated +60 and -60 degrees makes a pointy-top hexagon. Put the three bars in a **CanvasGroup** and a UIGradient on the CanvasGroup spans the whole shape with no seams.
  - Outlines are bigger hexagons behind it: push each edge out by e px, so the circumradius grows by e x 2/sqrt(3).
  - The inner rim is a light hexagon with a slightly smaller gradient face on top.
- **Rotation:** Figma rotates about the top-left corner, Roblox about the centre. Convert with the centre: `cx = x + w/2 cos r + h/2 sin r`, `cy = y - w/2 sin r + h/2 cos r`, then Roblox `Rotation = -r`.
- **TextScaled sizing:** TextScaled grows text until it fills the box. Copying the Figma box size made text about 30% too big, and boxes exactly at the font size came out too small.
  - **Use box height = lines x fontSize x 1.12.**
  - Estimate the lines at about 0.58 em per character for heavy display fonts.
  - Anchor the box to the text's top, centre or bottom alignment.
- **Text stroke:** `UIStroke` Contextual + ScaledSize, thickness = stroke px / font size, capped at 0.16.
- **Frame stroke:** ScaledSize thickness = px / the node's shorter side (the same as the StudKit convention).
- **ScrollingFrame:** CanvasSize scale is relative to the scrolling frame's **parent**. The content child inside sizes against the canvas (1, 1).
- **Black panel with an opaque outline:** put the transparency in the fill colour (`#0000009e`), not the layer opacity, or the outline fades too.
- **Tweens run in Edit mode** (measured: a UIScale tween reaches its goal inside the plugin context). That allows animation previews without a playtest.
- `capture_video` needs ffmpeg visible to the robloxstudio MCP server. Without it, preview with screenshots or sample tweened values.
- Overnight the Studio viewport stopped refreshing (identical screenshots) while the screen was asleep, then worked again later.

## Animation (ReplicatedStorage.UIAnim + StarterPlayerScripts.UIController)
- **Opens:** Pop (Back overshoot), Slide (from below), Drop (Bounce), Zoom (big plus tilt) and Burst (Elastic plus spinning Rays).
- **On open:** list and grid children pop in one after another.
- **Buttons:** hover grows (HUD buttons also tilt 4 degrees), press squashes, release springs back. Touch gets its own bounce on Activated.
- **Shine:** one universal sweep, a white bar with soft gradient edges. Width is tied to height with `SizeConstraint = RelativeYY`, so it's the same strip on every button. It sweeps inside a `ShineMask` clip under the text, on hover and every few seconds on HUD and buy buttons.
- **Badges:** "!" badges breathe.
- **Menus:** one at a time, a dim behind them, and tapping the dim closes the menu.
- **Measured** in Edit mode on a Slide open: scale 0.90 overshoots to 1.01 then settles at 1.00, and Y position 0.85 overshoots to 0.47 then settles home at 0.50, all within 0.42 s.
