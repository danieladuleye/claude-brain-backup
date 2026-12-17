# Kek: "The Greatest Stud UI Tutorial on Roblox (w/ Figma)"

- Video: https://www.youtube.com/watch?v=gnIKtS3nUqo (Kek channel, uploaded 2026-06-12, 61:51, about 84k views). Built in **Figma** (not Photopea) by "Hammody", narrated, with burned-in captions.
- Local copy: `C:\Users\Eriol\Downloads\stud_study_gnIKtS3nUqo\` (mp4 1080p, audio.wav, frames at 1 fps, sheets).
- Transcript: `transcript.txt` (faster-whisper small.en; YouTube captions returned 429). Contact sheets: `sheets\min_00..61.jpg`. Full-res frames: `frames\t_<sec>.png`.
- Final result frame: `frames\final_outro_3689s.png` (outro at t=3689.25 s, no caption, rotated 0.32° in the video; straightened in `final_deskew_full.png`).

Figma values below come from the properties panel as seen in the frames (seconds in brackets). "(est.)" means measured off the ref or inferred, not read from the panel.

## Global rules
- Font everywhere: **Montserrat ExtraBold**, white fill, **black stroke on the OUTSIDE**, plus a hard **drop shadow X0 / Y = stroke weight / blur 0 / spread 0 / #000000 at 100%** (it starts at 25% [820] and is raised to 100% at 13:41).
- Every box is the same **3-layer stud box** inside a `MainShape` group (bottom to top):
  1. `Vector`: Ctrl+D of plate and strip, flattened (Ctrl+E), fill deleted, **stroke 5 px OUTSIDE, #000000**. This is the black outline that wraps plate and strip together.
  2. `Rectangle 11`: the **3D strip**. Solid, darker shade of the hue, offset down a few px below the plate. 7 px tall at slide scale on the left buttons [60:45-60:56].
  3. `Rectangle 12`: the **plate**. **Linear gradient top to bottom** (lighter at top) with an **INSIDE stroke 3-5 px** in a brighter tint of the hue (exit button: #FF8080, weight 3 then 4 [700, 11:46]).
- Then a `GroupMask` (alpha mask = `Rectangle 14/8`, a copy of the plate) that holds the shine bands, halftones and sunburst. Then `StudTexture` (image fill, Tile) and the text/icon above.
- The main frame is **locked** once placed, so you can marquee-select over it.

## Timeline

| Time | Step |
|---|---|
| 00:56 | Frame > Presentation > **1920x1080** ("Slide 16:9 - 1"). |
| 01:25-02:30 | Background: a Roblox game screenshot from the UI Resources site, pasted and scaled to fill, **locked**, **Layer blur** raised until soft (value not read). Ignore it for our build (the outro uses a grey backdrop). |
| 02:33-03:45 | **Main frame** (`Rectangle 1`, later "BaseBackground"): rectangle, centred horizontally, **fill #000000 with transparency** (looks about 50%), **stroke 5**, later set to **OUTSIDE** (05:35). Final padding to its contents: **30 px** on every side (31:37-33:01). |
| 03:50-06:40 | **Header**: rect matching the main-frame width, **linear gradient top to bottom** (green at first). Ctrl+D, bottom copy moved down and made **solid darker** (3D strip). Ctrl+D both, Ctrl+E flatten, delete fill, **stroke 5 OUTSIDE** = outline `Vector`, dragged to the bottom of the group. Ctrl+G, named `Header`. |
| 07:30-09:25 | **Exit button**: Ctrl+D the Header group, moved right with Shift+arrows, shrunk to **107 x 105** (header plate at that time **763 x 105**, X 523 Y 125 [600, 700]). Plate gradient recoloured red, strip darker red. The 3D strip is reduced ("too much"), keep it thin. |
| 09:29-11:04 | **Stud texture**: pasted from UI Resources ("stud"), fill mode **Fill -> Tile**, scale **12.19%** [610] (the panel shows 50% first [600]). The local match is `stud.png` (894 px, 4x4 studs, period 222 px, so 12.19% gives a **27 px stud** at slide scale). One image rect per plate, called `StudTexture`. **Blend: Overlay** (11:04) on the exit button. The header was later set back to **Normal** (12:16). |
| 11:15-12:10 | **Inner strokes**: exit plate **INSIDE stroke 4, bright red/pink (#FF8080)**, header plate **INSIDE stroke 4, brighter tint**. |
| 12:27-14:21 | **Title "SHOP"** (later "SHOP!"): **Montserrat ExtraBold 64**, #FFFFFF, **stroke #000000 OUTSIDE 5** then 4, **drop shadow X0 Y4 blur 0 spread 0, 100%** [820]. Ctrl+D for the exit "X". |
| 14:27-14:57 | *Footage gap*: the **HeroFrame** (BUNDLE box) was built off camera. Layers [1245]: `gem 1`, 2x `Short Description`, `Button`(`Price`(`RobuxIcon`, `999`), StudTexture, GroupMask, MainShape), `BUNDLE`, `StudTexture`, `GroupMask`(`Robux Flat White 256 2`/`gem 3`, `Rectangle 10`, `Rectangle 9`, `image 3`, `image 2`, **mask `Rectangle 8`**, Mask = **Alpha** [1580]), `MainShape`. |
| 14:57-18:20 | **Robux icon**: bitmap > plugin **"Vectorize bitmap"** (Photopea) > Ctrl+S inserts a vector (**34 x 38**). Fill #FFFFFF, opacity 100, **stroke 3 OUTSIDE #000000**, **drop shadow Y3 blur 0 100%** [1050]. Kek says a pre-stroked PNG gives better results, so **use a pre-outlined Robux PNG** (see ASSETS.md). Price text "999" sits beside it (group `Price`). |
| 18:50-19:45 | **Short Description** x2: white, size **24** (est., cursor between 20 and 32 [1165]), **stroke 2** (19:29), a bullet dot before each. |
| 20:03-21:55 | **Gem**: gem PNG on the right of the hero (`gem 1`, 256 x 256 at X831 Y279 [1245]). `gem 3` is a **bigger duplicate behind it at low opacity**: that is the gold "glow" outline around the gem in the ref. It sits inside GroupMask, so it is clipped by the plate. A rotated faint copy was tried too. The stud texture is also placed in the mask. |
| 22:00-33:10 | **Currency products** x3: duplicate the hero, resize the plate and mask rect together with Alt-drag, title **"+50 Cash" size 36 centred**, no descriptions, the price button scaled down with the **Scale tool (K)**. Plate recoloured **blue**, inner stroke blue, strip darker blue. Grouped as `DevProducts`, gap **24 px** between cards (30:26), **30 px** padding inside the main frame. |
| 26:32 | `image 2` / `image 3` = **corner halftone** textures: **551.26 x 501.54**, rotations **-49.77°** and **130.23°**, **Soft light**, 100% [1592, 1600]. Local file: `kek_circle_halftone_4.png` (499x454, same 1.099 ratio). One in the bottom-left corner, one in the top-right, then both made smaller on the cards (26:37). |
| 33:18-33:56 | Groups: `BaseBackground`, `Top` (Header + ExitButton), `HeroFrame`, `DevProducts`, all in `ShopFrame`. |
| 34:04-39:11 | **Top buttons** (Sell / Base / Shop): copy the hero `Button`, drop the Robux icon, text **size 45** (37:02). The colour is copied from the cards (click an empty spot in the fill row, Ctrl+C, then Ctrl+V on the target). Base = green, Shop = blue, Sell = red ("bottom red too strong", toned down). Group `TopButtons`. Base group about 265 x 70 at X827 Y21 [2075]. |
| 39:15-51:20 | **Left buttons** (Robux Shop, Rebirth, Index, Settings): copy the Base button, plate **70 x 70**, then scaled up with the Scale tool and re-fixed: outline **5**, text **stroke 3, shadow Y3**, plate **inner stroke 5** (45:56). **Shine bands** (`Rectangle 15/16`): white **#FFFFFF**, **Soft light**, rotation **-34.7°**, width **47.8**, spacing -97, fill opacity lowered from 100 to **about 68%** [2622-2630] ("too bright, bring it down"). Icon PNG on top, under the label. **Sunburst** `image 4` in the GroupMask, **193 x 194**, **Overlay** [2690-2698] (it is not on the Slow-mode button). Colours: Robux Shop blue, Rebirth pink/purple, Index green, Settings grey-white (white stroke). Labels: **Montserrat ExtraBold 25** centred, nudged down to sit on the bottom edge (59:19-60:09). |
| 51:25-56:30 | **Currency** "$9,999,999": **Montserrat ExtraBold 64**, fill **#00FF09**, **stroke 4 OUTSIDE (Kek says 3 is his goal), join ROUND**, **drop shadow blur 0, 100%** [3150; X12 Y999]. **Plus button**: shift-drag square, solid green, Ctrl+D darker strip below, plate **INSIDE stroke 3** brighter green, outline vector **stroke 3 OUTSIDE**. "+" text white, **stroke 2, shadow Y2 blur 0 100%**, round join. Group `PlusButton`. |
| 56:30-58:30 | **Slow mode button**: copy of the Index button, icon and sunburst removed, made wide and **3 studs tall**, stud texture enlarged, colour brightened green, text "Slow mode: ON". |
| 58:37-61:10 | Group `LeftSideButtons`, centred vertically. Label sizes set to 25 and centred. The Slow-mode 3D strip is matched to the others (**7 px**). |

## Hand-made parts
- No hand-painted bitmaps. Everything is rects, flattened outline vectors, text, and placed PNGs. The only "drawn" elements are the **diagonal shine bands** (rotated rects, so straight-edged parallelograms clipped by the alpha mask).
