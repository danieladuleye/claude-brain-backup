---
tags: [research, charts, trends, success-stories, licensing, anime, game-idea, monetization]
status: Researched 2026-11-23 (Mon, 13:00-15:00 ADT). Chart numbers are live API pulls with timestamps; creator numbers are labelled claim vs verified. Survivors are pitch hypotheses, not approved games. License terms are behind Daniel's Creator Hub login and are UNREAD.
---

# Success stories, live trends and licensed-IP directions (2026-11-23)

Related: [[2026-11-15 - CODEX HANDOFF - Idea Hunt, Rules and Findings]], [[2026-11-15 - Predecessor Mechanics and Wave Anatomy]], [[2026-11-23 - Anime Chart Study and Licensed IP (Fairy Tail)]], [[2026-11-23 - 40k CCU Revenue Reveal and Obsidian Vault Video Teardown]], [[2026-11-23 - Ride Your Pet Lane Check for Rodeo]], [[Design Fundamentals Pack - 2026-11-15]]

Scripts and raw data: `C:\Users\Eriol\Documents\Assets\01 Projects\IdeaResearch_2026-11-23\` (charts.py, analyze.py, chartview.py, compare.py, waves.py, snap.py, momentum.py, passes.py, lane.py, ytsearch.py, transcripts.py, brief.py; `data\` holds every raw pull). The task brief named `OneDrive\Documents\Assets`, which doesn't exist on this laptop; the vault and projects live under `Documents\Assets`.

## TL;DR

1. **The rules of launching changed.** A brand-new game now reaches **only age-checked players 16+** until it earns **100 unique plays from "highly engaged" age-checked players in 60 days** (or pays a refundable 50,000 Robux expedited review). Source: Creator Hub "Roblox Kids and Select" page, read 2026-11-23. Success Formula law 73 (250 players / 50k deposit) is out of date. Practical meaning: your first audience is teens and adults, which is the anime audience, and it spends more per player.
2. **Roblox's license catalog is public and mostly untouched.** 35 IPs are listed (FAIRY TAIL, That Time I Got Reincarnated As A Slime, Blue Lock, ULTRAMAN, Skibidi Toilet, Gorilla Tag, Squid Game, Stranger Things, Pingu, Pocoyo, Polly Pocket and more). Omni-search on 2026-11-23 found **no real Roblox game for FAIRY TAIL, TenSura, ULTRAMAN, Pingu, Oddbods, Supa Strikas, Pop Team Epic and seven others.** A licensed IP is the one noun copycats can't legally copy.
3. **Licensed and single-show games are what new games are beating the market with.** My Little Pony Card Opening (made 2026-11-07, 14.7k CCU, 99% likes) and PINKIE PROMISE (Hasbro-credited, 21.4k) are two weeks to seven weeks old. STAND OUT (JoJo) is Top Earning #1 on US computer and #4 on global computer, with 43.6k CCU. Generic "anime" games made in the last 90 days cap out: 23 charted, only 3 above 5k CCU.
4. **Top Revisited (the LAST chart) is still almost all old games, and it is dominated by tower defense and anime.** Only 4 games made in the last 90 days reach global phone Top Revisited: Cameraman Tower Defense (Skibidi, licensed catalog IP), Throw Food For Animals, Anime Brawlers Simulator and Jood Piece.
5. **Rising vs decaying (normalised against 2026-11-19):** rising are co-op journey survival (100 Miles Down the River 4.0x), ragdoll sport (Ragdoll Soccer 3.3x), Minecraft-likes (Build Your World 2.9x), Clean The Ballpit, Hyper Realistic Ragdoll, BloxNG. Decaying are the "steal a ___" and egg variants (Steal A Balut 0.16x, Bike For Egg 0.31x, Steal A Pet And Ride It 0.67x), evolution games (Farm Evolution 0.67x, Ant Evolution 0.91x), and the throw-as-roll leaders (Net a Fish 0.77x, Throw Food For Animals 1.07x while the median game grew 1.74x).
6. **Success stories agree on four things:** a simple mechanic with depth that a 9-year-old reads in 10 seconds; launch small and fix stats fast (ads are a test, not the engine; Grow a Garden spent about $40); weekly updates and live community (Discord, admin events); and the money comes from developer products sized to the audience's country.
7. **Survivors (2):** both are licensed anime games, because that's where the evidence points. (A) a TenSura "eat monsters, gain their forms, build Tempest" game; (B) a FAIRY TAIL "guild jobs and magic" game. Both hang on one unknown, the license terms, which need Daniel's login. Zero non-licensed ideas survived this round; the reasons are in the kill list.

## How the data was collected

| Source | What | When |
|---|---|---|
| explore-api `get-sorts` | all 26 sorts, devices computer / high_end_phone / console, countries us, br, id, ph, de, all (18 views, ~27k chart entries, 2,157 unique games) | 2026-11-23 ~13:20 ADT |
| games API + votes | created, updated, visits, playing, favourites, max players, description for all 2,157 | same pull |
| snap.py x2 | visits + playing for all 2,157, an hour apart, for session length (Little's law) and momentum | 13:42 and 14:45 ADT |
| game-passes API | passes and prices for 26 new risers and anime leaders | 2026-11-23 |
| omni-search | lane checks for licensed IPs, Steam hits, anime IPs | 2026-11-23 |
| Creator Hub license catalog (public page) | the 35 licensable IPs | 2026-11-23 |
| DevForum JSON | "Licensing Platform Update: In-Game Sales License and 3 New Kodansha IPs" (2026-09-12) | read 2026-11-23 |
| YouTube | 12 searches, transcripts for 13 creator videos (then YouTube blocked the transcript API; 2 more transcribed locally with Whisper) | 2026-11-23 |
| Web | GamesBeat (Jandel), Wikipedia (Dress to Impress), RDC 2026 coverage, Steam weekly charts, AniList popularity | 2026-11-23 |

**Caveats.** The 2026-11-19 comparison snapshot was taken at an unknown hour, so raw CCU changes include time-of-day and the Thanksgiving week (US Thanksgiving is Thursday 2026-11-26, schools are out). I normalise by the median ratio (1.74x) and read only the relative order. Regional charts (br, id, ph) include local games, so a "best rank" across all 18 views overstates; where it matters I quote the global phone chart.

## The assigned video: "How I made $20,000 from a Roblox game" (Rapstrike GFX)

https://www.youtube.com/watch?v=zPhG8-RXVUA. Posted 2026-11-23, 2:25 long, 5.3k views when studied. A 15-year-old ("Jacob") who owns **Make a Pancake!**.

**Beats.** 0:00 hook is the dollar number over two Creator Hub overlays (Daily Robux spent, Creator rewards). 0:15 origin: TikTok "Roblox gave me a Lamborghini" LARP content made him start in summer 2026. 0:38 idea: old pancake-art videos on TikTok, and no Roblox pancake-art game existed. 1:04 built in two weeks with AI (plugs ForgeGUI, which is also the description link, so treat the plug as sponsored). 1:21 ran ads ~10-16 days, CTR 6-8%, ~100 CCU from ads, then 200, 500, 1k a month later, first 10k CCU about Nov 12. 2:06 now 20M visits, "a couple thousand CCU".

**Build.** One talking head in a parked car, 2 cuts, picture "moving" 88% only because of his head. No music, 182 wpm, -18 LUFS. The dashboard overlay is the proof, the same format as the 40k CCU reveal.

**Checking the claims against the frames and the API.**
- Dashboard (full-res crop at 0:02.5): Daily Robux spent, total **3,244,481 R$** over the selected window (Aug 24 to ~Nov 21), daily average 35,654. Spending starts ~Sep 21 and peaks near **215k R$/day around Nov 5**. Creator rewards **1,573,473 R$**.
- Math: 3.24M x 0.7 (after Roblox's cut) + 1.57M rewards = ~3.84M R$, at DevEx $0.0038 = **~$14.6k**, not $20k. He's in the right range but rounds up.
- Live (API, 2026-11-23 13:30): Make a Pancake! universe 10650979742, made **2026-08-07**, **1,083-1,142 CCU**, 21.1M visits, 84% likes (12.5k up / 2.4k down). "A couple thousand CCU" is generous; it's ~1.1k on a Monday afternoon.
- The useful, checkable pattern: **a TikTok-visible satisfying hobby (pancake art) with no Roblox game, a 2-week build, a 10-16 day ad test at 6-8% CTR, then ~6 weeks of slow organic climb to a 10k spike.** That matches the Paxton/Zyonic method already in the vault.

## Success stories

Verified = I checked it in the live API or a primary source today. Claim = the creator said it.

| Game (made) | Team | How it launched and grew | Numbers | What they credit |
|---|---|---|---|---|
| **Grow a Garden** (2025-03-25) | Built in "a few days" by a 16-year-old (BMWLux, claim via GamesBeat); taken on by Jandel's Splitting Point (30-40 staff, claim) at ~500 CCU | "We spent $40 on Grow a Garden" (Jandel, Off Topic interview, 2025-11-04). Weekly updates. A 7.5M-member Discord with weekly stages of 10-20k people. Jandel's own TikTok (12M followers, claim) | Claim: 500 to ~100k CCU in two weeks, 1M in a month, peak 22.3M CCU. Verified today: 36.0B visits, **15.3k CCU** | "Persistent offline growth was new for Roblox." "Put our product first." Games return to a sustainable baseline if updated (Dusty Trip: 580k peak to 10-20k) |
| **99 Nights in the Forest** (2025-03-04) | Cracky4 + 2 friends, all in one house in NZ | 3-4 months of work. First ~20 minutes "meticulously planned", the rest left open. Weekly updates from a spreadsheet, picked every week | Claim: 2.8M concurrent at interview, 10B visits, expected only ~20k peak. Verified today: 30.6B visits, **142k CCU**, Top Earning #9 global phone | Mixed three proven parts: a "survive N days" MrBeast-style genre (low-effort games that proved demand), Dead Rails's sack mechanic, a forest setting. Simple art on purpose: runs on every device and keeps gameplay readable. Only 1% of players reach day 100, so they update the early and mid game first. Almost nothing to buy |
| **Dress To Impress** (2023-11-11) | Gigi, started at 14; small team (Wikipedia) | Spring 2024 TikTok "Pose 28" meme; streamers (Pokimane, Kai Cenat, CaseOh); brand collabs (Charli XCX, Lady Gaga, Wicked) | Wikipedia: 250k+ CCU routinely Sep 2024, 2.7B visits (Roblox spokesperson). Verified today: 11.4B visits, **64.6k CCU** | TikTok virality and collabs (secondary sources only; no creator interview found) |
| **Throw Food For Animals** (2026-09-18) | Group "Goofy Chupacabra"; no interview found | No public launch story found | Verified today: **194.6k CCU**, 430M visits in 66 days, Top Earning #6 global phone, Top Revisited #34. Only **2 passes** (x2 Training 149, x2 Cash 99), so it earns from developer products | Predecessor of the throw-as-roll wave (vault 11-15) |
| **RIVALS** (2024-05-26) | Nosniy and team | Launched to "a few hundred players", "we also didn't find it fun", pivoted to 1v1 duels (Roblox "Game Changers", 2026-04-02) | Verified: 124.7k CCU, Top Earning #1 global phone | Built what they enjoyed playing; took a risk on a genre that "wasn't really a thing" on Roblox |
| **Build a Base and Steal** | Gage (dev) + Tizzy (producer) | Tizzy (2026-07-20): 9 different tutorials shipped, daily patches, weekly updates; a fling-the-thief ragdoll for clippability; console fix raised D1 (30% of players on console) | Claim: 38k CCU peak, ~3.4M R$ per 72h (~$100k/mo) | "80% idea and execution": simple mechanic with depth, curiosity hook, reason to come back tomorrow, social flex, clippable moments; "simple scales, fancy fails" |
| **Vuuk Studios game** (unnamed) | Vuuk Studios | (2026-10-03) | Claim: ~10k CCU, 1.4M R$ per 72h (~$54k/mo) | **Halved every pass and product price after reading the country mix (MX, PH, ID, IN, VN...) and revenue doubled** |
| **Guess the Job or Die** | MoseyTube77 + a UI freelancer, built with Claude | (2026-07-24) | Claim: 3k CCU peak, 358k R$ per 72h (~$12.5k/mo) | One simple mechanic plus 5 systems on top (chair collection, daily shop, streaks with paid streak repair, steal cash) |
| **BruceDevs incrementals** | 2-person co-owned | (2026-03-15) | Claim: 23-25M R$ in about a month from a game built in a month; D1 high teens to low 20s; 54k DAU peak; ARPPU 600-700 R$; mostly developer products | **Older, high-income audience** (18+ and teens in rich countries). Price the top products at Robux-bundle sizes (a 1,800 R$ pass bundle = the $20 Robux pack) |
| **Tap's 100-CCU game** | Solo + AI | (2026-11-09) | Claim: 100 CCU peak earned 1.9M R$ (~$7k); still ~90k R$ a month at ~5 CCU | Target 16+ deliberately, since new games only reach 16+ until evaluated; teens and adults buy, kids ask parents |
| **Spinner Die** (Kradez) | Solo, 3-4 days | (2026-09-25) Organic after one change (a 1v1 final duel), probably TikTok | Claim: 2.1k peak, ~1.4M R$ in 56 days; almost all from developer products (Nuke All); passes ~0 | "Kids don't really care about game passes now" |
| **Make a Pancake!** (2026-08-07) | 15-year-old + AI | 10-16 days of ads at 6-8% CTR; slow climb; 10k spike ~Nov 12 | Verified above: ~$14.6k earned, 1.1k CCU now | Found the idea on TikTok (pancake art) with no Roblox version |

**Platform-level context (RDC 2026, 2026-09-11, Roblox figures via press):** creators earned about **$1.7B in DevEx** in the 12 months to 2026-06-30 (+~50%); the **top 10 creators averaged $65.7M** each; the **median developer made ~$1,500**. RDC also announced loading-screen video ads as a new revenue source, Chrome browser play by end of 2026, and a test of ranking games on how many new players they bring to Roblox.

### What the success stories share
1. **A familiar fantasy plus one proven mechanic borrowed from the game before it.** 99 Nights is survive-N-days + Dead Rails's sack; Grow a Garden added offline growth to farming; Steam viral hits get ported within weeks (below). Nobody won with a brand-new genre except RIVALS, and RIVALS started at a few hundred players.
2. **They launched small and fixed stats in public.** Grow a Garden spent $40. Make a Pancake ran ~10-16 days of ads. Build a Base and Steal shipped 9 tutorials. Ads buy a test, then the home feed decides.
3. **Weekly updates and a community channel.** Splitting Point, Cracky4 and Tizzy all run weekly updates; Jandel ran weekly Discord stages.
4. **Developer products carry the money, sized to the audience.** Throw Food For Animals has 2 passes, Break and Steal an Egg 0, Cameraman TD 0, Kaiju Alpha 0, STAND OUT 6 cosmetic ones. Vuuk doubled revenue by halving prices for a low-income country mix; BruceDevs earns most from rich older players.
5. **Survival after the spike depends on updates.** Jandel: peaks return to a baseline if you keep updating. That matches the vault's 11-15 finding (survivors updated a median 1 day ago).

## Platform facts that changed or were confirmed today

### New games launch to 16+ only
Creator Hub, "Roblox Kids and Select" (read 2026-11-23):
- **Roblox Kids** = ages 5-8 (Minimal or Mild content). **Roblox Select** = self-declared 9+ until age-checked, or age-checked 9-15 (up to Moderate). **Standard Roblox** = age-checked 16+.
- A new game is "first made available only to age-checked users 16 and older."
- To reach under-16s it must pass evaluation: **100 unique plays by highly engaged age-checked users within a 60-day window** ("highly engaged" = account tenure, playtime in your game, and a purchase anywhere on Roblox in the last 60 days; minimums not stated).
- Fees: publishing fee **1,000 R$ refundable**, or a Premium/Plus subscription held 2 months; or an **expedited review at 50,000 R$ refundable** (48-hour review).
- The two Creator Hub pages disagree on refund conditions. Ads Manager reach for under-16s before evaluation is **not documented** on the pages I could read.
- **This supersedes Success Formula law 73** ("250 highly engaged players or a 50k deposit"). Update that law.

### The license catalog (public page, read 2026-11-23)
`https://create.roblox.com/explore/licenses` lists, most recent first: Gorilla Tag, Monster Encyclopedia, Knights of Sidonia, **FAIRY TAIL**, GUNGRAVE, OSHIZUSHI, POP TEAM EPIC, Koongya Restaurantz, Maya the Bee, **ULTRAMAN**, Chiitan, Cosmic Princess Kaguya!, Pocoyo, Fleak, The Moon Woke Up, Supa Strikas, Oddbods, Pingu, Latina Superheroes, Rock 'Em Sock 'Em Robots, **Skibidi Toilet**, Street Sharks, Polly Pocket, Fall, Blair Witch, The Strangers, **That Time I Got Reincarnated As A Slime**, **Blue Lock**, Now You See Me, Divergent, Twilight, SAW, Like a Dragon, Squid Game, Stranger Things.
- FAIRY TAIL offers a **Full game license, Perpetual**. The revenue share and content standards sit behind "View details", which needs a login. **Unread.** One DevForum reply mentions "20%" for a different Kodansha IP; that's a user comment, not a term.
- DevForum (2026-09-12): two license types now, **full game** (share on all game revenue) and **in-game sales** (share only on the licensed passes and products). You apply with a pitch plus mockups; the rights holder approves. Rights holders will be able to share official assets "later this year" (not live yet).
- My Little Pony is **not** in the catalog; PINKIE PROMISE credits "Hasbro, Inc. © 2026", so that looks like a direct deal.

**Lane check of the catalog (omni-search, 2026-11-23, best titled CCU):** FAIRY TAIL 0 (only "Fairy Tail: Re" at 0), TenSura 7 ("Bit Tensura"), ULTRAMAN 24, Pingu 0, Oddbods 0, Supa Strikas 0, Rock 'Em Sock 'Em 0, Pop Team Epic 0, Monster Encyclopedia 0, Knights of Sidonia 0, Gungrave 0, Polly Pocket 81, Pocoyo 189, Gorilla Tag 878 (fan games, 70-78% likes), Squid Game 17.8k (Squid Game X, crowded: 36 titles), Blue Lock 12.1k (Blue Lock: Rivals; Azure Latch is licensed).

**Demand for the anime ones (AniList popularity, 2026-11-23):** TenSura 477k, JoJo 491k, Fairy Tail 388k, Blue Lock 336k, Kaiju No. 8 294k; Knights of Sidonia 49k, Pop Team Epic 68k. **Fairy Tail and TenSura are each bigger than Blue Lock, and Blue Lock already carries a licensed Top Revisited game (Azure Latch, 10.5k, 97%) plus Blue Lock Farm (4.6k, 98%).** TenSura Season 4 began 2026-04-03 and runs five cours (ANN); Fairy Tail's manga returned for its 20th anniversary in 2026.

## The charts on 2026-11-23

### Top Earning, global phone (EARN)
New games (made since 2026-08-25) in the top 60: Throw Food For Animals #6, **Cameraman Tower Defense #16**, FERAL Animal Survival #21, Break and Steal an Egg #23, BloxNG #40, Kukirin Life #41, Run a Christmas Tree Lot #42, Carolina Leaners #45, Survive Your Ideas #46, 13 Days to Escape #51, Huss Valley #54, Steal a Superpower #57. The rest is old: RIVALS #1, Steal An Egg #2 (made 2026-07-25), Blox Fruits, Dandy's World, Adopt Me, MM2, Brookhaven, 99 Nights, Steal a Brainrot, Anime Adventures, Dress To Impress, King Legacy, Toilet Tower Defense...

### Top Revisited, global phone (LAST)
Only 4 games made in the last 90 days in the top 50: **Jood Piece #7** (One Piece-style grind RPG, 937 CCU), **Cameraman Tower Defense #14**, Superstellar #30, **Throw Food For Animals #34**, **Anime Brawlers Simulator #40**. Tower defense fills a large share of the list: Tower Defense X, Retro TD, Sorcerer TD, Cameraman TD, Toilet Verse TD, Garden TD, Toilet TD, Bathroom Defense, Tower Defense Simulator. **So the LAST chart is TD plus anime plus pets, and Daniel's "TD is saturated" is a crowding fact, not a demand fact.**

### Waves among the 820 charted games made since 2026-08-25
Title-regex grouping (`waves.py`, overlaps allowed, crude):

| Wave | Games | Sum CCU | >5k | Median like | Leaders |
|---|---|---|---|---|---|
| Ragdoll / physics sandbox | 54 | 432k | 20 | 78% | Hyper Realistic Ragdoll 94k, Ragdoll Soccer 65k, BloxNG 46k |
| Throw / cast / shoot-for collection | 18 | 313k | 10 | 94% | Throw Food For Animals 195k, Throw a Seed 30k, Fish for Secret Animals 14.8k |
| Co-op survive / escape journey | 33 | 239k | 11 | 86% | 100 Miles Down the River 55k, Survive Your Ideas 29k, 13 Days to Escape 27k |
| Sports / ragdoll sport | 36 | 212k | 10 | 81% | Ragdoll Soccer 65k, Volley Bomb 25k, Turbo Soccer 25k |
| Vehicle crash / drive | 43 | 194k | 12 | 87% | BloxNG 46k, Can You Pass A Driving Test 19k |
| +1 / evolution | 41 | 181k | 12 | 94% | Ant Evolution 23k, +1 Venom Evolution 17.5k |
| Run / sell / shop business | 26 | 129k | 13 | 92% | Run a Christmas Tree Lot 12.8k, Run a Motel 10k, Prison Tycoon 10k |
| Steal-a | 28 | 113k | 7 | 94% | Break and Steal an Egg 46k, Steal a Superpower 6.3k |
| Minecraft / voxel / kit PvP | 13 | 110k | 7 | 80% | Build Your World 32k, Voxel Wars 28k, Unstable SMP 21k |
| Big job clean / sweep | 14 | 104k | 8 | 91% | Clean The Ballpit 35k, Sweep The Moon 12k |
| Horror / anomaly | 24 | 100k | 8 | 86% | Suzy Says 20k, Cook Pizzas [Anomaly] 14k |
| Card / pack / RNG | 19 | 91k | 8 | 86% | My Little Pony Card Opening 14.7k, Anime Nexus RNG X 9.5k |
| **Anime (new only)** | 23 | 59k | **3** | 94% | Anime Nexus RNG X 9.5k, Anime Brawlers Simulator 7.1k, +1 Anime Speed 5.5k |
| Tower defense (new only) | 10 | 29k | 1 | 96% | Cameraman TD 18.6k |
| Streamer | 2 | 34k | 2 | 85% | Scare Your Favorite Streamer 18k, Be The Biggest Streamer 15.8k |

### Rising vs decaying (vs the 2026-11-19 "New Hits Key", median ratio 1.74x)
Relative to the median (1.00 = grew like the average game):

- **Rising:** 100 Miles Down the River 2.30, Ragdoll Soccer 1.87, Build Your World 1.69, PINKIE PROMISE 1.64, Clean The Ballpit 1.50, Volley Bomb 1.44, KRN: Crosshair 1.40, Hyper Realistic Ragdoll 1.38, BloxNG 1.31, Throw a Seed 1.29, Scare Your Favorite Streamer 1.28, 13 Days to Escape 1.27, Voxel Wars 1.18.
- **Flat:** Criminal Simulator 1.05, Raise A Catboy 1.00, Sweep The Moon 0.87, DONT SPLASH 0.80, Shoot Arrows For Animals 0.76.
- **Decaying:** Realistic Ragdoll MMA 0.71, **Throw Food For Animals 0.62**, Jump for Cases 0.55, +1 Boxing Battle Evolution 0.55, **Ant Evolution 0.52**, Steal a Superpower 0.47, Ragdoll Wars 0.45, **Net a Fish 0.44**, Farm Evolution 0.38, Steal A Pet And Ride It 0.38, **Bike For Egg 0.18, Steal A Balut 0.09**.

Reading: the throw-as-roll predecessor has plateaued and its early copies are falling; steal/egg copies are collapsing; the be-the-creature evolution games are fading. Momentum is in co-op journey/survival, ragdoll sport, Minecraft-likes and big-job games, which are mostly multiplayer.

### Session length and momentum (two snapshots, 13:42 and 14:45 ADT, 63 min)
Session length = average CCU / visits per minute (Little's law). Momentum = today's visit pace x 1440 / lifetime average visits per day (>1 rising, <1 fading). One Monday-afternoon hour in Thanksgiving week, so treat both as rough.

- **Median session across 1,632 games with 300+ CCU: 13.3 min.** By genre: RPG 22.1, Roleplay 15.8, Simulation 14.9, Strategy 13.9, Action 13.2, Survival 12.7, Shooter 11.5, Sports 11.0, Party 10.5, Obby 9.3.
- **Anime and anime-TD titles run long: median 18.3 min (n=83).** Anime Brawlers Simulator **52 min**, Anime Crusaders X 40, Anime Dice 38, King Legacy 36, My Anime Mine 35, Steal an Anime Pack 34, Anime Nexus RNG X 32, Project Slayers 2 32. Long sessions are a ranking signal (playtime, capped at 60 min/day) and they're why anime earns per CCU. Single-show fighters are shorter (STAND OUT 15, Azure Latch 21, Blue Lock: Rivals 15).
- **Fading (momentum < 0.5) among recent 2k+ games:** Break and Steal an Egg 0.38, Steal A Pet And Ride It 0.37, Fake an Egg 0.41, Bike For Egg 0.22, Climb For Animals Eggs 0.32, Hike For Eggs 0.50, Bug Evolution 0.35, Sell Fries [Anomaly] 0.32, DONT SPLASH 0.45, Anime Dice 0.22, +1 Anime Eyes 0.22. **The egg/steal wave and the anomaly wave are past their peak.**
- **Rising fast (momentum > 8) among recent 2k+ games:** Barber Empire 21, Silent Killer Simulator 19, Raise a Baby Family RP 17, Volleyball: Spike Evolved 15, My KPOP Shop 12, Krillion 11, Half Punch 8.8, Chase a Storm 8.6, RoofLine 8.4, Cosmic Incremental 8.2. Mostly young games still in their first spike; several have low likes (60-76%), the usual sign of a spike that won't hold.
- Older anime games are still growing: Anime Crusaders X 14.7, Anime Adventures 3.2, Project Slayers 2 3.6, AoT Revolution 2.3. (STAND OUT shows 71, which almost certainly reflects how its visits are counted, not real growth; ignore it.)


### Like ratios and server size
Recent games with 200+ votes: median like 86% at 0-500 CCU, 85% at 500-2k, 87% at 2-5k, 88% at 5-20k, **90% above 20k**. Top Earning median 92%. Bigger games run smaller servers: max players of 6 or fewer is 12% of the 0-500 tier and 26% of the 5-20k tier.

### Monetization of the new risers (game-passes API, 2026-11-23)
- **Almost no passes:** Throw Food For Animals 2, Break and Steal an Egg 0, Cameraman TD 0, Kaiju Alpha 0, Steal an Anime Pack 0, Steal An Egg 2, 100 Miles Down the River 1, Scare Your Favorite Streamer 2. These earn from developer products.
- **Sandboxes sell content packs:** Hyper Realistic Ragdoll 17 (Everything 699, Vehicle Pack 549, Battle Tank 399); BloxNG 13 cars (Supercar Pack 1299).
- **Anime sims sell luck and capacity:** Anime Brawlers Simulator 15 (Mega Lucky 1119, Multi Open 559, Extra Equip 419, all "30% OFF"); Anime Nexus RNG X 16 (Shiny Hunter 499, Mutation Hunter 399); My Anime Mine (Super Drop Luck 1199); Anime Crusaders X 4 (Shiny Hunter 1299, Display All Units 349); Blue Lock Farm / Jujutsu Farm (Conveyor Auto Buy 799 / 499, 4x Luck).
- **STAND OUT (Top Earning #1 US computer) sells only 6 cosmetic/utility passes** (Private Servers 800, Builder 800, Pogo Stick 250...). Its money is developer products.
- **MLP Card Opening keeps passes tiny** (30-75 R$), matching its younger, mostly female audience.

## Cross-platform signals

- **Steam viral hit to Roblox port, within weeks, works when the fantasy is simple.** Moon Sweepers (Steam, ~763k copies by end of October) became **Sweep The Moon** (made 2026-10-23, 12.2k, 98%, Top Earning #25 on German console, #55 global console). Half Sword became **Half Punch** (made 2026-10-26, 21.5k, Top Revisited #9 on US console, #15 global console). But **Scam With Your Friends** (~658k copies) ports are all under 150 CCU, and **Probably Stolen** (86k concurrent on Steam launch day; cyberpunk shop sim selling drugs and weapons) has one Roblox title at 46. Ports fail when the fantasy needs voice chat or adult themes.
- **Anime this season:** The Apothecary Diaries S3 is the most consistent fall 2026 pick across rankings; TenSura S4 has been airing since April; Fairy Tail celebrates 20 years with a manga return.
- **Kid culture (Bloomberg 2026, Beano Brain 2026):** Labubu and blind boxes, Pokémon cards, LEGO; collecting, trading and displaying is part of play for older kids. Roblox lanes: Labubu 0 real games; Pokémon fan games 1.1k.
- **Gorilla Tag** (in the catalog): 3M MAU and $100M+ revenue (Another Axiom, 2024), but its arm-swing movement is VR-only; its own mobile spin-off drops it. Roblox fan versions sit at 878 CCU, 70-78% likes.

## Directions: what was killed and why

| Idea | Killed because (evidence) |
|---|---|
| Another throw-as-roll ("Throw ___ for ___") | Predecessor plateaued (0.62 relative), copies falling (Net a Fish 0.44); noun-swaps die (vault 11-15: Throw Dice For Anime 78) |
| Any "Steal a ___" | Copies collapsing (Steal A Balut 0.09, Bike For Egg 0.18); Daniel's egg/steal saturation rule |
| +1 / evolution | Decaying (Ant Evolution 0.52, Farm Evolution 0.38); "evolve" titles weak (vault 11-18) |
| Ragdoll / physics anything | Hottest wave, but Daniel banned ragdoll on 11-16; 78% median likes |
| Co-op journey survival (100 Miles style) | Rising fastest, but multiplayer-first and horror-tinged: fails solo-from-empty and no-horror |
| Big-job cleaning | Rising (Ballpit), but it's the chores lane he rejected; Sweep The Moon already ported Moon Sweepers |
| Port of Probably Stolen / Scam With Your Friends | Adult themes; scam ports already flopped (<150) |
| Minecraft-like free build | Rising, but a free sandbox earns ~4 R$ per CCU per day (vault 11-23) |
| Licensed pack opening (MLP style) | Works (14.7k, 99%) but Daniel ruled card/pack games out on 11-18; noted as counter-evidence only |
| Licensed preschool IPs (Pingu, Pocoyo, Oddbods, Maya the Bee) | Roblox Kids audience (5-8) spends little; no evidence of demand on Roblox |
| ULTRAMAN | Strong in China and Southeast Asia, but AniList popularity is tiny in the West and the Roblox lane is 24 CCU; kaiju games cap around 9k (Kaiju Alpha) |
| Gorilla Tag | Its core is VR arm locomotion; fan copies are weak |
| Supa Strikas, Blue Lock | Sports need other players (rule 3); Blue Lock is taken |
| Skibidi Toilet | Licensed, and Cameraman TD proves it (18.6k, Top Earning and Revisited), but it's tower defense |
| Squid Game, Stranger Things, SAW, Blair Witch, The Strangers | Crowded or horror |

## Survivors

Both survivors share one hard gate: **the license.** Daniel has to log in, open "View details" on each license, and read the revenue share, scope and content standards before anything is built. If Kodansha declines a new solo creator, both are dead; an unlicensed "inspired by" version loses the whole point (the legal moat and the fan pull) and should not be built.

### Survivor A: TenSura "eat monsters, become them, build Tempest"
Working title: **That Time I Got Reincarnated as a Slime: Eat to Grow** (short form on the icon: "EAT TO GROW"). Plain, verb-first, uses the show's own name.

- **Concept (one tweet):** you are Rimuru the slime. Swallow monsters to steal their forms, name the monsters you beat so they move into your town, and grow a goblin village into the monster nation of Tempest.
- **Why this one (evidence):** single-show anime wins on Roblox (STAND OUT 43.6k, Azure Latch licensed 10.5k); TenSura's AniList popularity (477k) is above Blue Lock (336k) and level with JoJo (491k); zero TenSura games on Roblox; Season 4 airing in 2026; "be the creature and grow" was Daniel's own pick on 11-18 (Ant Evolution 23k, Kaiju Alpha on Top Earning and Revisited); licensed means copies can't use the noun.
- **First 30 seconds:** you spawn as a small blue slime in a cave. A weak monster wanders past. Hold the button: it gets sucked in with a squash-and-stretch gulp, and the Great Sage voice line pops "Skill acquired". You can now dash like that monster.
- **Core loop (loop fusion):** eat monsters → gain forms and skills → beat a bigger named monster → name it → it moves into Tempest and works → Tempest produces resources while you're away → upgrade buildings and stomach size → reach the next forest zone.
- **The main action changes with progress (his core taste rule):** each eaten form changes how you move and fight. Tempest Wolf form = run and pounce; Black Spider = web grapple; Armor Saurus = heavy body slam; later Ifrit fire. That's new verbs, not bigger numbers.
- **Return engine (4 of 4):** (1) Tempest keeps producing offline and its buildings visibly grow from huts to city; (2) hourly "calamity" bosses (Orc Lord, Charybdis) and weekly festival events; (3) other players visit your Tempest and see your named monsters; optional co-op calamity raids; (4) the Great Sage index of every monster eaten and every character named, with rare variants.
- **Collectible with a face:** the show's named cast (Ranga, Benimaru, Shion, Shuna, Gobta, Souei, Milim...) as residents who work and fight alongside you.
- **Solo from an empty server:** yes, everything is PvE. **Mobile:** joystick plus one big hold-to-eat button plus 2-3 skill buttons. **Map:** one hub plot (your Tempest) plus 3-4 small forest zones; no open world. **Phone cost:** slimes are cheap meshes; named characters and monster rigs are the funded part (Daniel now funds rigs and VFX). Keep NPC counts low per zone.
- **Monetization (who buys what):** the first audience is 16+ (the new-game gate), which is the anime audience. Sell what top anime sims sell: luck (a rare-form chance boost), storage (more residents, a bigger stomach), auto-collect, offline-time cap raises, a "Shiny/Mutation Hunter" style pass, plus developer products for skips and boosts. Price to the country mix once there's data (Vuuk).
- **Risks:** license terms and approval (unknown); Kodansha content standards; Great Sage voice and characters must match the brand; "eat to grow" is a known mechanic (Eat the World 1.4k, Grow a Slime premise flagged taken in round 11), so the license and the form-switching have to carry it.
- **The mechanic alone is NOT proven demand (lane check 2026-11-23):** generic titles are weak. "Eat" best is Eat THE Ice Cream 9.5k (a different fantasy), Eat the World 1.4k; "absorb" 73; "become" best 2.8k (MEDVED); "slime" best 2.8k (Slime Studio sandbox); "isekai" 9. The draw is the show. Single-show anime games on the charts today range from ~4k (Jujutsu Farm, Blue Lock Farm) to 43.6k (STAND OUT), which is the realistic band if the license lands. Daniel's goal is 500+.
- **Kill criteria (before ads):** license declined or the share makes 40 R$/CCU/day unworkable; in a 2-week MVP, players don't voluntarily eat a second monster type within 2 minutes; D1 under 20% after two fix rounds.

EXPLODE: **Yes, if licensed.** Rimuru as a slime eating a monster is the show's own money shot, readable by fans at thumbnail size. Non-fans see "cute slime eats a monster", which still reads. Risk: kids who don't watch the show.
LAST: **Strong on paper.** All four return hooks plus changing verbs plus a named cast is more than any rejected pitch had, and anime collection sims hold players longest on today's charts (median 18.3 min vs 13.3 for all; Anime Brawlers Simulator 52 min). It's unproven until D1 is measured.
EARN: **Good.** Anime audiences spend ~10x a sandbox per CCU (vault 11-23 benchmark), and the 16+ launch audience is the one that spends. The share to Kodansha comes off the top.

### Survivor B: FAIRY TAIL "join the guild, take jobs, learn magic"
Working title: **FAIRY TAIL: Guild Jobs** (icon: the guild mark plus "TAKE A JOB").

- **Concept:** join Fairy Tail, pick jobs off the request board, fight with the magic you learn, and recruit guild members who take jobs for you while you're offline.
- **Why this one (evidence):** zero Fairy Tail games on Roblox; AniList 388k (above Blue Lock); 20th-anniversary manga return in 2026; a perpetual full-game license is listed; the anime-sim format (summon, fight, worlds) is reaching Top Revisited with a 2-month-old game (Anime Brawlers Simulator #40 global phone, #12 Brazil phone, 95%; its audience is mostly Brazil).
- **Core loop:** take a job → fight through a short instanced mission → earn Jewels and magic → recruit a member → send members on timed jobs → upgrade the guild hall → unlock higher-rank jobs (D to S class).
- **The main action changes with progress:** each magic is a new verb. Fire Dragon Slayer = melee and breath; Ice-Make = build walls and bridges mid-fight; Requip = swap weapons; Celestial Spirit keys = summon a spirit.
- **Return engine:** offline jobs by recruited members; guild hall growth you can see; a weekly "Grand Magic Games" leaderboard event; the 12 gold Zodiac keys as the rare chase index.
- **Collectible with a face:** Natsu, Lucy, Gray, Erza, Happy, Wendy, plus the Celestial Spirits.
- **Solo, mobile, map, phone:** same shape as Survivor A (hub guild hall plus small job zones).
- **Risks:** more animation and VFX per magic than Survivor A (funded, but bigger); the anime-sim format is crowded even if the IP isn't; the core verb ("fight with magic") is less distinctive than "eat it and become it".
- **Generic magic is weak demand (lane check 2026-11-23):** "magic" best 2.1k (Elemental Magic Arena, 2v2), "wizard" 407 (Wacky Wizards, once huge), "mage" 89, "job" 377. As with A, the IP is the draw, not the theme.
- **Kill criteria:** same license gate; players must try a second magic in the first session.

EXPLODE: **Yes for fans**, medium for non-fans (fire magic reads, but "guild jobs" doesn't sell itself).
LAST: **Good.** Offline jobs, guild growth, weekly event, key index, changing magics.
EARN: **Good,** for the same audience reason as A. Slightly weaker artifact than A (a guild hall vs a whole nation).

**Ranking: A over B.** A has the stronger single verb ("eat it, become it"), the cheaper base character (a slime), and it fuses Daniel's own wave pick (grow the creature) with his anime interest. B is the backup if TenSura's terms are worse.

## Correction (2026-11-24, after Daniel's pushback): multi-anime games are a healthy lane I underweighted
Daniel: "these anime games don't limit their characters, they pull from different animes, not just one." He's right, and the data from the same pull says so. I framed new anime games as "capped" against single-show hits, but against his 500 CCU goal they're strong. All 39 charted games with "anime" in the title (2026-11-23, sessions and momentum from the two snaps):

| CCU | Likes | Made | Session | Momentum | Game (format) |
|---|---|---|---|---|---|
| 100,025 | 98% | 2025-05 | 40 min | 14.7 | Anime Crusaders X (TD) |
| 72,569 | 92% | 2021-12 | 22 | 3.2 | Anime Adventures (TD) |
| 12,225 | 99% | 2026-08-19 | 35 | 1.25 | My Anime Mine (mining) |
| 12,074 | 96% | 2026-08-14 | 34 | 2.1 | Steal an Anime Pack (steal) |
| 10,674 | 99% | 2026-08-15 | 38 | 0.22 | Anime Dice (dice roll, fading) |
| 9,460 | 94% | 2026-11-02 | 32 | 2.8 | Anime Nexus RNG X (RNG + TD) |
| 7,111 | 95% | 2026-09-29 | **52** | **7.9** | Anime Brawlers Simulator (summon sim) |
| 6,269 | 96% | 2026-07-23 | 39 | 1.8 | Defeat Anime RNG (RNG + waves) |
| 5,466 | 95% | 2026-11-03 | 15 | 3.9 | +1 Anime Speed |
| 3,028 | 96% | 2026-04-25 | 38 | 5.4 | Anime Paradise |

- **10 of 39 are above 5k; 8 of those 10 were made in 2026.** New multi-anime games reach 5-12k, which is 10-24x Daniel's goal, with 94-99% likes and 30-52 minute sessions (all-game median 13.3).
- **Fading formats:** dice (Anime Dice 0.22), +1 Anime Eyes 0.22, Anime Astral Simulator 0.22, Anime Legacy Simulator 0.34, Anime Breaker 0.28. **Rising:** summon sim (Brawlers 7.9), RNG (Nexus 2.8), Anime Paradise 5.4, and the TD giants.
- **Why I'd steered to TenSura:** a license covers one IP, so a licensed game can't mix shows. Multi-anime games use other studios' characters without a license (usually renamed lookalikes). That's a takedown risk I have NOT verified with any case today; it's the trade for the bigger character pool.
- Next step if Daniel goes this way: tear down the real loops of My Anime Mine, Anime Brawlers Simulator, Anime Nexus RNG X and Anime Paradise from gameplay videos (rule: never describe a loop from a blurb), list which "how you get the character" inputs are taken, then pitch a new input. TD and steal-a-pack stay out per his rules.

## What to do next
1. **Daniel:** log in at `create.roblox.com/explore/licenses`, open **That Time I Got Reincarnated As A Slime** and **FAIRY TAIL**, and read "View details" for each (revenue share, license type, content standards, eligibility). That's the only blocker.
2. If the terms work, **apply with a pitch and mockups** (the catalog's process). While waiting, prototype the generic core (hold to eat, form switch, a town plot that earns offline) with placeholder art, so nothing IP-specific is built before approval.
3. **Launch plan from today's evidence:** 2-week MVP; plan the 16+ launch audience; pay the 1,000 R$ publishing fee; ~2 weeks of ads at a 4%+ CTR target; schedule the day-7 event; weekly updates.
4. **Vault upkeep:** Success Formula law 73 needs the 100-play / 16+ / 50k-expedited correction.

## Unverified or missing
- License revenue shares and eligibility (login needed).
- Whether ads can reach under-16 players before evaluation.
- Creator revenue claims (Tizzy, Vuuk, MoseyTube, BruceDevs, Tap, Kradez) are their own dashboards; only Make a Pancake's was read off frames and cross-checked with the API.
- Interviews with Throw Food For Animals, STAND OUT and Steal a Brainrot developers: none found.
- YouTube blocked the transcript API mid-session; ~8 queued videos (Zyonic, Fisch and others) were not read. Two were transcribed locally with Whisper:
  - "How This AI Made Roblox Game Sold For $200K" (2026-04-28, claim): **Spin a Brainrot** was built with "0 coding skills, pure AI", made ~$20k per 72 h, and sold for $200k. Tizzy separately says its dev made ~$250k in 2 months, so two sources agree on the scale. The rest of the video promotes the creator's own idea-scoring tools.
  - Vindooly's "Meet The OWNER Of Roblox Steal An Egg!" (2026-09-09, 1.5M views): the owner (Brock, Australia) plays live with a big YouTuber, shows the rarest pets, gives an admin challenge and leaks the next update. Owner-plus-creator videos are part of the marketing, the same play as Jandel's admin events.
