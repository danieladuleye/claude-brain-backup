---
tags: [research, word-game, last-letter, thumbnails, ctr, youtube]
status: Studied 2026-12-03 from full transcripts (reel-study). Numbers are the creators' own claims.
---

# Word game videos (2026-12-03)

Related: [[2026-11-28 - Daniel's Backlog (queued while usage was out)]], [[2026-11-26 - Live Chart Study (The New Wave)]]

## "I Made a VIRAL Word Game In Roblox" (Mmii, QPriDcFUGMk, 106k views, 9:33)
How Last Letter was made, step by step:
- **The source:** a TikTok where two people say one letter each and whoever finishes the word wins. Nobody had made it on Roblox yet. Word games are "a really simple genre with a strong player base that doesn't get updated much."
- **The dictionary:**
  - An external API couldn't tell whether a half-built word could still be finished.
  - So he **stored the entire English word list in a Luau module.** He converted a public word list to a Luau table with a small C# script, then hand-removed junk entries.
  - The word system then shows every possible next letter, and knows when no word can be formed.
- **Table and stakes:**
  - Players sit around a round table and pass the word on one letter at a time.
  - **Everyone holds a gun aimed at the next player. Fail your turn and you get shot.**
  - 2 lives each. Rounds are run by a Match class (get answer, rotate turn, shoot, the usual functions).
- **Building:** a chair, a round table and a basic lobby. The lobby was **inspired by Rivals**. He scrapped a custom run animation that wasted a day, and modelled the guns in Blender with 15 camos.
- **UI:**
  - an answer timer
  - "tries left" X marks
  - Minecraft-style hearts
  - **a custom virtual keyboard for mobile (80% of players) and console**
  - a layout that still works when the phone is rotated
  - an ability button
- **Meta:**
  - Player styles from spins, each with its own poses and an ability.
  - A shop for guns and camos, a **gift system**, and daily, weekly and limited **quests** that give spins and money.
  - A "flex your stats" button, and a settings option to change the keyboard layout.
- **The text-filter problem:** Roblox's chat filter can block a word mid-round.
  - **Mode 1 fix:** pick a random letter for the player when their input is filtered.
  - **Mode 2 (new):** a word chain, where you type a whole word starting with the last player's last letter. This is the mode now in the title.
- **Launch:**
  - Two thumbnails and a simple tutorial. Tested with friends first and **fixed lots of bugs before release.**
  - **His own TikTok flopped:** "Last Letter isn't intriguing, only fun to play". So he ran sponsored ads for about a week.
  - At **day 12: 1k CCU with a good like ratio.** He turned the ads off because the algorithm had picked it up.
  - At the time of editing it had **16k CCU.** Weekly updates since. Promo code for spins.

## "How my Roblox Game hit 10%+ CTR" (Tap, dgMlDAYesQw, 9k views, 17:48)
His claims:
- **His results:** CTR went from **about 2% to 10-12%**, and QPTR from 1.5% to 7% (PTR 18.7%, 99th percentile).
- **Why it matters:** a 10.7% CTR got **100 highly engaged players in under a day, so the game reached All Ages without paying the 50k R$ expedited fee** (see memory `kids-and-select-launch-gate`). An ad with 700k impressions out-played one with 2.7M because its CTR was higher.

**His thumbnail recipe:**
1. **The thumbnail must explain the title.** His "Run a Bakery" flopped with a farming scene; it confused bakery players.
2. **It tells a story:** one scene from the game, so the player knows the whole game from the image alone. Example: "+1 Melt Ice for Dinosaurs" shows a player pickaxing an Indominus Rex out of ice, with a +999,999 money number.
3. **A realistic hero object on a cartoony background**, often **first person with Roblox hands**:
   - realistic bakery items, seafood boil or pizza
   - Cook Pizzas [Anomaly]
   - 13 Days to Escape (realistic dirt and spoon)
4. **Real faces and celebrities lift CTR:** streamers, MrBeast, Khabib vs McGregor on a ragdoll MMA game. *Our rule: no real people's likeness. Kaiju Alpha vanished and Realistic Ragdoll MMA is at risk.* So use the realistic object, not the celebrity.
5. **Ragdoll thumbnails get very high CTR** (Hyper Realistic Ragdoll: the bat cracking the skull is exactly what kids expect to see).
6. **Research method:** search your niche on Roblox, screenshot the competitors that actually have players, ask "does it explain the title, does it tell a story", and note the small details (a famous dinosaur, the money number). Feed those screenshots to the image AI as references.
7. **Set the correct genre.** A wrong genre sends ads to the wrong audience.

## What this means for the word ladder
- **Copy Last Letter's skeleton:**
  - the full word list in a module
  - a table with stakes (something happens to the loser)
  - lives
  - a custom mobile keyboard
  - quests, spins, gifts and cosmetics
  - weekly updates
- **Ladders don't have Last Letter's filter problem as badly**, because every move is a whole real word that we check against our own list. A filtered word can still be swapped for another valid neighbour.
- **Plan for ads, not TikTok:** the creator himself says word games are fun to play but not intriguing to watch. Budget about a week of ads, then let the algorithm take over.
- **Our edge vs Last Letter:**
  - The ladder trend is fresh on Instagram, and nobody on Roblox has it yet (to be confirmed when writing the design doc).
  - Ladders have a visual path from start to goal, which reads in a thumbnail: HAND → FOOT with the steps lit up.
- **Thumbnail per Tap:**
  - the title spelled as the ladder
  - first-person hands on the table
  - a realistic hero object (glowing letter tiles)
  - the stakes visible (Last Letter shows the gun)
