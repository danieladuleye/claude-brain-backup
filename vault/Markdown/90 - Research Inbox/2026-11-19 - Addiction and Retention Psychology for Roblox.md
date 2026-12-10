---
tags: [research, game-design, psychology, retention, monetization]
written: 2026-11-19
author: Claude (Opus)
status: Research summary. Evidence strength is marked on each mechanism; most "retention" claims rest on design writing, not controlled studies.
---

# What makes games addictive and makes players come back (2026-11-19)

Daniel asked for the psychology of addictiveness and return. Below, each mechanism lists what it is, how strong the evidence is, how the Roblox hits use it, and where it turns predatory. Our audience is mostly kids, so the ethical line is part of the design.

## The mechanisms

### 1. Variable rewards (variable-ratio reinforcement)
- **What:** rewards arrive on an unpredictable schedule. This is the slot-machine schedule.
- **Evidence:** strong. Variable-ratio responding resists extinction (classic operant research). A 2017 APS conference abstract reports variable rewards doubled playtime (d = 1.26) and persistence (d = 1.19), but it's an abstract, so treat it cautiously. A Princeton report found players prefer variable to fixed schedules with the same mean.
- **On Roblox:** every roll, hatch, catch, pull and throw distance (Sol's RNG, Throw Food For Animals, Fisch).
- **Line:** odds must be shown for anything paid (Roblox paid random items policy below). Never make the free path all luck with no protection. Pity timers and luck you can improve are the fair version.

### 2. Endowed progress and the goal gradient
- **What:** people persist more when they start partway to a goal, and they speed up as the goal gets close.
- **Evidence:** strong. Nunes & Drèze 2006, *Journal of Consumer Research*. Artificial head starts increased completion.
- **On Roblox:** a starter pet, a first upgrade given free, progress bars that start at 10%, a "1 more to next zone" display.

### 3. Unfinished business (the Zeigarnik idea)
- **What:** a started-but-unfinished task nags at you. Collections with grey slots, a 97% cleared map.
- **Evidence:** weak or mixed. Replications are inconsistent, so treat it as a useful intuition, not a law.
- **On Roblox:** indexes with greyed entries, "Leaf Collection 9/11", a percentage meter.

### 4. Loss aversion: streaks and things you could lose
- **What:** losing hurts more than an equal gain feels good, so people protect streaks and stuff they own.
- **Evidence:** loss aversion itself is strong (Kahneman and Tversky). Streak effects come from industry write-ups; the Duolingo figure of "+40% 7-day streaks" has no primary source.
- **On Roblox:** daily streak boards, things that can be stolen (Steal a Brainrot), Zyonic's win streak lost on leaving.
- **Line:** streak anxiety is real. Offer "earn back" recovery instead of selling streak protection.

### 5. Appointments and timers
- **What:** reasons to come back at a set time: restocks, events, crops ready.
- **Evidence:** industry. Our 2026-11-15 study found Grow a Garden's 5-min shop and rare global events drive in-session and cross-day returns. Pokemon Sleep event days spiked revenue.
- **On Roblox:** shop restocks, weather events, admin abuse events, the 7-day "Notify me" event (Success Formula law 70).

### 6. Something waiting for you (away progress you reveal yourself)
- **What:** progress that happens while you're away, revealed when you return.
- **Evidence:** industry. Neko Atsume and Travel Frog found the reveal beats a number going up (2026-11-15 research).
- **On Roblox:** offline income is table stakes now. The step up is a reveal on return.

### 7. The three needs: competence, autonomy, relatedness (Self-Determination Theory)
- **What:** games feel compelling when you feel skilled, have real choices and are connected to others.
- **Evidence:** strong for enjoyment and *self-reported* future play. Ryan, Rigby & Przybylski 2006, *Motivation and Emotion*; Neys et al. 2014 on persistence. No study ties these needs to measured churn. A Dota 2 study found competence and autonomy predicted performance; relatedness didn't.
- **On Roblox:** skill ceilings (timing, aim), builds or classes (autonomy), friends and trading (relatedness).
- **Note:** the same needs also predict problematic play when life outside doesn't meet them (Mills et al.).

### 8. Visible status and social proof
- **What:** others seeing your progress (pets following you, a big base, rare titles) creates pride and envy.
- **Evidence:** industry and psychology consensus. It's also Daniel's own rule: progress must be visible.
- **On Roblox:** rare pets, auras, leaderboards, show-off plots.

### 9. Juice, flow and near misses
- **Juice:** immediate, satisfying feedback on every action (sound, shake, particles, number pop).
- **Flow:** challenge that rises with skill.
- **Near miss:** "so close" outcomes boost the urge to retry. This is strong in gambling research, and it's a manipulative lever when you're selling the retry.

### 10. Changing actions (the anti-repetition rule)
- **What:** Daniel's taste rule. Hits rotate the verb or the situation (Build a REAL House's steps change). Repetition kills once the novelty is gone; that's habituation.
- **Evidence:** our data. The clean-it-all runs died (Clean all the Leaves went from ~86.8k to 2.2k), while runs whose situation changes and can be lost survive.

## Roblox rules that bind the money side
- **Paid random items:** any paid random item needs the real odds shown before purchase. That includes Robux bought gems spent on spins, luck boosts and pity systems. Odds update dynamically. Ineligible users (flagged by the API) must get a free path or no access. Source: create.roblox.com/docs/production/monetization/paid-random-items, updated 2026-08-19.

## What a sustainable loop needs (synthesis)
1. A verb that feels good every single time (juice), on a variable reward.
2. Visible progress you own and others can see.
3. The situation or verb changes as you progress (no single repeated action).
4. Something waiting when you come back, plus timers.
5. An unfinished collection with a fair rare chase (pity or improvable luck).
6. Other players matter but aren't required (trade, steal, show off).
7. Skill and choices on top (competence and autonomy), so it isn't only luck.

## Sources
- Conrad, "Why Video Games Are So Addictive" (Northeastern course paper)
- APS 2017 convention abstract 4033
- Princeton CS tech report TR-931-12 (reward schedules)
- Ryan, Rigby & Przybylski 2006 (Springer, doi 10.1007/s11031-006-9051-8)
- Neys, Jansz & Tan 2014 (repub.eur.nl/pub/68126)
- Mills et al., Carleton GOAL lab
- Nunes & Drèze 2006, endowed progress (USC pdf)
- UX Mag, "The psychology of hot streak game design"
- Roblox Creator Docs, paid random items

# Appendix: "Ask Santa Anything" feasibility (Daniel's idea, 2026-11-19)
**Roblox APIs (verified on devforum 2026-11-19):**
- **TextGenerator (engine API):**
  - Allowed at any maturity rating, except games built around extended AI conversations, which become Restricted.
  - Free during the beta. 100 requests/min per experience, scaling with CCU.
  - No streaming. Output is capped at 1K tokens. Structured JSON output was added Feb 2026.
  - Show players a notice that the AI isn't human. Don't let the AI push purchases. Keep each output to the player who asked.
- **GenerateModelAsync (4D generation):**
  - Players generate objects in a live server, replicated to everyone, in about 20-40 s.
  - Schemas: Body-1 (any single mesh) and Car-5 (a drivable car).
  - MaxTriangles and Size controls. 10 requests/min per experience, scaling with CCU.
  - Safety and IP filters. Weapons only in Mild violence or higher.
  - Generations do NOT persist between sessions yet. Persistence was promised for later in 2026 and is unconfirmed.

**Market evidence:**
- **Wish Master is the exact idea** (wish for anything, it appears). Roblox featured it: 160k generations in early access and +64% playtime for wishers. **It's now at 19 CCU.** Wish for Anything! has 5, Make a Wish 9.
- Survive Your Ideas (24k) uses **no AI**: a word dictionary, close-match snapping, and a fallback that spawns a character with the word as its name. It works because the words feed a survival game with stakes.

**Conclusion:** the scope is solvable now. But wishing alone is a toy, and the novelty fades. The wish has to be the reward or the weapon inside a loop with stakes.

## Ideas pitched from this research (2026-11-19)
**Lane checks:**
- Treehouse titles: 10, best 163 (Super Treehouse Tycoon 2, old). Defend Your Treehouse 39.
- Pumpkin: dead apart from Pumpkin Playground 5k, which is a sandbox.
- Scribblenauts-style word solving: no titled games found.

**Pitched:**
1. **Wish Your Way Up.** A modular tower of obstacle floors. You type a wish to get past each floor; the AI picks the kind of help, and the look is generated.
2. **Build a Treehouse.** The tree grows while you're away, the build stages change, and storms test the build.
