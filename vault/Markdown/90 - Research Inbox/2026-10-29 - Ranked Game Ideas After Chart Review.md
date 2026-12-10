---
tags: [roblox, game-design, shortlist, solo-first, prototype]
status: Withdrawn - exceeds Daniel's solo-production scope
reviewed: 2026-10-29
---

# Ranked game ideas after the chart review

Daniel rejected this shortlist because it did not adequately respect his solo-developer scope. All three recommendations are withdrawn. The analysis below is preserved as a dated proposal record, not a current shortlist or authorization to implement. The glass-art and string-art directions remain set aside.

The failure was treating a small, inexpensive-looking prototype as evidence that the complete game would be manageable. Clone replay/collision, giant motion and trap interactions, and dungeon AI/room design all add substantial engineering, content, QA and maintenance work beyond their simple props. The current research must apply the production filter to the whole shippable game and its update burden before ranking ideas.

## Solo-production correction

For the next pitch, budget the satisfying action, input feel, assets, feedback, UI, saved progress, mobile verification, multiplayer behaviour and ongoing content together. Prefer a compact loop using established/default systems and a small reusable content set. Name the single main implementation risk and bound it. A tiny first test does not excuse an expensive full-game dependency. Keep genre breadth; simple production does not prescribe crafting or any other genre. Do not infer a development deadline without a concrete implementation estimate.

## What the current charts change

The refresh at approximately **18:46 UTC on October 29** returned all 19 chart surfaces: **945 rows and 550 distinct experiences**. Metadata was fetched for 520; one batch of 30 was rate-limited. The chart requests themselves succeeded. The current browser chart selectors showed Computer and Canada; API region/device defaults were unspecified. Preserve this as a dated sample rather than a universal ranking.

- Top Trending began with **DONT SPLASH, The Hollow, DOORS, Scary Shawarma Kiosk**. Threat-led packaging is highly visible in this sample.
- Up-and-Coming included **Ragdoll Playground #1, Bug Evolution #3, Realistic Ragdoll Engine #5**. Physical toys and visible transformations are represented alongside horror.
- Action included **Cat Battles #5** and **+1 Upgrade Per Kill #6**; Obby & Platformer included **Drive a Cart Downhill #2**. These provide references for physical interaction, mastery and short-term stakes.
- Strategy still contains large tower-defense and conquest systems. That presence does not make their content and balancing costs a suitable first project for us.

My interpretation is to try a clear threat or physical consequence that players control, with a full solo loop and a small asset pipeline. This is an inference from packaging and advertised mechanics, not proof of why any reference succeeded. Public ranks do not reveal retention, revenue or unmet demand. [Roblox Charts](https://www.roblox.com/charts).

## Withdrawn proposal 1: DON'T TOUCH YOUR CLONES

**Promise:** every key piece you collect creates another hostile version of you. Escape the room you are filling with your own movements.

Enter a compact room, collect the first key piece and see a translucent copy replay your recent route. Each later pickup records another short route. The copies loop those recordings while you collect the remaining pieces and reach the exit. Your earlier movement becomes an obstacle you must now navigate around. They are recorded paths, not enemies secretly chasing the player's current position.

**First ten seconds:** the first nearby pickup creates a clearly signalled echo. A floor trace and a brief safe spawn cue explain its route. The player immediately sees the same motion replayed.

**Repeat loop:** enter room → collect pieces while planning future crossings → escape the accumulated echoes → earn a clear completion mark → attempt a changed layout or harder modifier. Different pickup positions, door timings and the player's own choices can change the next run. Do not start with a huge generated world or an endless item catalogue.

**Money shot:** the player rounds a corner and meets several versions of their earlier self moving through the same corridor.

**Solo and friends:** one player can obtain every piece and leave. In optional cooperative rooms, friends split pickups, coordinate paths and operate timed shortcuts. Every shortcut must also be usable by one player. Cap the total recorded hazards per room; adding friends must not multiply the count without a limit. Friends' echoes need readable ownership cues, not just different colours.

**Smallest complete slice:** one room, five pickups, one exit, at most six echoes, default blocky rigs and simple Parts. Standard movement plus an interaction button. Record short paths, interpolate visual motion and validate hazard contact consistently; no language-model AI or general pathfinding is required by the design. These are proposed implementation choices, not tested performance claims.

**Production risk:** replay/reset cues, fair collision and mobile readability. A looped recording needs a visible fade/reset rather than an unexplained teleport. If players can safely circle the room forever, the placement and objectives have failed to create decisions. If deaths are hard to understand, adding more clones will make it worse.

**Current neighbours:** native clone search found [Clone Engine](https://www.roblox.com/games/17882166032), [Clone Chaos](https://www.roblox.com/games/84316229168229), and [Clone Playground](https://www.roblox.com/games/97508731189435). Their descriptions advertise followers or sandbox experiments. Our proposed distinction is escaping dangerous recordings of the route we created. This limited check does not establish that no closer game exists.

**Success Formula:** **EXPLODE — a clear prototype hypothesis:** the title and a room full of hostile selves communicate the threat. **LAST — unproven:** route planning, mastery and changed layouts must produce voluntary repeats. **EARN — unresolved:** echo finishes, player cosmetics and presentation could fit, but cosmetic demand needs validation. Hazard visibility must remain equally readable for free players.

**Historical test question:** do new players understand what the echoes repeat, change their route because of them and choose another attempt? A one-room trial would test part of the interaction, but it would not establish an affordable full-game pipeline. This proposal is withdrawn.

## 2. TRAP THE GIANT! — strongest physical spectacle, higher engineering cost

**Promise:** build a tiny trap combination, then use yourself as bait to send a giant flying.

In a small arena, put a tripwire, sticky pad or springboard into limited placement sockets. The giant signals a charge at you. Draw its charge through your setup, dodge, and trigger the right trap at the right time. Finish by toppling it into the marked pit. This is an active bait-and-dodge boss encounter; standing behind automated defenses is not the intended core action.

**First ten seconds:** a starter springboard is already usable. The giant begins an obvious, slow first charge, allowing an immediate dodge and payoff before a building menu appears.

**Repeat loop:** choose a small trap loadout → bait and execute a combination → win a trophy and unlock a sidegrade → choose a boss behaviour or arena variant. A heavy giant, a jumper and a cautious giant should change the setup needed; different health totals alone are insufficient variation.

**Money shot:** a giant blocky avatar steps onto a tiny trap and tumbles into the pit.

**Solo and friends:** the same NPC can be beaten alone. With friends, one person baits while another times a trigger or prepares the next part of the combination. No second player is required to activate a device.

**Smallest complete slice:** one scaled default blocky avatar, one flat arena, three socketed traps and one clearly telegraphed charge pattern. Use scripted charge/stagger states and a bounded visual fall. Keep out arbitrary building destruction, procedural contraptions, advanced rope simulation and a large free-build editor.

**Current neighbours:** [Giant Survival](https://www.roblox.com/games/4003872968) already uses the giant threat. [Build a Trap](https://www.roblox.com/games/105790618962462) advertises a dummy running an authored obstacle course; [Build Traps with Friends](https://www.roblox.com/games/139527016733592) advertises traps against monsters. Traps and giant enemies are established ingredients. Our candidate must earn its distinction through player-controlled bait, timed commitment and readable combinations.

**Production risk:** the giant must hit traps predictably and react convincingly. Default avatars solve much of the mesh burden; they do not solve large-character motion, collision, trap tuning or replication. If the action degenerates into placing damage objects and waiting, this candidate has failed its intended advantage.

**Success Formula:** **EXPLODE — a clear spectacle hypothesis**, with the fall as the immediate promise. **LAST — unproven and content-sensitive:** trap interactions and boss behaviours must change decisions. **EARN — plausible but untested:** trap appearance, trophy presentation and player expression fit; the useful trap functions should be earnable through normal play. Rank second because it needs more game-feel engineering than the clone room.

## 3. ONE SLOT DUNGEON — strategy wildcard; lowest confidence

**Promise:** you can carry a key, a weapon or a torch—but only one at a time.

Escape short connected rooms by deciding what to hold, what to leave on the floor and which route to take. A key opens the exit but occupies the hand needed for a weapon. A placed torch lights an area while you fight, but retrieving it changes the next move. Dropped tools remain available and critical items have a recovery rule.

**First ten seconds:** a locked door, a visible key, a weapon and an approaching guard demonstrate the tradeoff in a small safe opening. Avoid a long inventory tutorial.

**Repeat loop:** choose a tool → move, place or swap it to solve a room → reach the next choice → escape the short run. New room conditions should change the useful order of actions. Side routes and different guard positions matter more than a large gear catalogue.

**Solo and friends:** every room is solvable by one person. Friends can split responsibilities—light, combat, key transport—while traversing the same rooms. Their presence should create coordination without making the solo route tedious.

**Smallest complete slice:** three short rooms, a key, sword and torch, one default-rig guard type, standard movement and one clear swap interaction. Reusable Parts and ordinary Tools carry the visuals. No trading, player market, large procedural dungeon generator or giant equipment catalogue in the first slice.

**Current neighbour and search limit:** [Poly Loot](https://www.roblox.com/games/124032631078772) supplies an adjacent combat/gear comparison. Native search for the exact phrase "one slot" returned mostly unrelated results; that is a weak collision check and cannot establish novelty. A closer genre/playthrough comparison is still needed before prioritizing production.

**Production risk:** the constraint may create tedious dropping and retrieving instead of strategy. A room with one obvious swap sequence has little repeat value. Enemy behaviour and genuinely different room solutions create more work than the small prop list suggests.

**Success Formula:** **EXPLODE — weaker than the first two:** the single-hand dilemma needs a good visual demonstration. **LAST — unproven:** alternate routes and different decisions must survive repeated play. **EARN — weakest fit so far:** appearance could work, but selling another slot would remove the premise. Keep this as the third comparison, not the first build.

## Withdrawal and evidence boundary

No idea in this document is currently recommended. Daniel's solo-production correction overrides the earlier ranking. Reassess future concepts from the cost of shipping, testing and maintaining their complete loop, rather than from prop count or the size of the first room.

These are withdrawn design proposals. None has passed gameplay, acquisition, retention or monetization testing. The relevant evidence consists of fresh charts, native search and creator descriptions; no new source-game playthrough occurred. The chart refresh is saved separately under `Research Libraries/Roblox_Ranked_Ideas_2026-10-29/`. No external game supplied the principal reference for this shortlist.

Related: [[Roblox Design Bible - 2026-10-29]], [[2026-10-29 - Roblox Native Mechanics and Production Screening]], [[2026-10-29 - Cross-Genre Mechanic Screening]].
