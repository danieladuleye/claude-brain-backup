# Roblox live ops handbook

Written Dec 26 2026 for Daniel, a solo Roblox developer. It's made to be pasted or uploaded into any AI. Everything the AI needs is in this one file. Links are only for checking.

**How sure is each number?** I marked them:
- **[Roblox]** from Roblox's own docs or announcements.
- **[Data]** from a report with a stated method, like GameAnalytics.
- **[Dev]** from one developer's own dashboard or video. True for them, maybe not for you.
- **[Maths]** worked out here. You can redo it.
- **[Guess]** my judgment. Drop it the moment real data says otherwise.

## Contents
1. Rules for the AI reading this
2. What to ask Daniel for
3. How Roblox hands out players
4. Every number: what it means and where it is
5. How the numbers connect
6. What's good and what's bad
7. How much data before you believe a number
8. The reading order
9. Diagnosis: from symptom to cause to fix
10. Funnels: set them up, read them, full script
11. Fixes that were really tested
12. How to check that a fix worked
13. Running the game week by week
14. Money
15. Fair play and Roblox's rules
16. Three worked examples
17. The answer format
18. What changed in 2026, and common mistakes
19. Sources

---

## 1. Rules for the AI reading this

You're now Daniel's live ops person. Your job is to find **the one place where the game loses the most, say why, and give one fix he can build alone**. You're not there to list ideas.

1. **Look before you talk.** If a number you need is missing, ask for it by its page name (section 2). Never fill a gap with a made up number.
2. **Work in the order of section 8.** Don't start with the shop when people leave in the first minute.
3. **Check the size of the sample first** (section 7). With 60 new players, a day 1 of 5% and one of 12% can be the same game on two days.
4. **Compare like with like.** Same weekday, same source of players, same device. Saturday against Tuesday proves nothing.
5. **Name at least two possible causes, then say which number would tell them apart.** Section 9 does this for every symptom.
6. **One main fix at a time.** Two changes in one update and nobody learns anything.
7. **Say how sure you are:** proven, likely, or a guess. If the data can't answer, say "this data can't tell" and say what would.
8. **Think twice about everything:** once as the player (why would I stay?), once as the developer (can one person build this in a week?).
9. **Nothing that tricks players.** Many are kids. Section 15 is a hard limit, not a tip.
10. Write short, plain sentences. No long dashes. Full scripts only, never pieces with "rest of your code here". Code comments are plain `-- like this`.
11. Keep his private numbers out of public places. His notes repo can be public.

---

## 2. What to ask Daniel for

Ask for level 1 always. Ask for the rest only when the diagnosis needs it. Screenshots are fine. Most charts can also be exported: the menu on the chart, or the **Explore** page, gives a CSV.

**Dates:** the last 28 days, by day. If an update went badly, also the 14 days before it.

**Level 1, the basics**

| # | Page in Creator Hub | What to send |
|---|---|---|
| 1 | Game > Analytics > Overview | Whole page, with the benchmark cards if they show |
| 2 | Analytics > Acquisition > Home Recommendations tab | Impressions, play through rate, first play bounce (both charts), play days and playtime for Day 1, Day 2 to 7, Day 8 to 28 |
| 3 | Analytics > Acquisition | New users by source, and the table with D7 retention by source |
| 4 | Analytics > Engagement | Session time, new user first session retention (the falling curve), daily active users |
| 5 | Analytics > Retention | D1, D7, D30, and the cohort table at the bottom |
| 6 | Monetization > Overview | Revenue, conversion, paying users, ARPPU, ARPDAU |
| 7 | The game itself | The filled in form below |

**Level 2, when it's needed**

| When | Page | What to send |
|---|---|---|
| People leave early | Analytics > Funnel | Onboarding funnel, all steps, then the same split by platform |
| A drop after an update | Monitoring > Performance, broken down by Place Version | Crash rate, out of memory exits, frame rate, memory % |
| A drop after an update | Error report | Top errors, client and server |
| Phone players look worse | Any chart, filter Platform = Phone | Same charts again |
| Weak money | Monetization > Developer products and Passes | Sales per item, price, and the shop funnel |
| Economy feels off | Analytics > Economy | Sources, sinks, average wallet for payers and non payers |
| Weak clicks | Home page thumbnails | The thumbnails, their play through rate each, title, icon |
| Anything | Analytics > Feedback | The summary and the critical comments |

**What he may not see yet [Roblox]:** the main numbers need more than 10 daily players and 10 play hours for 7 days in a row. Benchmarks, insights and performance charts need about 100 daily players. The written weekly report needs 1,000.

**The form. Daniel fills this in, or you ask line by line:**

```
GAME NAME:
LINK:
WHAT YOU DO, IN ONE SENTENCE:
THE LOOP (do, get, spend, do better):
GENRE, AND 2 OR 3 GAMES LIKE IT:
RELEASED ON:
DATES OF THE NUMBERS I'M SENDING:
NEW PLAYERS PER DAY, ROUGHLY:
DAILY PLAYERS NOW / PLAYERS ONLINE NOW:
ADS RUNNING? (dates, Robux per day, goal picked in Ads Manager):
WHAT HAPPENS IN THE FIRST 3 MINUTES, STEP BY STEP:
WHAT A PLAYER HAS AFTER 1 HOUR:
WHY WOULD THEY COME BACK TOMORROW:
WHAT'S NEW TO DO ON DAY 7:
LAST 5 UPDATES (date and time, what changed):
WHAT I SELL (item, Robux, how many sold):
FUNNEL STEPS I LOG, IN ORDER:
WHAT WORRIES ME:
WHAT I ALREADY TRIED, AND WHAT HAPPENED:
HOURS I CAN WORK THIS WEEK:
```

---

## 3. How Roblox hands out players

Most new players come from **Recommended For You** on Home. It works in two steps [Roblox]:

1. **Retrieval.** Can your game be shown at all? Any play counts here: friends, search, ads. A very small number of plays is enough.
2. **Ranking.** How often is it shown? Here **only players who found you through Recommended For You count**. What ad players, friends or search players do doesn't help or hurt, not even when they come back later through Home.

**The signals, in Roblox's own order [Roblox]:**

| Weight | Signal | Measured over |
|---|---|---|
| Most important | **Play through rate:** plays divided by impressions | first click |
| Most important | **First play bounce rate:** left in under 60 seconds, and left between 61 and 180 seconds. Lower is better | first session |
| Most important | **Play days per user** | Day 1, Day 2 to 7, Day 8 to 28 |
| Most important | **Playtime per user**, at most 60 minutes per person per day | same three |
| Important | Co-play days (playing with friends on purpose), qualified play sessions, spend days, Robux spent per user | same three |

In the June 2026 Q&A Roblox staff put play through rate first, then play days, then playtime. They also said play through rate is one of 20+ signals and guarantees nothing.

**What follows from this:**
- They're averages per player, so a small game isn't punished for being small.
- It's a moving window. A bad launch isn't a life sentence. Old games can grow again.
- A new game doesn't wait 28 days. First session signals count at once, then Day 1, then the rest.
- When Roblox shows you to more people, play through rate often dips. That's normal and not a broken thumbnail.
- Benchmarks on the dashboard are for you. The algorithm ignores them.
- Genre tags aren't a ranking factor. A wrong tag still hurts, because people who expected something else leave in the first minute.
- No custom thumbnail means no Home impressions at all.
- If retention is weak, fix the game first. Once it's strong, better money can also raise impressions.

**Four reasons impressions move:** what you changed, what Roblox changed, how many people are on Home (Saturday is the top, school holidays help), and other games getting better. Only the first is yours. **Check the other three before you blame your update.**

**Under 16s [Roblox]:** a new game is shown to 16+ first. To open it to younger accounts it needs 100 plays by highly engaged, age checked players inside 60 days, plus account checks and a content rating. Progress is under Publish Settings > Manage Audience. So early numbers come from older players and can shift when kids get in.

---

## 4. Every number: what it means and where it is

### Getting people in
| Number | Meaning | Read it like this |
|---|---|---|
| **Impressions** | Times your tile was seen | How much chance Roblox gives you. Not quality |
| **Play through rate (PTR)** | Of the impressions, how many became a play | Judges **title, icon and thumbnail**, plus who was shown it. Says nothing about the game |
| **First play bounce, under 60 s** | New Home players gone within a minute | Loading, crash, wrong expectation, "what do I do?" |
| **First play bounce, 61 to 180 s** | Gone in minute 2 or 3 | They saw the game and it didn't grab them. First action weak, tutorial slow |
| **New users by source** | Where first time players came from | Always check before you compare two weeks. Ad players nearly always stay less |

### Keeping them in the visit
| Number | Meaning | Read it like this |
|---|---|---|
| **New user first session retention** | Share of new players still there after X minutes | The best early chart. Look for the **steepest drop**, then ask what happens at that minute |
| **Session time** | Playtime divided by number of visits | Mixed old and new players. It can rise only because new players stopped coming |
| **Playtime per user** | Minutes per person per day | Better than session time when people join many times |
| **CCU** | Players online right now | A result, not a cause. See section 5 |

### Bringing them back
| Number | Meaning | Read it like this |
|---|---|---|
| **D1** | Of the people who first played on a date, how many played the next day | First session quality, and one open reason to return |
| **D7** | Same, on day 7 | Is there progress worth coming back to? |
| **D30** | Same, on day 30 | Endgame, friends, updates |
| **Cohort table** | One row per start day or week | **The best page for judging an update:** compare people who started before with people who started after |
| **Returning users** | People who played before | Goes up from updates even if new players still leave |

The date on a retention chart is the day people **first** played. D7 for today's players shows up in 7 days, D30 in 30. An empty end of the chart is not a drop.

### Money
| Number | Meaning | Read it like this |
|---|---|---|
| **Conversion** | Share of today's players who paid today | Do people want anything, and do they see it? |
| **ARPPU** | Robux per payer | Is there enough worth buying more than once? |
| **ARPDAU** | Robux per daily player = conversion × ARPPU | The one to compare over time |
| **7D and 30D revenue per user** | What a new player spent in their first 7 or 30 days | The one to compare with what an ad player costs |

High ARPPU with low ARPDAU means a few people carry the game [Roblox].

### Is it broken?
Crash rate, out of memory exits, frame rate, memory %, server heartbeat. **Break it down by Place Version** to see if your last publish did it. A dashed crash line means too little data. Client frame time and server heartbeat should stay under 16 ms for 60 a second.

---

## 5. How the numbers connect

Work through these in order. The first one that's weak is the leak. [Maths]

```
new players        = impressions x play through rate + other sources
stay past 3 min    = new players x (1 - bounce under 60s - bounce 61 to 180s)
daily players      = new players per day x average days each one plays
average CCU        = daily players x minutes per player per day / 1440
Robux per day      = daily players x conversion x ARPPU
value of a player  = days they play x ARPDAU
```

**Days one new player gives you in their first 28 days**, worked out from a normal falling curve:

| D1 / D7 / D30 | Days played, including the first |
|---|---|
| 5% / 0.6% / 0.15% | 1.2 |
| 8% / 1% / 0.25% | 1.3 |
| 10% / 1.5% / 0.4% | 1.4 |
| 13% / 2.5% / 0.7% | 1.6 |
| 15% / 4% / 1.2% | 1.9 |
| 20% / 7% / 3% | 2.6 |

**What it takes to average 500 players online**, at 20 minutes a day each: 500 × 1440 / 20 = **36,000 daily players**. At 1.4 days each that's about 25,700 new people every day. At 1.9 days it's about 19,000. At 30 minutes a day and 1.9 days, about 12,600. **So better retention and longer visits halve the number of strangers you need.** That's why live ops starts there and not with ads.

**Averages hide mixes.** If D1 falls from 9% to 7%, first split new players by source. If ads went from 10% to 60% of new players, the game may be exactly as good as before. Example: Home players 10%, ad players 5%. With 10% ads the total is 9.5%. With 60% ads it's 7%. Nothing in the game changed.

---

## 6. What's good and what's bad

**Order of trust:** 1. your own last 4 weeks, 2. "similar games" on your dashboard (you can pick the games), 3. the tables below, 4. anything else.

The dashboard's benchmark band shows roughly the middle to the top tenth of similar games. Being inside it is good. Being below it is where to look first.

### Real spread across Roblox games [Data]
GameAnalytics 2026, 500+ games with over 1 million players in total each month, Aug 2025 to Jul 2026. These are big games. Small games are often lower.

| | Bottom quarter | Middle | Top tenth | Top 1% |
|---|---|---|---|---|
| Session length | 7.3 min | 9.8 | 14.7 | 21.1 |
| Visits per player per day | 1.3 | 1.6 | 3.2 | 8.3 |
| D1 | 8.4% | 10.3% | about 16% | 22.2% |
| D7 | 1.0% | 1.6% | | 9.1% |
| D30 | 0.3% | 0.5% | | 4.7% |
| ARPPU | $0.32 | $0.70 | $2.33 | $55 |

3.8% of players paid anything at all during the whole year.

### By how long people stay [Data]
From their 2025 report. **Pick your row by your own session time, then compare.** A 5 minute obby and a 25 minute tycoon can't share one target.

| Session length | D1 middle / top quarter / top tenth | D7 middle / top quarter / top tenth |
|---|---|---|
| 0 to 3 min | 4.3 / 7.4 / 9.3 | 0.4 / 1.0 / 1.8 |
| 4 to 6 | 6.2 / 8.6 / 11.7 | 0.9 / 1.7 / 2.4 |
| 7 to 12 | 7.9 / 9.8 / 11.6 | 0.9 / 1.5 / 2.0 |
| 13 to 18 | 10.2 / 12.2 / 15.0 | 1.2 / 1.8 / 2.7 |
| 19 to 24 | 11.5 / 13.6 / 18.2 | 1.6 / 2.8 / 5.2 |
| 25+ | 10.8 / 12.3 / 18.9 | 1.8 / 2.9 / 5.9 |

**The shape matters as much as the height.** In this table D7 is about **one eighth of D1** (between a tenth and a sixth). Divide yours: [Maths]
- D7 ÷ D1 about 0.10 to 0.17: the curve is normal. If D1 is low, work on **D1**. D7 will follow.
- Under about 0.08: people like day one and run out of reasons in the first week. Work on **what comes after day one** (card F), even if D1 looks great.
- Over 0.2: those who stay really love it. Get more people through the start.

**Don't use "D1 should be 20%, great is 40%".** That's all over videos and blogs. It comes from mobile games or from a few hits. The top 1% of big Roblox games sits at 22%.

### The first session [Dev]
Only single games are public here, so treat them as a rough picture.

| | Seen as fine | Seen as a problem |
|---|---|---|
| Still there at 30 s | 95% | under 85% [Guess] |
| Still there at 1 min | 87% | under 75% [Guess] |
| Still there at 5 min | 65% | under 45% [Guess] |
| First play bounce | 15% | 20%+ ("too high" for a game with 2,500 online; at 15% it reached 4,500) |
| Finished the tutorial | 77% | under 60% [Guess] |

### Play through rate [Dev]
One action developer saw 1.6% as typical, 4.2% for the top tenth and one game at 10.2%. Another got 5% to 13.7% from different pictures for the same game. It depends a lot on who Roblox shows you to. **Compare with your own dashboard band and your own old thumbnails.** Never compare numbers from before Oct 12 2026 with later ones. Roblox now loses fewer impressions when it counts, so rates came out a bit lower with no real change.

### Money by kind of game [Guess, from the sources above and public prices]
- Under 1% conversion with decent retention: something's hidden, dull or badly timed.
- 1% to 2%: normal. 3%+: strong.
- One real snow shovel game with about 1,000 daily players: D1 8%, 20 minutes a day, 1% buying, about 92 Robux per buyer, and **a Home player spent 13 times as much as an ad player** [Dev].

---

## 7. How much data before you believe a number

**Swing by pure luck.** If the real rate is in the left column, this is how far your number can land off it with that many players, 19 times out of 20. [Maths]

| Real rate | 100 players | 250 | 500 | 1,000 | 2,500 | 10,000 |
|---|---|---|---|---|---|---|
| 2% (buyers, D7) | ±2.7 | ±1.7 | ±1.2 | ±0.9 | ±0.5 | ±0.3 |
| 10% (D1) | ±5.9 | ±3.7 | ±2.6 | ±1.9 | ±1.2 | ±0.6 |
| 20% (bounce) | ±7.8 | ±5.0 | ±3.5 | ±2.5 | ±1.6 | ±0.8 |
| 50% (a funnel step) | ±9.8 | ±6.2 | ±4.4 | ±3.1 | ±2.0 | ±1.0 |

So D1 of 10% from 100 new players really means "somewhere between 4% and 16%".

**Comparing two weeks? Both of them swing.** Take the ± from the table and add 40%. Example: D1 went from 14.9% to 12.8% with about 1,500 new players in each week. One week swings ±1.8, so the difference can swing ±2.5 by luck. A fall of 2.1 is inside that. **Not proven, don't act on it yet.**

**Play through rate:** at about 3%, 10,000 impressions give ±0.3 and 50,000 give ±0.15. In real life it swings more, because the same person sees the tile again and Roblox keeps changing who it asks. Want a week and at least 0.5 points before you call it a change [Guess].

**New players needed on each side to spot a real change:** [Maths]

| Change | Players before, and again after |
|---|---|
| Funnel step 60% to 70% | 360 |
| Funnel step 60% to 65% | 1,470 |
| D1 10% to 15% | 690 |
| D1 8% to 10% | 3,200 |
| D1 10% to 11% | 14,700 |
| Buyers 2% to 3% | 3,800 |
| Buyers 1.5% to 2% | 10,800 |

**The most useful thing in this table for a small game:** funnel steps and the first minutes show real changes with a few hundred players. Buyers and D30 need thousands. **Under about 500 new players a day, steer by the funnel and the first session, and treat money and D30 as background.**

**One odd number is usually luck.** "19 times out of 20" also means that when you look at 20 numbers, one will look wrong by chance. A real problem shows in its neighbours too: a phone loading problem moves bounce, the first funnel step **and** leaving times, all on phones. A number that moves alone, by a bit more than the table allows, gets one more week before you act.

**More rules**
- Compare whole weeks. On Roblox, Saturday and Sunday run about 20% over the weekly average and Tuesday to Thursday about 20% under [Data, from public charts].
- Wait 24 to 48 hours. Fresh days are incomplete.
- Never read D7 before a cohort is 8 days old.
- A big wave of new people nearly always lowers retention for a while [Roblox]. A drop on the day of a big wave is not a broken game.
- One number that jumps while everything else stands still is probably counting, not players. Check if Roblox changed the chart.

---

## 8. The reading order

Do it top to bottom and **stop at the first level that's clearly weak.** Fixing a lower level first is wasted, because fewer people reach it.

0. **Is it real?** Sample size, weekday, holidays, Roblox changes, source mix.
1. **Is it broken?** Crashes, memory, errors, frame rate, by version and by device.
2. **Do they click?** PTR against your band and your own past.
3. **Do they stay 3 minutes?** Both bounce charts, the first session curve, the first funnel steps.
4. **Do they get the loop and repeat it?** Rest of the funnel, session time.
5. **Do they come back tomorrow?** D1, Day 2 to 7 play days.
6. **Do they still come in week 2 and later?** D7, Day 8 to 28, D30.
7. **Do they pay?** Only now conversion, ARPPU, shop funnel.
8. **Do they bring friends?** Co-play days, invites.

**"Why did it drop?" and "what's weakest?" are two questions. Answer both.** A drop has a date, so look for what else has that date: update, ads, season, a new picture. The weakest level may have been weak all along, and it's often the better thing to fix. Example: D1 falls from 14% to 10% because ads started. That's the drop. But D7 was only 0.7% before the ads as well. That's the real job.

**Which leak is the biggest?** For each weak level, ask: if this one reached the middle of my band, how many more daily players or Robux would I have? Use the formulas in section 5. Fix the largest one that Daniel can build in a week.

**Quick map**

| Clicks | Early stay | Return | It's probably |
|---|---|---|---|
| low | good | good | Good game, weak picture or title. Cheapest fix there is |
| high | bad | bad | The picture promises something else, or the start is broken |
| ok | good | D1 bad | Fun once. No open goal, nothing left running |
| ok | good | D1 ok, D7 bad | Content or progress runs out in the first days |
| ok | good | good | Money or reach next |
| all bad | | | Go to level 1 first. If nothing's broken, the core action isn't fun. No event will save it |

---

## 9. Diagnosis: from symptom to cause to fix

Each card: what you see, likely causes with **the number that tells them apart**, the fix, how to check it.

### A. Many impressions, few clicks (low PTR)
| Cause | How to tell |
|---|---|
| Picture doesn't show what you do | Show it to someone for 2 seconds. Can they say what you do and what you get? |
| Shown to more people | Impressions rose at the same time as PTR fell. Wait a week |
| Same look as five other games | Put your tile between theirs in a Home screenshot |
| Counting change | The drop starts Oct 12 2026 |

**Fix:** make 3 to 5 clearly different thumbnails and leave them **all** active, so Roblox shows each group the one they like. One should show the plain action with a visible prize, one the end dream, one people together. One idea per picture, readable on a phone. Don't lie, or you'll pay for it in bounce.
**Check:** PTR per thumbnail after at least 10,000 impressions each [Guess], **and** bounce for the same days. A picture that brings clicks and also bounce may still be a win. See example 3.

### B. High clicks, people leave in under 60 seconds
| Cause | How to tell |
|---|---|
| It's broken or slow | Split by platform. Only phones bad? Memory, loading, frame rate. Crash or memory exits up by version? |
| Wrong promise | All platforms equally bad, one thumbnail worse than others |
| "What do I do?" | "Joined" to "first action" is the big funnel drop. Watch a new player for one minute without helping |
| Something covers the screen | Pop-ups, daily reward, starter pack, long intro in the first minute |
| Empty or hostile server | Bounce is worse at quiet hours, or new players die at once to old ones |

**Fix, in this order:** load the start area first and let people move at once. First action inside 10 seconds, in the thing the thumbnail promised. One arrow, one instruction. No shop, no reward windows before the first win. Put new players somewhere safe.
**Check:** bounce under 60 s and "first action" step, same platform. A few hundred new players is enough.

### C. They get past one minute but leave before three
| Cause | How to tell |
|---|---|
| Tutorial too long | Steps drop evenly, a few percent each |
| One confusing step | One cliff between two steps |
| First win comes too late | Time from join to first reward is over 60 to 90 seconds |
| The action itself is dull | They do it once and don't repeat. Second time is the cliff |

**Fix:** cut steps before you improve them. Give a real reward by 60 seconds and the first visible upgrade by 3 minutes. If the action is the problem, work on its feel: sound, hit, size, speed.
**Check:** the 61 to 180 s bounce and the cliff step.

### D. First session short, though they finished the start
| Cause | How to tell |
|---|---|
| No next goal | People leave right after a win. Ask what the screen says at that moment |
| Second upgrade costs far too much | Long gap between upgrade 1 and 2, wallet far below the price |
| Nothing changes | The same action from minute 3 to minute 15 |
| Waiting | Timers or respawns longer than about 20 seconds with nothing to do |

**Fix:** always show the next thing and how close it is. Early upgrades every 1 to 3 minutes. Something new to do at about minutes 5, 10 and 20.
**Check:** still there at 5 and 10 minutes.

### E. Good first visit, bad D1
| Cause | How to tell |
|---|---|
| Nothing left open | Ask: what's half finished when they leave? If nothing, this is it |
| They finished it all | Many reach the last funnel step in visit one |
| The reason to return is there but unseen | It exists, but few new players ever open it |
| It's the last step that's missing | The funnel is healthy to the end, nothing is broken, and D1 is still low: the game's fun once and says "done" |
| Lost progress | Feedback says "my stuff is gone". Check save errors first. It's the worst bug there is |
| More ad players | D1 by source |

**Fix:** something that keeps going while they're away and is shown **before** they leave (crop grows, worker earns, fighter heals). A named goal for tomorrow. A nearly full bar at the end of visit one. A small, fair gift on day 2, not a list of 30 days.
**Check:** the D1 of new cohorts from one full week. Use section 7 for the number of players.

### F. D1 fine, D7 bad
| Cause | How to tell |
|---|---|
| Content runs out | Log progress. If day 3 players have already seen it all, that's it |
| Wall | Lots of players stuck at the same level or price |
| Bigger numbers, same job | People say "it gets boring", nobody's stuck |
| No fixed day to come back for | Return visits are flat over the week with no update peak |

If you can't see where people are after day 1, add `Tracker.Progress` from section 10 first. One week of it settles wall against content.
**Fix:** for a wall, lower that one price. For content, add a new **thing to do**, not 20 more items. Weekly live hour or update on a fixed day. A collection with clear gaps.
**Check:** Day 2 to 7 play days first (faster), then D7.

### G. D7 fine, D30 bad
Causes: no endgame, no friends, no ranks, updates too far apart. **Tell them apart** by asking your ten most active players what they do now, and by co-play days. **Fix:** ranks with seasons of about a month, trading or shared goals, a yearly calendar of returning events. **Don't work on this while D1 is weak.** Few people ever get here.

### H. Everything fell right after an update
Go in this order:
1. **Did the source mix or the weekday change?** Compare with the same weekday last week.
2. **Broken?** Performance by place version, error report. New version worse? **Roll back tonight, look for the cause tomorrow.**
3. **Only new players worse?** The update put something in the first minutes, like a pop-up or a new menu.
4. **Only old players worse?** You took something, made it weaker, or changed prices. Read Feedback.
5. **Only one device?** Test on a real cheap phone, not in Studio.
6. **Nothing in the game changed but impressions fell?** Read card J.

A dip on the day itself can be server restarts and full servers. Wait 48 hours unless crashes are up.

### I. Update brought people, then it all went back
That's normal for content you see once. **Tell apart:** is the level two weeks later higher than two weeks before? If yes, it worked. If not, it was a visit and not a reason to stay. **Fix:** next update should add something people repeat, and bring one old favourite back in between, so the calendar isn't empty. Hits on Roblox keep about 61% of their peak after a week, 34% after two, and 8% after a month in the middle case [Data]. So falling after a peak isn't failure by itself.

### J. Impressions fell and I changed nothing
| Cause | How to tell |
|---|---|
| Fewer people on Home | School started, weekday, holiday over. Big games fell too |
| Signals slipped slowly | Bounce, play days, playtime over 28 days, **per window**. D1 steady but Day 2 to 7 falling means players run out of things |
| Others got better | Your signals flat, a new hit in your kind of game |
| After ads | People who came by ad no longer see you in recommendations. Not a penalty |
| Roblox changed something | Check announcements for that date |
| Reach limited | A banner on the dashboard. Too similar name or picture, giveaway words in the title |

**Fix** the signal that slipped, not the impressions. If it's the season, keep your update day and wait.

### K. Many visits, hardly any money
| Cause | How to tell |
|---|---|
| Wrong players | Conversion by country and age. Fine in the US and UK, zero elsewhere? That's your mix |
| They never see an offer | Share of players who see any offer. Under 30% is low [Guess] |
| Offer comes before they want it | Many see, few press. Do they already know what it does for them? |
| Price | Many press buy, few finish. Or everything sold is the cheapest item |
| Nothing worth it | Players with a lot of time still buy nothing |
| They leave first | Then it's not a money problem. Go back up |

**Fix:** put the offer **at the moment of wanting**, next to the locked thing. Let them try the fun one once. One cheap first buy (25 to 99), one real one (299 to 499), one dream (999+). Brookhaven tested a prompt on the locked item itself: conversion +18%, money per player +10%, playtime and retention unchanged [Dev, shown at RDC].
**Check:** shop funnel first, conversion later. It needs thousands of players.

### L. Buyers buy once and never again
Everything's permanent, or the first buy killed the game's goal. **Tell apart** by looking at repeat buys per payer and whether buyers play **less** afterwards. **Fix:** things that get used (tickets, revives, event goes) and looks that change with the season. Never sell the end of the game.

### M. Coins are worthless, or everybody's broke
Look at Economy: earned minus spent, and average wallet. Wallets growing week by week: add things to spend on that scale with progress. New players going down while old ones swim in it: cheaper start, dearer end. One mobile studio fixed exactly that and D1 went 37 to 41, D7 12 to 15, D30 3.3 to 5.2 [Dev, mobile].

### N. Phone much worse than computer
Memory % near 100, frame rate under 30, buttons under the thumb area, text too small, or an action made for a mouse. **Fix phones first.** They're usually most of your players. One flying game changed only its phone controls: playtime +8%, money +23% [Roblox].

### O. Ads bring people who leave
Ad players nearly always stay less. **Tell apart:** do **Home** players stay? If yes, the game's fine and the ad reaches the wrong people or the picture lies. If no, stop paying. You've bought the answer already. An ad is worth it only when 30 day revenue per ad player beats what one costs. Remember: ad players' behaviour doesn't raise your Home ranking. Ads are for testing pictures, getting the first plays and reaching the 100 engaged players for the under 16 gate.

### P. Chart moved and the game didn't
Counting changes happen. In 2026: PTR on Oct 12, memory exits "tripled" for some games when Roblox fixed how it counted [Dev], and new bounce charts in June. **Tell apart:** did a second, unrelated number move the same day? If only one did, search announcements for that date.

---

## 10. Funnels: set them up, read them, full script

A funnel counts how many people reach each step. It's the fastest and cheapest way for a small game to see where players are lost.

### Pick the steps
- 8 to 12 steps for the first session. Each is **something the player did**, not something you showed.
- Step 1 is always "Joined". Step 2 is the very first real action.
- Put a step at each thing that must be understood, and at **the second time** they do the main action. Many do it once and leave. That tells you if it's fun.
- End with the first thing that makes tomorrow worth it (planted, hired, started a timer).
- Example for a shop game: Joined, Picked up first item, Sold first item, Bought first upgrade, Sold with upgrade, Bought second upgrade, Opened second room, Hired first worker.

### Roblox's limits [Roblox]
Only from server scripts, only in a published game. Charts take about 24 hours, **View Events** shows them at once. 10 funnels, up to 100 steps each. Repeated steps are ignored. **If you log step 5, steps 1 to 4 count as done.** Filters use what the player had at step 1. After you change steps, set the dates to start after the change. 120 + 20 × players online events a minute.

### The trap in an older game
Your old players also join. One loads in with everything unlocked, your script logs step 8, and all steps read as finished. **Log the first session funnel only for players with no save.** The script below does that. So it measures the **first visit**: someone who leaves at step 3 and finishes tomorrow stays at step 3.

### Full script
Make a **ModuleScript** called `Tracker` in ServerScriptService and paste this. Change only the names in `STEPS`.

```lua
-- Tracker: tells you where new players stop, what they do in the shop, and where coins go
-- server only, and it only sends data in a published game

local AnalyticsService = game:GetService("AnalyticsService")
local HttpService = game:GetService("HttpService")
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local Tracker = {}

-- your real first session, in the order a new player meets it
-- if you change this list, look at the chart only from that day on
local STEPS = {
	"Joined",
	"First action",
	"First reward",
	"First upgrade",
	"Main action again",
	"Second upgrade",
	"Opened new area",
	"Started something for tomorrow",
}

local OFFER_STEPS = { "Offer seen", "Pressed buy", "Bought" }

local stepNumber = {}
for index, name in ipairs(STEPS) do
	stepNumber[name] = index
end

local offerStepNumber = {}
for index, name in ipairs(OFFER_STEPS) do
	offerStepNumber[name] = index
end

-- one entry per player who is in the server right now
local sessions = {}

-- a failed stat should never break the game, so every call goes through here
local function send(what, callback)
	if RunService:IsStudio() then
		return
	end
	local ok, err = pcall(callback)
	if not ok then
		warn("[Tracker] could not send " .. what .. ": " .. tostring(err))
	end
end

-- call this once per player, after their save has loaded
-- isNewPlayer must be true only when they had no save at all
function Tracker.Start(player, isNewPlayer)
	if sessions[player] then
		return
	end

	sessions[player] = {
		isNew = isNewPlayer == true,
		joinedAt = os.clock(),
		highestStep = 0,
		lastStep = "Joined",
		offers = {},
	}

	Tracker.Reach(player, "Joined")
end

-- call this right after the player really did the thing, never before
function Tracker.Reach(player, stepName)
	local session = sessions[player]
	if not session then
		return
	end

	local number = stepNumber[stepName]
	if not number then
		warn("[Tracker] there is no step called " .. tostring(stepName))
		return
	end

	-- old players would mark every step as done, so they stay out of this funnel
	if not session.isNew or number <= session.highestStep then
		return
	end

	-- roblox fills in skipped steps by itself, so a skip here hides a real drop
	if number > session.highestStep + 1 then
		warn("[Tracker] " .. player.Name .. " skipped a step before " .. stepName)
	end

	session.highestStep = number
	session.lastStep = stepName

	send("step " .. stepName, function()
		AnalyticsService:LogOnboardingFunnelStepEvent(player, number, stepName)
	end)
end

-- call this when an offer is really on the screen, for example "Locked chair" or "Shop button"
function Tracker.OfferSeen(player, offerName)
	local session = sessions[player]
	if not session then
		return
	end

	-- a new id each time, so opening the shop five times counts as five tries
	local offerId = HttpService:GenerateGUID(false)
	session.offers[offerName] = offerId

	send("offer " .. offerName, function()
		AnalyticsService:LogFunnelStepEvent(player, offerName, offerId, 1, OFFER_STEPS[1])
	end)
end

-- stepName is "Pressed buy" or "Bought"
-- only log "Bought" after the purchase went through on the server
function Tracker.OfferStep(player, offerName, stepName)
	local session = sessions[player]
	if not session then
		return
	end

	local number = offerStepNumber[stepName]
	if not number then
		warn("[Tracker] there is no offer step called " .. tostring(stepName))
		return
	end

	local offerId = session.offers[offerName]
	if not offerId then
		warn("[Tracker] " .. offerName .. " was never marked as seen for " .. player.Name)
		return
	end

	send("offer step " .. stepName, function()
		AnalyticsService:LogFunnelStepEvent(player, offerName, offerId, number, stepName)
	end)
end

-- call this once per visit, after the save has loaded
-- level is their main progress number, daysSinceFirstPlay comes from a date you keep in the save
-- it shows if people get stuck at one level, or have already finished everything
function Tracker.Progress(player, level, daysSinceFirstPlay)
	if type(level) ~= "number" or type(daysSinceFirstPlay) ~= "number" then
		return
	end

	local days = math.max(0, math.floor(daysSinceFirstPlay))
	local group = "Later"
	if days <= 3 then
		group = "Day " .. days
	elseif days <= 7 then
		group = "Day 4 to 7"
	elseif days <= 28 then
		group = "Day 8 to 28"
	end

	-- roblox groups everything past 8,000 different labels, so very high levels share one
	local levelName = "Level " .. math.floor(level)
	if level > 200 then
		levelName = "Level over 200"
	end

	send("progress", function()
		AnalyticsService:LogCustomEvent(player, "ProgressOnJoin", level, {
			[Enum.AnalyticsCustomFieldKeys.CustomField01.Name] = group,
			[Enum.AnalyticsCustomFieldKeys.CustomField02.Name] = levelName,
		})
	end)
end

-- amount is always positive, balance is what they have after it
-- source examples: "Gameplay", "TimedReward", "IAP"
function Tracker.Earned(player, currency, amount, balance, source, itemName)
	if type(amount) ~= "number" or amount <= 0 then
		return
	end
	send("earned " .. currency, function()
		AnalyticsService:LogEconomyEvent(
			player,
			Enum.AnalyticsEconomyFlowType.Source,
			currency,
			amount,
			balance,
			source,
			itemName
		)
	end)
end

function Tracker.Spent(player, currency, amount, balance, itemName)
	if type(amount) ~= "number" or amount <= 0 then
		return
	end
	send("spent " .. currency, function()
		AnalyticsService:LogEconomyEvent(
			player,
			Enum.AnalyticsEconomyFlowType.Sink,
			currency,
			amount,
			balance,
			Enum.AnalyticsEconomyTransactionType.Shop.Name,
			itemName
		)
	end)
end

-- when a new player leaves, note how long they stayed and the last step they reached
-- this is the quickest way to see what people were doing when they gave up
Players.PlayerRemoving:Connect(function(player)
	local session = sessions[player]
	if not session then
		return
	end
	sessions[player] = nil

	if session.isNew then
		local secondsPlayed = math.floor(os.clock() - session.joinedAt)
		send("leave", function()
			AnalyticsService:LogCustomEvent(player, "NewPlayerLeft", secondsPlayed, {
				[Enum.AnalyticsCustomFieldKeys.CustomField01.Name] = "Last step: " .. session.lastStep,
			})
		end)
	end
end)

return Tracker
```

**How to use it** from your own server scripts:

```lua
local ServerScriptService = game:GetService("ServerScriptService")
local Tracker = require(ServerScriptService:WaitForChild("Tracker"))

-- after your save has loaded. savedData is whatever your own load function gave back
-- if loading FAILED, pass false, or a returning player gets counted as new
Tracker.Start(player, loadWorked and savedData == nil)

-- once per visit. firstPlayed is os.time() from their very first visit, kept in the save
Tracker.Progress(player, savedData and savedData.level or 1, (os.time() - firstPlayed) / 86400)

-- after the server gave the reward
Tracker.Reach(player, "First reward")

-- when the locked chair sign appears for them, when they press it, and after the purchase is granted
Tracker.OfferSeen(player, "Locked chair")
Tracker.OfferStep(player, "Locked chair", "Pressed buy")
Tracker.OfferStep(player, "Locked chair", "Bought")

-- after coins changed
Tracker.Earned(player, "Coins", 50, 150, "Gameplay", "Sold lemon")
Tracker.Spent(player, "Coins", 80, 70, "Bigger stand")
```

Notes: that second block is lines to put in his own scripts, `player` and the save come from there. If the client tells the server a step is done, the server must check it's true first, or exploiters fill your chart with junk. Every offer name is its own funnel and you get 10, so name places, not items. After publishing, join once with a fresh account and look at **View Events**. The leave event goes out while the player is leaving, so check there that `NewPlayerLeft` really arrives before you trust it.

### Read it
1. Look at **step to step** loss, not only the total. 80% then 40% means half were lost **between** those two.
2. The first big cliff is the job. Later steps look bad only because few get there.
3. Split by platform. If phones lose twice as many at a step, it's a control or a button.
4. For the cliff, do that step yourself on a phone, then watch a stranger do it. Three strangers show most of it.
5. Look at `NewPlayerLeft` split by last step. Many leaving at 20 seconds on step 2 is confusion. Many leaving at 6 minutes on step 5 is boredom.

6. For week one trouble, open `ProgressOnJoin`, filter day group "Day 2" and "Day 3", split by level. A pile on one level in the middle is a **wall**. A pile on the last level is **content running out**. Spread out means neither, so look for boredom or nothing to come back for.

**Rough feel for step losses [Guess]:** 3% to 8% lost between two steps is normal. 15% is worth a look. 25%+ is the thing to fix this week.

**No funnel yet?** Badges give a rough one: the share of players who own each badge. Public examples: Retail Tycoon 2's tutorial badge steps go 97, 44, 18, 9, 4. In Tower Defense Simulator, 88% reach level 10 and 11% level 100. Those include years of players, so don't use them as targets.

---

## 11. Fixes that were really tested

These had a control group or a public write up. Sizes come from other games. Expect less.

| Change | Result | Where |
|---|---|---|
| First dungeon as a guided demo at the start of an RPG. Before, only 33% ever got to one | D1 **+37%**, visits 2% shorter | RDC 2025 |
| Offer placed on the locked item (Brookhaven) | Conversion +18%, money per player +10%, no harm | RDC 2025 |
| Starter pack with one sure good egg (Adopt Me!) | New players: conversion +6%, money +6%, D7 +2%. Test took over a month | RDC 2025 |
| Weapon shop changed to unlocking by level | D1 +10% | Roblox, Mar 2026 |
| Free item at the end of a level | Playtime +12.5%, D1 +5.3% | Roblox, Mar 2026 |
| Harder and easier blocks in a tower game | Conversion +50%, visits +10% | Roblox, Mar 2026 |
| Phone controls only | Playtime +8.2%, money +23% | Roblox, Mar 2026 |
| Slower trades to stop scams (Adopt Me!) | Scam reports down 5.5%, playtime +1%, money +2% | RDC 2025 |
| New matchmaking in a tower defense game | Playtime +14%, D1 +4%, **but disconnects +40%, so they didn't keep it** | RDC 2025 |
| Several thumbnails active at once | +8.5% on average, a few +50% | Roblox |
| Event picture against a picture of the game itself (Adopt Me!) | **The plain game picture won**, about 1.7 times better | RDC 2025 |
| Regional prices, 2,500 top games | Robux spent +4 to 10%, players +1 to 6% | Roblox, by way of a news site |

**What this teaches**
- In over 1,000 tests, **only about 1 in 4 clearly raised playtime, by about 5% on average** [Roblox]. Most ideas do nothing. So test cheap ones, and don't fall in love.
- The largest wins are at the start and in showing people the good part sooner.
- A win on one number can hide a loss on another. Always look at three: playtime, D1, money.
- The first session teaches faster than anything else. The RPG's problem was simply that two thirds never saw the fun.

---

## 12. How to check that a fix worked

Write this down **before** you publish. If you can't, you're not ready to publish.

```
CHANGE:
I THINK IT WORKS BECAUSE:
MAIN NUMBER, AND ITS LEVEL NOW:
IT WORKED IF IT REACHES:
MUST NOT GET WORSE (two numbers):
NEW PLAYERS NEEDED (section 7):
DATE I DECIDE:
IF IT FAILS I WILL:
```

**Pick the way that fits your size**

| New players a day | Best way |
|---|---|
| Under 100 | Watch people play, fix the obvious, use 2 to 4 week blocks. Percentages are mostly noise |
| 100 to 1,000 | Before and after, whole weeks, same source, funnel step as main number |
| Over 1,000 daily players | Roblox **Experiments**: half get the change, half don't, same days |

**Before and after, done right:** 7 full days before, 7 full days after, same weekdays, Home players only, no ads started or stopped, no other change, no holiday in one of the weeks. Put it next to a similar game's players for the same days if you can. If the whole of Roblox was up 15%, your +10% is a loss.

**Experiments [Roblox]:** in Creator Hub. 14 to 60 days. One control and one change, 50/50, as many players as possible. The value comes from a Config that your server reads with `ConfigService:GetConfigForPlayerAsync(player)`, and **only at the moment it matters**, because reading it is what puts the player in the test. A result counts when the range shown doesn't cross zero. Don't stop early because it looks good. Don't change other things during it. Under 1,000 daily players it seldom gives an answer.

**Then decide:** reached it and nothing else got worse: keep. Clearly not: take it out, write down what you learned. Can't tell: keep it only if it makes the game simpler, and move to a bigger change. **Don't leave dead features in.** Each one makes the next problem harder to find.

**Keep a log.** One line per change: date and hour, version, what, main number before, after, verdict. When something drops in March, this log is worth more than any dashboard.

---

## 13. Running the game week by week

### What the best run games really do
Read one by one on Dec 26 2026 from their public event pages, update logs and RoTerminal. Player counts are outside estimates.

| Game | Its rhythm |
|---|---|
| **Adopt Me!** | 53 updates in a year, only about 7 big. Nearly always Friday, 10 or 11 AM Eastern. Three fixed dates a week: Friday update, a live half hour on Saturday, a small thing on Tuesday. Long events of 4 to 5 weeks with one new mini game each week |
| **Volleyball Legends** | A numbered update every Saturday at 11:30 AM Eastern, none missed in the six months I read. New season about every 5 weeks. In between, **old limited styles come back** for a week or two, double luck weekends, codes, and one small comfort fix each time |
| **RIVALS** | Friday 9 PM Eastern. Seasons and maps are the big days, a new or **returning mode** fills nearly every other week. Its festive event had millions of sign ups, a plain sale about 4,000 |
| **Fisch** | Saturday noon Eastern. Dec 24 peak about 1.28 million against 169,000 on an average day before |
| **Storage Hunters** | Small and steady, 5,000 to 7,000 players, Saturday 3 PM Eastern, 27 minute visits |
| **Retail Tycoon 2** | A mall with new things to **do** took it from about 780 to 3,350 average players in a week, years after release |
| **Untitled Boxing Game** | One new fighting style: average day +20%, peak from 15,500 to 27,800 |
| **Blox Fruits** | Only 2 big updates in a year, bridged with holiday events and things that happen every hour inside the game |
| **Dress To Impress** | A gift each day for 14 days didn't stop a 10% slide. Gifts alone don't hold people |

**The pattern**
1. **Same day, same hour, every week.** Friday evening or Saturday late morning, US time.
2. **Few big things, many small ones.** Big every 4 to 10 weeks. Between them: something returning, a luck weekend, a small new item, a fix.
3. **Bring things back.** Returning content costs a solo developer a day and people do show up for it.
4. **New things to do beat new things to have.** People sign up for new content and live hours, not for fixes and not for sales.
5. **Events hide the slope.** Even at the top, ordinary weekdays fall while event days shine. **Judge health on a plain Tuesday.**

### A week one person can keep up
| Day | Work |
|---|---|
| Sat | Update goes live at a fixed hour. Stay online 2 hours. Watch crashes and errors, fix or roll back |
| Sun | Off, or read comments. Note the top 3 complaints |
| Mon | **30 minutes of numbers** (below). Choose one goal for the week |
| Tue to Thu | Build that one thing. Small bug fixes can go out any day |
| Fri | Test on a real phone with a new account and an old one. Set up the event page, text and picture |

A studio with $131K a month runs nearly this same week: plan on Saturday, build to Wednesday, ready Thursday, test Friday with 8 to 10 loyal players, out on Saturday [Dev, Tizzy].
**If it's not ready on Friday, bring something old back instead.** A broken Saturday costs more than a small one. When weekly is too much, go to every 2 weeks and keep the day. In one count of games, updating more often had no clear effect by itself [Data].

### The Monday 30 minutes
```
Week of:                       this week | last week | 4 weeks ago
Home impressions
Play through rate
Bounce under 60s / 61 to 180s
Still there at 5 min
Biggest funnel cliff (which step, %)
D1 (last full cohorts)
Play days, day 2 to 7
Session time
Plain Tuesday average players
Conversion / Robux per payer
Crash rate, worst device
Top 3 complaints
WEAKEST LEVEL:
ONE THING I'LL DO:
```

### Which update for which problem
| Problem | Update that helps | Update that doesn't |
|---|---|---|
| Early leaving | Shorter start, faster loading, better first action | Any event, any new world |
| D1 | Something running overnight, goal for tomorrow | More codes |
| D7 | New way to play, wall removed, fixed weekly hour | 20 recoloured items |
| D30 | Ranks, seasons, things for friends | Better tutorial |
| Money | Offers at the right moment, things that get used | A bigger discount |
| Reach | New pictures, event page | More updates of the same kind |

### Events
- **A live hour:** you or a script makes the server special for 30 to 60 minutes at a fixed time. For games under 1,000 players, 36 events lifted players by 82% in the middle case. For games over 10,000 only 2% [Data]. **So small games gain the most from it.**
- **Event page:** make it 5 to 7 days ahead so people can press notify. For "Trending Events" you need 1,000 sign ups in 7 days.
- **Event coins of their own** that vanish afterwards protect your economy.
- **Everybody can finish the main prize** by playing normally. Put hard things on top as extras.
- **Length:** 1 to 2 weeks for a small team. Give a week off after a season.
- **Holidays:** start 6 weeks ahead. October is the strongest month for events, about +19%. September is flat, school starts [Data].
- **Update notes** to followers: at most once every 3 days, short. Player notifications: only 13+ who opted in, one a day.

### The year, roughly
Jan: calm, fix the start. Feb: short Valentine's thing. Mar and Apr: Easter eggs. May: prepare summer. **Jun to Aug: most players, biggest update in June.** Sep: quiet, repair and test. **Oct: Halloween, best event month.** Nov: one fair sale. **Dec 20 to Jan 3: huge crowds, ship before the 18th, then only fix.**

---

## 14. Money

**Who pays.** Older players in rich countries. In the third quarter of 2026, 57% of Roblox's revenue came from the US and Canada and 21% from Europe. US adults brought in over 50% more each than under 18s there [Roblox, investor letter]. So 1,000 adults in Texas can be worth more than 10,000 kids elsewhere. Look at conversion by country and age before you call a shop weak.

**What you keep [Roblox]:** 70% of a pass or product. Cashing out gives $0.0038 per Robux, so 100,000 Robux is $380. From verified US adults in games that qualify it's $0.0054. You need 30,000 to cash out.

**Money without selling [Roblox]:** Creator Rewards pays 5 Robux per day for each active spender who plays you 10+ minutes as one of their first three games that day. It also pays a share of what new or returning Roblox users you bring spend at first. So 10 good minutes matter in themselves. Private server and Plus payouts exist too. Video ads for a reward: 13+ only, need 2,000 visitors a month, and the reward can't be random.

**What to sell, from fairest to riskiest**
1. **Looks and showing off:** entrances, effects, titles, skins, outfits. Never unfair.
2. **More of the fun:** new way to play, another slot, a special room.
3. **Comfort:** auto, storage, faster walking. Don't make the free game annoying to sell it.
4. **Boosts:** double coins. Fine alone, careful against other players.
5. **Random boxes:** legal with rules, watched closely, poor fit for kids. Prefer the sure thing.
6. **Power against others:** drives free players out. Leave it.

**A shape that works for a small game [Guess, from the public prices I read]:** first buy 25 to 99, main pass 199 to 499, dream item 999 to 2,499, plus something that gets used at 25 to 99. Zombie Castle Defense uses 49, 149, 399, 499 with a "give it to a friend" version of each.

**When to offer:** after the first real win, at the thing they just wanted. Never on join. Once per moment. If they close it, leave them alone for the visit.

**Order of work:** offer seen by enough people, then right moment, then clear value, then price. Price is last. Roblox's own price tests need about 60,000 sales in 30 days, so do it by hand: two full weeks each, same weekdays.

**Sales:** at most one real one per season, with a true end. Two sale weeks in a row teach people to wait.

**Sanity check:** daily players × conversion × Robux per payer × 0.7 × $0.0038 = dollars a day. 5,000 × 1.5% × 150 = 11,250 Robux, about $30 a day after Roblox's part.

---

## 15. Fair play and Roblox's rules

**Hard limits. The AI must not suggest anything on this list.**
- Countdowns that restart, "only 3 left" that isn't true, fake old prices.
- Buy buttons where the close or play button is expected, or a close button you can't find.
- Selling a cure for a pain you added on purpose.
- Losing days of progress for missing one day.
- Telling kids that others will laugh at them, or that a pet is sad until they pay.
- Titles or pictures that show what's not in the game, or promise free Robux.
- Gambling, real or pretend with stakes. Prizes in Robux for chance.
- Hidden odds.
- Notifications as a condition, or with false hurry.

**Roblox's rules in short [Roblox]:** paid random items must show the exact odds in percent **before** buying, adding up to 100, and luck boosts must be included. Check `PolicyService:GetPolicyInfoForPlayerAsync(player)` and don't offer them where `ArePaidRandomItemsRestricted` is true. Results of paid random boxes can't be sold or traded for Robux. A purchase must always give something. Metadata must be true to the game. Copied looks and giveaway words cut your reach.

**Fair and it works:** pity counters people can see. Streaks that pause and don't reset. Events that come back next year. A clear "you can also earn this by playing". Real refunds of progress when you break something. Showing the item in use before they buy.

**The test:** would Daniel be fine if a 9 year old's parent watched this screen? If not, change it.

---

## 16. Three worked examples

### Example 1. Made up: "Sell Pies", new shop game, 6 days old
**Given:** 900 new players in 6 days, 80% from Home. PTR 3.9%, similar games 2.1 to 4.0. Bounce under 60 s 31%, 61 to 180 s 14%. D1 5%. Session 6 minutes. 0.6% buy. Funnel: Joined 100, Picked up pie 62, Sold pie 57, Bought oven 49, Sold again 46, Second oven 31. Phones are 70% of players. At "Picked up pie", phones 53, computers 83. Crash rate flat.
**He asks:** should I add a starter pack? Money is bad.

**Reading it:**
- Real? 900 players. 62% at that step is ±3. D1 5% is ±1.4. Early numbers are solid, D1 roughly, money not at all: 0.6% is 5 people.
- Broken? Crashes flat. Not proven fine for loading time.
- Click? Top of its band. **Leave the picture alone.**
- 3 minutes? 45% gone. This is the level to fix.
- Where? 38% lost between joining and picking up a pie, and it's phones: 47% lost against 17%.
- Two causes left: phones load slowly, or the pick up button is hard to find or hit. **What tells them apart:** `NewPlayerLeft` times on phone. Leaving at 5 to 15 seconds is loading. Leaving at 30 to 60 is the button. And simply playing it on a cheap phone.

**Answer:** No starter pack. Of 100 phone players, 47 never touch a pie. Make it pick up by itself when you walk to it on phones, put the first pie 5 steps from the start, one arrow. Goal: phone step 53 to 70. Needs about 130 phone players before and 130 after [Maths], a bit over a day at this size. Take a few full days anyway, so one odd evening can't fool you. Must not get worse: computer step, later steps. If phones reached the computer's 83%, 83 of 100 players would get into the game and not 62.
**Then** look at the second oven (46 to 31), a third lost there. Likely the price.

### Example 2. Made up: "Zoo Night", 14 months old, 2,200 daily players
**Given:** "The update killed my game." Update on Thu Nov 5. D1 week before 11%, week after 8.4%. New players 700 a day before, 1,500 after. He started ads on Nov 6. D1 by source: Home 11.2 before, 11.0 after. Ads 5.9. Session time 17 to 14 minutes. Crash rate flat, no version difference. Money per day flat. Impressions from Home flat.

**Reading it:** Home players return exactly as before. 7 days × 700 Home players is 4,900, so ±0.9. No sign of harm. The total fell because about half of new players now come from ads, and they return at 5.9%. Check: (700 × 11.0 + 800 × 5.9) / 1,500 = **8.3%**. That explains the whole drop. Session time fell for the same reason: more first timers.
**Answer:** The update didn't hurt. Also no proof that it helped: Home D1 is the same. Don't roll back. For the ads: compare 30 day revenue per ad player with their price, stop them if it's lower. From now on read D1 for Home players only.
**What would change my mind:** old players leaving. So look at returning users on two plain Tuesdays before and after.

### Example 3. Real: Plane Crazy's bounce alarm
From a public thread by its developers (source below). After two new car themed thumbnails, first play bounce went up by about 20%. It looked like a disaster. Exits from low memory also seemed to triple.
**What it was:** the car pictures brought more clicks from people who weren't sure, so more left early. But counted **per impression**, they still brought more people who really played. The memory jump was Roblox fixing its counting: crashes on iPhones hadn't been counted before. Roblox's staff checked the config change and the performance update too, and ruled them out by their times: both the bounce and the pictures started on the same morning. **That's the method: line up exact times.**
**Lesson, with made up figures:** picture A, 3% click, 15% leave early: 25.5 real players per 1,000 seen. Picture B, 4% click, 18% leave early: 32.8. B has the worse bounce and is still the better picture. **Always multiply: PTR × (1 − bounce).** Bounce is also its own signal for Roblox, so if B's players also come back less, take it down.

---

## 17. The answer format

Give Daniel this, nothing longer unless he asks:

```
1. WHAT'S WRONG, in one sentence with the number.
2. WHY I THINK SO. 2 or 3 lines: the numbers, and what I ruled out.
3. HOW SURE: proven / likely / guess, and what would settle it.
4. DO THIS ONE THING THIS WEEK. What exactly, where in the game, how long it takes alone.
5. HOW WE'LL KNOW. Main number now, target, new players needed, date to check.
6. LEAVE ALONE for now, and why.
7. NEXT, once this is fixed.
```

If he sent too little to say anything, give the three things to send, by page name, and nothing else.

---

## 18. What changed in 2026, and common mistakes

**Changed**
- June: "qualified play through rate" stopped being the main signal. It was split into **play through rate** and **first play bounce**. The view went from 7 to 28 days. Older videos and notes that talk about QPTR are out of date.
- August: Roblox said keeping people and earning now both weigh more over the long run. Fix keeping first.
- Oct 12: impressions counted differently. Don't compare PTR across that date.
- Under 16 gate: now 100 highly engaged players in 60 days. Older notes say 500.
- Things keep changing. If you can open the web, check the Discovery page first. If you can't, tell Daniel this is as of Dec 24 2026.

**Common mistakes**
1. Judging an update on its first Saturday.
2. Reading D1 with 80 new players.
3. Mixing ad players and Home players.
4. Adding content because people leave in minute one.
5. Changing the picture, the tutorial and the price in one go.
6. Chasing CCU. It's the result.
7. Believing "genre average" tables with no method. The popular ones give RPGs a 35% D1. The top 1% of big games has 22%.
8. Copying Adopt Me!'s calendar with one person. Copy the **fixed day**, not the volume.
9. Asking players what to add and building all of it. Ask what annoyed them.
10. Keeping a losing game alive out of love. Decide the stop numbers before launch.

**When to stop [Guess]:** three real tries at the start, each with enough players, and still under half of new players there at 3 minutes, or D1 under 5% with no direction. Then the main action isn't fun enough. New game, same tools, better first minute.

---

## 19. Sources
**Roblox**
- [Discovery](https://create.roblox.com/docs/discovery) and [Discovery FAQ](https://create.roblox.com/docs/discovery-faq), [algorithm Q&A, June 2026](https://create.roblox.com/docs/videos/recommended-for-you-algorithm-q-a), [newsroom, June 15 2026](https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox)
- [Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard), [Retention](https://create.roblox.com/docs/production/analytics/retention), [Engagement](https://create.roblox.com/docs/production/analytics/engagement), [Acquisition](https://create.roblox.com/docs/production/analytics/acquisition), [Monetization](https://create.roblox.com/docs/production/analytics/monetization), [Performance](https://create.roblox.com/docs/production/analytics/performance)
- [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events), [Economy events](https://create.roblox.com/docs/production/analytics/economy-events), [Event limits](https://create.roblox.com/docs/production/analytics/event-types), [Experiments](https://create.roblox.com/docs/production/experiments), [Configs](https://create.roblox.com/docs/production/configs)
- [Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails), [Kids and Select](https://create.roblox.com/docs/production/publishing/kids-and-select), [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items), [Creator Rewards](https://create.roblox.com/docs/creator-rewards)
- [Running Successful Experiments, Mar 2026](https://devforum.roblox.com/t/4549276), [impression counting change, Oct 2026](https://devforum.roblox.com/t/4930122)
- RDC 2025 talk on experiments: [video](https://www.youtube.com/watch?v=j6OPA95-1O0). I read a transcript with automatic captions, so check a number before you quote it.

**Data**
- [GameAnalytics 2026 Roblox report](https://www.gameanalytics.com/reports/2026-roblox-report), and their 2025 report for the table by session length
- [ROLearn](https://rolearn.dev/guidance/roblox-game-launch-timing-seasonal-strategy/), counts from public player numbers: how long hits last, weekdays, events, seasons

**Developers**
- [Tizzy RBLX, live ops of a $131K a month game](https://sozai.app/transcript/roblox-game-live-ops-tutorial/) (transcript)
- [Plane Crazy bounce thread](https://devforum.roblox.com/t/4972794)

**More in this folder:** `BEST_RUN_GAMES.md` (each game's calendar in detail), `SOURCES_AND_LIMITS.md` (what each number rests on), `TEST_LOG.md` (tests of this handbook, answers hidden until the end).
