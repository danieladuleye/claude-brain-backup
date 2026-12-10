---
tags: [video-study, game-design, marketing, advertising, ai-tools, roblox-dev]
status: 27 videos studied 2026-12-03 via reel-study. Full transcripts + contact sheets in scratchpad.
---

# Video Studies: Game Design, Marketing & AI Tools (2026-12-03)

27 videos from Daniel's queue, all Roblox dev-focused. Organised by what they teach.

---

## A. Finding Game Ideas

### Tizzy RBLX — "How to Find and Steal Roblox Games" (BNdHkeKRUdE, 45k views)
- **RoTrends method:** sort Top Moving Games by visits descending, look for high CCU relative to visit count
- Look for: recently released, easy to develop genre, dev who doesn't update (tons of complaints + bugs = market gap)
- Study the core loop, progression (D1/D7), monetisation, bugs/player feedback
- Play the game for 2+ hours, not 10 minutes
- His game Farmer Die: copied Alien Ranch's core loop, added classes for retention, makes $500–800/mo passively

### Tizzy RBLX — "$300 Consultation with One Coal" (8q6kdFVL_fY, 41k views)
- **Coal's checklist item 1:** "Has this idea been done outside Roblox and worked?"
- **Off-platform sources (ranked by Tizzy):**
  1. **TikTok challenges** (his #1) — bomb chip (260M visits), lying challenge (78M), rubber band watermelon (20M). Easy minigames, low dev time
  2. Flash games — addictinggames.com, coolmathgames.com, crazygames.com (has 3D Unity games), newgrounds.com. Look for play counts, votes, YouTube videos about the game
  3. Xbox Game Pass — adult games dumbed down for kids (Quarantine Zone → Quarantine Border on Roblox)
  4. iOS / Google Play Store — My Singing Monsters → My Singing Brain Rot (300M visits)
  5. Minecraft minigames — Bedwars, spleef
  6. Garry's Mod — prop hunt → Hyderdive (Cole's game)
- **Signal of demand:** high play counts, votes, content creators making videos about it, YouTube comments saying "where can I play this"

### RoyalDev — "Smart Way to Find Profitable Ideas" (nLuxSFg5viw, 4.5k views)
- Straight-to-the-point: use the Roblox discover page sorted by "Up and Coming", check the genre saturation, play the top 3 and find gaps

### MikoLikesHat — "Strategies for Game Ideas" (hNKlyjF91xo, 23k views)
- Animated/entertaining style. Combine two unrelated genres. Play random games and ask "what if this mechanic was in a different setting?"

### rasdev — "Get a Good Idea" (17DGro3FUlM, 7.8k views)
- Uses rebloxed.com for trending data. Core: find a proven mechanic, change the theme/skin, make it mobile-friendly

### bubDEV — "Making a Roblox Game Go Viral" (kg_h09_x7no, 94k views)
- Template Discord for game structures. Quick iteration: build MVP fast, test with real players, iterate on data

---

## B. Game Design Principles

### Tizzy RBLX — "Boats Go Boom Post-Mortem" (mNIV-kOU20w, 46k views)
**The most important video in this batch.** $20K spent, 6 months dev, peaked 6K CCU, died.
- **Rule of One:** one ideal player, one novel core mechanic, one core emotion
- **Why it failed:** tried to please 3 player types (FPS sweats, creative builders, physics destruction kids) — "a little fun for everyone, super fun for no one"
- **3 player types diagnosed:** FPS sweats churned (limited movement), builders churned (creations get destroyed), destruction kids churned (novelty wore off)
- **Mistake: too complex for mobile** (80% of players), too many systems layered
- **Fix for next game:** pick ONE reference game, identify ONE player type within it, understand why they deeply engage, filter every design decision through that player
- Example: Doomspire Brick Battles looks simple but has half a million views on movement tech videos — the depth is under the hood

### SmartyRBX — "Secret to Making Your Game FUN" (gc7K98RlOik, 61k views)
- Core principle: **action → reward → repeat**
- Every player action needs immediate feedback (sound, particles, camera shake)
- The loop itself must be satisfying before you add progression or monetisation

### Tizzy RBLX — "5 Things That Guarantee Viral" (FnsIL4zPCQg, 53k views)
1. **Clickable idea / core fantasy** — "what is a 7-year-old imagining when falling asleep?" Animal Hospital, Fly to Space, Toy Story analogy. Mr Beast's principle: so crazy you think about it after scrolling past
2. **Great onboarding** — show don't tell, one mechanic at a time, get emotionally invested in first 90 seconds. Cutscenes reduce bounce. Sell Lemons = best onboarding example (zero UI during tutorial). Track funnel steps granularly, slice by device
3. **Socialisation** — game should be 10x more fun with friends → flywheel (friends invite friends). Leaderboards, cosmetic flex, interaction as part of core loop
4. **Simple mechanics with tons of depth** — Build a Plane (voxel building, infinite creations), Brookhaven (new session each time). Mobile UX is the bottleneck
5. **Clipable / strong community** — visualise what a content creator would clip. Build a Plane has 143K-like tutorial videos from community

### Tizzy RBLX — "3 Viral Games: What I Wish I Knew" (_JyiKfNNqls, 95k views)
5 mistakes:
1. **Onboarding:** don't just teach mechanics, get them emotionally invested. 7–9 tutorial iterations for Build a Base and Steal
2. **Progression:** D7 needs social flex + enough content + admin abuses/events
3. **Monetisation:** starter pack (cheap), consumable dev products (double offline earnings for 19 Robux), small/medium/large pricing tiers
4. **Hiring:** find devs who update daily, shout out builders/animators individually
5. **Testing:** watch players live, don't just read numbers. Qualitative > quantitative for finding friction

### VuukStudios — "6 Things Every Viral Game Has" (6bOnylegC0A, 3.1k views)
- Echoes Tizzy's framework. Adds: **the first 10 seconds must hook** (immediate action, no menu screens), and **sound design is 50% of the feel**

### CuliRBLX — "Why Players Get Bored After 2 Minutes" (YZxuy0jx_eQ, 18k views)
- Compares 3 games at 100 players. The one with progression clarity and visual feedback survives. The others have no "next goal" visible

---

## C. Improving Stats & Data-Driven Iteration

### Tizzy RBLX — "How to Improve Stats Fast" (HFcegpPPvpI, 43k views)
**The hypothesis method (from e-com CRO):**
1. Research: qualitative data (player feedback, watching live, discord bug reports) + quantitative data (analytics, funnels, retention curves) + competitor research
2. Form hypothesis: "if I add/remove/improve Y, then X stat will improve"
3. Cross-reference 3+ data points to strengthen the guess
4. Ship update, check results. If no improvement → revert and try again
- **Stat-by-stat quick wins:**
  - Low play time → core loop not satisfying (add sound/visual feedback per action)
  - Low D1 → tutorial is cooked (track funnel steps, show don't tell)
  - Low D7 → no social flex, not enough content, no events
  - Low payer conversion → add starter pack, consumable products (e.g. "double offline earnings")
  - Low ARPU → add expensive passes for whales (small/medium/large)
  - Low QPTR → packaging (thumbnail + title)

### Zyonic — "Improve Every Metric" (IBt7nGXE3hk, 12k views)
- Practical stat-by-stat breakdown. Emphasises: **new user first session retention curve** is the single most diagnostic chart. ForgeGUI for thumbnails

### Paxton — "Almost Made a Second 100K Game" (H6XPzbRKjqM, 8.3k views)
- One stat held him back (likely D7/retention). The gap between a game that spikes and one that sustains is long-term progression + social hooks

---

## D. Marketing & Advertising

### Tizzy RBLX — "Blue Ocean Strategy" (dUmh6GAvJ-E, 53k views)
- **Market phases:** Phase 1 (first to market, blue ocean) → Phase 2 (clones flood, red ocean) → survivors are the ones who **mutate** (new title, new thumbnail, same core loop)
- "Don't Steal the Bobo" survived the "Don't Wake the" trend by changing title + thumbnail first
- **Template warning:** Roblox official docs say non-unique metadata/files get deprioritised
- **Purple ocean** = high demand + poor execution. Best opportunity. Example: fishing games — generic ones die, "ice fishing" and "cage fishing" survive because meaningful twist to the fantasy
- **Emergency Role Play** has adult first responders playing because no other platform serves that fantasy
- **Key takeaway:** find a fantasy with high demand that hasn't been innovated on in a long time

### Kradez — "My Ad Strategy for Spin or Die" (lrubtajkaeI, 44k views)
- Real ad spend and strategy breakdown. How much he spends on ad credits, ROI calculations, when to scale ads vs organic

### CallMeDogey — "How to Properly Advertise" (59tHOudTZdw, 60k views)
- ForgeGUI for thumbnails. Thumbnail > title for CTR. Ads are for the initial push, then organic takes over if the game retains

### Zwambozi — "My Game Grew 5x" (dqQJ17MD3MM, 12k views)
- Real analytics walkthrough. Went from 180–200 CCU to 500+. Shows revenue, ad costs, CTR, retention, playtime. Roblox started recommending organically once stats improved

### Alex Builds Games — "5 CCU to 11K in 5 Days" (ntjVykMw0As, 52k views)
- **The key insight:** find your audience, tailor to that specific audience, test with different audiences like media buying on Meta. Same game, different packaging/targeting = completely different results
- Compares it to avatar testing in e-com ads

### Rapstrike GFX — "AI Thumbnails for Roblox" (tphZAmAzNbg, 2.5k views)
- Uses ForgeGUI. Breaking down what makes top thumbnails work. Practical tutorial for making high-CTR thumbnails with AI tools

---

## E. AI Tools for Roblox Dev

### SyphoDev — "The Only AI Video You Need" (YfkeCv16mzw, 8.6k views)
**Most relevant for our workflow.** 55 min deep dive.
- Student built Clear Bamboo entirely with AI: 1K CCU avg, 2.4K peak, no update
- **Stack:** Claude Code + Roblox Studio MCP, Obsidian brain for persistent context, Rojo + Git for version control
- Also works with Codex, Cursor, OpenCode
- **Key sections:** AI assistants, instructions file, Obsidian brain, context management, connecting apps
- Has a roblox-ai-skills repo (already on our scan list)

### Cash Cam — "Making a Roblox Game with AI, Zero Experience" (PYqv7ge9EqU, 14k views)
- 44 min. Used Claude + Gemini with no prior Roblox/coding experience. Shows the full journey from idea to published game and revenue

### Matt The Method — "2 AI Agents for Viral Ideas" (SoHupQjWUTQ, 158k views)
- **Venture Scout Dashboard** that "roasts" bad ideas before you waste time. AI agent for idea validation + monetisation audit
- Uses Adaptive AI platform. High production value (4K), fast cuts (2.4s avg)

### kel — "Fishing Game with AI in a Day" (tzsvOXX031E, 8k views)
- Used Ropilot AI specifically. Very fast build, promotional tone. Shows that the popular games "are doing the same"

### JakeTriesAI — "Stickman Shorts with Claude Code" (ahJMTw-Zai0, 8k views)
- A stickman channel hit 60M views in 3 weeks with 12 videos. He recreated it using Claude Code + a master prompt. Not Roblox-specific but shows AI content generation potential

### Its Annie — "AI Side Hustles at Night" (p0OVrQBkdYE, 157k views)
- Print-on-demand with Printify, ProfitTree for Etsy analytics, Canva for designs. **Not Roblox-related.** General AI side hustle content

---

## Key Takeaways for Daniel

### What to steal for our games
1. **Rule of One** (Tizzy): pick ONE player type for Rodeo and the word game. Every design decision filters through them
2. **Purple ocean** (Tizzy): high demand + poor execution = our lane. The word game fits this (Instagram trend, Roblox word games have poor execution)
3. **Onboarding = emotional investment, not tutorial completion.** Show don't tell, one mechanic at a time, cutscenes reduce bounce
4. **TikTok challenges** are Tizzy's #1 idea source — the word ladder IS a social media trend, so we're already on the right track
5. **Hypothesis method** for stat improvement: 3 data points → hypothesis → ship → check → revert or iterate
6. **Socialization in the core loop** — not bolted on. The word game naturally has this (multiplayer tables)
7. **Simple mechanics, tons of depth** — word ladder: simple (change one letter) but deep (optimal paths, speed, strategy)
8. **Clipable moments** — word ladder has natural "clutch solve" moments for content creators
9. **Mobile UX is the bottleneck** — 80% of Roblox players are mobile. Our custom keyboard (from MmiiGames study) is critical
10. **ForgeGUI** (forgegui.com) — multiple devs recommend it for thumbnail creation. Worth checking out

### Tools mentioned across videos
- **ForgeGUI** (forgegui.com) — AI thumbnail maker, mentioned by Zyonic, CallMeDogey, VuukStudios, Rapstrike
- **RoTrends** — game analytics/trending (Tizzy's go-to)
- **Ropilot** (ropilot.ai) — AI coding assistant for Roblox Studio (kel's video)
- **Adaptive AI** (adaptive.ai) — Matt The Method's venture scout dashboard
- **rebloxed.com** — trending game data (rasdev)
- **CrazyGames.com** — 3D browser games for idea research (Tizzy)

### Creators worth following
- **Tizzy RBLX** — the most substantive. 7 videos here, all high-signal. His e-com CRO background shows
- **Alex Builds Games** — real case study of 5→11K CCU, media buying mindset
- **SyphoDev** — our AI workflow twin (Claude Code + MCP + Obsidian)
- **CallMeDogey** — practical advertising advice
