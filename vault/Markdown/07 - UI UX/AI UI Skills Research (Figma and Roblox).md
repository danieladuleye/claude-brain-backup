---
tags: [roblox, ui, figma, research, skills, cartoony, juice, nine-slice, pipeline]
date: 2026-11-15
status: research, not built or playtested
aliases: [AI UI skills research, Figma to Roblox UI research]
---

# AI UI Skills Research (Figma and Roblox)

## November 16, 2026 source and Edit review

Follow-through from the same task: the reference surface was identified by Daniel as Weld. Use the selected embossed texture rather than substituting a plain line grid. The latest project preference keeps Weld on header/cards and removes it from all buttons. The user-authored Weld UIGradient transparency curve was read from the live GUI and preserved in source; do not reset live adjustments during a whole-builder pass. The section glow likewise uses a single amber color faded through transparency at both ends.

The five original generated icons rendered in Studio after resolving each uploaded Decal's Texture to an Image ID. Studio EditableImage.Size/ReadPixelsBuffer showed the 1254-square masters became 1024-square readable images in this case. Actual uploaded alpha bounds, not nominal master bounds, therefore drive ImageRectOffset/Size. The currency glyph needed its own upright coin and a crop with 8 actual image pixels of padding. Its final visible height was measured at 1.05 times the price's TextBounds.Y, with aligned vertical centers and a centered combined group. This is a reusable optical-sizing method; the 1024 result is evidence about these uploads, not a universal texture-limit claim. Portrait/landscape Edit checks passed static layout/text/image inspection; runtime and device performance were not tested.

Daniel clarified that the supplied nautical/jet shop examples were native Studio UI with GPT-generated icons. Figma is an optional authoring route, not a prerequisite or established provenance. The current shop request is generic: preserve the examples' contours, surface/text hierarchy, bright card treatment and aligned controls without carrying over fish, rope, shells, aircraft or other theme art. The rejected glossy icon is a reminder to specify actual contour, view and limited painted color values rather than applying a thumbnail's glossy 3D material prompt to 2D UI icons. This is the current task's direction, not a universal replacement for other art styles.

Current owning [StrokeSizingMode documentation](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/StrokeSizingMode.yaml) distinguishes scaled shape strokes (relative to the parent's minimum axis) from scaled text strokes (relative to font size). A converter that divides every text stroke by its frame's minimum axis can therefore mis-size glyph outlines. Preserve the house text-stroke range and review the rendered result. [UIGradient](https://create.roblox.com/docs/reference/engine/classes/UIGradient) now documents Linear, Radial, Conical and Elliptical types with Scale/TileMode; older linear-only advice is dated. The open Studio accepted the Type property and per-corner UICorner in an Edit probe; no claim is made here that every new enum/property was visually tested.

The generic prototype's Edit review caught a ScrollingFrame scaling trap: a child with Y.Scale 0.5 measured 268 px tall against a 536 px AbsoluteCanvasSize, while the visible scroll area was 284 px. Compare the canvas and window explicitly when sizing scroll content. After correction, a second authored portrait composition changed menu aspect and moved controls below the copy, rather than merely shrinking the landscape layout. iPhone 13 portrait/landscape Edit screenshots were captured and the emulator restored off; input, runtime flow and device performance were not tested.

The archived RoClicks thumbnail `contact_sheet.py` converts images to RGB and cover-crops all tiles to 16:9. Do not use it unchanged to judge square transparent icons: contain-fit the square art and inspect alpha on light/dark/checker backgrounds. Repository entry/license review also found that RbxUiStudio's MIT license explicitly excludes linked third-party textures. Current [UI Resources terms](https://ui-resources.com/tos) likewise do not grant a license to every listing; follow the individual original terms. No catalog scraping or third-party effect upload was needed for the native-pattern/generated-icon prototype.

Research for a future skill: Claude building polished cartoony Roblox game UI in Figma and in Studio. The target is the fishing shop reference (blue water-pattern header with fish silhouettes, white chunky italic "Shop" title with a dark outline, tackle-box icon, red rounded X, rope-wrapped gold corners with shells and starfish, dark translucent body, gold ribbon "Exclusives" header).

This note adds to, and doesn't repeat, [[Tackle Soccer Stars UI Study]], [[Roblox Interface Art Direction and Quality Gate]], [[Responsive Roblox UI]], the `roblox-ui-styles` skill and the memory notes `cartoony-ui-recipe`, `ui-design-principles`, `roblox-ui-craft` and `figma-mcp`. **Daniel's rules still win where a source disagrees** (TextScaled without UITextSizeConstraint, ScaledSize strokes, his naming set, white strokes only Inner at 0.85+).

**Evidence labels.** *Doc* = Roblox or Figma reference page read 2026-11-15. *Forum* = DevForum thread read. *Repo* = read in a cloned repo. *Unverified* = claim from one source that I could not confirm. Nothing here was built or tested in Studio.

---

## 1. What changed in the engine in 2025-2026 (this overturns older notes)

| Feature | Status, date | What it gives the cartoony stack | Source |
|---|---|---|---|
| UIStroke upgrades | Full release 2025-12-04 | **Multiple UIStrokes per object** (ordered by `ZIndex`), `StrokeSizingMode.ScaledSize`, `BorderStrokePosition` Inner/Center/Outer, `BorderOffset` (UDim). | Forum 3958036, Doc |
| UIShadow + per-corner UICorner | Full release 2026-06-23 | Native drop shadow: `BlurRadius` (UDim, scale of short side), `Offset`/`Spread` (UDim2), negative `ZIndex`. Blur clamped to 0+. | Forum 4636263, Doc |
| Upgraded UIShadow | Full release 2026-11-05 | `Mode = Text` (glyph shadows), `Inset = true` (inner shadow, pressed states, bevels), `ShowBehindParent = false` (knockout), child UIGradient (multi-tone glow). | Forum 4934553, Doc |
| Upgraded UIGradients | Full release 2026-10-29 | `Type` Linear/Radial/Elliptical/Conical, `Scale` (min 0.001), `TileMode` Clamp/Repeat/Mirror, works on Path2D. **Known banding regression on dark gradients**, fix pending. | Forum 4846594, Doc |
| UI Styling (StyleSheet/StyleRule/StyleQuery) | Full release 2026-01-20 | Tokens, themes, `@ViewportDisplaySizeSmall`, `@PreferredInput*`, `@ReducedMotionEnabledTrue`. | Forum 4275082 |
| Styling Transitions | Full release 2026-07-27 | No-code hover/press tweens per StyleRule (duration, style, direction, delay), previewed at edit time. `RepeatCount`/`Reverses` ignored (Repo, Kitkopika). | Forum 4646870 |

Consequences:

- The memory line "there is no inner UIStroke" is out of date. Inner borders, double rims and stacked outlines are now native: several strokes on one object with `BorderOffset` stepping inward (Repo, PeerapolSelanon: outer 1.5px dark, centre 4-6px bright, inner 1.5px dark, each `Inner`, offsets 0, -outer, -(outer+centre)).
- Inner highlight and pressed-in look: `UIShadow` with `Inset = true` instead of a fake rim frame.
- Glyph drop shadow: `UIShadow Mode = Text`. The two-label text stack (Daniel's house style) still works and stays the default because it is proven in his places; the Text shadow is the cheaper alternative to test.
- Radial glow, vignette and sunburst behind rewards: `UIGradient Type = Radial` or `Conical` + `TileMode = Repeat` can replace some PNGs. Check dark ramps for banding first.
- Known bugs: a UICorner forces `LineJoinMode` back to Round (Forum 3958036). ScaledSize thickness reported inconsistent across devices in one 2026-10 thread (Forum 4929278, unresolved). *Unverified:* UIScale mis-scales ScaledSize strokes (xtrair repo, "March 2026"). Test both before relying on UIScale press tweens on stroked buttons.
- Performance: Roblox advises ≤6 colour stops per UIGradient and not rewriting `Color`/`Transparency` often (animate `Offset`/`Rotation` instead). Never tween UIStroke `Thickness` on text (glyph re-rasterisation, flicker) (Doc). *Unverified* budgets from xtrair: under 300 visible UIStrokes and 100 UIShadows on low-end devices.

---

## 2. Native versus image: the split that every good pipeline uses

The sources split into two camps. Cryptic's GUI says bake everything (face, lip, outline, gloss) into PNGs. Tackle, Daniel's favourite UI, is almost entirely native. The pro answer from xtrair, FigmaForge and RbxUI Studio is hybrid, and it fits the fishing reference exactly:

| Build natively (Frame + UICorner + UIStroke + UIGradient + UIShadow) | Export as an image from Figma |
|---|---|
| Rounded rects, pills, circles, lips, faces, gloss, rims, outlines, drop shadows, inner shadows, linear/radial gradients | Rope edges, gold corner caps, shells, starfish, ribbon tails, fish silhouettes, tackle-box icon, any non-rect shape, dashed strokes, blend-mode textures, noise |
| All changing text (prices, names, counts) | Logo-style title text only if the font is missing from Roblox |

Why: native chrome scales crisply on every device and can be restyled by StyleSheet. Images carry the "drawn" detail that `UICorner` and `UIStroke` can't (they only follow the rectangle). Pro buttons in Slime RNG are one painted 9-slice PNG per colour (memory, `cartoony-ui-recipe`), so a bought or drawn button sheet still beats both when it exists.

---

## 3. Ratios relative to element height (H)

Combined from Tackle measurements, Daniel's skill, the cartoony memory recipe, Cryptic, Kitkopika and RbxUI Studio. Ranges, not laws. Use the middle and check by eye. "Short side" = `min(W, H)`, which is what ScaledSize and UICorner scale use.

| Property | Ratio | Notes |
|---|---|---|
| Lip (dark sliver under the face) | Face height 0.88-0.90 of the button, so the lip shows **10-12% of H** | Tackle 90%. Cryptic 4-6px lip on about 56px = 7-11%. Memory recipe 8-10px. |
| Outer outline (ScaledSize on a wide button = fraction of H) | **0.05-0.07** buttons, **0.01-0.04** big panels | Tackle th0.07 small buttons, th0.01 menus. Figma 3-5px on 56-64px = 5-8%. |
| Inner rim | th 0.04-0.07, `Inner`, white, transparency **0.85-0.875** | Daniel's rule. |
| Corner radius | Buttons **0.20-0.35** (scale), pills 0.5, cards 0.08-0.15, panels 0.02-0.06 | RbxUI: 12-20px on 56px buttons. Cryptic ladder: window 32, panel 24, card 20, button 16, pill full; inner radius = outer minus padding. |
| Text stroke (ScaledSize on text = fraction of font size) | **0.05-0.08** (0.05 small text) | Daniel and Tackle. A thumbnail typography test gives about 7% (search source). Thicker strokes hide gradients (memory). |
| Text shadow layer offset | **0.05 of label height** down (face at Y 0.45) | Tackle. Cryptic: 3px dark copy under about 32px text = 9%. |
| Drop shadow (UIShadow) | Offset Y **0.06-0.10 of H**, BlurRadius **0.15-0.25** of short side, black at 0.5-0.7 | Tackle menu blur 20 at 0.5. Shadow must offset DOWN (a centred one is a halo, memory). |
| Gloss band | Top **40-45%** of the face, white, transparency NumberSequence `{0: 0.75, 0.44: 0.89, 0.45: 1, 1: 1}` | Memory `roblox-ui-craft`. Below 0.68 it washes out. Kitkopika's pill version: 0.45 to 0.92. |
| Icon overflow | Icon **1.2x** plate height, poking above | Tackle stat plates. Header icons break out of the top-left of the frame (RbxUI convention 6). |
| Gradient travel (text) | Luminance range **0.30-0.50**, 0.15-0.25 when text colour matches the background | Memory `roblox-ui-craft`. Invisible under about 20px glyph height. |
| Touch target | ≥44 x 44px rendered, ≥8px apart. On a 1280x720 canvas scaled to a phone (x0.54) design it at **≥82px**, text ≥17px | RbxUI Studio phone math. |

---

## 4. Layer stacks for six cartoony elements

Roblox instance trees, bottom to top, all Scale. Names follow Daniel's base set. Colours are starting points from Tackle and the colour map in `roblox-ui-craft`: `lip = HSV(h+0.045, s*1.18, v*0.42)`, gradients shift hue (yellow to green), never toward white. Gradients need a **white** host colour because they multiply.

### 4.1 Primary button (Buy)

```
Buy            ImageButton or TextButton  Text="" AutoButtonColor=false  BackgroundColor3=lip 036100
  UICorner     0.25 (scale)
  Outline      UIStroke Border, black, th0.07 ScaledSize, Outer
  UIShadow     Offset (0, 0.08) blur 0.2 black 0.6           -- sits on the panel
  UIAspectRatioConstraint  ~2.8-3.2
  Button       Frame  Size (1, 0.88)  AnchorPoint (0.5,0) Position (0.5,0)  white bg
    UICorner   0.25
    UIGradient FFFF00 -> 15FF00, rotation 80
    Rim        UIStroke Border, white, th0.07, Inner, transparency 0.875
    Gloss      Frame (1, 0.45) white, UIGradient transparency {0:0.75, 0.44:0.89, 0.45:1, 1:1}, UICorner 0.25
    Content    Frame (holds the layout, so the Gloss never takes a list slot)
      UIListLayout Horizontal, centre, padding 0.04
      Icon     ImageLabel (Robux), aspect 1, Fit
      Price    TextLabel shadow layer (black text, black stroke 0.08), child Text white at Y 0.45
```

Press: slide `Button` down onto the lip (`Position.Y` to `1 - 0.88`), or UIScale 0.93 on an inner `Visual` (see section 5). Disabled: desaturate the gradient to greys, `Active = false`. Variant: `UIShadow Inset = true` white, small spread, as a soft inner highlight instead of `Rim` (new, untested here).

### 4.2 Close X (red, top-right, overlapping the frame corner)

```
Close          ImageButton  aspect 1  AnchorPoint (0.5,0.5) at the frame's top-right corner (Position (1,0) in frame space, nudged in ~0.25 of its size)
  BackgroundColor3 lip 620000   UICorner 0.25-0.3   Outline black th0.07   UIShadow (0, 0.08) blur 0.2
  Button       Frame (1, 0.88) white, UIGradient FF0000 -> FF6F6F rotation -80, Rim white Inner 0.875
    Gloss      as above
    Icon       the X: TextLabel "X" in the title font with white fill + black stroke 0.08 + shadow layer,
               or two rotated white Frames (±45°, UICorner 0.5 caps) when no font glyph fits
```

Rules: red, top-right, same style everywhere (RbxUI convention 5, Roblox UI/UX doc). Emoji and most symbols (✕) render as tofu in Roblox fonts (Repo, PeerapolSelanon), so never use "✕". Touch size ≥44px rendered even when the art is smaller: keep the hit box `Close` bigger than the visual.

### 4.3 Tab (selected and idle)

```
Tab            TextButton Text=""  in a UIListLayout row
  Visual       Frame AnchorPoint (0.5,0.5)  (scale this, never the layout-owned Tab)
    UIScale
    BackgroundColor3 lip   UICorner: TopLeft/TopRight 0.3, bottom 0 when tabs sit on the panel edge
    Outline    black th0.05
    Button     Frame (1, 0.88) white + UIGradient (tab's own colour), Rim Inner 0.875
      Icon + Text stack
```

Selected = brighter gradient or gold, **bigger** (Size tween 1.18 in a UIListLayout so neighbours part, memory rule: selection on Size, hover/press on UIScale), optional `UIShadow` glow (Spread 0.1, colour of the tab, transparency 0.4). Idle = desaturated or darker. A frame opened from a button wears that button's colours (Daniel's frame law), so tab colour = section colour.

### 4.4 Currency pill (HUD)

Hit games put HUD numbers on **no box**: icon plus a big outlined number (RbxUI convention 1). Tackle's plate dissolves at both ends. Recipe:

```
Cash           Frame  aspect ~3.6  BackgroundTransparency 1
  Plate        Frame black, UIGradient transparency (1, 0.64, 0.47, 0.60, 1) horizontal, UIShadow blur 0.65
  Icon         ImageLabel 1.2x plate height, ZIndex above, pokes out on the left (AnchorPoint (0.5,0.5) on the left edge)
  Amount       TextLabel black shadow layer + child Double at Y -0.05 with UIGradient 55FF00 -> FFFF00 rot -90
               stroke = near-black of the fill's own hue (194B00), th0.06
  Plus         small green button (4.1 at 0.4 scale) on the right that opens the shop
```

Count-up on gain (0.6-1.2s Quad Out) plus an icon punch 1.2 to 1. Suffixes (12.5K, 3.4M).

### 4.5 Item card with rarity

```
Card           ImageButton  aspect 0.9-1.0 (Daniel: never skinny)  BackgroundColor3 = rarity lip
  UICorner 0.12   Outline black th0.02   UIShadow (0, 0.05) blur 0.15
  Button       Frame (1, 0.92) white
    UIGradient rarity ramp rotation 35-45 (Tackle angle for cards), hue-shifting
    Rim        white Inner th0.02 at 0.85
    Watermark  ghost icon rotation 32, transparency 0.72, kept clear of text
    Gloss      top 40%
    Icon       item art, overflows the top edge slightly, its own UIShadow
    Name       text stack, white, same size on every card (TextScaled per Daniel; check sizes match)
    Rarity     word in its own label with the ramp on fill AND stroke (memory: rarity is a word, not a tint)
    Buy        4.1 at small size, or Price row
  Sparkles     only on Legendary and up (ImageLabels, twinkle)
  Shine        Legendary and up: unrotated Frame with UICorner, child UIGradient rotation 25, transparency 1,1,0.25,1,1, Offset sweeps -1.35 to 1.35
```

Rarity ladder players already read (RbxUI, seen across hit games): Common grey `B9C0CC`, Uncommon green `5BD15B`, Rare blue `3BA1FF`, Epic purple `B04BFF`, Legendary gold `FFB020`, Mythic pink-red `FF3B6B`, Secret/Divine = animated rainbow (UIGradient rotation spin). Locked: dark overlay + padlock + requirement. Owned: grey "OWNED" + check. Undiscovered: black silhouette + "??" (strongest collection pattern, Fisch/Fish It teardown).

### 4.6 Panel with ornamented frame (the rope-and-shell fishing shop)

This is the one element that needs images. Native body, image ornaments, all in one CanvasGroup-free tree:

```
Shop           Frame  sized in multiples of Frames holder  UIAspectRatioConstraint  BackgroundTransparency 1
  Body         Frame black 0.45-0.5 transparency, UICorner 0.03, UIShadow blur 0.1, Outline black th0.01, Rim white Inner 0.85
  CoverText    Frame (1, 0.18) lip colour (deep sea blue 003A7E), top corners only (TopLeft/TopRight 0.03, bottom 0)
    Fraso      Frame (1, 0.9) white + UIGradient 0077FF, 78EBFF, 0077FF rotation 90 (glossy band)
      Pattern  ImageLabel white fish-silhouette tile, ScaleType Tile, TileSize ~ (0, 2x stud), ImageTransparency 0.75-0.85, ClipsDescendants on Fraso
               (or the Watermark: seven icon copies at rotation 19, 0.68 — Tackle's version)
  Title        TextLabel "Shop" white, black stroke 0.08, shadow layer, overflowing the header bottom edge
  Icon         tackle-box ImageLabel overflowing the header's top-left, own UIShadow
  Close        4.2 at the top-right corner
  RopeTop/RopeBottom   ImageLabel strip, ScaleType Tile, TileSize = rope segment (Offset is fine here: deliberate texture), or 9-slice with SliceCenter spanning only the repeatable middle
  RopeLeft/RopeRight   vertical strip, same
  CornerTL/TR/BL/BR    ImageLabel gold cap + shell/starfish, AnchorPoint at the matching corner, Size by height (~0.12-0.18 of panel height), UIAspectRatioConstraint 1, ZIndex above ropes, overlapping both edges
  Section      ribbon header: one 9-slice ribbon PNG whose tails sit in the fixed left/right slices, SliceCenter only on the flat middle; text stack on top (gold ribbon, dark-brown outline)
  Inside       Frame transparent with the content grid
```

Why corners are separate pieces: a single 9-slice can only stretch edges, not repeat a twisted rope, and the shells would squash. Fixed corner caps + tiled edge strips is the standard approach in game UI kits (Unity/PlayCanvas tiled slices, itch.io kit threads). Roblox 9-slice stretches, it doesn't tile edges, so tile the rope as separate `Tile` images. Make the rope segment seamless on both ends and let the corner caps hide the joins.

---

## 5. Motion and juice timing table

Sources: RbxUI Studio animation and style docs, Kitkopika juice skill, Cryptic UIEffects.lua, UiUyHerrera runtime, RoyalNoob and omer-metin pattern cards, afrxo motion rules, DevForum button threads. These are design conventions, not Roblox rules.

| Event | Duration | Easing / value |
|---|---|---|
| Hover in | 0.08-0.18s | UIScale 1.06-1.08, Quad Out or Back Out. Skip on touch. |
| Press down | 0.05-0.08s | UIScale 0.92-0.94, Quad Out. Or slide the face onto the lip. |
| Release | 0.15-0.30s | Back Out to 1.06, or a spring impulse to 1.10 then settle. |
| Window open | 0.20-0.35s | UIScale 0.8 to 1 Back Out (cartoony can start at 0.6). Dim fades in. Optional Lighting Blur 0 to 12. |
| Window close | 0.12-0.18s | Quad In, then `Visible = false`. Set `Interactable = false` at the start. |
| Slide-in panel | 0.25-0.35s | Quint or Exponential Out. |
| Tab switch / selected grow | 0.25-0.32s | Size tween 1.18, Quint Out (UiUyHerrera uses 0.32 Quint Out as its "spring"). |
| Grid cascade | per card delay `min(i * 0.035, 0.28)` | Pop each card 0.8 to 1 Back Out. |
| Currency count-up | 0.6-1.2s | Quad Out, icon punch 1.2 to 1. |
| Shine sweep | 0.9-1.2s, repeat every 2.5-3s | UIGradient Offset -1 to 1 (or -1.35 to 1.35), Sine InOut. One shared PreRender loop beats many tweens. |
| Sunburst behind rewards | 360° per 8-20s | Linear, looped. Or `UIGradient Type=Conical` + rotation. |
| Glow pulse | 1.5s | Sine InOut, reverses, looped. |
| Idle bob on the main CTA | ±3px, 1.6s | Sine InOut, looped. |
| Attention wiggle | every 4-6s | Ring: rotation 40, -40, 25, -25, 10, -10, 5, -5, 0, pause 0.7s. Stop once claimed. |
| Toast | in 0.2s, show 3-5s, out 0.3s, gap 0.5s | Merge repeats ("Gold +80", "x5"). |
| Tooltip | after 0.3s hover | |
| HUD fade | in 0.15s, out 0.5s, auto-hide after about 2s | Critical info appears in 0ms. |

Springs (Fraktality `spr`, MIT): `spr.target(obj, damping, frequency, props)`. Damping 0.45-0.68 with frequency 18-26 for bouncy pops, 1.0 with 16-22 for crisp settles. Press damping 0.85, release 0.52 (Kitkopika). Springs keep velocity when hover, leave and click interrupt each other, which plain tween chains don't.

Juice rules that matter more than the numbers:

1. **Hitbox, Visual, UIScale.** The layout-owned button never moves or resizes. An inner `Visual` frame (AnchorPoint 0.5,0.5) carries the UIScale. Lift ZIndex on hover. Padding ≥ `(maxScale - 1) * maxDim * 0.5` so pops don't clip (Kitkopika).
2. **Exactly one UIScale per object** (memory: a second one is silently ignored).
3. **Never animate inside a resting CanvasGroup.** It re-rasterises the whole group every frame a child changes. Use it only for the 0.18-0.25s open/close fade (Kitkopika).
4. **One hero effect per screen.** Glow + shine + sparkles on the one thing to click. Rares get sparkles. Commons get bounce only. At most about 3 looping effects visible (Cryptic).
5. **Respect `GuiService.ReducedMotionEnabled`** (collapse to fades) and stop loops when windows close.
6. **SFX:** preload, debounce hover sounds about 0.035s, vary PlaybackSpeed ±3-5%, clone transient sounds so taps don't cut tails (Kitkopika).
7. Styling Transitions can now carry simple hover/press states with no script (Forum 4646870). Don't drive the same property from a transition and a spring.

---

## 6. Responsive, scale-only layout recipe

Builds on Daniel's existing structure (Frames holder, DeviceSafeInsets, TextScaled). New pieces are marked.

1. **ScreenGui:** `ResetOnSpawn=false`, `ZIndexBehavior=Sibling`. Interactive UI on `ScreenInsets = CoreUISafeInsets` (Roblox recommends it for buttons and status). Full-screen dims and vignettes in a separate ScreenGui on `None`. Each ScreenGui has its own canvas, so measure against `FindFirstAncestorWhichIsA("LayerCollector")`.
2. **Design canvas:** author at 1920x1080 (or 1280x720) and check an 844x390 phone frame for every screen. Figma root frame = that size, all Scale values derive from it.
3. **px to Scale** (xtrair): `Size = (w/pw, h/ph)`. `Position = ((x + w*ax)/pw, (y + h*ay)/ph)`. Corner = `r / min(w,h)` (max 0.5). Stroke th = `weight / min(w,h)` (ScaledSize). List padding = `gap/pw` (horizontal) or `gap/ph`. Round to 4 decimals. If the parent has UIPadding, use its inner size.
4. **Anchors:** 0.5,0.5 for panels, buttons, icons. Edge anchors only for edge-pinned HUD (currency top-left `(0,0)`, side menu `(0,0.5)`, hotbar `(0.5,1)`) and left-growing bars `(0,0.5)`.
5. **Aspect locks:** `UIAspectRatioConstraint` on every menu, card, square button and exported image (`AspectRatio = exportW / exportH`). Never on a UIGridLayout child (constrain the parent). Add `UISizeConstraint.MaxSize` so 4K and ultrawide don't balloon.
6. **Portrait:** flip the panel aspect to about 0.8 when `view.Y > view.X` and derive row height from row width (memory). Or reflow with a `StyleQuery` (`AspectRatioRange`) or `@ViewportDisplaySizeSmall` rule: fewer columns, side preview into a detail view. Reflow before shrinking tap targets.
7. **Strokes and corners:** `StrokeSizingMode = ScaledSize` everywhere, UICorner in scale. Re-check on phone and 4K by AbsoluteSize, since ScaledSize depends on the parent's size.
8. **9-slice ornaments across devices** (new, Forum 1879005 and 571649): SliceScale is in screen pixels, so borders look fat on phones. Fix: store a `Constant` attribute = the parent's AbsoluteSize.Y at the design resolution, then `SliceScale = baseSliceScale * AbsoluteSize.Y / Constant`, updated on `AbsoluteSize` change. Only works under aspect-locked ancestors.
9. **Grids in scrollers:** don't use Y-Scale `CellSize` with `AutomaticCanvasSize = Y`. Compute pixel `CellSize` from `AbsoluteWindowSize.X` with `VerticalScrollBarInset = Always`, or use aspect-locked scale cells (Kitkopika). Add UIPadding on all sides when children have strokes.
10. **Reserved areas:** Roblox top bar (Studio 0.743 measured 58px on every preset, Repo scenario-labs, *unverified on devices*), thumbstick lower-left, jump button lower-right (measure `PlayerGui.TouchGui`), TV overscan: keep important UI inside about 90-93% of the screen on console (omer-metin title/action safe).
11. **Console and controller:** `Selectable`, set `GuiService.SelectedObject` on open to a visible control, `SelectionGroup = true` on the window root with `SelectionBehavior* = Stop` at the edges, B unwinds one layer, restore the opener on close, clear selection when gameplay resumes (Repo, TabooHarmony). Use `ViewportDisplaySize` and `PreferredInput`, never `IsTenFootInterface`.
12. **Whole-GUI UIScale:** conflicting advice. RbxUI Studio scales the whole UI by `min(W/1280, H/720)`. boatbomber (RDC 2024 panel, via scenario-labs) says a UIScale on the whole ScreenGui "breaks everything". Daniel's Frames holder already does the job; don't add one.
13. **Device matrix:** 667x375 small phone with touch controls, about 780x360 Android, 844x390 iPhone, 1024x768 tablet, 1920x1080 desktop, console 1080p and 4K with Xbox and PlayStation controllers. Measure AbsoluteSize before judging screenshots. Test states together (window open + toast + chat), not screens alone.

---

## 7. Figma to Roblox pipeline

Daniel already has `C:\Users\Eriol\figma-mcp` with `export_roblox` (Luau builder + design.json + manifest + raster PNGs, scale-only, no silent font substitution). Its gaps against what the other converters do: **gradients get rasterised** (they can now be native, including radial), **no 9-slice output**, **no alpha-bleed step**, **no upload or asset cache**. The steps below fill those gaps.

### 7.1 Build in Figma

- Pages: `00 Style` (palette, type, effect styles, the layer-stack demo), `01 Components` (Button, Close, Tab, CurrencyPill, Card, Panel, Ribbon, ProgressBar, Toggle), one page per screen. Frames 1920x1080 + an 844x390 check frame (Cryptic).
- Variants: Button Colour x State (Default/Hover/Pressed/Disabled), Card Rarity x State (Default/Selected/Locked/Owned).
- Use Frames, not Groups or Rectangles: groups have no bounds or clipping (xtrair, Kitkopika). Integer coordinates.
- Layer names = Roblox names (`Buy`, `Close`, `CoverText`). Tag what is an image: RoImport uses suffixes such as `_Image`, `_Slice`, `_Tile`, `_Lock`, `_Button`. FigmaForge uses `[Flatten]` and a `$` prefix for dynamic text. UiUyHerrera puts effects in the name (`_pop`, `_squish`, `_grow`, `_cascade`). Pick one convention for our exporter.
- Keep text as text, in a font Roblox has: FredokaOne (Regular only), LuckiestGuy, Bangers, Cartoon, PermanentMarker, BuilderSans family, Nunito, Montserrat, Fira Sans (Tackle's family `12187374954`). Figma has "Fredoka" Bold, not "Fredoka One" (Cryptic). LuckiestGuy leaves small holes inside some glyphs under UIStroke (Forum 3283340). *Unverified:* which Roblox families have an italic style for a chunky italic "Shop": test `Font.new(family, Heavy/Black, Enum.FontStyle.Italic)` in Studio, Roblox has Rotation but no skew, so bake the title as an image if no italic exists.
- Figma Plugin API facts for building (Doc): colours are 0-1 and paint opacity is separate; fills and strokes are read-only arrays (clone and reassign); vertical gradient `gradientTransform [[0,1,0],[-1,0,1]]` (memory); gradient types LINEAR/RADIAL/ANGULAR/DIAMOND; ImagePaint `scaleMode` FILL/FIT/CROP/TILE with `scalingFactor` for TILE (use TILE for the fish pattern preview); effects DROP_SHADOW (spread, showShadowBehindNode), INNER_SHADOW, LAYER_BLUR, plus beta NOISE, TEXTURE and GLASS. Load fonts before any text edit, `await` everything, return every created ID (official `figma-use` skill).
- Highlights in Figma use blend modes (Overlay/Soft Light). **Roblox UI has no blend modes**, so either bake them into the exported PNG or rebuild as white/black alpha layers tinted with ImageColor3 (RbxUI Studio does this automatically on import).

### 7.2 Export

1. Hide text layers, export each image element on its own: PNG, transparent, **@2x but longest side ≤1024** (Roblox downscales larger images and blurs them). Big art: tile into ≤1024 pieces.
2. **4px transparent margin** around the art (Kitkopika) and include outlines and outer glow in the image. Size the ImageLabel to the exported bounds, not the shape. Note: Figma's ExportSettings don't document whether effects outside the node bounds are included (Doc), so check the PNG size.
3. **Tintable pieces in white** (`#FFFFFF`): gloss, glow, sparkles, badges, the fish pattern, the rope if it should be recoloured. Colour in Studio with ImageColor3 or UIGradient (both multiply). One upload, many colours.
4. Icons on a consistent canvas (for example 256x256) so pivots line up. Many small icons: one 1024 sprite sheet + `ImageRectOffset`/`ImageRectSize`.
5. **Alpha-bleed every PNG** before upload. Editors and Roblox store fully transparent pixels as black, and bilinear scaling bleeds that black into the edges. Tools: Corecii pixelfix (Node, drag and drop, overwrites in place), dphfox pixelquix (Rust, fast). Cloned, not run.

### 7.3 9-slice numbers

- `ScaleType = Slice`, `SliceCenter = Rect(left, top, right, bottom)` in **source-image pixels** of the stretchable middle. The 9-slice editor shows distances from each edge instead, which are different numbers (Doc, Forum 4092984).
- Square frame of size S with symmetric corners: `Rect(S/2, S/2, S/2, S/2)` works (Kenney 96x96 frame: `48,48,48,48`, Forum 4092984). Rounded box 64x64 with 16px corners: `Rect(16,16,48,48)` (RbxUI).
- General formula for a W x H export at @2x with 1x corner radius r and margin m (px in the file): `SliceCenter = Rect(2r + m, 2r + m, W - 2r - m, H - 2r - m)`, `SliceScale = 0.5` so corners render at their 1x size (Kitkopika, xtrair).
- Art that should never stretch vertically (ribbon, rope strip): set both Y values to 0 and use SliceScale to fit the height, for example image 240 tall shown at 480 needs SliceScale 2 (Forum 558297). Corners never upscale beyond their pixels, so export at the largest size the corner will be seen.
- Per-device consistency: section 6 step 8.
- Squircle corners: `supercorner` (MIT) generates Figma-style smoothed corners as 9-slice image content.

### 7.4 Upload and assemble

- Upload: the Studio MCP's `upload_asset`, the Asset Manager bulk import, or Open Cloud `POST https://apis.roblox.com/assets/v1/assets` (multipart, `assetType`, `creationContext`, API key with asset read/write; ≤20MB, <8000x8000; poll `operations/{id}` for `assetId` and moderation) (Doc). Images can't be updated, only re-created.
- **Decal versus Image id trap:** an ImageLabel won't render a Decal id (memory). Open Cloud's docs only list `Decal` for images; FigmaForge says to upload as `Image` because Decal is limited to 420x420 (*unverified*). Check the returned id renders in an ImageLabel before wiring it.
- Moderation: images render blank until approved. That's not a layout bug. Images can report `IsLoaded = true` and still be blank on the first screenshot (Tackle study).
- Keep a table `layer name -> rbxassetid -> SliceCenter -> SliceScale` and a content-hash cache so re-exports don't re-upload (FigmaForge `.figmaforge-image-cache.json`, saves about 80% upload time on incremental runs, its claim).
- Assemble in Edit mode into the permanent hierarchy (Daniel's edit-mode-only rule), then wire behaviour. Uploading is a separate step that needs Daniel's go-ahead.
- Verify: render, screenshot, compare to the Figma frame at the same pixel size. PeerapolSelanon's loop samples colours from the mockup PNG and scores similarity by region, which is a useful idea to copy into `compare_renders`.

### 7.5 Other converters (studied, not installed)

| Tool | Approach | Worth taking |
|---|---|---|
| FigmaForge (RaRdq, MIT) | Everything is a PNG except `$` dynamic text; rbxmx via Rojo | Image cache, incremental diff, auto `_Interact` hit overlay on baked buttons, batch export under Figma's 30s timeout |
| FigmaToRoblox (UiUyHerrera, MIT) | Figma plugin, local server, 6-letter code in Studio, Open Cloud upload | Effect tags in layer names, generated typed `UI` module |
| Figma to Roblox (NoTwistedHere, MPL) | rbxmx export, Open Cloud upload | Name-based button/scroll detection |
| Figblox (lopi-py, MIT) | Dev Mode codegen to React/Fusion/vanilla, needs a 1920x1080 frame | Codegen idea only |
| RoImport, UILint, GuiForge, Figma Importer Assistant, Bloxig, FigBloxUI | DevForum plugins, some paid | RoImport tag list; UILint's linter (Offset sizes, clipped text, ZIndex) |
| RbxUI Studio (MarkRuiz00, MIT) | JSON scene, local renderer, MCP, Figma copy-paste both ways | Blend-mode-to-mask conversion, phone-view checks |

---

## 8. Icons and assets

- **Sources:** ui-resources.com (1,133 community resources: studs, sunbursts, sparkles, halftones; licence per author, credit them), Kenney (free, follow its terms), Google Material Symbols, Lucide/Feather ports, Iconify MCP (GPL server; icon licences vary per set). Check `Assets\04 Asset Library` and its licence folder first (Daniel's rule).
- **Never reuse another game's asset ids.** That is what got two packs DMCA'd from Split a Slime.
- **Icon recipe for cartoony:** white silhouette SVG, then in Figma add a dark outline (Figma stroke, bake it: UIStroke outlines the box, not the pixels), a darker offset copy for depth, and a top gloss. Export white for tinting where colour should vary.
- **Fish-silhouette pattern:** one seamless white tile with 3-5 silhouettes at varied angles, ScaleType Tile, ImageTransparency 0.75-0.85 over the header gradient, clipped by the header.
- **AI-made icons:** none of the repos generate raster icons well. Scenario (scenario-labs skills) is a paid generator; treat any generated art as a draft to redraw (Daniel's no-AI-slop rule).

---

## 9. Pre-ship checklist (additions to [[UI Polish Checklist]])

- [ ] Every border stroke is `ApplyStrokeMode = Border`, ScaledSize, with a deliberate `BorderStrokePosition`. White strokes only Inner at 0.85+.
- [ ] Lip shows 10-12% of H; face gradient on a white host; gloss outside any UIListLayout.
- [ ] One hot-action colour per screen; one hero effect; ≤3 looping effects.
- [ ] No glyphs outside ASCII except `•` and `›` in labels (tofu check).
- [ ] PNGs: ≤1024, 4px margin, alpha-bled, white if tintable, aspect-locked, SliceCenter recorded.
- [ ] 9-slice borders checked on phone and desktop at the same visual thickness.
- [ ] Hover/press on an inner Visual UIScale, never on layout-owned Size; one UIScale per object.
- [ ] No animation inside a resting CanvasGroup; loops stop on close; ReducedMotion honoured.
- [ ] Rendered touch targets ≥44px; nothing in the thumbstick or jump zones.
- [ ] Gamepad: default focus, SelectionGroup, Back path, focus restored.
- [ ] Dark gradients checked for banding (2026-10 regression).

---

## 10. Recommended skill set to install later (not installed)

Ranked by value for this goal. Install only the skill folders, never run their tools without review.

1. **MarkRuiz00/RbxUiStudio** (MIT): the deepest pack. 20 hit-game teardowns (Fisch/Fish It included), 16 shared conventions, rarity ladder, 4 style guides, 9-slice/images/animation/responsive docs, 15 example screens. Skip the editor/MCP tool unless reviewed.
2. **Kitkopika/roblox-ui-skills**: `roblox-ui-style-craft` (2026 APIs, StyleSheet code, alpha-bleed, extruded button anatomy) and `roblox-ui-dynamic-juice` (Hitbox to Visual, spr, CanvasGroup trap, SFX). **No licence file**: read and learn, don't redistribute.
3. **xtrair/figma-to-roblox-ui** (MIT): px-to-Scale formulas, native-versus-image rules, Luau helpers, validator. Pairs with Daniel's `export_roblox`.
4. **Crypticplayz/cryptics-gui** (free-use licence): 5-layer sticker stack, 12 "signature looks", shop layout that sells, `UIEffects.lua` (glow, shine, sparkles, ring, gloss, spin, bounce), Figma call budgets (Starter plan about 20 official-MCP calls a month).
5. **TabooHarmony/roblox-brain `roblox-gui`** (MIT): focus ownership, safe areas, device matrix, state-combination overlap.
6. **RoyalNoob/game-ui-design-skill** (MIT): brief, system, critique phases; registry + validator; platform text floors (console 26px at 1080p, PC 18px).
7. **PeerapolSelanon `roblox-ui-from-image`** (MIT): mockup compare loop, two-stroke rule, native icon shapes, rotated-element clipping math.
8. **izzyfrm `anti-slop`** (MIT): the list of AI tells to avoid (purple-blue gradients, glow everywhere, pill everything).
9. Keep: the installed Figma plugin skills (`figma-use`, `figma-generate-library`) and Daniel's own `figma-mcp` bridge. Optional extra MCPs to study, not install: arinspunk `claude-talk-to-figma-mcp` (about 70 write tools incl. gradients, effects, boolean, SVG, effect styles) and gethopp `figma-mcp-bridge` (`import_html_layers`: build a board in HTML/CSS and import as Figma layers, a fallback when Figma calls run out).
10. Libraries to vendor into places later: `spr` (MIT) for springs, `supercorner` (MIT) for squircles.

What the future skill should add that none of these have: Daniel's Tackle measurements as the default, the ornament-frame recipe (4.6), the device-consistent SliceScale script, and a gauntlet step that compares the build against the reference image region by region.

---

## Sources

**Roblox docs (read 2026-11-15)**
- https://create.roblox.com/docs/reference/engine/classes/UIGradient.md
- https://create.roblox.com/docs/reference/engine/classes/UIShadow.md
- https://create.roblox.com/docs/reference/engine/classes/UIStroke.md
- https://create.roblox.com/docs/reference/engine/enums/StrokeSizingMode.md
- https://create.roblox.com/docs/ui/appearance-modifiers
- https://create.roblox.com/docs/ui/9-slice
- https://create.roblox.com/docs/reference/engine/classes/ImageLabel
- https://create.roblox.com/docs/reference/engine/enums/Font
- https://create.roblox.com/docs/reference/engine/datatypes/Font
- https://create.roblox.com/docs/reference/engine/enums/EasingStyle
- https://create.roblox.com/docs/cloud/guides/usage-assets
- https://create.roblox.com/docs/production/game-design/ui-ux-design
- https://create.roblox.com/docs/tutorials/curriculums/user-interface-design

**DevForum (read)**
- https://devforum.roblox.com/t/3958036 (UIStroke improvements, full release)
- https://devforum.roblox.com/t/4636263 (UIShadow and per-corner UICorner)
- https://devforum.roblox.com/t/4934553 (Upgraded UIShadow)
- https://devforum.roblox.com/t/4846594 (Upgraded UI Gradients)
- https://devforum.roblox.com/t/4275082 (UI Styling full release)
- https://devforum.roblox.com/t/4646870 (Styling Transitions)
- https://devforum.roblox.com/t/4929278 (ScaledSize inconsistency report)
- https://devforum.roblox.com/t/4092984 (custom UI borders, SliceCenter 48)
- https://devforum.roblox.com/t/1879005 (9-slice across devices, SliceScale script)
- https://devforum.roblox.com/t/571649 (frame inside a 9-slice, SliceScale by AbsoluteSize)
- https://devforum.roblox.com/t/558297 (9-slice on complex images, SliceScale 2)
- https://devforum.roblox.com/t/3283340 (LuckiestGuy stroke holes)
- https://devforum.roblox.com/t/3077233 (Creator Spotlight: unroot's process)
- https://devforum.roblox.com/t/1236916 (The Ultimate UI Design Guide)
- https://devforum.roblox.com/t/2975811 (UI Design Guide)
- https://devforum.roblox.com/t/2065783 (decorated shop with built-in tools)
- https://devforum.roblox.com/t/1943325 (semi-skeuomorphic UI)
- https://devforum.roblox.com/t/1943553 (recreating Evade's UI)
- https://devforum.roblox.com/t/2274415 (button fluidity)
- https://devforum.roblox.com/t/4834077 (GuiForge)
- https://devforum.roblox.com/t/4731967 (RoImport)
- https://devforum.roblox.com/t/4765869 (UILint v2)
- https://devforum.roblox.com/t/1754465 (free cartoon GUIs, icon libraries)
- Search hits used for leads only: https://devforum.roblox.com/t/2745211 (Figblox), https://devforum.roblox.com/t/2272099 (Figma to Roblox beta), https://devforum.roblox.com/t/2961561 (Figma Importer Assistant), https://devforum.roblox.com/t/201802 (Pixelfix), https://devforum.roblox.com/t/3840816 (Ghost Pixel Fill), https://devforum.roblox.com/t/1580023 (9-slice editor), https://devforum.roblox.com/t/4570888 (Sketch plugin), https://devforum.roblox.com/t/3295824 (UIFX module)

**Figma docs (read)**
- https://developers.figma.com/docs/plugins/api/properties/nodes-exportasync/
- https://developers.figma.com/docs/plugins/api/ExportSettings/
- https://developers.figma.com/docs/plugins/api/Paint/
- https://developers.figma.com/docs/plugins/api/Effect/

**References, transcripts and tools**
- https://sozai.app/transcript/make-roblox-ui-look-better/index.md (Figma depth-button video transcript, creator unnamed)
- https://interfaceingame.com/ (screens by type: Store 729, Inventory 1,284, Menu 6,349)
- https://www.gameuidatabase.com/ (403 to automated fetch; filters by screen type, material, texture, shape per Xsolla and GameFromScratch write-ups)
- https://accelerator.xsolla.com/blog/game-ui-database
- https://gamefromscratch.com/the-game-ui-database/
- https://ui-resources.com
- https://github.com/Corecii/Transparent-Pixel-Fix
- https://learn.unity.com/tutorial/using-9-slicing-for-scalable-sprites (tiled versus stretched slices)
- https://developer.playcanvas.com/user-manual/2D/slicing
- https://www.generalistprogrammer.com/tutorials/nine-slice-scaling-explained
- https://moda.app/blog/best-fonts-for-youtube-thumbnails (about 7% stroke-to-font ratio)
- https://www.pockettactics.com/fisch-shop
- https://builtbybit.com/resources/cartoony-ui-frames-pro.111209/ (paid kit, trend reference)
- https://gfxcomet.gumroad.com/l/vendor-figma (paid Figma shop course, not bought)

## Cloned repos

All in `C:\Users\Eriol\skills-library\ui\`, shallow clones with `.git` removed, nothing run or installed. 32 kept (ui-ux-pro-max, roforge and Blox-Sync were cloned, judged low value and deleted).

- `AshExplained_roblox-skills`: 34 Roblox skills; `roblox-ui-implementation` and `roblox-game-ux` are generic (MIT).
- `Corecii_Transparent-Pixel-Fix`: pixelfix, alpha-bleed for dark PNG edges (Node, 2018, no licence file).
- `Crypticplayz_cryptics-gui`: cartoony/anime skill, 5-layer sticker stack, signature looks, UIEffects.lua, Figma notes (free-use licence).
- `EL4CTEO_roblox-skills`: `roblox-ui` skill on ScreenInsets, flex, StyleSheets, new gradient types (MIT).
- `EgoMoose_figma-to-roblox-ui`: archived Figma zip to Studio importer, reference only (no licence).
- `Fraktality_spr`: spring animation library, damping and frequency API (MIT).
- `Kitkopika_roblox-ui-skills`: style-craft, dynamic-juice and 3d-stage skills, strongest on 2026 APIs (no licence).
- `MarkRuiz00_RbxUiStudio`: deepest pack, 20 game teardowns, style guides, 9-slice and motion docs, rbxui editor and MCP (MIT).
- `NoTwistedHere_Figma-to-Roblox`: Figma plugin exporting rbxmx with Open Cloud image upload (MPL-2.0).
- `PeerapolSelanon_roblox-mcp-pro`: `roblox-ui-from-image` compare loop and `roblox-ui-animation` skills (MIT).
- `RaRdq_FigmaRobloxForge`: PNG-slice exporter with hash-cached uploads and incremental diff (MIT).
- `RoyalNoob_game-ui-design-skill`: phased game GUI design process with registry and validator (MIT).
- `TabooHarmony_roblox-brain`: `roblox-gui` for focus ownership, safe areas and the device matrix (MIT).
- `UiUyHerrera_FigmaToRoblox`: Figma, local server, Studio by 6-letter code, effect tags in layer names (MIT).
- `afrxo_roblox-agent-skills`: `roblox-ui` spacing and type scales, state coverage, Fusion 0.3 (MIT).
- `arinspunk_claude-talk-to-figma-mcp`: Figma write MCP with about 70 tools (MIT).
- `awdr74100_figwright`: two-way Figma MCP with variables, motion and vector tools (MIT).
- `cameronpcampbell_supercorner`: squircle corners as 9-slice image content for Roblox (MIT).
- `dphfox_pixelquix`: fast Rust pixelfix alternative (BSD-3).
- `figma_mcp-server-guide`: official Figma skills, the same ones as the installed Figma plugin (no licence file).
- `gethopp_figma-mcp-bridge`: plugin MCP that avoids API limits, with HTML-to-layers import (MIT).
- `grab_cursor-talk-to-figma-mcp`: the original TalkToFigma plugin and WebSocket MCP (MIT).
- `imjac0b_iconify-mcp-server`: search and fetch 200k+ Iconify SVG icons (GPL).
- `izzyfrm_roblox-ui-skill`: anti-slop, motion and responsive rules (MIT).
- `lopi-py_figblox`: Figma Dev Mode codegen to React, Fusion or vanilla Luau (MIT).
- `nonlooped_roblox-suite`: `roblox-user-interfaces` skill (MIT).
- `ohzw_roblox-dev-skills`: React-Lua UI skill and a limitations doc that predates the 2026 APIs (no licence).
- `omer-metin_skills-for-antigravity`: 469 skills, only `game-ui-design` (safe zones, timings) is relevant (Apache-2.0).
- `scenario-labs_skills`: `scenario-roblox-ui` with RDC-sourced rules, UIAudit and layout matrix (MIT).
- `sentinelcore_roblox-skills`: basic `roblox-gui` skill (no licence).
- `sergcen_html-to-figma`: DOM to Figma nodes, for an HTML design board route (no licence).
- `xtrair_figma-to-roblox-ui`: px-to-Scale formulas, native-versus-image decision, validator (MIT).

Related: [[Tackle Soccer Stars UI Study]], [[Roblox Interface Art Direction and Quality Gate]], [[Responsive Roblox UI]], [[UI Polish Checklist]], [[Check-UI Clean Roblox Review]].
