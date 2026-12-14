STUDIED 2026-12-14

# How to Animate in OpenToonz Fast (XP-Pen Artist 22 Plus Walkthrough) — `15:12, 30 fps, OpenToonz 1.7.1`

## What the frames show
- `00:30–03:02`: Installs OpenToonz 1.7.1, sets **Autosave to 7 minutes** (`01:31` against crashes), builds a `1920x1080 @ 24 fps` scene, locks room panels (`Windows -> Workspace -> Lock Room Panels`), and adds a **2100x1300 Toonz Raster Level** on `Column 1` (`02:32` slightly oversized canvas to allow drawing outside camera edges).
- `03:32–08:37`: Animates a bouncing ball (`Shift+, / Shift+.` frame flip), pins frame 1 in Onion Skin using the **blue static reference circle** (`red = relative`, `blue = locked ref`), scales/repositions via Select, extends loop markers or right-click **`Reframe -> Twos / Threes`** (`05:04`), shows vertical `XSheet` column reordering (`06:35`), and fills/edits **Level Palette** indexed colors (`07:36–08:37` editing `Areas` only so color stays under lines, updating shadow color live across every frame simultaneously!).
- `09:38–14:42`: Uses **`Animation -> Effect Schematic`** (`09:38–12:10`): attaches `Light -> Glow` to the highlight layer, then avoids glowing the shadow on the same drawing by inserting **`Toonz Level -> Palette Filter`** nodes on two split wires (`filter out index 3 shadow` on the Glow branch; `filter out index 2 highlight` on the dry XSheet branch!). Exports via `Scene Settings` (`Alpha=255` opaque BG, `Render Output -> AVI`, `C:\OpenToonz stuff\sandbox\outputs`, `12:40–14:42`).

## Technique (my words)
1. **Toonz Palette + `Palette Filter` node lets one level carry non-glowing shadows AND glowing highlights:** Split the same cel wire twice in the Effect Schematic and exclude palette index #3 (shadow) from `Light -> Glow` while keeping clean shadow unblurred on the bypass wire.
2. **Pin a static Onion Skin frame with the upper blue dot:** Locks frame 1 (`rest/loop anchor`) visually across the entire timeline while red circles follow the playhead relatively.
3. **Oversize `Toonz Raster Level` (`2100x1300`) past 1080p bounds:** Prevents cropped strokes during camera pans or edge entries.

## What I take / fix
- Always turn OpenToonz autosave down (`~7 min`) and Lock Room Panels right after configuring toolbars.
- Keep `Fill Bucket` and `Paintbrush` in **`Areas` mode** inside OpenToonz Toonz Raster Levels so ink lines (`Index 1`) stay intact and live-editable across the whole cut from one palette swatch.
