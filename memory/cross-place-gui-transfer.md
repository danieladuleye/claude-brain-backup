---
name: cross-place-gui-transfer
description: "How to move a GUI between two open Studio places now that import_rbxm is dead, plus the UIPageLayout/UIScale traps and which slime file is actually Eriol's code."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 183c9e02-6b46-4d02-a0e5-c1d8d675fd07
  modified: 2026-11-01T15:07:56.605Z
---

From the dummy launch game upgrades port, 2026-09-07.

## Moving a GUI between two open places
- **Update 2026-11-01: `export_rbxm` then `import_rbxm` with a local path worked first try** and carried a whole Frame between places. Try it first; the serialiser below is the fallback if it times out.
- `export_rbxm` still works. In September `import_rbxm` timed out and landed nothing (confirmed twice, local path source).
- Working recipe: in the SOURCE place, walk the tree and emit one row per instance as `{ClassName, Name, parentIndex, {props}}`, capturing only properties that differ from a fresh `Instance.new(ClassName)` probe. Then in the TARGET place, build every instance first and assign `.Parent` in a second pass (so a child never looks for a parent that doesn't exist yet).
- Helper constructors keep it compact: `C(r,g,b)`, `U2(xs,xo,ys,yo)`, `U(s,o)`, `V2`, `R`, `F(family,weight,style)`, `CS{{t,colour}}`, `NS{{t,v,e}}`. `tostring(enumItem)` already emits `Enum.X.Y`, which re-parses directly.
- 75 instances serialised to ~11KB — small enough to pass through the conversation in two `:sub()` chunks. Rebuilt with zero property failures.
- **Image assets do not come with it.** Ids owned by another experience throw "The experience doesn't have access permission to use asset id N". The user has to share access from the Creator Hub or re-upload into the target experience. Nothing scriptable fixes this.

## UI traps this port hit
- **UIPageLayout moves pages via `AbsolutePosition`, not `Position`.** Reading `Position` shows 0,0 for every page and makes the layout look completely inert — it isn't. Measure `AbsolutePosition`.
- Like every UILayout, **UIPageLayout skips invisible children**. Hiding the inactive pages makes it re-lay-out around the one left visible and shove it a full width off a clipped Holder — pages vanish. Leave every page `Visible = true` and let `JumpTo` do the work.
- **Only the FIRST UIScale child is applied.** JuiceKit's `JuiceButtonFX` creates its own `JuiceKitScale`; if the button already carries another UIScale (e.g. an authored `ButtonScale`) the juice animates a dead object and the button has no hover/press. Fix: collapse to one UIScale named `JuiceKitScale`.
- `AutomaticCanvasSize` **cannot measure Scale-sized children**. With a UIGridLayout whose CellSize is in Scale the canvas stays 0 and rows past the first are unreachable. Drive `CanvasSize` off `layout.AbsoluteContentSize.Y` (real pixels) instead.
- A hex tile's size must be set by the controller (`TILE = HexSize * 0.75`, spacing `HexSize * 1.12`), NOT taken from the authored template — the template's own size is deliberately larger than the centre-to-centre distance, so using it makes every tile overlap by more than double.
- `Content` authored at 3.5x the reference viewport is shrunk back by a `ResponsiveUIScale` the controller must set: `scale = min(vpX/1365, vpY/768) * (zoom / 3.5)`. Forget it and the tree renders 3.5 screens wide.

## Which slime file is which
- **Slime Defense RNG** (place 108971358227087) is Eriol's own game — hand-written comments in their voice. Safe to port from. See [[slime-defense-rng]].
- **`slime rng (1).rbxl`** (placeId 0, opened as a local file) is a **decompiled rip of someone else's game** — every module opens with "Saved by UniversalSynSaveInstance (Join to Copy Games)" and a decompilation timestamp, and the code is machine-named (`v24`, `p1`, `u28`). It's built on Vide + Charm + Ripple + Networker + ProfileStore with a 129KB UpgradeTree. Don't clone it into their games; rebuild the idea from their own Slime Defense RNG lineage instead.

Related: [[viewport-3d-preview]], [[roblox-ui-craft]], [[studio-edit-persistence]], [[crate-shop-build]]
