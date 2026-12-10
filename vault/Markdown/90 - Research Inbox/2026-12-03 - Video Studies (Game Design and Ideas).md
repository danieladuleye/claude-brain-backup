---
tags: [research, video-study, game-design, roblox, monetization, algorithm, thumbnails]
status: 15 videos studied 2026-12-03 via reel-study. Game design, monetization, algorithm, AI dev tools.
---

# Video Studies: Game Design & Ideas (2026-12-03)

15 videos studied. Grouped by what they teach.

---

## 1. The Algorithm Is Not RNG — It's Stats

**ntjVykMw0As — Alex Builds Games (52k views, 11min)**
Dead game (73 CCU) → 11k CCU in 5 days. The move: stopped jumping niches, picked **combat/action** and dominated it. Each update that improved retention or qualified playthroughs triggered home recommendations.

- The algorithm is fully stats-based. Green stats = push. Red stats = buried.
- **28-day signal window** (up from 7). Advertise and update for weeks, not days.
- Funnel updates (improving the experience, not adding content) are what trigger the algo.

**59tHOudTZdw — CallMeDogey (60k views, 7min)**
Multiple games with 1M+ visits, all under $200 ad spend. One game cost $5, got 300k visits.

- **Plays ads > engagement ads.** Engagement comes anyway once players are inside.
- Goal: 10k visits from ads to trigger home recommendations.
- Thumbnails are more important than ad targeting settings.
- Uses **ForgeGUI** for thumbnails.
- 28-day window applies to advertising too — run ads for weeks.

**IBt7nGXE3hk — Zyonic (views not noted, ~10min)**
Walkthrough of every metric Roblox shows you and how to move each one.

- **PTR (play-through rate):** starts with the game idea — can you communicate it in a thumbnail? Use ForgeGUI, test many thumbnails, upload a video to your experience page.
- **Like ratio:** reward players for liking and joining the group.
- **Retention & playtime:** onboarding is key (see §2 below).
- **Monetization metrics:** see §3 below.

---

## 2. Onboarding & Retention: The First 60 Seconds Decide Everything

**kg_h09_x7no — bubDEV (94k views, 6min)**
His game Steelagacha hit 1k CCU in a week, $1,000 in revenue.

- A game needs 4 green boxes: **long playtime, return visits, spending, clickable thumbnail.**
- It's possible to miss all 4 and still go viral (rare), or hit all 4 and not (also rare).
- **Concept > execution.** The idea itself carries the game far — design around the stats.
- Re-theming a winning concept (spin-off, not clone) is a legitimate and common strategy.
- Template games work because the underlying loop already has green stats.

**6bOnylegC0A — VuukStudios (3.1k views, 13min)**
6 things every viral Roblox game has. From a dev who peaked 20k CCU.

1. **Fantasy & role play:** game must feel non-linear, like an alive environment (not a straight path). Players aspire to *become* or *have* something.
2. **Seamless onboarding:** show ONLY the main mechanic in the tutorial. After 15 min, drip-feed secondary features. "Steal an Egg" is the entire onboarding for Steal & Egg.
3. **High CTR creatives + video:** over 5% CTR is great, 10%+ is exceptional. Upload a video to the experience page — it converts browsers into players.
4. **Rewarding core loop:** the first action must give instant feedback. Rewards should scale visually.
5. **Social multiplier:** trading, gifting, server-wide events (Server Luck) make players recruit friends.
6. **Update cadence:** consistent updates signal to the algorithm AND to players that the game is alive.

**PYqv7ge9EqU — Cash Cam (14k views, 44min)**
Zero-experience dev building with AI (Claude + Gemini). Built a fishing/egg game clone.

- **Loop design from first principles:**
  - **Micro loop** (15–60s): one action, one reward.
  - **Session loop** (15–45min): a goal the player can finish in one sitting.
  - **Macro loop** (daily/weekly): reason to come back — daily rewards, offline income, rotating events.
- **Starter pack trigger** after 3–5 min — that's when the player has just felt the loop and wants more.
- Offline coin generation gives a reason to reopen.
- **FOMO via visual progression** — new players see veterans' builds and want that.
- AI one-shot prompts don't work. Iterative conversation with Claude is the method.

---

## 3. Monetization: The 5 Numbers That Decide Revenue

**YZxuy0jx_eQ — CuliRBLX (3.1k views, 7min)**
Three games at 100 CCU compared. Revenue ranges from $139/mo to $1,423/mo depending on 5 numbers.

| Number | What it is | Lever |
|--------|-----------|-------|
| **CCU** | Players right now | Measures time, not people |
| **DAU** | Unique players/day | CCU × 1440 ÷ avg session minutes |
| **Conversion rate** | % of DAU who pay | Cheap first purchase near the play button; shop must be easy to find |
| **ARPPU** | Avg revenue per paying user | Price ladder: small, medium, big. Top 15% of payers = ~50% of revenue |
| **Creator Rewards** | 5 Robux per Active Spender per 10 min | Bonus, not a business — longer sessions earn more |

- Longer sessions = fewer unique players for the same CCU, BUT each player is worth more (more time to convert, more time for rewards).
- DevEx rate: ~21–27 cents per dollar spent by players. Age-verified US adults pay 0.54¢/Robux (higher cut, but requires qualifying).
- **The cashout wall:** 30,000 earned Robux minimum. From sales alone = ~$430–540 of player spend for your first $114 payout.
- One dev at 100–200 CCU reports ~$800/month.

**H6XPzbRKjqM — Paxton (8k views, 11min)**
Roll a Gnome: an RNG garden game. 28% D1 retention from home recommendations.

- **Visual progression is the hook:** new players see neighbours' mega-gardens and aspire to that.
- **Auto-collection ring** (upgradeable) — reduces tedium while keeping the loop.
- **Server Luck** monetization: boosts benefit everyone on the server, so whales feel generous instead of guilty.
- **PTR was the wall.** Gnomes aren't a trending topic — nobody clicks on gnomes. 28% retention meant nothing because too few players entered the door. **Lesson: a great loop with a bad thumbnail/concept = dead game.**
- Cops vs Vikers (from his Discord) is the counter-example: clickable concept + good thumbnails = high PTR.

---

## 4. AI-Assisted Development

**SoHupQjWUTQ — Matt The Method (158k views, 15min)**
Built 2 AI agents for game dev:
- **MetaHunter:** finds viral ideas with web verification (trending topics, competitor analysis).
- **Venture Scout Dashboard:** audits ideas for viral velocity, monetization radius, solo dev feasibility. Gives a "roast" with 3 reasons players will quit within 24 hours.
- Friend sold "Spin a Brain Rot" for $200k, 100% AI-built.
- **Quote:** "The dream game is dead. The system game is the future." — meaning: build what the market wants, not what you dream about.

**PYqv7ge9EqU — Cash Cam (14k views, 44min)**
AI dev workflow lessons:
- One-shot prompts produce garbage. Iterative conversation works.
- Claude hit usage limits mid-task → switched to Gemini Flash as backup.
- AI-generated 3D models are "shitty" starting points that need manual cleanup.
- The fishing mechanic took many iterations to feel right — AI is fast at producing code but bad at game feel.

**ahJMTw-Zai0 — JakeTriesAI (8k views, 6min)**
Stickman Shorts trend: a channel went from 0 to 60M views in 3 weeks with 12 videos.

- Uses **Claude Code desktop app** with one master prompt to generate stickman race videos.
- Not an AI video generator — it's **code-drawn animation** (math, not AI faces). Sharp, consistent, repeatable.
- The 5 rules of the format: (1) black background, white stickmen, (2) 3 characters + 3 words + one glows red, (3) counter that never stops, (4) time jumps (day 1→30→100→365), (5) ends with a question ("which one are you?").
- Why it goes viral: no voice = no language barrier, it's a race (brain can't leave), you pick a side (you care).
- Add Fonk/heavy bass music underneath. Title = three words + the challenge.
- **Relevant to Daniel's recap channel:** this format is dead simple to produce and gets massive views.

---

## 5. Ragdoll Games & Thumbnails

**dqQJ17MD3MM — Zwambozi (11.6k views, 14min)**
Ragdoll game grew from 200 to 1,000+ CCU.

- Copied competitor thumbnails using **ChatGPT with reference photos** → 14% CTR.
- Tested on mobile (90% of players are on phone) — UI that works on desktop can be unplayable on mobile.
- Removed overwhelming pop-ups that bombarded new players.
- Replaced AI-generated UI with custom-designed UI.
- Revenue at 500–700 CCU: 5,890 Robux/day wrapped + 3,210 creator rewards.

---

## 6. Remaining Videos (captions only, no deep transcript read)

| ID | Creator | Topic | Key takeaway from caption |
|----|---------|-------|--------------------------|
| hNKlyjF91xo | MikoLikesHat | Game dev journey | Personal story, motivational |
| gc7K98RlOik | SmartyRBX | Building techniques | Roblox building tutorial |
| 17DGro3FUlM | rasdev | Dev tips | General Roblox dev advice |

---

## Rules to Steal (consolidated from all 15 videos)

1. **28-day window.** The algorithm now watches 28 days of signals. Advertise and update for weeks, not a weekend spike.
2. **PTR is the gatekeeper.** A great loop means nothing if nobody clicks. The game concept must be explainable in a thumbnail.
3. **Green stats are designed, not discovered.** Design the loop around the 4 boxes (playtime, return, spend, click) before writing a line of code.
4. **Onboarding = one mechanic.** Everything else drip-feeds after 15 minutes.
5. **Visual progression sells the game to new players.** Veterans' builds, gardens, collections are the best ad.
6. **Server Luck > personal boosts.** Whales spend more when it feels generous.
7. **Price ladder is mandatory.** Cheap first purchase near the play button. Top 15% of payers = 50% of revenue. Don't cap the shop.
8. **Niche domination > niche hopping.** Pick one genre and own it. Each game in the niche reinforces the last.
9. **Upload a video to the experience page.** It converts browsers and sets expectations (reducing confusion → better retention).
10. **Mobile-first always.** 90% of players. Test every UI on a phone.
11. **Re-theming a proven loop is legitimate.** Not cloning — adapting a winning structure to a fresh concept.
12. **AI is a speed multiplier, not a quality multiplier.** Iterate, don't one-shot. AI models are starting points; game feel needs human tuning.
13. **Thumbnails > ad settings.** ForgeGUI for rapid testing. Reference competitor thumbnails. Use ChatGPT with reference photos if needed.
14. **Creator Rewards is a bonus, not a business.** Optimize for direct sales first.
15. **Non-linear feels alive.** Even a progression game should let players choose what to do at any moment.
