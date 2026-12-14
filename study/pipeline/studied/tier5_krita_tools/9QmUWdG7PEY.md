STUDIED 2026-12-14

# Krita 5.0 Beta Multiplane Camera Zoom & Transform Mask Keyframing — `14:04, 24 fps, Krita 5.0 beta`

## What the frames show
- `00:28–06:05`: Demonstrates simple 2D camera zoom in Krita (`Totoro`-style forest character walk past): selects character + BG layers (`Ctrl+G` Group) -> right-click **`Add -> Transform Mask`** -> switches to **`Animation Curves`** docker -> creates start keyframe at `frame 72` (`Add Keyframe`) and end zoom keyframe at `frame 102` using the Transform tool + `Shift` proportional zoom (`03:17–06:05`), then selects endpoints and switches from linear to **Bezier Curve handles** (`slow-in / slow-out`, `05:37`).
- `06:34–13:36`: Scales up to a **Multiplane Horror/Zombie Forest Scene** (`Background 0`, `Background 1`, `Midground`, `Foreground` in a group w/ `Lens Blur` filter layer + top adjustment filters: `Color Correction`, `Levels`, `Random Noise`): groups scene layers -> adds `Transform Mask` -> keys sudden horror zoom `frame 72 -> frame 90` (`09:50–11:43` easing `X` axis Bezier).
- `12:11–13:36`: Catches a classic compositing bug (`12:11`): putting the `Random Noise` filter layer *inside* the zoomed group stretches noise pixels up during zoom! Solves it by dragging `Random Noise` / `Levels` / `Color Correction` **outside/above** the transformed camera group so film grain stays fixed at native screen pixel scale (`13:07–13:36`).

## Technique (my words)
1. **Camera zoom in Krita = `Ctrl+G` Group + `Transform Mask` + `Animation Curves` Bezier handles:** Works cleanly without external video editors as long as the whole scene hierarchy sits inside one parent group.
2. **Keep screen-space filters (`Noise`, `Levels`, `LUT/Color`) *outside* the camera `Transform Mask` group:** Dragging grain layers above the grouped scene prevents camera zooms from scaling up pixel noise blocks.
3. **Separate foreground blur cleanly (`FG group + Lens Blur filter`):** Gives multiplane parallax depth directly inside Krita.

## What I take / fix
- Always keep grain/noise/vignette adjustment layers above/outside any `Transform Mask` camera-rig group in Krita (and AE/Blender) so optical texture stays crisp at native output resolution during crash zooms.
- Note `Krita 5 beta` viewport cache sometimes leaves visual artifacts during scrub preview that clear on final export; render a clip before redoing curves.
