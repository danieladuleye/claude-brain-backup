STUDIED 2026-12-14

# Anime(tion) Timesheets and Camerawork - Part 1 (Dong Chang) — `10:25, 24 fps, Dong Chang`

## What the frames show
- `00:20.8–03:49.2`: Reads a Japanese studio **Timesheet** (`A`-cel bottom-to-top in Japan, vs top-to-bottom Western): top header (`cut`, `seconds+frames`, flipped fraction page `1/2`, `memo`); body columns (**Genga keyframes** circled `①`, **inbetweens** dashed `-` or loop-circled `○`, unused frame `X`, end of cut hatched `///`; **Audio**; **Douga/IB renumber**; **Camera**). Shows `Book` (BG overlays/underlays) stacking order (`01:23–03:28`).
- `03:49.2–06:35.8`: Covers **Pan** (`A -> B` frame boxes + arrow, cross out unused original box at `04:30.8`), **Tsukepan / Skip Pan** (`04:51.6–05:12.5`: fixed standard character cel + oversized panning BG using notched Arabic-numeral spacing ticks `1..N`), and **Memoripan / Memory Pan** (`05:33.3–05:54.1`: *both* character cel and BG oversized so camera tracks action while moving across the set).
- `06:15.0–10:04.1`: Covers **Track Up / Back (`T.U./T.B.`)** (`06:15.0`), **Quick Track Up/Back (`Q.T.U./Q.T.B.`)** (`06:56.6–07:17.5`: adds **fairing/cushion** slowdown point marked with **katakana `ア`** ~6 frames into a 1s move), **Follow** (`07:38.3–08:40.8`: driving car — either `A-cell Follow 3mm/frame` moving left vs BG static, or `BG Hiki / BG Pull` 3mm/frame right), **Slide** (`09:01.6–09:22.5`: moving a cel/book layer using **katakana `ア → イ`** start/end outline positions), and **Digital Track Up (`DT.U./DT.B.`)** (`09:43.3–10:04.1` scaling a single cel/book independently for multi-plane depth).

## Technique (my words)
1. **Timesheets serve as the single handoff contract to compositing:** Writing explicit `Pan A->B`, `BG Hiki 3mm`, `Tsukepan` tick marks, or `DT.U.` prevents compositors from guessing speed or parallax curves.
2. **Distinguish camera moves vs layer slides cleanly (`A->B` vs `ア->イ`):** Use Latin `A/B` for virtual camera boxes (`Pan`, `T.U.`, `T.B.`) and Japanese katakana (`ア`, `イ`) for individual cel slides (`Slide`) or cushion fairing points (`Q.T.U./Q.T.B.`).
3. **Never confuse `Tsukepan` with `Memoripan`:** If the character walks out of a normal cel frame, it's a `Memoripan` requiring an oversized character cel too — not a `Skip Pan`.

## What I take / fix
- Always separate camera transforms (`Pan/T.U.`) from individual foreground/BG layer offsets (`Slide/DT.U.`) on layouts so multi-plane parallax behaves predictably in post.
- Calculate background pull speeds mathematically (`layout width / frames -> mm per frame`) so sliding feet/wheels never moonwalk against moving ground.
