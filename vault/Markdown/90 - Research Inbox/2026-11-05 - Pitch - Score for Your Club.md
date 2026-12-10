---
tags: [roblox, research-inbox, pitch, soccer, game-design]
status: unverified - proposal, not approved; built on [[2026-11-05 - Anime and soccer winners teardown]]
reviewed: 2026-11-05
---

# Pitch: Score for Your Club! ⚽

**Working title.** It's a soccer-manager game where you don't just watch the match: you take the big moments yourself.

**The circuit:** every match you win, partly through your own finishes, pays packs and fans. Packs bring better players. Better players create more chances, and bigger ones, for you to finish in the next match.

## Why this lane, from the evidence

- **It's a fanbase that isn't flooded.** Soccer-titled games launched in the last 90 days: 27, with 11 above 500 CCU (eggs: 88). Measured 2026-11-05.
- **Inside soccer, the form that works right now is "your own club plus live matches":** Club Legacy 5.6k and Be a Soccer Manager 4.6k, both launched Oct 8 to 9, plus Soccer Squads 2.8k and Build A Soccer Club! 1.8k. The roll-or-build-a-squad form is a graveyard: dozens of June and July World Cup launches now sit between 0 and 250, including Build A Soccer Squad! at 118 CCU after 123M visits.
- **The gap is that neither manager game gives you any input during the match.** You pick the lineup and watch. That's confirmed for Be a Soccer Manager by three guides; for Club Legacy it's only inferred from its blurb.
- **The fix is a proven formula off-Roblox:** Score! Hero (First Touch Games). It only plays the key moments, and you draw a line with your finger to pass or shoot ([App Store](https://apps.apple.com/gb/app/score-hero/id847492141), [Trusted Reviews](https://www.trustedreviews.com/score-hero-review)). "Millions of players" per the listing; I found no verified download count. Earlier search found no solo scoring career on Roblox (see [[2026-11-01 - Where Roblox ideas come from - creator sources]]).
- **Daniel already owns most of the parts:** Tackle Soccer Stars (ball, kicking, soccer zone props, his favourite UI), Sell Soccer Cards (150 cards with portraits, packs, 6 mutations, receipt handling), and his blocky R15 rigs.

## The gate

1. **Microgenre and desire:** a soccer club manager plus a key-moment striker. Players want to own a club (name, badge, kit) and to score the winning goal themselves. Both desires are proven: the two manager hits above, and Score! Hero off-platform.
2. **First 30 seconds:** name your club and pick colours. Your blocky team runs out in your kit. Kick-off, and the match runs as a fast score ticker until the first chance. The camera drops in behind your striker and the screen says "Draw your shot". Swipe: the ball curls into the top corner, the crowd roars, a slow-motion replay plays. 1-0 on the ticker, and back to the sim.
3. **The repeat:** each match is 3 to 6 chances, about 2 minutes in total. Chances come in types: a 1v1 shot, a cross to head, a through-ball pass then a shot, a free kick, a penalty, and later a defending save. Your squad's stats change how hard each chance is: a better striker gives a wider "sweet zone", and better midfielders create more chances. Skill pays a bonus but never decides the whole result alone, so a bad shot still lets the sim play out.
4. **What changes between sessions:** the opponent is another real player's saved club, loaded from storage, so nobody needs to be in your server. Plus 6 chance types, weather and pitch conditions, a cup draw, and league position. That makes it a situation generator, not a content ladder.
5. **Rewards you can see:** player cards (rarity, mutations, a potential to train toward), your stadium growing with your fans (stands, lights, a bigger crowd), and kit and badge unlocks.
6. **Reason to come back tomorrow:**
   - weekly league seasons with promotion and relegation
   - training timers that keep running while you're away
   - a daily pack
   - other players' clubs challenging yours while you're offline, with a "your club lost 2-1 while you were away, get revenge" message on login
7. **Exact-loop competitors:**
   - [Be a Soccer Manager](https://www.roblox.com/games/83948710348121): watch only.
   - [Club Legacy](https://www.roblox.com/games/119363206449928): watch, not verified.
   - [Soccer Squads](https://www.roblox.com/games/122247017826475) and [Build A Soccer Club!](https://www.roblox.com/games/126878515897518): not torn down.
   - Recent followers: Football WORLD Manager '27 at 551, [BETA] Football Manager 2027 at 297.
   - Skill-kick games (That Freekick Challenge, Score or Save) are duels or sandboxes with no club.
8. **Real scope:** chance scenes are scripted templates (rig positions plus the ball), not a full 90-minute AI. Plus:
   - the swipe-shot input: the hard pillar
   - the match flow and ticker
   - squad stats feeding chance difficulty
   - packs and cards ported from Sell Soccer Cards
   - async opponents: save each club's lineup and pull a random one
   - league and season reset
   - stadium upgrade parts

   Art: his rigs, Tackle's props, existing card portraits.
9. **Solo and devices:** solo works fully, since opponents are other players' saved clubs. Friends can play friendlies, and later a 2-player co-op cup. On phone, the swipe is the most natural control. Console: aim with the stick, hold to set power. PC: click and drag.
10. **Unknowns, kill conditions and the prototype:**
    - **Prototype (2 to 3 days, no economy):** one match, 4 chance types, the swipe shot, the ticker, a fake opponent.
    - **Kill it if** fewer than 6 of 10 strangers play a third match without being asked, or if the phone swipe feels worse than mouse after two tuning passes.
    - **Unknowns:**
      - **Real player names:** his card set uses Messi, Ronaldo, Mbappe and others, and that decision is still open. The safer route is fictional players with real-sounding names.
      - **Whether the manager lane floods:** 2 followers so far.
      - Club Legacy hasn't been watched yet.
      - Weekly season balance.

## Money

- Packs as developer products (paid randomness: disclose the odds and check PolicyService).
- Passes: Scout (see a player's potential), Fast Training, Bigger Club (squad slots), VIP, and a Golden Boot (a wider sweet zone on your own shots; this is pay-to-win-lite, so keep it cosmetic or small).
- Expression: kits, badges, stadium themes, goal celebrations.

The anime teardown shows cheap passes sitting next to big bundles, which suggests building a ladder of prices.

## Explode, Last, Earn

- **EXPLODE: pass, as a hypothesis.** "Your club, your goals" reads at a glance. Thumbnail: your blocky striker curling a shot into the top corner with your club badge behind him. The risk: it may look like just another soccer manager in a lane that already has several.
- **LAST: plausible.** Async league seasons, training timers, the stadium growing and card depth (rarity, mutations, potential). Updates add systems: new chance types, cups, a transfer market, co-op cups.
- **EARN: fits the fantasy.** Packs, convenience and club expression. Golden Boot needs care so it isn't pay-to-win.

Related: [[research-before-claiming-loops]], [[roblox-concept-graveyard]].
