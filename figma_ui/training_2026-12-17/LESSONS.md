# Figma training, Dec 16 to 17 2026 (Claude, built in Daniel's Chrome)

File: "Claude Training 2". One page per tutorial ("Tutorial N - ..."), each with a locked REF frame, then v1, v2... and a notes text.
Builds in builds/ are my own recreations (placeholder art and generic text). Reference screenshots stay in Figma only, not here.

## Scores so far (harsh, 10 = indistinguishable from the ref)
- Kek anime inventory v4: 8.7 (gap: title swoosh shards)
- Kek cartoony inventory v2: 8.7
- Kek stud UI v2 with Daniel's pasted icons: 8
- Rodeo spin wheel v1 (from Daniel's screenshot): 8
- Warren Winters reward popup v2: 8.5
- MrCrabDev shop v1: 8.8 (but Daniel says this level of tutorial is too basic)
- Ryvn slanted banner 9, kill feed 8 (too basic)
- Warren Winters candy dialog v1: half built

## Which tutorials are worth it
- Keep: Kekuzav (anime, cartoony, stud), Warren Winters (pro F2P mobile UI, full Figma, 20 to 60 min: Candy Crush 2eGReLqBaEE, Runeterra 5jInPShKIJ0, Gardenscapes _s2VASzZELY, Ghost HQ qDnUY_AhNjM, reward popup deTwdYN-C7w).
- Too basic for Daniel: RoXplode HUD buttons, luci spin wheel, Ryvn, MrCrabDev, generic gacha/shop videos.
- Always check the final result of a tutorial first. If it is not at Kek level, skip it.

## Craft lessons
- Depth comes from stacking: rim (vertical gradient + drop shadow) under face (radial hi/mid/lo + inner shadows) under a gloss ellipse and a small sparkle.
- Inner shadow with zero offset works as an inner glow; an offset inner shadow in a darker hue adds the bottom shade.
- Candy or burst stripes: angular gradient with paired stops at nearly the same position (hard edges). Use an odd stop count so the seam does not show.
- Overlay a tint layer (white to mid to dark, OVERLAY around 0.6) to unify a busy striped base.
- Halftones: real halftone images from ui-resources.com beat drawn dots. White dots, OVERLAY, about 0.5 opacity, clipped. Check each creator's license before shipping.
- Thin white outer outline, white text with black stroke for Roblox UI. No Fredoka One.
- Restraint: no crowding, no oversaturation. Text never wraps.
- Spin wheel: plain triangle pointer above the rim, no stand or sunburst behind it, bulbs on the band centre line.
- Daniel's pasted 3D icons (Tutorial 1 page) are the icon style to match: thick navy outline, lit top face, darker sides, diagonal glass shine.

## Workflow lessons (Figma through Chrome)
- Figma MCP Starter limit runs out fast. Building via window.figma in Daniel's Chrome works.
- Always target pages by id and call setCurrentPageAsync. The current page can silently revert and new nodes land on the wrong page.
- upload_image drops onto the page the Figma UI shows, and only on empty canvas (not the toolbar). Reload the tab after switching pages before dropping.
- Setting vectorPaths on an existing vector shifts it. Re-position from absoluteBoundingBox afterwards.
- YouTube study: watch in the browser only (no downloads). Transcript: open the panel, copy segment textContent into an overlay article, then read page text. Frames: pause, seek, draw the video frame onto a fixed canvas overlay, screenshot.
- Gauntlet loop: reference, study, build, compare side by side, score harshly, iterate.

## Next
- Finish candy dialog v1 (glyphs, close X, End Game button, softer stripes).
- Replicate recent pro Roblox UI showcases from X (Roblox dev community), Kek level or above only.

## X showcase replicas (Roblox dev community, recent posts)
- How I find them: X search like `(#RobloxUI OR "ui showcase" OR "ui commission") roblox min_faves:250 filter:media since:2026-08-01` (Top tab), collect posts with images, render a thumbnail grid, keep only Kek-level work.
- Strong recent artists seen: lawfio_, asurauiux (commissions open), zol_ui, jackdoesui, R9Builds, Niki_Interface.
- Pull the post image at full size (name=4096x4096) straight into Figma with createImageAsync as a locked REF.
- Measure, don't eyeball: draw the image on a canvas and scan rows and columns for colour runs (white outlines, button faces). Edge slopes and corner points come out exact, then build at 1:1 frame coords.
- Toggle a 50% REF overlay inside the build frame to check alignment.
- lawfio_ Notice dialog v1: 8.0. Persona style: slanted white-outlined black panel, layered lavender/blue/purple shards behind, halftone corners, slanted buttons with halftone ends, chunky "!" badge, italic serif title with black and white outlines. Gaps: custom title font, mascot placeholder, BG texture.

## References (everything used so far, to revisit later)
YouTube tutorials (watched in the browser only):
- Kekuzav, "The Greatest Anime UI Tutorial on Roblox": https://www.youtube.com/watch?v=BeNTYzzQVcA (Figma page "Tutorial 3 - Kek Anime UI", v4 8.7)
- Kekuzav, Stud UI: https://www.youtube.com/watch?v=gnIKtS3nUqo (Tutorial 4, v2 8)
- Kekuzav, Cartoony UI: https://www.youtube.com/watch?v=z16zs2v-FNI (Tutorial 7, v2 8.7)
- Warren Winters, reward popup: https://www.youtube.com/watch?v=deTwdYN-C7w (Tutorial 8, v2 8.5)
- Warren Winters, Candy Crush style dialog: https://www.youtube.com/watch?v=2eGReLqBaEE (Tutorial 9, v1 in progress)
- Warren Winters, more long Figma builds to do: Runeterra https://www.youtube.com/watch?v=5jInPShKIJ0, Gardenscapes https://www.youtube.com/watch?v=_s2VASzZELY, Ghost HQ https://www.youtube.com/watch?v=qDnUY_AhNjM
- Ryvn, slanted UI: https://www.youtube.com/watch?v=kfBsdwsuIVo (Tutorial 5, too basic)
- MrCrabDev, shop UI: https://www.youtube.com/watch?v=F8w-vTQ71fE (Tutorial 6, too basic)
- luci, spin wheel UI in Figma: https://www.youtube.com/watch?v=Ruc4dNt-QpU (Tutorial 2, too basic)
- RoXplode, "How to make Clean HUD Buttons on Figma | ROBLOX UI" (Tutorial 1, too basic)
- From the brain repo's studied notes, still to build: XbgmvuXdu4g (anime ribbon headers), Pq5SDrDsAq8 (neon profile card), ojjxIkLI2VQ (sci-fi inventory), ZL6C0fi2qjc (AAA game UI in Figma), 0GOraNSc80M (3D notepad icon), 2Bup1qi4LvE (glossy coin), Ow2h6s11xjo (cel-shaded icons)
X posts replicated:
- lawfio_, Notice dialog: https://x.com/lawfio_/status/2132844518747799726 (Tutorial 10, v1 8.0)
- asurauiux, Results screen: https://x.com/asurauiux/status/2119938324710502853 (Tutorial 11, in progress)
X accounts worth following for references: asurauiux, lawfio_, zol_ui, jackdoesui, R9Builds, Niki_Interface, DevionUI, AltroUIUX, NarekArts, unouiux, mortaluiux
Your own references: Rodeo spin wheel screenshot (Tutorial 2 page), your 3D icon pack (Tutorial 1 page), V4 delete/equip buttons ("Claude - Kek Cartoony Trace")
Asset sources: ui-resources.com (halftones, sunbursts; check each creator's license), OpenGameArt CC0 placeholder characters

## asurauiux Results screen (X post), v1.1, self score 8.9
Source: https://x.com/asurauiux/status/2119938324710502853 (author asurauiux). Figma page "Tutorial 11 - X showcase: Results screen (asurauiux)". Build: builds/asurauiux-results-v1.png
What I learned:
- Measure first. Pixel scanning the full size X image gave every band edge as a line (for example the top stripe is y = 238.5 + 0.029x), so the layout lined up with the ref on the first try.
- Patterns are cheaper and cleaner as canvas images than as hundreds of vectors: diamond band, hex outlines and checker halftone were each one generated image, masked to a polygon.
- The checker halftone is squares on alternate grid cells whose size grows toward the panel. Dark maroon (#600006) on red, about 32px grid at 1936 wide. Too light a colour kills it.
- Font matching by width: type the same string in candidate fonts, compare widths and cap height to the ref. Barlow Semi Condensed Black matched the labels and numbers; Oswald Bold matched the title. Anton was too narrow.
- Comic titles are never one straight text line. Split the word into letters, give each a small tilt (2 to 4 degrees) and a stepped baseline, and put a dark offset copy behind each for the extrusion.
- Rows read as 3D because the white outline is thin on top and left and thick on bottom and right, with a black slab shadow under it.
Gaps left: S rank letter shape, faint all over checker inside the panel, softer hex lines.

## t3c_ui Quests UI (X post), v1, self score 8.6
Source: t3c_ui, Quests UI showcase, https://x.com/t3c_ui/status/2015900119343005836 (Figma page "Tutorial 12 - X showcase: Quests UI (t3c_ui)", REF frame locked, REF overlay toggle inside the build). Found through gfxcomet's video "this anime ui style is TAKING OVER roblox" (https://www.youtube.com/watch?v=nSOs8jIYNiA), which features it.
Build: builds/t3c-quests-v1.png
Style: glow-edge dark crimson anime frame. Lessons:
- The frame itself is quiet: near black red body (#1f0f0f to #160808), 1.5px grey border at about 55% opacity, 8 to 12px corners. The punch comes from the content (bright red title bars, white-tipped progress bars) and one glowing red rim on the top edge (2px line plus a 6px blurred copy).
- Header blade = one long polygon with a vertical gradient sampled from the ref (#fc96e2 rim, #ef487e, #e31f47, #cb173c, then a hard drop to #750229 and #49000f at the bottom). Multiply a dark red on the left, screen a pink on the right, then add black tapered brush swooshes (quadratic crescents) running up into the tip.
- Ribbon strip: canvas-drawn X stitch pattern on both edges, red centre with a blurred light sheen, alpha-gradient mask to fade the tail.
- Progress bars: dark track with inner shadow, fill gradient deep red to bright red to pink to white at the very end, plus a red glow. Reads as "energy".
- Selected list item: red tinted fill, lighter border, white node on the timeline. Unselected: same layout, darker title bar, empty node. Last row fades out with an alpha mask to show the list scrolls.
- Font: Nunito Black matched exactly (12px cap at 16.8px). Measure cap height and width with pixel scans, then solve for size.
- Check alignment with a 50% REF overlay inside the build frame before scoring.
Gaps: painted texture on the blade (bokeh, streaks) is flatter than the ref; scroll icon is simpler; reward cards use placeholder art.

## More references found (to build next)
- gfxcomet, "how to design an anime header ui (full tutorial)": https://www.youtube.com/watch?v=wRs0udbxiyY. Method: pencil base shape, gradient, inner shadow in overlay, white overlay highlight shapes, black soft light shadow shapes, inner glow and edge glow, outer glow, grunge texture in colour dodge, fire and brush effects.
- gfxcomet, anime button: https://www.youtube.com/watch?v=apT3HmsHxy4 ; Anime Quests UI: https://www.youtube.com/watch?v=txuNpKtYZno
- ui-resources.com/tutorials, a curated list: Kek Pixel UI, Kek Beginner's Guide, Kek Importing Masterclass, whosajid colors and spacing, gfxcomet anime button and header, Auvality pixel hotbar and anime header, PineappleDev hover animations, Fartmiser pixel UI, Stuxfian colour changing, Raggy Towel bar shapes.
- Airtame, "How to make INSANE Shop UI in Roblox using Figma | FREE": https://www.youtube.com/watch?v=1UAl_vH7g-I
- UI pack previews to study from public posts only (no buying): RoAssets (@RoAssetsRBLX) simulator UI pack preview, PurpleDev (@angeisthere) "Steal An Egg UI Pack" animated preview.
- Edd Coates, Game UI Database (gameuidatabase.com): screenshots of shipped game UI by category, good for frame styles.

## Frames study 1: cartoony simulator frames (MrBalu0 UI pack preview), v1, self score 8.3

Source: MrBalu0 (@BALU111dwbo) on X, "[FOR SALE] BIG ROBLOX UI PACK", Dec 6 2026, https://x.com/BALU111dwbo/status/2129579830798876975 (public preview image only, pack not bought).
Rebuilt: Settings frame (gear, 2 sliders, ON toggle) and VIP frame (crown, perk list, SUBSCRIBE). Figma page "Tutorial 13 - Frames study".

Frame recipe (cartoony simulator style):
- Body: black at about 80% over the scene with a faint 16px checker, 3.5px black outline, radius 7.
- Header (about 72px): light vertical gradient (blue grey #ced9eb to #bccae4, or yellow #f5ee9c to #f7eb71), 2px white line at the top, a thin lighter line just above a dark 10px lip, then a black seam into the body.
- Header watermark: a big version of the frame's icon (gear, crown) in a lighter tint of the header colour, clipped by the header, sitting under the lip.
- Icon left, title right of it: Fredoka (One look), white, 3.5 to 4px black outside stroke, hard black drop shadow y+3.5.
- Close: pink red rounded square, darker lip, white X with black stroke.
- Rows and buttons are "3D pills": black outline, darker lip 4 to 6px, gradient face, 2px white top shine, 2 to 3 diagonal white stripes at 10 to 25%.
- Sliders: dark grey track with black outline, gold gradient fill with a pale shine line, thin white handle.
- Toggle ON and main CTA: lime #d8fb55 to #6ac621 with dark green lip.

Gaps: crown shape thinner and spikier than the ref; header watermarks too faint; Fredoka Bold is lighter than the ref's Fredoka One look; ref body leans slate blue.

## Frames study 2: stud style frame (Fury_UI "New Stud Ui"), v1, self score 8.4

Source: Fury (@Fury_UI) on X, "New Stud Ui, what can i improve?", Nov 22 2026, https://x.com/Fury_UI/status/2124390774972481763 (public image, media HXtaC6_bUAAux98).
Rebuilt: the Hatch EGG frame (header, close, stud panel, Possible Pets pill, 3 pet slots with placeholder cube pets, Auto Hatch / Hatch x1 / Hatch x3). Figma page "Tutorial 13 - Frames study".

Stud style recipe:
- Stud tile: 36px canvas tile, one 24px rounded square (r5) with a white 10% face, a 2px white 35% stroke on the top and left edges, and a black 22% copy offset 2px down right. Tile it at 0.42 to 0.5 scale over gradients (header, panel, close, buttons). Keep it subtle on light panels (about 60%).
- Header: wide pill bar (r22), sky blue #28bbfa to #0293dd, 1px lighter line above a darker lip #007fbd, 4.5px black outline. Eggs sit left and right of the title and the title overlaps them.
- Close: big red rounded square (#ff4d63 to #c8121f) with studs, dark red lip, huge white X with 5px black stroke.
- Body: black at about 80 to 60% (fades lower so the scene shows through), squared top, rounded bottom r26, 4.5px black outline.
- Content panel: light stud panel, near white #eef6f6 at the top to strong blue #1188fb at the bottom, 4.5px black outline, small radius.
- Buttons are flat bricks, not pills: r3, white top line, a lighter band just above a darker bottom edge (inverse bevel), studs at 50%.
- Rarity text uses gradient fills (Legendary gold, Rare magenta, Common grey) under the white name and percent.

Gaps: pets are simple cube placeholders (the ref uses detailed cube pets); my body is darker than the ref's see-through slate; my button text stroke is heavier than the ref.

## Frames study 3: sharp anime frame (Ryzen "Weapon Upgrade UI"), v1, self score 8.7

Source: Ryzen (@ryzenxd475358) on X, "Weapon Upgrade UI, a stylized anime-inspired interface... Designed in Figma", Dec 13 2026, https://x.com/ryzenxd475358/status/2132297471384854876 (public image, media HZdxN5FXgAAE_iE, only 1028x599 so measurements are coarse).
Rebuilt the whole window: jagged red banner header, hex close, two weapon cards with notched tags, red chevrons, requirements strip, Upgrade button. Figma page "Tutorial 13 - Frames study".

Sharp anime recipe:
- Body: charcoal #252525 to #1c1c1c, radius 12, stacked border = 1px black, 2px red #c22414, 1.5px black. Very faint big halftone dots fading from the top right and bottom left corners (about 5% white), and one wide soft diagonal light streak.
- Banner header: a jagged lightning polygon (17 points, sharp tips at the left and a long taper into the frame's top edge on the right), 7px black miter outline. Fill split hard in the middle: bright red #e8401f to #b31600 on top, maroon #6e0d03 to #540b02 below. Thin light red inner rim, diagonal white streaks at 8 to 12%, halftone on the left, all masked to the banner shape.
- Title: Montserrat ExtraBold, white on the top half and grey #c4c4c4 to #a9a9a9 below (hard split gradient), thin dark red outline, hard dark drop shadow, tilted -1 degree.
- Close: pointy top hexagon with rounded corners, orange red rim, inner face split light/dark like the banner, white X with black stroke.
- Tags: arrow tipped label with a small square cap on the left, dark grey or red, split gradient again.
- Cards and slots: slightly lighter charcoal than the body, black outline, 1.5px grey inner line.
- Numbers in neon green gradient with black stroke. Chevrons red with a red outer glow.

Takeaway: the "split gradient" (light top half, dark bottom half with a hard stop) is what makes this anime style read as sharp. It is on the banner, title, tags and close.

Gaps: swords thinner than the ref's chunky ones; ref has a darker swoosh behind the header on the body; damage text a bit lighter than the ref.

## Frames study 4: clean "modern medieval" Gun Store (Hassan Musaddaq), v1, self score 8.0

Source: Hassan Musaddaq (@hassan_musaddaq) on X, "A modern-medival UI i made, what do you think?", Dec 13 2026, https://x.com/hassan_musaddaq/status/2132167426179817708 (public image, media HZb6pZ4bIAAR6sW, 3789x2106).
Rebuilt: torn grunge window, header with title, Money and Bank, torn paper category tabs, license line, 3x3 parchment item cards (bottom row clipped by the window), detail panel with Buy License tag, crossed revolvers, title, price, description, three stat boxes and the torn green BUY bar. Figma page "Tutorial 13 - Frames study".

Clean / medieval recipe:
- Everything is texture, made as canvas images: a near black window with grunge noise and a torn outline (jagged path, 6 to 9px steps, 3 to 5px amplitude), a darker header band whose bottom edge is also torn.
- Type: one serif family only (Lora). Regular for titles and values, Italic for tabs, labels and the hero name. Off white #f1e6d6 on dark, dark brown #24170d on paper. Prices green: #2f6b2a on paper, bright #5fd34a on dark.
- Header extras in muted colour: Money in sage #b9c8a6, Bank in warm grey. Plain serif X for close, no button shape.
- Tabs and cards: torn edge parchment (tan #d9b98a to light #f1dcb5 with dark burnt edges). Active tab is the same torn shape in green with dark green text.
- Detail panel: flat #1a1817, 2px grey brown border, torn top edge strip. Stat boxes are dark see-through rectangles with a thin border, label small grey, value bigger off white, both left aligned.
- Accent tag: torn blue paper (#3f8cf0 to #5aa8ff) with navy italic text. Primary button: torn bright green paper with dark green text, no outline.
- Hero art: the illustration carries the screen. I drew the revolvers on canvas (steel gradient, black 3px outline, fine diagonal hatching clipped to each part, white highlight lines), mirrored and rotated about 31 degrees so the grips sit outside and the barrels cross low.

Takeaway: serif type plus torn edges plus a muted palette gives 80 percent of this look. The last 20 percent is a detailed, etched hero illustration.

Gaps: my revolvers are cleaner and chunkier than the ref's engraved ones; card guns are smaller; stat boxes miss the faint grunge fill.

## Frames study 5: fine line sci-fi chamfer frame (anita, "cyberpunkish whole game ui commission"), v1, self score 8.8

Source: anita (@anqtas) on X, "cyberpunkish whole game ui commission", Dec 16 2026, https://x.com/anqtas/status/2133282638060507207 (public images; I rebuilt the Lore screen, media HZrxQJSWoAAQCkn, 1114x634; the Character screen HZrxQJYWAAAelWZ and HP bar HZrxQJnWYAA1xiL are queued).
Rebuilt: level hex badge, name, class line, gold XP bar, 4 tabs with active state, currency, the big Lore panel with title, rule and diamond, subtitle, three text fields with labels, rules and counters, corner spurs, ticks, dots and the corner triangle. Figma page "Tutorial 13 - Frames study".

Fine line / sci-fi recipe:
- Panel border is three thin parallel lines 4px apart (1.6px each), outer brightest: sage #aeb69f, #939b85, #858d77. Chamfer only two corners (top left about 27px, bottom right about 24px); each inner line's chamfer shrinks by about 0.42 x the offset so the lines stay parallel.
- Details sell it: the outer line overshoots the chamfer by a few px (little spurs), a "+" tick on the top right corner, a "+" tick on the bottom left, three small squares under the bottom left, and a solid sage triangle just outside the bottom right.
- Fill: dark olive gradient #242a22 to #0e130e, with very faint wide diagonal stripes (32px bands every 58px, white about 2%, rotated -30), masked to the chamfer shape.
- Type: Roboto Mono for everything small (10 to 11px, sage greys #8a907f to #b9bfae), Rajdhani Bold for titles and money. No outlines, no shadows. That calm flat type is what makes it read as "pro clean".
- Fields: near black fill, 1.4px grey line with a tiny 7px chamfer; the focused field gets a second outer line and brighter stroke. Labels sit on a rule line that runs to the panel edge.
- Tabs: very dark fill, thin grey border plus an inner line; the active tab just gets lighter lines and a diamond under it.
- Only one warm accent: the gold XP bar (#d8c160 to #e4c552) with a slanted right end.

Takeaway: this style is all restraint. Thin repeated lines, two chamfered corners, tiny decorative marks, mono type. No glow, no gradients on text.

Gaps: tabs in the ref have chamfered double borders; ref body text is slightly larger; I skipped the game HUD bits behind the panel.

## Frames study 6: glossy candy icon tiles (Drew)

Source: https://x.com/DrewSama_/status/2132759606715924873 (Drew @DrewSama_, "UI. Work for commission.", Dec 15 2026). Studied from the 1920x1080 preview only.
Build: builds/glossy-icons-v1.png (Figma page Tutorial 13, frame at 13000,1200). Self score 8.2/10.

Tile anatomy (249x229 tile, measured with a pixel sampler):
- Bloom: chamfered copy 4px bigger, tile colour at 85%, layer blur 24, plus a tight copy at blur 6.
- 3px near black outline (#0b0c10), chamfer about 20.
- Rim: vertical gradient top orange glint, light tint, main, then a hue shifted bottom stop (cyan rim ends purple, pink ends blue). That shift is what reads as "holographic".
- 7px in: saturated bevel band (main to deep), 1.5px light hairline on its edge.
- 17px in: 2px dark line, then the panel (in1 to in2 vertical, radial lift behind the icon, dark vignette, 14 faint sunburst wedges masked to the panel).
- White 4 point glints on the top left and bottom right corners.
- Icon sits high and big (about 150px), with a dark outline stroke 6 to 7px OUTSIDE and a darker 7px extrude copy behind.
- Label: Lilita One, cap height about 40px, fitted per word (long words get a smaller size so the width stays under about 190px), dark outline 7px outside, red copy -3px and blue copy +3px under the white fill = chromatic split. Label overlaps the bottom rim.
- Background: #20232a with 2.5px darker grid lines (#181b22) every 39.4px. Footer: 8px white rounded rules either side of a logo.
Lesson: glossy candy icons are 80% the tile recipe and colour logic, 20% the icon. The icon is where painted 3D (facet borders, rim light, iridescence) separates pro from good.

## Frames study 7: cyberpunk Character screen (anita, same commission), v1, self score 8.4

Source: anita (@anqtas) on X, "cyberpunkish whole game ui commission", Dec 16 2026, https://x.com/anqtas/status/2133282638060507207 (public image, Character screen, media HZrxQJYWAAAelWZ, 1144x653).
Build: builds/cyberpunk-character-v1.png. Figma page "Tutorial 13 - Frames study".
Rebuilt: header and tabs (cloned from the Lore build, active style moved to Character, diamond under it), Attributes panel (title, rule, diamond, POINTS field, 4 rows with square + buttons and hairline dividers), Overview panel (8 stat rows with dim modifier column and bright multiplier column, Talents label with rule, inset talents box with 4 entries and LV x/5 tags), 10 implant slots in two columns with corner-tick boxes and chip glyphs, Subdermal armor slot on the teal HUD band, chevron progress bar, hotbar slots with letter tags and dots.
Recipe notes:
- Make the frame a function first (triple line #aeb69f/#939b85/#858d77 3px apart, TL27/BR24 chamfer, masked diagonal stripes, spurs, ticks, dots, corner triangle). Then each screen of the game is layout only.
- Narrow panels: same function, just new bounds. Stat rows: label left at 11px, two right-aligned columns, 1px rule under each row at about 25% alpha.
- Empty slot: dark square with a 2px L tick on the top-left corner only, label in mono caps under it with wide letter spacing.
- HUD band: teal gradient strip with small up-triangles as markers, then a pill bar of repeated chevrons.
- Weak spot: the character render. A flat block figure reads as a placeholder; use a real free render or Roblox avatar image next time.

## Frames study 8: cyberpunk HP bar + hotbar (anita, same commission), v1, self score 8.6

Source: anita (@anqtas) on X, "cyberpunkish whole game ui commission", Dec 16 2026, https://x.com/anqtas/status/2133282638060507207 (public image, HP bar, media HZrxQJnWYAA1xiL, 937x269).
Build: builds/cyberpunk-hpbar-v1.png. Figma page "Tutorial 13 - Frames study", 1:1 at 937x269.
Measured recipe (pixel sampled):
- HP bar: chamfer TL/BR 10. Vertical gradient: dark edge #306460, top highlight #7dd6cd at 7%, #6bc1b5, #4e958f mid, #318b82, deep band #0b7c6b at 75%, lift #1b968b at 90%, dark lip #0e4138. Then a 1.4px olive bevel #8da58f under it. Masked diagonal stripes 7px apart at 7% white.
- Frame: two chamfered outlines 4px apart (#6d7577 outer, #828a84 inner, chamfer 15 and 12). Small bright tabs (#b9c1a8, 10x3) sit on the inner line at four points.
- End caps: ring 12px + 4px dot + small outlined diamond, linked to the frame with short lines.
- Top ornament: outlined diamond plate with an X, two rounded pill outlines either side, tiny diamond terminals, "///" slashes under it, and RECOVERY in spaced mono caps (6px tracking) with two gold #cab74a diamonds.
- Chevron bar: hexagon pill, pale olive gradient (#eef6d7 highlight, #a9b380 body, #485028 shadow band), dark #394015 chevrons every 18.4px with a 1px light drop line. Outer hexagon outline plus lines out to two small squares.
- Hotbar: [ ] brackets, 10 slots 65x66, pitch 73.6, chamfer TL/BR 11, near-black olive gradient (#2a2d24 to #0a0c09), selected slot lighter (#4e5541 top) with a brighter 2px border and gold mono label. Pentagon number tabs under each slot.
- Lesson: in sci-fi HUDs the "detail" is mostly 1px outlines offset from the main shape (double frames, end caps, terminals). The main shapes stay simple.

## Style study 9: pixel grunge Inventory (joshua, Kek inspired), v1, self score 7.6

Source: joshua (@j9shwa) on X, "first pixel ui ever in my life inspo @kekuzav made in figma", Feb 18 2026, https://x.com/j9shwa/status/2024290663731179926 (public image, media HBe5oVNWsAAjOWy, 1199x649). Found via X media search "pixel ui roblox figma".
Build: builds/pixel-grunge-inventory-v1.png. Figma page "Tutorial 13 - Frames study", 1:1 at 1199x649. Everything is vector; items, character and background are my placeholders.
Recipe:
- Torn paper frame: three jagged polygons. Black outline (amp 5), white paper edge (amp 4, 2.5px steps), then the gray body inset 5px (amp 2.2). Generate the jag by walking the rect perimeter in small steps and pushing each point out by a seeded random offset.
- Body: radial gray #6a6a6a center to #3e3e3e edge, plus Figma NOISE effect (MONOTONE, size 1.2, density 0.6, black 35%). Noise is what sells "grunge". Effect object takes type, noiseType, noiseSize, density, color, visible (no blendMode key).
- Blood: seeded splatter = 4 to 8 irregular core blobs plus 50 to 90 tiny specks thrown outward, #6b1717 at 88%, a darker core pass, clipped to the panel body by a mask (mask must be the bottom child of the group).
- Pixel fonts available in Figma: Pixelify Sans (Bold for title and labels), Silkscreen, Press Start 2P, Jersey 10 to 25, Tiny5, VT323, Micro 5, Handjet.
- Title: Pixelify Sans Bold 42, white, 3px black outside stroke, 3px hard drop shadow (radius 0).
- Tabs: grungy torn smudge behind the word. Active is a white smudge with dark text; inactive is a near-black smudge with white text and black outline.
- Slots: 64x65, black 2px, inner 1px #bebebe rim, dark gradient, items fill the slot. Green check badges overlap the top-right corner.
- What I lost: the ref uses painted art (mountain painting, armor renders, avatar render). Vector placeholders score low on those. Next time drop in real free renders or ui-resources art and keep vectors for frames, tabs and type.

## Pack study 10: Simulator HUD (RoAssets UI pack preview video) - self score 7/10
- Source: RoAssets (@RoAssetsRBLX), "A NEW CHEAP UI PACK HAS RELEASED!" (12+ editable frames, 10+ HUD, bonus admin panel), Nov 29 2026, https://x.com/RoAssetsRBLX/status/2127156222067364109 . Studied video frame 0 (poster image), watched in browser, nothing downloaded.
- Build: builds/roassets-hud-v1.png (Figma page Tutorial 13, frame "Simulator HUD v1").
- Simulator HUD layout (1200x675): 2x3 tile grid on the left (93x91 tiles, 3px gaps), three top tabs with the middle one taller (Home 193x75 vs 151x57), spin wheel in a navy shield top right, Starter Pack + X2 boosts + FREE button down the right edge, cash bottom left, XP bar + three level buttons bottom center, boost timers bottom right.
- Tile recipe: dark outline (#0d0418, r10) > vertical body gradient > darker bottom lip (5-6px) > white top shine at ~35% > icon > Fredoka/Lilita label with dark outside stroke and hard drop shadow.
- Sampled gradients (top to bottom):
  - Store #ff0b7e > #f41e5d > #e81f44, lip #b72637
  - Pass #fcdb3b > #f8c922 > #faa92c
  - Rebirth #ce0cff > #b42af9
  - Index #a3e8f7 > #c7efff > #85c5f1 > #3892ea
  - Codes #cafc04 > #b3f000 > #8cff35
  - Daily #eed349 > #f5bc37 > #f6a935
  - Shop tab #fd338d > #f22e5d; Home #94e0f7 > #5baaf7 edge #134684; Upgrades #c8f71a > #67fd00
- Diagonal stripe sheen: one linear gradient with hard stops repeating white 16% / 0%, angled about 30 degrees, laid over the button body. Same trick on the XP track at 35%.
- Level button labels are white with a dark stroke in the button's own hue (orange-brown, navy, purple), not black.
- Inactive boosts are shown faded (about 55% opacity), active one at full colour.
- Reused Daniel's pasted icons (Ref_backpack, Ref_ticket, Ref_book, Ref_cash, Ref_star, RefPNG_gift) as scaled clones.
- Gap: their icons are painted 3D renders. Vectors cannot match that; next time pull matching free renders from ui-resources or a free icon pack.

## Pack study 11: Codes panel (same RoAssets video, 0:36) - self score 8.5/10
- Source: same post as Pack study 10, https://x.com/RoAssetsRBLX/status/2127156222067364109 , frame at 0:36. Build: builds/roassets-codes-v1.png.
- Method that unlocked video frames: the X video draws to a canvas untainted, so seek -> drawImage -> contact sheet of 16 frames (every 4 s) to pick panels, then paint one frame full size over the page, screenshot, and drag-drop that screenshot into Figma as a locked REF. Colours sampled straight from the canvas with getImageData.
- Panels in the video: Store, Send a Gift, Shop, Upgrades, Season Pass, Rebirth, Index, Codes, Free Reward, rainbow Store, Settings, Admin Panel.
- Panel recipe (410x280): near-black border #060e15 r7 > yellow header 55px (#feda3f > #ffca29 > #fbaf0e > #e08a0a) on a 4px brown edge #88511c > 22% white top shine > big faded check watermark on the right (#fff3a0 at 55%, round caps) > body is a dark checker (#101217 / #181a20, 12px squares, done as a tiled IMAGE fill made from a 24px canvas PNG) with a soft top and bottom shade.
- Verified badge icon breaks out of the top-left corner (24-point star, r33/r28, blue gradient, white check on a dark under-stroke).
- Close button: pink tile #ff2a86 > #e7375e, lip #a0123a.
- Input: #150a21 fill, 3px inside stroke #914ac5, white bold text without outline.
- Redeem: yellow tile #ffe24a > #fdcf2e > #f7af2b, lip #8e581f, stripe sheen 10%, label near-white #eef1f8 with heavy dark outline.
- Error line: small red #e5525b text under the button.

## Pack study 12: Rebirth panel + toasts (same RoAssets video, 0:25) - self score 8/10
- Source: https://x.com/RoAssetsRBLX/status/2127156222067364109 , frame 0:25.6 (the panel opens with a pop animation, so step in 0.2-0.5 s until the frame is clean). Build: builds/roassets-rebirth-v1.png.
- Same shell as the Codes panel, header swapped to purple: #ef5af2 > #df3fe7 > #cd29e7 > #b428ee > #9a1ed8, edge #520c8e, 8% stripe sheen, faded house watermark.
- Layout: left sunburst box (121x157, rays masked to the box, radial fade + vignette) with the big icon; right side two "from -> to" cards (silver #e2e7fb > #9aa3c2, gold #ffe86a > #e1b158) with an arrow between; Requirements box with a gold progress bar; bottom row green Rebirth (#d6fe36 > #affd32 > #9fff74, lip #1b481a), grey OR, gold Skip with tiny sub-label and a price chip overlapping its top-right corner.
- Toasts: dark bars that fade to 0 at both ends (horizontal alpha 0 > 0.88 > 0.88 > 0), red bold text with a dark stroke, thin white fading line under each.
- New icon: circular rebirth arrow from two Figma ellipse arcs (arcData with innerRadius 0.52), white/silver and red halves, triangle head placed on the arc tangent. Reused it to replace the HUD's crude Rebirth icon.
- Mask lesson repeated: rays drawn as triangles bleed out of the box until grouped with a mask rect as the bottom child.

## Pack study 13: Settings panel (same RoAssets video, 0:54) - self score 8.5/10
- Source: https://x.com/RoAssetsRBLX/status/2127156222067364109 , frame 0:54. Build: builds/roassets-settings-v1.png.
- Header swapped to silver: #d8e2f4 > #c0cfe8 > #a8bad5 > #8a9bc0 > #7a8ab0, edge #384463, faded gear watermark. Blue gear icon (#6ab0ff > #2467d2 > #17447c) breaks out of the corner like the other panels.
- Setting rows (410x53, 8px gaps): dark purple edge #5a0a8a, body #d43cff > #c906fc > #c41df8 > #870fd9, 1.5px light border #d18af0, right side darkened 15%, 7% stripe sheen, white label with dark stroke on the left.
- Slider: #190522 track with #5e0c90 border, gold fill (#ffd24a > #f6b217 > #c48221) with a 30% top shine, gold star knob sitting on the fill end, percent right-aligned.
- Toggle "OFF": washed pink tile (#ffc6c0 > #f2a7a2), white label with a muted stroke.
- Stepper: red minus tile, dark purple value box with #8835bb border, gold plus tile.
- Rule of the pack: every panel shares one shell (black border, checker body, 52-56px gradient header with stripe sheen and a faded watermark of its icon, breakout icon top-left, pink X). Only the header colour and icon change per panel. Build the shell once as a component.

## Pack study 14: RoAssets Season Pass panel
Source: RoAssets UI pack preview video, https://x.com/RoAssetsRBLX/status/2127156222067364109 (frame 0:21.5). Build: builds/roassets-seasonpass-v1.png. Self score 8/10.
- Same shell as the other panels, header swapped to yellow (#ffe24a > #fed21d > #fac92a > #f6ad11 > #c57912, edge #8c5722) with a gold ticket breakout icon.
- Grid: yellow column-header tiles (Lvl., 6..10), a row label cell on the left (FREE blue tile, PREMIUM peach-to-orange tile with a crown), then 96x88 item cells with 3px gaps. Free cells are grey glass, premium cells are brown glass, so the tier reads at a glance.
- Each cell: small white label on top with a dark stroke, the item render centred, a green check bottom-right. Claimed cells get a 22% black dim, not a colour change.
- A half-cut column on the left sells "this scrolls" better than a scrollbar alone. Keep the thin scrollbar under the grid too.
- Footer bar: "Lvl 100" with the number in gold, a white XP bar with an orange fill, then gold SKIP and green CLAIM tiles.
- Recolouring image clones (tickets, cash): tint with a COLOR blend layer over a masked clone instead of editing fills. Works on PNG rects and vectors alike.
- Gap left: the item renders. The pack uses painted 3D clover, cash stack, wheel and mystery box. Mine are flat-ish clones. Next time pull renders from a free pack or ui-resources instead.

## Pack study 15: RoAssets Index (collection) panel
Source: RoAssets UI pack preview video, https://x.com/RoAssetsRBLX/status/2127156222067364109 (frame 0:30). Build: builds/roassets-index-v1.png. Self score 8/10.
- Same shell, header swapped to sky blue (#8ee0ff > #6cc6fb > #56b0f5 with a lighter #7ccbfd bottom band, edge #0f4c93), faint stripe sheen, and a big tilted watermark of the panel icon at about 18% opacity in the header.
- Breakout icon: the book sits half outside the panel's top-left corner, tilted about 10 degrees, roughly 1.4x the header height. That overlap is what makes it look "designed".
- Grid of 120x121 cells, 8px gaps, inside a clipping frame so the third row is cut off (reads as scrollable). Thin grey scroll thumb on the right.
- Cell recipe: radial grey glass body, 8 white sunburst wedges at 12% opacity, dark vignette at the edges, soft top shine, 3px inner border coloured by rarity (common #c3c7c6, uncommon #98dc52, rare #5ad6ea).
- Text stack per cell: rarity name (10px, tinted to the rarity), income in yellow-green (#e6ff52, 13px), item name at the bottom (14px). All Fredoka One with dark outside strokes.
- Locked items are pure black silhouettes. Trick: clone the icon as a mask and put a black rect over it, so any PNG or vector becomes a silhouette without touching the source.
- Right side: a column of rarity filter buttons (white, ice blue, purple, gold, red, rainbow) using the usual body + darker lip + top shine stack. Rainbow = horizontal 7-stop gradient with a vertical light-to-dark overlay on top.
- Gap: unlocked item art. The pack uses painted renders (taped orange box, cash stack, glossy clover). Mine are recoloured clones of the pasted vector pack.

## Pack study 16: RoAssets Free Reward panel + toasts
Source: RoAssets UI pack preview video, https://x.com/RoAssetsRBLX/status/2127156222067364109 (frame 0:42). Build: builds/roassets-freereward-v1.png. Self score 8/10.
- Smaller panel (466x302) on the same shell; header in lime (#c9ee52 > #9be22c > #6fd70f, lighter #86f01e bottom band, edge #038906), gift breakout icon and a faded gift watermark.
- Two-column body: left a 186x225 reward card (purple radial #b44cff > #7c0fd6, light #e9a2ff 3px inner border, white sunburst at 8%, soft white glow behind the item), "FREE REWARD!" and the amount in lime #c4f54c with a near-black green stroke.
- Right column: numbered blue step buttons (body #8be0ff > #3f95e6, lip #2a6aa8). The number is set much bigger (30px) than the label (18px), which makes the steps scannable.
- The Claim button is a slight parallelogram (6px skew) in gold (#ffe24a > #f09a17, lip #a85d0c) with a diagonal white streak at 18%. The skew alone makes it read as "the action".
- Toast messages sit above the panel on a dark band that fades out at both ends (black 55% in the middle, 0 at the edges), red #ff3d3d text with a very dark red stroke. Stacked toasts just repeat the band 37px apart.
- Gap: my gift is a COLOR-tinted clone, so the bow turned purple too. Next time tint only the box layer or use a two-part gift.

## Pack study 17: RoAssets Store (currency shop) panel
Source: RoAssets UI pack preview video, https://x.com/RoAssetsRBLX/status/2127156222067364109 (frame 0:02.5). Build: builds/roassets-store-v1.png. Self score 8/10.
- Hot pink header (#ff2d86 > #fe095e > #e8044f, lighter #ff5c7e bottom band, edge #690813) with the basket breaking out top-left.
- Layout trick for a currency shop: a 2x2 grid of small offers on the left, one big "Best Value!" card on the right that is as tall as the whole grid. The size difference does the selling.
- Small offer tile (125x143): dark blue name band on top (#2f74c4 > #1d4f98), light blue body (#a9e7ff > #5fb6f0) with white sunburst at 13%, item pile in the middle, bonus "+10%" top-right in yellow-green, amount under the item in lime.
- The item pile grows with price: 1 stack, 2 stacks, 3 stacks, then a bag plus stacks. You read the value without reading numbers.
- Buy row: a small purple gift button (gift to a friend) next to a wide gold price button with a currency coin and the price.
- Best Value card: orange header band with "Best Value!" in light blue and the pack name in white, yellow body (#ffe84a > #f1a822) with a white glow behind a big pile, bigger amount (30px), bigger buy row.
- Layer order matters inside a tile: body, rays, band, item, then buttons, then ALL text last. Re-stacking items after a rescale buried the price text once.

## Pack study 18: RoAssets Upgrades hex skill tree (8/10)
Source: RoAssets UI pack preview video, https://x.com/RoAssetsRBLX/status/2127156222067364109 (frame 0:14.6, clean frame before the toasts at 0:16).
Build: builds/roassets-upgrades-v1.png (Figma page Tutorial 13, frame "Upgrades hex tree v1").
- Hex nodes: figma.createPolygon with pointCount 6 gives a pointy-top hex. Flat width = height x 0.866. Honeycomb spacing is about 0.82 x width across and 0.64 x height down.
- Each node stacks: soft dark shadow (blurred, offset down), dark outline hex, gradient body hex, a white checker overlay at about 16% (tiled image fill), a top light, then icon and 3 text lines (name, level, lime price).
- Locked or special nodes use a rainbow body (teal, blue, purple, pink diagonal). Make the gradient strong or it reads as plain blue.
- Header: green striped title bar with a big breakout arrow icon on the left, a faint arrow watermark on the right, red X, and a dark money box hanging under the bar.
- Shadow: a warm brown shadow reads flat on yellow. Near black at about 60% with a 6px blur matches the pack better.
- Gaps: painted 3D icons (lucky block cube, gold crown with gems, clover) still beat my recoloured clones.

## Pack study 19: RoAssets Shop crate list (8/10)
Source: RoAssets UI pack preview video, https://x.com/RoAssetsRBLX/status/2127156222067364109 (frame 0:09.4, list scrolled to the top; 0:10 is mid scroll).
Build: builds/roassets-shop-v1.png (Figma page Tutorial 13, frame "Shop v1").
- The shell is a clone of the Store panel: same pink header, basket breakout icon and red X. Only the title changes, plus a yellow Restock button left of the X.
- A list panel is a clipped frame holding rows. Each row: dark outline, slate gradient body, faint dark checker, a 1px white top line, then a rarity tile on the left.
- Rarity colour goes in two places: the tile background (white, blue, purple, gold) and the small rarity label under the name. The name stays white.
- Text layout per row: name top left (big), rarity under it, a 2 line description right aligned top right, "Nx available" in orange bottom left, and two buttons bottom right (yellow Robux price, green cash price).
- Footer: a darker strip across the panel bottom with the restock timer in orange. It reads as part of the panel, not a separate box.
- Thin scrollbar on the right edge, track darker than the body, grey thumb.
- Gaps: my crate is a tinted clone and paler than the pack's glossy orange box. The robux coin icon is a tinted stand-in.

## Pack study 20: RoAssets Send a Gift popup over the Store (7.5/10)
Source: RoAssets UI pack preview video, https://x.com/RoAssetsRBLX/status/2127156222067364109 (frame 0:06).
Build: builds/roassets-sendgift-v1.png (Figma page Tutorial 13, frame "Send a Gift v1").
- A child popup sits on top of the parent panel with no dim layer. The pack relies on the popup's strong colour and its drop shadow to separate it, so don't add a dark overlay just because it's a modal. I added one first and it made the build less like the reference.
- Popup recipe: dark purple outline, vertical purple gradient (#de2bff to #b40af9 to #8a0af2), a faint white checker at about 35%, a 2px white inner top line, then a black drop shadow offset down.
- Layout: gift icon and title top left, a small red X top right (smaller than the parent panel's X), a "Gifting: VIP" line, a darker inset search bar, and an empty state line centred in the body.
- Error toast: red text with a dark outline on a dark band that fades out at both ends (a linear gradient with alpha 0 at the edges), placed right above the panel header.
- Gaps: my popup X is too big and too red, and the store behind isn't scrolled to the VIP section like the reference.

## Pack study 21: RoAssets Admin Panel with side tabs (8/10)
Source: RoAssets UI pack preview video, https://x.com/RoAssetsRBLX/status/2127156222067364109 (frame 1:02).
Build: builds/roassets-admin-v1.png (Figma page Tutorial 13, frame "Admin Panel v1").
- Same panel shell as Store and Shop, recoloured: purple header (#d714ff to #b00af9 to #8708d8), darker purple edge, a gold crown as the breakout icon, and the same crown faint at about 22% as the header watermark.
- Dark utility body: near black slate (#1b1d23) with a dark checker at about 35% instead of a bright fill. Admin and settings style screens read as "tools" this way.
- Side tab list: 7 stacked 3D pill buttons (outline, darker lip, gradient body, shine), each with a small icon and a left aligned label. Unselected tabs are purple, the selected tab swaps to the yellow button colours. Same shape, only the palette changes.
- Content area: title plus a muted subtitle, a dark inset text box with a character counter under its right corner, then a wide primary button (yellow) next to a narrower secondary one (blue), then muted helper text.
- Watch generic text loops: my tab-resize loop also caught the "Announce" page title because it shared the tab's text. Filter by position or name the nodes.
- Gaps: the pack's crown has gems and shading, and its tab icons are bigger and painted.

## Icon study: glossy painted icons v2 (crown, crate, lucky block, clover)
Source/inspiration: RoAssets UI pack preview video, https://x.com/RoAssetsRBLX/status/2127156222067364109 (crown, crate and lucky block icons seen in the Admin, Shop and Upgrades frames). Built from scratch as vectors, no tracing of the pack art.
Build: builds/glossy-icons-v2.png (Figma page Tutorial 13, frame "Glossy icons v2 (painted pass)").
What made these read as "painted" instead of recoloured clones:
- Crown: back points drawn first in a darker gold so the crown has depth, front body is a vertical gradient (light top, deep orange bottom), one big soft white shine on the left point, a separate band with 5 round gems (each gem = dark rim + bright core + tiny white dot), pearls on every tip.
- Isometric cube (crate, lucky block): three faces with fixed points top (100,30),(170,62),(100,94),(30,62); top face lightest, left mid, right darkest. One thick silhouette outline (sw 8) on a merged shape beats outlining each face. Inset bevel = the same face shrunk 10 to 12 percent in a lighter tint.
- Text on a cube face: skew it with relativeTransform [[1,0,tx],[0.457,1,ty]] (minus for the other face) so the "?" sits on the plane.
- Clover: one heart leaf path rotated 4 times at 45, 135, 225, 315 degrees around the centre, green gradient, darker vein lines, small white oval glints, short curved stem.
- Every icon gets a ground shadow ellipse (dark, ~35 percent, wide and flat) under it. It sells the 3D more than anything else.
Score: 8/10. Gap vs pro packs: no inner rim light on the bottom edge, gems could use a second highlight.

## Icon swap pass: glossy icons into the RoAssets panels (v2)
Source: same RoAssets pack video, https://x.com/RoAssetsRBLX/status/2127156222067364109
Builds: builds/roassets-admin-v2.png, roassets-shop-v2.png, roassets-upgrades-v2.png
- Built each icon once in an "icon library" frame, then cloned it into panels: clone, clear the frame fill, turn off clipping, remove the ground shadow (panels have their own depth), rescale by target width, centre on the old icon's bbox, hide (not delete) the old icon.
- Swapped: Admin header crown, the four Shop crates, Upgrades lucky block, crown and luck clover, plus the X2 Luck clover on all 10 HUD frames in one loop.
- Result: the panels jump about half a point each because the icons now match the pack's painted look. Admin 8.5, Shop 8.5, Upgrades 8.5.
- Lesson: make the icon library first, then the panels. Every panel I built before the library had weaker icons.

## Pack study 22: Rainbow Store (Limited crate card + Starter Pack)
Source: RoAssets UI pack preview video, https://x.com/RoAssetsRBLX/status/2127156222067364109 , frame 0:44.5 (store scrolled to the Limited crate offer).
Build: builds/roassets-rainbowstore-v1.png. Score 8/10.
- Limited card: 6-stop diagonal rainbow (purple, pink, yellow, green, cyan, blue) + white checker at 18% + white top sheen fading to 0. Dark plum outline (#2b1638) instead of black keeps it soft.
- Drop table row: big crate, white arrow, then 5 small tiles that grow in size as the odds drop (65%, 25%, 8.99%, 1%, 0.01%). The rarest tile is taller and gold, the rest are 50% dark glass so the rainbow shows through. Odds sit centred on the tile's top edge.
- Two buy buttons (3 crates / 1 crate) with a tiny purple gift button on the top-right corner and a tilted red strikethrough old-price tag on the top-left. These little overlaps are what make it look "designed".
- Starter Pack card: orange gradient, cream ribbon bow behind the crate (two tilted ellipse loops + darker holes + knot), timer top-right, tilted yellow "VALUE!" over the price button.
- New library icon: glossy cash stack (isometric slab, paper edge lines on the sides, yellow strap wrapping top and side, gloss sliver on the top edge). Also swapped into the X2 Money slot on all 11 HUD frames.
- Gotcha: cloning a tinted image group (image + COLOR blend layer) into a new parent broke the blend and rendered a flat blob. Build real vector icons instead of cloning tint groups.
- Gaps: REF has a soft sunburst behind the bow and a red basket breakout icon (mine reuses the backpack).

## Tutorial: anime header UI, fire style (gfxcomet)
Source: gfxcomet, "how to design an anime header ui (full tutorial)", https://www.youtube.com/watch?v=wRs0udbxiyY (27:37, Photoshop). Chapters: 0:00 constructing the layout, 1:16 base coloring, 4:45 shading and depth, 7:28 creative elements, 11:00 detailing and glow, 17:04 final touches, 23:19. Final frame studied at 26:38. Also at 0:02 a purple Battlepass header example (same technique, other palette).
Build: builds/gfxcomet-anime-header-v1.png and -detail.png (Figma page Tutorial 13, "Anime header v1"). Score 7.5/10.
Process from the video, translated to Figma vectors:
1. Silhouette first, in white: one long slab with a concave left end, a thin tapered blade above it, a hooked wing on the right, and a dark crescent slash cutting between them. Several separate fragments, not one shape, is what makes it read "anime".
2. Base colour: horizontal gradient deep red to orange to yellow, bright yellow inner edge (stroke INSIDE) and an orange outer glow (drop shadow, 0 offset, radius ~20).
3. Shading clipped inside the shape (Figma: mask group): red band through the middle with layer blur, light at the top, 3 to 4 white diagonal streaks at -35 degrees (~20% opacity), white rim along the bottom edge.
4. Creative elements: thin flame swooshes that cross the edges. They must taper to a point at BOTH ends (path ends at its start point) and fade to 0 alpha at both ends of the gradient, otherwise they look like bananas.
5. Detail: thin wavy heat lines inside the shape at ~28% (stands in for his ripple and grunge textures), embers (tiny glowing dots, clustered under the banner), a 4-point sparkle star with double glow on the left end.
6. Panel: black rounded rect, edge stroke with a gradient that is bright cream at the ends and dim in the middle, plus a soft orange glow rising from the bottom.
Gap vs REF: his fire texture and burnt ragged edges come from smudge brushes and grunge overlays in Photoshop. In Figma the next step would be a ui-resources.com fire or grunge texture clipped in with Color Dodge or Overlay.

## Variant: header recoloured to Battlepass purple (v1b)
- Source: same gfxcomet video (wRs0udbxiyY), intro example at 0:02 shows a purple Battlepass header.
- Process: cloned the fire header frame, then shifted hue by -95 degrees on every saturated fill, stroke, gradient stop and glow colour. Grey and black (saturation under 0.25) left alone so the panel stays black.
- Gotcha: text strokes got shifted twice (loop plus a manual pass) and went teal. Shift each node once, then hand-set the title outline to a deep purple.
- Lesson: build a header once with clean gradients and it reskins in one script. Keep a palette per theme (fire, battlepass, ice) instead of rebuilding.
- Score: 7.5/10, same gaps as v1 (no painted fire texture, edges too clean).
- Build: builds/gfxcomet-anime-header-v1b-battlepass.png

## Tutorial: Airtame, rainbow pixel stud Shop (8/10)
- Source: YouTube, Airtame, "How to make INSANE Shop UI in Roblox using Figma | FREE EXPORT", https://www.youtube.com/watch?v=1UAl_vH7g-I (final layout seen at 9:20). Note: the video also promotes a Figma to Studio plugin; I did not install or use it.
- Style: retro pixel font (Press Start 2P for labels, Silkscreen Bold for the big title), rainbow header, stud and diamond textures, thick black outlines, translucent dark panel over the game.
- Their process (summarised): frame with corner radius, dark fill at 50% opacity, black stroke so it doesn't blend in; header bar with a 7 stop rainbow linear gradient; flat drop shadow (blur 0) for depth; duplicate the shape without stroke and fill it with a tiled pattern image for the stud look.
- My technique upgrade: generated the tile textures in code. A canvas in the Figma tab draws a 48px diamond quilt, a 32px square stud and a 40px baseplate stud, toBlob to PNG bytes, figma.createImage(bytes).hash, then use as IMAGE fill with scaleMode TILE. No downloads, fully my own, and reusable.
- Pixel text recipe: white fill, black stroke OUTSIDE (4 to 8), DROP_SHADOW with radius 0 and offset y 3 to 7 for the chunky look. Big title letters placed one by one, each rotated a few degrees alternately.
- Rotated text gotcha: Figma rotates around the top left corner. To rotate around the centre, set x = cx - (w/2 cos r + h/2 sin r), y = cy - (-w/2 sin r + h/2 cos r). Colour part of a string with setRangeFills (the green R on prices).
- Scalloped badge: figma.createStar with pointCount 24 and innerRadius 0.9 reads as a scallop, 18 points at 0.86 is too spiky.
- Gaps vs ref: their SHOP letters have a slight bevel, their header pattern is smaller and softer, and their basket is chunkier.
- Build: builds/airtame-rainbow-shop-v1.png

## Pack study 23: Wanders Workshop "Ultimate Studs UI Pack", Rebirth frame (8.5/10)
- Source: YouTube, Wanders Workshop, "Ultimate Studs UI Pack for Roblox | 30 Fully Animated Frames", https://www.youtube.com/watch?v=Hai4Dal29Ao (Rebirth frame at 0:55). Seller preview video, pack not bought.
- Frame style: charcoal body (#34363b to #25262a) with thick dark outline plus a 2px white rim at 12% inside; a separate header bar that is wider than the body and sits over it, pink red with diagonal white stripes at 16%; close button is a darker red block in the header split by a dark divider line.
- Layout: current vs next rebirth cards with a yellow chevron, progress bar with the cash icon overlapping its left end, a red warning line, then a green action button and a rainbow premium "skip" button.
- Cards: vertical gradient plus a sunburst (22 alternating wedges in one path, white 13%) and a big faded watermark of the header icon in the corner. The "next" card gets a gold stroke and a gold outer glow so the eye goes there.
- Refresh icon: two thick arcs (radius 36, stroke 24 colour over 36 dark) each about 160 degrees, with triangle heads placed using the arc tangent. My first try with thin arcs read as an eye, not arrows. Thicker arcs and a tighter radius fixed it.
- Helpers made: __sunburst(par,cx,cy,R,n,col,a) and __rebirthIcon(par,x,y,size,opacity,colours), reusable for any wheel or reward card.
- Gaps: their header icon is a bit chunkier and tilted, and their lucky block icon is flatter. Otherwise very close.
- Build: builds/wanders-studs-rebirth-v1.png

## Pack study 24: Wanders Workshop studs pack, Season Pass frame (8.5/10)
- Source: same video as study 23, https://www.youtube.com/watch?v=Hai4Dal29Ao (Season Pass at 0:36).
- Same frame shell as the Rebirth frame, header recoloured purple. Reusing a shell across a pack is how sellers keep 30 frames consistent: one body, one header style, swap the header colour per screen (red rebirth, purple pass, green shop).
- Layout: header with Quests and Claim All pill buttons; info row (premium buy pill with robux price, gold "Tier 3" and XP text, purple XP bar, "Reach Tier 25" box); two reward rows (premium gold, free blue) with big row labels on the left; a clipped track so tiles cut off at both ends (shows it scrolls); numbered tier badges sitting on a dark track line between the rows; page count and three skip buttons at the bottom.
- Tiles: vertical gradient, sunburst wedges at 12%, label top centre, quantity bottom right, big padlock over premium items.
- Gold text trick: make the text with __txt, then replace fills with a yellow to orange vertical gradient. Gradient text reads as "currency / level".
- Bug I hit: finding the lock with /lock/i also matched "LUCKY BLOCK" text. Match exact node names, never loose regex, when both labels and assets live in one frame.
- New helper: __ticketIcon(par,x,y,size,rot), a gold ticket with notched sides and a star.
- Build: builds/wanders-studs-seasonpass-v1.png

## Pack study 25: Wanders Workshop studs pack, HUD (8/10)
- Source: same video, https://www.youtube.com/watch?v=Hai4Dal29Ao (HUD at 0:46).
- HUD button recipe (stud style): rounded square (r 12) with a vertical two tone gradient, dark 4px outline, a hard dark copy offset 5px down as the shadow, 2px white rim at 30% inset 5px, a top shine (white 45% to 0) on the upper 30%, icon breaking slightly out of the top, and the label in white with a dark outside stroke overlapping the bottom edge.
- Sizes: main buttons (Shop, Rebirth) 82px, secondary (Index, Pass, Quest) 66px, offset into a second column. Red "!" notification circle with white ring on the top right corner.
- Top centre: hanging objects (clock on a strap, wheel on a gold hanger) with a big outlined label and a small green pill under each (CLAIM, FREE SPIN). Hanging them from the top edge makes them feel physical.
- Bottom: cash counter on a black to clear gradient strip, green gradient number, small green + button, gold "Friend Boost" line; hotbar slots in the centre; multiplier stack bottom right.
- New icons: cart (basket path, grid lines, chrome handle, two wheels), quest scroll (paper, two wooden rolls, red "!"), clock and 8 segment wheel.
- Gotcha: my __txt helper only takes a hex string for colour; pass '#ffffff' then overwrite fills with a gradient after.
- Gaps: their hotbar icons fill the slots more, their book and bag icons are more painted.
- Build: builds/wanders-studs-hud-v1.png

## Pack study 26: AssetDesk comic style character select (8/10)
Source: AssetDesk, "Roblox Anime UI Kit: comic style main menu, character select and emote wheel", https://www.youtube.com/watch?v=aW6CpiUEjtQ, frame 0:12. Build: builds/assetdesk-comic-charselect-v1.png (my own text and placeholder character).
- Style recipe: split screen. Cream paper side with a thick black ink spiral (Archimedean path, r = 8 + 9.2*t, stroke 30, round cap, second thin wobbly stroke for brush feel) and white/black splats. Red side (#c4141e to #7a0a12) with concentric 8 point star outlines alternating dark and light red, plus halftone dots that grow toward one edge.
- The boundary is a hard diagonal polygon with a black ink edge, and a dark red wedge cut into the top.
- Ransom note text is the signature: every letter its own font (Anton, Bangers, Archivo Black, Black Ops One, Bebas Neue, Montserrat Black Italic), size jitter about 6 percent, rotation jitter about 2 degrees, every third letter inverted onto a paper tile. Wrote a __ransom(par, str, x, y, size, opts) helper.
- Everything is skewed: black slabs are 4 point polygons, never rectangles, tilted 2 to 4 degrees. Stat bars step diagonally (dx -16 per row) with red/cyan diamond gems on the ends and diamond pips under them.
- Roster cards are tilted polaroids with alternate rotations (4, -3, 2, -4) and a red tag in the corner. Selected card gets a red back plate.
- Stickers (WHO IS NEXT?, PICK ONE) are ransom text on bordered paper pads.
- Big vertical outlined title reads top to bottom (rotation -90), and a thin black edge strip carries repeated small text.
- Gaps vs ref: the ref character is a 3D render, mine is a flat blocky placeholder; ref ransom letters are wilder (outlined glyphs, more fonts); I swapped the kanji for letters because no CJK font loaded.

## Pack study 27: AssetDesk comic style main menu (7.5/10)
Source: AssetDesk, "Roblox Anime UI Kit: comic style main menu, character select and emote wheel", https://www.youtube.com/watch?v=aW6CpiUEjtQ, frame 0:03. Build: builds/assetdesk-comic-mainmenu-v1.png (my own text, placeholder chibi character, generic star emblem instead of the seller's logo).
- Same kit language as the character select, but the halves swap: red curtain on the left (vertical stripes made from transparent-black-transparent gradient bars every 38px plus a thin light highlight), black and white zigzag starburst on the right.
- Zigzag burst: 26 concentric 16 point stars, radius step 34, inner ratio 0.8, alternating black and paper fills. Fewer, fatter rings (my first try, step 62) looked clumsy. Dense thin rings is what sells it.
- Selected menu item = white card with black ransom letters, sitting on a black slab on a jagged red burst, with a red arrow pointing in from the right. Unselected items = white ransom letters on black chunks, alternating 1.5 degree tilts.
- Boundary between halves is a black band plus a red line, both diagonal.
- Black character parts vanish on the black zigzag. A thin paper coloured outline (2.5 to 3px, outside) on the hair, hoodie and arms fixes it.
- Gaps vs ref: the chibi is a flat placeholder vs a 3D render, and the ref's ransom letters have more font variety.

## Pack study 28: AssetDesk comic style emote wheel (8/10)
Source: AssetDesk, "Roblox Anime UI Kit: comic style main menu, character select and emote wheel", https://www.youtube.com/watch?v=aW6CpiUEjtQ, frame 0:46 (the wheel is only fully open for about a second, 0:46 to 0:47). Build: builds/assetdesk-comic-emotewheel-v1.png.
- Wheel stack, back to front: paper gear edge (48 teeth, r 178/168), red gear (r 172/164), black disc r 163, thin red ring r 150, dim inner ring r 96, scattered red and white stars at r 125.
- Centre: red jagged burst (20 points) under a paper disc with a black stroke, a black EMOTE tag on top, ransom PICK A MOVE (keep it to about 15px so it fits inside a 58 radius disc), red PAGE 1 tag below.
- Four emote cards sit on the wheel at N, E, S, W, each tilted a few degrees the opposite way to its neighbour. Card = paper frame, dark photo area with a faint red slash, red ransom label bar, white number box hanging off the top-left corner.
- Paging uses red diamond buttons with white strokes either side of the wheel, with small Q and E key tags under them.
- Background: radial rays from the wheel centre plus a hard diagonal split, red left and near-black right, with bright red slabs and a thin paper line crossing the dark side. Rays need to be faint on the dark side (I put a 50 percent dark overlay above the rays but below the slabs).
- Ransom words over a busy background need every letter on its own tile (paper tile + black letter, first letter red tile + paper letter). Letters without tiles disappear.
- Gaps vs ref: placeholder figures instead of rendered emote poses, smaller chibi head than the ref.

## Study 29: RoXplode clean neon HUD button (8/10)
Source: RoXplode, "How to make Clean HUD Buttons on Figma | ROBLOX UI", https://www.youtube.com/watch?v=Pq5SDrDsAq8 (ref frame 0:08, steps sampled at 1:00, 2:30, 3:20, 4:10, 7:30, 10:00, 12:20)
Build: builds/roxplode-clean-hud-button-v1.png (Figma page Tutorial 13, frame "RoXplode clean HUD button v1")
- Layer order the video uses: background first, then an outer stroke rect (stroke Inside), then the dark panel, stripes, stars, corner brackets, dot pattern, icon, label.
- The rim is a flat light blue (#5EC6F2-ish) at about 4.5% of the button size. No dark gap between rim and panel; a thin dark inner line is enough.
- Stripes: two wide, slightly lighter diagonal bands (about 20% and 17% of width) slanted like "/", each with a thin darker line on its right edge. Built as clipped polygons instead of rotated rects so the slant is exact.
- Dots: halftone fields that fade from the top-left and bottom-right corners toward the middle (dot size scales with distance). Never a flat even grid.
- Corner brackets: only top-left and bottom-right, long arms (about 30% of size), tiny corner radius, round caps, pale blue (#BDE8FB).
- 4-point stars: flat colour, fat arms (quad curves with control at 26% of radius), slightly rotated, a big plus a small one in opposite corners.
- Variants: same frame, swap the hue set (rim, panel top/bottom, dot, bracket, star) for green, gray and gold. Icon is white-to-tint gradient with a coloured glow and a 1px dark drop. Label (Lilita One, white, dark outside stroke) straddles the bottom rim.
- Gotchas: figma.createVector() comes with a default black stroke, so set strokes=[] on every fill vector. Build gears by unioning a circle with rotated teeth rects (rotation via relativeTransform around the centre), then subtract the hole.
- Self-score: main button 8.5 vs ref (shape, rim, stars, brackets match; dots a bit dense, stripes slightly too visible). Set of four 8 (my own extension of the video's final Profile/Store/Settings row).

## Study 30: Brainrot game UI pack, store panel (8/10)
Source: spuqe, "Roblox Ultimate Brainrot Game UI Pack ( File + Download )", https://www.youtube.com/watch?v=Q0ZDMAIqsHg (frame 0:24; settings panel seen at 0:47)
Build: builds/brainrot-pack-store-v1.png (Figma page Tutorial 13, frame "Brainrot pack store v1")
- Style: bright simulator / brainrot look. Saturated gradient slabs (red, blue, yellow, green) with a 3px near-black border, a white shine strip across the top and a darker strip at the bottom. Square corners, no rounding.
- All text is Fredoka One, white, with a thick dark OUTSIDE stroke (about 10-12% of font size) plus a hard 2-3px drop. Price and percent labels use the same recipe, smaller.
- Window = yellow header bar (title + red X square) sitting above a separate translucent dark panel (#1C1D22 at ~82%) with a gray inner stroke and a dark outer spread. The gap between header and panel is part of the look.
- Offer cards: rainbow gradient STROKE (red, orange, yellow, green, blue, purple) on a dark see-through fill, with soft radial colour glows (purple top right, orange behind the hero item).
- Odds row: same item drawn 5 times growing in size left to right, each slightly tilted a different way, % under each. The hero item bleeds off the card's left edge.
- Price buttons: hex coin outline + number, centred as one group; multiplier tags ("10x", "3x") sit just above the button corner.
- Headline words get gradient fills: yellow-to-orange for NEW!/OP!, full rainbow for the featured item name.
- Placeholder art: my own isometric cardboard cube helper (front, top and side faces, tape strip, navy outline), no assets from the pack.
- Gaps: the ref's cubes have rounder edges and real lighting, my scene background is a flat placeholder, and the multiplier tags sit a bit low.

## Study 31: Brainrot game UI pack, settings window + side HUD (8/10)
Source: spuqe, "Roblox Ultimate Brainrot Game UI Pack ( File + Download )", https://www.youtube.com/watch?v=Q0ZDMAIqsHg (frame 0:47)
Build: builds/brainrot-pack-settings-hud-v1.png (Figma page Tutorial 13, frame "Brainrot pack settings + HUD v1")
- Same window recipe as study 30 but the header is dark gray instead of yellow, so the pack can colour-code windows (yellow = store, gray = settings) while keeping one shape language.
- Settings rows: near-black slabs with a 2px mid-gray stroke, icon + big label on the left, a fixed-width toggle on the right. ON = lime gradient, OFF = red gradient, both with the shine strip and dark border. Every toggle is the same width so the column lines up.
- Long labels ("Low Quality Mode") drop to a smaller size instead of making the row taller.
- Redeem row is double height: ticket icon, title, tiny gray hint line, dark input with a thin light border, Claim button in the toggle column.
- Side HUD: 2x3 grid of dark slate squares (gradient #3A4452 to #252C36, black border plus a thin lighter inner line), big colourful icon on top, white stroked label along the bottom. Red "!" badge with a white ring sits on the corner.
- Currency: lime-green gradient number with heavy dark stroke, chunky lime plus buttons, small white "Friend Boost" line under it.
- Gotcha: S1('#111') short hex breaks (NaN colour). Always pass 6-digit hex. A failed vector setup leaves an orphan node on the page, so append to the parent first, then set paths and paints.
- Gaps: the ref icons are bigger and overlap the labels more; my floor is a flat placeholder grid.

## Study 32: Stud pack season pass window (8/10)
- Source: Funzy, "Stud UI Pack - Animated & Fully Scripted Roblox Simulator UI", https://www.youtube.com/watch?v=pXALtlZkVEI, frame 1:15 (season pass). Also worth a pass: shop 0:17, index 0:46, stock shop 1:38.
- Build: builds/stud-pack-season-pass-v1.png (Figma "Stud pack season pass v1", Tutorial 13).
- Layout: yellow studded header with a ticket breaking out of the top left corner, column header row (Lvl, 1-4), two tier rows (FREE blue, PREMIUM yellow) with crate cells, a full width bottom bar for level, XP bar and two action buttons.
- Lessons:
  - Stud texture reads as stud only when every panel (header, cells, bar) carries it, with a 1px darker shade pass offset down.
  - Locked cells: small padlock tucked into the bottom right corner, not a dark overlay. Keeps the reward readable.
  - A soft blurred light blob behind each reward (white, 40% opacity, 18 blur) is what makes the ref crates pop. Without it they look pasted on.
  - Keep the window fully inside the frame with a margin; letting the left column bleed off the edge cut the tier tickets in half.
- Still weak: crates are flat isometric boxes, the ref uses rounded glossy blocks; header lacks the ref's darker diagonal band.

## Vault icon library (from now on, no more hand drawn icons)
- Source: danieladuleye/roblox-assets-vault, "UI and Icons/Downloaded Free Kits/dev-supply-facet-icons.zip" (dev-supply free facet icon kit, 24 SVGs on a 256 canvas, navy #0e0c36 outline). Read only, the vault is never modified.
- Figma: locked frame "Vault icons (dev-supply facet, roblox-assets-vault)" on Tutorial 13. Each icon is a component named vault/<name>; builds use instances.
- In the library now: coin, diamond, star, clock, sword, target, hammer, book-clover, cursor, arrows-ring, luck (green), luck-gold and luck-diamond (recolored from the green luck with the kit's own gold and blue ramps), egg-clover, chest-diamonds.
- How they got in: SVG polygons rebuilt as Figma vectors, one vector per facet. Each facet gets a 1.2px stroke in its own fill colour so no hairline seams show between facets.
- Recolor trick: the kit uses fixed 8-step ramps (green 0f4c2b..e4ffc0, gold 7f2713..fffbe0, blue 0f2e76..e6f8ff). Swapping ramp for ramp gives clean colour variants of any icon.
- Placement: icon at about 75% of the tile, breaking 4px out of the top edge, label still on the bottom. Reads far more premium than flat hand drawn glyphs.

## Rework: Brainrot pack settings + HUD v2 (vault icons)
- Build: builds/brainrot-pack-settings-hud-v2-vault-icons.png. Store = vault coin, Index = book-clover, Rebirth = arrows-ring, Rewards = chest-diamonds.
- Invite and Trade still use my hand drawn glyphs and now look obviously weaker next to the kit icons; the kit has no person or swap icon. Next: find a free person/trade icon in the vault or kit before redrawing.

## Rework: RoXplode clean HUD buttons v2 (vault icons)
- Build: builds/roxplode-clean-hud-button-v2-vault-icons.png. STORE = vault coin, QUESTS = vault target, both at about 62% of the button so they sit between the brackets and above the label.
- Profile and Settings keep flat white glyphs: the kit has no person or gear. Mixing one colourful 3D icon per coloured button with flat glyphs on the neutral ones still reads as a set, because the button colour carries the theme.

## Study 33: Stud pack shop + HUD (8.5/10)
- Source: Funzy, "Stud UI Pack - Animated & Fully Scripted Roblox Simulator UI", https://www.youtube.com/watch?v=pXALtlZkVEI, frame 0:17.
- Build: builds/stud-pack-shop-hud-v1.png (Figma "Stud pack shop + HUD v1", Tutorial 13).
- Vault assets used: dev-supply facet icons from danieladuleye/roblox-assets-vault (luck clover for the X2 card, 2X luck card and the watermark pattern; arrows-ring for Rebirth; book-clover for Index).
- One stud button recipe now drives every element (tabs, header, cards, HUD tiles, price and OWNED buttons): 3px near black outline, a lighter rim, a 3 stop face gradient (light, base, dark), stud texture at 13%, two diagonal white sheen bands (22% and 10%), a 22% dark band along the bottom. Colour sets: red, blue, green, yellow, purple.
- Card backgrounds: the same icon repeated big at 12 to 16% opacity is the watermark. Reusing the card's own hero icon keeps it on theme for free.
- Selected tab is taller and wider than its neighbours (68 vs 57) instead of a different colour treatment.
- Still weak: Pass ticket is pale on the yellow tile, cash stack is simpler than the ref art, tab labels could be a touch bigger.
