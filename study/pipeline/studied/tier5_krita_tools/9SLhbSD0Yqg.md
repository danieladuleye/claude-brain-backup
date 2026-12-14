STUDIED 2026-12-14

# Custom MyPaint & Digital Ink Vector Brushes in OpenToonz / Tahoma 2D (Noble Frugal Studio) — `7:22, 30 fps, Noble Frugal Studio`

## What the frames show
- `00:59–02:27`: Compares default **Toonz Raster** vs **Vector** levels in OpenToonz/Tahoma 2D (`both share the same codebase & brush install path`): opens `Style Editor -> Raster`, highlights built-in `Sketch_1` pencil (`01:28`), then switches to `Vector` (`yellow` level icon) showcasing `Set1 Digital Ink 10` tapered vector strokes (`02:27`).
- `02:42–04:55`: Installs custom **MyPaint Raster Brush Packages** (`Dieterle` pack pencil + oil shaders from GitHub): extracts `.zip`, locates the active install root inside OpenToonz **`Browser -> project root`**, copies the folder into `library/mypaint brushes`, and restarts OpenToonz (`04:25–05:09`).
- `05:24–06:53`: Installs **Digital Ink Vector Brushes** from Google Drive into `library/vector brushes` (copying all individual brush files directly rather than a subfolder, `05:39–05:54`) and tests tapered vector ink (`06:23–06:53`).

## Technique (my words)
1. **Locate the true active OpenToonz/Tahoma library via the `Browser` room:** OpenToonz installations can live anywhere (`OpenToonz stuff` vs custom drive), and `Browser -> Project Root` reveals the exact directory containing `library/mypaint brushes` and `library/vector brushes`.
2. **Mind folder vs flat-file structure when installing brushes:** Paste the whole brush pack folder inside `library/mypaint brushes`, but paste unpacked vector brush files directly inside `library/vector brushes`.
3. **Keep `Digital Ink 10` + `Dieterle` oil/pencil brushes ready across both programs:** Same files drop identically into OpenToonz and Tahoma 2D.

## What I take / fix
- Always verify the root folder inside OpenToonz's `Browser` tab before dropping custom brushes so packs don't land in an inactive install directory.
- Pair `Set1 Digital Ink 10` for clean tapered Vector linework with `Dieterle` MyPaint pencil/oil brushes for roughs and painterly fills.
