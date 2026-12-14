STUDIED 2026-12-14

# How I Made a Lip-Sync Animation in Krita (Storyboard, Phonetic Roughs & Camera) — `46:51, 30 fps, Krita`

## What the frames show
- `01:33–14:03`: Uses Krita's **`Storyboard` docker** alongside imported audio (`warns: Bluetooth headphones add lip-sync lag — use wired or monitor!`), adjusting shot durations via `Seconds / Frames` steppers (automatically shifting downstream cuts!) and adding `Dialogue` + `Action` notes (`camera slow zoom / shake`) exported to **A4 PDF** (`12:29`).
- `15:37–28:06`: Builds lip-sync cleanly in passes (`15:37–21:52`): writes phonetic sound labels (`Y, OU, D, T, B, P, E, CH`) directly on a **`lip sync` scratch layer** via `Auto Key Blank`, **duplicates that layer**, steps through frames hitting `Create Blank Frame` (lowered opacity exposes missed un-cleared letters!), then draws color-coded mouth shapes (`20:18`: `"draw mouth shapes stacked on one spot if using Transform Mask later!"`). Attaches a **`Transform Mask`** with **`No Interpolation` (`hold constant`) + bounding keys at cut start/end** (`23:25–28:06`) so mouths snap cleanly onto squished/tilted shots without drifting!
- `29:40–45:17`: Cleans Body / Eyes / Mouth on dedicated layers (`Transform -> Liquify` quick nudge at `31:14`), duplicates each ink layer underneath -> Bucket **`Grow = 3px`** (`39:02–42:10`), saves incremental `.kra` backups (`rough -> line -> color`) before **`Merge with Layer Below`** across shots, and animates slow zooms + panic camera shakes via a master **`Transform Mask`** (`43:43–45:17`).

## Technique (my words)
1. **Duplicate your phonetic `Audio Breakdown` layer to auto-inherit lip-sync frame markers:** Marking phonemes (`OU/D/T/P`) with `Auto Key Blank` first lets you clone exact timing slots for actual mouth drawings and catch un-erased notes via opacity contrast.
2. **Bracket every shot with `No Interpolation` Transform Mask keys before sliding mouths:** Leaving curves on linear or missing start/end boundary keys causes mouths to float across neighboring shots.
3. **Avoid Bluetooth audio during lip sync & split long projects per shot:** Even 80ms Bluetooth lag throws mouth timing off, and multi-shot Krita files bog down during final `Merge with Layer Below`.

## What I take / fix
- Always keep an un-merged backup `.kra` before flattening layers (`line -> color -> merged`), use **wired audio**, and stack mouths on consistent anchor spots when planning Transform Mask tracking (`20:18`).
- Use Krita's **`Storyboard` docker (`seconds/frames` steppers + PDF export)** whenever blocking multi-cut dialogue scenes before animating shot by shot.
