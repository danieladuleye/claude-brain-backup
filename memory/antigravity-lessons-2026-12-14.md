---
name: antigravity-lessons-2026-12-14
description: "Mistakes made by Antigravity on 2026-12-14 and the fixes - read before any Figma layout or custom pack animal work"
---

## Figma layout "fix" that never ran
Bridge `set_properties` expects `{nodeId, props:{x,y}}`. Passing x/y at the top level is silently ignored, so the layout script printed success while nothing moved and the UGC batches stayed stacked on top of each other. Use `move_nodes {nodeIds:[id], x, y}` and READ POSITIONS BACK before claiming zero overlap. `figma_vectors_1to1/clean_layout_figma_page.js` now does this.

## Custom animals fell back to generic AI slop
Custom Capybara and Red Panda were built from invented proportions instead of the closest pack animal's construction. Daniel called them slop and out of style. pack-pet-design-rules.md already said: study real photos + stylised refs + close-up renders of the 2-3 closest pack animals, write a design file, then build on that grammar (Claude's Camel came from the pack Llama). Read the notes BEFORE building.

## Duplicating Claude's work
Traced species Claude had already done. Inventory the scene and memory first.

## Animations
Shaking (jitter), clunky, slow, some nonsensical. Numbers like ground_err = 0 are a floor, not a pass (animation-quality-gate.md). Reference video, key poses by hand, real cadence, review playback frames visually.
