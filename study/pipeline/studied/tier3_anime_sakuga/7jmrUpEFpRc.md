STUDIED 2026-12-14

# The Complete Beginner's Tutorial to Digital Animation in Clip Studio Paint: Animating a Head Turn (Dong Chang) — `28:33, 23.98 fps, Dong Chang / Clip Studio Paint EX`

## What the frames show
- `00:57–03:48`: Creates a `1920x1080`, `24 fps`, `48-frame` (2s) CSP EX canvas (or loads an A4 layout template with peg holes) and builds Animation Folder `A` with sub-foldered cells (`1` -> `raster layer`) exposed on the timeline.
- `04:45–08:34`: Roughs Tanya's screen-left start pose (`A1`), adds hair on a separate layer, builds a Color Set (`blue` shadows, `red` highlights/no-line separation, `yellow`/`light blue` shade fills + red `X` empty markers), then draws the front-facing end key (`A3` labeled `"END"`) with onion skin and frequent back-and-forth flipping.
- `09:31–11:25`: Plans an eye-blink breakdown halfway (`A2`, marked with triangle) on a paper exposure sheet (`A1` ~12f -> `A2` 3f -> `IB` 3f -> `A3` end), then runs a **tie-down (`second key`) pass** (`12:22–14:16`) over lowered-opacity roughs, binding `Ctrl` modifier to temporary canvas rotate + a reset-rotation hotkey, and splits shadow fills by material (`green` hair shadow, `orange` skin shadow).
- `15:13–19:02`: Cleans up (`Clean` folder) with **anti-aliasing OFF** on G-pen (`2.5px`), Curve tool (`2px`), and Eraser (`15:13–17:08`), draws inbetweens with onion skin + flipping (`18:05–19:02`), then switches to `Refer Other Layer` Fill (`tolerance=0`, `area scaling=0`, `anti-aliasing=OFF`, `Refer multiple = Folder`) above a **Draft-marked** color-separation line layer (`20:56–21:53`).
- `22:50–27:36`: Checks missed pixels by toggling **Change Layer Color -> dark/black** on the paint folder (`white` gaps jump out immediately), recolors hair/pupil lines via **Lock Transparent Pixels**, applies `Filter -> Blur -> Smoothing` on merged folder copies (`25:42`) for studio soft line quality, and exports cell PNGs + transparent image sequence (`26:39–27:36`).

## Technique (my words)
1. **Folder-per-cel hierarchy separates rough, shadow-sep, and paint cleanly:** Each cell folder holds independent linework, color-sep lines, and fills without cluttering the main timeline track.
2. **Aliased cleanup -> `Draft` sep-lines -> `Smoothing` post-filter:** Inking and filling strictly with anti-aliasing disabled eliminates halo gaps, and blurring a duplicated merged pass at the end restores broadcast line softness.
3. **Layer Color inversion catches 1px paint leaks:** Temporarily tinting the whole color folder black makes every unfilled pixel glow white over the canvas before using `Paint Unfilled Area`.
4. **Separate rough timing (`A1..A3`) -> tie-down (`Ni-Gen`) -> cleanup (`Douga`):** Fixing Tanya's hair proportions during tie-down/cleanup prevents painting broken silhouettes.

## What I take / fix
- Always keep CSP Curve/G-pen/Fill anti-aliasing OFF during cel cleanup & flatting, mark `iro-wake` lines carefully per tool behavior (Draft for Dong's `Refer Other Layer` pass, non-Draft if using `Doga Fill Tool`), and run `Blur -> Smoothing` only on a duplicated flatten right before export.
- Add `Select previous/next cel`, `Reset rotation`, and temporary `Ctrl -> Rotate` hotkeys before any multi-frame CSP cut.
