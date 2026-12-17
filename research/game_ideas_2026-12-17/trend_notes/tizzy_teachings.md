# Tizzy RBLX: complete game design doctrine digest (for a solo dev building a 2 to 3 month cash game)

Scope: 24 YouTube videos by Tizzy RBLX (handle @tizzyrblx, channel id UC-R8bt7KaHYKyJtnuoc1i0w) plus one X post, read through transcript pages (sozai.app, youtubetotranscript.com, prepublish.ai) and the existing vault notes. All revenue, CCU and retention figures are Tizzy's own self-reported claims from auto-generated captions, some of which are garbled; nothing here is audited. Tizzy is a producer/project manager with a paid team (partner and lead dev Gage, programmers Scripted Eli and David, builders, modelers, VFX), not a solo dev, so team-dependent advice is flagged.

Date note: two date sets exist. "Upload" dates come from the vault catalog (`06_Reference/tizzy_catalog.csv`), "page" dates come from sozai.app page metadata. They often disagree by weeks; the sozai dates look like transcription dates, not upload dates (for example the $44k video's page date of Oct 22 is after the Oct 17 page date of a video that refers back to it). Treat both as approximate (inferred).

## Q0. Which videos exist, and what does each one teach?

### Takeaway
24 videos were found and read (transcript or prior vault transcript summary), spanning May to December 2026, plus one X post. The three newest (Oct to Dec 2026) shift his doctrine: sims die in about a month, so he now uses cheap sims as cash engines to fund fewer, higher-quality games, and he picks ideas from search-volume and theme data on roterminal.co.

### Cited Findings
Newest first. Each row: title, upload date (catalog) / page date, video id, transcript link, core teachings and numbers.

1. **"5 Ways to Steal Viral Roblox Game Ideas (Before They Blow Up)"**, about 2026-12-11, id UB1Pv-mw7jc, https://www.youtube.com/watch?v=UB1Pv-mw7jc. Date from a third-party issue page ([GitHub issue](https://github.com/derekburnz/Clean-a-Cat/issues/3087)). Transcript: [youtubetotranscript](https://youtubetotranscript.com/transcript?v=UB1Pv-mw7jc).
   - "Infinite game ideas, execution is king": ideas are not the bottleneck ([transcript](https://youtubetotranscript.com/transcript?v=UB1Pv-mw7jc)).
   - Method 1, search volume: roterminal.co "Most searched" list; example keyword "in this town" at nearly 1M searches; skip branded keywords (MM2, Adopt Me); type the keyword into Roblox search and read autosuggest ("in this town horror", "in this town maker"); he targets keywords with 500K+ searches and admits the tool's accuracy is uncertain and trends fade fast ([transcript](https://youtubetotranscript.com/transcript?v=UB1Pv-mw7jc)).
   - Method 2, itch.io: Steam devs prototype loop and fantasy on itch.io first; filter by genre, sort "new and popular"; example "Clean the Carpet" browser game, whose Roblox version had about 31M visits after an April post; pipeline is itch.io to Steam to wishlists, so catch ideas before Steam copies ([transcript](https://youtubetotranscript.com/transcript?v=UB1Pv-mw7jc)).
   - Method 3, top themes on roterminal (example pirates: action RPG, survival, incremental sim exist; idea pirate PvP); some devs have strong packaging and weak stats, others strong retention and weak positioning, both are openings ([transcript](https://youtubetotranscript.com/transcript?v=UB1Pv-mw7jc)).
   - Method 4, low competition high demand genre: roterminal "Top game types > Rising" showed PvE shooter at about 900K with only about 771 games; example "Be a Sniper"; ask ChatGPT for PvE ideas from action movies ("Be a Helicopter Gunner", "Be a Gunship Pilot") ([transcript](https://youtubetotranscript.com/transcript?v=UB1Pv-mw7jc)).
   - Method 5, proven mechanic in a new structure: a "+1" spider-arm game (about 65M visits) mechanic moved into a steal progression peaked around 150K CCU; "fling things at people" games (about 3.8B visits) turned PvP as Fling Arena, about 2.2K CCU peak, roughly $10K/month (his rough figure) ([transcript](https://youtubetotranscript.com/transcript?v=UB1Pv-mw7jc)).
   - Runs live game reviews Saturdays 7:00 PM ET in his Discord ([transcript](https://youtubetotranscript.com/transcript?v=UB1Pv-mw7jc)).

2. **"I Made 4 Viral Roblox Games in a Row (The Harsh Truth)"** (also titled "...Nobody Tells You This"), page date 2026-11-29, id mNIV-kOU20w, https://www.youtube.com/watch?v=mNIV-kOU20w. Transcripts: [sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/), [youtubetotranscript](https://youtubetotranscript.com/transcript?v=mNIV-kOU20w). Boats Go Boom post-mortem.
   - About 6 months dev from May, 5 to 6 versions, about $20,000 spent, peak about 6K CCU, now "cooked"; D1 started strong then fell, D7 poor ([sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/)).
   - Bounce cut from about 20% to about 10% via store page changes; optimization raised FPS 3 to 4x; about 80% mobile ([sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/)).
   - Failure causes: slow shipping plus echo-chamber praise from friends; feature bloat ("floating Bedwars": boat stealing, motors, FPS, melee, grapple, weather, repair, teleport, loadouts, motor HP); muddy win condition (a tester needed 15 minutes to understand how to win); tried to serve FPS sweats, builders (20 to 30%) and physics-destruction casuals at once ([sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/)).
   - "A game for everyone is a game for no one." Rule of One: one ideal player, one novel core mechanic, one core emotion. Pick one reference game and one player type in it (Doomspire Brick Battles, about 1B visits, movement-tech video near 500K views; Grapple Sniper Arena). Simulate the ideal player with an AI chatbot for yes/no feature checks ([sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/)).

3. **"Roblox Game Design Explained Like You're 5 Yrs Old"**, upload 2026-09-23 / page 2026-11-10, id CRCcsYEB_6A. Transcripts: [sozai](https://sozai.app/transcript/roblox-game-design-explained-simply/), [prepublish](https://prepublish.ai/youtube-transcript/CRCcsYEB_6A).
   - Building blocks: fantasy (the primary verb), unique mechanic (the foundation), core loop ("leave base, get thing"), RNG timing (before vs after acquisition), level design (linear vs open), tension (time pressure, chaser, PvP, FOMO/scarcity), tension release (safe zone vs compressed cycle), progression (faster, stronger, collect) ([sozai](https://sozai.app/transcript/roblox-game-design-explained-simply/)).
   - Teardowns: Ride a Pet (exploration, about 40% changed from Steal an Egg), Kick a Lucky Block (tap skill check, survives thanks to its live-ops team), Steal an Egg (5-minute stock refresh borrowed from Grow a Garden, applied to world eggs, plus PvP), Escape Tsunami for Brainrots ("pressure valve" troughs), Dig and Clean (cleaning mechanic carries it), Surf and Rescue (predicted to blow up, likely female audience), his Raise Anomaly (feeding mechanic on top of egg restock) ([sozai](https://sozai.app/transcript/roblox-game-design-explained-simply/)).
   - Change about 20% of a reference game, focused on fantasy and unique mechanic, for roughly 1K to 5K, maybe 10K CCU; 100K needs stacked innovations (about 40% changed) ([sozai](https://sozai.app/transcript/roblox-game-design-explained-simply/)).

4. **"I made ANOTHER $44,052/mo roblox game (3rd one in a row)"**, upload 2026-09-14 / page 2026-10-22, id E_tVm3bc5Xo. Transcripts: [sozai](https://sozai.app/transcript/roblox-game-earnings-third-in-row/), [prepublish](https://prepublish.ai/youtube-transcript/E_tVm3bc5Xo).
   - About 1.2M Robux in 72 hours (conservative, 18+ revenue significant); 500K Robux on a Sunday; audience about 30% US, US 18+ about 25% ([sozai](https://sozai.app/transcript/roblox-game-earnings-third-in-row/)).
   - Game 3 designed and project-managed by him from scratch with a hired team (lead programmer Scripted Eli, level designer Fall Too Deep) ([sozai](https://sozai.app/transcript/roblox-game-earnings-third-in-row/)).
   - Mindset video: discipline over motivation, pay people on time, keep your word, don't blame the algorithm, ad costs or saturation; "Roblox is not too saturated" ([sozai](https://sozai.app/transcript/roblox-game-earnings-third-in-row/)).

5. **"I Made 3 Viral Roblox Games in a Row (Here's What I Wish I Knew Sooner)"**, page 2026-10-17, id _JyiKfNNqls (id from vault note `2026-12-03 - Video Studies (Game Design, Marketing and AI Tools).md`). Transcript: [sozai](https://sozai.app/transcript/made-3-viral-roblox-games/). Raise Anomaly post-mortem; the most useful video for monetization and lifecycle.
   - Raise Anomaly: all-time peak about 20K CCU during admin abuse; about 235 CCU at recording, "pretty much dead", about a month after going viral ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
   - The title's $44K/month overstated by about $10 to 12K after DevEx rates ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
   - D1 at launch about 6 to 8%, after onboarding overhaul peaked about 16%; only about 60% bought the first treadmill and 26% upgraded the plot ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
   - 5 R$ speed tier sold about 61,000 units; 1,000 R$ Locust with 1,000 stock was #2 product over 29 days; whale products took ARPDAU from about 0.9 to 1.0 up to about 2.0 ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
   - "Sim games survive only about a month"; moving to fewer passion projects funded by sim revenue ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).

6. **"How I Keep My $131,230/mo Roblox Game Alive (Live Ops Tutorial)"**, upload 2026-08-05 / page 2026-08-10, id TVdqb9O0RMw. Transcripts: [sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/), [prepublish](https://prepublish.ai/youtube-transcript/TVdqb9O0RMw).
   - Patches daily, updates weekly moving to biweekly; Saturday-to-Saturday weekly cycle; 8 to 10 core playtesters; about 21K CCU on screen ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)). Details under Q7.

7. **"I Found 5 Things That Guarantee a Viral Roblox Game"**, upload 2026-07-28 / page 2026-08-06, id FnsIL4zPCQg. Transcripts: [sozai](https://sozai.app/transcript/viral-roblox-game-guarantee-five-things/), [prepublish](https://prepublish.ai/youtube-transcript/FnsIL4zPCQg).
   - Five: clickable core fantasy, onboarding with emotional investment, socialisation (10x more fun with friends), simple mechanics with depth, clippable moments plus community ([sozai](https://sozai.app/transcript/viral-roblox-game-guarantee-five-things/)).
   - Build a Base and Steal first-session retention 95% at 30 s, 87% at 1 min, 65% at 5 min; Discord members report 20 to 30%; 7 to 9 tutorial versions ([sozai](https://sozai.app/transcript/viral-roblox-game-guarantee-five-things/)).

8. **"My Roblox Game Makes $119,300/mo (38K CCU, here's how)"**, upload 2026-07-20 / page 2026-08-06, id LZOohZHsJus. Transcripts: [sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/), [prepublish](https://prepublish.ai/youtube-transcript/LZOohZHsJus).
   - 3.4M Robux in 72 hours, peak 38K CCU on a Saturday; 80% idea and execution, 20% data optimisation; talent acquisition is the bottleneck; "simple scales, fancy fails"; about 30% console players ([sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/)).
   - Flops and costs: a $4,000 Upwork reskin of a trending game flopped; a $600 bought template reached 100 CCU; Farmer Die cost about $12,000 (two staff at $1,500/month each), peaked 1.8K CCU, 3.7M visits, about $3K earned, unprofitable ([sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/)).

9. **"I Made ANOTHER $25,070/mo Roblox Game (13.1k CCU)"**, upload 2026-07-13 / page 2026-07-15, id nggNvUILQ1I. Transcripts: [sozai](https://sozai.app/transcript/made-25070-month-roblox-game/), [prepublish](https://prepublish.ai/youtube-transcript/nggNvUILQ1I).
   - 1K to 13.2K CCU in a week; 42 min average playtime; D1 about 31% from search, 27% from friends; payer conversion 0.3% to 0.75% after rare pets flashed on roll 1 and pets moved to cash with Robux fallback; auto-roll and roll-speed upgrade removed because some kids reached endgame in about 3 hours; 9 tutorials in week 1 ([sozai](https://sozai.app/transcript/made-25070-month-roblox-game/)).

10. **"My Roblox game makes $28,910/mo, here's what I learned..."**, upload 2026-07-06 / page 2026-08-03, id EZzztgpSaTU. Transcripts: [sozai](https://sozai.app/transcript/roblox-game-earnings-lessons/), [prepublish](https://prepublish.ai/youtube-transcript/EZzztgpSaTU).
    - Hack a Business $963/day; bounce 21% to 15% took CCU from 2.5K to 4.5K and roughly doubled impressions; two ad campaigns of 25 thumbnails each; started Roblox Sept 2025 ([sozai](https://sozai.app/transcript/roblox-game-earnings-lessons/)).

11. **"How I Make My Roblox Games Go Viral Everytime"**, upload 2026-06-29, id 4ms4cp2mrtM. Transcripts: [sozai](https://sozai.app/transcript/make-roblox-games-go-viral/index.md), [prepublish](https://prepublish.ai/youtube-transcript/4ms4cp2mrtM).
    - Off-platform demand (Totally Secure Airport 200K Steam wishlists; Mecha Chameleon 10M Steam sales and 55K CCU on Roblox); reuse trained mechanics (Grow a Garden HUD, Steal a Brainrot laser doors) but not one for one; buy 1 / buy max / buy 100 after testers spent 10 minutes on one stat; "80% of Roblox players" on phones ([sozai](https://sozai.app/transcript/make-roblox-games-go-viral/index.md)).

12. **"How I Make High Quality Roblox Thumbnails with AI"**, upload 2026-06-24 / page 2026-08-23, id az7em1IoBhA. Transcripts: [sozai](https://sozai.app/transcript/make-high-quality-roblox-thumbnails-ai/), [prepublish](https://prepublish.ai/youtube-transcript/az7em1IoBhA). Details under Q3.

13. **"BIG UPDATE! New Roblox Algorithm Changes June 2026"**, upload 2026-06-20, id pu2o80prNV8. Transcripts: [sozai](https://sozai.app/transcript/roblox-algorithm-changes-june-2026/index.md), [prepublish](https://prepublish.ai/youtube-transcript/pu2o80prNV8).
    - Bounce (under 60 s and 61 to 180 s) is a negative signal, his game about 20%; tutorial completion 77% overall but about 30% on console until a bug fix; "Clickbait is cooked"; Hack a Business takes about 2.5 hours to finish, so a big content update for D7/D28 ([sozai](https://sozai.app/transcript/roblox-algorithm-changes-june-2026/index.md)).

14. **"Roblox Game Monetization Explained Like You're 5"**, upload 2026-06-15 / page 2026-08-10, id zoz3PSMqets. Transcripts: [sozai](https://sozai.app/transcript/roblox-game-monetization-explained/), [prepublish](https://prepublish.ai/youtube-transcript/zoz3PSMqets). Details under Q6.

15. **"How to Improve Your Roblox Game Stats FAST"**, upload 2026-06-10 / page 2026-08-23, id HFcegpPPvpI. Transcripts: [sozai](https://sozai.app/transcript/improve-roblox-game-stats-fast/), [prepublish](https://prepublish.ai/youtube-transcript/HFcegpPPvpI).
    - Stat-to-fix map (playtime, D1, D7, payer conversion, ARPPU, QPTR); D7 levers include "admin abuses and events"; Hack a Business relaunch at about 1K CCU and $6K/month within two weeks ([sozai](https://sozai.app/transcript/improve-roblox-game-stats-fast/)).

16. **"The #1 Reason Nobody Finds Your Roblox Game (How To Get Players)"**, upload 2026-06-06, id dUmh6GAvJ-E. Transcript: [prepublish](https://prepublish.ai/youtube-transcript/dUmh6GAvJ-E), [sozai](https://sozai.app/transcript/reason-nobody-finds-roblox-game/). Not re-read this session; from vault notes.
    - Blue ocean (first to market) to red ocean (clones) to survivors that mutate title and thumbnail; "Don't Steal the Bobo" survived the "Don't Wake the" wave by changing title and thumbnail first; purple ocean = high demand plus poor execution (ice fishing, cage fishing vs generic fishing); Emergency Response Roleplay serves adults no other platform serves (vault `2026-12-03 - Video Studies (Game Design, Marketing and AI Tools).md`, citing [prepublish](https://prepublish.ai/youtube-transcript/dUmh6GAvJ-E)).

17. **"Roblox's 500 Highly Engaged Players Update Explained Like You're 5"**, upload 2026-06-01, id Rkgbcv6omPg. Transcript: [prepublish](https://prepublish.ai/youtube-transcript/Rkgbcv6omPg). Historical; the threshold has since changed (vault notes record 250 then 100 in November 2026), so do not use its number.

18. **"Only the top 1% of Roblox developers know this..."**, upload 2026-05-29, id 0pMW1T0rdUI. Transcript: [prepublish](https://prepublish.ai/youtube-transcript/0pMW1T0rdUI), [sozai](https://sozai.app/transcript/top-1-percent-roblox-developers-know/). Game design is a skill separate from scripting/modelling; study why a game is replayed (vault atlas entry 15).

19. **"How to pump out high quality Roblox games FAST"**, upload 2026-05-26 / page 2026-08-23, id 7tYPvXYlif8. Transcripts: [sozai](https://sozai.app/transcript/pump-high-quality-roblox-games-fast/), [prepublish](https://prepublish.ai/youtube-transcript/7tYPvXYlif8). Details under Q10.

20. **"Roblox Sponsored Ads Explained Like You're 5 Years Old"**, upload 2026-05-23 / page 2026-08-24, id owMnhg3fn_M. Transcripts: [sozai](https://sozai.app/transcript/roblox-sponsored-ads-explained/), [prepublish](https://prepublish.ai/youtube-transcript/owMnhg3fn_M). Details under Q8.

21. **"I paid a top dev $300 to teach me how he finds Roblox game ideas..."**, upload 2026-05-19, id 8q6kdFVL_fY. Transcripts: [prepublish](https://prepublish.ai/youtube-transcript/8q6kdFVL_fY), [sozai](https://sozai.app/transcript/paid-top-dev-roblox-game-ideas/). Cole's checklist: "has this been done outside Roblox and worked?"; Flash portals (CrazyGames favourite because Unity games are already 3D), about 200,000 votes as a rough demand bar, TikTok challenges as most untapped (Bomb Click about 260M visits), Game Pass titles "dummied down", app stores (My Singing Monsters to My Singing Brainrot about 300M visits), Minecraft minigames, Garry's Mod (prop hunt to Hide or Die) (summarised in `/home/user/research_notes/Roblox ideas for 500 to 1k CCU/videos_guides_and_case_studies.md` V1, and vault 12-03 note).

22. **"The Roblox Algorithm Explained Like You're 5 Years Old"**, upload 2026-05-16, id inWzxY26NXo. Transcript: [prepublish](https://prepublish.ai/youtube-transcript/inWzxY26NXo), [sozai](https://sozai.app/transcript/roblox-algorithm-explained-kids/). Historical model of discovery; superseded by the June update video (vault atlas entry 19).

23. **"This AI-Made Roblox Game is PRINTING Money (Steal His Strategy)"**, upload 2026-05-13 / page 2026-08-24, id RQe-MLgY_Zc. Transcripts: [sozai](https://sozai.app/transcript/ai-made-roblox-game-printing-money/), [prepublish](https://prepublish.ai/youtube-transcript/RQe-MLgY_Zc).
    - Carpet Cleaning: about 7.2M visits, peak about 10K CCU, later 3K to 4K, about 40K Robux/day (about $140/day, about $4K/month); Age Test quiz: one developer product, about 7K Robux/day (about $800/month), built in hours to a day; trackers underreport (one dev listed at about 100K earned about 200K) ([sozai](https://sozai.app/transcript/ai-made-roblox-game-printing-money/)).
    - AI-suitable game criteria: low dev time, high demand and low competition, proof a vibe-coded game already works in that genre; start with quiz, clicker, simulator ([sozai](https://sozai.app/transcript/ai-made-roblox-game-printing-money/)).

24. **"How to find AND STEAL Roblox game ideas before they blow up!"**, upload 2026-05-11 / page 2026-08-06, id BNdHkeKRUdE. Transcripts: [sozai](https://sozai.app/transcript/find-steal-roblox-game-ideas/), [prepublish](https://prepublish.ai/youtube-transcript/BNdHkeKRUdE). Details under Q1 and Q9.

25. **X post** (user-supplied, recorded in vault `2026-12-05 - Low-Budget Roblox Short-Run Idea Screen.md`): https://x.com/TizzzyRBLX/status/2128947769528488142. Thesis that games are aging faster and off-platform short-form distribution will become mandatory. Not re-fetched this session.

### Inferences
- The Oct to Dec 2026 videos (rows 1 to 5) are the most relevant to Daniel: they contain the lifecycle numbers, the admin abuse peak, the monetization post-mortem and the roterminal-based idea method (inferred).
- Videos 16 to 22 are older and partly superseded (algorithm and 500-player gate details) (inferred).

### Gaps
- Upload dates are uncertain (two conflicting date sources; YouTube channel page and RSS feed were not readable: the RSS feed was refused as robots-disallowed).
- Video AE9h4cXEawU (listed in the vault as an unknown blocked video) could not be fetched; its identity is unknown. Video -PoyiiGhoNo turned out to be MoseyTube77, not Tizzy ([youtubetotranscript](https://youtubetotranscript.com/transcript?v=-PoyiiGhoNo)).
- Prepublish has paused new transcripts, so videos after about October 2026 can only be read through sozai or youtubetotranscript.
- Shorts and any videos not indexed on sozai were not found.

## Q1. How does he find ideas and see where trends are going?

### Takeaway
He never invents from scratch: he looks for demand that is proven but under-served, either off Roblox (itch.io, Steam, Flash portals, TikTok, app stores, Game Pass, Minecraft/Garry's Mod) or on Roblox (search volume, rising genre types with few games, small neglected games with high CCU per visit), then changes about 20% (fantasy plus unique mechanic). He warns that reskinning a current front-page hit dies within a month.

### Cited Findings
- Sort RoTrends "top moving games" by visits descending and look for high CCU relative to visits; set a 90-day chart; prefer games created this month; time it "like a stock trade", before the peak; check how often the dev updates ([sozai](https://sozai.app/transcript/find-steal-roblox-game-ideas/)).
- Good targets: recent, easy to build (obbies easiest, sims, tycoons), dev not updating, many bug complaints that are quick fixes, a proven loop with an under-served player base ([sozai](https://sozai.app/transcript/find-steal-roblox-game-ideas/)).
- Play the target for about 2 hours, not 10 minutes; check what brings players back on D1 and D7, then monetization, then bugs and feedback ([sozai](https://sozai.app/transcript/find-steal-roblox-game-ideas/)).
- "Copying a big front-page game will probably die in under a month"; modded games die quickly; new devs should aim for a first steady win, not a breakout ([sozai](https://sozai.app/transcript/find-steal-roblox-game-ideas/)).
- December method: roterminal.co "Most searched" keywords at 500K+ searches, Roblox autosuggest, "Top themes", "Top game types > Rising" (PvE shooter about 900K with about 771 games), itch.io "new and popular", and moving a proven mechanic into a new progression structure ([youtubetotranscript](https://youtubetotranscript.com/transcript?v=UB1Pv-mw7jc)).
- Off-platform demand signals: play counts, votes (about 200K as a rough bar), big YouTuber coverage, "where can I play this" comments ([prepublish V1](https://prepublish.ai/youtube-transcript/8q6kdFVL_fY)); Steam wishlists (200K for Totally Secure Airport) ([sozai](https://sozai.app/transcript/make-roblox-games-go-viral/index.md)).
- Gap check on Roblox: sort a theme by visits; airport games were roleplay with no action game; a firefighter game held about 1K CCU for years, read as an opening ([sozai](https://sozai.app/transcript/make-roblox-games-go-viral/index.md)).
- Change about 20% (fantasy and unique mechanic) for 1K to 5K, maybe 10K CCU; about 40% stacked changes for 100K ([sozai](https://sozai.app/transcript/roblox-game-design-explained-simply/)).
- Market phases: blue ocean, then red ocean of clones, survivors mutate title and thumbnail; purple ocean = high demand plus poor execution (vault 12-03 note citing [prepublish](https://prepublish.ai/youtube-transcript/dUmh6GAvJ-E)).
- His own called shots: My Giant Sandwich called at about 200 CCU, later about 16K to 20K; an airport game called at about 50 CCU, later about 30K ([sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/)).
- Rule of One: pick one reference game and one player type, study why they engage and what else they play ([sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/)); competitor research also via core Discord members' server tags and asking core players what they used to play (found Base Raiders, a dead 2018 game) ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)).

### Inferences
- Tizzy and Daniel now share the same tool (roterminal.co), so his December method can be run directly against Daniel's chart habit (inferred).
- "Seeing the future" in his method means catching rising demand plus a gap 2 to 6 weeks before the clone wave: rising CCU per visit, recent creation date, under-served genre count, and off-platform pipelines (itch.io to Steam) that lead Roblox (inferred).

### Gaps
- He gives no hit rate for his called shots; only successes are cited.

## Q2. The player fantasy and the "bedtime" / clickable test

### Takeaway
The fantasy is the primary verb plus world, and it must be "clickable": what a 7-year-old imagines while falling asleep, so crazy you think about it after scrolling past. One ideal player and one core emotion, readable in one sentence.

### Cited Findings
- Clickable idea / core fantasy: "what is a 7-year-old imagining when falling asleep?" (Animal Hospital, Fly to Space, Toy Story analogy); MrBeast's principle of an idea so crazy you think about it after scrolling (vault 12-03 note citing [prepublish](https://prepublish.ai/youtube-transcript/FnsIL4zPCQg); [sozai](https://sozai.app/transcript/viral-roblox-game-guarantee-five-things/)).
- Fantasy = primary verb ("steal", "escape", "kick"); the verb carries the fantasy more than world-building ([sozai](https://sozai.app/transcript/roblox-game-design-explained-simply/)).
- Explain the game in one sentence; majority of players described as about nine years old; mass-market appeal and demand for the fantasy are part of the 80% ([sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/)).
- Rule of One: one ideal player, one novel core mechanic, one core emotion; "a game for everyone is a game for no one" ([sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/)).
- Fantasy choice shifts audience: Surf and Rescue's "saving animals" could draw a female-dominated audience; Raise Anomaly had about 50% female players at peak ([sozai design](https://sozai.app/transcript/roblox-game-design-explained-simply/); [sozai 3 viral](https://sozai.app/transcript/made-3-viral-roblox-games/)).
- Define the core fantasy before running ads or even building; keyword-research the title; aim for a clear fantasy with an implied challenge ([sozai ads](https://sozai.app/transcript/roblox-sponsored-ads-explained/)).
- Adult niches: Emergency Response Roleplay has adult first responders because no other platform serves that fantasy (vault 12-03 note citing [prepublish](https://prepublish.ai/youtube-transcript/dUmh6GAvJ-E)).

### Inferences
- A good test for Daniel: say the title aloud to a kid; if they can describe what they would do in the first 10 seconds and want it, it passes (inferred).

### Gaps
- No numeric test of clickability beyond CTR/QPTR.

## Q3. Thumbnails, titles and packaging

### Takeaway
Packaging must promise exactly what the first 30 to 60 seconds deliver ("clickbait is cooked"). Test volume wins: 10 to 25 thumbnails per ad campaign and 2 to 3 new ones a week, made with AI in 10 to 15 minutes each.

### Cited Findings
- Research: on creatorexchange.io filter all games, sort by visits, search your verb keyword, study top thumbnails' recurring objects; preview with qptr.io on mobile, desktop, console, search and charts (mobile matters most) ([sozai](https://sozai.app/transcript/make-high-quality-roblox-thumbnails-ai/)).
- Composition: simple background, 1 to 2 characters (sometimes 3), large exaggerated faces, high contrast, remove clutter, text never covers the subject, huge readable logos; concepts to test: before/after (noob vs pro), first-person "be a [role]", two-character scene, one character plus clear action ([sozai](https://sozai.app/transcript/make-high-quality-roblox-thumbnails-ai/)).
- Thumbnail gives context to the title; tease the unique mechanic in text; borrow proven text formats ("Level 1" vs "Level 999"); best thumbnail got 60M impressions, built from research on a 62M-visit hacker game ([sozai](https://sozai.app/transcript/make-high-quality-roblox-thumbnails-ai/)).
- QPTR falls as impressions grow, so refresh; test at least 2 to 3 thumbnails per week ([sozai](https://sozai.app/transcript/make-high-quality-roblox-thumbnails-ai/)).
- Ads: launch at least 10, ideally about 20 thumbnails ([sozai ads](https://sozai.app/transcript/roblox-sponsored-ads-explained/)); he ran two campaigns of 25 each and no hired artist beat his AI thumbnails' CTR or PTR ([sozai](https://sozai.app/transcript/roblox-game-earnings-lessons/)).
- Title and thumbnail must match the first 60 seconds, "Clickbait is cooked"; reuse best thumbnails on the detail page and describe gameplay ([sozai](https://sozai.app/transcript/roblox-algorithm-changes-june-2026/index.md)).
- Misleading packaging cost him: Raise Anomaly's steal-the-egg title caused the biggest funnel drop ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)); Boats Go Boom's FPS framing attracted the wrong players, and store page changes cut bounce 20% to 10% ([sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/)).

### Inferences
- For a solo dev, AI thumbnails are the one place Tizzy's team advantage disappears; Daniel can match his test volume (inferred).

### Gaps
- He gives no target CTR beyond the 1.54% "terrible" to 3.27% example.

## Q4. First 30 seconds and bounce rate

### Takeaway
Confirm the title's promise within 30 seconds, lead with the most engaging mechanic, teach one thing at a time by doing, and track every tutorial step by device. Bounce reductions of 5 to 10 points were his biggest single CCU lever.

### Cited Findings
- Bounce 21% to 15% took Hack a Business from 2.5K to 4.5K CCU and roughly doubled impressions ([sozai](https://sozai.app/transcript/roblox-game-earnings-lessons/)); a cutscene took it from about 22% to 15 to 16% ([sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/)).
- First 30 seconds must confirm the title promise; avoid long cutscenes ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)). Note the tension: elsewhere he credits a stakes cutscene (pet stolen before tutorial) ([sozai](https://sozai.app/transcript/viral-roblox-game-guarantee-five-things/)).
- Build a Base and Steal: 9 tutorial versions, one most days in week 1; lead with building within about 10 seconds; first step "lock your base" signals PvP without text; ends on "buy a bat"; text tutorials ineffective ([sozai](https://sozai.app/transcript/made-25070-month-roblox-game/)).
- Retention targets from his game: 95% at 30 s, 87% at 1 min, 65% at 5 min; tutorial completion alone is a weak metric ([sozai](https://sozai.app/transcript/viral-roblox-game-guarantee-five-things/)).
- Raise Anomaly funnel: Join, Steal Egg, Safe Zone, Return to Plot, Equip, Place, Hatch; fixes: auto-equip, 3 pre-stocked hamburgers, food shop taught only when food runs out, first feed makes the anomaly about 5x bigger ("wow"), contextual tutorials at 1K cash and at first full plot, no stacked purchase instructions, keep the first 90 seconds frictionless; D1 6 to 8% to about 16% ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
- Progression wall at minutes 5 to 10 was missed because he tested on a progressed main account, not a fresh alt; paid testers (1,000 to 2,000 R$ each, 2 to 3 testers) grind 3 hours and log timestamps ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
- Segment by device: tutorial completion 77% overall, about 30% on console until a console bug was fixed ([sozai](https://sozai.app/transcript/roblox-algorithm-changes-june-2026/index.md)); about 30% of Build a Base and Steal players on console, fix raised D1 ([sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/)).
- Watch tiny unpromoted YouTube videos (10 to 15 views, kids' iPad recordings) to see where new players get stuck ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)).
- Win condition must be readable without a long tutorial (Boats Go Boom tester needed 15 minutes) ([sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/)).

### Inferences
- For Daniel: instrument funnel events from day one and plan 5 to 9 tutorial iterations in launch week; it is cheap solo work with the highest proven payoff (inferred).

### Gaps
- Bounce targets are his game's figures, not genre benchmarks.

## Q5. Core loop

### Takeaway
A simple, readable loop ("leave base, get thing") with depth coming from tension (PvP, chasers, scarcity), level geometry and collection, not from extra systems. "Simple scales, fancy fails."

### Cited Findings
- Core loop "leave base, get thing" appears in all the brainrot-era hits; differentiation comes from RNG timing, level design, tension and release ([sozai](https://sozai.app/transcript/roblox-game-design-explained-simply/)).
- Simple mechanics with depth; "simple scales, fancy fails"; curiosity hook to return tomorrow; social flex; clippable moments ([sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/)).
- PvP means sessions are never "solved", unlike PvE builders players master quickly; center island with climbable vines for juking; map shrunk because a big water map slowed play ([sozai](https://sozai.app/transcript/made-25070-month-roblox-game/)).
- Low playtime means the loop isn't satisfying: add sound and visual effect to every action (sound plus camera shake on pickaxe hit); new-user drop-off at about 2:30 was the evidence ([sozai](https://sozai.app/transcript/improve-roblox-game-stats-fast/)).
- Sunk cost: build emotional investment in progress (a base built for hours) ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)).
- Remove friction: buy 1 / buy max / buy 100; small frictions are "death by a thousand cuts" ([sozai](https://sozai.app/transcript/make-roblox-games-go-viral/index.md)).
- Feature bloat killed Boats Go Boom ([sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/)).
- Protect pacing: auto-roll removed because players hit endgame in about 3 hours ([sozai](https://sozai.app/transcript/made-25070-month-roblox-game/)).

### Inferences
- For a 2 to 3 month game, the loop must hold about 2.5+ hours of content at launch with a clear plan for weekly content drops (Hack a Business's 2.5-hour completion triggered a big update) ([sozai](https://sozai.app/transcript/roblox-algorithm-changes-june-2026/index.md)) (inferred).

### Gaps
- No guidance on solo PvE loops without PvP beyond feedback juice and collection.

## Q6. Monetization: what to sell, prices, when to prompt

### Takeaway
Repeatable developer products that solve a felt pain (grind, theft while AFK, missing offline gains) outsell passes; stack very cheap entry tiers (5 R$, 9 R$) to break the first purchase, add whale tiers and real limited-stock items early, and place prompts at high-traffic points and at the moment of need. Never sell what breaks the economy (auto-collect, cash packs, over-strong items).

### Cited Findings
- Speed product: original best seller +10 speed; added +30 and +100 (whale), +100 became top seller for a time ([sozai](https://sozai.app/transcript/roblox-game-monetization-explained/)).
- 24-hour base lock consumable became top seller within two days; moved to the base entrance where foot traffic is highest ("POI"); free lock moved elsewhere ([sozai](https://sozai.app/transcript/roblox-game-monetization-explained/)).
- 2x offline earnings as a 19 R$ consumable offered at the collection point; converted from a planned game pass because consumables raise "7-day spend days per user" ([sozai](https://sozai.app/transcript/roblox-game-monetization-explained/)); it "drastically" raised conversion ([sozai](https://sozai.app/transcript/improve-roblox-game-stats-fast/)).
- Limited-stock status items (RGB antennas, RGB servers, 100 and 150 units) were best sellers in their category ([sozai](https://sozai.app/transcript/roblox-game-monetization-explained/)).
- Insufficient-funds escalation: first two failed buys show an error, the third opens the cash shop, about 3 to 5 times per session; three purchase pathways (HUD shop, plus icon, error popup) ([sozai](https://sozai.app/transcript/roblox-game-monetization-explained/)).
- Revenue rose about 3x (about $6K to about $15K/month run rate) after CCU more than doubled; products should feel "must-have, not nice to have"; auto-collect pass rejected because it could "wreck the entire economy"; revert any product that raises revenue but hurts D1, D7 or session time; check product sales over 7 and 28 days ([sozai](https://sozai.app/transcript/roblox-game-monetization-explained/)).
- Raise Anomaly: speed Tier 1 at 5 R$ sold about 61,000 units, tiers stacked to about Tier 12 at 9 R$ and up; "lose money on the first purchase, earn on later ones"; 1,000 R$ Locust with 1,000 stock was #2 product over 29 days; admin treadmill as whale product; Snake Corgi limited for female players; Instant Hatch the key consumable; whale products moved ARPDAU from about 0.9 to 1.0 to about 2.0 ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
- Mistakes: limiteds launched about two weeks late; cash packs likely hurt the economy; whale products may have "fried" the economy; good products spammed too often during admin abuse ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
- Build a Base and Steal: payer conversion 0.3% to 0.75% after the roller flashed rare pets (dragon, dinosaur) on roll 1; pets cost in-game cash with a Robux buy when short; luck upgrades also buyable with Robux when short ([sozai](https://sozai.app/transcript/made-25070-month-roblox-game/)).
- Stat map: low payer conversion, add a cheap starter pack and consumables; low ARPPU, add tiered packs (Starter, Pro, OP) with an expensive whale tier ([sozai](https://sozai.app/transcript/improve-roblox-game-stats-fast/)).
- "Don't prioritize monetization over gameplay"; going pay-to-win kills games ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)).
- Age Test earned about $800/month from a single developer product ([sozai](https://sozai.app/transcript/ai-made-roblox-game-printing-money/)).

### Inferences
- Launch-day shop for Daniel, in Tizzy's order: 5 R$ stacking entry product, one pain-relief consumable at its point of need, one limited-stock status item live in week 1 (not week 3), one whale tier; no cash packs, no auto-collect (inferred).
- Roblox's offer-honesty rules (real stock limits, accurate timers, shown odds) apply to his limited and roll tactics; vault note `2026-11-25 - Game Design and UI Craft from Shipping Devs.md` records these rules (inferred).

### Gaps
- No prices given for the base lock, whale speed tiers, starter pack or Pro/OP packs.
- He does not discuss luck-boost products or timed sales.

## Q7. Live ops: cadence, live events, admin abuse, boosted odds, limited items

### Takeaway
Two tempos: same-day patches and a weekly Saturday update (later biweekly), tested by 8 to 10 core players. Events tie into a collection index; admin abuse produced his all-time peak (Raise Anomaly about 20K CCU) and he lists admin abuse and events as D7 levers, but he gives almost no mechanics of how he runs them, and he warns against over-spamming products during them. Boosted-odds weekends are not covered in any of his transcripts.

### Cited Findings
- Patches roughly daily (bugs, exploits, nerfs, buffs, monetization tweaks), never held for the update; updates weekly then biweekly, built from feedback and aimed at a metric ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)).
- Weekly cycle: Saturday event/update launch and plan the next; Sunday producer assigns work to freelancers, partner signs off; Monday to Wednesday build; Thursday ideally ready; Friday internal then core playtest; Saturday launch ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)).
- Inputs: Discord bug channel, group forum (younger, complaints), Creator Hub Feedback tab with AI summary, Discord polls, tiny YouTube recordings; metrics: play days per user, bounce, playtime per user, D28 ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)).
- Events are tied to the collection index (completing the index is part of the event loop); random events raise playtime; some players AFK during events; build mode lets non-private-server players build in peace (play days lever) ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)).
- Mistakes that kill games: untested or buggy content, ignoring players, pay-to-win, last-minute untested updates, giving everyone the rarest pet, building every suggestion, low-engagement updates such as "a single skin", getting lazy after it earns ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)).
- Admin abuse: Raise Anomaly's all-time peak of about 20K CCU happened during admin abuse; spamming good products too often during admin abuse was a listed mistake ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
- D7 levers: social flex, enough content, "admin abuses and events" (he credits a community member for the admin abuse idea and says D7 is his weak area) ([sozai](https://sozai.app/transcript/improve-roblox-game-stats-fast/)).
- Planned event design: an "admin tower" obby in the center that players climb for rarer pets, plus biome changes about every 15 minutes ([sozai](https://sozai.app/transcript/made-25070-month-roblox-game/)).
- Build a Base and Steal's admin abuse (third-party tracker): runs about every 45 days, 4 runs so far, slots Wednesday 7:30 PM ET and Saturday 2:00 PM and 4:30 PM ET; devs join live servers with new pets and gear; game at about 440 CCU on Dec 9, 2026 with about 99M visits ([allthings.how](https://allthings.how/?p=120987)).
- Kick a Lucky Block survives because of its live-ops team ([sozai](https://sozai.app/transcript/roblox-game-design-explained-simply/)).
- Limited items: launch limiteds early (Raise Anomaly's came about two weeks late); limited-stock items, not time-limited, are what he sells ([sozai 3 viral](https://sozai.app/transcript/made-3-viral-roblox-games/); [sozai monetization](https://sozai.app/transcript/roblox-game-monetization-explained/)).
- Counterweight (not Tizzy): admin abuse revives games but can make normal play feel pointless; a Fisch player described a 99x boost after which normal rates felt pointless; Grow a Garden and Steal a Brainrot drew 20M+ players during events; smaller games went from under 20K to 100K+ players during events ([Beebom, Jan 13 2026](https://beebom.com/admin-abuse-might-save-dying-roblox-games-but-hurts-them-in-the-long-run)).
- Peer data (not Tizzy): janisjanis01's admin-abuse update took Pop a Balloon to 15.3K CCU (vault `2026-11-24 - Dev Advice Video Batch.md`).

### Inferences
- Practical solo version of his cadence: patch daily in week 1 to 2, ship one Saturday update per week with an admin abuse session on big update days, tie each event to a collection index entry, and cap shop prompts during the event (inferred).
- Build a Base and Steal falling from a 38K peak (around Aug 2026) to about 440 CCU (Dec 2026) with admin abuse only every 45 days suggests a monthly-or-better event rhythm is needed to hold a sim; this is a two-point comparison, not a curve (inferred).
- Boosted luck should change displayed odds (Roblox honesty rule in vault notes) and be short, so normal play keeps value (inferred from Beebom's 99x warning).

### Gaps
- No Tizzy transcript describes luck/odds weekends, how long admin abuse sessions last, how he announces them, or the revenue lift from an event.
- The live ops video's revenue figure ("13K every 3 days") is garbled in the transcript.

## Q8. Ads and launch

### Takeaway
Launch an MVP early, run about $16/day (about 16 credits) ads for at least 3 days and ideally a week with 10 to 25 thumbnails, target all players, and stop once Home recommendation impressions exceed ad impressions. Ads buy data, not success.

### Cited Findings
- Minimum about $16/day for at least 3 days; daily not lifetime budget; buy Robux and convert to ad credits to save money; example 16 credits/day, about 45 credits spent at recording ([sozai](https://sozai.app/transcript/roblox-sponsored-ads-explained/)).
- Run at least 3 days, ideally a week; stats take about 3 days to populate; keep running until Home recs appear (usually at least a week); stop when Home impressions surpass ad impressions (example nearly 200,000 ad impressions over 7 days) ([sozai](https://sozai.app/transcript/roblox-sponsored-ads-explained/)).
- CTR example 1.54% ("terrible") to 3.27% after thumbnail work; target "all players"; 18 to 24 targeting dropped; 18+ ad reach depended on the highly engaged player requirement (60 at that time) ([sozai](https://sozai.app/transcript/roblox-sponsored-ads-explained/)).
- Build a Base and Steal started ads about two weeks before the 13K CCU video; CCU went 1K to 13.2K in a week ([sozai](https://sozai.app/transcript/made-25070-month-roblox-game/)).
- Launch early, start ads once live, keep a backup copy, get playtesters first if possible ([sozai](https://sozai.app/transcript/pump-high-quality-roblox-games-fast/)); "Just launch it, the real work begins when you get data"; week 1 updates daily, sometimes twice a day; data lags 24 hours, up to 3 days early on ([sozai](https://sozai.app/transcript/roblox-game-earnings-lessons/)).
- Publish a test place to live Roblox, because some bugs appear only live; recruit pre-launch testers (he regrets patching daily after launch instead) ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
- Hack a Business relaunched to about 1K CCU and $6K/month in two weeks ([sozai](https://sozai.app/transcript/improve-roblox-game-stats-fast/)).

### Inferences
- Minimum launch budget for Daniel at Tizzy's floor: about $16/day for 7 days, roughly $112, plus the highly engaged player fee recorded in the vault notes (inferred; fee level must be checked on Creator Hub).

### Gaps
- No play-through, CPM or CPC numbers; no total ad spend for any of his hits.

## Q9. Lifecycle: how long his games live, when to move on, quick cash vs long term

### Takeaway
His own data says simulators peak and die within about a month (Raise Anomaly: about 20K peak to about 235 CCU), Build a Base and Steal fell from 38K to about 440 in roughly four months, while small neglected-niche games (Farmer Die) can earn $500 to $800/month for 5 to 6+ months with no updates. His current strategy is exactly Daniel's plan: use quick sim cash to fund fewer, better games.

### Cited Findings
- "Sim games survive only about a month", which doesn't sustain a family; most sims die within a few weeks; only a rare "next Steal an Egg" lasts; shifting to fewer, higher-quality passion projects funded by sim revenue ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
- Raise Anomaly went viral about a month before the video and was at about 235 CCU, "pretty much dead", after a 20K admin abuse peak ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
- Build a Base and Steal: 38K CCU peak ([sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/)); about 440 CCU on Dec 9, 2026 ([allthings.how](https://allthings.how/?p=120987)).
- Farmer Die: steady 80 to 150 CCU for a couple of months, about $800/month, not updated for weeks, expected to last another 5 to 6 months for an extra $500 to 800/month ([sozai](https://sozai.app/transcript/find-steal-roblox-game-ideas/)). Conflict: a later video calls Farmer Die unprofitable at about $3K earned against about $12K cost ([sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/)).
- Alien Ranch, his reference: peak about 3.5K, held a similar CCU for about 7 months with no updates, about $500/month passive ([sozai](https://sozai.app/transcript/find-steal-roblox-game-ideas/)).
- Front-page reskins die in under a month; modded games die quickly ([sozai](https://sozai.app/transcript/find-steal-roblox-game-ideas/)).
- Carpet Cleaning fell from about 10K to 3K to 4K CCU, still about $4K/month ([sozai](https://sozai.app/transcript/ai-made-roblox-game-printing-money/)).
- Boats Go Boom: 6 months and about $20K for a 6K peak that died; slow shipping was cause number one ([sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/)).
- "You could be one update away": a near-identical competitor reached 10K CCU after a slight map change, so don't quit too early ([sozai](https://sozai.app/transcript/roblox-game-earnings-lessons/)).
- Games die when devs get lazy after it earns, or hand it to a large studio ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)).

### Inferences
- Daniel's 2 to 3 month target sits between Tizzy's two outcomes: a trend sim spikes for weeks and must be monetized hard in weeks 1 to 4, while a neglected-niche game earns less but longer. A hybrid (trend-adjacent fantasy in an under-served genre, weekly updates for 8 to 12 weeks, then coast) is the inferred fit.
- Move-on signal implied by his behaviour: when CCU falls under a few hundred and a content update fails to lift it, stop investing and let it coast (inferred; he states no rule).
- Keep dev time short: his 6-month project died, his fast ones paid (inferred).

### Gaps
- He gives no explicit "when to move on" rule, and no revenue totals per game lifetime.

## Q10. Team vs solo practicalities and dev time

### Takeaway
Tizzy is a producer with a paid team; his claimed bottleneck is talent, not ideas. Advice that transfers to solo: prototype with AI first, MVP scope, launch fast, test on a fresh alt and on mobile/console, top your own playtime leaderboard. Advice that assumes a team: weekly content via freelancers, 8 modelers, paid testers, internal live-ops hire.

### Cited Findings
- Lean teams beat big ones ("a big team is not a flex"); Farmer Die was a two-person team (programmer also did animation and UI, builder also modelled); hire T-shaped people in your time zone; Twitter main hiring channel, YouTube untapped; signed contract, no percentage deals, pay on completion or 50% upfront; record a video brief with references ([sozai](https://sozai.app/transcript/pump-high-quality-roblox-games-fast/)).
- Workflow: write a GDD, have AI extract tasks, SOW and MVP, Trello columns; prototype with AI before hiring; build models/builds/UI first, programmer after; iterate tweaks in a backup copy with AI for 2 to 3 cycles before sending to the programmer; launch early ([sozai](https://sozai.app/transcript/pump-high-quality-roblox-games-fast/)).
- Costs: first game about $4,000 never launched ([sozai](https://sozai.app/transcript/pump-high-quality-roblox-games-fast/)); Farmer Die about $12,000 with two staff at $1,500/month each; $4,000 Upwork reskin flop; $600 template flop ([sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/)); Boats Go Boom about $20K over 6 months ([sozai](https://sozai.app/transcript/made-4-viral-roblox-games-harsh-truth/)).
- Raise Anomaly: about 8 modelers, three clashing art styles, $800 lost on AI-made models, a $300 map scrapped; fix with AI reference images and a style guide; "hire fast, fire faster"; "you are responsible for the final outcome" ([sozai](https://sozai.app/transcript/made-3-viral-roblox-games/)).
- Went through four modelers for 20 models; ask for a sample; test place plus live place; hire testers via QA Central Discord; be top of your own playtime leaderboard; offer value or pay for consultation calls ([sozai](https://sozai.app/transcript/roblox-game-earnings-lessons/)).
- AI games prove a solo path: Age Test built in hours to a day; Carpet Cleaning vibe-coded at about $4K/month; Roblox players are forgiving if the game is playable and on an in-demand theme ([sozai](https://sozai.app/transcript/ai-made-roblox-game-printing-money/)).
- Team roles in live ops: producer plans and assigns, partner-developer signs off, freelancers build, recently hired an internal live-ops person ([sozai](https://sozai.app/transcript/roblox-game-live-ops-tutorial/)).
- Spin a Brainrot dev made about $250K in two months ([sozai](https://sozai.app/transcript/roblox-game-119300-month-38k-ccu/)).

### Inferences
- A solo dev cannot match a weekly content cadence plus daily patches for long; Daniel should scope the launch so weekly updates are small (new index entries, an event, a limited) and reuse systems, as Tizzy advises building updates on existing systems (inferred).
- His "80% idea and execution" claim, plus the talent bottleneck, means a solo dev's edge is speed and cost: no payroll means a $1K to $4K/month game is already profitable (inferred).

### Gaps
- He never states hours of dev time for a hit; only the 6-month failure and launch-to-hit windows are given.
