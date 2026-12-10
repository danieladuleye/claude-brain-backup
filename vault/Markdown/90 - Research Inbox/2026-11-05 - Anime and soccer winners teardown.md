---
tags: [roblox, research-inbox, teardown, anime, soccer, game-design]
status: unverified - third-party guides and Roblox API; no game was played
reviewed: 2026-11-05
---

# Anime and soccer winners: teardown

Daniel asked for real teardowns before any new pitch (see [[research-before-claiming-loops]]). No game was played. Facts come from the Roblox games and game-passes APIs (pulled 2026-11-05) and from fan guides, which sometimes disagree; conflicts are noted. Labels: **API** means pulled from Roblox; **guide** means a third-party page.

## Anime Dice: 37k CCU, launched 2026-08-15, 164M visits, 201k favourites

**Loop:** roll, place, earn, upgrade, rebirth ([animedice.net guide](https://animedice.net/guide/)).
1. Your avatar holds a white die, which is the roll button. A roll costs cash or a Lucky Spin, and reveals one anime character with a rarity and a random trait (guide).
2. The character goes to your backpack. It only earns once you place it on a pad on your plot, and it earns cash per second, offline too (guides; the offline income is in the official description).
3. Cash buys dice tiers. Each tier is a flat luck multiplier: Fire 5x, Nature 20x, Lightning 42x, Ice 100x, Storm 200x or 400x depending on the source. It also buys upgrade lines: Money, Luck, Roll Speed, Storage, Damage, Health ([allthings Update 4](https://allthings.how/anime-dice-full-guide-for-roblox-update-4/), [allthings upgrades](https://allthings.how/roblox-anime-dice-guide-upgrade-priority-and-rebirth-timing/)).
4. **Depth without new art:** every character carries rerollable layers.
   - Grade, D up to Z+ or Z++: an income multiplier rerolled with Gems.
   - Trait: rerolled with Trait Rerolls.
   - Mutation: Gold, Diamond, Rainbow, Huge, Titanic and others.
   One character can be improved for a long time, and the guides say to pour everything into your single best earner.
5. **Towers** are a side mode: your team fights automatically, floor by floor, for Gems, rerolls and boosts. Rebirth resets cash but keeps your characters.
6. **Retention:** offline income, daily and weekly quests that pay into a Quest Shop, codes, and numbered updates (Update 11 per the title tag). Trading unlocks after 1,000 rolls (one guide only). Plots are personal and units can't be stolen. Servers hold 9 players.

**What's collected:** parody-named anime characters players recognise (Zenitsa, Nezuka, Ichiga, Krillan, "Titanic Naruto"). The pull is recognition plus rarity. **What sells (API):** Ultra Luck 499, Double Roll 799, VIP 249, Roll Speed 349, More Cash 199, Luck 199, More Traits 329, More Grades 299. That's 8 passes, all luck, speed and multipliers.

## +1 Anime Eyes: 24k CCU, launched 2026-10-14, 15.6M visits, 61k favourites

**Loop:** click, fight stages, buy eyes, rebirth ([anime-eyes.wiki](https://anime-eyes.wiki/), [game.guide](https://www.game.guide/1-anime-eyes)).
1. Click for +1 Chakra. Multipliers come from your eye, aura, pet, group (+10%) and VIP (1.5x).
2. Fight the stage route (15 stages per the wiki, 75 per game.guide). Combat strength is your Chakra: if your hits are weak, leave, train and come back. Beating stages pays Trophies.
3. Spend Trophies on the next eye at the eye stand. Eyes are named after real anime eyes: Sharingan x1, Mangekyo x2, Geass x3, then Rinnegan, Six Eyes and more. There are 75 eyes across 5 worlds, from Shinobi Lands to Cosmic Void.
4. Side systems: pets from eggs (73 pets, 13 eggs), 36 auras, rebirth (85 levels), a fuse machine (the guide couldn't be read), offline Chakra, leaderboards. No trading or PvP was found.

**What's collected:** the eye names themselves, which every anime fan already knows. That's a big IP risk: Sharingan and Rinnegan are Naruto terms. **What sells (API):** about 50 passes. Chakra multipliers run as a ladder from x4 (19 Robux) up to x512 (799), with x1024 to x8192 listed offsale. Auto Win 299, Auto Rebirth 99, VIP 199, VIP+ 699, auras from 9 to 1,199, single eyes 599 to 899, pets 799 to 1,499, and OP bundles at 3,999 and 4,999. Cheap entry passes (9, 19, 39 Robux) sit next to whale bundles.

## Be a Soccer Manager: 4.6k CCU, launched 2026-10-08, 5.8M visits, 51k favourites

**Loop:** create a club, open packs, set the lineup, watch the match, earn, train, trade ([newgame guide](https://newgame.co.jp/metaverse/en/roblox/83948710348121/be-a-soccer-manager/guide/), [fan wiki](https://www.beasoccermanager.wiki/), [fan site](https://beasoccermanager.com/)).
1. First launch forces club creation: name, logo, colours, kit. That's an artifact the player owns from minute one.
2. Open card packs (common to legendary, positions not guaranteed, odds not published). Then Squad, Auto Fill, 6 players including a keeper, pick a formation, Play.
3. Matches are 6-a-side. You don't control anyone: you pick the formation and starters and watch it play out in your own stadium, with big chances in slow motion and goal replays. Opponents are real players' clubs from other servers, so PvP is asynchronous and needs nobody else in your server. Nobody has documented match length.
4. Wins pay money and fans, and fans move you up the leagues. Training raises stats and potential, but a player in training can't start (one guide claims a 2-hour lock that runs offline, unverified).
5. **Social economy:** a community market to list and buy cards (one recording shows a 30% tax, with Market Pro cutting it to 10%), a hidden Black Market that sells legendary ICONs on an unproven timer, and friendlies against friends.
6. Update 3 was listed for Nov 7 to 8. Nothing confirms daily rewards or offline progress.

**What's collected:** player cards. No source says whether the names are real footballers. **What sells (API):** Scout 249, Fast Training 199, Market Pro 399, Bigger Club 99, Stalker 9. That's 5 small passes, so the money probably comes from developer products like packs (not visible through the API).

## Club Legacy: 5.7k CCU, launched 2026-10-09, alpha

The blurb is all that could be verified: create a club, tactics and formations, live 3D matches, scout, sign and train, titles and promotions, compete with friends, global rankings. No guide, video or wiki was found. **Passes (API):** Unlimited Simulation 5,999, VIP Board 250, Exact Potential 299, Club Designer+ 150. "Exact Potential" suggests player potential is hidden, a scouting mechanic, but that's inference. Its loop has to be played or watched before anyone compares to it.

## What the four have in common (inference, not proven)

- **The reward is a name players already know:** anime characters, anime eyes, footballers or a club. None of them uses generic loot.
- **Collection depth comes from multipliers on the same thing:** grades, traits and mutations on Anime Dice characters; training and potential on soccer cards; eye tiers. That means more depth, not more art.
- **One number goes up all the time:** cash per second in Anime Dice, Chakra per click in Anime Eyes, league and fans in the soccer games.
- **Nothing needs a second player in your server:** Anime Dice and Anime Eyes are solo plots, and the soccer games play asynchronous matches against other servers' clubs.
- **Spending:**
  - The anime games sell multiplier ladders and luck.
  - Anime Eyes stacks dozens of passes from 9 to 4,999 Robux.
  - The soccer games sell convenience (market fee, training speed, scouting) and probably packs.

Related: [[2026-11-05 - Overnight idea round - three pitches]], [[research-before-claiming-loops]].
