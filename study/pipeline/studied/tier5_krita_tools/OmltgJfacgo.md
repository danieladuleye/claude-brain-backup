STUDIED 2026-12-14

# Krita 5 Beta Slow-In/Slow-Out Background Pan + Character Pass — `15:24, 24 fps, Let's Animate / Krita 5 beta`

## What the frames show
- `00:30.8–04:37.2`: Imports a wide painted forest BG layer (`wide enough to pan across`) plus a 2s-exposed Totoro walk cycle via `File -> Import Animation Frames -> Add Images` (`02:03–02:34`: deletes redundant duplicate odd frames cleanly and sets `Step = 2`), color-codes frame 1 yellow, and **`Ctrl+Drags`** to repeat loop cycles up to frame `178` (`03:04.8–03:35.6`).
- `05:38.9–11:17.7`: Adds a `Transform Mask` to the wide BG layer (`06:40.5`), keys `frame 0` (left edge) -> `frame 178` (`Shift`-constrained slide to right edge), then opens `Animation Curves` (`08:12.9–09:45.3`) to switch **both** the start keyframe AND end keyframe into **Bezier splines** — pulling start tangent upward (`slow-in`) and flattening end tangent right above the blue baseline (`slow-out`) for smooth camera deceleration.
- `11:48.5–14:53.4`: Adds a second `Transform Mask` onto Totoro walking across screen (`11:48.5–12:50.1`), and demonstrates stopping the BG pan early at frame `135` (`Shift`-locked key drag on both curves, `13:20.9–14:53.4`) so the camera settles smoothly onto the forest scenery after Totoro exits frame.

## Technique (my words)
1. **Use `Import Animation Frames (Step = 2)` instead of importing redundant duplicate PNGs:** Prune double-rendered odd images on import and let Krita hold each unique frame cleanly on `2s` (`Step = 2`).
2. **Ease *both* ends of a BG `Transform Mask` pan cleanly in `Animation Curves`:** A straight ramp feels mechanical; enabling Bezier splines on start + end keys lets the camera accelerate gently out of frame 0 and cushion smoothly to a stop (`135`).
3. **Decouple character traversal (`Transform Mask 2`) from BG pan (`Transform Mask 1`):** Match their final hold frame (`135`) cleanly so the walker clears the edge right as the pan cushions to rest.

## What I take / fix
- Always `Ctrl+Drag` highlighted yellow loop markers in Krita timeline to repeat pre-animated walk cycles in seconds instead of copy-pasting via right-click menus.
- Hold `Shift` when dragging camera pan keyframes on canvas and along timeline tracks to keep Y-height or curve anchor aligned.
