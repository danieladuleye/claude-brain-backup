# The Science of Roblox Games

Research run 2026-08-05. Eight parallel agents; seven returned, five were cut by API session
limits mid-run (legacy titans, the 2023–24 generation, failure/decay, clone dynamics,
exploiters/genre death). What survived is below.

**Provenance note:** three of the seven agents bypassed third-party trackers and hit Roblox's
own endpoints — `games.roblox.com/v1/games`, `/v1/games/votes`, `apis.roblox.com/game-passes`,
`groups.roblox.com`, and the explore/omni-search APIs. Those figures are first-party and exact.
Peak CCU comes from Rolimon's. Peak *dates* are often unavailable (RTrack sits behind bot
protection, RoMonitor is client-rendered) and are marked DERIVED where inferred.

---

## PART 1 — THE SEVEN LAWS THIS RESEARCH ACTUALLY ESTABLISHED

### Law 1: Being first is worth almost nothing. Being first *at scale* is worth everything.

The "+1 X Escape" family has a three-stage origin, and it is the single most instructive
sequence in this entire study:

| Stage | Game | Created | Peak CCU |
|---|---|---|---|
| The loop invented | `+1 Speed Escape` | 2024-12-10 | 14,800 |
| The keyboard skin added | `+1 Speed ASMR Keyboard Escape` | 2025-12-21 | 12,884 |
| **The breakout** | `+1 Speed Keyboard Escape` (SecretVerse) | **2026-01-18** | **7,263,327** |

SecretVerse invented neither the loop nor the skin. They launched **28 days** after the keyboard
version and out-scaled it **~560×**. Today the original sits at 303,302 CCU — the #4 game on the
platform — with 4.27B visits and 97.40% approval.

The corollary is equally hard: **the same template made ~135 other people nothing.**

### Law 2: The clone math is brutal and almost nobody survives it.

**140+ live "+1 ___" games** verified by place ID (Roblox's search API caps at 40 results per
query, so this is a floor, not a ceiling).

| Position | CCU |
|---|---|
| #1 (the original) | 303,302 |
| #2 (`+1 Speed Monkey Escape`) | 48,851 |
| #3 onward | **all under 16,000** |
| Median verified variant | low hundreds |
| **Modal outcome** | **under 50 concurrent players** |

Roughly **1 in 20 clones clears 5K CCU.** Documented flops in the family: `+1 Fire Per Click` — 0
CCU. `+1 Luck Per Click` — 0. `+1 Speed Keyboard Diamond Escape` — 0. `+1 Subscriber Per Click`
— 1. `+1 Oxygen Per Click` — 2. `+1 Speed Keyboard Escape` by XSpeed Games — **24 CCU on 1.89M
visits.**

The template is *literally for sale* (BuiltByBit resource #118247, "production-ready keyboard
escape simulator"), and clones ship the original's marketing copy verbatim, emoji for emoji.
**Cloneability is exactly why cloning confers no advantage.**

Reinforcing this from the platform side: Roblox's docs now state that games whose "metadata and
place files closely resemble existing games are no longer prioritized for recommendations and
might rank lower in search results," with active moderation ramping against copycats.

### Law 3: The mutation that pays is *player-authored risk*.

The cleanest natural experiment in the dataset — same collectibles, same tsunami, 113 days apart:

| | Escape Tsunami For Brainrots | Kick a Lucky Block |
|---|---|---|
| Launched | 2025-12-15 | 2026-04-07 |
| The threat | **fixed server timer** | **you kick it into existence at a strength you choose** |
| Peak CCU | 4,996,032 | 1,691,570 |
| Approval | **83.28%** | **95.26%** |
| Rank today | **#282** (8,358 CCU) | **#28** (29,320 CCU) |

Kick a Lucky Block's kick power sets *both* how good the loot is *and* how fast the wave chases
you. One lever, both dials. That single rule change is worth a 12-point approval swing and 254
places in the rankings.

The pattern repeats across every top performer:
- **Mine a Mountain** — reward is bound to altitude; altitude is bound to a depleting warmth
  meter. You choose how far up to push before freezing.
- **Merge a Nuke** — the merged object is simultaneously your income generator, your weapon, and
  the thing that can be stolen from you.
- **Dead Rails** — the safe zone only advances if you pay it, and the payment requires leaving it.

In every predecessor genre, threat is environmental and externally scheduled. The mutation is
handing the dial to the player.

### Law 4: Every mutation that worked is a rule about **time or the fail state** — never a theme.

| Game | The rule that changed |
|---|---|
| Dead Rails | The safe zone moves, and only if you feed it the resource you must leave it to collect |
| 99 Nights in the Forest | **Run length is purchasable with risk** — rescuing children shortens the 99 nights |
| Fish It | **The fail state is deleted** |
| Ink Game | Elimination **converts you to the other team** instead of ending your session |
| Kick a Lucky Block | You set the strength of the threat that hunts you |
| Practical Basketball | Shot outcome moves from stat roll to simulated physics + release window |
| Evomon | Permanent progress becomes a **resettable season** |
| **Anime Astral Simulator** | **Nothing** → peak 31,778 |

### Law 5: Deleting the fail state is a real, cheap, proven path — and the copycat can beat the original.

**Fish It vs Fisch** — different games, different groups, verified:

| | Fisch | Fish It |
|---|---|---|
| Created | 2024-03-13 | 2024-10-21 |
| Peak CCU | 1,273,618 | **2,716,766** |
| CCU today | 48,150 | **112,052** |
| Approval | 90.60% | 82.85% |
| **Avg session** | — | **61.91 min** |

The copycat peaked at **2.13×** the original and runs **2.33×** its live CCU today.

The mutation was subtractive. Fisch's core input is a skill minigame — balance a reticle on a
moving scale, miss and you lose the fish. Fish It removed the loss condition entirely: auto-catch,
infinite bobbers that are never consumed, islands packed tighter, POIs explicitly labelled. And it
republished rarity as transparent "1 in X" odds (Megalodon = 1 in 4,000,000) instead of tier names
— converting a skill test into an honest slot machine.

**61.91 minutes average session is 3–4× the Roblox norm and the highest in the study.** That is
the mechanical consequence of having no fail state: there is no natural stopping point.

Note the cost, though: 82.85% approval, the lowest of any billion-visit game in the set, with 12
game passes including a 50/245/545 luck ladder.

**Fusion is not the only path.** Dead Rails and 99 Nights (true multi-loop fusions) hit 1.48M and
14.15M. Fish It — **no fusion at all** — hit 2.72M. Fusion is the highest-ceiling path; friction
deletion on an already-validated loop is the second path and is dramatically cheaper to build.

### Law 6: Small stores win. Pass count is a proxy for how much the game trusts its own loop.

| Game | Passes on sale | Peak CCU |
|---|---|---|
| **99 Nights in the Forest** | **1** (199 R$ cosmetic) | **14,153,173** |
| Evomon | 3 | 106,161 |
| Dead Rails | 4 (all under 200 R$) | 1,476,198 |
| Ink Game | 7 | 810,470 |
| Practical Basketball | 7 | 115,987 |
| Fish It | 12 | 2,716,766 |
| **Anime Astral Simulator** | **19, all created day one** | **31,778** |

**The two biggest games have the two smallest stores.** 99 Nights monetizes 28.7 billion visits
through a single 199 R$ decorator pass.

And the timing spread is 471 days:

| Game | Days from creation to first game pass |
|---|---|
| Anime Astral | **0** |
| Fish It | 2 |
| Evomon | 21 |
| Dead Rails | 27 |
| 99 Nights | 88 |
| Ink Game | 164 |
| **Practical Basketball** | **471** |

Practical Basketball ran **sixteen months labelled "STRESS TEST" with zero monetization**, switched
the entire store on 2026-07-26, and hit its all-time peak of 115,987 **eight days later**. It is
the only game in the study that has not yet decayed.

This is corroborated at the platform level: Roblox stated on its Q2 2026 earnings call that
discovery was retuned to favour long-term retention over monetization, and **now actively reduces
impressions for high-monetization games.**

### Law 7: Approval % predicts the floor. Peak CCU predicts nothing.

| Game | Peak | Approval | Where it is now |
|---|---|---|---|
| Escape Tsunami for Brainrots | 4,996,032 | 83.28% | **#282** |
| Kick a Lucky Block | 1,691,570 | 95.26% | **#28** |
| +1 Speed Monkey Escape | 253,036 | **98.44%** | only clone in the family above 20K |

Decay is universal and brutal — **89% to 98.6% off peak** across every game studied. The business
is the plateau, not the spike. Peak CCU is a marketing number; the 30-day peak is the real one.

---

## PART 2 — HOW GAMES SURVIVE FOR YEARS

Two case studies, and they solve the same problem the same way.

### The Strongest Battlegrounds — 18.9B visits, created 2022-08-02

All-time peak **1,395,324 CCU — reached in year four**, after the 2026-05-17 update, following a
**~10-month content drought** that became a community meme ("the game is dying" videos, an owner
who announced an update for the joke date 21 Dec 2099).

**All ten characters are free. No gacha. No stat purchases. Nothing sold touches the combat
math.** The entire ~$5–7M/year comes from capes, emotes, kill sounds, emote slots, and a donation
leaderboard where #1 is granted an exclusive character.

What accumulates is **knowledge in the player's hands** — frame data, punish windows, wall-combo
routes. Perfect block → Critical Hit (3× damage) → another perfect block within ~4s → **Black
Flash (6× damage)**. Ragdoll cancels make every knockdown a mixup rather than a free combo.

### DOORS — created 2021-03-14, public 2022-08-10

Peak **381,720 CCU on 2023-01-29** — driven by the Hotel+ update, which was a **revamp of
existing content, not new content**. Survived a **19-month gap** between floors (Jan 2023 → Aug
2024). Currently 18,773 CCU with a 30-day average *below* current — i.e. trending up.

Procedural generation supplies infinite layouts; a fixed, memorizable entity roster supplies
mastery. Each entity trains a *different* verb — hide, wait longer, look at, look away, don't
move, move slowly, run, verify. The roster is a curriculum, not a difficulty stack.

### The transferable law

> **If the thing that accumulates cannot be lost, sold, or made obsolete, an update drought is
> survivable.**

TSB's progression lives in your hands. DOORS' lives in your memory. Neither decays. A lapsed
player returns at **zero cost** — nothing to re-grind, no catch-up wall. Compare a stat-grind
game where three months away makes your save worthless; that is what makes droughts fatal there
and merely embarrassing here.

> **Second law: sell the trophy, not the sword.** Neither game sells the thing that would break
> the mastery curve — and the mastery curve *is* the retention.

---

## PART 3 — THE BEHAVIOURAL SCIENCE

Graded by evidence strength. The folklore list at the end is as valuable as the confirmed findings.

### Tier 1 — strong, replicated, causal or near-causal

**1. Reward prediction error.** Schultz, Dayan & Montague 1997. Dopamine neurons burst to
*unpredicted* reward, show *no response* to fully predicted reward, and dip *below baseline* when
an expected reward is omitted. As learning proceeds the burst migrates backward to the earliest
reliable cue. Confirmed causally with optogenetics.
→ **A payout the player can predict is worth zero.** Put the production budget on the *cue*, not
the result screen. Vary reward magnitude, not just presence. Never signal a reward then withhold
it — omission is punishment, not tension.

**2. Wanting vs liking — the dissociation that *is* the compulsive/retentive distinction.**
Berridge & Kringelbach. Dopamine drives **wanting**; **liking** runs on opioid/endocannabinoid
hotspots (~1mm³ in rat) where dopamine manipulation does nothing. Near-total dopamine destruction
leaves liking reactions to sweetness completely intact — the animal simply stops working for it.
Deep brain stimulation of the nucleus accumbens in humans produces wanting without liking.
→ Badges, glowing chests and "spin available!" generate **wanting without liking**. Every wanting
cue must terminate in a real payoff or you are training extinction of your own cue. **Track return
sessions not preceded by a notification** — that number is your liking signal.

**3. Competence, specifically, drives continued play.** Ryan, Rigby & Przybylski 2006, Study 1 —
using a *behavioural* free-choice measure, not self-report: **competence β = .30, autonomy β =
.14.** Competence predicts what people do; autonomy predicts what they say they liked.
Caveat the industry never quotes: need satisfaction explains **R² = .45 for present enjoyment but
only R² = .10 for intended future play.** SDT is a strong theory of "this session felt good" and a
weak one of "will they come back."

**4. Ovsiankina resumption, ~67%.** Ghibellini & Meier 2025 meta-analysis, 59 publications.
→ End sessions on an unfinished, resumable task. But see the folklore list — the *memory* half of
this is dead, so persist the state and surface it explicitly on login.

**5. Endowed progress: 19% → 34% completion.** Nunes & Drèze 2006 car-wash field study, n=300 —
an 8-stamp card starting empty vs a 10-stamp card with 2 already applied, both requiring 8
purchases. Single study, no direct replication found.
→ Never start a bar at zero. Grant the first upgrade free and display it as "1 / 10 owned."

**6. Goal gradient — but only with explicit distance shown.** Devine et al. 2024 found the effect
**requires** explicit proximity information. A hidden or vague progress state gets you nothing.

### The single most actionable number

Loot-box spending × problem gambling: **η² = 0.051 in adults. η² = 0.120 in 16–18 year olds** —
Roblox's core demographic, and the strongest effect measured. Meta-analytic pooled r = 0.26, with
trim-and-fill correction *raising* it to 0.37.

Spending on **non-random** in-game items: **η² = 0.004.** An order of magnitude smaller.

> **Selling things is not the problem. Selling randomness is.**
> **Design rule: randomness free, certainty paid.** Earned rolls and variable loot magnitudes
> deliver all the prediction-error benefit at zero gambling-structure risk. Paid offerings stay
> deterministic. This is also exactly what Roblox's May 2026 odds-disclosure policy steers toward
> — and the earn-the-roll path is the policy's explicit exemption.

### Folklore — stop believing these

1. **"Variable ratio is the addictive schedule."** Over-extrapolation from pigeon data. Humans
   verbalise the rule and follow the rule, not the contingency. The clearest human PREE study
   found *faster* extinction. VR buys response **rate**, which is not a retention claim.
2. **"Zeigarnik — players remember unfinished tasks."** Meta-analytically dead: weighted recall
   ratio **0.99**, *dz* = 0.15 across 38 publications; interrupted tasks recalled at 49.16%, i.e.
   chance. The **resumption** effect (Ovsiankina, ~67%) is real. Designers want the right
   behaviour and cite the wrong effect.
3. **"21 / 66 days to form a habit."** 21 days is a 1960 plastic surgeon's anecdote. 66 is a
   median from a small self-selected subsample with an **18–254 day range**. A preregistered
   **four-laboratory** study (Pool et al. 2022) found **no effect of training duration** on human
   habit expression at all.
4. **"Cue → routine → reward → craving."** The craving term is Duhigg's synthesis, not part of the
   academic model.
5. **"Losses loom 2.25× larger."** λ varies systematically by context. The endowment effect turns
   out to be driven by market-price beliefs and choice uncertainty, not ownership attachment.
6. **"Near-misses keep players playing."** The best-controlled tests are null with **Bayes factors
   favouring the null** (Pisklak, Yong & Spetch: BF₁₀ = 0.92, 0.42, 0.34 across three
   experiments and a 66-year review). Near-misses are consistently rated *less pleasant than clean
   losses*. The effect appears only where the player had real or apparent control — so an *earned*
   near-miss teaches, and a manufactured one on a gacha reel is the weakest, most frustrating
   version.
7. **"Match challenge to skill → flow → retention."** Flow's own senior researchers say the
   construct is operationalised incoherently (Abuhamdeh 2020, 42 studies). No study shows measured
   flow predicting behavioural return. **Uncertainty** is likely the active ingredient, not balance
   — which converges with the RPE and PREE literatures.
8. **"GameFlow is a validated model."** A heuristic checklist validated by expert-rater agreement
   on two RTS games.
9. **"You have 30 seconds to hook a player"** and every D1 benchmark table. Vendor analytics,
   undisclosed sampling. Direction supported, numbers invented.
10. **"0.15% of players are whales funding 50% of revenue."** Marketing collateral. Heavy-tailed
    spend is real; those percentages are not findings.
11. **"Dopamine is the pleasure chemical."** Directly contradicted — see Tier 1 item 2.
12. **"Gaming addiction is widespread."** Best estimate for acute IGD: **0.3–1.0%**, with over
    two-thirds of players reporting zero symptoms, prevalence inflated by mischievous responding,
    and no prospective link to health outcomes over six months.

**The strongest habit lever that survives scrutiny:** context stability. Since training duration
failed replication, the defensible design is a **fixed real-world-clock event** — a weekend mode,
a daily reset at a consistent local hour, an hourly map wipe (which is exactly what Mine a
Mountain does). That supplies the external cue the psychology actually requires, and it is a
better bet than escalating login streaks.

---

## PART 4 — THE PLATFORM YOU ARE COMPETING INSIDE

### The June 2026 algorithm rewrite

Rolled out **15 June 2026**. Window expanded 7 → **28 days**, scored in three phases: **Day 1 /
Days 2–7 / Days 8–28**. Qualified play-through rate was removed and replaced with play-through
rate plus **first-play bounce rate**.

Roblox published the **ordering** (not numeric weights):

> **MOST IMPORTANT:** play-through rate · first-play bounce rate · play days per user · playtime
> per user
> **IMPORTANT:** intentional co-play days · qualified play sessions · spend days · Robux spent

Three mechanics that are easy to miss and change everything:

1. **Ranking counts only players who organically joined from the Recommended-for-You shelf.** Ads,
   virality, friends, search and teleports are excluded from ranking — though they *do* feed the
   **retrieval** stage, which decides whether you are considered at all. **Ads buy volume and
   candidate consideration. They cannot buy rank.**
2. **Playtime is capped at 60 minutes per user per day for ranking.** Breadth of days beats depth
   of hours. Grinding a whale past an hour earns you nothing.
3. **First-play bounce is a top-tier *negative* signal, bucketed at <60 seconds and 61–180
   seconds.** Roblox is explicitly telling you the first three minutes decide it, with the first
   sixty seconds weighted hardest.

Developer reaction in the announcement thread was overwhelmingly negative — reported losses of
75% of CCU and revenue, 800 → 400 CCU, 1,000–3,000 → 100–200. Cold start for a brand-new game
with no 28-day data is undocumented; devs asked repeatedly and were not answered.

### Publishing requirements changed on 19 May 2026

To publish to under-16 audiences (Roblox Kids 5–8 / Roblox Select 9–15) you now need **ID
verification + 2FA**, plus either **Roblox Premium for two consecutive months** or a **1,000
Robux refundable fee per game** — *and* the game must pass evaluation:

> **500 unique plays by highly engaged age-checked users within a 60-day window.**

Expedited review costs **100,000 Robux**. Every new game now launches to **16+ only** by default.
Under-16 reach is earned, not granted.

### The platform is contracting

| Q2 2026 | | YoY |
|---|---|---|
| Bookings | $1.6B | **+8%** (down from +55%) |
| DAU | 123M | +10% (down from a 152M peak) |
| Bookings per DAU | $12.66/qtr | **−2%** |
| Q3 guidance | $1.58–1.65B | **−14% to −18%** |

Management named the cause: **under-13 monetization collapsed**, and spend shifted off 2025's
high-monetizing viral hits. Roblox also withdrew full-year guidance citing "algorithm and safety
changes."

### Money, verified two ways

**Effective developer take is ~21%** of what the player spends — not 70%. (100 R$ pass → 30%
marketplace fee → 70 R$ → × $0.0038 DevEx = $0.266 on a ~$1.25 purchase. Cross-check: Q2 2026
DevEx fees $363M ÷ $1.6B bookings = **22.7%**.)

**The US 18+ rate is $0.0054 — a 42% uplift**, effective 8 June 2026. Combined with 18+ players
monetizing ~50% higher, a US adult player is worth **~2.1×** an under-13. **Eligibility requires
R15, a custom human rig with 15+ joints, a custom non-human rig, or no visible characters — R6 is
excluded.**

**The highest-yield SKU nobody uses:** local-currency subscriptions pay 70% in month 1 and
**100% from month 2** — roughly 38% of the player's dollar at standard DevEx, **~54% for US 18+**,
versus ~21% for a game pass.

Rough ladder at median monetization: **1,000 CCU ≈ $3–4K/month take-home. 10,000 CCU ≈ a
full-time studio. 100,000 CCU ≈ top-1,000-creator income.** The spread at identical CCU is
enormous — one forum-documented case ranges from 1,250 to 100,000 Robux/day at 1,000 CCU, an 80×
gap. **Design, not CCU, determines earnings.**

### Paid Random Items policy — 26 May 2026, global, Korea-driven

Every possible outcome and its **numerical probability must be displayed as a percentage before
purchase, summing to 100%.** Applies to indirect purchases (gems, spin tickets, keys). **Luck
boosts and pity systems must disclose their effects numerically and update displayed odds
dynamically while active.** Restricted markets (Australia, Belgium, Netherlands, UK, Brazil)
require a compliant alternative via `PolicyService.ArePaidRandomItemsRestricted`. Non-compliance
gets moderated.

**Exception:** randomized rewards for completing an action that involves no Robux payment need no
odds disclosure. That is the design escape hatch, and it is the same one Law 6 and the loot-box
science both point at.

---

## PART 5 — THE UP-AND-COMING LAYER, 5 AUGUST 2026

Pulled live from `apis.roblox.com/explore-api/v1/get-sort-content?sortId=up-and-coming`.

### The governing fact

> **You reach the Up-and-Coming shelf in 14–30 days from creation, or you never do.**

Median age on the shelf: **29.5 days.** Median CCU: **5,376.** Range 1,656–32,483. Of 26 games,
**22 are under 60 days old**; the distribution falls off a cliff after that, and the only two
entries older than 90 days are old titles re-entering on an update spike.

**There is no slow burn on Roblox.** If a game hasn't cleared ~2K CCU in its first month, it does
not arrive later.

Two shelf games are by **solo accounts** (Brisket Survival, NPC Builders Demo). Scale is not the
gate.

### The cleaning wave is the defining fact of August 2026

| Game | Created | Age | CCU | Approval |
|---|---|---|---|---|
| **Dig & Clean** | 9 Jul | 26d | **32,483** | 93.9% |
| Wash The House | 27 Jun | 38d | 28,559 | 90.9% |
| Garden Cleaner Evolution | 17 Jul | 18d | 16,850 | 97.1% |
| Clean Your Keycaps | 30 Jun | 35d | 12,243 | 89.2% |
| Shred the Secrets | 15 Jul | 20d | 4,292 | 86.6% |
| Clean the Animal Daycare | 17 Jul | 18d | 3,812 | 80.9% |
| Clean the Golf Yard | 6 Jul | 29d | 2,114 | 96.1% |

**Eight games, every one created between 27 June and 17 July 2026 — a three-week burst.** Approval
89–97% across eight independent implementations means the loop genuinely satisfies. **No example
above 50K yet.**

The leader is the one that fused: **Dig & Clean's cleaning is not the chore — it is the reveal
animation on a gacha roll.** You dig up an unidentified filthy object and scrubbing is how you
discover what you rolled. Cleaning welded to a variable-ratio reward schedule. It leads its family
by 4,000 CCU.

Verdict: **unclaimed, window open now, likely closes within 60–90 days.**

### Loop families on the shelf (n=40)

| Family | Count | Share | Best |
|---|---|---|---|
| Cleaning / restoration | 8 | 20% | 32,483 |
| "+1" training-escape | 7 | 17.5% | 14,637 (on shelf) |
| Tycoon / idle-build | 6 | 15% | 16,584 |
| Horror (3 sub-families) | 6 | 15% | 21,898 |
| Collect / hunt / sell | 4 | 10% | 10,282 |
| Social / creative / party | 4 | 10% | 8,163 |
| Management / auto-battler | 3 | 7.5% | 4,378 |

Cleaning and "+1" together are **37.5% of the entire shelf**; four families account for 67.5%.

### Families with no >50K example

| Family | Best | Verdict |
|---|---|---|
| **Cleaning / restoration** | 32.5K | 🟢 **Unclaimed** — 8 independent proofs of satisfaction, no definitive version |
| **ASMR / unboxing / sensory** | 31.9K | 🟢 **Unclaimed** — Unbox ASMR 96.9%, Mukbang 33.6K, none above 34K |
| **Two-sided UGC** | 16.6K | 🟢 **Unclaimed** — one example, **98.0% approval on 106,120 votes, highest in the study**, no competitor |
| Compilation portal | 7.7K | 🟡 Unproven |
| Nextbot liminal rooms | 3.9K | 🔴 **Dead on arrival** |
| Management / auto-battler | 4.4K | 🔴 Unproven |
| Mass-lobby party/luck | 8.2K | 🔴 Unproven (50 Player BINGO at **71.1%**, worst score in the dataset) |

**Build Your Backrooms** is the two-sided UGC example: you build a maze, other players run it,
your monsters catch them **while you are offline**, and that is how you earn. Players generate the
content other players consume, so content cost is structurally near zero. It is also the hardest
to build, which is precisely why it is unclaimed.

**Nextbot rooms are a trap.** Clark does **1.05M visits/day** and holds **2,911 concurrent** —
a **~4 minute average session**. Enormous churn, zero retention. Avoid the family.

### Structurally unusual games worth playing

1. **Build Your Backrooms** — two-sided UGC with offline PvE. 98.0% approval.
2. **NPC Builders Demo** — you don't build; you *direct NPCs* that build, "a structured algorithm
   from the toolbox made by me — in other words, **No, it does not use generative AI**." That
   disclaimer is itself a market signal.
3. **Coach a Fighter!** — "You do not control the punches—you watch the fighter." Deliberately
   removing direct control on a platform built on twitch input.
4. **Endless GAMES** — seven hypercasual minigames under one place ID with a rotating Game of the
   Day. Structurally a hedge against the discovery algorithm: A/B test seven loops while
   concentrating all retention signal into a single place. Title carries "[NO ADS]" as a selling
   point.

### Two other signals

**Ink Game has 21,879,250 favorites against 1,213,123 upvotes — an 18:1 ratio** when every other
game sits between 0.9:1 and 1.8:1. Almost certainly gating an in-game reward behind favouriting,
since favourites feed discovery. It also has the lowest approval in its set (79.32%), and three of
its seven passes sell competitive advantage in a PvP elimination game.

**Anime Astral Simulator is a deliberate algorithm reset.** The predecessor universe (peak 45,504,
53M visits) is now removed/private; a brand-new universe was spun up 2026-07-14 with all 19 game
passes created day one.

---

## PART 6 — WHAT THIS MEANS IF YOU'RE ONE PERSON

**Team sizes, verified:** 99 Nights in the Forest is **three friends from New Zealand**
(ForyxeV, Viridial, Cracky4 — Alec Kieft, Cameron Angland, Matthew Hufton) with only two prior
games; 99 Nights is a **66× jump** over their best. Dead Rails is RCM Games, a **two-person
credit**, with 25 prior titles and a 45× jump over their best. Two solo accounts currently sit on
the Up-and-Coming shelf.

**Pedigree correlates with mutation quality, not headcount.** The two fusion games came from teams
with real shipped back catalogues. The zero-mutation game came from a six-titles-in-25-months
shovelware pipeline that spun up its next title the same day this research ran.

### The decision rules that fall out

1. **Do not clone a hot template.** 1 in 20 clears 5K; the modal outcome is under 50 CCU; and
   Roblox now demotes near-duplicate metadata and place files.
2. **Do not hunt for an empty lane either.** Every obvious noun has 4–8 attempts already. Execution
   is the differentiator, not novelty — SecretVerse proved it at 560×.
3. **Change a rule about time or the fail state.** Theme changes buy ~30K CCU (Anime Astral is the
   control). Rule changes buy millions.
4. **Hand the risk dial to the player.** Worth ~12 points of approval and 254 ranking places in
   the one clean natural experiment available.
5. **Ship a small store, late.** The two biggest games have the two smallest stores. Practical
   Basketball waited 471 days and peaked 8 days after switching monetization on. Roblox now demotes
   heavy monetizers in discovery.
6. **Randomness free, certainty paid.** η² = 0.120 in adolescents vs 0.004 for non-random items.
7. **Optimise approval %, not peak.** Approval predicts your floor, and the floor is the business.
8. **Make what accumulates unloseable.** If a lapsed player returns at zero cost, a content drought
   is survivable — TSB survived 10 months, DOORS survived 19.
9. **Build for R15 or a 15+ joint rig** if you ever want the US-18+ DevEx uplift. R6 is excluded.
10. **You have 14–30 days from launch.** Plan the whole thing around that window, because the
    shelf does not accept late arrivals.

---

## PART 7 — WHAT DEVELOPERS ACTUALLY REPORT (verified post-mortems)

Every quote below was read off a live X post or retrieved verbatim from the Reddit archive.

### The 500-player gate is a wall, not a hurdle

Real counters reported by developers under the May 2026 publishing rules:

| Developer | Visits | Progress toward 500 |
|---|---|---|
| Poom (@pomarotte) | **240,000** | **240 / 500** |
| Poom (second game) | 210,000 (since 1 May) | 190 / 500, 11-min avg session |
| Evanbear1 | 30,000+ **and $370 of ads** | **70 / 500** |
| Barrybee | 19,000+ | *"has not gone up AT ALL"* |
| DSCreations | 50,000 over a few weeks | ~half |

That is roughly **one qualifying player per 1,000 visits.** Barrybee: *"There are people like this
with 240K+ visits not even half way through the 500 requirement."* DSCreations: *"If someone has a
smaller advertising budget and a game not meant for 16+ then it's practically impossible to reach
this requirement and reach the game's intended target audience."*

**Ad spend does not move the counter.** Plan to live at 16+ for a long time.

### Ads buy visits, not a game

| Source | Spend | Result |
|---|---|---|
| primorradev | **1.5M Robux in one year** | *"If the algo doesn't pick up your game there's no amount of money you can spend to make it work."* |
| Crafterko | 15 ad credits | 1M impressions → 8.4k clicks → **<2k plays** → settled at **0–4 CCU** |
| Galaxy01500 | 500+ Robux | **300k impressions → 10 clicks → 4 joins** |
| HealthyWillingness31 | 10,000 Robux | ~1,000 plays, **none concurrent** |
| Maximum-Review2614 | 10,000 Robux (6 months' work) | flopped |
| Evanbear1 | $28,000 in 2023; $220/day | CCU swings 40 → 390 → 90 in ten minutes; *"my game completely dies from 4pm–12am CT... when the ad spend has already run out for the day"* |

Maleficent_Dealer_22 identifies the actual mechanism: 900 ad visits produced 20–30 returning
players — *"Returning players are what populate the servers and get the game in the algorithm, not
one time players that come from ads."*

### Traffic without retention earns literally nothing

**u/BraveSquirrel9375: 5,000 unique players, 100–200 new uniques daily, ~2-minute average session
— total revenue 7 Robux.** Seven. Stage skips, coils, invincibility and trolls were all on sale.

### Cold start kills multiplayer-dependent games outright

**u/Competitive_Map_5731 — three years solo on a combat game, sitting at 0 players:**

> *"The paradox about a combat game is when one person likes it, they need someone to play with.
> I can't always be there, so it's a feedback loop. The people who like it can't play it because
> it's always at 0 players, it's not generally appealing so it stays at 0 players."*

Compounding cause: he shipped the sequel *he* wanted rather than the one his existing community
asked for. *"The reception with the existing community? hated it. Every last one of them."*

### The June 2026 algorithm change, from the receiving end

Evanbear1, 25 June 2026: *"My game portfolios' revenue is down ~50% after the recent algorithm
changes."* Follow-up: *"more than ten of my games dropped as much as 70% in an hour."* His read on
what died: *"the era of low-effort trend games reliably surviving off of a thumbnail, title, and
manipulative monetization is dying."*

Tyfur, on a friend's obby: *"From 30 CCU straight to 0... This wasn't just some low-effort slop
either."*

### And the sentence that summarises the whole study

Evanbear1: *"Have you noticed that most people who post a screenshot of their game peaking at 25k
CCU are at 30 players just a month or two later? They're building games that peak high but don't
last."*

---

## PART 8 — WHAT ACTUALLY KILLS GAMES

Built from Rolimons' full `game_details` dataset — **7,097 games**, captured 2026-08-06 — plus
cross-checks against Roblox's live API (agreement within ~1% on every game tested).

**Read the caveat:** "current" is an instantaneous snapshot, not a daily peak. A like-for-like
peak-to-peak decline is roughly half as severe as the snapshot-vs-peak figure. Every percentage
below overstates the fall somewhat. It does not rescue any of these cases.

### Cause of death #1: trend decay — and it is indifferent to quality

This overturns Law 7 above. **Approval does not protect you.**

| Game | Rating | Last updated | Peak CCU | Snapshot |
|---|---|---|---|---|
| **All Star Tower Defense X** | **96.61%** | 6 days prior | 340,060 | **55** |
| Garden Horizons | 96.17% | the day before | 1,435,208 | 1,073 |
| Trade a Brainrot | 96.4% | — | 140,604 | 103 |
| Plants & Brainrots | 94.81% | active | 8,654,525 | 3,185 |
| Find the Brainrot | 92.4% | 2 days prior | 1,021,670 | 519 |
| Anime Champions Simulator | 91.7% | — | 142,601 | 15 |

Against that: **Tower of Hell sits at 73.55% approval with 28.3 billion visits and 14,902
concurrent players.** Da Hood at 70.52% holds 3,741.

> **Ratings measure sentiment. They do not predict death.** A 96.6%-rated game with 949M visits,
> updated last week, has fifty-five players. The exit velocity of a trend game is not a function
> of how well you maintain it.

The ASTD community's own diagnosis: *"Other games started using ASTD's formula and eventually it
got milked of all its creativity, with people stopping the game because the formula was becoming
boring."*

### Cause of death #2: the peak was never a playerbase

**Grow a Garden — all-time peak 22,375,597 CCU. Snapshot: 29,178. That is 0.13%.** 35.8 billion
lifetime visits, still 89.94% rated, and **not in the top 30.**

It shed **14.7 million CCU within an hour** of the 21.3M June 2025 peak. PocketGamer.Biz at the
time: *"Grow a Garden doesn't typically sustain its peaks for long."*

Steal a Brainrot: peak 25,836,222 → 123,169 (0.48%) — but still **#13 on the platform**. The
percentage is meaningless without the rank.

### Cause of death #3: someone else builds your sequel

**Grow a Garden 2 was created 2026-05-21 by Strawberreh Squad — an unrelated group.** It is at
**456,152 CCU, #2 on Roblox**, with a 929,371 peak and 1.56 billion visits in under three months.

**A clone by a different studio is outdrawing the original 15.6×.**

The healthy version of the same pattern: BIG Games moved its audience from Pet Simulator X
(peak 1,465,643 → **808**) to Pet Simulator 99 (peak 732,936 → **129,850**, currently #11).
Same studio, same players, new game.

> **Franchises transfer. Games don't. Own the sequel or someone else will.**

### Cause of death #4: the platform itself (and this one has audited numbers)

Mandatory facial age checks for all chat access went global in **January 2026**.

| Q1 2026 | |
|---|---|
| DAU | **132M — versus a 143.8M estimate, and down from 144M in Q4 2025** |
| Full-year bookings guidance | **cut from $8.28–8.55B to $7.33–7.60B** (~$1B) |
| Stock | lowest since October 2024 |

**Baszucki, verbatim:** *"We have seen a reduction in App Store rating, and we believe this may be
contributing to a reduction in organic sign ups that typically flow from app stores."*

**CFO Chopra, verbatim:** *"We expected some headwind. But we did not fully understand how reduced
comms engagement would impact word-of-mouth and top-of-funnel growth."*

### Cause of death #5: ownership splits

**Apeirophobia** (peak 32,580 → 1,685) is the best-documented case on the platform. Owners
disengaged; developers shipped updates unsupervised; ownership passed to someone who *"had not
been involved in Apeirophobia's development for years"*; an $8,000 purchase offer was countered at
**$80,000**; the original dev team was banned from the project Discord — and **~90% of the game's
assets were pulled out.**

Developer quote on why it rotted first: *"the workload we held was nowhere near what we were
making."*

**Toilet Tower Defense** (peak 522,376 → 3,962, now literally titled `[LEGACY]`): the only person
shipping updates was banned from the project's own Discord.

### Cause of death #6: dupes — but only on a game already sliding

- **Islands** — economy wipe Jan 2021 (developer statement: *"After spending months patching dozens
  of dupes… duped items and coins… have been inflating market prices… Leaving duped items around
  makes it nearly impossible for us to balance"*), trading disabled Dec 2021, discontinued Nov
  2023. Peak 105,800 → 1,165.
- **Adopt Me** — trading disabled in 2020 *and* again in 2026 after dupe incidents. Still **#12 on
  the platform at 123,231 CCU.**

> The dupe is not what kills you. The dupe on top of an already-declining game is.

### Cause of death #7: unlicensed IP — a leased business, not an owned one

December 2023: Anime Adventures (~2B visits), Anime Fighting Simulator (1.4B visits) and Anime
Fighting Simulator X removed simultaneously. Developers got **24 hours** to strip affected assets.

Anime Fighting Simulator's universe today returns `isActive: false, privacyType: "Private"`, name
`[TITLE UNAVAILABLE]`, visits **0**. Anime Adventures came back renamed "AA" — **peak 179,704 →
323 CCU.** A two-billion-visit franchise returned as a 323-player game.

Roblox's Rights Manager (Mar 2024) and License Manager (Jul 2025, with Netflix/Lionsgate/Sega)
have converted this from a grey area into a licensing gate.

### What does NOT kill games

**Technical failure alone.** Phantom Forces suffered a full player-data wipe during the October
2021 platform outage and a rolled-back update in July 2020. It is still live at 2,891 CCU. **No
case was found where a technical failure by itself killed a Roblox game.** Data loss reliably
produces outrage and reliably fails to produce death.

**Two claims that did not survive checking:** Sonic Speed Simulator was **not** delisted — it is
live, updated 1 Aug 2026, 92% rated, 4,168 CCU. And **no Roblox studio closure with a quotable
shutdown announcement** could be found for 2025–26; treat "Roblox studios are closing" as
unsupported.

---

## PART 9 — CORRECTIONS (this section overrides earlier parts)

Built from 39 monthly Wayback snapshots of Rolimons' full games table (Jun 2023 – Aug 2026) plus
the live 7,097-game dataset. This is original measurement, not citation, and it overturns several
things stated earlier in this document.

### Correction 1: "80% of top-50 games fall out of the top 200" is wrong

That figure came from RoWatcher, which publishes no methodology and whose statistic is
unreproducible. Measured directly from monthly top-50 cohorts:

| Horizon | Still top 50 | Still top 100 | **Still top 200** | Median CCU retained |
|---|---|---|---|---|
| +3 months | 65.3% | 83.9% | 91.0% | 85.9% |
| +6 months | 59.2% | 80.3% | 87.8% | 79.9% |
| +12 months | 49.6% | 74.3% | 84.7% | 76.1% |
| +18 months | 40.3% | 64.6% | **80.7%** | **69.7%** |

**Half the top 50 leaves the top 50 within a year — but 80.7% are still inside the top 200 at
eighteen months.** Games slide. They rarely vanish. Roughly the inverse of what was claimed.

Survival *is* degrading, though: top-50 games still in the top 200 three months later ran 92–98%
for 2023–24 cohorts and **72–80% for 2026 cohorts**. Monthly top-50 churn roughly doubled.

### Correction 2: −98% from peak is the median outcome, not a collapse

Across all **7,097 tracked games**, current CCU ÷ all-time peak CCU:

| Peak tier | n | Median retention | % under 2% |
|---|---|---|---|
| >10M | 3 | **0.46%** | 100% |
| 1M–10M | 23 | 2.00% | 52% |
| 100k–500k | 145 | 1.11% | 57% |
| 10k–50k | 1,630 | 1.81% | 51% |
| **All** | **7,097** | **2.22%** | **48%** |

**Retention gets worse as games get bigger, not better.** And peak-to-current comparisons compare
a one-day spike to a baseline — snapshot-to-snapshot, the median top-50 game keeps **69.7% of its
CCU over 18 months.** Both numbers are true; they measure different things.

> **A −98% drop from peak is not a diagnosis. It is the shape of the distribution.** Judge against
> the ~2% median, not against zero.

### Correction 3: the June 2026 algorithm change did not cause a mass extinction

Difference-in-differences on 3-month collapse rates — of the top 500 in month M, what share lost
>50% of CCU by M+3:

| Window | Lost >50% |
|---|---|
| 2025-07 → 2025-10 | 51% |
| 2026-01 → 2026-04 | 47% |
| 2026-02 → 2026-05 | 46% |
| **2026-05 → 2026-08** (contains June 15) | **30%** |

**The window containing the change has a below-average collapse rate.** Platform DAU was +10% YoY
and hours engaged +5% in Q2 2026. There was no engagement collapse.

**What actually happened is de-concentration, and it started around February 2026:**

| Month | Top-10 share of top-500 CCU | CCU needed for rank 500 |
|---|---|---|
| 2025-09 | **61.7%** | 1,962 |
| 2026-02 | 49.1% | 2,756 |
| 2026-06 (pre-change) | 36.9% | 2,474 |
| **2026-08** | **35.4%** (3-yr low) | **3,473** (3-yr high) |

Games above 1,000 CCU hit an all-time high of **1,295**.

> **The top of Roblox got weaker and the upper-mid-tier got stronger.** The bar for rank 500 nearly
> doubled in ten months. The mega-hit era (Aug–Oct 2025) is over. For a solo developer aiming at
> the 1–20K band, this is the most favourable structural shift in three years.

**The small-game deaths in mid-2026 are more likely the age gate than the algorithm.** Roblox Kids
and Select launched globally on 2026-06-16 — one day after the algorithm change — carrying the
~500-engaged-player publishing requirement. Developers reporting 30→10 CCU sit exactly in the band
that gate targets, and several named both causes and said they could not separate them.

CFO Chopra's own ordering, verbatim: *"a greater than expected shift of engagement from high
monetizing 2025 vintage viral games… **This underlying mix shift was compounded by changes in our
recommendation algorithm.**"* Mix shift first. Algorithm second. They declined to split it.

### Correction 4: Fish It didn't out-recruit Fisch — it out-held it

| | Fisch | Fish It |
|---|---|---|
| Peak CCU | 1,273,618 | **2,716,766** |
| **Lifetime visits** | **4.74B** | 4.65B |
| **Favourites** | **3,556,432** | 1,267,093 |
| **Avg session** | 24.6 min | **81.9 min** |
| 30-day peak | **327,318** | 211,122 |
| Roblox "Top Revisited" | **#28** | **absent** |

Concurrency ≈ arrival rate × session length. **The 3.3× session-length ratio essentially *is* the
2.13× CCU gap.** Fisch had more visits, more favourites, and a better rating. Fish It didn't
attract more people — it held each one 3.3× longer, because there is no fail state to stop on.

Also refuted: Fisch's decline *predated* Fish It's breakout by ~8 months, Fisch massively
out-marketed Fish It, and Fisch had *removed* monetisation in Jul 2025 while Fish It stacks luck
passes.

### Correction 5: the Nth-entrant law — clone small, never big

In the 48-game "Steal a X" cohort, the seven clones that shipped **within 30 days** of Steal a
Brainrot topped out at **24,321 CCU — 0.09% of the target.** Not one crossed 50k. (Steal a Brainrot
was itself the *third* entrant, not the first.)

| Original | Peak | Challenger | Peak | Result |
|---|---|---|---|---|
| Fisch 1.27M | | Fish It | **2.72M** | clone wins on peak only |
| Steal a Brainrot 25.8M | | Steal A Fish | 192,221 | original, 134× |
| Grow a Garden 22.4M | | best clone | 17,758 | original, 1,260× |
| 99 Nights 14.2M | | 99 Nights Wild West | 28,745 | original, 492× |
| **Rooms ~350** | | **DOORS** | **381,720** | **derivative, 1,090×** |
| **Sol's RNG 194k** | | **Slime RNG** | **1,309,649** | clone won peak; original now leads 31× |

> **A follower out-peaks an original only when the original never reached scale.** Against a
> genuine mega-hit, fast-follow clones return 0.09–1% of peak. DOORS beat *Rooms* because Rooms
> was tiny. Clone small-but-proven loops; never chase a mega-hit.

Trend cohorts are winner-take-everything (#1 holds 55–88% of cohort CCU); evergreen cohorts
fragment (#1 holds 12–17%). Both are bad for the Nth entrant, for opposite reasons.

### Correction 6: brainrot is dying, and it can be dated

Best peak ever achieved by a *new* brainrot entrant, by birth month:

| Born | New entrants | Best peak that cohort reached |
|---|---|---|
| 2025-05 | 11 | **25,836,222** |
| 2026-01 | 32 | 1,059,807 |
| **2026-02** | **40** ← volume peak | 252,003 |
| 2026-05 | 10 | 44,346 |
| **2026-06** | 4 | **27,821** |

**The achievable ceiling fell 97% in five months while release volume kept climbing** — the
signature of a lane where supply rises after demand turns. 46 of the 49 brainrot games that ever
crossed 50k now retain under 2% of peak. **Zero brainrot games appear in Up-and-Coming or Top
Trending.**

### Correction 7: the tycoon "revival" is a taxonomy artifact

Since Nov 2024 "Tycoon" is a *subgenre under Simulation*, so Steal a Brainrot, Grow a Garden 2,
Kick a Lucky Block, Storage Hunters and Unbox ASMR all file there. **The best 2026-born actual
tycoon peaks at 4,638 CCU**, zero tycoons sit in the live top 60, and 69% of the 289-game tycoon
cohort is under 100 CCU. Not one of the 14 `Simulation > Tycoon` games in the top 100 existed
before 2025.

**Source warning:** the revival claim traces to likely AI-generated SEO content. The agent flagged
**rowatcher.com, endsights.com, adellion.com, robloxden.com, rolearn.dev and bloxg.com** as
probable AI slop. Several are cited earlier in this document — treat their unique claims as
unverified, and prefer the API-derived numbers throughout.

### Correction 8: genre census, measured (count within top 500)

| Genre | 2023 avg | 2024 avg | 2026-08 | Verdict |
|---|---|---|---|---|
| simulator | 50 | 38 | **15** | **dead** — 14.7% of top-500 CCU → 3.2% |
| obby | 35 | 32 | **11** | **dead** |
| tycoon | 34 | 32 | **17** | declined, no real revival |
| brainrot | 0 | 0 | **11** (peaked at 35 in 2026-03) | **dying now** |
| RNG | 0 | 5 | **3** | saturated |
| **escape** | 13 | 9 | **24** | **rising — the current wave** |
| anime | 9 | 11 | 10 | stable |

### The chart that matters most: "Top Revisited"

**Sol's RNG is #2 while its 148 imitators are absent. Fisch is #28; Fish It is absent.** Steal a
Brainrot (25.8M peak), +1 Speed Keyboard Escape (7.3M) and Fish It (2.7M) — the three largest
peaks of the last year — **are all absent from it.**

Since 2026-06-15 the algorithm grades on a 28-day window. The platform is now mechanically
de-prioritising exactly the spike-shaped games that dominate the peak-CCU leaderboard.

### Two more findings worth acting on

**Ads don't just fail — they poison your ranking.** One developer's before/after: **ARPDAU 0.30 →
0.03 overnight; D1 retention 7–9% → 2.7%**, because ad users *"join, play for 50 seconds and
leave."* Ranking uses per-user averages. **You pay to look worse.** Worked example: Medieval Tales
spent 4,000 Robux on ads → 1,300 visits → **69 Robux revenue**, a 58× loss — and a replier then
found a bug that had been blocking gamepass purchases entirely.

**The upstream-leak lesson.** Brainrot Museum shipped to nearly V1000 with daily updates for two
weeks, lifted playtime from 3.5 to 6–8 minutes and first-session retention from 15% to 27% — and
did not grow. Root cause: **50% of players quit during a ~40-second tutorial.** Doubling every
downstream metric changes nothing when the leak is upstream.

**And the mechanism behind the biggest game ever made.** Grow a Garden went ~1,000 CCU at
acquisition → ~100,000 in two weeks → 1M in a month → 22.4M peak. Jandel's stated structural
driver was **offline growth — gardens grow while you are logged out** — which manufactures
*return days*, mapping directly onto the play-days signal rather than session length. Nothing in
the entire corpus shows a game grinding from 20k to 100k on metric tuning.

**Base rate, for calibration:** ~**2,000 new Roblox experiences launch every day**, and roughly
**1 in 50,000** reaches the Top 10 by player spend even for a single day.

---

## PART 10 — DUPES AND EXPLOITS: WHAT THEY ACTUALLY DO

### They destroy item values, not player counts

**Murder Mystery 2 survived nine documented dupe disasters and hit its all-time CCU peak in late
July 2026 (1,094,693; currently 517,396) at age twelve.**

| MM2 incident | Damage | Recovered? |
|---|---|---|
| 2022 dupe | **Ice Wing 75 → 2 (−97%) in 6 weeks**, then 1. Control items flat (Seer 10 → 10) | **No** — worth 18 today |
| 2021 dupe | Batwing 120 → 65 (−46%) | **Yes** — 110 within 10 months |
| 2017 dupe | Corrupt went from ~63 owners to "thousands"; trading shut down entirely | Partial |
| 2019 dupe | Chroma Gingerblade 160 vs same-era Darkbringer 565 | **No — permanent, 7 years on** |

And **no dupe event in any 2025–26 mega-hit produced a measurable CCU drop.** Grow a Garden
disabled all pet gifting for seven days (2–9 Jul 2025) after a duplication exploit: CCU ran
3.02M → 2.73M → 3.38M across the window. Ordinary variance.

The one game verifiably killed by exploiters: **Rift Royale, shut down Aug 2022** — "a mass wave
of exploiters rendering the game unable to be maintained." One case in the entire corpus.

### The risk shape — and the vault design has it

> **Dupes only matter where items are persistent AND tradeable.**

Dead Rails has **five** documented dupe bugs and 99 Nights has log duplication. Neither had an
economy crisis, because both are run-based with no persistent tradeable market.

A raid/defence stack with a persistent, stealable, tradeable object is **exactly** the risky shape.

### The four remediation strategies, ranked by measured outcome

| Strategy | Case | Result |
|---|---|---|
| **Architectural — move the operation server-side** | Steal a Brainrot replaced its client-side Brainrot Dealer with a server-sided Trader (15 Nov 2025) | **Best.** The exploit class stopped existing |
| **Full rollback to a pre-dupe timestamp** | Jailbreak → 6 Jan 2022 | Excellent, but cost legitimate purchases |
| **Reskin duped copies into a worthless variant** | Nikilis turned duped Batwings into a common knife, "Glitch1" | **Clever** — kills the value without deletion backlash. Batwing fully recovered |
| **Delete stacks + ban holders, months later** | MM2 2022 | **Failed.** Ice Wing was already at 2 before he acted |

> **Latency is the whole game.** Banned within days → full recovery. Acted after three months →
> −97%, permanent, seven years and counting.

### The audit rail costs nothing and must exist before launch

- **Badimo blocks duped copies from trading rather than deleting them**, and logs trade data to
  catch alt→main laundering. They donated $500 to the community's tracker (30 Oct 2025), which has
  logged 32M+ items — Torpedo alone has 438 known duped copies.
- **MM2's supply tripwire:** owning more than 20 Corrupts triggers a ban on rejoin. A permanent,
  zero-cost invariant.
- **Toilet Tower Defense's community maintains a duped-serial blacklist** by individual unit
  serial number — what happens when the developer can't clean the economy themselves.

### Exploiter prevalence, confirmed

Deepwoken's lead developer, DevForum, 27 Apr 2022: **~60,000 accounts detected exploiting;
~40,000 bans in the first four months ≈ 8% of purchasers.** Rogue Lineage: **~150,000 bans ≈ 15%
of purchasers.**

### Phantom dupes are a real cost

**Sol's RNG's "duplication glitch" was players misreading RNG** — rolling the same aura repeatedly.
And **Adopt Me's entire dupe corpus appears to be scam bait**: its wiki states flatly *"It is
impossible to duplicate any items in Adopt Me!"* and documents an *Item/Pet Duplication **Scam***
— social engineering, not an exploit. (This contests Part 8's dupe framing for Adopt Me; the 2020
event was a verified developer statement about *items disappearing*, which is a different bug.
Treat Adopt Me duping as **contested**.)

**Also not found, despite being widely repeated:** a Netflix/Squid Game DMCA wave (the largest
Squid Game experience is still live with 1.99B visits and **14 concurrent players** — trend decay
while fully permitted); Uplift Games layoffs; any Pet Simulator 99 dupe crisis; any named game
killed by DataStore loss.

---

## PART 11 — CLONE VS ORIGINAL: WHO ACTUALLY WON

### Correction to Part 8: Grow a Garden 2 is an official same-owner sequel

Verified via `groups.roblox.com/v1/groups/`: group **35789249** ("The Garden Game", GaG) and group
**432538536** ("Strawberreh Squad", GaG2) are **both owned by userId 7627847305**. The press
reporting that the original creators "were not involved" is false. This is self-cannibalisation,
not a clone win. **The Part 8 line "own the sequel or someone else will" was built on bad data —
they did own the sequel.**

### Steal a Brainrot is itself a clone, and it is the biggest clone win in Roblox history

| | Steal a Character | Steal a Brainrot |
|---|---|---|
| Created | **2025-04-21** | **2025-05-16** (25 days later) |
| Like ratio | **93.8%** | 85.3% |
| Peak CCU | **18,221** | **25,836,222** |
| Today | **0 players in 7 days** | 72.2B lifetime visits |

**1,418×.** The loop is verbatim — Steal a Character's own description: *"Wait for your favourite
character to appear from the portal… buy them… Look around other players' character collections…
Steal their characters!"*

This fits the Nth-entrant law exactly: the original was at 18K, i.e. small-but-proven. Same shape
as DOORS over *Rooms* (350 → 381,720).

### The universal rule: winning clones delete ONE specific friction

| Winner | Friction removed |
|---|---|
| Brookhaven | Bloxburg's 25 Robux paywall |
| Dead Rails | a dusty trip's clunky inventory and fuel grind |
| 99 Nights | Dead Rails' 45-minute run length |
| Steal a Brainrot | generic characters → pre-viral Italian brainrot IP |
| Fish It | Fisch's fail state |
| Ink Game | Squid Game X's 2021 production values |
| Clean The Library | the Steam original's $6 price and PC-only distribution |

**And re-skins lose by 100–1,400×.** Steal a Meme 17,223 · Steal a Pet 13,110 · Steal an Anime!
9,866 · 99 Nights in the Arctic 519 CCU · Grow A Candy Garden **10 CCU**. Zero of ten Steal a
Brainrot re-skins got within 100× of it.

### Like ratio does not predict the winner

| Pair | Better ratio | Who won |
|---|---|---|
| Steal a Character 93.8% vs Steal a Brainrot 85.3% | original | **clone, 1,418×** |
| Fisch 90.6% vs Fish It 82.9% | original | **clone, 2.1×** |
| Squid Game X 93.7% vs Ink Game 79.3% | original | **clone, 5.3×** |
| Death Ball 96.1% vs Blade Ball 93.5% | clone | original, 6.3× |

Roblox penalises a ratio below ~70% and hard-suppresses below 50%. **Everything above ~80% is
effectively unpenalised, so quality differences inside that band buy nothing.**

### Roblox search is an incumbency amplifier

Searching the omni-search API for a *clone's exact name* returns the market leader:

| Query | Result |
|---|---|
| `"Steal a Character"` | **Steal a Brainrot at rank 1** — the original isn't in the top 6 |
| `"100 Nights in the Forest"` | 99 Nights at rank 1 |
| `"Sword Ball"` | Blade Ball at rank 1 |
| `"Overlook Bay 2"` | Adopt Me! at rank 1 |

**Clones cannot win through search.** They win on the Home recommendation shelf or not at all.

### The fastest clones lost hardest

Clone latency for the *failures*: 6–60 days. For the *winners*: Fish It **222 days**, Dead Rails
**320**, DOORS **809**, Ink Game **1,194**, Brookhaven **1,995**. The single fast winner — Steal a
Brainrot at 25 days — won on IP timing, not speed.

### The underexploited lane: porting small paid PC games to Roblox

| Original | Roblox version | Result |
|---|---|---|
| *Librarian: Tidy Up the Arcane Library* (Steam, ~7,000 concurrent) | **Clean The Library** (2026-05-26) | **83,591 peak, 85.5M visits — ~12×** |
| *Meccha Chameleon* (Steam, $6) | Chameleon · Chameleon! · PAINT OR DIE! | three clones holding **10.2–11.8K CCU each simultaneously** |

Free, mobile, already-installed, with built-in multiplayer, against a paid PC-only original whose
audience mostly doesn't know it exists. Legal deterrence is near zero — copyright doesn't protect
mechanics.

### Other verified displacements

- **Jailbreak > Prison Life** — 530,399 vs 48,361 peak; both predecessors "lost nearly half their
  players" after it launched.
- **Brookhaven > Bloxburg** — 85.97B vs 10.05B visits, 438,117 vs 32,220 CCU. One friction removed.
- **Anime Vanguards > All Star Tower Defense** — ASTD built the genre and has 7.88B visits but
  **1,034 CCU today**; Vanguards (2024) has **13,017**. Displaced four years later.

---

## Sources

Full source lists live in the individual agent reports. Principal primary sources:

**Roblox first-party APIs (all figures 2026-08-05)**
- `games.roblox.com/v1/games?universeIds=` · `/v1/games/votes` · `/v2/groups/{id}/games`
- `apis.roblox.com/universes/v1/places/{placeId}/universe`
- `apis.roblox.com/game-passes/v1/universes/{id}/game-passes`
- `apis.roblox.com/explore-api/v1/get-sort-content?sortId=up-and-coming` · `top-playing-now`
- `apis.roblox.com/search-api/omni-search` · `groups.roblox.com/v1/groups`

**Roblox official**
- [Optimizing Discovery](https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox)
- [RFY Algorithm Improvements — DevForum 4684575](https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575)
- [Discovery — Creator Docs](https://create.roblox.com/docs/discovery)
- [New Publishing Requirements — DevForum 4573166](https://devforum.roblox.com/t/new-publishing-requirements-and-evaluation-process/4573166)
- [Kids and Select — Creator Docs](https://create.roblox.com/docs/production/publishing/kids-and-select)
- [Clarifying Requirements for Paid Random Items — DevForum 4654622](https://devforum.roblox.com/t/clarifying-requirements-for-paid-random-items/4654622)
- [US 18+ DevEx Rate — DevForum 4607091](https://devforum.roblox.com/t/introducing-the-us-18-devex-rate-earn-42-more-on-spend-from-18-us-players/4607091)
- [2026 Incubator Cohort](https://about.roblox.com/newsroom/2026/06/2026-roblox-incubator-cohort)
- [Q2 2026 Shareholder Letter](https://s27.q4cdn.com/984876518/files/doc_financials/2026/q2/Roblox-Q2-2026-Earnings-Shareholder-Letter.pdf)

**Peer-reviewed**
- Schultz, Dayan & Montague (1997). *Science* 275:1593–1599
- Berridge & Kringelbach (2015). Pleasure systems in the brain. *Neuron* 86(3):646–664
- Ryan, Rigby & Przybylski (2006). *Motivation and Emotion* 30(4):347–363
- Ghibellini & Meier (2025). *Humanities and Social Sciences Communications* 12:962
- Pisklak, Yong & Spetch (2019/2020). *J Gambling Studies* 36(2):611–632
- Nunes & Drèze (2006). *J Consumer Research* 32(4):504–512
- Pool et al. (2022). *Learning & Memory*, doi:10.1101/lm.053413.121
- Zendle, Meyer & Over (2019). *R Soc Open Sci* 6:190049
- Przybylski, Weinstein & Murayama (2017). *Am J Psychiatry* 174(3):230–236
- Abuhamdeh (2020). *Frontiers in Psychology* 11:158
- Gal, Rucker & Shavitt (2018). *J Consumer Psychology* 28(3):497–516

**Third-party trackers** — rolimons.com (peak CCU), creatorexchange.io (owners, rank),
naavik.co, rowatcher.com (treat with caution — demonstrably fabricated details in two articles).

---

## What did not get researched

Five agents were cut by API session limits mid-run. Unfinished:
- **Legacy titans** (2014–2022) — partial only. One note survived: several legacy games peaked in
  2024–2026, not 2020.
- **The 2023–24 generation** — cut before the Fisch monetization deep-dive.
- **Failure and decay analysis** — the most valuable missing slice. One finding survived: Roblox
  withdrew full-year guidance citing "algorithm and safety changes."
- **Clone dynamics** — cut, though the +1 census covered much of it.
- **Exploiters, dupes and genre death** — not started.

Worth a second run when credits reset.
