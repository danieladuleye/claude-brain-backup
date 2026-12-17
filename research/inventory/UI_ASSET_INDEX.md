# UI asset index (2026-12-16)

Check here BEFORE drawing any icon, texture or button. Everything below exists on disk. Sizes are measured (PIL). Sources were read-only; nothing was moved.
Roots: `D:\Assets` (big library), `C:\Users\Eriol\Documents\Assets` (vault + working copy of the asset library), `C:\Users\Eriol\figma-mcp\assets` (textures already used by the Figma recipes).

Note: the same BuiltByBit icon packs exist in three places (D: BuiltByBit, Documents `Models and UGC\Images`, Documents `UI Assets`). Use the D: copy; it keeps the per-icon folders.

## 1. Pet icons

| Asset | Path | Format / size | Use it for |
|---|---|---|---|
| Traced pet vectors (bunny, cat, dog) - Antigravity 1:1 traces of the Free Icon Pack pets | `C:\Users\Eriol\figma-mcp\assets\pet_vectors_traced\bunny.svg`, `cat.svg`, `dog.svg` (+ `pets.js` with the functions) | SVG 256x256, outline `#040435` | Editable pet icons in Figma / Roblox; import with figma `import_svg` |
| Source functions for the traces | `C:\Users\Eriol\claude-brain-backup\figma_vectors_1to1\build_ugc_batch5_8icons.js` (`svgBunny`, `svgCat`, `svgDog`) | JS producing SVG | Regenerate or recolour the pet vectors |
| Free Icon Pack 3.0.1 Animal (originals) | `D:\Assets\04 Asset Library\BuiltByBit\Roblox UI\Free Icon Pack\Free Icon Pack 3.0.1 (Basic)\Animal\{Bunny,Cat,Dog}\{256px,64px}` | PNG 256 and 64; variants 1st/2nd, Outline, Golden | Ready raster pet icons; the reference the traces were matched to |
| Zxgly animal icons | `C:\Users\Eriol\Documents\Assets\04 Asset Library\UI and Icons\Icons\Zxgly Icons` (dup in `Buttons\Zxgly Icons`) | 48 PNG 256x256 (Bunny, Cat, Cow, Dog...) outline set | Alternate cartoony pet/animal icons |
| Paw icon | `...Free Icon Pack 3.0.1 (Basic)\Main\Paw\256px` | PNG 256 | Pets tab / pet button |
| Intelfy pack pet vectors (pulled) | `C:\Users\Eriol\figma-mcp\assets\uipacks\pet_vectors\` (10 svg: puppy, bear, pets, dog...) and `uipacks\inventory-pets_66654135`, `active-pets_*`, `sell-pets_10563114921` | SVG + layout/tokens json | Pet-screen vectors already extracted from public-packs.zip |
| Fluent dog face | `C:\Users\Eriol\figma-mcp\assets\fluent-dog-face.svg` | SVG | Flat emoji-style dog only |
| Dog outline | `C:\Users\Eriol\figma-mcp\assets\icons_pets\dog_outline_256.png` | PNG 256 | Quick placeholder |
| Pet eggs with pets | Eggs Icon Pack `Cat Egg`, `Dog Egg` (see section 3) | PNG 256/64 | Egg shop tiles |
| Pet 3D models | `D:\Assets\04 Asset Library\Models\Downloaded\StudAnimalPack_100.rbxm`, `dev-supply-free-pets.zip` | rbxm / zip | 3D pets (study only unless licence checked) |

## 2. Currency

| Asset | Path | Format / size | Use it for |
|---|---|---|---|
| Free Icon Pack Currency | `D:\Assets\04 Asset Library\BuiltByBit\Roblox UI\Free Icon Pack\Free Icon Pack 3.0.1 (Basic)\Currency\` Cash, Coin, Crystal, Diamond, Ingot (bronze/silver/gold), Premium, Robux, Ticket | PNG 256/64, colour variants blue/green/purple/red | Cartoony currency pills, shop prices |
| Currency Icons 512 | `C:\Users\Eriol\Documents\Assets\04 Asset Library\UI and Icons\Buttons\Currency_Icons_512_PNG` | 140 PNG 512x512 (BigPile, BlueBag_Money...) | Shop bundles, cash piles, bags |
| Codex Generic Shop icons | `...UI and Icons\Codex Generic Shop\icons` (Bundle, Coins, Currency...) | PNG up to 2135x737 | Shop hero art (our own generated) |
| ui-resources shop icons | `...UI and Icons\ui-resources\icons` (CashBox, CashCase, ChestGold, Sack, Premium, Shop...) | PNG 420x420 | Simulator shop/currency tiles |
| coinpacks reference | `...UI and Icons\ui-resources\coinpacks.png` | 1080x1080 | Reference for coin pack layout |
| Robux | `...ui-resources\RobuxIcon.svg`; `...Icons\Currency\Robux_White.png`, `Robux_Green.png` | SVG / PNG 256 | Robux price tags |
| Diamonds Icon Pack | `D:\Assets\04 Asset Library\BuiltByBit\Graphics Ui\Diamonds Icon Pack.zip` | zip (not extracted) | Gem currency variants |
| Intelfy vectors | public-packs.zip: coin (54), cash (44), gem (23), diamond (13), robux (8), token (16) svgs | SVG | Vector currency in a specific game's style (section 9) |
| Verified Roblox image ids | studs `3014551673`, robux white `11560341132`, robux gold `11560341824`, coin `98180974328051` (from vault `UI Craft Laws`) | asset ids | Drop straight into ImageLabel.Image |

## 3. Eggs

| Asset | Path | Format / size | Use it for |
|---|---|---|---|
| Eggs Icon Pack v2 | `D:\Assets\04 Asset Library\BuiltByBit\Roblox UI\Eggs Icon Pack\Eggs Icon Pack v2 (Basic)\` 23 eggs: Angel, AngelDemon, Basic, Black Hole, Cat, Coconut, Cracked, Demon, Dog, Dominus, Dragon, Glitched, Ice, Kraken, Legendary, Mine, Mythical, Party, Rainbow, Royal, Sandcastle, Secret, Spotted, Yeti | PNG 256/64, Outline and Golden variants | Egg shop, hatch UI, index |
| Free Icon Pack Egg / Cracked Egg | `...Free Icon Pack 3.0.1 (Basic)\Item\Egg`, `Item\Cracked Egg` | PNG 256/64 | Generic egg buttons |
| Traced egg vectors | `figma_vectors_1to1\build_ugc_batch6_8icons.js` (`svgAngelEgg`, `svgBasicEgg`, `svgDemonEgg`, `svgDragonEgg`), `build_custom_12_*.js` (`svgPetEgg`) | JS -> SVG | Editable egg vectors |
| Events Icon Pack v3 | `C:\Users\Eriol\Documents\Assets\02 Roblox Studio\Templates and Imports\Templates\Events Icon Pack v3 (Basic).zip` | zip | Seasonal/event icons |
| Egg kits | `...Templates and Imports\Steal An Egg Kit.rbxm`, `Vynx's_OpenSource_Eggpack.rbxm`; `D:\...\BuiltByBit\Models\Voxel Stud Egg Pack.rbxl`; `UIverse Steal Egg UI Kit (Free).rbxm` | rbxm/rbxl | 3D eggs and egg UI |

## 4. Buttons, frames, general icons

| Asset | Path | Format / size | Use it for |
|---|---|---|---|
| Button Pack - Green Blue Orange (sliced) | `C:\Users\Eriol\Documents\Assets\04 Asset Library\UI and Icons\Button Pack - Green Blue Orange\blank` and `\labelled` (+ `slicecenters.json`, `Buttons.psd`) | 504 PNG each, ~620x173, stud and NoStud variants | Painted 9-slice buttons (the "real answer" per Cartoony UI Recipe); SliceCenter values in slicecenters.json |
| UI Button Pack | `...UI and Icons\Buttons\UI Button Pack` | 48 PNG 6631x1925 (Normal_Blue/Cyan/Green/Pink...) | High-res glossy buttons, downscale before upload |
| Buttons.psd (master) | `D:\Assets\04 Asset Library\UI and Icons\Buttons.psd` | PSD 133 MB | Source for the button pack |
| Basic GUI Bundle | `...UI and Icons\Basic_GUI_Bundle\ButtonsIcons`, `Icons`, `Sliders` | SVG + PNG | Flat/simplistic buttons, sliders, scrollbars |
| Kenney UI vectors | `...UI and Icons\UI Assets\Vector` | 434 SVG (button_rectangle_depth_gloss etc.) | Simple depth buttons, CC0 |
| Free Icon Pack 3.0.1 (all 11 categories) | `D:\Assets\04 Asset Library\BuiltByBit\Roblox UI\Free Icon Pack\Free Icon Pack 3.0.1 (Basic)\` Animal, Currency, Exclusive (VIP, Aura, Trail, Teleport), Food, Item (40: axe, backpack, chest, crown, gift, key, lock, magnet, potion, sword, trophy...), Main (codes, rebirth, settings, shop, star, trade, upgrade, sound/music on-off...), Nature, Player, Social, UI (close, check, plus, minus, info, warning, X) | 2044 PNG 256/64, Outline/Golden variants | First stop for any cartoony simulator icon |
| Gamepass icons (@classicdivines) | `...UI and Icons\@classicdivines Icons\Gamepass Icons` | 99 PNG 1016x1016 | Gamepass tiles; `IconPackV2.psd` holds 3/4 view icons |
| classicdivines bonus vectors | `...@classicdivines Icons\BONUS - Vector Icons` | 41 PNG 256 + PSD | Basket etc, black/outline variants |
| Icons Stroke 25 / 50 | `...UI and Icons\Icons Stroke 25`, `Icons Stroke 50` | 44 / 32 PNG ~900px (achievement, boost potion, coin chest...) | Outlined cartoony icons, two stroke weights |
| Icons (misc) | `...UI and Icons\Icons` (356 PNG) + `General`, `Ui`, `Social Media`, `Random`, `PNG` (868 tiny 24-32px Kenney arrows) | PNG | General UI glyphs |
| Rank badges | `...UI and Icons\v1\{Diamond,Hexagon,Shield}`, `v2\{Outline,No Outline}` | SVG+PNG 256 (242 each, amethyst...unranked) | Ranks, tiers, leaderboards |
| Emoji faces | `...UI and Icons\SVG\{Outline,No Outline}`, `256px`, `64px` | 112 SVG + PNG | Emotes, reactions |
| Input prompts | `...UI and Icons\Buttons\{Xbox Series, PlayStation Series, Nintendo Switch, Keyboard & Mouse, Touch, Steam Deck...}`, `Keyboard Keys\*`, `Mouse Controls\*` (also `Downloaded Packs\Input Icons Pack`) | SVG + PNG 64, sprite sheets + xml | Console/PC/mobile key prompts |
| Stud Kit Icons (ours) | `...UI and Icons\Stud Kit Icons\png` (Book, Check, Clock, Egg...) + `make_icons.py`, `upload_manifest.json` | PNG 512 | Stud-style icon set, already uploaded ids in manifest |
| UI-Icon-Pack (dev-supply style) | `D:\Assets\04 Asset Library\UI and Icons\Downloaded Free Kits\UI-Icon-Pack\UI Icon Pack` (open `Browse the icons.html`) | 2129 PNG + 971 SVG, 150x150 (CashBundle_1_Sim...) | Big searchable icon set with SVG sources |
| dev-supply facet icons / free buttons | `D:\...\Downloaded Free Kits\dev-supply-facet-icons.zip`, `dev-supply-free-buttons.zip` | zip | Faceted gem-style icons, button sheets |
| roblox-ui kit icons | `D:\...\Roblox UI References\roblox ui references\roblox-ui\icons` (bolt, cash, clover, coin, crown, dumbbell, gem, heart, rebirth, shield) | PNG | Icons used by our UIKit Luau |
| Figma exports | `...UI and Icons\Figma` | 18 PNG | Old Figma frames |
| Icon zips not yet extracted | `C:\Users\Eriol\Documents\Assets\02 Roblox Studio\Templates and Imports\Templates\` CartoonUI_IconPack_Vol1, Free Icon Pack v3.1, 20FreeHalloween_Icons, 10Free_GiftIcons, RAPTOR STRIKE Badge Icons, soybeanpixelz_foodicons_demo, vector_runic_icon_pack, core-icon-pack (bare `/` entry - extract with Python), KekUIEssentials.rar | zip/rar | Check before making seasonal/food/badge icons |
| Graphics Ui zips | `D:\Assets\04 Asset Library\BuiltByBit\Graphics Ui\` Icons.zip, Icons 0.1V.zip, Logos.zip, gamepassIcons.zip, Zxgly Icons.rar, Timer Overlays v1.0.zip, Simple_Simulator_UI_Pack.zip, WelcomeUI.zip | zip/rar | More icon sets, not yet extracted |

## 5. Textures: halftone, stud, weld, universal, sparkle, glimmer, VFX

All Kek textures: `C:\Users\Eriol\figma-mcp\assets\KekUIEssentials\` (from `KekUIEssentials.rar`). White on transparent unless noted.

| Asset | File(s) | Size | Use it for |
|---|---|---|---|
| Circle halftones | `kek_circle_halftone_1..12.png` | 207x209 to 1429x691 | Corner dots on cards/buttons; `_9` (1429x691) is a wide fade |
| Square halftones | `kek_square_halftone_1..5.png` | 394 to 1920x1000 | Header strips, background fills |
| Zoomed halftone | `kek_zoomed_halftone_1.png` | 311x313 | Big-dot accent |
| Original halftone set (what halftones.py expects) | `D:\Assets\05 Guides and Research\Downloaded Studies\ui-resources\halftones\` amz_White_Corner_Piece_Halftone (324), angelz_halftonefromcenter (1105x685), luniffy_Lunify_Halftone1 (394), niki_Niki_Dots (1429x691), quelly_quelly1-3, sinister_halftone (365x147 fade strip) | PNG RGBA | Corner piece = bottom-left of buttons; sinister = fade strip along header bottom. NOTE: `figma-mcp\recipes\halftones.py` still looks in `~\Downloads\ui-resources\halftones`, which no longer exists - point it here |
| Stud | `kek_stud.png` (2048x1024 RGB), `C:\Users\Eriol\Documents\Assets\04 Asset Library\UI and Icons\ui-resources\stud.png` (894), `studtexture.png` (500), `studstandalone.png` (420), `studs_140x84 / 236x240 / 640x84 / 752x196.png` (pre-sized strips at 2x), `stud_map_blurred.jpg`, `952d...universal_stud.webp` (230) ; `D:\...\roblox-ui\textures\stud_tile.png` | PNG | Stud UI style backgrounds; Roblox id 3014551673 tiles at TileSize 26 |
| Weld | `kek_weld.png` (1920x1080 LA); `...UI and Icons\Codex Generic Shop\textures\Weld_Texture.png` (230) | PNG | Metal/weld panel texture overlay |
| Universal | `kek_universal.png` (2048x1024 RGB), `...ui-resources\2f98...KekUniversal.webp` (1516x758) | PNG/WebP | Kek's general surface texture for panels |
| Sparkles | `kek_sparkle_1..11.png` (450 to 3000x3000), `kek_spark_1..12.png` (512) | PNG | 4-point sparkles, glints on icons |
| Light / rays / sunburst | `kek_light_1..3`, `kek_rays.webp`, `...ui-resources\OskySunburst.png` (1280x720), `sunburst1.png`; `...UI and Icons\Stars\Rays (1).webp` | PNG | Reward reveal backgrounds (Daniel rejected sunburst behind spin wheel) |
| Spirals | `quelly_spiral_1..7.png` (~2000px), `...ui-resources\quelly6.png` | PNG | Background swirls, hypnotic spin |
| Stars / glow | `...UI and Icons\Stars\` (whiteglowingstar 450, star/star1/star2, starlight 1080, LongBlackStar, Hologram, lines) | PNG | Star bursts, rarity glow |
| Other Kek FX | `kek_chain_*`, `kek_circle_*`, `kek_circle_magic_*`, `kek_design_*`, `kek_dirt_*`, `kek_flame_*`, `kek_galaxy_*`, `kek_gunshot_*`, `kek_scorch_*`, `kek_slash_*`, `kek_smoke_*`, `kek_speedlines_1/2` | mostly 512 palette PNG | Particle and UI decoration (anime UI slash shines, speed lines) |
| Pack-opening VFX (ours) | `C:\Users\Eriol\Documents\Assets\04 Asset Library\VFX\Pack Opening\` Impact, Ring, Shard, SoftGlow, Sparkle, Star, `_sheet` | PNG 512 | Card/egg opening particles |
| Kenney particle pack | `D:\Assets\04 Asset Library\VFX\CC0_Kenney_Particle_Pack\src\kenney-particle-pack-master` | 96 PNG 512, CC0 | Circles, smoke, sparks, flares |
| zvfx files | `D:\Assets\04 Asset Library\VFX\Shard.zvfx`, `smoke.zvfx`, `ground(4).zvfx`, `WorldVFX_Weather_Mutations_v1.zip` | zvfx | VFX plugin presets |
| Glimmer / sheen as vectors | public-packs.zip `hud-gloss.svg` (196 copies): two white parallelograms `M46 4H75L36 96H7Z M84 4H94L56 96H46Z` in a 100x100 box; refined variant adds diamond dots. `sell-pets\art\sparkle.svg`: same two-beam shape with a vertical gradient `#aac2b6 -> #fbfeff -> #fbfeff -> #bfd6ba`. Also `sheen.svg`, `glint.svg`, `shine.svg` | SVG | THE reference for button glimmer: two diagonal bands, wide + thin, clipped to the button, white at low opacity. Verified ids: white glow `78430853002316`, diagonal lines `12301266974`, sparkle `93438777054599` |

## 6. Fonts

No game fonts are stored as files. Kenney input-prompt fonts only: `C:\Users\Eriol\Documents\Assets\04 Asset Library\Downloaded Packs\Input Icons Pack\*\Fonts\kenney_input_*.ttf/.otf`.
Fonts in use (Figma bundles Google Fonts; Roblox ships some natively): Fredoka One (ruled out by Daniel), Luckiest Guy, Montserrat Black/ExtraBold (anime UI), Bangers (Roblox-native); Titan One, Baloo 2 (not native). Comparison script: `C:\Users\Eriol\figma-mcp\recipes\font_options.py`.

## 7. Full UI kits (rbxm / rbxl)

| Kit | Path | Use it for |
|---|---|---|
| FREE Cartoony UI Pack v6 | `D:\Assets\04 Asset Library\BuiltByBit\Roblox UI\FREE Cartoony UI Pack.rbxm` | Cartoony simulator menus |
| Roblox Simulator GUI Pack | `...BuiltByBit\Roblox UI\Roblox Simulator GUI Pack.rbxm` | Rebirth, rewards, index screens |
| Essential UI Pack - Swarve | `...BuiltByBit\Roblox UI\Essential UI Pack - Swarve Studios.rbxl` | Clean customizable frames |
| Stud UI Pack | `D:\Assets\04 Asset Library\UI and Icons\Downloaded Free Kits\Stud UI Pack (2026-11-26).rbxm`; `...Roblox UI References\roblox ui references\community-kits\stud-ui-pack.rbxm`; `BuiltByBit\Graphics Ui\StudPacks.rbxm` | Stud style reference |
| UIverse kits | `D:\...\Downloaded Free Kits\` UIverse Admin V1, Christmas UI Kit, Limited Store, Main Menu, Nametag Kit, Ready to Use HUD Kit, Steal Egg UI Kit, Top Donators, Skill Tree | Modern clean UI set |
| Small free kits | `...Downloaded Free Kits\` Shop Index UI, Square Shine Button (study its shine), The HUD Kit, Roll Animation & Reward Reveal Kit | Shine button, reveal animation |
| Graphics Ui folder (49 rbxm, 8 rbxl) | `D:\Assets\04 Asset Library\BuiltByBit\Graphics Ui\` e.g. CartoonySettingGui, Cartoonish_Health_UI, Ui Pack Version 6 By Zxgly, FPS UI v2.1, ItemShopUI, rebirthgui, Your{Rewards,Trade,Upgrades,UiPack}!, ultrauipack.rbxl, CheckUIPack.rbxl, Spooky_UI.rbxl, Reward Screen, Goals Slider, Meet The Team UI v4, loading screens, update logs | Per-screen starting points; catalog in `BuiltByBit\download_catalog.md` |
| Our UIKit | `D:\...\Roblox UI References\roblox ui references\roblox-ui\kit\*.luau` (Containers, Controls, Decor, Feedback, Icons, Motion, Readouts, Screens, Themes\StudSimulator) | Code-built stud simulator UI |
| Older | `C:\Users\Eriol\Documents\Assets\02 Roblox Studio\Models and Scripts\FreeUi.rbxm`, `ui.rbxm`, `UINEWCHANGE.rbxm`; `Templates\UIPACK01.rbxl` | Legacy |
| Plugins | `...Models and Scripts\plugin_backups\UIBuddy_4.1.1.rbxmx`, `Juice_ORIGINAL.rbxmx`, `UIKIT.lua` | UI Buddy plugin backups |
Safety: 63 archives contain Lua/rbxm; review scripts before putting any kit in a game (ASSET_MAP safety scan).

## 8. Reference screenshots by style

| Style | Path | Count |
|---|---|---|
| 25 style folders (anime, candy, cartoon 33, cyberpunk, dark-pro, fantasy, glass, horror, kawaii, medieval, pirate, pixel, retro-pixel, sci-fi, simulator 18, space, speed 25, sports 21, studs, survival, tower-defense, tycoon, western, winter, input-prompts) - nine AI mockups each (hud, shop, inventory, reward...) | `D:\Assets\06 Libraries\Roblox\roblox-ai\style-refs\` (same set in `D:\Assets\04 Asset Library\UI and Icons\Roblox UI References\roblox ui references\roblox-ui\references\style-refs`) | 296 |
| UI style families (08 stud-wood-metal, 09 modern-cartoon-simulator, 10 chunky-candy-buttons, 11 glossy-bubble, 13 pet-collector-grid, 57 pixel-art-retro, 58 8-bit, 59 16-bit jrpg, 74 kawaii, 90 anime-fighter-menu...) | `D:\Assets\06 Libraries\Roblox\roblox-ai\ui-styles\` | 154 |
| Shipped Roblox GUIs (best for benchmarking) | `...roblox-ai\ui-styles\130-real-game-guis` (42), `120-124 community-*` (shops, inventories, rewards, HUDs) | 82 |
| Stud UI captures from simulator games | `D:\Assets\06 Libraries\Roblox\roblox-ai\visual-refs\studs-ui\simulator-games` (322) + `original` (48) | 370 |
| Game refs by genre (anime-fighting, simulator, studs-obby, tower-defense, game-icons, game-thumbnails...) | `D:\Assets\06 Libraries\Roblox\roblox-ai\game-refs\` | 6605 |
| Previews by genre (29 x 13) | `...roblox-ui\references\previews\*-user-interface` | ~370 |
| Kek cartoony tutorial frames | `C:\Users\Eriol\figma-mcp\assets\ref_kek_cartoony\` (f_2380...f_2500, 854x480) | 6 |
| Kek anime UI tutorial + 3h Kekui import masterclass + 2 others (video, vtt, contact sheets) | `D:\Assets\05 Guides and Research\Roblox UI Study\{BeNTYzzQVcA,_6v86vc-9Xc,CljGkkmH-Z0,TsOM3BVnp8c}` | 4 videos |
| Stud/simulator Twitter refs | `C:\Users\Eriol\Documents\Assets\04 Asset Library\UI and Icons\ui-resources\*.jpg/webp` | 5 |
| Marketing refs | `C:\Users\Eriol\Documents\Assets\04 Asset Library\Marketing and References` (NewUIGrid.png etc.) | 6 |
| Our 1:1 vector boards | `C:\Users\Eriol\claude-brain-backup\figma_vectors_1to1\set9_roblox_ui_v2.png`, `set10_roblox_icons_v2.png` | 2 |

## 9. Intelfy public packs (roblox-ui-packs skill)

`C:\Users\Eriol\.claude\skills\roblox-ui-packs\assets\public-packs.zip` (4.7 MB): `catalog.json`, `games.json`, 920 nested pack zips for 99 games (Adopt Me, Bee Swarm, Blox Fruits, Pet sims, Anime games...). Each pack = `art/*.svg` + `layout.json` + `pack.json` + `tokens.json`. Read in memory with Python zipfile; do not extract into the skill.
- Categories: hud 297, menu 77, shop 64, results 60, dialogue 58, other 58, settings 53, customization 36, rewards 35, inventory 32, teams 22, quests 20, map 18, trading 16, codes 15, upgrades 15, pets 14, crafting 11, leaderboard 9, battlepass 5, gamepass 5.
- Every game has `gameplay-icons-buttons` in two styles: `-d-simple` (flat) and `-e-refined` (gradients, raised).
- 4465 svgs, 1517 unique names. Most common: gloss 196, shop 82, cross 58, coin 54, settings 48, cash 44, gift 41, star 35, gem 23, paw 17, pets 14, egg 9, robux 8, crown 8, chest 7.
- Pets: `10774764208/gameplay-icons-buttons:art/pets.svg`, `66654135/inventory-pets:art/09a-cat.svg`, `3508322461/players:art/dog.svg`, `10770526777/customize-puppy-patches:art/puppy.svg`, `10563114921/sell-pets` (paw, egg, studs, sparkle). No bunny.
- Eggs: `2936053166/egg-index:art/egg.svg`, `10563114921/fuse-machine:art/mystery-egg.svg`, `601130232/...:art/eggs.svg`.
- Texture-like svgs: `stud-pattern` (10772158628/settings), `studs` (16 hits), `texture`/`header-texture` (20), `pattern` (4), `dots` (7). No halftone svgs; use the PNGs in section 5.
- Glimmer: `hud-gloss.svg` (196), `sheen.svg` (5), `glint.svg` (6), `shine.svg` (3), `sparkle.svg` (4).

## 10. Traced vector scripts (Antigravity, figma_vectors_1to1)

All in `C:\Users\Eriol\claude-brain-backup\figma_vectors_1to1\`. They call the figma bridge at `127.0.0.1:3056/rpc`, page `149:6272`; OUT_DIR points at an old `.gemini\antigravity\scratch` path. Outline colour `#040435`.
| Script | SVG functions |
|---|---|
| build_ugc_batch2_8icons.js | BlueDiamond, Bomb, GoldenCoin, GoldenKey, Magnet, Padlock, RedGift, Rocket |
| build_ugc_batch3_8icons.js | Axe, Backpack, BlueBook, BlueCash, Box, BronzeIngot, DiamondTicket, GoldenRobux |
| build_ugc_batch4_8icons.js | AngelHeart, Balloon, BlueCrystal, Burger, Cookie, Pancake, Pizza, VipOrig |
| build_ugc_batch5_8icons.js | BluePotion, **Bunny, Cat, Dog**, ClawHammer, FireOrig, HeartOrig, StarOrig |
| build_ugc_batch6_8icons.js | AngelEgg, Avocado, BasicEgg, Blueberry, Carrot, DemonEgg, DragonEgg, Lemon |
| build_ugc_library_vectors_board.js | Chest, Crown, Shield, Sword, Trophy (with side-by-side comparison) |
| build_custom_12_roblox_vectors.js / build_custom_12_v2.js | Bomb, Clover, Fire, GiftBox, GoldStar, GoldenKey, Heart, Lightning, Magnet, Padlock, PetEgg, Rocket (+ VipBadge in v2) |
| build_custom_8more_roblox_vectors.js | Backpack, BattleAxe, CashStack, Hammer, Medal, RngDice, RubyPotion, ShopCart |
| build_figma_vectors_1to1.js / _v2_5icons.js | Rune Medallion, Strawberry, Star Potion, Genshin Bell, Quest Notepad (tutorial replications) |
| build_roblox_icons_set10.js | Quest Tome, Star Book, Poison Potion, Treasure Chest (YouTube tutorial replications) |
| build_roblox_ui_set9.js | Prize Spin Wheel, Stud Shop Modal, Sim HUD Rewards, Stud Sunburst Buttons |
Only the three pets have been exported to standalone SVG files (`figma-mcp\assets\pet_vectors_traced`). The others exist only as functions; export them the same way before reuse.

## 11. Figma recipes that use these assets

`C:\Users\Eriol\figma-mcp\recipes\`: cartoony.js, cartoony_kit.py, cartoony_inventory.py, halftones.py, vector_icons.py, import_svgs.py, gem_tutorial.py, spin_wheel.py, stud_shop.py, hex_tree.py, fit_text.py, font_options.py, export_png.py, spec2luau.py.
