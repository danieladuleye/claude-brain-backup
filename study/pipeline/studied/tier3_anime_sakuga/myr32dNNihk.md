STUDIED 2026-12-14

# Coloring Anime Drawings Like Japanese Studios (CSP + RETAS Workflow) — `8:02, 24 fps, Spywi's Mind Palace / Clip Studio Paint`

## What the frames show
- `00:00.0–01:52.5`: Sets up an Auto-Action-ready **Cel Folder** stack (`00:48.2–01:52.5`): **Line Art** (top, `Change Layer Color -> Black` so wrong-color strokes aren't possible), **Flat Color** (middle), and **Color Trace (`Red` / `Blue` Layer-Colored layers at bottom)** so painting flats over trace lines automatically covers/recolors them cleanly (`03:45.0`).
- `02:08.6–03:12.8`: Compares anime studio **RETAS PaintMan** (`02:24.6–02:40.7`) converting pencil scans into **aliased 1-bit pixel lines** (or running `Nicca Ch.` CSP auto-actions / drawing with brush **Anti-Aliasing OFF**) so paint buckets fill cleanly to every border pixel.
- `03:28.9–05:21.4`: **Paint Bucket Settings** (`03:28.9–05:05.3`): **Area Scaling OFF** (`04:33.2` warns against TikTok advice to crank Area Scaling — it bleeds across red/blue trace edges and breaks line thickness proportions; better to fill stray corner pixels by hand!).
- `05:37.5–07:46.0`: **Smoothing Pass** (`05:37.5–06:25.6`): mirrors **OLM Smoother** in AE via CSP `Filter -> Blur -> Smoothing` (`or Nicca CopySmoothing auto-action`), outputting smoothed cells into a separate top animation folder so every pipeline stage (`Rough -> Color -> Smooth`) stays cleanly exportable as isolated GIFs/passes (`06:57.8–07:29.9`).

## Technique (my words)
1. **Put `Flat Color` *above* `Color Trace` (`red/blue`), under `Line Art` (`black`):** Keeping black ink on top and shadow/highlight trace borders underneath lets flat fills flow across colored lines naturally when repainting each shadow border with its intended cel color.
2. **Never use `Area Scaling` to hide aliased corners:** Flooding extra pixels across trace lines warps small facial/hair proportions; fill 1px acute corners manually with an aliased pen.
3. **Use Layer Color lock on `Line Art` / `Red Trace` / `Blue Trace`:** Locking each layer's display color prevents accidentally drawing shadow lines on ink layers at speed.

## What I take / fix
- Always keep **Area Scaling = 0** during CSP anime flatting and zoom into acute triangle corners to plug 1px leaks rather than letting bucket expansion chew into trace weights.
- Duplicate finished aliased color folders into a dedicated top **`Smooth`** animation folder before running `CopySmoothing` so raw aliased passes stay intact for After Effects (`OLM Smoother`).
