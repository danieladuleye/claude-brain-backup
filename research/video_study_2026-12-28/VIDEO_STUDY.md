# Roblox Video Study: Idea Selection, Retention Locks & Post-Mortems (2026-12-28)

Studied 6 YouTube links on Dec 28, 2026 using `reel-study` (contact sheets + full transcripts/captions). Five are recent Roblox dev videos (published Dec 25–27, 2026); one (`qUrW3j5SIDU`) is an unrelated 32s 2011 NBA clip.

---

## Cross-Video Patterns (What Actually Matters Right Now)

1. **The 28-Day / 60-Minute Algorithm Reality:** Multiple creators independently cite Roblox's shift from 7-day to **28-day** Home Recommendation evaluation (`ectPUb8lTAM` shows the June 15 Roblox staff post; `uBD4E_K6bLI` details the **60-minute/day cap**). One 5-hour binge = 60 min credit; 20 min/day × 7 days = 140 min credit. Thin 2-week clones die when the 28-day window catches up.
2. **Paid Ads Don't Fix or Rank a Weak Loop:** `zv-OxF93v4I` (16% organic CTR, 2% D1, 2,170 R$ in 57 days) and `ectPUb8lTAM` (~100K R$ spent, 0 CCU in 3 weeks) both proved that buying traffic only exposes retention leaks faster—and Roblox docs state ad-sourced sessions don't count toward organic homepage ranking.
3. **First-Minute Bounce Is the #1 Kill Switch:** `zv-OxF93v4I` lost 47% before round start due to a menu + "How to Play" card + 20–30s lobby wait, and lost 94% on *30 Nights* by making horror players chop a tree first ("homework"). `uBD4E_K6bLI` gives the exact diagnostic: `Analytics > Engagement > New User First Session Retention` → find the cliff timestamp → join with a timer and look at your screen at that exact second.
4. **Boilerplate Simulator Features Don't Save Flops:** `3GxoUit57xc` audited 313 hits vs. 73 "finished-looking flops" (store + full description + 3+ thumbnails, <1K visits) launched Sep–Dec 2026: **58% of finished-looking flops** advertised ≥2 of `{rebirths, rare pets, daily rewards, codes}` vs. only **26% of hits**.
5. **Test Ugly, Fast, and Before Polishing:** Both `ktgRrYOW7-A` (1 map, gray blocks, 1 weekend) and `3GxoUit57xc` (1 boat, 1 rod, 1 titan) hammer the same rule: watch 5 friends play silently; if they don't ask to play again, drop it.

---

## 1. Konner — "How to Find a VIRAL Roblox Game Idea" (`ktgRrYOW7-A`)
- **Meta:** 6m50s | Posted 2026-12-27 | 9,737 views, 173 likes, 33 comments | 54 cuts (avg 7.5s)
- **URL:** https://www.youtube.com/watch?v=ktgRrYOW7-A
- **Format & Build:** 1920x1080 gameplay B-roll (school bus obby, surf, FPS, subway boxing, rally), glassmorphic floating step cards (`Step 2 of 7`–`Step 7 of 7`), bottom-center white outlined captions.
- **Core Framework (7 Steps):**
  1. **Filter by age & CCU, not total visits:** Target **<30 days old** and **>10,000 CCU** (e.g., *Last Warzone*: <1M visits, 16k CCU, 11d old vs. 7-year-old *Blox Fruits*).
  2. **Count the wave:** Group rising hits. 20+ games = too late (cites 22 ragdoll/crash games); 2–3 growing games = sweet spot (*Thrift Off* 26d / 69k CCU; *Flip for Profit* 15k CCU).
  3. **Look outside Roblox:** Mobile ad runners (*Last Warzone*), TikTok challenges (*Bomb Chip* 310M visits), viral gross videos (*PorePop!* 11d / 10k CCU), Steam/YouTuber comments ("where can I play this? I don't have a PC"), browser games. Never copy names, characters, or maps.
  4. **Change ONE thing (obvious in the title):** Play the reference for 2 hours (not 5 min), mine complaints/un-updated hits (*Break In* ~1.5k–2k CCU, un-updated >3 yrs), and twist 1 mechanic (*Reverse TD* 24d / 28k CCU). If you need 5 changes, drop it.
  5. **Picture first:** Make thumbnails for your top 3 ideas before opening Studio; send to friends with zero context and ask which they'd click.
  6. **Roblox Search Bar autocomplete:** Type your keyword without pressing enter to verify search demand + weak competition.
  7. **Build the ugly one in a weekend:** 1 map, gray blocks, core fun only. Watch 5 people play silently.
- **Live Example Pitched:** *Cursed Pawn Shop* (combines *Thrift Off* / *Flip for Profit* appraisal wave + "1 item is cursed" horror twist; "pawn shop" autocompletes on Roblox search, top existing game ~90 CCU; MVP = 1 room, 1 counter, 10 items).
- **Claims Check:**
  - Intro hook ("over 1 million Roblox games made on one Saturday this month") is unverified hyperbole.

---

## 2. sirjam — "Making Money On Roblox Is So Easy" (`zv-OxF93v4I`)
- **Meta:** 23m09s | Posted 2026-12-25 | 12,644 views, 295 likes, 132 comments | 295 cuts (avg 4.7s)
- **URL:** https://www.youtube.com/watch?v=zv-OxF93v4I
- **Format & Build:** 1920x1080 docu-storytelling with Roblox avatar skits, Discord/Claude chat overlays, Creator Dashboard screenshots, and sarcastic pacing.
- **Case Study (*It Hears You*):**
  - Built with Claude + Obsidian. Cites Roblox saying >80% of top 100 games used AI in Oct (unverified stat in transcript; treat as his claim).
  - **Funnel Metrics:** **16% homepage CTR** (his prior max was 3–4%), but **47%** never started a round (menu + "How to Play" card + 20–30s lobby wait), **50%** left within 2 minutes, **13%→15%** round completion, **2% D1 retention**.
  - **Money:** ~$32.55 initial ads for 1,830 sessions (<2¢/play); ~$117 on *It Hears You*, ~$300 total across flops (*Toss a Pizza*, *Snow Day*, *Infection Wars*, *Minigame Battlegrounds*, *30 Nights*). Earned **2,170 Robux in 57 days** (vs. 30,000 Robux DevEx minimum).
  - **Key Fixes & Lessons:**
    - *Ads don't feed the homepage algo:* Roblox docs confirm homepage ranking only counts organic homepage clicks.
    - *Lobby wait killer:* Letting players skip the wait and possess an active bot raised round starts from **53% → ~70%**.
    - *Core loop > cosmetic tweaks:* 2 months of menu/tutorial/monster tweaks moved round completion 13% → 15%. Rebuilding from scratch in 16 hours (blind sound-only monster inspired by *Blind but Dangerous*, no menu/Play button, ~10s to hiding) jumped completion **15% → 36%** (though round length shrank from 8–10m to 2.5m; 5-min survival stayed ~20–22%).
    - *Homework-in-horror trap:* *30 Nights* opened with chopping a tree; **94% left without touching it**.

---

## 3. CCU Dev — "How to Make Players NEVER Leave Your Roblox Game" (`uBD4E_K6bLI`)
- **Meta:** 7m04s | Posted 2026-12-26 | 3,564 views, 122 likes, 20 comments | 41 cuts (avg 10.1s)
- **URL:** https://www.youtube.com/watch?v=uBD4E_K6bLI
- **Format & Build:** Clean white-background motion graphics + Roblox docs screenshots + gameplay clips + bold pill captions.
- **The 5 Retention Locks:**
  1. **First Minute (Bounce Rate):** Check `Analytics > Engagement > New User First Session Retention`. Find the cliff timestamp, join your game with a timer, and inspect that exact second. Kill walls of text, delay shop popups, and point at **ONE** thing.
  2. **Minute Five ("Always Almost Done"):** Fast early levels; put the next reward visibly in the world (not menus); **never let two progress bars finish at the same time** (when one fills, another should already be halfway).
  3. **End of Session ("Other People" + Co-play):** Unsolvable games use other players (PvP, trading, racing, co-op). Roblox tracks **Intentional co-play days per user**. **Make private servers free** and add 1 mechanic that's easier/funnier with 2 players.
  4. **Tomorrow (The 60-Minute Rule):** Roblox caps recommendation playtime credit at **60 min/player/day** and tracks unique return days up to **Day 28**. Build offline progress (*Grow a Garden*, 8h egg, morning shop) + personal ownership (built base, named pet, 1 empty collection slot). Never punish missed days.
  5. **Next Week (Endgame Pacing + Events):** Avoid "Auto Roll" / idle-skip that lets players cap out in 3 hours. Ask your top player how long maxing out takes, and ship new content *before* they hit it. Cadence: small update every 2–4 weeks, big update every 2–3 months. Use **Creator Dashboard Events ("Notify Me")** on a fixed weekly day.
- **Triage Rule:** Always fix the **earliest** broken lock first.

---

## 4. Paid Lab — "How to Pick a Roblox Game Idea That Can Make Money" (`3GxoUit57xc`)
- **Meta:** 7m18s | Posted 2026-12-26 | 4,347 views, 49 likes, 16 comments | 96 cuts (avg 4.5s)
- **URL:** https://www.youtube.com/watch?v=3GxoUit57xc
- **Format & Build:** High-polish data-journalism style with custom concept renders, RoWatcher charts, and transparent methodology notes in both on-screen lower-thirds and description.
- **4 Free Checks (tested on "Mythical Fishing / Titan Fish / Multiple Worlds"):**
  1. **The Click:** 3-second rough-sketch test with a friend + homepage side-by-side comparison. (In 100+ fishing games, *River Hunter* stood out via Thai riverside town theme → 24M+ visits).
  2. **The First Minute:** Put the best part inside the first 60s (*Cast for Sea Monsters* hid Titans behind a 40-min timer; *Titan Fishing* put a boss fish at Level 1).
  3. **Day Two:** *"They'll come back tomorrow to ___"* cannot be *"get more coins"*. (*Titan Fishing* peaked 79,652 CCU in Mar 2026 → ~50 CCU due to stopped updates + 32h rod grind / 67M Island 8 wall; *Heavyweight Fishing* peaked 27,652 CCU in Oct → ~5,400 30d avg because each Titan has a distinct fight mechanic).
  4. **The Cheap Test:** Test first, build second (1 boat + 1 rod + 1 titan in gray blocks). Cites Cole (*Hide or OOF!*, $45K/mo from a 2-week build after a 3-year / $300K failure).
- **Original Dataset (Sep 11 – Dec 9, 2026 launches):**
  - 313 hits (15M+ visits) vs. 73 finished-looking flops (<1,000 visits despite store, full description, 3+ thumbnails) and 285 total flops.
  - Pages advertising ≥2 of `{rebirths, rare pets, daily rewards, codes}`: **26%** of hits vs. **58%** of finished-looking flops (36% of all flops).

---

## 5. Aproxis — "I Wasted 100K Robux on my Roblox Game, Don't Make My Mistake" (`ectPUb8lTAM`)
- **Meta:** 4m08s | Posted 2026-12-26 | 7,431 views, 91 likes, 23 comments | 81 cuts (avg 3.0s)
- **URL:** https://www.youtube.com/watch?v=ectPUb8lTAM
- **Format & Build:** Fast-paced (3.0s avg shot) human-narrated/edited post-mortem over *+1 Crossing Road* gameplay + Creator Analytics screenshots.
- **What Happened:**
  - Built *+1 Crossing Road* (+1 Speed/Keyboard Escape clone with moving cars) in 1 month (late Sep – early Nov), ~3–5% AI (hard scripts only).
  - Spent **50K Robux** to unlock all-ages access (bypassing 215 age-verified users) + ~50K Robux on ads (1 week). One thumbnail hit 2.3%–2.7% CTR and got homepage impressions, then **died to 0 CCU in 3 weeks**.
  - **Analytics Snapshot (from video):** Avg playtime **9.5 min** (35th pct), D1 **6.91%** (42nd pct), D7 **0.00%** (24th pct), Payer conversion **0.46%** (48th pct), ARPPU **22.6** (12th pct).
- **3 Lessons:**
  1. **Pick ideas with update runway for the 28-day algo** (cites June 15 Roblox staff post shifting Home Recommendations from 7d → 28d; thin clone died at day 14).
  2. **Fix each stat separately** (monetization → limited packs/passes; playtime → new mechanics; D7 → daily rewards/events).
  3. **Plan ≥2 weeks of simple updates before launch** and time ads with each update (his single update—2 random treadmills + night 2x speed—had no tomorrow hook).

---

## 6. Off-Topic Clip (`qUrW3j5SIDU`)
- **KillaExclusive — "Kobe Bryant Calls A Ref..."** (32s, posted 2011-04-13): 2011 TMZ NBA clip of Kobe Bryant getting a technical foul. Unrelated to Roblox development; excluded from takeaways.

---

## 7. Konner — "How to FORCE Players to Spend in your Roblox Game" (`jF8lM9PrSBk`)
- **Meta:** 7m28s (448s) | Roblox Monetization & Shop Design
- **URL:** https://www.youtube.com/watch?v=jF8lM9PrSBk
- **Format & Build:** 1920x1080 gameplay B-roll (bus obby, surf, soccer, FPS, rally, jet) + glassmorphic UI cards + custom Roblox illustrations (Cornell mug, delivery truck).
- **Monetization Framework:**
  1. **Playtime drives spend:** Cites GameAnalytics data—paying players spend ~48¢/day in <3-min avg playtime games vs. >$2/day in 25+ min games (>4x). His own ad for *Copy Lip Bar* got 26,000+ plays and only **690 Robux** (<$3) due to low playtime.
  2. **Separate Conversion Rate vs. ARPPU:** Low conversion = poor visibility or unappealing items; low ARPPU = players buy once and hit a ceiling.
  3. **Endowment Effect ("Try for 3 minutes"):** Cites the Cornell mug study ($3 unowned vs. $7 owned). Put the best item in the world (e.g., golden truck in a garage on the first delivery route), lend it for **3 minutes with a visible timer**, then prompt to buy when it reverts to the rusty default.
  4. **Repeatable Dev Products + Server-Wide Boosts:** Don't rely only on one-time Game Passes. Add repeatable dev products (revives, coins, boosts)—especially **server-wide boosts** (e.g., *Rush Hour*: 2x pay for the whole server for 10 min) that broadcast the buyer's name.
  5. **Price Anchoring + Manage Pricing:** Cites Williams-Sonoma ($279 bread maker doubled sales after adding a $429 anchor). Place an 800–900 R$ item next to a 200–250 R$ target item. Turn on Roblox **Manage Pricing** (price testing + regional pricing).
  6. **Timing, Discovery & Trust:** Show the starter pack **after Round 1** (not on join); don't re-popup on every death. Toggle **"Listed"** on developer products so Roblox can surface them in search. Never use fake resetting countdown timers; show real odds on random rewards.
  7. **3-Step Shop Funnel:** Track `Open Shop → Click Item → Buy Item` in Roblox Analytics Funnels to isolate visibility vs. appeal vs. price.

---

## 8. Tizzy RBLX — "How to get ahead of 99% of Roblox Devs in 2027" (`J4Bfgs8utZ8`)
- **Meta:** 16m07s (967s) | Market Sophistication, PTR & Bounce Rate
- **URL:** https://www.youtube.com/watch?v=J4Bfgs8utZ8
- **Format & Build:** 1920x1080 Miro-board walkthrough + facecam + Roblox Creator Analytics screenshots + RoTerminal live searches (`New & Rising`, `throw seed`, `snipe for animals`, `throw`).
- **The Opening Proof (Why "Just Make a Good Game" Caps Out):**
  - **Game A (90th+ pct stats, weak PTR):** `51.5 min` avg playtime (96th), `21.89%` D1 (98th), `2.28%` D7 (80th), `2.08%` payer conv (90th), `223.3` ARPPU (81st), **but `1.30%` PTR (32nd)** → peaked at **3K CCU** (1.4K today).
  - **Game B (mid stats, stronger PTR):** `13.1 min` playtime (55th), `9.43%` D1 (58th), `3.57%` D7 (94th), `0.60%` payer conv (40th), `104.2` ARPPU (47th), **but `2.69%` PTR (64th)** → peaked at **8.5K CCU** (4.7K today).
  - **Tizzy's Benchmarks Shown:** `14.22%` PTR (99th pct) and `9.19%` PTR (98th pct); `9.63%` QPTR across `1.8M` impressions; `6.82%` / `11.88%` first-play bounce rate.
  - **4 Most Important Scaling Signals (Roblox Docs screenshot):** `Play through rate`, `First play bounce rate` (`<60s` & `61–180s`), `Play days per user`, `Playtime per user` (60 min/day cap).
- **Core Framework — Eugene Schwartz's 5 Levels of Market Sophistication:**
  1. **Level 1 (First Mover):** First in the niche; any claim works (*Steal An Egg*, 7/25/2026).
  2. **Level 2 (Better Claim / ~20% Twist):** Twist the core loop (*Break and Steal an Egg*, 9/5/2026, 528M visits).
  3. **Level 3 (New Mechanism):** Fundamentally different core gameplay (*Throw An Egg Into Space*, 11/10/2026, 174M visits).
  4. **Level 4 (Even Better Mechanism):** Almost an entirely new game (*Chop a Tree and Grow an Egg*, 11/10/2026).
  5. **Level 5 (Identity-Level Marketing):** Community & creator-insulated OG (*Steal An Egg* + YouTube ecosystem).
- **Actionable Rules:**
  - **Don't clone Level 1 into a Level 4/5 market** ("selling a computer when devs have iPhones").
  - **Win by entering Stage N and introducing Stage N+1:** Find a Stage 1 niche and ship Stage 2 (e.g., *Snipe for Animals* twisting *Throw Food for Animals*, beating direct Stage 1 clones like *Throw Seeds for Plants* or *Bow Snipe for Animals*).
  - **Derivative loops die in Bounce Rate:** A hot niche can still give high PTR, but cloning the same core loop tanks first-play bounce rate.
- **Note:** Credits his thumbnail artist Devin (`@m0nsoons`) in his Discord's featured talent channel.

---

## 9. DouvelyRBLX — "The 5 BEST Genres on Roblox Right Now (Build These)" (`kQM3RL3JTps`)
- **Meta:** 3m53s (233s) | Genre & Market Concentration Study (1,100+ games via Live Charts Dec 28, RoTerminal, CreatorExchange, CCUCheck)
- **URL:** https://www.youtube.com/watch?v=kQM3RL3JTps
- **Format & Build:** Clean white/dark motion-graphic slides (3x3 contact sheets) with R6 avatar narrator, bar charts, and game thumbnail cards.
- **Top 100 Snapshot:** Half of the top 100 didn't exist 4 months ago; 20 are <30 days old.
- **3 Traps to Avoid:**
  1. **RPGs:** 2M CCU total, but 85% are in just 2 games.
  2. **Roleplay:** +1% growth since May; >50% in *Brookhaven* & *Adopt Me*.
  3. **"Steal a [X]" clones:** New entries dropped >50% in 1 month.
- **5 Best Genres Right Now:**
  - **#5 Silly Sports:** +161% since May (*Ragdoll Soccer*, *Slap Volleyball*, *Surf Giant Wave* — 8d old, 24K CCU).
  - **#4 One-Job Simulators:** *Truck Driver*, *Drive an Uber*, *Be a Teacher*, *Clean a Pool*, blackhead-removal (40K CCU). Ideal for small teams.
  - **#3 The Collect Loop:** *Snipe for Animals* (120K CCU in 6 wks), *Throw an Egg Into Space* (1 action → random reward → sell → upgrade). Caveat: *Golf for Animals* only has 3K CCU—the core action itself must be fun.
  - **#2 Horror with Friends:** *The Bleak* (3 wks, 87K CCU), *That's Not Auntie* (13d, 46K CCU).
  - **#1 Ragdoll Physics:** 6× growth since May; largest game holds only **15%** of genre players (*Half Ragdoll* 15d old, 70K CCU).
  - **Bonus — Board Games:** 5× since May (*Online Chess* ~400 CCU), but now packed (*RoChess*, *Chess Battle*, *Phonk Chess*, *Anime Chess*, *First Person Chess*).
- **Players ≠ Money:** CreatorExchange estimates *Brookhaven* (617K CCU) ~16M R$/day vs. *Practical Basketball* ~13M R$/day with <1/10th the players.
- **4-Step Playbook:** (1) Check concentration (if 1 game owns 93% like fashion shopping, walk away), (2) Put the action in the title, (3) Mix 2 waves (e.g., ragdoll + horror, one-job sim gone wrong), (4) Thumbnail first → smallest fun MVP → watch PTR + D1.

---

## 10. Konner — "Why Your Roblox Game Dies After You Stop Advertising" (`ciZoKuZ-xZY`)
- **Meta:** 7m39s (459s) | Post-Ad Retention, Acquisition Math & Update Timing
- **URL:** https://www.youtube.com/watch?v=ciZoKuZ-xZY
- **Format & Build:** 1920x1080 gameplay B-roll + Roblox Acquisition/CTR/Bounce analytics screenshots + illustrated Haunted Hotel example.
- **Myth Bust:** Pausing ads doesn't hurt homepage ranking—Roblox only scores organic homepage-discovered sessions. (Screenshot: his *Copy Lip Art* ad spent `$47.59` for `26.8k` plays at `$0.002` CPP; pausing dropped ad plays `6,293 → 14`/day while Home Recs rose `~500 → 92,000+`/day).
- **4 Reasons Games Die After Ads Stop:**
  1. **Retention Math:** `Post-Ad CCU = (Ad Players × D1 × Playtime_min) / 1,440`. `10,000 × 6% × 10m / 1,440 ≈ 4 CCU` (vs. `70` CCU during ad). Doubling D1 + playtime = **4×** post-ad CCU.
  2. **Players Forget Your Name:** Ask for **1 thing** (e.g., Notifications) right after a win/rare moment—not all 3 prompts on join. Notifications unlock **1 free 60-char announcement every 3 days** + Creator Events ("Notify Me") with a **new thumbnail per update**.
  3. **Empty-Server Death Spiral:** Test **solo in a private server for 10 minutes**. Fixes: smaller server caps (6-player vs. 50-player), bots until real players join, and a solo practice/high-score loop while waiting.
  4. **Bad Ad/Update Timing:** Finish **2 updates before turning ads on**. Run ads with an in-lobby teaser/countdown, end the ad **Thursday** (never Sunday night), and drop Update 2 on Friday.
- **Acquisition Diagnostic:** Compare D7 retention of **Home Recs vs. Sponsored Ads** separately: Home Recs retain + Ads don't = thumbnail/ad promise mismatch; neither retains = fix the game; Home Recs drop too = check PTR + first-minute bounce rate.

---

## 11. CuliRBLX — "100 vs 1,000 vs 10,000 CCU: What Roblox ACTUALLY Pays" (`wuJ1mWmrh2E`)
- **Meta:** 8m16s (496s) | Real Revenue Dashboards Across 3 CCU Tiers
- **URL:** https://www.youtube.com/watch?v=wuJ1mWmrh2E
- **Format & Build:** R6 avatar studio host + screen-recorded Roblox Creator Analytics dashboards (DAU, MAU, Hourly Robux Spent, Robux Sources, D1 Retention).
- **The 3 Real Dashboards:**
  1. **~100 CCU (Snow Game, ~60 avg CCU):** `5,441` DAU, `43` buyers/day, `115.6` ARPPU → `~4,900` R$/day → **~\$13/day (~\$390/mo)** after 30% cut + DevEx (dev nets ~\$0.27 per 100 R$ spent). Reaches 30K R$ DevEx in **~9 days**. Many 0-Robux hours; 1–2 spikes make the day.
  2. **~1,000 CCU (New Game, ~900 avg CCU):** Up to ~100K DAU → `~44,000` R$/day → **~\$118/day (~\$3,500/mo)**. Reaches 30K R$ DevEx in **~1 day**. Evening rush makes >10× morning (`400` R$/hr at 6 AM → `>5,000` R$/hr evening) → **drop updates/sales before evening rush**. Early split: `137,543` R$ Passes vs. `91,267` R$ Dev Products.
  3. **~10,000 CCU (Partners' Game, ~8K avg / 10K peak):** `504,202` DAU, `6,941,762` MAU. Over 3 slow post-Christmas days (~6K CCU): `1,149,404` R$ (`583,422` Passes vs. `562,882` Dev Products — **50/50 split**) → **~\$1,000/day (~\$30K/mo)**; estimates **~\$1,600/day** at 10K CCU before taxes/splits (excl. Creator Rewards). Reaches 30K R$ DevEx in **<3 hours**. Weekend peaks (Fri 590K → Sat 700K+) → **ship weekly updates by Friday**.
- **Benchmarks & Diagnostic Rules:**
  - **\$4–\$6/month per 1 avg CCU (24/7):** Use \$4 safely → \$2K/mo ≈ `500` avg CCU; \$4K/mo ≈ `1,000` avg CCU.
  - **~\$2/day per 1,000 DAU** (`0.9` R$/player/day small, `1.7` mid, `1.8` big). Way under \$2/1K DAU = fix shop; near \$2/1K DAU = shop is fine, **fix retention**.
  - **Why the 10K game scales:** Not monetization per player, but **7 in 10** returning players (vs. `2 in 10` on Snow Game), **>22 min** playtime (vs. `16` min), and `11.14%` D1 benchmark (vs. `5.32%`).

---

## 12. Scott — "Don't Make a Roblox Game With AI Until You Watch This !" (`hZJQsGL4qCA`)
- **Meta:** 7m36s (456s) | 7 AI-Game Pitfalls Audited Against Top 50 Roblox Games
- **URL:** https://www.youtube.com/watch?v=hZJQsGL4qCA
- **Format & Build:** R6 avatar (photo-head) presenter over Roblox Studio / Creator Hub / Top 50 gameplay clips.
- **7 Mistakes & Fixes:**
  1. **Thumbnails (43/50 Top Games Have ≥3):** One big subject in the center, **3 words max**, readable tiny on mobile (*RIVALS*, *99 Nights*, *Grow a Garden*). Test 2–5 in `Creator Hub > Configurations > Places > Thumbnails > Home Page` (needs ~1K+ daily users; test with friends before that).
  2. **First-Minute Confusion:** Force 1 full core loop in the first 60s (*Grow a Garden*: `Seeds → Garden → Sell`; *Overworld*: 1-line prompt + yellow ground path). Track every tutorial step in Analytics Funnels.
  3. **AI-Looking Menus:** Lock **1 frame, 1 font, 1 primary button color, X in the same corner** (*Overworld*: dark panel + gold button). Ask AI only for **flat white icons (no frame/text)** and use **9-slice (`ScaleType = Slice`)** frames in Studio.
  4. **Missing/Bad Audio:** AI can't hear SFX. Give the top 5 actions both visual + audio feedback; pull free recordings from **Toolbox > Audio > `Pro Sound Effects`** and layer 2–3 (e.g., rock + crystal + magic).
  5. **Oversized Maps & Flat Lighting:** Make maps **smaller** or expand progressively (*99 Nights* campfire, *DOORS* room-by-room). Use warm lantern light + blue distance fog + contrast (delete `Atmosphere` in `Lighting` if fog doesn't render).
  6. **Unchecked Errors & Blind AI Edits:** 48/50 Top Games updated this week. Check `Creator Hub > Monitoring > Error Report` (example: `189,600` errors from 1 bug) and fix the top error first. Enable **Studio Assistant > Manage MCP Servers** so Claude Code can playtest, screenshot, and verify its own work.
  7. **Half-Finished Scope + No AI Memory:** Ship 1 complete room/loop first (*Grow a Garden*, *DOORS* Floor 1). Maintain a **`Mistakes` note** (or `CLAUDE.md`) logging what the AI got wrong and *why*, and require it to read that before starting.
