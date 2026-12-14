STUDIED 2026-12-14
# Krita 5 Multiplane Parallax BG, Lens Blur & Grade — `17:09, 24.00 fps, Let's Animate`

## What the frames show
- **02:17–08:34:** Imports oversized transparent PNG parallax planes (**Main BG**, **BG2**, **Midground**, **Foreground**) into Krita 5 beta, nests a `228`-frame `4x`-looped yellow-tagged Zombie walk inside a group (`Ctrl+G`), and attaches individual **`Transform Masks`** to each BG layer panning horizontally at **progressively faster speeds** (far sky/BG subtle drag -> Midground moderate -> Foreground sweeping edge-to-edge).
- **09:42:** Scales and positions the Zombie group using a static `Transform Mask` (no animation keyframes required when you only want non-destructive placement/resize).
- **11:25–15:25:** Groups the **Foreground** (`Ctrl+G`) to attach a non-destructive **`Filter Layer -> Blur -> Lens Blur (10)`** for foreground depth-of-field, then stacks master top Adjustment Filter Layers (`Add Noise = 12`, `Levels` contrast, `Color Adjustment` cool blue night grade) before `Render Animation -> FFmpeg`.

## Technique (my words)
1. **Multiplane speed ladder via Transform Masks:** Pan layers proportionally to camera distance (far BG ~10–20%, midground ~50%, foreground 100%+) over identical linear start/end frames so depth reads effortlessly.
2. **Wrap layers in `Ctrl+G` before Filter Layers:** Placing `Lens Blur (10)` inside a dedicated Foreground group isolates the blur purely to the foreground plane instead of softening the Zombie or midground.
3. **Unified post-grade stack on top:** Adding `Add Noise (12)` + `Levels` + `Color Adjustment` at the very top of the layer stack marries crisp vector/cel character art into painted backgrounds.

## What I take / fix
- Never bake resize transforms into animated walk-cycle frames—drop the whole animated layer/group into a `Ctrl+G` parent with an unkeyed `Transform Mask` to resize/reposition the loop across the whole timeline in one click.
- Keep parallax PNGs significantly wider than `1920px` so fast foreground pans never expose blank canvas edges.
