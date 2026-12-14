STUDIED 2026-12-14

# Scanning Paper Drawings into OpenToonz (`CZUR` Camera + Cleanup + TGA Fix) — `10:40, 23.98 fps, Noble Frugal Studio`

## What the frames show
- `00:21–04:37`: Unboxes a **`CZUR`** overhead scanner + foot pedal over a **`GAOMON GB3` light pad** + taped registration strip (`01:04–01:46`). Imports paper roughs into OpenToonz either directly as a **live camera** (`Scan & Cleanup -> Camera Capture`, `01:46–02:08`) or batch-scanned JPEGs from CZUR software (`02:50–03:33` drag-drop onto timeline).
- `04:58–07:49`: Demonstrates real-time **`Camera Capture` -> `Subcamera`** cropping (`05:20–06:45`, creating Level `B` so captured frame dimensions don't conflict with Level `A`), hits an OpenToonz **`Line Processing` crash**, and reveals the exact fix (`07:06–07:28`): switch capture **file type to `TGA` (`Targa`)** before clicking `Preview Cleanup`!
- `07:28–10:18`: Tunes `Preview Cleanup` thresholds with **`Opacity Check` ON** and **`Anti-Aliasing = None`** (`07:28–08:32`) to kill paper shadows completely, saves the reusable preset (`"Mechanical Pencil H"`), converts scans cleanly into editable **Toonz Raster lines** (`08:53`), and demonstrates erasing/redrawing strokes + filling indexed colors (`red cleanup swatch` + shadows, `09:36–10:18`).

## Technique (my words)
1. **Always switch OpenToonz `Camera Capture` format to `TGA` before running `Cleanup`:** Default capture formats can crash OpenToonz during Line Processing; `TGA` stabilizes cleanup conversion immediately.
2. **Use `Opacity Check` + `Anti-Aliasing = None` in `Cleanup Settings` to nuke paper grain:** Lets you isolate pencil ink cleanly from warm/uneven desk lighting into true bucket-fillable `Toonz Raster` lines.
3. **Create a new Level (`B`) whenever adjusting `Subcamera` crop boundaries:** Prevents captured resolution mismatch warnings against frames already stored on Level `A`.

## What I take / fix
- Keep `Save Scan Settings` presets per pencil/pen weight (`Mechanical Pencil H`, `Fineliner`) once paper lighting is calibrated with `Opacity Check`, rather than re-tuning thresholds every page.
- Tape paper cleanly at top registration pegs over a lit pad under an overhead USB scanner/webcam — instant tactile paper roughs straight into digital ink/paint without a flatbed lid.
