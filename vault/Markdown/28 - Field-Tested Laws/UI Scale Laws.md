---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (ui-scale-only)
---

# UI Scale Laws

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

**Current rule (2026-11-01):** Scale for layout, deliberate Offset allowed for borders and touch minimums, and TextScaled with no size constraints. See [[Responsive Roblox UI]]. Older wording below that says otherwise is superseded.

Superseded in part on 2026-11-01 by `roblox-sauce-vault`: primary layout stays Scale, but Offset is allowed deliberately for borders and touch-target minimums, per the vault's Responsive Roblox UI note.

When building Roblox GUIs for the user (see `firework-incremental`): **ALWAYS size/position UI with UDim2 Scale. NEVER use Offset.**

**Why:** offset-sized UI breaks across screen sizes/devices; the user was explicit ("ALWAYS USE SCALE. NEVER USE OFFSET").

**How to apply:**
- Every Frame/TextLabel/button: `UDim2.fromScale(...)` (Scale components only, 0 offsets). Use UIAspectRatioConstraint/UITextSizeConstraint + TextScaled where proportions matter.
- **NEVER create ANY UI OR PARTS at runtime (no `Instance.new` for GUIs/parts in scripts). Build every UI element AND every world part in edit mode, then reference it from scripts.** Scripts may only update properties (text, size, transparency) of pre-made instances, not create them. (User was explicit 2026-07-07, and it applies to the junkyard game too — I kept over-creating beams/jars/toasts/parts at runtime and got told off.)
- **Standard text style (junkyard-incremental, likely all games):** FontFace **Montserrat**, weight **Black** (`Enum.FontWeight.Heavy`), TextColor `(255,255,255)`, **TextScaled=true**, UIStroke color `(0,0,0)` Thickness `2` ApplyStrokeMode `Contextual`. Use for everything for consistency.
- **Cash** display always prefixed `$`; **Strength** no prefix. Big numbers use suffix ladder k, m, b, t, qd, **qn**, **sx**, sp, oc, no, dc (short scale).
- Design/persist UI frames (teleport menu, popups, etc.) in **edit mode** so they save with the place.
- Exception: BillboardGui in-world sizes may use studs (scale) semantics; still prefer scale.
- Look at reference games (Ore Incremental screenshots in `firework-incremental`) before designing new UI.

## Scale alone is not enough — lock the container's aspect (2026-09-02)

Pure-scale UI **still deforms**, because scale on both axes ties an element's *shape* to the screen's aspect ratio. Two things bite:

1. **Edit mode and runtime have different canvases.** In edit mode the ScreenGui previews against the full viewport; at runtime `ScreenInsets = CoreUISafeInsets` removes the ~36px topbar (Place1 hotbar: 1365x768 in edit → **1365x710** at runtime). Height shrinks ~7.5%, width doesn't, so everything squishes. This is why "it looks right in edit mode and wrong when I play."
2. **Every device aspect reshapes it.** A cell of `{0.13, 0.9}` inside a scale-sized frame changes shape on 4:3, 16:9, 21:9 and portrait.

**The fix — do this for every panel/bar, not per-element:**
- Put a **UIAspectRatioConstraint** on the *container* with `AspectType = FitWithinMaxSize` (DominantAxis is ignored in this mode). Ratio = the container's pixel aspect in the layout you like. All scale children inside then keep their shape forever, on every screen.
- Never put an ARC on a UIGridLayout child — the layout owns child Size and they fight. Constrain the parent.
- **Drive size from height, use width only as a cap:** set `Size = UDim2.fromScale(0.9, <authored height scale>)`. The generous width scale never binds on wide screens (height does, so 16:9 is pixel-identical to before) but rescues narrow/portrait screens where the bar was otherwise tiny and untappable. Ultrawide is capped instead of stretched.
- **A frame that tweens its own Size needs a wrapper.** Put the ARC on a transparent root and let the animated frame be `{1,1}` inside it — otherwise the ARC turns an unroll animation into a scale-from-centre. Anchor the root to the edge it should stay glued to (AnchorPoint Y=1 for a tray sitting above a hotbar) so it stays put when it shrinks.
- **UICorner in Offset is a bug** — 8px on a 134px desktop tile is a different look than 8px on a 47px phone tile. Convert to `UDim.new(radius/minTileDim, 0)`; the scale is relative to the *smaller* of the frame's dimensions.

Verify by measuring, not eyeballing: playtest and compare `AbsoluteSize.X/AbsoluteSize.Y` of a cell against the edit-mode value, then sweep the FitWithinMaxSize maths over ~10 device shapes and confirm the cell aspect is constant. See [[UI Craft Laws]].

**Trap noticed nearby:** `AutomaticCanvasSize = Y` does **not** count scale-sized children, so a ScrollingFrame whose grid cells are scale-height reports a zero canvas and never scrolls once content exceeds one row.

