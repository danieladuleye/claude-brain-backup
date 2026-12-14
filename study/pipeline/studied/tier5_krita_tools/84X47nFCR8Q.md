STUDIED 2026-12-14

# Ed Tadeo Live Krita Animation Q&A: Clipping Masks, Alpha Lock & HitFilm Compositing — `75:30, 30 fps, Ed Tadeo / Krita 4.4 beta`

## What the frames show
- `00:00–25:10`: Live-streams frame-by-frame cleanup and flatting on a Christmas girl rolling a huge snowball in Krita (`24HD` Cintiq, filmed via camera to eliminate capture lag). Draws loose open lines (`intentional rough comic aesthetic`) over red rough keys before flatting.
- `27:41–42:47`: Shows Krita layer-management architecture (`37:45–40:16`): keeps **Line Art** completely separate above a **`Ctrl+G` Color Group** whose bottom layer is a solid silhouette **Base Color** (`pink jacket/body`) protecting every clipped color layer stacked above it via **Inherit Alpha (Clipping Mask)** (`white snowball`, details), contrasting that against single-layer **`Alpha Lock` (`padlock`)** or `Behind` blending mode for slower PCs (`>20` layers causes Krita RAM lag).
- `45:18–72:59`: Answers pipeline & software questions while working frames (`52:51–70:28` heavy boots & scarf follow-through): composites finished Krita PNG sequences in **HitFilm Express** (free, prefers over DaVinci Resolve/Blender on low-RAM rigs), recommends pairing animation style to BG medium (matching pen/watercolor to *Calvin & Hobbes*, realism to painterly BGs, or cutout collage style), and exports transparent PNG sequences rather than compressed video (`luma/chroma keys` break when characters share key hues).

## Technique (my words)
1. **Group `Line Art` above a `Base Silhouette + Inherit Alpha` color stack:** Blocking the dominant character silhouette first lets every sub-color layer (`snowball`, `boots`, `hair`) paint sloppily inside the clipping boundary cleanly and remain individually recolorable.
2. **Keep an escape valve for Krita lag (`>20` layers):** Duplicate/save-as, purge dead rough layers, or flatten to `Alpha Lock / Behind` single-layer fills when memory chokes.
3. **Export PNG sequences with real transparency instead of chroma-keyed green video:** Green/blue key screens eat into green jackets or blue jeans; PNG sequences drop straight onto painted BGs in HitFilm/Blender.

## What I take / fix
- Always keep `Line Art` above an `Inherit Alpha` silhouette folder when coloring loose/open-line Krita characters (`invert-selection` magic wand only works on closed ink!).
- Match background art treatment directly to character line style (clean vector vs textured ink-wash) so animated layers never look pasted onto mismatched BGs.
