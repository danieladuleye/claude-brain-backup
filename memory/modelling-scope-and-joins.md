---
name: modelling-scope-and-joins
description: "Daniel 2026-11-05 — decor gets MESHES (Codex), only shelves/stations/structures are block parts; every block joint must be snapped flush, no overlaps or gaps; stock never clips glass"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 45465b72-f902-4c96-82e6-ad03a8b5644c
  modified: 2026-11-06T01:58:41.508Z
---

On the 2026-11-05 card shop rework, Daniel said I'm "not quite there yet in modelling". Decor (plants, lamps, statues, fountains, trophies, other ornaments) should be meshes. Put those on the Codex image/mesh list and don't rebuild them from parts. Shelves, stations, counters, buildings and other blocky structures stay as Parts.

Rules for any Part build:
- Snap the edges. Each part meets the next face to face at exact coordinates. Never hide a seam by overlapping, never let one part run into another (e.g. a shelf board into the back panel), and never leave a gap. Work out every extent (`centre ± size/2`) before placing.
- Glass displays must be sized to their stock, and stock must fit its enclosure with clearance. A pack or card must never poke through a glass top or a shelf board. Give slots a max height and scale the stock to fit.
- Far-off scenery (the skyscraper border) uses the project's own MaterialVariants (ShopBrick, ShopStone, ShopPanels…), not just Universal.

**Why:** he called the earlier props and shelves "utter bullshit" because joints were sloppy and decor built from parts looked crude.

**How to apply:** before reporting a build, list each part's min/max per axis and check that the neighbours touch exactly. Related: [[roblox-building-doctrine]], [[colour-scheme-law]].
