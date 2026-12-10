---
tags: [handoff, roblox, game-design, research, rules]
written: 2026-11-15
author: Claude (Opus), for Codex
status: Current. Read this first before pitching or building anything for Daniel.
---

# Codex handoff: the idea hunt, every rule, every finding (2026-11-15)

Claude is about to run out of weekly usage. This is everything from a long day of idea research with Daniel. **Read the rules section before you pitch anything.** About 25 pitches were rejected today, and each rejection added a rule. Repeating any of them costs his trust.

Related notes:
- [[2026-11-15 - Predecessor Mechanics and Wave Anatomy]]: chart data, tier study, longevity, monetization.
- [[Design Fundamentals Pack - 2026-11-15]]: Daniel's KPI and pitch-template pack.
- Claude memory: `C:\Users\Eriol\.claude\projects\C--Users-Eriol\memory\chart-study-2026-11-15.md` and `pop-the-bubble-wrap.md`.

**The vault moved** to `C:\Users\Eriol\OneDrive\Documents\Assets\Roblox Sauce`. The old `Desktop\Assets` path is gone.

---

## 1. Where things stand

- **No game is approved.** Ruin Christmas was dropped ("the same thing over and over, people get bored and leave").
- Daniel is in school, works solo, and doesn't play games, so he can't name references. He wants **you** to do agentic deep research and bring a genuinely good idea.
- **Current blocker:** every idea so far has failed **retention**: "players have no reason to come back, they'll play once."
- **Backup idea, unsure:** a Score! Hero-style soccer career. Draw the ball's path, short career scenarios, three FC personality paths (Maverick, Heartbeat, Virtuoso), lifestyle and investments. Later killed as the main game because kick and player **animations** are too hard.
- **Prototype on disk:** `Pop the Bubble Wrap` (rejected) is in the open Studio Place1 (unsaved, PlaceId 0). Backup at `OneDrive\Documents\Assets\01 Projects\PopTheBubbleWrap\PopPrototype_v1.rbxm`, sources in `src\`. **Treat it as a parts bin only.** Its Empire-style HUD, upgrade panel, combo, coin-fly and juice code are reusable.
- **Research still running at handoff time:** two retention-first research agents. If their results were appended at the bottom of this note, use them.

---

## 2. Daniel's rules for ANY pitch (all are hard gates)

**Retention comes first.**
1. **The return engine is gate #1.** Before anything else, answer: *what's waiting for me when I log in tomorrow, what do I miss if I don't, who else is involved, and what collection is unfinished?* Long-lived Roblox games have at least 3 of these:
   - something you own keeps growing or earning while you're away
   - appointment timers or events
   - stakes with other players (see, trade, steal or defend)
   - an incomplete index with a rare chase
2. **The core must be evergreen.** No seasonal-only game ("it'll die fast, you can't really reskin it"). Christmas is only an **update** the game can take. No Christmas launch is needed.

**Players and controls.**

3. **Solo from an empty server.** Anything that needs more than one player to start or be fun is an automatic no: PvP-required, **sports**, party games. The only exception is table games where a player sits at a table, and bots can fill the seats.
4. **Mobile first.** Simple controls: tap, hold, thumbstick.

**Production.**

5. **No custom character animations** (that's why soccer died). Default R15 walk, sit and ragdoll are fine.
6. **No complex models and no AI-generated models** ("AI won't make toy models perfectly", "I don't have car models"). Content must be plain parts or simple scripted geometry: boxes, spheres, cylinders, Blender-script meshes like his presents and bats.

**Content he won't take.**

7. No horror (and nothing needing rigged monsters). No eggs. No "anomaly" framing. No treasure, gold or gem loot as the reward ("not familiar, no fantasy, no reason to pay"). No chores (cleaning, sweeping, washing). No party or casual games.
8. **Nothing dying or dead.** He counts +1 and plain incrementals as dying ("+1 Speed Keyboard Escape is dying off"). Nothing that's an old dead trend.

**Originality.**

9. **Not a blatant copy.** He accepts "a copy of a hit" only in the sense of borrowing a format or feeling. The loop must not be the same. Build a REAL House with polish was "exactly the same loop", so rejected.
10. **Be the predecessor, not the copy.** Every wave has one game that introduced the mechanic everyone then copies:
    - Grow a Garden: offline growth
    - +1 Speed Keyboard Escape: revived +1 training
    - Slime RNG: revived the hex upgrade tree and RNG
    - Steal a Brainrot: steal from bases
    - Throw Food For Animals: throwing as the roll

    The new part of a predecessor is usually **how you get the reward** (the input). The reward itself must be something kids already want.

**Feel and polish.**

11. A **satisfying, realistic, addictive core activity with visible progress** and a strong core loop. Juicy, dopamine, bouncy, polished.

**Money.**

12. **Strong monetization.** What actually sells on the top earners: rare-chase passes (Hunter, Notifier, Luck), then storage and display space, then "Anywhere" convenience, then time skips. The biggest new earners rely on **developer products**, not passes.

**Format and presentation.**

13. **Use his pitch template** (Game Design Concept and Pitch Template) and score each pitch against Roblox's ranking signals: play-through rate, first-play bounce, play days, playtime, co-play, spend days, Robux per user.
14. **Don't pitch blind.** Research first, check the Roblox lane with real numbers, and kill ideas yourself before showing him. Present 2-3 survivors with evidence, not one at a time.

### Rejected today (don't re-pitch, and avoid near variants)

| Idea | Reason |
|---|---|
| Ruin Christmas | repetitive |
| Flip a Wrecked House | already done |
| Roll Up the World (Katamari) | too niche |
| Be the Disaster combos | rejected |
| Ragdoll Battle Simulator (TABS) | won't hit |
| +1 Gojo Evolution | won't hit |
| Giant Monster Playground | won't hit |
| Ragdoll Wrestling | copying the charts |
| Coin Pusher | doesn't understand game design |
| Bid for Cars | no car models |
| Kick a Ball for Soccer Stars | trend game, dies fast |
| Dodgeball | needs other players |
| Home Run Derby | needs other players |
| Snowed In | seasonal and dead lane |
| Become a YouTuber | dead lane |
| Build a Water Slide | already done kinda, weak monetization |
| Claw Machine for Plushies | boring |
| Pop the Bubble Wrap (built, then rejected) | wack, already done, not realistic or satisfying, the type is dying |
| Run a Toy Store | AI can't make the models |
| Santa's Delivery Night | one-time seasonal |
| Zero to Soccer Superstar / Score! Hero | animations too clunky |
| Build a REAL House with polish | blatant copy |
| Seed menu: stack, plinko, power wash, shred, paint, fireworks | old dead trends |
| Be a Tornado | "NO" |
| Pixel Flow blaster, BALL x PIT brick breaker, pet maze | no retention |

**Earlier graveyard:** Claude memory `roblox-concept-graveyard.md` (eggs, anomaly, treasure loot, horror, Save the Whale, DONT BLINK, submarine, Tornado Alley, Lighthouse, Dig Up a Dinosaur and more).

---

## 3. Standing working rules (from memory, they still bind)

**Playtests and evidence.**
- **Never start a playtest unless Daniel says so.** Never more than 2 clients.
- Never call something done on static evidence.
- Read before overwriting scripts. MCP source writes have no undo.
- Adapt to his Edit-mode changes; never undo them.

**Building.**
- Clone his existing systems before writing new ones (modules library at `C:\Users\Eriol\roblox-modules\INDEX.md`).
- Bake world geometry in Edit mode. Scripts register parts; they don't generate permanent UI or parts at runtime (transient VFX are fine).
- **Never stock Roblox materials or the stud set.** Make the game's own MaterialVariants from uploaded near-white tileable textures.
- Lighting is copied from **My Soccer Card Empire** (the Empire set is exported at `OneDrive\Documents\Assets\01 Projects\TeleportSystemRework\LobbyDesign\EmpireLightingMaterials.rbxm`).
- Blockouts first. Only the hero object gets a real model.

**UI.**
- **Empire style:** Fira Sans Heavy, doubled shadow text, layered faces, gradients, dark lips.
- Reference pieces: `...\GameIntegrationStage\EmpireStyleReference.rbxm` (Text, Home, Button, Stat, Header, Notice) and `EmpireSoundBank.rbxm`.
- Menus go under `GUI.Frames`.
- Scale layout. TextScaled.

**Code and text.**
- Human code style. No emojis anywhere in game files. No em or en dashes. Semi-formal sentence case for in-game text.
- Every game gets owner-only `!reset` and `!tutorial` (user id 1753695066).

**Platforms and process.**
- Target mobile, console and VR.
- **Be the captain:** fix your own tooling and pick the better option yourself. Ask Daniel only for taste or money decisions.
- Everything new found in research goes into this vault.

**Uploads.**
- The `ROBLOX_OPEN_CLOUD_API_KEY` env var plus `OneDrive\Documents\Assets\03 Blender and 3D\Presents Game\upload.sh <file> <Model|Decal> <name>`.
- To get a decal's image id: `InsertService:LoadAsset(decalId)` and read `Decal.Texture`.
- **Pushing long scripts into Studio (verified):** serve the folder with `python -m http.server 8765 --bind 127.0.0.1`. Then in `execute_luau`, use `HttpService:GetAsync` plus `ScriptEditorService:UpdateSourceAsync`. `pcall(loadstring, src)` works as a compile check.

---

## 4. Research findings (all dated 2026-11-15 unless noted)

### How Roblox discovery ranks games (official creator-docs `discovery.md` / `discovery-faq.md`)
- Home "Recommended for You" ranks on signals from **organic Home users only**.
- **Most important:** play-through rate, first-play bounce (under 60s and 61-180s, negative), play days per user and playtime per user (capped at 60 min/day), each over D1, D2-7 and D8-28.
- **Important:** intentional co-play days, qualified sessions, spend days, Robux per user.
- Per-user averages, so small games aren't penalized. It works in explore-then-expand phases.
- **Non-unique clones are deprioritized.** Among look-alikes, the one that first added the unique metadata or place file gets the credit.

### Charts
Up-and-Coming and Top Trending are nearly all new (EXPLODE). Top Earning and Top Revisited are nearly all old (EARN and LAST).
- **New games in the top-40 earners:** only Steal An Egg, Throw Food For Animals and Tap Simulator REBORN.
- **Top Earning is mostly:** anime IP (Azure Latch says it's *licensed through Roblox License Manager*), skill PvP with skins, pet collection, asymmetric horror.
- About 12% of Up-and-Coming icons carry an hourglass "NOW / 24 HOURS / NEW UPDATE" badge. Scheduled events advertised on the icon are an ops lever.

### Ragdoll wave
- About 93 recent ragdoll titles, 46 above 500 CCU. Most run max-1 servers.
- **Why viral:** fun in the first second (zero bounce), physics variety, built-in slow-mo and rewind clip tools, solo servers, demand from Melon/People Playground, Ragdoll Engine going private in 2023.
- **Weakness:** no loop. Session length is about 14 min vs 16.7 average, likes are 72-89%, and they barely appear on Top Revisited.
- Sandworm Playground (be the monster, unlock monsters) was #1 Up-and-Coming in most regions.

### Tier study (9,799 games pooled, 1,689 recent ones tiered)
- **Mechanics and icon polish don't separate a 400k game from a 0 game.** Failures stack MORE standard systems (eggs, rebirth, pets, index).
- Like ratio rises with every tier, 73% up to 90%.
- **In each lane the first mover wins; noun-swap copies die.** For example, Throw Food For Animals 431k vs Throw Dice For Anime 78. "+1 Sukuna" 12k vs "+1 Jujutsu" 7.
- The noun must be real, specific and wanted, and the verb must fit it naturally.

### Longevity (1,256 games that passed 20M visits, made Jan 2025 to Sep 2026)
- **70% are now under 1k CCU.**
- **Survival by subgenre:** Deathmatch Shooter 73%, Exploration 26%, Survival 21%, Fighting 20%, Sports 20%, Vehicle 16%, Tycoon 8%, Tower Obby 8%, Incremental 6%, Party, Quiz and Story 0%.
- Survivors were updated a median of 1 day ago (83% within 7 days). Dead games: 29 days (26%).

### Monetization (passes of the top 45 earners)
- Rare-chase passes sell high: Huge/Secret/Shiny Hunter 749-3250, Notifiers 599-2700, Luck around 800.
- Then display and storage space, then Anywhere convenience, then time skips.
- Be a Soccer Legend (18.6k, 96% likes) sells only 2 passes, a monetization gap.

### Session length (Little's law: CCU divided by visits per minute)
- Incrementals and collection games run 30-73 min (Fish It 73, Pet Sim 99 60, Depth Incremental 40, Sweep the Moon 31).
- Physics sandboxes run about 14 min.

### Transcript: Zyonic, "How I Made a Roblox Game With 50 Million Visits" (Dodge or Die)

**Ideas**
- Start from a **theme** players will click.
- A **gap in the market** is a theme doing well on the App Store or Steam with no Roblox games.
- The **core loop and progression should feel familiar from existing Roblox games**. Be unique, but not too unique, or players leave instantly.

**Build and launch**
- Prototype the mechanic and test it with friends. About a month to public.
- Don't polish for months. Get to "good enough" and start ads.
- **Ads:** about $370 over about 2 weeks (he says half would have done). Run a steady stream for at least 1-2 weeks so Roblox learns the audience. Ad players are low quality; that's fine.
- He **pulled ads once the game held about 40 CCU organically**. Metrics improved and home recs followed.
- Content creators bring higher-quality players, but the big ones are mostly paid.

**Retention fixes he used**
- A **win streak that pays more and is lost if you leave**.
- A **cosmetic crate every few minutes**: always be one step away from gaining something.
- Beginner, casual and pro servers so maxed players don't make new ones quit.
- A battle pass and ranked mode for long-term goals.
- A **tutorial that tanked playtime by 2 min**; he removed it.

**Running it**
- Use funnels. Play as a new user. Listen to feedback.
- "A game that's genuinely fun is a lot more addicting" than manipulation.

### Transcript: Paxton, "How I Built a $1,000,000 Roblox Studio" (My Singing Brainrot, 176k peak)

**How they work**
- **Speed and volume:** MVPs in under 2 weeks, often under a week, some in 24-48h.
- **Sponsor immediately** and let the stats decide.
- They stayed consistent through about 2 years of flops.

**Benchmarks and lessons**
- **The bar they treat as a hit: about 30% D1 retention and about 30 min playtime.**
- **Ride a theme early:** brainrot was just starting when they built.
- **Good stats can still die on bad play-through rate.** "Roland Gnome" peaked around 20K and was killed by its thumbnail and click-through.
- One game with about 30% D1 and 30 min still capped at 3k, and nobody could explain why.
- Games can be **sold to studios**: they got near six figures for one and over seven figures for My Singing Brainrot.

### What the transcripts mean for Daniel's process
**The real lesson is to stop debating ideas for a week.** Pick the best 2-3 candidates that pass the gates, build each as a **1-2 week MVP**, sponsor about $50-100 each for about a week, and judge on the numbers:
- D1 around 30%
- playtime around 30 min
- a healthy PTR and qualified PTR
- first-play bounce

The market decides, not pitch debates.

### Research engines run today (results summarized; full outputs were in the Claude session)
1. **Mobile hits:**
   - Pixel Flow!: $125M+ in under a year, Scopely bought in at a $1B+ valuation, no Roblox port.
   - Bus Jam: no port.
   - Color Block Jam: about $107M in 2025.
   - **Caveat:** straight mobile-puzzle ports cap around 700-2k CCU on Roblox. Wrap them in a collection or incremental loop like Cozy Lucky Scoop (15.6k).
2. **PC and indie:** BALL x PIT (2M+ sold, ball fusions, 0 Roblox titles), Megabonk-style survivors (Roblox copies weak), Shapez (factory lane dead).
3. **Kid culture:**
   - Mark Rober squirrel and hamster mazes (120M+ views, no Roblox game).
   - Elephant toothpaste eruption lab (empty lane, one-off risk).
   - The 2026 squishy craze (NeeDoh sales tripled; lane crowded).
4. **Roblox gaps:**
   - A drawing and pixel lane with about 10 games and about 30k CCU combined, low like ratios (~0.6) and huge favourite rates (Draw an aquarium 8.2%). Demand is there; execution is bad.
   - Draw-a-coaster.
   - Piano tiles plus concert hall.
   - Unscrew teardown.

**All of these were rejected by Daniel for having no return engine.** The fix is to rerun the research with retention as gate #1. That rerun is in progress.

---

## 5. Research tools and APIs (no login needed)

**Charts**
- `https://apis.roblox.com/explore-api/v1/get-sorts?sessionId=<uuid>&device=computer|high_end_phone|console&country=ca|us|all`
- Page through all 26 chart sections with `sortsPageToken`.
- Phone uses `high_end_phone` (`mobile` silently falls back to computer).

**Game data**
- `https://games.roblox.com/v1/games?universeIds=...` (50 at a time): created date, visits, playing, max players, description.
- `https://games.roblox.com/v1/games/votes?universeIds=...`
- `https://thumbnails.roblox.com/v1/games/icons?universeIds=...` and `/v1/games/multiget/thumbnails?...`
- Game passes: `https://apis.roblox.com/game-passes/v1/universes/<id>/game-passes?passView=Full&pageSize=50`

**Search and lane checks**
- `https://apis.roblox.com/search-api/omni-search?searchQuery=<q>&sessionId=<uuid>&pageType=all`, pageable with `pageToken`.
- **Lane rule of thumb:** many recent titles all under 500 means a dead lane. Zero titles means untested.
- universeId 10750000000 or above means made since about mid-August 2026.

**Other**
- Official docs: github raw `Roblox/creator-docs/main/content/en-us/discovery.md`.
- Transcripts: `pip install youtube-transcript-api`, then `YouTubeTranscriptApi().fetch(id)`.
- **Durable copies:** scripts are in `OneDrive\Documents\Assets\01 Projects\IdeaResearch_2026-11-15\`. Both transcripts are saved next to this note as `transcript_tiKyQC2Wqzs.txt` (Zyonic) and `transcript_M1gQN_ygPT4.txt` (Paxton).
- Script names used today (temporary scratchpad, may be cleared): `snap.py`, `lane.py`, `tiers.py`, `alldet.py`, `studysheet.py`, `media.py`, `famsheet.py`, `corpus.py`.
- Rate limit: about 1 s between calls. Back off on HTTP 429.
- **Contact sheets** (gameplay thumbnails turned into image grids) were the best way to "actually look at the entries", which Daniel asked for.

---

## 6. What to do next (recommended)

1. Finish the **retention-first research** and pick 2-3 candidates whose core *is* a return engine:
   - something growing or earning while you're away
   - timers and events
   - visible stakes with others, without needing them
   - an unfinished collection
2. Run each through Daniel's pitch template and the gates in section 2. Show him the survivors with lane numbers.
3. On his go, **build fast MVPs** (Paxton and Zyonic method). Reuse the Pop prototype's HUD and juice kit, the Empire UI and lighting. No playtest without asking.
4. Plan the sponsor test and the metrics bar: D1 around 30%, playtime around 30 min, low bounce, healthy PTR. Kill fast if it fails.

---

## 7. Appended results from the retention-first research agents
(Filled in below if the agents finished before the session ended.)

### Agent B (return mechanics from outside Roblox): results
**Return-mechanic lesson:**
- The away-time payoff should be a **reveal the player does themselves on return** (Neko Atsume's cats visit while the app is closed; Travel Frog's postcards), not just a balance that went up.
- Events drive spending days: Pokemon Sleep made $234.9M, with spikes of $543K-$820K on single event days.
- Survey of what players say brings them back: engagement bonuses 64%, events 50%, updates 34%.

**Candidates:**
1. **Discover a Planet (telescope).**
   - The scanner queues signals while you're offline; you focus each blurry blob into a seeded planet on return.
   - Hourly comets, weekly meteor showers, real dates (the Geminids on Dec 13-14 make the Christmas update).
   - The first discoverer names the planet globally, and it appears in other servers' skies.
   - Index of planet types and traits.
   - Plain geometry: balls, rings, neon. Lanes: "telescope" 0 titled, "planet" 27 titled with best 423, Build A Galaxy 1.3k.
   - **Risk:** the reveal is RNG in a costume, and the graveyard lists "Star Catchers" as a taken premise.
2. **Paper Plane Postcards (Travel Frog with real players).**
   - Throw a plane and it travels in real time, returning with postcards and souvenirs.
   - Your plane can land in a stranger's live server; they stamp it and throw it on.
   - A passport of about 50 stamps.
   - Lanes: "postcard" and "souvenir" both 0. Paper To Plane has 1.6k CCU with a high favourite rate.
   - **Risk:** a plane has no personality, the return is passive, and throwing is a fading lane.
3. **Run a Campsite (Neko Atsume with Roblox avatars).**
   - Item combos attract specific visitors, including friends' real avatars via GetHumanoidDescriptionFromUserId.
   - A guestbook collection, and a fire that burns down after about 8 hours.
   - **Risk:** a thin active core, and it may read as a cozy Run a Motel.

**Killed by the agent:** bird feeder (owned by Throw Food For Animals), sourdough, rock tumbler, aquarium, robot pet, snow globe, message in a bottle.

### Agent A (how Roblox's long-lived earners build return engines): results
**Patterns:**
1. **Offline income is now table stakes.** It doesn't differentiate a game, but it's disqualifying to lack it.
2. **The waiting is what gets monetized.** Ripen and growth-speed passes, restock skips (Steal a Cheese "X2 RIPEN SPEED" 340).
3. **Top earners lean on dev products more than passes.** Grow a Garden has 0 passes, Steal a Brainrot has 3.
4. **Short restocks bring players back within a session; rare global events bring them back across days.** Grow a Garden's 5-min shop, weather, Sol's "Glitched" biome, Bee Swarm's Beesmas.
5. **The social stakes that last years are trading and steal/defend.** Adopt Me and Steal a Brainrot. Leaderboards alone don't hold players.
6. **Index plus mutation multipliers is universal**, so it isn't a differentiator.
7. **Reveal-by-cutting or opening works right now** (Cut a Rock 10.9k, Storage Hunters 12.1k). The best version lets the player choose when to open.
8. **Restock and power-ladder hype decays.** Kick a Lucky Block is at 7k with 27M favourites; Grow a Garden is down to 15k. Trading-based engines like Adopt Me don't decay the same way.

**Killed by lane checks:** potions (Craft Potions 7, Wacky Wizards 415 from 1B visits), jellyfish 0, snails 0, fossils 44, pottery 143, planets about 420 (13 new titles), clouds 136, lost luggage 52, butterflies 114, fireflies 37, museum 186, pet rocks 127, dice (flooded by Anime Dice 24k).

**Candidates:**
1. **Age a Cheese! (cheese cave).**
   - Press wheels, age them in real time (10 min to 2 weeks), mutations roll while you're offline, and you **cut** them to reveal the hidden value.
   - The core choice: cut now or keep aging.
   - Milk restocks every 5 min, an hourly Mold Bloom, a weekly Cheese Fair.
   - Visitors see your oldest wheel ticking, plus leaderboards and trading.
   - Built from cylinders and one pre-split CSG half pair.
   - Monetization: x2 Age Speed, extra racks, skip and restock products.
   - Lane: "cheese" has 30 titles, 10 new. Steal a Cheese (1.45k) is the closest competitor.
   - **Risk:** demand, and it's structurally Grow a Garden apart from the hidden value plus timing choice.
2. **Draw a Pet!** Reuses his Paint engine; drawn pets earn offline and can be traded.
   - **Risk:** a noun swap of Draw an aquarium (3.7k, 3 weeks old). Moderation of player drawings.

### Daniel's verdict on the retention-first survivors
**Rejected:** Age a Cheese and Discover a Planet (plain "no"). Treat Paper Plane Postcards, Run a Campsite and Draw a Pet as unconfirmed but probably no. **No approved idea at the end of 2026-11-15.** Next agent: don't re-pitch anything listed in this note. Consider the Paxton/Zyonic method (fast MVPs with sponsor tests) once Daniel picks any direction.

### Round 3 research (taste-aware: exciting, power, destruction), 2026-11-16
Three agents (rising mechanics, VFX power fantasies, kid aspirations) **independently converged on ragdoll + powers + a return engine.**

**Wave read:**
- Active-ragdoll sandboxes are about 25 on the charts, roughly 270k CCU combined, and **peaking**. BloxBunny 24h: Bloody Ragdoll -12%, Anime Ragdoll Engine -32%, untitled ragdoll -32%.
- Ragdoll **plus a format** is still rising (Ragdoll MMA +378%, but that's PvP).
- Ragdoll Research is the only one with progression (a mutation journal), and its favourite rate is 28 per 1k visits vs a lane median of 4.4.
- None of them has a return engine. **The opening is the first ragdoll game with a real return engine.**

**Candidates:**
- **Extract a Power.** Hit glowing dummies; impact FORCE above the dummy's threshold bursts it and drops a power core. The harder the hit, the rarer the core.
  - Cores in lab tubes earn while you're offline.
  - A Mythic Walker spawns every 15 min; hourly Power Surge (3x luck).
  - Mutations (Golden, Void, Glitched), index tiers that grant luck, trading.
  - Closest attempt: Defeat Ragdolls for Powers (Nov 9), 152 to 1.5k CCU.
- **Fuse Powers.** A real-time reactor fuses two powers into a hybrid (78 hybrids from 12 elements) plus mutation rolls; titan raids.
  - Predecessor: Aura Craft (132M visits) died for lack of a return engine and anything to do.
- **Charge the Biggest Energy Ball.** Push-your-luck hold-to-charge: past the red line every extra second pays much more, but the ball may blow up. Pylons keep charging it offline. Lane: 0 competitors.
- **Mutant Containment Lab.** Serum darts mutate dummies; cells earn offline; hourly breakout; fusion codex. Risk: brushes the rejected potions lane.
- Also: Crash Test Facility (revives his Break the Dummy place 132456063363964), Anime Power Raids, Doomsday Laser, Megayacht.

**Claude's synthesis, pitched as one game:** Extract a Power (core) + Energy Ball overcharge as the hit input + Fuse Powers as the late game.

**Lane check (Claude, 2026-11-16):** "for powers" 1 titled game; dummy titles best 253; "fusion" 0 titled. Searches for these terms are dominated by ragdoll hits, so the demand is there.

### Sandbox study (Daniel: "let's make a UNIQUE sandbox"), 2026-11-16
After the Extract a Power pitch he rejected the return-engine framing and chose a sandbox direction.

**The pull:** charts (computer, phone, console, US) plus 7 searches gave 129 sandbox/physics games above 300 CCU. Raw data in the scratchpad at `sb/rows.json`; script `sb/pull.py`.

**By what makes each one different:**
- **Dummy plus weapons:** about 25 games, the top three Bloody 39k, Ragdoll Physics 27k, Research 12.6k. New entries land at 0.5-5k. **Saturated.**
- **2D ragdoll with elements:** Ragdoll Playground 14k (95% likes; sand, water, fire, lava; inspired by Granule) and Pumpkin Playground 11.4k.
- **Vehicle crash:** BloxNG 18.8k plus about 8 others. Needs vehicle models, so it's out.
- **Be the creature:** Sandworm 23k, Tornado 1.4k (favourite rate 86 per 1k).
- **Fling multiplayer:** Fling Things 20.6k, Fling Playground 7.9k.
- **Ragdoll sport:** Soccer 57k, MMA 22k. PvP.
- **Building:** Build Sandbox 4.3k, Building Sandbox 2.8k (favourite rate 150 per 1k, the best of all), Build Playground 0.9k (106 per 1k).
- **Clone:** Clone Engine 2.4k, still alive after 2 years, 419M visits, favourite rate 109 per 1k.
- **Space/science:** Newton's Sandbox 3.9k.

**Unique gap:** **no 3D element/material sandbox.** Searches for falling sand, powder, acid and element return 0 titled games. Ragdoll Playground proves elements are part of the appeal, but it's 2D.

**Pitched:**
1. **Element Sandbox**, a 3D falling-sand game: pour sand, water, lava, acid, fire, ice, gunpowder and electricity; they interact and chain, and ragdolls react.
2. **Clone Army Sandbox**, using your own avatar.
3. A building-plus-destruction sandbox.

**Destruction physics (Daniel asked "destruction physics?"), 2026-11-16.**
- **Vehicle crash physics is the biggest slice:** BloxNG 18.8k, Realistic Car Destruction 6k, Car Destruction Engine 3.6k, WRECKED 3.4k, Plane Crash Sim 3.6k. It needs vehicle models, so it's out for Daniel.
- **Building/structure destruction is small:** Destruction Engine Testing 3.9k, Chaos Jenga 3.9k, Destroy The Sun 1.5k, TNT Voxel Playground 1.3k, Destroy a Vault 1.3k, Voxel Engine 1.2k, VOXEL DESTRUCT 2 475. Ragdoll Destruction Playground (11.6k) mixes world destruction with ragdolls.
- **No Teardown-style game where buildings structurally collapse** (searches for structural, collapse, teardown and building destruction return 0 titled).
- **Takeaway:** destruction alone tops out around 4k unless it's paired with ragdolls (11.6k) or vehicles (18.8k). A unique angle would be real structural collapse that buries ragdolls.

**Daniel is torn (2026-11-16):** "make our own ragdoll destruction engine with the things from the weapons place? or idk, it'll be hard to monetize, low retention, so take a different lane."
- **Data for that call:**
  - **Sandboxes DO sell passes:** Bloody Ragdoll has 18 (Everything 499, Arsenal 249, Injections 199, VIP 199, Sandbox 99); Ragdoll Research 22; Bad Physics 38.
  - **Retention is weak:** about 14 min sessions; physics-sim and sandbox subgenres survive at 14% and 10%; barely any on Top Revisited.
  - **Longest survivor:** Fling Things (since 2021, about 20k), kept alive by playing with friends.
- **Weapons place assets** (Ruin Christmas place, from memory):
  - Tools: Bat, Axe, Sledgehammer, Flamethrower meshes, plus the first-person swing system (springs, hitstop, camera shake, FOV punch).
  - Ragdoll elves with limb detach, slam shockwave, kid-safe pop effect, fire that chars and spreads.
- **Claude's recommendation:** treat it as a fast 1-2 week MVP test (Paxton method), not the forever game.

**Ragdoll rejected entirely (2026-11-16):** "no ragdoll, retention is gonna be trash, another idea, innovate."

**Pitched next: Get Struck by Lightning.**
- **Concept:** Sol's RNG-style collectible auras, but the roll is a physical, real-world event: you stand in storms and get struck. Builds on the "1 in a million chance" meme.
- **Return engine:**
  - While you're away, your lightning rod tower stores strikes, and you reveal them when you return.
  - Storm events run on a schedule.
  - An index of lightning types, with black and rainbow lightning at 1 in a million.
  - Your aura is visible to everyone.
- **Lane:** no titled lightning or struck games found; storm titles are vehicle games. Sol's RNG (33k, since 2023) proves the aura-collection retention.
**Get Struck by Lightning:** "could work, good pitch", but rejected because AI can't make appealing animated auras (rigged, boned meshes). **RULE: no collectible that needs complex animated VFX or meshes either.**

**Forge lane check (not pitched):**
- The Forge has 20k players.
- +1 Gun Forge (7.8k), +1 Bow Forge (3.3k) and +1 Sword Forge (1.6k) all shipped since mid-August.
- No titles use "anvil".
- Too crowded, and a step-by-step forging game would repeat the Build a REAL House copy he already rejected.

**PITCHED: "Grow a Crystal"** (verdict pending). The player is a crystal chemist:
- Mix the solution.
- Plant seed points on a rock.
- The crystals grow over real time, even offline.
- Harvest, sell, display.

Lane check:
- Titles with "crystal" in them are very weak: 8 titles, the best at 215 CCU.
- "Cut a Rock" shows minerals have demand: 9.9k players, new since mid-August.

Why it fits the rules:
- Crystals are procedural prisms, so no AI models, no animations and no VFX auras.
- The mixing decision gives it a skill and decision ceiling.
- The recipe book is the rare chase.
- Christmas update: rock candy, ice and snowflake crystals.

**Grow a Crystal: REJECTED** ("crystals are just boring").

**RULE:** the noun must be something people love or do in real life, and somewhat familiar. Daniel's examples:
- Pets (why Steal an Egg works).
- Sushi.
- Rug making and knitting.
- Pottery ("satisfying, and you get to look at your collection").
- Pokemon pack unpacking.

**Chart recheck, 2026-11-15:**
- **Throw Food For Animals:** 206k CCU, launched 2026-09-18, 270M visits.
- **Net a Fish!:** 22.5k, launched 2026-10-15.
- **Harpoon a Fish:** 8.7k, launched 2026-08-28.
- **Throw a Seed:** 11k, launched 2026-11-07.

The current wave's structure: one simple verb collects loved things, and the collection sits on your plot and earns cash every second (pens, a fish pool). Display equals income.

Real-life themes already taken:
- Sell a Million Sushi: 5.5k.
- Sell Fries: 9.3k.
- Mukbang: 14.7k.
- Make A Chocolate: 2.5k.

Fishing is huge (Fish It 65k, Fisch 50k), but it's saturated.

**Empty lanes:** rug tufting has no games, and pottery has none (best "clay" title: 14 CCU).

**PITCHED (verdict pending):**
- **"Tuft a Rug"** (the flip-reveal money shot; reuses the Paint engine).
- **"Make Pottery"** (wheel shaping, kiln glaze roll).

**RULE: the title and the action must SOUND satisfying** (Daniel: "basic psychology"). "Grow a Crystal" sounds boring; "Throw Food For Animals" makes you want to join.

The title test, taken from the hits (Throw Food For Animals 206k, Steal an Egg, Net a Fish 22k, Throw a Seed 11k, Cut a Rock 9.9k, Stack A Butter Squishy [ASMR] 12k):
1. It starts with a physical, kinetic verb a kid already knows (throw, steal, net, cut, catch, stack). The motion is felt before joining.
2. The noun is loved and concrete.
3. It hides a question that the first throw or catch answers ("how far?", "what will I get?").
4. Two to four words. Passive or vague verbs (grow, make, tuft) fail.

Re-scoring earlier pitches:
- "Tuft a Rug" fails rule 1, because kids don't know "tuft".
- "Make Pottery" has a soft verb.

Lanes checked:
- "Lasso Animals!" exists (847 CCU, new).
- The "piggy" lane is owned by the Piggy horror game.
- Bug Evolution: 8.5k.
- "Catch a Butterfly" has NO game. Pitched as "Catch a Butterfly" (verdict pending).

**Catch a Butterfly: REJECTED.** We can't make good butterfly models.

**RULE (until Daniel trains us):** no animal or creature 3D models at all. The main premise should be built on IMAGES (2D art), Roblox parts, or simple models like tools.

Lanes checked:
- Sticker / peel: no real games.
- Scratch / lottery: none.
- Card packs are proven but taken:
  - Steal an Anime Pack: 11k.
  - My Trading Card Shop: 2.6k (new).
  - Anime Card Collection: 2.3k.
  - My Little Pony Card Opening: 2k (new).

**PITCHED: "Peel a Sticker"** (verdict pending). Rip a pack, peel the sticker (a drag reveal with a holo sweep), slap it onto your stuff on your plot, and it earns per second. Surfaces go laptop, fridge, car, house. New sets are just new images, so live ops are cheap.

**Peel a Sticker:** "good concept but it'll get boring after a while". Weak LAST, not pitched further.

**CORRECTION:** my lane.py regex search missed exact titles. Search the plain phrase in omni-search too.
- Earlier I claimed "rug tufting / pottery have zero games". That was WRONG.

Live stats, 2026-11-15:

| Game | Players now | Visits | Created | Likes |
|---|---|---|---|---|
| Make Rugs! | 736 | 11.0M | 2026-10-07 | 94% (31.4k up / 1.8k down) |
| Create Pottery! [UPD7] | 139 | 4.7M | 2026-09-22 | 94% |
| Paint a Rug | 180 | 2.0M | 2026-10-19 | n/a |
| Clean Carpets | 266 | 0.6M | 2026-10-19 | n/a |

Plus several dead rug-clean and draw-a-rug clones.

Both themes got real traction (millions of visits in weeks), then decayed to the hundreds. The lane is validated but NOT empty; the leaders already faded.

**Exact-phrase lane checks (exact.py, omni-search title match), 2026-11-15:**
- Paper To Plane: 5.4k (new 10-15). +1 Plane Throw: 782 now, 4.8M visits. Taken.
- Blow Up a Greedy Balloon (push-your-luck inflate): 1.2M visits, dead at 31.
- Balloon games are weak in general.
- Bottle flip is dead. Fidget spinners are weak (Merge a Spinner: 227).
- Soda / Mentos: EMPTY. The only title is Drop Mentos in Coke, at 0.

**FINDING:** the pure satisfying-activity games all spike to millions of visits, then die to the hundreds:
- Make Rugs: 11M visits, 736 now.
- Create Pottery: 4.7M, 139.
- Greedy Balloon: 1.2M, 31.

The holder (Throw Food For Animals, 206k) adds a power number that grows forever, distance zones, a collection that earns on your plot, and offline training.

**PITCHED: "Shake a Soda"** (verdict pending):
- Shake to build pressure, then the cap blasts the soda up through height zones.
- Each blast collects bottle caps (2D image collectibles) for a cap board that earns per second.
- Flavours have stats. Mentos are consumable boosts.

**Shake a Soda: REJECTED** ("no one's interested in soda caps").

**RULE:** the COLLECTIBLE must be something kids actually want. Every winner's collectible is a CHARACTER with a face: pets, brainrots, anime, fish. Under the no-3D-creatures rule, deliver characters as 2D images (cards). Evidence: Steal an Anime Pack has held 11.3k since 2026-08-14 (17.7M visits). The anime card lane totals about 22k across 5 games.

Lanes checked:
- Pogs, ddakji (the Squid Game paper-tile flip) and card flipping: EMPTY.
- Knife throwing is PvP-dominated. "Throw a KNIFE!" has 75 CCU.
- Photo / snap: weak (PhotoShoot Scenes 1.6k).

**PITCHED: "Slam Cards!"** (pogs / ddakji lineage, verdict pending):
- Slam a slammer on a face-down stack of character cards. The face-up ones are yours.
- A timing meter gives skill.
- Slam power, slammers and arenas grow your progress.
- The binder earns per second.

### Round 4 (Claude, 2026-11-18, after three creator videos were added to the Success Formula as laws 68-73)
Title-match lane checks (omni-search, title regex):
- **Pinata:** 5 titled (Break and Steal Pinatas 47, Break Pinata for Brainrots 0, Steal a Pinata 0, My Anime Pinata 0, Smash the Pinata +1 0). Tried and dead. Killed.
- **Spinning tops:** BEYBLADE X-BATTLES 1.3k (old, beta, IP), Merge a Spinner 193, Monster Spinner Duels 56, SPIN OUT! 46. Weak and no return engine. Killed.
- **"Evolve" titles:** 27 titled, 11 recent, none above 500 (mostly +1 Evolve). Don't put "evolve" in a title.
- **Care titles:** Raise The Biggest Family 4.5k (new), Clone Baby Care (Anomaly) 3k, Feed Your Pet! 306.
- **Virtual pet / pixel pet / tamagotchi / digi:** 0 titled. The lane is untested, not proven.
- **Collect real players' avatars as cards:** 0 titled, but there's no kinetic input for it. Not pitched.
- **Soccer card packs:** Break For Soccer Cards 752, $20 Draft for Soccer Cards 233, Pack Opening Tycoon (soccer) 183. Steal an Anime Pack still 12.8k.
Pitched: (1) Raise a Pixel Pet, a handheld virtual pet with 2D pixel sprites, where your care choices decide the evolution branch instead of a roll; (2) ship My Soccer Card Empire as a 1-2 week sponsor test (it fits law 68: an older FUT audience and high spend per player).
**Both rejected (2026-11-18):**
- Card shop and pack-opening games are dead, per Daniel.
- Raise a Pixel Pet: "Roblox is already a game, why play Talking Tom inside my game inside Roblox?"
- **RULE: no game-within-a-game.** Your avatar must live the fantasy in the 3D world. Never make a screen, device or minigame UI the core experience.

### Round 5 (2026-11-18): waves, then big jobs and grow-the-creature
**Live chart pull:** 1,351 games, 181 made since Oct 20. Waves:
- **Physical move as the roll:** Throw a Seed 13.4k, Shoot Arrows For Animals 11k (99% likes), Pull a Dino 5.5k, Throw Key for Cars 5.2k, Dart & Dash 3.9k.
- **Be the creature and grow:** Ant Evolution 25k (93%).
- **Streamer steal:** Scare Your Favorite Streamer 8k, 462k favourites.
- **Big job:** Clean The Ballpit 13.4k, Sweep The Moon 8k (Top Earning, 98%), Flat the Mountain 5.9k, Clean The Bugs 5.9k.
- **"Can you" skill:** Can You Land A Plane 4k.

**Daniel:** waves 1, 3 and 5 are short-term games. He picked **wave 4 or wave 2**, and counts Shovel All The Snow as wave 4.

**Lane checks:**
- **Shovel All The Snow is down to 200** (peaked at 3.1k in the creator video), so big-job games decay too.
- **Clean-the-X:** 25 recent titles, 4 above 500. The winners are huge or cosmic nouns (Moon, Bugs).
- **Dead:** melt (15 recent, one above 500: +1 Melt Ice for Dinos 1.4k), mow (9 recent, none above 500), Mars (7 recent, best 9) and terraform (82).
- **Drain:** +1 Drain Water for Treasure 5.2k, Drain The Lake 194.
- **Ocean:** Drink the Ocean 834. No "drain the ocean" title exists.
- **Evolution:** Ant Evolution 25k, Farm Evolution 8.5k, Bug Evolution 4.8k.
- **Robots:** best is Be a Cleaning Robot 1.1k; Build a Giant Robot 34.

**Pitched:** Drain the Ocean (main) and Carve Your Statue.
**Correction from Daniel (2026-11-18):**
- Big-job games are LOBBY-RUN games: form a party or go solo, then teleport to the run. The core loop has to be designed as a run.
- Drain the Ocean "has been done".

**Lane checks:**
- Moving-house titles: Moving House Simulator about 100, Moving In! 47. Small.
- Journey format: a dusty trip 7.3k (old, still alive). A Long Flight is down from 3.1k to 847.
- Chop a GIANT Tree! 1.7k (new). Ship titles are weak (best new is 542).

**Pitched:** Haul a House, a road-trip run where the cargo is a whole house.
