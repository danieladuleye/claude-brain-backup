---
tags: [ui, figma, icons, vector, cartoony, research]
status: verified-in-figma
---

# Cartoony vector icons, halftones and spin wheel (Figma, 2026-11-26)

Evidence: built and exported in Figma through the figma-mcp bridge, compared side by side with references. Daniel's verdicts are quoted where given. Recipes live in `figma-mcp/recipes`.

## Cartoony 3/4-view icons (studied from @classicdivines' pack in Asset Library)
The pack's `IconPack.psd` holds the icons as smart objects (850 px PSBs, flattened to pixels, so there are no vectors inside). Read with `psd-tools`. The structure every icon shares:
- **Extruded object:** front face plus a darker same-hue side offset down/left (coin side `#f08a10`→`#ffb020`).
- **Recess = dark inner wall + lighter floor shifted toward the light** (coin wall `#e8800e`, step `#f59a12`, floor `#ffb10d`→`#fcc92c`).
- **Light from the top-left:** a lighter sliver along the top-left edge, darker facets bottom-right.
- **Two faint diagonal white bands** across the whole object, clipped to it, at 6 to 8% opacity. At 12 to 16% they look like stripes.
- **No internal outlines.** Every region is a flat or softly graded fill.
- **Outline variant:** ONE thick black outline round the silhouette, about 4% of the icon (22 px on 512), drawn as the same shapes stroked black underneath everything.
- Gem: pale table `#bdf4ff`, crown `#8fe6ff`/`#64d4ff`, girdle band `#45b6ee`, pavilion `#1b84c9`/`#1576b8`/`#0d5f97`/`#0b4c7c`, white edge highlight meeting in a 4-point sparkle.

Generator: `vector_icons.py` writes SVGs; `import_svgs.py` lays them into a Figma frame next to the reference.

**Figma SVG traps (verified):**
- `createNodeFromSvg` ignores a negative viewBox origin. Translate the content instead.
- The imported frame clips, and Figma bounds exclude strokes, so an outline at the edge gets cut. Set `clipsContent` to false.

## Halftones on cartoony blocks
- White halftone PNGs (ui-resources) with **blendMode OVERLAY at about 0.5 opacity**, clipped to the face. They pick up the face colour and read as part of the surface. A plain white layer looks pasted on.
- Corner piece in the bottom-left of buttons and cards; the dot-fade strip along the bottom of headers.
- A Figma image paint's `imageHash` is the **SHA-1 of the file bytes**. Once a file is imported anywhere in the document, specs can reference it by hash.

## Text that never wraps
Recipe width guesses fail across fonts (Titan One "Inventory!" and Montserrat "Puppy" wrapped). `fit_text.py` asks Figma to measure:
1. Set each one-line label to `WIDTH_AND_HEIGHT` and read its natural width.
2. Put back the box, **including x and y** (centred text moves when its auto-resize changes).
3. Lower the font size until the line plus its outside stroke fits.

## Spin wheel (Daniel's verdicts)
- Liked: shaded slices (radial: light at the hub, full colour at the rim), dot overlay, white dividers, chunky gold rim, a pack column with tier tags (from RoxzyFX's Roblox wheel).
- Rejected: a stand under the wheel and a sunburst behind it.
- Pointer: a plain triangle above the rim, never covering slice text.
- Bulbs exactly on the centre line of the gold band: band = (groove outer edge + rim edge) / 2.

Related: [[2026-11-26 - Figma designs to native Studio UI (converter, hexagons, text sizing)]]
