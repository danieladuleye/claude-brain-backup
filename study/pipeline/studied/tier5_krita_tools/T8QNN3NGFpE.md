STUDIED 2026-12-14

# Complete Beginner Krita Animation Workflow (Smears, Hotkeys, Pixel-Grow Fill & Versioning) — `29:28, 30 fps, Krita`

## What the frames show
- `00:00–06:52`: Keeps default illustration toolbars intact and docks only **`Animation Timeline` + `Onion Skin`** via `Settings -> Dockers` (`02:56–04:54`), explains hollow-outline (empty) vs solid-block (drawn) frames + **`Auto Key Blank`**, enables **Brush Smoothing -> Stabilizer**, and tunes Onion Skin (`-1 = Red`, `+1 = Blue/Green`, `-6` for return loop).
- `07:51–16:42`: Animates a fun squash-stretch-smear loop (`07:51–13:45`): roughs `A -> B` with an extreme **stretch smear** (`frame 1 -> 6`), adds anticipation lean + overshoot bounce (`insert multiple hold frames = 2 / 6`), then flips the move backward using **`Mirror Horizontal`** and a **Multiples smear** (`multiple eyes/legs`, `09:49–11:47`), swapping expressions (`smile -> angry`) mid-loop!
- `17:41–28:29`: Imports character sheet via **`Insert as Reference Image`** (moved via `Reference Images` tool so it doesn't clutter timeline layers, `17:41`), maps ergonomic animation hotkeys (`S` blank, `Q/E` insert left/right, `A/D` prev/next keyframe, `W` remove key, `21:37`), cleans up closed ink (`stabilizer ON`), duplicates Line Art into a **`Color` layer** and sets Paint Bucket **`Grow Selection = 2px`** (`23:35–26:32`, explaining **`Colorize Mask` breaks inside Krita animations**, and temporarily using a pink BG to catch gaps!). Finishes with PNG **`Only Unique Frames`** vs full sequence, **`FFmpeg` MP4** setup, and **`Save As` versioned copy -> `Merge with Layer Below` -> shift-select loop paste** (`27:31–28:29`).

## Technique (my words)
1. **Duplicate closed `Line Art -> Color` and bucket-fill with `Grow = 2px` instead of using `Colorize Mask`:** Krita's Colorize Mask tool doesn't behave reliably across animated frames; duplicating ink below and growing bucket fills by `1–2px` eliminates white anti-aliased halos cleanly.
2. **Use `Reference Images Tool` for model sheets:** Keeps character sheets floating crisp and layer-free without triggering empty-timeline issues.
3. **Bind single-hand timeline hotkeys (`A/D/S/W/Q/E`) & version before merging:** Eliminates mouse-hunting on every frame, and saving a backup `.kra` before flattening `Color + Line` protects editable layers while letting you loop-paste scenes cleanly.

## What I take / fix
- Always keep `Bucket Grow = 2px` when flatting on a duplicated Krita layer (`and drop a bright contrasting BG layer temporarily to catch 1px missed spots`).
- Keep `Drop Frames` OFF during timing spot-checks and use `Only Unique Frames` ONLY when exporting individual key cels rather than timed MP4/compositing sequences.
