---
tags: [video-study, UI, VFX, youtube, marketing, reverse-engineering, roblox]
videos: 14
date: 2026-12-03
---

# Video Studies: UI, VFX, YouTube & Misc (2026-12-03)

Consolidated notes from 12 videos covering UI tools, game marketing, algorithm strategy, reverse engineering, and YouTube growth.

---

## UI & Design Tools

### @slinkygood — "How to make professional Roblox UI with AI" (WWDQa8J4WpM)
- **Method 1:** Claude + Figma. Paste a detailed prompt from a Google Doc (describing exact layout, colors, hierarchy) into Claude, get Figma plugin code, iterate.
- **Method 2:** ChatGPT image generation with reference images. Upload screenshots of UI you like, ask for variations.
- **Takeaway:** The prompt is everything. A vague "make me a shop UI" gets garbage. A structured prompt with exact specs (font sizes, padding, color codes, button states) gets production-ready output.

### @phoxik — Figma → Roblox shop button with Framewisp (UMFd-I0jDcs)
- 59s short. Rectangle in Figma → rounded corners → black stroke → duplicate for depth → gradient fill → Press Start 2P font → Framewisp tile texture (overlay blend) → soft diagonal highlights with blur → icon behind text.
- **Framewisp tags:** `_smooth` (hover/press), `_burst` (particles on click), `_gleam` (moving text highlight).
- One-click convert to Roblox Studio code. No scripting needed for the animations.

### @phoxik — 7-tag animated Roblox shop in Figma (H3KeeuUxFAY)
- 60s short, 23k views, 657 likes. Full shop UI animated with 7 Framewisp tags:
  - `_smooth` → hover & press on gift button
  - `_jump` → gift hops out of slot (above clipping)
  - `_spin` → light rays behind lock
  - `_gleam` → shine sweeps across title
  - `_spring` → lucky block follows cursor
  - `_wiggle` → basket swings side to side
  - `_fall` → lucky blocks rain inside rainbow card
- **Takeaway:** Framewisp is a legit shortcut for animated UI. The tags are declarative — no code, just naming conventions in Figma layers. Worth testing for our shop UIs.

---

## Game Design & Algorithm Strategy

### @CuliRBLX — "4 mistakes making players leave" (wo-gtWQWPrk)
- **The 30-second audit.** Four checks for the first 30 seconds:
  1. **Clear objective** — can the player tell what to do in 5 seconds?
  2. **Time to fun** — how many seconds before the first dopamine hit?
  3. **First mistake cost** — does the first failure feel fair or punishing?
  4. **Mobile compatibility** — does it actually work on phone?
- Uses Roblox's built-in funnel analytics to measure where players drop.
- **Takeaway:** Aligns with our 60-second audit memory. The "first mistake cost" point is new and worth adding.

### @Tizzy RBLX — "Behind the scenes of a top 100 Roblox game" (LZOohZHsJus)
- Build a Base and Steal: $119k/month, 38k CCU peak. Tizzy + business partner Gage.
- **80/20 split:** 80% = idea + execution (talent acquisition is the bottleneck), 20% = data optimization.
- **Key principles:**
  - Simple mechanics with depth. Explain the game in one sentence.
  - Play on console AND mobile — test both yourself.
  - Make the game clippable (TikTok/YouTube moments).
  - Social flex element (show off to other players).
  - Strong core fantasy (what does the player want to feel?).
- **Data method:** Competitive research → idea → ship → measure → improve stats → volume, volume, volume. They launch patches daily, huge updates weekly.
- **Cutscene trick:** Adding a cutscene to Build a Base and Steal dropped bounce rate from 22% to 15-16%. Got the idea from competitive research (top games had cutscenes).
- **Mindset:** "This space is full of undisciplined teenagers... Roblox is on easy mode." Passion > money motive.

### @Alex Builds Games — "How to find a winning Roblox game idea" (Ty0IVOpNtik)
- 6 months in Roblox, $50k earned from riding trends.
- **Method 1: Charts.** Top Trending = what people play. Top Earning = best monetization. Analyze sub-niches and core loops that make games stick.
- **Method 2: Homepage.** Play games in your target niche → Roblox algorithm recommends similar games → find ones with 200-300 CCU that are lacking (monetization, core loop, content). The homepage surfaces games the charts miss.
- **Method 3: Rotrends genre dashboard.** See which genres are trending up/down. Found tower games trending → made "Baddie Tower" → printed money.
- **Method 4: Outside Roblox.** Brain rot, Rain Rock — almost every trend emerges from TikTok first. Build games around TikTok trends → rank on SEO for the keyword → get homepage.
- **Takeaway:** "Stop trying to be the trendmaker. Analyze what Roblox wants."

### @Alex Builds Games — "$7,000/month game I don't touch" (6rNer7ybunU)
- 12-minute deep dive on evergreen vs non-evergreen games.
- **Non-evergreen:** TikTok quizzes, memes, brain rot templates. 2-week ceiling, high CCU then plummet. Good for starting capital. Easy entry.
- **Evergreen:** Core loop stays fun without new content (Murder Mystery 2, Prison Life). Stable CCU → algorithm keeps feeding it. Needs proven concept, not original invention.
- **The audience reach gate:** Roblox now requires 500 engaged players age 16+ before full visibility. This kills low-effort slop games. Need ~$200-300 USD in ad spend to reach eligibility.
- **Realistic targets:** 200-300 stable CCU = $4,000-7,000/month. Don't chase 5,000 CCU. Aim for sub-niches (not "JoJo anime" — barrier too high).
- **Split Brick Studio lesson:** Spent 3 years and $300k on a game that flopped because "they were bringing something the market didn't desire."
- **Live ops:** Small updates, seasonal game passes, new thumbnails, A/B testing. Build a Discord that compounds (300 CCU → 3,000 members in a year).
- **Takeaway:** Build proven concepts in sub-niches. Semi-evergreen (2-3 week build, good concept) is the sweet spot for solo devs.

### @Typical — "How Roblox Home Recommendations ACTUALLY work" (5rSW0m-2EnY)
- 12-minute video, 18.8k views. **No transcript** (study.py skipped it — possibly a screen recording with no speech, or whisper failed).
- From the chapter titles and caption: 0→20,000 CCU in ~2 weeks using home recommendations.
- **Chapters:** Where players come from → How Roblox testing works → The player funnel → What Roblox ranks you on → How to fix D1/D7 retention → How the ranking system works → 4 things most devs don't know → Do ads matter? → 0 to 21,000 players → How to grow home recommendations → Where to check stats.
- **Takeaway:** Worth a manual rewatch for the specific ranking mechanics and the "4 things most devs don't know."

---

## YouTube & Revenue

### @Trz_rbx — "My Roblox game reached 1000 CCU" (gxuE9X47nV8)
- 56k views. Spent ~$100 USD on ads total (last $30 wasn't needed after hitting homepage).
- **Ad campaign progression:** First campaign 3% CTR (bad thumbnails), second 6.5% CTR (better thumbnails + changed target audience). Roblox tests up to 20 thumbnails and pushes the best performers.
- **Key stats to watch:** D1 retention and average playtime are THE most important. Aim for 3 of 6 categories in the green.
- **Homepage detection:** Go to Thumbnails section → check home page impressions. Above 500 = you're on homepage. His game went from 6k to 1.9M impressions.
- **Thumbnail = underrated metric.** Even with good stats, Roblox won't push you if thumbnail is bad — "it's a waste of homepage space."
- **A/B testing with Claude:** Make 5 different tutorials, assign players randomly, measure which one has the lowest dropout. His first tutorial had 30% leave during it → best version dropped to 10%.
- **Earnings at 1k CCU:** ~130k Robux in ~7 days (~$450). Creator rewards added ~20k Robux.

---

## Reverse Engineering & AI Tools

### @CyberFlow — "How to Reverse Engineer Anything (REA)" (DiEJJLDwgf4)
- 441k views, 7.5k likes. REA = open-source MCP server that connects AI agents (Claude Code, Codex, Cursor, Gemini CLI) to reverse engineering tools (Ghidra, IDA Pro, Hopper).
- **Key projects:**
  - DX-Ball complete reconstruction: 270/270 functions, 84,968 bytes identical to original.
  - Claude Slides editor reverse-engineered by OpenAI's Codex agent (legally questionable — Anthropic's terms prohibit RE of their services).
  - Johnny Castaway screensaver rebuilt in Rust (runs on Mac/Linux now).
  - Sony A6000 firmware patched for silent shooting.
  - Power Toys Color Picker: REA got 8/9 functions right, verified against open-source code.
- **How it works:** 200+ MCP tools that drive decompilers. Agent asks a question, pulls assembly/strings/call graphs, asks next question, iterates. Evidence trail separates it from hallucination.
- **Independent benchmarks:** 482 runs on crack-me challenges — REA solved 28/30 (same as without REA on easy ones), but 4/24 vs 11/24 without REA on hard ones. "Not the magic button the star count suggests."
- **Viral fact-check:** Of 6 most shared cases, only DX-Ball confirmed it used REA (and that dev helps build REA). Steam-game-to-Unity-in-30-min had no code attached. DJI drone used official SDK, not firmware hacking.
- **Anti-REA wave:** Scanners that check apps before shipping — flag source maps, leftover .env files, exposed .git folders.
- **Takeaway:** Cool for learning and security research. Not relevant to Roblox dev directly, but the MCP pattern (AI agent + specialized tool server) is exactly what SyphoDev and others are doing for game dev.

---

## Competition & Dev Content (Misc)

### @Duckable — "Best Roblox Dev Wins $100,000 ROBUX" (3CgvKc9DqLw)
- 25-minute video, 215 game submissions tournament format.
- **Finals:** Monster Hotel vs Airship Battles. Airship Battles won.
- **Notable games from submissions:** Discussion Game, Eyes, Paint Weird Pictures, Project After Hours.
- **Takeaway:** Mostly entertainment. The winning games had clear themes and polished first impressions. Worth noting as content format inspiration for Daniel's YouTube.

### @RoyalDev — "Stop overcomplicating Roblox ads" (mLMXeMWmTwU)
- Short and blunt. No secret method. Trust the algorithm. 
- **Don't toggle ads on/off** — this resets the learning phase every time.
- Let ads run continuously. The variable is game quality, not ad strategy.
- **Takeaway:** Matches Trz_rbx's experience — the ads are just a spark, the game quality is what makes the homepage push happen.

---

## Patterns Across All 12 Videos

1. **The homepage is the prize.** Every successful dev talks about getting on Roblox's home recommendations, not about ads or SEO as the primary growth engine. Ads are just the initial spark ($70-100 is enough).

2. **Thumbnail is a gate, not decoration.** Roblox literally won't push your game if the thumbnail underperforms. A/B test thumbnails aggressively (Roblox tests up to 20 for you).

3. **D1 retention + playtime = the two stats that matter.** Conversion rate and revenue can be bad — if people come back and play long, the algorithm feeds you.

4. **Cutscenes/tutorials fix bounce rate.** Tizzy dropped bounce from 22% → 15%. Trz dropped tutorial dropout from 30% → 10%. The first 30 seconds are everything.

5. **Proven concepts > original ideas.** Both Alex videos, Tizzy, and the Split Brick Studio cautionary tale ($300k flop) all say the same thing: build what the market already wants, add your twist.

6. **Evergreen sub-niches for solo devs.** 200-500 stable CCU = $4,000-10,000/month. That's the realistic target. Don't chase 5k CCU.

7. **Framewisp for animated UI.** Two phoxik shorts show a legit no-code path from Figma → animated Roblox UI. Worth testing.

8. **AI prompt quality = output quality.** slinkygood's UI-with-AI method shows that structured, specific prompts with exact specs get production results. Vague prompts get garbage.

9. **CCU ≠ profit.** 100 CCU can make 1.9M Robux if you target 16+ with strong monetization. 10k CCU on a kids game in a saturated niche can make less. Target the audience with money (teens/adults with bank accounts), not the biggest audience.

10. **The 250 engagement gate + ads = your real launch cost.** If you can't pay the publishing fee, your game pushes to 16+ only — so make a game FOR that audience instead of a kids game stuck behind the age wall. Budget for ads or you're dead on arrival.

11. **Don't settle, be patient, then move fast.** Tizzy burned through 4 modelers before finding the right one. Set the standard. But also: you could be one update away from 10k CCU — a competitor launched an identical game with a slight map change and 10x'd the original.

---

## Roblox Dev Deep Dives (added from pasted transcripts)

### "How My 100 Player AI Roblox Game Made 2,000,000 Robux" (KoGT6LokHBE)
- **Core thesis:** Don't copy saturated niches (steal-a-X, throw-food-for-X). Find a profitable niche that targets 16+ players.
- **Proof:** "Incremental Piece" — anime incremental game, peak 100 CCU, made 1.9M Robux ($7k USD). Still earns 92k Robux/month at ~5 avg players.
- **Why it worked:**
  - Targeted teens/adults (the people with bank accounts), not kids
  - Incremental games are the easiest to make, especially 2D
  - Added a unique system (summoning) that no other incrementals had — instant differentiation
  - Studied an existing winning game (Fruit Piece Incremental, 4.9M visits) and made it "100x better"
- **Tools he uses:** Claude (Pro → Max → 20x Max), Obsidian vault (stores every system, every video analysis, every VFX concept), Figma + MCP (250 anime cards in <1 hour using multiple Claude agents)
- **Anti-tools:** Don't pay for ForgeGUI, Lemonade.gg — "propaganda, they make money from your subscriptions"
- **Thumbnail method:** Generate 100+ with AI, QA-test them (view all together, pick which catches YOUR eye), run ads on the best 10. His Kaiju game hit 5-7% CTR with AI thumbnails.
- **Critical mistake:** Anime Stickman RNG had 1,000 ad clicks but only 25 plays — because it had NO VIDEO on the game page. Video = players can visualize themselves playing = they hit Play.
- **Monetization:** Game passes must feel like a "must buy" — autoplay pass, 2x gems, bundles, dev products that create FOMO ("if I don't buy this, I can't progress faster than this guy")

### @TizzyRBLX — "My Roblox game makes $28,910/mo, here's what I learned" (EZzztgpSaTU)
- **Proof:** Hacker Business — $963/day = ~$29k/month. Started Roblox September 2025, only 8 months in. Just hit 1k CCU on a second game.
- **7 lessons:**
  1. **Don't settle for mediocre devs.** Give a test task before hiring. Fire instantly if deadlines slip. "If your team moves slow, it's YOUR fault."
  2. **Money loves speed.** First week: update daily, sometimes twice a day. Check data → form hypothesis → ship fast.
  3. **Play your game a lot.** Watch new players. Use QA Central Discord for play testers. If you're not top of your own playtime leaderboard, you're not testing enough.
  4. **Network, but offer value.** Don't DM devs begging for help. Pay for consultation calls. Report bugs you found. Bring something to the table.
  5. **Test 50+ thumbnails.** 25 per ad campaign, run 2 campaigns. "You're just not doing enough." AI lets you move faster than any thumbnail artist.
  6. **Relentless focus.** When a stat is low, focus on THAT stat only until it improves. Hacker Business: bounce rate 21% → 15% = CCU jumped from 2.5k to 4.5k.
  7. **Be patient.** Data takes 24 hours to update, sometimes 3 days early launch. Cross-reference multiple data sources (competitor research + funnel data + engagement stats) before shipping an update.
- **Key story:** A dev had an insanely polished game, it "flopped," he gave up. A competitor launched an identical game with a slight map change → 10k CCU. "You could literally be one update away."
- **Mindset:** "Just launch it. The real work begins when you get data." Don't spend months building in a vacuum.

---

## Still blocked (YouTube bot detection, 3 videos)
- **zoz3PSMqets** — unknown title, couldn't even fetch metadata
- **AE9h4cXEawU** — unknown title, couldn't even fetch metadata
- **-PoyiiGhoNo** — unknown title, dash-prefix + bot detection
