STUDIED 2026-12-14

# Complete Start-to-Finish OpenToonz 1.6 Walk Cycle (`XP-Pen Artist 16 2nd Gen`) — `16:09, 24 fps, Noble Frugal Studio / OpenToonz 1.6`

## What the frames show
- `00:32–02:41`: Creates a `1920x1080 @ 24fps` scene inside an organized project folder (`not just default sandbox`), adds a **`3000x3000` Toonz Raster Level**, and advises turning **Windows Ink OFF** in tablet drivers (`01:36`) for cleaner OpenToonz stroke performance.
- `03:13–08:04`: Animates a simplified chibi game-style walk using **`Sketch_1`**: contact pose 1 (`ground line`, `04:18`) -> contact pose 2 (`Freehand Select Ctrl+C/V` swapping arms/legs, `05:23`) -> higher **passing pose** (`arm swing arc`, `06:27`), spaces onto `4s` then `6s` (`24f` loop), and copies/pastes frame 2 *on the timeline* (`shared frame reference`, so updating frame 2 updates both slots automatically, `07:32`).
- `08:36–15:36`: Cleans up on a new `Lines Final` Toonz Raster level over `36%` Sketch opacity (`Smoothness >= 10`, horizontal canvas flip check, thinner interior lines except eyes, `08:36–10:46`), clones clean head `Ctrl+C/V` across keys and nudges passing head with arrow keys; fills palette swatches (`Freehand Fill` circling tiny corner gaps, **`Auto Paint for Lines`** coloring soft inner iris borders, `11:18–12:55`); finally sets **`Camera BG Alpha = 255`** (white BG instead of black) and toggles **Render Eye icon OFF** on the `Sketch` column (`13:27–15:36` viewer-hide alone still exports roughs!).

## Technique (my words)
1. **Separate Viewer visibility (`small dot`) from Render visibility (`Eyeball`) in OpenToonz:** Turning off Viewer sight hides your roughs while drawing, *but* `Render -> Output` still draws them unless the Render Eyeball icon is unchecked too (`15:36`).
2. **Copy-paste *cell instances* in the X-sheet/timeline for symmetrical loops:** Re-referencing frame `2` instead of duplicating the drawing means any anatomy fix propagates automatically.
3. **Turn `Windows Ink OFF` + crank `Smoothness >= 10` for clean Toonz Raster ink:** Stops cursor jitter and stair-step wobble on high-res (`3000x3000`) cleanup levels.

## What I take / fix
- Always remember OpenToonz's #1 beginner export trap: toggle **Render Eyeball OFF** on Sketch/Ref columns AND push **Camera BG Alpha to 255** before hitting `Render` (`Ctrl+Shift+R`).
- Use `Freehand` Fill Bucket mode in OpenToonz to lasso-scrub tiny missed corner pixels across a cel in one motion instead of zooming in pixel-by-pixel.
