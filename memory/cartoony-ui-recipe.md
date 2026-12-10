---
name: cartoony-ui-recipe
description: "The measured recipe for Roblox front-page cartoony UI in Figma - the two-rect lip that makes depth, brightest-at-top gradients, outline everything, and the layer order that works."
metadata: 
  node_type: memory
  type: reference
  originSessionId: ae038b41-0a8e-4b47-a23c-e8e6b0bd84ad
  modified: 2026-08-22T16:52:35.384Z
---

Learned 2026-08-22 from Kek's Cartoony UI tutorial + studying the reference art,
then built and iterated in Figma through [[figma-mcp]] until it matched. Working
script: `C:\Users\Eriol\figma-mcp\recipes\cartoony.js`.

## The five laws

**1. Depth comes from TWO rects, not a shadow.** A button is an outer rounded
rect in the dark shade that carries the black outline, and a bright inner face
sitting on top, inset from the bottom only. The 8-10px dark lip that shows
underneath *is* the 3D. Do not try to fake it with a drop shadow.

The tutorial does this by duplicating, darkening, offsetting down and flattening
into one shape. The two-rect version looks identical, stays editable, and
**9-slices cleanly** - which the flattened version does not.

**2. Brightest colour at the TOP.** Every fill is a vertical gradient, light at
the top, saturated and deeper at the bottom. That single rule is most of the
style. Saturated hues only; muted colours die in this style.

**3. Outline everything, and never in pure black.** #1A1526 or similar, 4-5px,
`strokeAlign: OUTSIDE`, `strokeJoin: ROUND`. Cards, buttons, plates, icons, and
the text. White text with a thick dark outline is the signature.

**4. Two highlights, not one.** A gloss (white gradient fading to transparent
over the top ~50%, inside a clipping frame) AND an edge light (a same-shape rect
with `strokeAlign: INSIDE`, white, `blendMode: OVERLAY`, ~45% opacity). The edge
light is the detail most people miss and it does a lot of work.

**5. Everything sits on something.** Soft drop shadow, `#0F0B1A66`, offset y 8,
radius 14. Without it the whole thing floats.

## Layer order inside a card (bottom to top)

gradient fill → gloss → edge light → title text → art → level plate. Get this
wrong and the gloss washes out the art. In the Figma API `children[0]` is the
bottom-most, so build in that order.

## Details that matter

- **Font: Fredoka One.** Figma bundles Google Fonts so it is already there - no
  install needed. Fredoka (Bold/Medium/etc) and Fredoka One are both available.
- Level/stat plates are a *darker* shade of the card's own colour, so they read
  as recessed rather than as a second element.
- Ears and other appendages must **overlap** the shape they belong to. My first
  pass had them floating a few px above the head and it looked broken.
- Vertical gradient in the Figma API: `gradientTransform: [[0,1,0],[-1,0,1]]`.
  The identity matrix gives left-to-right.

## Build it in pieces

A ~50-node tree in one `create_nodes` call once ran past the 60s tool timeout
and left a half-built frame. Create the container, then each card/button as its
own call - 5 calls built the whole study in 2.3s.

Relates to [[roblox-ui-craft]] and [[ui-design-principles]]. For getting it into
Roblox, the export side is in [[figma-mcp]]'s notes; keep gradients and strokes
as real UIGradient/UIStroke instances rather than baking them into a PNG.

## THE REAL ANSWER: pro buttons are 9-SLICE IMAGES, not constructions

Measured from Slime RNG's `StylizedButton` (studied 2026-09-07). Its buttons are
**one painted PNG per colour theme** (Grey/Red/Purple/Pink/Green/DarkBlue/Blue),
drawn with `ScaleType = Enum.ScaleType.Slice` and
`SliceCenter = Rect.new(22, 52, 112, 52)`. The bevel, rim light, gloss and lip
are all painted by an artist; the slice just keeps the corners from stretching.
That is why theirs look drawn and a UIStroke build never quite will.

**So: commission or buy a button sheet.** One PNG per colour, sliced. Do not
lift another game's asset ids - that is exactly what got two packs DMCA'd out of
Split a Slime (see [[split-slimes-audit]]).

**Until a sheet exists**, the closest a construction gets - and the thing I got
wrong first time by only doing a gradient + stroke - is FOUR layers, because
depth is TWO RECTANGLES, not a shadow:

    Shell   near-black bg + UIStroke, deep UICorner  -- the hard outline
    Lip     the colour 42% darker, sitting LOW       -- only its bottom sliver shows
    Face    the colour, sitting HIGH, white bg + UIGradient (light top -> dark bottom)
    Gloss   white ~40%-height rounded rect at the top of the face, faded out
            with a UIGradient Transparency NumberSequence
    Rim     light-tint UIStroke on the Face
    Shadow  UIShadow offset DOWN (a centred shadow is a halo, not a shadow)

A UIGradient MULTIPLIES its background, so the Face background must be WHITE and
the gradient carries the colour. Painting a coloured gradient over a coloured
background gives near-black - that mistake cost two passes.

**Measured gradient law (2026-11-25, CfxZidan Stud UI Pack, see vault inbox note):** pro simulator UI keeps V at 90 to 100 and lets saturation rise from top (S 15 to 50) to bottom (S 90+). The hue drifts 15 to 20 degrees across the gradient (yellow H55 to H38, blue H178 to H218). Pure black outlines on a near-black body (V under 10). Measure any reference with `python -I ~/.claude/skills/reel-study/scripts/ui_colors.py frame.png --line x0 y0 x1 y1`.
