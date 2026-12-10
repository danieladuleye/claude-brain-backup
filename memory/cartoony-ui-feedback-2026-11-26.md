---
name: cartoony-ui-feedback-2026-11-26
description: "Daniel's corrections on the cartoony UI, hex upgrade tree and spin wheel (Figma, 2026-11-26) - square hex bounds, honeycomb with no link lines, no Fredoka One, thinner white outlines, use halftones."
metadata:
  node_type: memory
  type: feedback
  originSessionId: ed1acb49-7950-4c5e-a858-ab5b53268d33
  modified: 2026-11-26T23:09:30.082Z
---

Daniel's verdicts after the first cartoony set in Figma (2026-11-26):

- **Hex upgrade nodes need a square bounding box.** A regular pointy-top hexagon (width = 0.866 x height) "looks squished on some sides". Make width equal height, so every side reads equal. Increase the height to match the width.
- **Upgrade trees are honeycombs: no lines joining the nodes.** Tiles sit edge to edge in a honeycomb grid; adjacency is the connection.
- **No Fredoka One, even for cartoony.** He finds it ugly, though it's the most common cartoony font. Pick another bold rounded display font, show him, and keep it consistent.
- **The white outer outline on cartoony buttons and blocks is too thick.** It was a 9 px OUTSIDE white stroke (6 px visible past the 3 px black). Thin it noticeably.
- **Use halftones** (and similar shiny textures) where the reference style uses them. Kek's cartoony tutorial uses halftone dots, and ui-resources.com has plenty. Textures and effects are fine; the no-images rule was only about icons on frames.
- **The spin wheel was a "good try" but needs tons of work** to be perfect. The cartoony set otherwise passed ("everything is good").
- **From now on, read video descriptions** and use any resources linked there (fetch the description with yt-dlp).

Second round (same day, on the rebuilt honeycomb and kit):
- **Honeycomb gap was too tiny** at 10 px on 150 px tiles; now 26.
- **No gloss band on hex nodes** ("thats ass"). Hexes are outline + lip + rim + gradient face only.
- **White outline thinner again:** blocks now 4 px OUTSIDE white past 3 px black (1 px visible), hexes 5 px grow past 3.
- **Halftones must blend smoothly:** white dot PNGs with blendMode OVERLAY at about 0.5 opacity, clipped to the face, so they tint with the face colour. Corner piece bottom-left on buttons and cards, the dot fade along the bottom of headers. Figma image hash = SHA-1 of the file bytes (`recipes/halftones.py`).

Spin wheel round (same day): v2 liked ("just the wheel is good") once polished. He rejected the **stand** under the wheel and the **sunburst** behind it; wants the **plain triangle pointer** (not a pin), sitting above the rim so it never covers slice text; **rim bulbs must sit exactly on the centre line of the gold band** (compute band = (groove outer edge + rim edge) / 2). Text must never wrap: `recipes/fit_text.py` (run by rebuild.py) has Figma measure each one-line label and shrink it.

**Why:** these are his direct visual corrections. **How to apply:** apply them in `figma-mcp\recipes` (cartoony_inventory.py, cartoony_kit.py, hex_tree.py, spin_wheel.py) before building anything more. Related: [[roblox-ui-craft]], [[ui-assets-and-restraint]].
