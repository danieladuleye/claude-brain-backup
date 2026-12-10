---
tags:
  - research
  - game-design
  - ui
  - onboarding
  - retention
  - monetization
  - liveops
  - roblox-official
  - success-formula
status: inbox
adopted: "Laws 78-83 and the law 57 cadence amendment were added to the Success Formula on 2026-11-25 (Daniel approved)."
created: 2026-11-25
sources_read: 2026-11-25
---

# Game Design and UI Craft from Shipping Devs

Researched 2026-11-25 for Daniel's goal of a solo game holding 500+ CCU. It builds on, and doesn't repeat, three earlier notes:
- `2026-11-15 - CODEX HANDOFF - Idea Hunt, Rules and Findings` (Zyonic and Paxton transcripts)
- `2026-11-23 - Success Stories, Live Trends and Licensed-IP Directions` (Grow a Garden, 99 Nights, RIVALS, Tizzy and other success tables)
- `07 - UI UX/AI UI Skills Research (Figma and Roblox)` (button anatomy, the 44 px rule, reserved screen areas)

**How to read the labels.** **Official** means Roblox's own docs, newsroom or DevForum staff posts. **Claim** means a developer said it about their own game. **Secondary** means press, a fan site, or an AI transcript summary (sozai.app). Secondary sources can be wrong.

---

## TL;DR

1. **The algorithm now pays for 28 days, not 7.** Since 2026-06-15, Recommended For You scores day 1, days 2-7 and days 8-28 separately. It also splits the old qualified play-through signal into play-through, session quality and spend (Official). A game built for one big first session but nothing to come back for now ranks worse.
2. **Ranking is age-aware and testing "new players brought to Roblox."** Younger players are matched to shorter games, older players to deeper ones they return to. Roblox is also testing a reward for games that bring brand-new users onto the platform (Official, RDC 2026-09-11). Your launch audience is age-checked 16+ anyway (Kids and Select gate), so build for the older, deeper, returning pattern.
3. **New games really do break in.** In August 2026, 28% of the top-100 games by hours, and 33% of the top 1,000, had launched in the previous 90 days (Official, RDC26 recap). The Highly Engaged Player threshold drops from 250 to 100 this November.
4. **Roblox's own update rhythm:** small updates to existing mechanics every 2-4 weeks, big new features every 2-3 months, and "get users to the fun ideally in 5 minutes or less" (Official, Retention docs). The hit-makers go faster: weekly (Splitting Point, Cracky4, Tizzy), about every 5 weeks (RIVALS), or daily patches.
5. **Onboarding that works is contextual, not a front-loaded tutorial.** Show a hint when the player needs it, after a measured delay, and only once (Official). Zyonic cut a tutorial that cost 2 minutes of playtime. Tizzy's fixes, which raised D1 from about 6-8% to about 16%, were auto-equip, starter items, and a "wow" first upgrade (Claims).
6. **The shop has hard honesty rules.** No fake "always on sale" discounts, no timers that are inaccurate or restart for the same item, no fake "almost sold out", and no pushy wording toward minors. Paid random items must show every outcome as a percentage before purchase. Luck boosts must update the odds shown (Official). Many front-page shop habits break these.
7. **Mobile UI has documented zones.** The bottom-left and bottom-right corners belong to the thumbstick and jump button. Contextual buttons go next to the jump button. "A button placed 40% below the screen's top edge is reachable on a phone" but not on a tablet (Official).
8. **The canon agrees with the new algorithm.** King: "retention always wins", "crazy hard levels never pay off". Supercell: "don't ever take your community by surprise", and novelty players can master beats more progression levels.
9. **Six new laws are proposed below (78-83).** Highest confidence: design for the 28-day window; ship contextual hints instead of tutorials; follow Roblox's offer-honesty rules; put the game's real moments in front of the Moments feed and the loading screen.

---

## 1. Roblox official 2026 guidance

### 1.1 Discovery and recommendation signals

**"Optimizing discovery so great games reach millions of players"**, John Ciancutti (Chief Growth Officer), Roblox newsroom, **2026-06-15**.
https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox
- The Recommended For You window grew from 7 days to 28 days and "directly measures long-term retention."
- New signals cover **day 1, day 2-7 and day 8-28**.
- The old qualified play-through rate signal is split into **play-through behaviour, session quality, and spend**, measured separately.
- The goal is games players enjoy long term, not ones that "win a quick click". Avoid thumbnails that only grab attention.
- Roblox says games creating "retention, co-play, and spend" get more opportunity. Context: 132M daily active users (Q1 2026).
- You can see the signals and their relative importance in Creator Analytics (Analytics > Acquisition > Home Recommendations).

**Discovery docs** (Creator Hub, read 2026-11-25), https://create.roblox.com/docs/discovery
- A qualified play is a "meaningful play session" that filters out accidental clicks and quick bounces.
- Play-through rate can drop for a while when impressions rise during early discovery.
- In the ranking stage of Recommended For You, Roblox doesn't count the engagement, monetization or retention of users first acquired through ads, curation, friends, search or social media. **Ad traffic buys you a test, not ranking data.** This matches Success Formula laws 44 and 76.

**RDC 2026 keynote**, "The World Needs More Play", David Baszucki, **2026-09-11**.
https://about.roblox.com/newsroom/2026/09/rdc-2026-the-world-needs-more-play
- "Our discovery ranking system is increasingly age-aware."
- Younger players lean to shorter games they move on from. Older players lean to deeper games they return to. The system optimizes for both, looking past week one to day 28 and beyond.
- Roblox is testing ranking by direct growth: "how many new players a game brings to the platform."

**RDC26: What We Announced**, DevForum staff post, **2026-09-11**.
https://devforum.roblox.com/t/rdc26-what-we-announced/4865880
- "lowering the Highly Engaged Player threshold from 250 to 100 this November."
- In August 2026, **28% of the top-100 games by hours and 33% of the top 1,000 had launched in the prior 90 days.**
- Game visits were up 55% year over year (12 months to 2026-06-30).
- **Early testing (late 2026):** "Invite up to 10 age-checked friends of similar ages to test your game early, before you publish."
- **Minimum draw distance (late 2026):** a 500-stud minimum, more than double today's 200. Plan sightlines and performance budgets for it.

### 1.2 Roblox Kids and Select launch gate

Creator Hub page, re-read 2026-11-25. It matches the memory note of 2026-11-23.
https://create.roblox.com/docs/production/publishing/kids-and-select
- A new game "is first made available only to age-checked users 16 and older."
- It becomes eligible for Kids and Select after **100 unique plays by highly engaged, age-checked players within 60 days**. "Highly engaged" means account tenure, playtime in your game, and a purchase anywhere on Roblox in the last 60 days. Engagement is evaluated hourly.
- **Expedited review costs 50,000 R$ per game** (refundable). The all-ages publishing fee is refunded automatically 90 days after the game becomes eligible, or 90 days after payment if it never does.
- Kids (5-8) gets only Minimal or Mild content. Select (9-15) gets up to Moderate.
- Background: accounts went global on 2026-06-16, and Roblox moves to IARC ratings later in 2026 (newsroom, https://about.roblox.com/newsroom/2026/06/age-based-roblox-kids-and-select-accounts-now-globally-available).

**What it means for design.** Your first 60 days are judged by **16+ players who already spend money**. They are the "older players who return to deeper games" that the age-aware ranker serves. A loop built for 7-year-olds will look weak in that window.

### 1.3 Retention and monetization analytics benchmarks

**Retention docs**, https://create.roblox.com/docs/production/analytics/retention (read 2026-11-25)
- D1 is the share of new users who come back after their first visit. D7 is measured on the 8th day and D30 on the 31st.
- To raise D1: "focus on your game's core loop, first-time user experience, and performance". Avoid long tutorials and get users to the fun "ideally in 5 minutes or less."
- To raise D7: work on the progression system, with clear short- and long-term goals and enough variety.
- To raise D30, the docs suggest "smaller updates on the existing mechanics every **2-4 weeks**, and bigger updates of new features every **2-3 months**". They also suggest social systems: trading, parties, guilds, PvP, tournaments and leaderboards.
- Cohort metrics include 7D playtime, 7D conversion and 7D/30D revenue per user.

**Benchmarks**, https://create.roblox.com/docs/production/analytics
- Each KPI shows a "similar experiences" band from the **50th to the 90th percentile**, updated daily.
- The docs' worked example is a D1 band of **12.4% to 24.1%**: half of similar games are at 12.4% or below, and 10% are at 24.1% or above. It's an illustration, not a current genre figure.
- **Benchmarks are not a direct discovery signal.**
- Check the live band for your own genre in the dashboard; don't use a fixed number.

**Field bars (Claims, from the 11-15 note).** Paxton treats about 30% D1 and about 30 minutes of playtime as a hit. Tizzy's Raise Anomaly started at 6-8% D1 and peaked at about 16% after fixes. Compared with the docs' example band, 16% is roughly the median and 30% is above the 90th percentile.

**Third-party context (Secondary).** GameAnalytics' 2025 Roblox report says short-session games (0-6 minutes) "rarely exceed one" session per user a day, and D1 retention falls below 10%. https://www.gameanalytics.com/reports/2025-roblox-report

### 1.4 Onboarding best practices (official)

**Onboarding**, https://create.roblox.com/docs/production/game-design/onboarding, and **Onboarding techniques**, https://create.roblox.com/docs/production/game-design/onboarding-techniques (read 2026-11-25)
- The three habits: teach the essentials, get to the fun quickly, leave them wanting more. Push anything non-essential into later sessions.
- **Visual elements** do the teaching instead of text:
  - Hello Kitty Cafe spotlights the target button, dims the rest and adds an arrow, instead of a sentence.
  - Jailbreak uses footprints to suggest the escape route.
  - Winds of Fortune's combat feedback: hit VFX, floating red damage numbers, a pulsing red screen at low health, and coins flying out.
- **Contextual tutorials** fire from play, not a fixed script. Squishmallows shows how to combine only once you hold two identical ones. The marketplace tutorial appears only when the player finds it.
- **Timed hints:** in "Plant", most testers pressed the first button within **10 s**, so a highlight appears at **11 s** for the rest.
  - Highlight a feature only if the player hasn't used it in their first **two sessions**.
  - Show each hint once, and only to players who need it.
- **A/B test the numbers** with Experiments and Configs. The docs' example compares a 5 s and a 10 s hint delay. Configs change values without restarting servers.
- Experiments can also test starting currency per new-player group, to see which amount keeps more players.

### 1.5 RDC 2026 announcements that change game design

Sources: keynote and RDC26 recap (both 2026-09-11), and the Moments post (2026-07-28).

| Announcement | What Roblox said | Design consequence |
|---|---|---|
| **Pre-roll video ads** (coming soon) | "short, skippable, mobile-first video ads that run while your game loads." No code needed. "Roblox Plus subscribers won't see pre-roll ads." | Every join may now start with a 5-15 s ad. The first screen after the load is even more precious: no second black screen, no long intro cutscene. The ad is passive income on top of your own sales. |
| **Play on the Web** (late 2026) | "anyone who clicks can start playing immediately in Chrome, with no app or install required." Other browsers follow. | Links shared on TikTok and Discord become one tap to play. Combined with the "new players brought to Roblox" test, an off-platform clip with a direct link may become a ranking lever. Test on a laptop browser with keyboard and mouse. |
| **New-player growth test** | Ranking "how many new players a game brings to the platform." | A test, not a launched signal. Make the first 60 s understandable to someone who has never played Roblox: no Roblox-insider jargon, and the controls taught by the world. |
| **Moments tab** | Fully available in the US. A Join button on every clip. Creator videos "link directly to the games they feature". Experience Details Page videos are flowing into Moments. Moments is for age-checked 16+ only. | Your game page video is now a discovery surface. Design one 10-20 s clip-worthy moment (Success Formula law 40) and record it for the details page. |
| **Offline solo play** (mid-2027) | "Enable offline solo play alongside a live, multiplayer mode." | Solo-viable loops (law 33) gain another surface later. |
| **Standalone apps** (soon) | Publish games as standalone apps on mobile, PC and consoles. | Not actionable yet. |
| **2D tools** (late 2026) | Orthographic camera, animated image containers, sprite-sheet import. | Cheap 2D juice and UI animation without meshes. |
| **Roblox-provided discounts** (test expanded 2026-09-09) | Roblox funds discounts on passes and developer products. "Creators will continue to receive the normal payout based on the item's undiscounted price." Players see a Shop button with a blue dot when offers exist. | Free conversion help. Turn on the in-game shop button (Creator Hub > Monetization > Shop). https://devforum.roblox.com/t/roblox-provided-discounts-on-in-game-items/4861443 |
| **Managed pricing** | Price optimization and regional pricing under one opt-in. Regional prices are bounded at 30-100% of the default. It can't change hard-coded prices. | Never hard-code prices in scripts. Read them from the product so the tool can test them. https://create.roblox.com/docs/production/monetization/managed-pricing |

Money context (Official, keynote): creators earned about **$1.7B through DevEx** in the 12 months to 2026-06-30. Roblox Plus incentives paid creators over **300M Robux** in their first four months (to 2026-08-17). Roblox Wallet (daily USD payouts for eligible US creators aged 18+) rolls out late 2026. Press reported, from the same RDC data, that the **top 10 creators averaged $65.7M and the median creator made about $1,500** (Secondary, e.g. https://www.techspot.com/news/113855-roblox-top-creators-making-65-million-year-while.html).

---

## 2. What hit-makers say

Each dev, what they said, and how good the source is. Earlier notes cover more; this adds what's new.

### Splitting Point / Jandel (Grow a Garden)
Source: GamesBeat interview, 2025-09-07 (Claim), https://gamesbeat.com/janzen-madsen-interview/
- **Core loop:** "Everyone likes to farm, to watch something grow." The hook was "the garden growing offline, the persistent world", which he called "a novel concept for Roblox." You come back to bigger plants and new fruit, which is a built-in D1 reason.
- **Growth (Claims):** they partnered at "around maybe 500 CCUs". About 100k CCU within two weeks, "a million CCUs in about a month", and a 22.3M peak.
- **Cadence:** "We started weekly updates." He calls the game a live service.
- **Live ops lesson** (PC Gamer and NME, mid-2025; Secondary reporting a Discord post): Jandel apologised for "repetitive" event updates and promised a "new era" of deeper farming (incubator, fertiliser, an encyclopaedia). He set up **two dedicated events teams** so events wouldn't crowd out bug fixes and features. https://www.pcgamer.com/games/survival-crafting/robloxs-top-experience-grow-a-garden-is-shifting-into-a-new-era-and-promises-deeper-farming-after-a-series-of-disappointing-updates-i-hope-the-community-can-see-this-change-as-a-positive-attempt-to-keep-the-game-fresh-and-enjoyable-for-everyone
- **Lesson:** weekly events keep CCU up but burn out the audience if the base loop never deepens. This is Success Formula law 55 in action.

### Cracky4 and team (99 Nights in the Forest)
Source: Roblox DevForum "Creator Spotlight" (Official channel, team quotes). https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940
- **Origin:** the idea combined the "survive # of days" trend, Dead Rails, and a cozy forest. It started as a **one-week game jam in March 2025**, took about three months, and launched June 2025. That was half their usual six-month cycle, on purpose.
- **Team:** Cracky4 (design and art), ForyxeV (code), Viridial (building), plus one artist and one animator.
- **Feel:** the client applies hits and damage immediately, and the server verifies afterwards and can reject them. Responsiveness first, the same as Success Formula's hitbox law.
- **Cadence:** weekly updates. Before each one, a 45-minute weekend "Update Party" sandbox where the team talks with players, gives out items and finds bugs. The Halloween update shipped in three parts.
- **Advice:**
  - "No developer has a 100% hit rate."
  - "Playtest, playtest, and playtest again."
  - "Create situations where you can watch players when they don't know they are being observed."
  - Recognise when an idea "just isn't gonna work".
- **Numbers (Claim):** a 14M peak CCU. The 11-23 note adds: the first 20 minutes were meticulously planned, only 1% reach day 100, and they update the early and mid game first.

### Nosniy Games (RIVALS)
Sources: RoWatcher profile, written after March 2026 (Secondary), https://rowatcher.com/news/rivals-how-roblox-s-top-shooter-built-a-nearly-million-player-empire, plus the 11-23 note (Roblox "Game Changers", 2026-04-02).
- **Origin (Claim):** planned as a PvE zombie wave game, pivoted to PvP duels in late 2023. It launched to "a few hundred players" and the team "didn't find it fun" at first.
- **Cadence:** 19 major updates in 21 months, about one every 5 weeks. Updates ship on Fridays (Secondary). Seasons carry a Season Pass.
- **Monetization (Secondary):**
  - Cosmetic-only: Skin Cases at 249 R$, 22+ bundles, a Season Pass that reportedly returns about 5x its cost if completed, including currency for the next pass.
  - "No purchase gives a gameplay advantage." Players do complain the free unlock grind is slow.
- **Retention structure:** ranked mode needs Level 50 plus verification, with hidden MMR and visible Rank Rating. Input-based matchmaking separates touch, controller and mouse players. That's the console and mobile fairness rule applied to matchmaking.
- **Quote (co-owner SenseiWarrior, via RoWatcher):** "No trends, no drama, and definitely no stolen assets, just hard work and consistency."
- **Lesson:** the one hit here that didn't ride a trend took 2+ years and a full pivot. It's the exception, not a template for a solo dev.

### Spyder Sammy / BRAZILIAN SPYDER (Steal a Brainrot)
No primary developer interview was found. Everything below is **Secondary**.
- **Loop:** brainrots ride a conveyor, and you claim them or lose them. Traits (Galactic, Rainbow, Diamond) multiply income by orders of magnitude. **Rituals** need several players holding the right units to trigger a shared event (Beebom, 2025-12-31). https://beebom.com/robloxs-steal-a-brainrot-delivered-a-2025-masterclass-in-player-engagement-and-gave-uefn-a-second-wind/
- **Base protection (fan guides):** 30 s lock on join, re-lockable for 60 s, and +10 s per rebirth. A thief carrying a brainrot is slowed and the owner is alerted. On **2026-01-31** an anti-griefing system was added after players said progress could be wiped by things outside their control (Nerdschalk). https://nerdschalk.com/anti-griefing-system-in-steal-a-brainrot-stealing/
- **Admin abuse as content:** the 2025-08-23 "Admin War" with Grow a Garden had both games above 20M CCU and Roblox near 47M concurrent (Tubefilter and others). Beebom reports a 25.8M peak in October 2025.
- **Lesson:** steal-able progress is a huge retention and clip engine, but it needs a protection valve (lock timers, anti-grief) or it drives off the players who lose. Success Formula law 37 (safe zones and risky spaces) covers it. The 2026-01 anti-grief patch is evidence the original balance was too harsh.

### Tizzy (Build a Base and Steal; Raise Anomaly)
Source: sozai.app AI summaries of his YouTube videos, undated (Secondary; video dates not shown).
- "How I Keep My $131,230/mo Roblox Game Alive (Live Ops Tutorial)", https://sozai.app/transcript/roblox-game-live-ops-tutorial/
  - **Weekly cycle:** Saturday launch and plan the next. Sunday assign work. Monday-Wednesday build. Thursday ideally done. Friday internal playtest, then 8-10 core players. Saturday launch.
  - **Patches** go out the same day for bugs, exploits and balance. Don't wait for the update.
  - **Metrics he watches:** play days per user, play bounce (the title promise must be confirmed **within 30 seconds**), playtime per user, and 7-day acquisition and retention.
  - **Qualitative inputs:** Discord bugs, group forum, the Creator Hub **Feedback tab with AI summary**, and polls.
  - **Mistakes:** too pay-to-win; skipping playtests; building every suggestion; content that adds no engagement, like "a single skin"; going complacent.
- "I Made 3 Viral Roblox Games in a Row", https://sozai.app/transcript/made-3-viral-roblox-games/
  - **Funnel numbers (Claims):** only about 60% bought the first treadmill and 26% upgraded the plot, because the first upgrades were too expensive or unclear. D1 went from 6-8% to about 16% after an onboarding overhaul.
  - **Onboarding fixes:** auto-equip instead of the hotbar; starter food in the inventory, teaching where food comes from only when it runs out; a "wow" first upgrade (the anomaly grows **5x**); contextual tutorials triggered by a cash threshold or a full plot.
  - **Pricing (Claims):**
    - A **5 R$ stacking entry product sold 61,000 units**.
    - A scarce **1,000 R$** character became a top seller.
    - Adding whale products took ARPDAU from about 0.9-1 to about 2.0.
    - Cash packs and an overpowered food item hurt the economy.
  - **Misleading title:** the title's dollar promise overstated earnings by about $10-12k, and the mismatch drove early drop-off.

### Zyonic (Dodge or Die)
Sources: the vault's own transcript (`transcript_tiKyQC2Wqzs.txt`, 11-15 note) and a sozai summary (Secondary), https://sozai.app/transcript/successful-roblox-game-proof-not-luck/
- **Core loop:** found a fun physics mechanic first (an AlignPosition ball that follows you, which you dodge), then built rounds around it. He spent days on hit detection.
- **Growth (Claim):** about 50 CCU on ads, ads off, 900 CCU the first weekend, then 5-7k CCU and 20M visits about two months after launch.
- **Cadence:** daily updates from a player-feedback list.
- **Retention fixes (11-15 note):** a win streak that is lost if you leave; a cosmetic crate every few minutes; beginner, casual and pro servers; a battle pass and ranked mode. He **removed a tutorial that cut playtime by 2 minutes**.
- **Quote (vault transcript):** "A game that's genuinely fun is a lot more addicting" than manipulation.

### Paxton / LOL Beats Game (My Singing Brainrot)
Source: the vault's own transcript (`transcript_M1gQN_ygPT4.txt`, 11-15 note).
- **Method:** MVPs in under 2 weeks, often in 24-48 h. Sponsor immediately and let the numbers decide.
- **Hit bar (Claim):** about 30% D1 and about 30 minutes of playtime.
- **Failures:** a game with good stats died on a bad thumbnail and play-through rate (Roland Gnome, about 20k).
- **Ceiling:** trackers disagree about My Singing Brainrot's peak. The vault's transcript says 176k, and Rotrends shows 174.1k peak (read 2026-11-25), https://rotrends.com/game/7893515528. RoWatcher shows a much smaller figure, so treat any single tracker number with care.
- Success Formula law 75 says Jandel passed on investing because its sponsored stats lacked broad appeal.

### BuildbyJay
No new 2026 source surfaced in web search on 2026-11-25. Jay's claims are already in Success Formula laws 68-77 (added 2026-11-18). Nothing new is added here.

### Cross-dev patterns (what three or more of them do)

| Pattern | Who | Strength |
|---|---|---|
| Weekly update rhythm (or faster) plus same-day patches | Splitting Point, Cracky4, Tizzy, Zyonic (daily) | Strong (4 independent claims) |
| Playtests with a small core-player group before each release | Cracky4 (Update Party), Tizzy (8-10 core players), Zyonic (Discord) | Strong |
| Cut or delay tutorials; teach in context | Zyonic, Tizzy, Roblox docs | Strong (field data plus official) |
| Cheap entry product, then whale or limited items | Tizzy (5 R$ and 1,000 R$), BruceDevs and Vuuk (11-23 note) | Medium (claims) |
| A trend or familiar genre plus one new twist | Grow a Garden (offline growth), 99 Nights (survive-N-days + Dead Rails), Paxton (brainrot early) | Strong |
| Small scope; launch in weeks, not months | 99 Nights (1-week jam, 3 months total), Paxton (under 2 weeks), Zyonic (about a month) | Strong |

---

## 3. Mobile UI craft rules (concrete numbers)

Rules from Roblox docs first, then field practice. Button anatomy is already in `07 - UI UX/AI UI Skills Research`; this section covers layout and offers.

### 3.1 Screen zones and sizes

| Rule | Number | Source and date |
|---|---|---|
| Two-thumb layout: one thumb on the thumbstick, one on jump | — | Official, cross-platform design docs, read 2026-11-25. https://create.roblox.com/docs/ui/cross-platform-design |
| Keep important info and buttons out of the bottom-left and bottom-right corners | The default controls live in `PlayerGui.TouchGui` | Same page |
| Phone vs tablet reach | "A button placed 40% below the screen's top edge is reachable on a phone", but not on a tablet | Same page |
| Contextual action buttons sit next to the jump button | Docs example: AnchorPoint (1,1), **0.8x** the jump button's size, **20 px** left of it, only when `TouchEnabled` | Same page |
| Show a button only when it's needed (near a door or chest); prefer a ProximityPrompt | — | Same page |
| Jump button size preset | **70 px** when the smaller screen side is 500 px or less, **120 px** above that | DevForum users (not official), read 2026-11-25. Verify in Studio by measuring TouchGui |
| Top bar reserved height | Staff post said **36 px**; a commenter and the vault measured **58 px** (Studio 0.743) | Staff post 2024-07-17, https://devforum.roblox.com/t/3074034; vault UI note |
| Interactive ScreenGuis use `ScreenInsets = CoreUISafeInsets` (the default) | Keeps UI clear of the top bar and notches | Official, https://create.roblox.com/docs/ui/on-screen-containers |
| Touch target | **44 x 44 px rendered or bigger, 8 px apart** (about 82 px on a 1280x720 design canvas) | Vault UI note (cites RbxUI phone math); matches Apple HIG's 44 pt |
| Corner radius | UICorner **0.2** scale (staff example) | Staff post 2024-07-17 |
| Design order | **Mobile first**, then scale up. Use Scale plus `UIAspectRatioConstraint`. Use Offset only for strokes, icons and pixel-exact pieces | Staff post 2024-07-17; adaptive design docs |
| Console | Every action needs a gamepad or D-pad path, focusable controls, and prompts that swap to the active input's icons | Official adaptive design docs, https://create.roblox.com/docs/production/publishing/adaptive-design |
| Accessibility | Respect `GuiService.PreferredTextSize` (don't let a `UITextSizeConstraint` cap it), `ReducedMotionEnabled`, and the background-transparency preference. Keep high contrast and avoid thin fonts | Official, https://create.roblox.com/docs/production/publishing/accessibility |

### 3.2 HUD, shop, index and popups

From the Roblox UI/UX docs (https://create.roblox.com/docs/production/game-design/ui-ux-design) and the staff tips post (2024-07-17):
- **Four UI layers** (staff post):
  - **HUD** at the screen edges.
  - **Popups or modals** for quick decisions.
  - **Full-screen dialogs** for major systems (shop, index, inventory).
  - **Toasts or alerts** for brief notices that don't interrupt play.

  Use toasts for "+$500" and "New item!", and save modals for real choices.
- **Close buttons:** square, red, a white X, top-right only. This is the docs' own consistency example.
- **Unaffordable prices show in red.** Unusable buttons are greyed out.
- **Context swaps:** show only the buttons for the current state. The docs' soccer example shows Sprint/Tackle without the ball and Deke/Pass with it.
- **Big catalogues** (the index) get tabs plus search.
- **Group related offers by size and closeness.** The docs cite Tower Defense Simulator separating Daily Tower Skins from Daily Crates.
- **Warning:** "Excessive use of bright, moving elements might overwhelm and confuse players." Small screens "can easily get overwhelmed with excessive buttons, screens, and text."
- **Field pattern** (vault Tackle and Empire studies, not re-measured today): the left edge holds the stacked menu buttons (Shop, Index, Pets, Rebirth); the top-centre holds the currency plates; the bottom-centre holds the hotbar. Keep that convention, since players already know it (the docs: replicating familiar patterns means "experienced Roblox users will intuitively understand").

### 3.3 How to present offers within Roblox policy

**Hard rules** from the Monetization page (Official), https://create.roblox.com/docs/production/monetization, read 2026-11-25:
- Products must be "transparent, honest, and user-friendly."
- A discount "is not genuine if an item is always 'on sale' for the same amount of Robux". It "is not fair if it's only offered for a very short time" to pressure a purchase.
- "Don't claim that a subscription or item is almost out of stock" when it isn't.
- "Don't use a countdown timer that isn't accurate or automatically restarts for the same item."
- With minors, avoid pushy wording. The docs' swaps: "GET IT NOW" becomes "View Item", and "LAST CHANCE, ACT NOW" becomes "See Price".
- "Users must never be misled, confused, or pressured into purchases in ways they did not intend."

**Paid random items** (Official), https://create.roblox.com/docs/production/monetization/paid-random-items:
- Show "all possible outcomes and the actual numerical odds" **as percentages that total 100%, before** spending. This includes in-game currency that was bought with Robux (keys, spin tickets, re-rolls).
- **A bare (i) icon is not enough.** It needs a descriptive word ("Odds", "Chances").
- **Luck boosts and pity systems** count as probability modifiers. Explain them numerically before purchase, and the displayed odds "must also be dynamically updated when these items are active."
- Check `PolicyService:GetPolicyInfoForPlayerAsync()`. If `ArePaidRandomItemsRestricted` is true, offer a free earnable path, a disclosed fixed sequence, or direct purchase instead. Don't let restricted users trade the results.

**Field-tested offer shapes that stay inside the rules:**
1. **A tiny entry product.** Tizzy's 5 R$ stacking product sold 61k units (Claim). It breaks the "first purchase" barrier honestly.
2. **A real one-time starter pack.** One-time purchases fit passes (Official, developer products page). Show it after the first loop, not on join (Success Formula law 20). If you call it a deal, the comparison price must be real.
3. **Real limited items.** Tizzy's scarce 1,000 R$ character (Claim). The limit must be true, and any timer must be accurate.
4. **A personalised shop.** `RankProductsAsync` surfaces the most relevant items per user. Load it once at join because of the strict rate limit (Official, developer products docs).
5. **Odds on the card, not behind a button.** List the percentage on each slot; when many items share one rate, a single list-level line is allowed.
6. **Leave prices to Managed Pricing**, not scripts. Halving prices for a low-income country mix doubled Vuuk's revenue (Claim, 11-23 note), and Managed Pricing now does that automatically.

### 3.4 UI animation patterns

- **Feedback the docs endorse:** hit VFX, floating damage numbers, a pulsing low-health vignette, coins flying out (Winds of Fortune), and the spotlight dim with an arrow (Hello Kitty Cafe).
- **Respect `ReducedMotionEnabled`:** swap shakes and bounces for fades (Official accessibility docs).
- **The press, pop and fly-to-counter set** (vault cartoony recipe; Juice it or Lose it, section 4):
  - A button press squashes to about 0.93 scale.
  - Panels open with a fast overshoot.
  - Currency flies to its counter, then the counter pulses.
  - Keep each of these under about 0.3 s so input never waits behind an animation. This is a working rule from Swink's 100 ms responsiveness bar, not a Roblox number.
- **New late-2026 tools:** animated image containers and sprite-sheet import, for cheap animated icons and badges (RDC 2026).

---

## 4. Canon that transfers to Roblox

Only what maps onto a Roblox solo build.

| Source | The idea | Roblox translation |
|---|---|---|
| **King**, GDC 2024 (Wedekind and Guardiola, reported by mobilegamer.biz 2024-03-27): https://mobilegamer.biz/how-king-defines-a-good-candy-crush-saga-level-and-why-it-constantly-prunes-the-bad-ones/ | Fun and difficulty are measured separately: fun = "time to abandon" + "time to pass". Fixing the **100 least fun levels** gave "a very significant uplift in engagement". Short-term, harder levels raised conversions; long-term, easier levels kept more players. "Retention always wins." "Crazy hard levels never pay off." Level 65 was the top earner and the top churn point. "The longer the level is, the less likely it is to be fun." | Log time-to-quit per stage, area or upgrade. Every update, fix the worst 3 spots. Never put a paywall-shaped spike in the first hour: it earns today and costs D7. |
| **Supercell / Clash Royale**, Gamescom 2026 (Back and Russell, PocketGamer.biz 2026-08-24): https://pocketgamer.biz/we-killed-clash-royale-what-supercell-learned-from-failed-updates/ | Removing a loved feature caused "broken trust" even though reward access rose (59.8% to 67.4% of MAU got wild cards). Card level 16 plus Heroes backfired. "Don't ever take your community by surprise." Make unlock timing predictable. C.H.A.O.S. Mode (no progression strings) had some of the highest play rates. "Players want novelty they can master." | Announce removals and nerfs in Discord before shipping them. Prefer new modes or events that anyone can enjoy over new top levels that widen the gap. Publish unlock rules. |
| **Supercell, GDC 2026 session** "Recent Bets & Outcomes from Clash Royale": https://schedule.gdconf.com/session/recent-bets-outcomes-from-supercells-clash-royale/917002 | Coverage cites three lessons: more novel content, more accessible progression and features, simpler systems. | Same direction as above. Simplify before adding. |
| **Jonasson and Purho, "Juice it or lose it"** (2012; GDC Vault listing 1016487) and **Nijman, "The Art of Screenshake"** (INDIGO 2013) | One plain breakout game is transformed purely by layering tweens, particles, sound, screen shake and squash. Nothing about the rules changes. | Juice is a cheap multiplier for solo devs. Build the plain loop first, then add a juice pass. Gate shakes behind ReducedMotion. |
| **Steve Swink, *Game Feel*** (2008); definition via Pichlmair and Johansen, https://arxiv.org/abs/2011.09201 | Game feel is "real-time control of virtual objects in a simulated space." A correction cycle under about **100 ms** feels real-time; around 240 ms control breaks down (the thresholds come from secondary summaries). | Apply input on the client the same frame and verify on the server afterwards. This is exactly 99 Nights' hit model and the vault's hitbox law. Never put a server round-trip between a tap and its first visual. |
| **Celia Hodent, *The Gamer's Brain*** (Routledge 2017; GDC 2015-2017 talks): https://gdcvault.com/play/1024055/ | Two pillars: **usability** (can players perceive, understand and use it?) and **engage-ability** (motivation, emotion, game flow). Attention and working memory are limited; teach one thing at a time and reinforce it by doing. | It's the theory behind Roblox's onboarding docs. In the first session, test every screen for "can a new player tell what this does without reading?" Spread the learning across sessions. |
| **Celia Hodent, GDC 2016 "UX of Onboarding and Player Engagement"** (blog summary on Goodreads) | Onboarding is a learning curve to be planned and measured, not a tutorial screen. | Use funnel events on every step (Success Formula law 23). Use Experiments for the hint delays. |

Not used: no Riot retention talk with Roblox-transferable content was found in this session's searches. Raph Koster (*Theory of Fun*, "fun is learning") and Daniel Cook ("Loops and Arcs", Lost Garden, 2012) agree with the rows above, but weren't re-read today.

---

## 5. New laws to consider adding to the Success Formula

These continue the numbering after law 77. Confidence: **High** = official source plus independent field claims; **Medium** = official, or several claims; **Low** = one claim or secondary only.

**78. Design for day 28, not day 1.**
Since 2026-06-15, Recommended For You scores D1, D2-7 and D8-28 separately, plus play-through, session quality and spend. A game needs a reason to return in week 3: a growing collection, offline growth, ranked, a rotating event, or friends. Before launch, write down what a day-15 player is doing.
*Evidence:* Roblox newsroom 2026-06-15; RDC keynote 2026-09-11 ("past week one to day 28 and beyond"); Grow a Garden's offline growth (Jandel, 2025-09-07). **Confidence: High.**

**79. The launch audience is 16+ spenders: build the deep, returning loop first.**
The ranker is age-aware (older players get "deeper games they return to"). New games reach only age-checked 16+ until 100 highly engaged plays in 60 days. So the first 60 days are judged by older players who already spend. Short, shallow kid loops are judged by the wrong audience at launch.
*Evidence:* RDC keynote 2026-09-11; Kids and Select page (re-read 2026-11-25); Tap's 16+ targeting (11-23 note). **Confidence: Medium-High.** Extends law 73.

**80. Teach with contextual hints, never a front-loaded tutorial.**
Trigger each lesson from play: when the player holds the item, runs out, or hits a threshold. Time hints from measured data (Roblox's example: most act within 10 s, so the hint appears at 11 s). Show each hint once. A/B test the delay with Experiments. Delete any tutorial step that lowers playtime.
*Evidence:* Roblox onboarding-techniques docs (read 2026-11-25); Zyonic removed a tutorial that cost 2 min of playtime; Tizzy raised D1 from about 6-8% to about 16% with auto-equip, starter items and context triggers (Claims). **Confidence: High.** Sharpens laws 17-21.

**81. Offer honesty is a rule, not a style.**
- No "always on sale" prices.
- No timers that restart for the same item.
- No fake scarcity.
- Soft wording ("View Item", "See Price") for a young audience.
- Odds as percentages on the card, before spending, updated live when a luck boost or pity is active.
- A PolicyService fallback for restricted regions.

Breaking these risks moderation, and Supercell's 2026 talk shows how much trust lost to surprise monetization costs.
*Evidence:* Roblox Monetization and Paid Random Items pages (read 2026-11-25); Supercell Gamescom talk 2026-08-24. **Confidence: High.** Extends laws 28 and 53.

**82. Price ladder: a tiny entry product, a real starter pack after the first loop, then true limiteds, with prices left to Managed Pricing.**
Start with a cheap stackable item, then a one-time pass-based starter pack shown after the first loop, then genuinely scarce whale items. Don't hard-code prices; let Managed Pricing and regional pricing set them. Turn on the in-game shop button so Roblox-funded discounts (paid at full price) reach players.
*Evidence:* Tizzy (5 R$ product sold 61k; a scarce 1,000 R$ item a top seller; ARPDAU about 1 to 2 after whale products, Claims); Vuuk halving prices doubled revenue (11-23 note, Claim); Managed Pricing docs; Roblox-provided discounts post 2026-09-09. **Confidence: Medium.**

**83. Make the first 10 seconds after loading, and one 15-second clip, the priority assets.**
Pre-roll ads will now sit in front of the load (Plus subscribers skip them). Chrome play makes off-platform links one tap away. Moments and the details-page video put a clip in front of 16+ players with a Join button. Roblox is testing ranking on how many new players a game brings in. So spend polish on:
- the post-load first screen (no second loading wall, the fantasy visible at once; law 18),
- a recorded 10-20 s money-shot clip for the details page (laws 7 and 40),
- a test on a Chrome laptop with keyboard and mouse.

*Evidence:* RDC26 recap and keynote 2026-09-11; Moments post 2026-07-28. **Confidence: Medium.** The new-player ranking is a test, and pre-roll and Chrome play are not live yet.

**Possible amendment, not a new law (law 57, "Ship small changes frequently"):** add Roblox's own numbers, "smaller updates on the existing mechanics every 2-4 weeks, bigger feature updates every 2-3 months" (Retention docs). Note that hits run faster, weekly with same-day patches. Add Supercell and Jandel's warning that repetitive event-only updates burn the audience (law 55). **Confidence: High.**

---

## Open questions and things not verified

- **BuildbyJay:** no new 2026 material found by web search. His earlier claims stay as written in laws 68-77.
- **Spyder Sammy:** no primary interview found. Everything on Steal a Brainrot design is from press and fan guides.
- **Touch-control sizes (70/120 px) and top-bar height (36 vs 58 px)** aren't in the official docs. Measure TouchGui and the inset in Studio on the target devices before laying out a HUD.
- **When pre-roll ads, Chrome play and the new-player ranking go live** isn't dated beyond "soon" and "late 2026". Recheck the DevForum before launch.
- **YouTube transcripts:** `youtube_transcript_api` imports fine, but no new video was pulled this session. The dev transcripts relied on here are the vault's own copies plus sozai.app summaries, which are AI-written and undated.
- **Paid-random-items pity rules:** pity is listed as a probability modifier, but there are no separate guarantee rules. Treat any pity counter as needing live, numeric disclosure.
