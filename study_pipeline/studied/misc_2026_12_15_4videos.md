# Video studies, 2026-12-15 (the 4 links queued in the Antigravity handoff)

How they were read:
- Captions for the two long ones.
- Local faster-whisper (small.en) transcripts for the two short ones. YouTube returned 429 on their captions.

Transcripts are kept in `D:\Assets\05 Guides and Research\Video Studies\2026-12-15\`.

---

## 1. `iKz-6yIIjLc`, Jay (Meta Heights): "How We Turned a Small Roblox Game Into a 70K CCU Hit (In 7 Days)", 10:24
**What happened:** a dev ("Tally") shipped a 24-hour MVP monkey-vs-monster escape game. It reached 200 CCU. Jay's studio saw the stats, partnered with him, built the game out in 3 days and scaled it to 70k CCU (35k at the time of recording).

**The numbers that told them to commit**
- **Thumbnail CTR:** 25% at peak on ad creatives, settling at 14 to 19%. Jay's bands: 1–3% below average, 3–5% above average, over 5% good, over 10% exceptional.
- **Playthrough rate (PTR):** 22.6% at peak. Roblox's benchmark is about 1.85% at the 50th percentile and 4.6% at the 90th.
- **D1 retention:** 18 to 25%, sponsored traffic only.
- **D7 retention:** 7 to 14%.
- A simple loop with D1 above 20% is the sign that a game will scale.

**What they added to the MVP**
- A real shop.
- **Revive on death for about 9 Robux.** It became their top seller. A tiny price on a pain point turns players into payers.
- Emotes, which create toxicity and therefore clips, which suits social chaos games.
- Coins on the map.

**His advice**
- Scrape the front page and off-platform trends (TikTok, Instagram, Steam).
- Ship many dead-simple MVPs fast ("more darts").
- Judge them on CTR, PTR and D1.
- Don't be greedy: take help or partners when a game pops, or it dies.

## 2. `M_yHKTjg46U`, 1of1himself (Shad): "My Roblox Marketing Strategy That Actually Works", 12:04
He breaks down his 3.3M-view Instagram reel for a street-racing game. The game reached 1.4k CCU and his first $10k month.
- **First 3 seconds are everything.** A spoken hook ("when did Roblox racing games become this realistic?") plays over the audience's favourite cars (Mopar muscle). The colours are high contrast (blue and pink camo wrap). A weird mascot avatar in shot draws "where's that from" comments.
- **A confirmation sound effect** under the hook ("this game is certified").
- **Variety early:** flash the recognisable hero cars (Supra, M3, P1, Gallardo) inside 10 seconds. Name the categories (JDM, muscle, exotics) so every car fan sees their own car.
- **Live gameplay, not screenshots:** drifting, a car meet (community), a monster truck crushing cars (the over-the-top moment).
- **Name the one feature competitors lack.** For him it was panel-by-panel paint, 70 rims, offset and camber, custom lights and underglow.
- **End card:** name the game, keep the link in the bio, and use an engagement-bait stat (a "100M active" line highlighted in fire) to farm comments.
- Comparisons to bigger games in the comments mean the video reached the right audience.
- **Mine competitors' Discord suggestion channels** for features players already want. Start your own Discord early.
- Organic beats paid: ads only buy data, and organic players give real feedback. Use Roblox funnels and the new Journey tool to find where players churn.

## 3. `MX3BzMf1-ko`, Leif: "researching top 100 roblox games", 2:36:21 stream
**Context:** his game Dragon Fishing has great funnels but terrible D1.
- Tutorial completion is 75 to 85%, with a good playthrough rate.
- D1 is about 4%.

**His argument against chat**
- A 4% D1 needs a 3 to 5x improvement. That is "change the game", not "add daily rewards, a new thumbnail or admin commands".
- When a game is failing, everyone nitpicks small things. Real D1 problems are about the core fantasy and fun.
- He had already made about 40 thumbnails.

**Notes from playing the top 100**
- **Big animals and pets in pens** (and "big pet" games generally) were a common theme. Snipe-for-Animals-type games put every shot in a cut-scene.
- A good game took a proven concept and gave it a new twist.
- **Pathfinding guide arrows** in onboarding were his best find.
- A popup offering an item the moment you can afford it.
- **One game sat under 100 CCU for exactly 3 weeks (Nov 7–28), then got boosted.** Several games grew without any YouTube coverage.

**Recurring criticisms of AI-made games**
- **AI sound effects** sound obviously fake.
- **Desaturated, blown-out lighting.** A colour correction pass would "double the game".
- **UI in the top corners.** AI places it like a mobile game, but on Roblox the chat and leaderboard cover it.
- Proximity prompts on R instead of E.
- Upgrade trees crammed together or in one very long line.

**Lesson for us:** test D1 with real traffic before polishing. The core fantasy decides D1. Keep UI out of the top-left and top-right corners. Colour-grade with Roblox Lighting. Never ship AI sound effects as-is.

## 4. `xZWxEoa-Dwk`, Noggi: "EVERYTHING About Creating Beautiful 3D Anime (Blender + DaVinci Resolve)", 15:23:15
This is a 15-hour course. I read the NPR core chapters (principles, shading, shader lighting, normal editing, data transfer, line art and lighting) against the chapter list.
- **Principles**
  - The camera view is king. Break the 3D model if the frame looks better.
  - 3D is too perfect, so add imperfection (broken line art, warping).
  - If a pose works in one frame, it can work in many: deform, draw over, or swap meshes.
- **Hair: 3 types**
  - Planes: details only, they vanish edge-on.
  - Tubes: curves with a **trapezoid bevel profile** for stylised shading.
  - **Blanket:** one mass over the head that splits into strands at the bottom. Line art appears only where strands separate, and triangles merge the splits.
  - Give the strands thickness so they don't vanish side-on.
- **Cel shader**
  - Light/shadow split with Greater Than plus Mix.
  - For a texture, shadow = HSV value of about 0.6 with **saturation slightly up**.
  - **Color Burn** with Voronoi or noise on the light gradient, then Greater Than, gives halftone or crosshatch.
  - For rim and multi-light: give the lights pure R, G and B and separate the channels in the shader.
- **Normal editing ("the makeup of 3D")**
  - Edit split normals in edit mode with Alt+N.
  - **Copy Vector → Paste Vector of a forward normal onto the whole face** is the quickest clean anime face; it keeps only the jaw shadow.
  - R N X/Y/Z rotates normals.
  - Smooth Vectors.
  - Use a Data Transfer modifier from a proxy sphere or shape to give a body clean shading.
  - Modifiers after the edit can undo it.
- **Lighting**
  - One style per project.
  - One light tone and one dark tone only. Glow and gradients come in compositing (DaVinci).
  - **No world lighting:** it lifts the darks.
  - Ground shadows are simplified blobs or left out entirely.
  - **"Looks over realism":** add a chin shadow or a knuckle highlight if it reads better, even if it makes no physical sense.

**How it applies to us**
- Pack pets are flat-paint, not toon-shaded, but the "camera view is king / looks over realism" rule matches the pack-style rules.
- The blanket hair maps onto our zig-zag tuft construction.
- Copy/Paste Vector forward normals is the trick for any future anime-style Roblox character face (`blender-stylized-npr`).
