---
tags: [roblox, ui, art-direction, reference]
aliases: [Daniel's favorite UI, Tackle UI recipe]
reviewed: 2026-11-01
status: studio-measured
---

# Tackle Soccer Stars UI Study

Daniel calls this the favorite UI he has made, so treat it as the reference style for new menus unless a project says otherwise.

**Evidence:** measured 2026-11-01 from `StarterGui.GUI` in Studio Edit mode (3,167 instances), plus screenshots of a temporary copy showing Shop, Rewards and Index. Aggregates cover every instance; exact property dumps cover the Stats displays, Shop title bar, Shop content to depth 3 and one gamepass card. No playtest, so animation, controller scripts and device behavior are not covered. Contrast numbers are WCAG ratios calculated from the stored colors, not sampled from pixels.

## The Frames holder

`GUI.Frames` is a tiny invisible unit: Size `{0.0733,0},{0.13,0}`, centered, ZIndex 520. It holds 10 menus, all closed by default, each centered with Size in multiples of that unit (Shop is `8.51 x 6.66`). Changing the holder resizes every menu together.

`GUI` uses `IgnoreGuiInset=true`, `DeviceSafeInsets`, Sibling ZIndex, and `ResetOnSpawn=false`.

## Menu anatomy

| Part | Properties |
|---|---|
| Menu | Black at 0.5 transparency, corner 4, UIShadow black 0.5 blur 20, two border strokes: black th0.01 and white th0.01 at 0.78 transparency |
| `CoverText` | Dark saturated lip color, top 16 to 30% of the menu, clipped, black border th0.04 |
| `Fraso` | CanvasGroup, top 90% of `CoverText`, white background carrying the UIGradient, white rim th0.04 at 0.75 |
| `Folder` | Seven icon copies scattered at rotation 19, 0.68 transparency, as a watermark |
| `Text&Icon` | Close button and title stack |
| `Inside` | Transparent, holds the content below the title |

The bottom 10% of `CoverText` showing under `Fraso` is what makes the 3D edge. Index is an exception where `Fraso` Size Y is 1.0, per the measured data.

## Button recipe

Same two-layer depth at every scale:

- **Lip:** dark background (`036100` for Buy), black border th0.07.
- **Face:** child at 90% height, anchored high, white background with UIGradient (Buy: `FFFF00` to `15FF00`, rotation 80), white rim th0.07 at 0.5.
- **Icon buttons:** the same, with rotation -80, a Fira Sans label over the icon, stroke at 0.4 transparency.

## Text recipe

Two stacked labels: `Shadow` (black text, black stroke) with child `Name` (white text, same stroke) at Position Y 0.45 instead of 0.5. The 5% rise gives chunky drop-lip type with no image work.

- **Font:** Fira Sans family asset 12187374954; 383 Heavy and 257 ExtraBold of 645 text objects.
- **Sizing:** 644 of 645 use TextScaled and TextWrapped.
- **Text colors:** white and black make up nearly all of them.
- **Stroke:** mostly th0.08, Contextual, ScaledSize; th0.05 for smaller text.

## Stat displays

Cash, Speed and Strength share a build:

- **Plate:** black with a horizontal transparency gradient (`1.00, 0.64, 0.47, 0.60, 1.00`) and a UIShadow with blur 65, so it dissolves at both ends with no hard edge.
- **Icon:** 1.2x plate height, poking above it, ZIndex 101.
- **Number:** black label with a child `Double` at Y -0.05 carrying the gradient. Both labels use the same stroke.

| Stat | Gradient, rotation -90 | Stroke | Fill vs stroke contrast |
|---|---|---|---|
| Cash | `55FF00` to `FFFF00` | `194B00` th0.06 | 7.7 to 9.5 |
| Speed | `00AAFF` to `64FFFF` | `003550` th0.06 | 5.0 to 10.6 |
| Strength | `FF5500`, `FFAA00`, `FFFF7F` | `503500` th0.06 | 3.5 to 10.7 |

The strokes are near-black versions of the fill's own hue, not pure black. That keeps the number feeling colored while staying readable.

## Why the gradients read so well

1. **Colors shift hue, not just brightness.** Yellow to green, red to orange-pink, purple to lilac. A single-hue dark-to-light ramp looks flatter.
2. **Faces are pure and bright, and everything around them is near black.** Text is usually white on black stroke at 21:1, and panels are translucent black, so saturated faces carry all the color.
3. **Lips are about half brightness.** `7E0000`, `007E00`, `49007E`, `3F007E`. Face against lip is about 2.8 to 6.7:1 at the darkest face stop.
4. **Title bars use a mirrored three-stop band:** edge, lighter middle, edge (`FF0000, FFAA8E, FF0000`), rotation 90, which reads as a glossy strip.
5. **Angle carries meaning by role:** 90 for titles and bands, -80 on icon buttons, 80 on buy buttons, 35 or 45 on cards.
6. **Rainbow is reserved for special moments,** such as Day 7 and Codes, under the same white text and black stroke.

Counts: 356 UIGradients in 76 distinct setups, and 1,019 UIStrokes in 76 distinct setups.

## Build notes from reusing the recipe (2026-11-01)

Rebuilt it as a new menu in an empty place; checked by Edit-mode screenshot only.

- Images can report `IsLoaded = true` and still be blank in the first screenshot. Take a second capture before calling them broken.
- Adding `UIAspectRatioConstraint` to the menu itself closes the shape-change weak spot below.
- Keep ghost icons away from text: at 0.72 transparency they sit behind descriptions on bright cards.

**Daniel's corrections to that rebuild (these are the rule):**

- **Title bars round only the top two corners.** On both `CoverText` and `Fraso`, set `TopLeftRadius` and `TopRightRadius` to `0,4`, and both bottom radii to `0,0`. Don't use `CornerRadius`, which sets all four.
- **Buy button white rim is inner, not outer:** `BorderStrokePosition = Inner`, `Transparency = 0.875`.
- **Use simple, consistent names.** No nested duplicates, misspelled variants or names like `Text&Icon`. Used on the corrected frame: `CoverText`, `Fraso`, `Content`, `Title`, `Text`, `Close`, `Watermark`, `Icon`, `Description`, `Level`, `Buy`, `Button`, `Price`, `Outline`, `Rim`.

This study only read `CornerRadius` and stroke thickness and color, so the corner and stroke-position values in the tables above may be incomplete. Re-read `TopLeftRadius` and friends plus `BorderStrokePosition` on the real menus when the place is next open.

## Weak spots found

- **No aspect lock on five menus.** Codes, Gift, Index, Shop and TrailShop have no UIAspectRatioConstraint, and neither does the holder, so they change shape with the viewport. Rewards, Settings, Group, OfflineEarnings and Admin are locked. Not tested on devices.
- **Lowest-contrast readable text:** Strength's orange stop at 3.5:1, and `GlobalVote.VoteName.Duration` at 3.4:1. Both still have the bright end of the gradient.
- **Offset remnants:** 12 of 1,242 GuiObjects use Offset size, including ServerLuck parts at 180x65.
- **Font strays:** BuilderSans (2), LegacyArial, GothamSSm.
- **A second copy** of all 10 menus sits in `SoundService.Frames`. Purpose not checked.

123 text objects sit under 3:1 against their stroke, but the large groups in that bin are the intentional black `Shadow` labels, not readable text. Not every one was reviewed individually.

Related: [[Responsive Roblox UI]], [[Roblox Interface Art Direction and Quality Gate]], [[Cartoony UI Recipe]], [[UI Craft Laws]].
