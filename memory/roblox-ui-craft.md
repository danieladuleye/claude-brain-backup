---
name: roblox-ui-craft
description: The measured UI laws from the UI Training place - decal-vs-image ids, the shadow-box/lit-face block, what a UIGradient does and does not paint, the hue-shift colour map, UIShadow/per-corner UICorner/ScreenInsets, and the five silent layout traps. **Only the first UIScale child renders**; UIGridLayout owns child Size and ignores AnchorPoint; to make neighbours react to a growing tile you need UIListLayout + a real Size tween, not UIScale.
metadata:
  type: project
---

**UI Training place = `place:107263670729844`** ("UI Training"). Four study boards live in its StarterGui (`Lab_Gradients`, `Lab_Color`, `Lab_Styles`, `Lab_Assets`) plus `ReplicatedStorage.UIKit` (the reusable module) and `StarterPlayerScripts.LabSwitcher` (tabs, keys 1-4). Built 2026-08-21. Place1 is **Codex's** for building - do not write UI into it without checking. Companion to [[ui-scale-only]] and [[split-slimes]]'s scroll law.

## THE ID LAW (cost the first hour)
`ImageLabel.Image` will **NOT** resolve a **Decal** id - it renders nothing, silently. Creator Store search (`search_assets`) returns DECAL ids. Resolve once with `InsertService:LoadAsset(decalId)` -> walk descendants -> `Decal.Texture` is the real IMAGE id, then hardcode it. Verified image ids now in `UIKit.Assets`: studs clean `3014551673` (THE simulator texture, tile ~26px), studs dense `6927295847`, studs classic `18878365966`, robux white `11560341132`, robux gold `11560341824`, coin `98180974328051`, white glow `78430853002316`, diagonal lines `12301266974`, star `127846462919249`, sparkle `93438777054599`, padlock `105127881762116`.
A tile image holds 2x2 studs, so **`TileSize` = 2x the stud you want** - 60 gives 30px boulders, 26 is right.

## THE BLOCK (the whole simulator look, in one shape)
Every chunk = **TWO instances**: an outer Frame painted the SHADOW colour, and an inset child ImageLabel (`Size 1, ~0.88`, anchored top) carrying the gradient + stud tile + gloss. The visible sliver of shadow below the face IS the depth. Press = slide the face down onto the shadow (`Position.Y -> 1 - face.Size.Y.Scale`). There is **no "inner" UIStroke** in this engine (`ApplyStrokeMode` is only Contextual/Border) - the "inner highlight" every tutorial shows is just the inset child's own Border stroke.
**Gloss / plastic sheen**: a white Frame, `Size 1,1`, with a UIGradient Transparency `NumberSequence` `{0: s, 0.44: s+0.14, 0.45: 1, 1: 1}`. The hard cutoff just under halfway is what makes it read as moulded plastic. s ~= 0.7-0.85; below 0.68 it washes everything out.

## WHAT A UIGRADIENT PAINTS (measured, board 1)
- Frame -> BackgroundColor3. TextLabel -> the glyphs. ImageLabel -> **both** bg and image (multiply); set `BackgroundTransparency = 1` to tint the image alone.
- Parent it to a **UIStroke** to gradient the outline only.
- **It does NOT reach child frames.** A child keeps its own colour.
- **CanvasGroup is the exception**: it flattens its children first, so ONE gradient spans them all. This is the only way to run a continuous gradient across separate elements.
- Rotation: 0 = left->right, 90 = top->bottom, 45 = diagonal. Colour keypoint cap is 20.

## THE COLOUR MAP (one base -> a whole button)
Shadows shift hue **toward blue/violet and GAIN saturation**; highlights shift **toward yellow and LOSE it**. Plain rgb multiply skips both and the shadow goes muddy (most visible on gold and teal). From `h,s,v = Color3.toHSV(base)`:
`top = HSV(h-0.020, s*0.70, v*1.15+0.10)` / `bottom = HSV(h+0.010, s*1.05, v*0.78)` / `shadow = HSV(h+0.045, s*1.18, v*0.42)` / `outline = HSV(h+0.055, s*0.90, v*0.12)`. Lives in `UIKit.palette()`.

## NEW ENGINE FEATURES THIS BUILD HAS (checked, they exist)
- **`UIShadow`** - real drop shadows. `BlurRadius` (UDim), `Offset` (UDim2), `Spread`, `Color`, `Transparency`, negative-only ZIndex. Colour it and set Spread positive for a **neon glow**. Cap ~100 on screen. Kills the old fake-shade-frame hack.
- **`UICorner` per-corner**: `TopLeftRadius`/`TopRightRadius`/`BottomLeftRadius`/`BottomRightRadius`; `CornerRadius` is now an alias for all four. Use **scale** radii so they survive resizing.
- **`ScreenGui.ScreenInsets`** = `DeviceSafeInsets` for notched phones - use this, not `IgnoreGuiInset`. Confirmed working: an 852x393 iPhone reported an AbsoluteSize of 733x371.

## FIVE SILENT LAYOUT TRAPS (all hit and fixed)
1. **`UIStroke.Thickness` is offset-only** - it does not follow a Scale-sized parent. A 4px outline is a hairline on 4K and a marker pen on a phone. Stash `BaseThickness` as an attribute and rescale by hand (`UIKit.scaleStrokes`). Same for `ScrollBarThickness` and `UIListLayout.Padding` offsets.
2. **A UIListLayout lays out EVERY GuiObject child, decoration included.** A full-size Gloss frame took the first slot and shoved the icon and price clean out of the button. Content goes in its own `Row` frame; the gloss stays outside it.
3. **A rotated GuiObject is NOT clipped by ClipsDescendants.** A badge with `Rotation = -6` escaped its ScrollingFrame and floated onto the 3D world. Rotation inside a scroller = no clipping.
4. **`AspectType.FitWithinMaxSize`** (the default) means "the biggest box of my ratio that fits inside this Size". So `Size = fromScale(1,1)` + ratio 1 = "biggest square that fits", and one Size covers every screen. Pair with `UISizeConstraint.MaxSize` so it cannot balloon.
5. **Portrait needs a different SHAPE, not a smaller one.** A 1.6-wide panel on an upright phone is a postage stamp. Flip `AspectRatio` to ~0.8 when `view.Y > view.X`, and derive row height from the row's own WIDTH (not the window height) so cards keep their proportions.

## TOOLING GOTCHAS (this MCP, multiple Studios open)
- **`execute_luau` edit-mode changes get rolled back** unless wrapped in `ChangeHistoryService:TryBeginRecording(name)` ... `FinishRecording(id, Enum.FinishRecordingOperation.Commit)`. A playtest attempt wiped a whole unrecorded build. `create_object` + `set_script_source` (UpdateSourceAsync) survive on their own.
- **`capture_screenshot` follows the FRONTMOST Studio window, not `instance_id`.** With several places open it will happily hand back the wrong game. Verify with a Luau query before trusting a screenshot.
- **`start_playtest` takes no `instance_id`** - with more than one Studio connected it just times out. Close the others or skip playtesting.
- `set_device_simulator` rejects `orientation` on desktop presets, and stopping simulation does not always propagate to `ScreenGui.AbsoluteSize` (camera said 920x539 while the GUI still said 392x758). Re-apply a preset rather than trusting the stop.

## Text gradients: the three things that actually break them (2026-08-26)

**1. UIGradient MULTIPLIES the host's colour.** On a TextLabel that means `TextColor3`. Black text x
any gradient = black, so the gradient is simply invisible. Any label meant to show a gradient must
have `TextColor3 = white`. Split a Slime's `applyGradient` does this correctly (`label.TextColor3 =
Color3.new(1,1,1)` before touching the gradient) -- copy that pattern.

**2. The two-layer text pattern, and the trap in it.** The house style is
`Text` (black, ZIndex 15, offset ~0.05 DOWN = the drop shadow) with a child
`Double` (white, ZIndex 111 = the visible face). **The gradient belongs on `Double`.** Codex put it
on `Text` on three buttons (Backpack SellAll + Sort, Food ResetNow) where it modulated a black
shadow and did nothing. Audit idiom: for every instance named `Double`, check it has its own
UIGradient and not just its parent.
So a black `TextColor3` is NOT automatically a bug -- check whether that label is the shadow layer
first. I nearly "fixed" 32 of these before checking ZIndex/offset.

**3. Value floor. Darkness is the STROKE's job, not the fill's.** These labels are small,
TextScaled, and wear a 2px BLACK UIStroke. Any gradient stop below ~0.40 relative luminance puts the
bottom of the glyph at the same value as its own outline and the letters lose their feet -- reads
"muddy". Split a Slime's rarity ramps bottomed at **0.25** (Epic, Mythic). Rules applied:
  * no stop below ~0.42 luminance
  * caps in a tight 0.89-1.00 band -- they ranged 0.75-0.99, which made Epic/Mythic look DULLER
    than Common purely on value, backwards for a rarity ladder
  * hue untouched, only value moved
Luminance formula used: `0.2126R + 0.7152G + 0.0722B`.

**Where the rarity ramps live:** `BackpackController.RARITY_GRADIENTS` (7 rarities x 3 stops), applied
by `applyGradient(stat, ramp, 90)`. **It OVERWRITES the authored UIGradient on the Template at
runtime**, so editing `Backpack.Holder.Template.Stat`'s gradient in Studio does nothing -- edit the
table. Note `applyGradient`'s rotation param defaults to 0 (horizontal); text almost always wants 90.

## UIStroke takes a UIGradient too (Eriol, 2026-08-26)

**A UIStroke accepts a UIGradient child, and it multiplies `UIStroke.Color` exactly like a fill
gradient multiplies `TextColor3`. So the stroke must be set to WHITE for its gradient to show at
full strength** -- same trap as the fill, one level down.
This is most of what makes front-page-style plates look rich: the OUTLINE is tinted, not flat black.
A flat black outline on a coloured word is what makes text look stamped-on.
Recipe used on the slime nameplate: outline gradient = `rarity hue x 0.30` at the top -> pure black
at the bottom. Full world contrast is preserved because the bottom stop is black; only the top of
the outline picks up the hue, so the word reads as one object lit from above.

## Slime nameplate = 3 lines (2026-08-26)

`ReplicatedStorage.UI_Templates.SlimeNameplateTemplate`, billboard **5.2 x 1.58** studs (grown from
1.18 to fit the third line). BillboardGui `Size` is in **Scale = studs** -- `UDim2.fromOffset`
truncates it to integers and ruins the plate.
Layout, AnchorPoint (0.5,0.5), size ladder is the hierarchy:
  `SlimeName`  y=0.235 h=0.40 maxText 18 -- plain WHITE sheen, stroke 2.5
  `RarityLine` y=0.575 h=0.25 maxText 12 -- ALL CAPS, rarity ramp on fill AND on stroke
  `LevelLine`  y=0.845 h=0.22 maxText 11 -- gold
The rarity ramp used to be applied to the NAME (a subtle tint on white, unreadable at plate size and
meaningless unless you had memorised the ramps). Rarity is now its own word carrying the colour.
`rarity.gradient` is authored **dark->light**, so feed it REVERSED for a top-lit plate.
PlateController's plate offset went `topOffset + 2.3` -> `+ 2.5`: a BillboardGui is centred on its
offset, so the extra 0.4 studs of height gained 0.2 downward and clipped the health bar.

**Screenshotting a plate is fiddly:** slimes wander (park with `Busy=true`), the game's own camera
controller reclaims `CurrentCamera` every frame so a RenderStepped hold loses -- easier to MOVE THE
SLIME in front of the existing camera than to fight for the camera.

## The text-gradient quality bar (measured, 2026-08-26)

**The reference is `StarterGui.GUI.Stats.Cash`** -- Eriol's gold cash label, and it is genuinely
well built. Its shape is the standard:
  3 stops | vertical | BRIGHT CAP -> saturated middle -> deeper base
  `rot -90 | 0.00:(255,85,0) 0.50:(255,170,0) 1.00:(255,255,127)`
  luminance top 0.94 / mid 0.72 / base 0.49 -> **range 0.51**
  stroke `(80,53,0)` -- dark AMBER, hue-matched, NOT black

**The metric that matters is top-to-bottom LUMINANCE RANGE** (`0.2126R + 0.7152G + 0.0722B`).
Below ~0.18 the gradient is present in the file and invisible on screen -- it reads as flat text.
Codex's gradients are nearly all 2-stop white->pale-tint with a range of **0.02-0.15**:
69 labels at 0.05, 39 at 0.15, 13 at 0.02.

**REVERTED 2026-08-26 at Eriol's request -- the mass rebuild was undone and the shallow originals
are back in place. Keep this section as the measured STANDARD, not as a description of the live
file.** If it is ever redone, do it on a few labels first and get a look at it before touching 200.

**Two shape rules beyond the range:**
  * `rot -90` means keypoint 0 is the BOTTOM. Build bottom-up or the ramp inverts.
  * **The mid stop must sit roughly halfway in luminance between cap and base.** Putting it near
    white leaves the top half flat and dumps all the travel into the last 45% -- still reads flat,
    just with a coloured hem. Caught this on green/cream/pale-yellow after the first pass.
  * A **symmetric** ramp (dark->light->dark, e.g. the SALE badges) has ZERO top-to-bottom travel
    however saturated it is. Mirrored ramps are a band effect, not a sheen.

**Generic deepener for stragglers:** convert the base stop to HSV, lift saturation
(`s*1.7 + 0.14` -- a near-white stop has almost none, and scaling RGB down would just make it grey),
then binary-search V to hit the target luminance. Preserves hue exactly.

**Scope discipline Eriol asked for: TEXT FILLS ONLY.** Left untouched: 66 gradients on Frames,
9 on Images, 484 on UIStrokes, and 20 multi-stop rainbow/FX gradients (chat tags) which are
deliberately horizontal and must not be "fixed".

## Text gradients: what I learned by BUILDING them, not measuring them (2026-08-26)

Eriol gave me an empty place to experiment in. Five boards, screenshotted each. This CORRECTS the
"range >= 0.18 everywhere" rule I applied to 209 labels and then had to revert -- that rule ignored
the two variables that actually decide it.

**1. Range thresholds (46px, dark background).** Visibility starts around **0.20**. Sweet spot
**0.30-0.50**. Past **~0.60** the base darkens into the black stroke and the glyph loses its feet.
0.05 and 0.15 are indistinguishable from flat text.

**2. A 2-stop gradient IS a balanced 3-stop.** Linear interpolation already puts the midpoint where a
"balanced" mid stop would go -- they were visually identical side by side. **So stop count is not a
quality marker**, and flagging "2STOP" as a defect was wrong. The third stop is a BIAS control: mid
placed high = white body with a coloured hem; mid placed low = saturated body with a bright cap
(richer, more metallic). Only reach for it when you want that bias.

**3. THE BACKGROUND RELATIONSHIP SETS THE RANGE.** The big one, and the thing I had backwards:
  * base colour ~= background colour (green text on a GREEN button) -> keep it **shallow, 0.15-0.25**.
    At 0.50 the bottom half of the glyph sinks into the button and legibility drops.
  * base contrasts with background (gold on dark, green on orange) -> go **deep, 0.35-0.50**; this is
    where a gradient looks premium.
  * LIGHT background -> deeper base is *more* readable, not less.
  So Codex's shallow green ramps were DEFENSIBLE on the green buttons. The real fault was applying
  one shallow ramp indiscriminately, including on dark panels where it is invisible.

**4. Gradient visibility scales with GLYPH HEIGHT. Under ~20px nothing shows at any range.** At 14px
range 0.10 and range 0.65 were indistinguishable. At 34px+ they separate clearly. Practical rule:
**below ~20px effective text size a gradient is wasted instance cost -- use a solid colour + stroke.**
Worth auditing Split a Slime's small TextScaled labels against this before ever redoing that pass.

**5. Strokes.** Thicker stroke = LESS visible gradient (it eats the glyph interior, and the two fight
at small sizes). Flat black = punchy, survives busy backgrounds. Hue-matched dark stroke = softer,
reads premium, but loses separation. **A gradient on the stroke must run dark-at-the-BOTTOM** --
inverted (dark top) reads wrong because it implies light from below.

**Lab setup for next time:** empty place -> `solo_playtest` -> build the board into PlayerGui via
`eval_client_runtime` -> `capture_screenshot` -> rebuild and re-shoot. Fast loop, no saving, nothing
to clean up.


## Layout laws learned building the Place1 hotbar (2026-09-02)

**Only the FIRST UIScale child of a GuiObject renders.** A second one is silently ignored — no warning, no error. The Place1 tiles had both `ButtonScale` and `__JuiceScale`; every hover/press tween had been writing to `__JuiceScale` and **nothing had been animating for as long as the file existed**. If a scale tween "does nothing", count the UIScales before debugging the tween. Keep exactly one per object and compose competing effects by multiplying into a single target value.

**UIGridLayout owns its children's Size and ignores their AnchorPoint.** Measured: setting a grid child's `AnchorPoint` to (0.5, 0.5) does not move it at all (the layout compensates), but **UIScale does scale about the AnchorPoint**. So `AnchorPoint = (0.5, 0.5)` + UIScale is the way to make a grid cell grow about its own centre instead of its top-left corner. Never put a UIAspectRatioConstraint on a grid child — the layout owns Size and they fight; constrain the parent instead (see [[ui-scale-only]]).

**UIScale cannot make neighbours react — it is a render transform, invisible to layout.** A selected tile grown on its UIScale *clips over* its neighbours no matter how the grid is padded. To make the row part around it, the growth has to be real layout:
- Swap `UIGridLayout` → `UIListLayout` (Horizontal, HorizontalAlignment + VerticalAlignment = Center, SortOrder = LayoutOrder, `Padding` = the old `CellPadding.X`), give each tile its own `Size`, set explicit `LayoutOrder`, and tween the selected tile's **Size**. Siblings slide aside and the row stays centred, gaps exactly preserved (measured: 4.59px between every pair, selected or not).
- **Budget the row first:** `n*cell + (n-1)*pad + cell*(grow-1)` must stay under 1.0. Seven 0.13 tiles with 0.01 padding = 0.97 at rest, 0.9934 with one at 1.18. It fits — barely.
- **Split the two feedback channels:** selection on **Size** (moves neighbours), press/hover on **UIScale** (purely visual, so a click never jiggles the row). This reads much better than putting both on one channel.
- A **wrapping** grid (the overflow tray) cannot push neighbours, so keep UIScale growth there — just verify `cell*(grow-1)/2 <= padding` on both axes so it never overlaps.

**Selection without an outline:** the user prefers the active tile simply being bigger to a UIStroke highlight. 1.18 is the tuned value. Keep black UIStrokes on TextLabels (readability) and on panel Frames (borders) — only the *button* strokes came off.


## VIEWPORTFRAME LAWS (2026-09-02) - from an inventory-preview experiment that was REVERTED (Eriol preferred flat vectors). The laws still hold for the Index, which does use viewports.

**Highlight does NOT render inside a ViewportFrame, and it fails SILENTLY.** Verified, not assumed: the Highlight sits in the tree with the right Adornee and draws nothing. It is a screen-space post-process and the viewport renderer never runs it. So "white outline + transparent fill" is impossible there - with the fill transparent you get an empty tile and no error. The same applies to adornments generally (SelectionBox etc). If a silhouette look is wanted in a viewport, the closest achievable is a white translucent Neon "ghost" fill; a true outline needs an inverted hull, which Roblox cannot do because normals cannot be flipped.

**A ViewportFrame has NO sky and NO global illumination, so Ambient is what reproduces albedo.** A world-ish ambient (the module default 185,185,185) renders every item noticeably darker and muddier than the real object, which reads as "the icon is the wrong colour". Recipe for a colour-accurate item preview: **Ambient = 255,255,255 and LightColor LOW (~90)**. Raising LightColor instead is exactly what makes previews disagree with the object. Low FOV (~20) avoids wide-angle distortion at tile size, and margin ~1.08 lets the item fill the tile.

**Cull by VISIBILITY, not by name, before framing.** A Tool carries geometry that must never be seen - in this game Bat ships a 5.6-stud Hitbox and Edit an attachment Handle cube - and both were already `Transparency >= 1`, so dropping fully transparent parts handles tools nobody has authored yet. Do it BEFORE fitting the camera: an invisible 5.6-stud hitbox left in the model inflates `GetBoundingBox` and silently shrinks the real item. Re-Reframe after culling.

**Removing UIStrokes removes your hover feedback.** Hover on these tiles was carried almost entirely by the stroke changing colour; once strokes were deleted the remaining 6% icon nudge read as nothing and Eriol reported "hover doesn't work anymore". Put the feedback on the tile's **UIScale** (not Size) so hovering never pushes a UIListLayout row around the way selecting does.

**Testing note:** a press animation lasting ~55ms is easily missed by an 80ms sampling loop - use `mouseDown`, sample, then `mouseUp` rather than `click`, or you will wrongly conclude the animation is dead. (It measured 0.910 / 0.970 while held, i.e. working fine.)


## DERIVE UI MOTION FROM WHERE THINGS ARE, NOT FROM AUTHORED OFFSETS (2026-09-02)

`HudController.CHROME` listed a hardcoded slide offset per HUD element. Eriol moves elements around until a position feels right, so those offsets went stale silently: **Capacity was still being pushed 0.55 to the LEFT long after it had moved to the bottom right**, so opening a panel sent it travelling across the whole screen instead of leaving by its own edge.

**The rule: the config says WHAT participates, the code works out WHICH WAY.** Measure the element's rect against the ScreenGui canvas, find the distance from each of its OWN edges (not its centre) to the matching screen edge, and exit by the nearest one - which is also the shortest trip off screen, so nothing crosses the middle in front of the panel that just opened. Offset = that distance + the element's own size + a margin, expressed as a fraction of the canvas, so it always fully clears whatever its size.

Two implementation details that matter:
- **Resolve lazily on the first hide, then cache.** Measuring live on every hide reads a half-departed element if a tween is still running and overshoots badly. Caching after the first real measurement keeps it stable while still being measured rather than authored.
- **Invalidate the cache on `AbsoluteSize` change**, since a resize changes every element's nearest edge.

Verified on the live HUD: Capacity RIGHT, Stats/Boosts/Tips BOTTOM, Top/RaidStatus TOP, HUD.Left LEFT, HUD.Right RIGHT - all self-derived, and Capacity measured moving +0.135 X on a real panel open. A name listed in CHROME that does not exist in the GUI (Quest) is simply skipped.

## THE HOTBAR IS NOW A DROP-IN MODULE

`ReplicatedStorage.Modules.InventoryHotbar` (986 lines) with `.Start({ gui = <ScreenGui> })`; the LocalScript in the ScreenGui is a 13-line bootstrap. It has **zero real `script` references** so it is genuinely portable. Extraction trick worth reusing: wrap the whole body in `function M.Start(config)` **without re-indenting** (Lua does not care) and do the move INSIDE Studio with `execute_luau` string surgery, so a 950-line body never round-trips through the conversation. Check the top-level `local` count first - Lua allows 200 per function and the body's top level already lives in one, so wrapping is safe (this one had 107). Write the small bootstrap with `set_script_source` (durable), then re-verify the module with `get_script_source` after the next playtest stop - it survived here.


## SLIDING UI OFF SCREEN: TWO COORDINATE TRAPS (2026-09-02, Split a Slime chrome)

Both of these make a slide look like it "ran but did nothing", with no error.

**1. Position scale is relative to the PARENT, not the screen.** Compute the pixel distance against the screen, then divide by `parent.AbsoluteSize` before writing it as a scale. Split a Slime's HUD wings live inside a **100px** `HUD` frame on a **1364px** canvas, so a screen-derived fraction moved them ~1/14th of the needed distance and they sat there looking untouched. It appeared to work on `Capacity` purely because that element's parent IS the ScreenGui, where the two spaces coincide. Fall back to the canvas only when the parent is not a GuiObject.

**2. Each ScreenGui has its OWN canvas.** `CustomHotbar` uses `CoreUISafeInsets` and resolves to **1364x710** while the main `GUI` is **1364x768**. Measuring one ScreenGui's child against another's canvas left the bar 8% short of the edge, i.e. still half visible. Use `instance:FindFirstAncestorWhichIsA("LayerCollector")` for both the canvas size AND the origin, never a captured reference to some other ScreenGui.

**Verify by rect, not by "did Position change".** `Position` changing proves nothing - check `AbsolutePosition + AbsoluteSize` actually falls outside the canvas. Both bugs above showed a changed Position and an unchanged on-screen rect. And measure AFTER the tween settles: a mid-transition read reports "still visible" for something that ends up correctly off screen (this produced one false bug report here).

**When you disable a system, grep for what pointed at it.** Disabling Satchel left `HudController` doing `WaitForChild("BackpackGui", 15)`, which simply timed out and left the hotbar reference nil, so the bar never slid with the rest of the chrome. The removal was fine; the dangling consumer was the bug.

## A STAT THAT MULTIPLIES BY GROWTH READS AS BROKEN ON FRESH ITEMS

`SlimeVariants.SellValue(id, level, growth)` multiplies by growth, so it returns exactly **1 for every slime at every level when growth is 0** - and a carried slime is nearly always a fresh baby, so every hover card said "$1". Price the item at **full growth** (what it is worth grown) instead: that is both the useful number and the one that actually varies (Leafy 82, Honey 67, Meow 41, Gold Honey 131). General rule: before showing a derived stat in UI, evaluate it across the range players will actually see it in, not just one sample.

**Gradient travel under ~0.5 total RGB distance reads as flat.** The info card's sheens were 0.78 -> 1.0 silver and Eriol reported them as missing entirely. Give a gradient real travel (~0.8+) or do not bother, and keep exactly one warm colour on a card - gold stayed on Value (money), so Damage went steel blue rather than red.


## THE GRADIENT CANON IN SPLIT A SLIME IS THE PROGRESS-BAR FILL (2026-09-02)

`GUI.Frames.Rebirth.ProgressBar.Progress`: **(85,255,0) -> (255,255,0) at rotation -90**. TWO stops, both already at FULL brightness, shifting **hue** rather than lightness. `Stats.Cash` is the same idea in gold: (255,85,0) -> (255,170,0) -> (255,255,127).

I missed this twice in one session and Eriol corrected both: first I built deep saturated bases (muddy), then "brighter" ones that still ramped toward pale tints (washed out). **Nothing in this game's ramps starts dark and nothing fades toward white.** Notification kinds now follow the fill: good = the fill verbatim, bad = (255,0,60) -> (255,130,170) (pink, NOT orange -- orange collides with loot's gold and makes a failure read as a reward), info = (0,140,255) -> (0,255,255), loot = the Cash gold.

**Toast copy follows the tutorial-tips rule too**: one idea, under ~8 words. A composed reward line that listed every item produced "50 slimes found! You got $12,450, 2x Luck, 2x Cash, a free Slime". Name ONE headline reward and let the rest simply arrive; live toasts now measure 2-4 words.

**ScrollingFrame CanvasSize law (measured 2026-11-25, stud kit):** the Scale part of `CanvasSize` resolves against the ScrollingFrame's PARENT size, not the frame's own. A canvas of {1, x} came out 484.8 px wide in a 462.8 px scroller, with every row clipped on the right. Use `canvas = content / parentSize`.
