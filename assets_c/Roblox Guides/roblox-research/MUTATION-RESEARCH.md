# The Mutation Formula — Market Research

Run: 2026-08-03. Window studied: roughly Feb 2025 → Aug 2026.
Dataset: `breakout-games.csv` (42 games). `Src` column: **T** = number pulled from a
tracker or press source today, **E** = my own estimate, unverified.

Numbers caveat up front: Roblox CCU figures come from third-party trackers that sample the
public API. Peaks and "recent" figures were captured on different days by different sources.
Treat every number as ±20% and directionally true, not exact.

---

## 1. Verdict on the thesis

**The core claim is correct.** Nothing in the last 18 months invented a genre. Every single
breakout in the dataset is a recombination. That part needs no defending.

**But the framing "Proven Genre + One New Mechanic" is the wrong shape, and it's the reason
most people who try this still fail.** The data says something more specific.

Look at what actually mutated in the four biggest new games:

| Game | What people say the mutation is | What it actually is |
|---|---|---|
| Steal a Brainrot | "collecting, but you can steal" | Your collection is *physically on a stand in the world* — the accumulate loop's output is the take-from-others loop's input |
| Plants vs Brainrots | "tower defense with brainrots" | **The corpse becomes your income generator** — the defend loop's output is the accumulate loop's input |
| Grow a Garden | "farming, but real-time" | The crop's *readiness* is a wall-clock event, so the accumulate loop's output is a scheduling loop's input |
| Animal Hospital | "FNAF meets spot-the-difference" | Correct diagnosis pays; wrong diagnosis kills — the vigilance loop's output is a job-sim economy's input |

None of these is "genre plus a twist." Every one is **two proven loops wired so the output of
loop A is the fuel of loop B.**

That's the real formula, and it explains the failures too. A twist bolted onto a genre gives
you one novelty beat, then the player is back in the genre. A fusion gives you a *compounding*
reason to do the thing, because every rotation of loop A now has a second payoff.

> **Mutation Formula v2**
> Loop A + Loop B, wired so that **A's output is B's input**.
> If you can't say the sentence "every time I ___, I get more ___ which makes my ___ better,"
> you have a twist, not a mutation.

Steal a Brainrot: "every time I steal, I get a better display, which makes me a bigger target,
which makes defending matter." That's a closed circuit. Compare with a hypothetical
"Grow a Garden but recycling" — every time I recycle I get… money. Open circuit. Dead.

**Your own three example mutations, scored by this rule:**

- *Grow a Garden → recycling* — open circuit. You correctly said "not enough." It's a reskin.
- *Steal a Brainrot → salvaging machines that break apart as you drag them* — **this one is
  actually close.** The breaking-apart is loop B: the longer the drag, the less you keep. That
  creates a real decision (route vs. speed vs. greed) and the output of the physics loop is the
  input of the economy loop. This is the strongest of your three.
- *Bubble Gum → inflate objects until they explode into materials* — half a circuit. Inflation
  produces materials, but materials don't make inflation more interesting unless they buy
  *bigger things to inflate*. Add that and it closes.

---

## 2. What Roblox's algorithm change actually says (one important correction)

You're right about the direction and I'd push it further — but **the word "novel" does not mean
what your framing assumes**, and this matters because it changes which door you're walking
through.

### 2a. The retention change — confirmed, and bigger than you said

Announced 15 June 2026. Recommended For You went from a **7-day** window to a **28-day** window,
scored in three phases: **Day 1 / Days 2–7 / Days 8–28**. Roblox removed "qualified play-through
rate" and replaced it with separate play-through rate and **first-play bounce rate**.

The tracked signals, all measured on players who *organically arrived from the Recommended For
You shelf*: playtime, play days, qualified play sessions, **intentional co-play days**, spend
days, Robux spent. Roblox published the relative weightings and shipped a Home Recommendations
Analytics tab so you can see your own score per signal.

Three consequences for a solo dev:

1. **"Intentional Co-Play Days" is now a named, weighted, dashboard-visible signal.** Not a
   nice-to-have. If your loop is solo-on-your-own-plot, you are structurally scoring zero on one
   of the six inputs to your own distribution.
2. **The measurement window is now longer than the iteration window in your playbook.** Your
   success formula says judge in ~2 weeks. The algorithm won't have an opinion about you until
   day 28. Both are still right — you iterate on your own funnel data at 2 weeks, but you don't
   get algorithmic lift until a month in.
3. **Cold start got harder.** Developers hammered this in the announcement replies: you need 28
   days of retention data to earn distribution, and distribution to generate 28 days of data. The
   practical answer is that *off-platform traffic at launch is now load-bearing*, not optional.
   TikTok/YouTube isn't marketing polish anymore — it's how you buy your way into the
   measurement window.

### 2b. "Novel games" — this is where the thesis needs correcting

Roblox's official definition: novel games "explore new genres, new gameplay mechanics, and new
visual styles on the platform" and are **"generally intended for older players."**

That last clause is the whole thing. Look at what Roblox actually funded in the 2026 Incubator
cohort (26 teams):

- **Octane** — open-world driving/car customisation
- **Cosmic Carnage** — vehicular combat / demolition derby
- **Fossil Force** — extraction shooter, Mesozoic
- **Drifters** — extraction shooter, PvPvE
- **Sky Pixel** — 2D farming/automation RPG
- **Aetherfall** — elemental open-world RPG

Extraction shooters. Car combat. 2D. These are **console genres being ported to Roblox for an
18+ audience**, not simulators with a fresh twist. Roblox backed it with a **42% DevEx rate
increase** on spend from US 18+ players in eligible games (from 8 June) and a dedicated
**"Standout Games" shelf** on Home.

**So there are two separate discovery economies right now:**

| | Mass lane | Novel lane |
|---|---|---|
| Surfaced by | Recommended For You (28-day retention, co-play, spend) | Standout Games shelf, curated |
| Audience | 8–16 | 18+ |
| Economics | standard DevEx | +42% DevEx on US 18+ spend |
| What wins | mutations of proven loops | genre imports Roblox doesn't have yet |
| Competition | brutal, thousands of entrants | thin, but needs fidelity + team |

Your mutation strategy is a **mass-lane strategy** and that's the correct call for a solo dev —
the novel lane wants high-fidelity 18+ production you're not set up for. Just don't use Roblox's
word "novel" as evidence for it, because they mean the other door. The evidence for the mutation
strategy is the chart, not the press release.

### 2c. The thing nobody says out loud

From the lifecycle data: **~80% of games that peaked in the Roblox top 50 during 2024 were not
in the top 200 by early 2026.** Collapse is the *default outcome*, not the failure case.

Three outcomes exist:
- **Sustained** — 20K+ CCU a year after a 50K+ peak (Fisch, Dress to Impress). Common factor:
  weekly/bi-weekly update cadence and seasonal events tied to real-world holidays.
- **Graceful** — settles at 5–15K after a 30–80K peak. Profitable. This is a *win* for a solo dev.
- **Cliff** — under 2,000 within 8–12 weeks. The default.

The single strongest predictor of 12-month survival among 2024 breakouts was **seasonal events**.
Not content volume. Not the mechanic. A calendar.

And the 90-day pattern: games that collapse spend days 1–30 rushing gamepasses onto peak traffic
while ignoring technical problems; games that survive spend days 31–60 shipping daily rewards and
first seasonal event, and days 61–90 standing up creator programmes and social features.

---

## 3. The loop taxonomy

You predicted 10–15 psychological loops carry almost everything. That's about right. From 42
games, here are the load-bearing ones, with saturation read:

| # | Loop | The feeling | Exemplars | Saturation |
|---|---|---|---|---|
| 1 | **Accumulate** | number goes up, visibly | Grow a Garden, Sell Lemons, Pet Sim 99 | Extreme |
| 2 | **Take from others** | someone else's loss is my gain | Steal a Brainrot, SaB Tycoon | High, still hot |
| 3 | **Pull the lever** | maybe this one | Sol's RNG, Kick a Lucky Block, Fisch, Fish It | Extreme |
| 4 | **Defend / hold the line** | it's getting through, do something | Plants vs Brainrots, Anime Vanguards | High |
| 5 | **Survive the night** | attrition, we might not make it | 99 Nights, Dead Rails, Evade | High |
| 6 | **Hide / hunt** | someone is looking for me | Forsaken, MM2, Flee the Facility | Medium |
| 7 | **Notice the wrong thing** | *something is off* | **Animal Hospital**, Unseen Liminality, Secure the Airport | **Low → filling fast** |
| 8 | **Master the input** | I got better at this | RIVALS, Blade Ball, +1 Speed, TSB | High, skill-gated |
| 9 | **Express identity** | look at me | Dress to Impress, Catalog Avatar Creator | Medium, hard to enter |
| 10 | **Inhabit a role** | I am someone else here | Brookhaven, Berry Avenue, Bloxburg | Winner-takes-all |
| 11 | **Grind the power curve** | I am becoming stronger | Blox Fruits, Evomon, Deepwoken | High, content-hungry |
| 12 | **Extract** | do I push or do I leave | Dead Rails, Fossil Force, Drifters | **Low on Roblox** |
| 13 | **Build / arrange** | I made this | Bloxburg, Sky Pixel | Low, but slow-burn |
| 14 | **Trade / deal** | I got the better end | Adopt Me, MM2 knives | Low as a *primary* loop |
| 15 | **Judge / sort / process** | correct or incorrect, and it's on me | Secure the Airport | **Very low** |

Notice: 14 and 15 have almost no primary-loop representatives at scale on Roblox despite being
enormous elsewhere (trading card games; Papers Please, Overcooked, PowerWash).

---

## 4. Where Loop #11 actually is

Four honest candidates, ranked.

### A. The vigilance loop, fused to accumulate, outside horror — STRONGEST but time-critical

Loop #7 just produced the platform's biggest 2026 breakout from nowhere: **Animal Hospital, peak
1.27M CCU, ~1.6B visits, 94% rating, built by a small group (Roytt / Animal Anomaly), from a
10 May 2026 launch.** That is the single most important data point in this entire research.

Why the loop is structurally excellent:
- **Content is nearly free.** An anomaly is a variant of an asset you already have. Session
  variation — the thing that kills most solo games — is solved by the genre itself.
- **It is intrinsically co-play.** Two players comparing notes about whether that thing is wrong
  is *the* gameplay. Straight into the Intentional Co-Play Days signal.
- **The clip writes itself.** The moment you let one through is the money shot, every time.
- **It is a fairness engine.** Unlike RNG, the player *could* have noticed. Losing is always
  their fault, which is why they immediately replay.

The risk is real and you should weigh it: the anomaly wave is *on right now*, and by the time you
ship you'll be shipping into clones. The defensible version is **not another horror clinic** —
it's the vigilance loop with a different failure state and a different setting. The unclaimed
version is vigilance where being wrong costs you *money and progress* rather than your life.

### B. Judge / process under pressure — cleanest lane, lower ceiling

Secure the Airport sits at ~42K CCU with reviewers calling it "surprisingly deep," and there is
essentially nothing else in the lane. Papers Please, Overcooked, and every "run the counter" game
in mobile prove the loop at scale off-platform. On Roblox it's near-empty.

Low ceiling on its own — but **A and B are the same loop family.** "Decide correct/incorrect
under time pressure, and be accountable for it." A is that loop with a monster behind it; B is
that loop with a queue behind it. The fused version is the strongest single idea in this document.

### C. Extraction — Roblox is literally paying for this

Two of the six named Incubator projects are extraction shooters. Roblox has decided this genre is
missing and is subsidising it. Dead Rails proved the appetite (1.3M peak) and then cliff-dropped,
which tells you the appetite is real and the retention problem is unsolved.

Not your lane — extraction needs combat feel, map production and a team. Noted so you know why
you'll see a wave of it, and so you don't accidentally compete with funded studios.

### D. Restore / repair — the biggest genuinely open hole

PowerWash Simulator, cleaning sims, restoration content — one of the largest engagement categories
on mobile and YouTube, and it has **no scaled Roblox representative in this dataset at all.** The
loop is: *thing is wrong → I make it right → visible before/after*. It's the same satisfaction
engine as accumulate, but the artifact is visual instead of numeric.

Why it's probably empty: it's solo, low-stakes, and has no obvious co-play or loss. Which means
whoever fuses it to a second loop takes an empty category. (*Restore + Take-from-others*: you
restore it, someone can take it. *Restore + Vigilance*: you have to spot what's wrong before you
can fix it — which folds straight back into A.)

---

## 5. Testing your committed game against all of this

**Stop the Robbers** — the TD where robbers loot the vault and run back out with the bag.

**Where it's strong.** Explode is genuinely solved: verb-a-noun title, universal fantasy, the
mechanic *is* the thumbnail. That's rarer than it sounds and you shouldn't undervalue it.

**Where the research says it's exposed — three things:**

**1. The mutation is a twist, not a fusion.** Run the sentence test: "every time I kill the
carrier, I get… my money back." The circuit doesn't close. Nothing compounds. Contrast Plants vs
Brainrots — the corpse *becomes* the income generator, so every kill permanently upgrades the
defence.

The fix is small and it's the highest-leverage change available to you: **make the recovered bag
convert into something you keep and can see.** Not "the money returns" — the bag becomes a
permanent vault trophy, a unit upgrade, a wall of recovered loot that grows across sessions.
Recovered ≠ refunded. Then the sentence closes: *every time I stop a getaway, my vault visibly
grows, which makes me a richer target, which makes defending matter more.*

**2. Co-play is the structural risk.** Six plots in a ring, each player defending their own
plot, is a solo game running next to five other solo games. Against a weighted, dashboard-visible
Intentional Co-Play Days signal, that's the pillar that'll hold you back — and it's the same
"Last" gap your own notes already flagged.

The strongest available fix, and it's the one that makes the whole game a *fusion*: **let a
player be the robber in someone else's lane.** That is Steal a Brainrot's engine applied to tower
defence, it makes your existing raid stack do double duty, and it turns your weakest pillar into
your differentiator. Worth prototyping before you build more content — it's a riskiest-assumption
test, exactly per your own playbook.

**3. The lane is not as clean as the commit note says.** Your memory records "no serious
traditional TD built on this exact steal-and-escape mechanic." Still true for the exact mechanic.
But **"steal-and-defend tycoons" is now a *named fastest-growing category*** and Plants vs
Brainrots hit ~9M CCU in that space. Read that both ways: the appetite is proven (good), and you
are not entering an empty room (plan accordingly). The escape-with-the-bag beat is still yours.

---

## 6. What I'd actually do next

1. **Prototype the robber-side co-play** in Stop the Robbers before any more content. One
   session. It's the riskiest assumption and it's the pillar the algorithm now weights.
2. **Make recovery permanent and visible.** Cheap change, closes the circuit.
3. **Put a seasonal-event calendar in the plan now**, not post-launch. It's the strongest single
   predictor of 12-month survival in the data, and it's a plan, not code.
4. **Set up off-platform traffic before launch.** Cold-start is now a 28-day problem. The clip
   for this game is trivially obvious (guard shoots the runner one step from the door) — that's
   an asset, use it.
5. **Park the vigilance/judge fusion as the next candidate**, not this one. Don't pivot — you're
   deep in a build with strong Explode. But it's the best-shaped idea this research found, and it
   is time-sensitive.

---

## 7. ADDENDUM — live chart snapshot, 2026-08-03

Pulled directly off Roblox's own Charts page (Up-and-Coming shelf + Top Playing Now),
not third-party trackers. Format: name — CCU, approval %.

**Up-and-Coming shelf (Roblox's own "these are rising" list):**
Build Your Backrooms 14.6K/97% · Unbox ASMR! 49.3K/96% · Brisket Survival 4.4K/77% ·
Endless GAMES 4.6K/94% · Paint your Friends! 8.5K/81% · Home Alone (Anomaly) 20.9K/94% ·
Garden Cleaner Evolution 7.4K/97% · Chrono Warfare Tower Defense 3.2K/93% ·
Clean Your Keycaps 8.6K/88% · Airport Tycoon 6.4K/94% · Block Breakout 3.6K/82% ·
Clark (Huss rooms) 3.4K/93% · Anime Astral Simulator 22.3K/97% · Bahkruums 657/94% ·
Super Power Tycoon 3.4K/92% · +1 Pickaxe Swing Escape 12.9K/92% · **Dig & Clean 10.3K/92%** ·
Win A World Championship 2.7K/87% · +1 Double Jump Bike Escape 6.5K/98% ·
Save Animals! 7.9K/93% · Verity 4K/81% · BikeLife Society 2K/95% · Warden 2.8K/94% ·
NPC Builders Demo 1.5K/83% · **Clean the Golf Yard 1.1K/95%** · Shred the Secrets 1.7K/86%

**Live patterns:**

1. **Cleaning / restoration is breaking out RIGHT NOW.** Four on the Up-and-Coming shelf
   simultaneously, plus Wash The House at 21.7K in Top Playing. Garden Cleaner Evolution was
   **created 17 July 2026** — two weeks old, 3.47M plays. Clean Crew (Feb 2026) 21.4M plays.
   Carpet Cleaning Simulator (Apr 2026) 28M plays. **The cleaning games hold the highest
   approval ratings on the entire chart** (97/95/92/96). Section 4D of this doc called this
   the biggest open hole; the charts show it filling in real time.

2. **ASMR / sensory satisfaction is its own category now.** Unbox ASMR 49.3K at 96%, by "ASMR
   Labs". Clean Your Keycaps. Garden Cleaner Evolution literally markets itself as "the
   ultimate ASMR relaxation game."

3. **The roll-place-defend fusion is validated and huge.** Build a base RNG — 28.8K at **98%**,
   the highest approval of any sizeable game on the chart. Loop: roll for items from weighted
   rarity tables → place on a grid → defend a core against waves → offline earnings → reinvest
   in luck. Build a Base and Steal 24.3K/95%. Build Your Backrooms 14.6K/97%.

4. **"+1 X Escape" is a cloned template.** +1 Speed Keyboard 205.6K, +1 Speed Monkey 38.6K,
   +1 Backflip Keyboard 16.4K, +1 Pickaxe Swing 12.9K, +1 Double Jump Bike 6.5K, +1 Fat Per
   Click 13.8K. Rule: every action permanently increments one stat and the world scales to it.

5. **"Anomaly" is now a franchise format, not a game.** Animal Hospital (Anomaly) 209.8K AND
   Home Alone (Anomaly) 20.9K on the rising shelf. Adjacent: Chameleon (museum
   spot-the-difference) 12.5K, Killer or Not 19.6K, Verity 4K.

6. Also rising: **merge** (Merge a Nuke 22.4K, Merge a Black Hole, Merge Shop), **unboxing /
   reveal** (Storage Hunters: Open World 32.7K/94%), **absurdly simple physics+RNG** (Throw a
   Coin 20.9K at 97%), **food/streaming sim** (Mukbang Game 42.9K).

**The gap inside the hot lane:** every cleaning game on the chart is an *open circuit* —
clean → money → better sponge. No second loop, no other players, no risk. Dig & Clean is the
only one with a fusion (dig → clean to reveal what it is → museum) and it's the one with a
real content engine. Nobody has fused cleaning to co-play or to loss.

## Sources

- [Optimizing Discovery: How Great Games Reach Millions of Players on Roblox — Roblox Newsroom](https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox)
- [Recommended For You Algorithm Improvements That Better Value Long-Term Retention — Roblox DevForum](https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575)
- [A Look at the 2026 Roblox Incubator Cohort — Roblox Newsroom](https://about.roblox.com/newsroom/2026/06/2026-roblox-incubator-cohort)
- [Roblox Announces New Incubator and Jumpstart Programs — Roblox Newsroom](https://about.roblox.com/newsroom/2026/03/roblox-announces-incubator-jumpstart-creator-programs)
- [Roblox Fuels Next Wave of High-Fidelity Games for Over 18 Players, Increases Qualifying DevEx Rate by 42%](https://about.roblox.com/newsroom/2026/04/roblox-fuels-high-fidelity-games-over-18-players-increases-qualifying-devex-rate-42)
- [The State of UGC Games (2026) — Naavik](https://naavik.co/deep-dives/the-state-of-ugc-games-2026/)
- [One Year on the Charts: What Really Happens After a Roblox Game Goes Viral — RoWatcher](https://rowatcher.com/news/one-year-on-the-charts-what-really-happens-after-a-roblox-game-goes-viral)
- [The Most Popular Roblox Games Right Now, Ranked by Live Players — RoWatcher](https://rowatcher.com/news/the-most-popular-roblox-games-right-now-ranked-by-live-players)
- [Most Played Roblox Games Right Now — BloxQuiz](https://www.bloxquiz.gg/stats/most-played)
- [Best Roblox Games of the Month, July 2026 — Rokoala](https://rokoala.com/post/2026/07/02/roblox-games-of-the-month/)
- [Animal Hospital (Anomaly) live stats — Rolimon's](https://www.rolimons.com/game/78515283254292)
- [Scaling from 1K to 100K CCU: A Growth Playbook — RoLearn](https://rolearn.dev/guidance/scaling-1k-to-100k/)
- [Roblox's Latest Breakout Game is Plants Vs Brainrots — MaxPower Gaming](https://www.maxpowergaming.co/post/roblox-s-latest-breakout-game-is-plants-vs-brainrots)
- [Roblox's Steal a Brainrot becomes first game to surpass 25m concurrent players — PocketGamer.biz](https://www.pocketgamer.biz/robloxs-steal-a-brainrot-becomes-first-game-to-surpass-25m-concurrent-players/)
- [Grow A Garden 2 has launched on Roblox — GosuGamers](https://www.gosugamers.net/entertainment/news/78614-grow-a-garden-2-has-launched-on-roblox-here-s-everything-new-added-in-this-sequel)
- [Sell Lemons Game Overview](https://selllemons.com/game-basics)
- [Animal Hospital (Anomaly) — Fandom Wiki](https://animal-hospital.fandom.com/wiki/Animal_Hospital_(Game))
