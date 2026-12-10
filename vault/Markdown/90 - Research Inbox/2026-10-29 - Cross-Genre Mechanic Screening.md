---
tags: [roblox, research, game-design, cross-platform, production-scope]
status: Breadth screening - design hypotheses; no selected project
reviewed: 2026-10-29
---

# Cross-genre mechanic screening

Make Rugs was Daniel's example of adapting a mechanic from another platform. It was not a preference for crafting, relaxing games, shop simulators or object finishing. The glass-art and string-art sequence overfit to that example. Glass art remains rejected for asset risk; string art is set aside as a game direction, with its offline asset exercise preserved.

Cheap assets are a production constraint. They do not decide the genre. Default Roblox characters, primitive props, icons and modular scenery can support action, movement, strategy, horror or puzzles. Conversely, simple-looking art can conceal expensive controls, physics, networking, content generation or balancing.

Follow-up: Daniel asked for more research with less dependence on external games. [[2026-10-29 - Roblox Native Mechanics and Production Screening]] is now the lead comparison. This external reference set remains supplementary; it is not a list of games to clone into Roblox.

This follow-up screens **15 external reference games across 10 mechanic families**, refreshes **19 public Roblox chart surfaces**, and refreshes **10 Roblox comparable descriptions**. It is a broader comparison, not an exhaustive study of these genres or a new chosen game. Store and host descriptions were reviewed; these source games were not newly played. All Roblox adaptation examples below are untested design hypotheses.

## Breadth comparison

| Family and references | Mechanic worth studying | Possible Roblox transfer | Actual production risk |
|---|---|---|---|
| One-input arcade — [Slice Master](https://www.crazygames.com/game/slice-master), [Crossy Road](https://apps.apple.com/us/app/crossy-road/id924373886) | Timing and commitment make a small input produce a clear success or failure | Short skill runs with visible near misses, immediate restarts and optional ghost challenges | A one-button interface can still require substantial motion tuning, camera work and course variety |
| Aiming and physical comedy — [Ragdoll Archers](https://www.crazygames.com/game/ragdoll-archers) | Aim, release and observe an exaggerated physical consequence; different projectiles change the decision | A bounded target arena using simple targets and a few mechanically distinct shots | Reliable aiming, hit detection, readable outcomes and constrained ragdoll replication |
| Combat builds and time control — [Brotato](https://store.steampowered.com/app/1942280/Brotato/), [SUPERHOT](https://store.steampowered.com/app/322500/SUPERHOT/) | Positioning plus combinations; alternatively, tying world motion to a player action | Small solo encounters where one clearly explained modifier changes how the player survives | Combat feel, enemy behaviour, balance and effects readability. Shared time control also needs an explicit multiplayer rule |
| Swarm tactics — [Mob Control](https://play.google.com/store/apps/details?id=com.vincentb.MobControl) | Aiming through different routes and gates changes the size and usefulness of a force | Direct a small visible crowd through meaningful forks and enemy formations | Entity budgets, visual clutter, simulation and ensuring arithmetic choices do not become automatic |
| Risk and extraction — [Dome Keeper](https://store.steampowered.com/app/1637320/Dome_Keeper/) | Leaving safety for resources competes with the need to return before an attack | Short expeditions where route, carry capacity and the return trip matter; NPC threats allow solo play | Threat pacing, return-route fairness, procedural layouts and a loss budget players tolerate |
| Spatial strategy and combinations — [Backpack Battles](https://store.steampowered.com/app/2427700/Backpack_Battles/), [Super Auto Pets](https://store.steampowered.com/app/1714040/Super_Auto_Pets/) | Arrangement or team order changes an automated outcome; combinations create another plan | Place a few functional pieces in a readable board or formation, then test against authored NPC opponents | Touch manipulation, explaining causality, combination balance and sufficient strategic diversity. Asynchronous human opponents alone do not guarantee a cold-start solo loop |
| Drawing and routing — [Doodle Road](https://www.crazygames.com/game/doodle-road), [Mini Motorways](https://store.steampowered.com/app/1127500/Mini_Motorways/) | Create a route, observe its consequences, revise the plan | Draw or place a bounded route, then watch it handle a specific moving challenge | Path validation, camera/input precision, traffic logic or stable collision, plus a supply of worthwhile problems |
| Observation horror — [The Exit 8](https://store.steampowered.com/app/2653790/The_Exit_8/) | Learn a familiar environment, notice a change, make a consequential decision | A compact repeatable setting with clear rules and varied, legible events | Atmosphere, sound, lighting and anomaly content remain real work. Memorized answers can exhaust the loop |
| Unusual movement and physics — [Clustertruck](https://store.steampowered.com/app/397950/Clustertruck/), [WHAT THE GOLF?](https://store.steampowered.com/app/785790/WHAT_THE_GOLF/) | Traversal through moving situations; a familiar input gains surprising consequences | One movement rule, modular hazards and short scenarios that invite another attempt | Mobile control, collision stability and authored variation. Avoid committing to arbitrary destruction or full vehicle simulation |
| Placement defense — [Bloons TD 6](https://store.steampowered.com/app/960090/Bloons_TD_6/) | Position, coverage, timing and upgrade choices alter defense outcomes | A small arena with a few distinct defenses and visible enemy counters | Waves, unit differentiation and balance create a large content burden; a conventional tower-defense clone offers little distinction |

These are different sources of enjoyment: mastery, surprise, planning, pressure, discovery, spectacle and expression. A persistent object, a sales loop, pets or rebirths are not mandatory connective tissue. Do not reproduce another game's assets, levels, interface, fictional identity or progression wholesale. Extract a relationship between input, choice and consequence, then test whether the Roblox version has its own reason to exist.

## Current Roblox lane check

The fresh sample was collected at approximately **18:09 UTC on October 29, 2026**. It includes the first 25 entries from each of 19 working surfaces: **475 rows and 386 unique experiences**. The request used a fresh session without account cookies. Region and device defaults were unspecified; this is not a representative global ranking. Rankings and public counters cannot establish retention, revenue, profitability or the cause of popularity.

| Current comparable | Sample position | What its refreshed creator description establishes |
|---|---|---|
| [Ragdoll Playground](https://www.roblox.com/games/106521346673466) | Up-and-Coming #1; Top Trending #20 | A 2D ragdoll sandbox with weapons, hazards, slow motion and room reset |
| [Cat Battles](https://www.roblox.com/games/130906410042392) | Action #5; Fun with Friends #17 | Grab, punch and shove combat, abilities and collectible appearance variants |
| [Drive a Cart Downhill!](https://www.roblox.com/games/88286531172202) | Obby & Platformer #2 | Steering, braking, hopping, crashes and a repeatable downhill run |
| [HUSH: They can hear.](https://www.roblox.com/games/133927229860262) | Action #4; Top Trending #22 | Sound-sensitive threats, looting, extraction and loss of carried items |
| [Scary Shawarma Kiosk](https://www.roblox.com/games/137826330724902) | Survival #4; Top Trending #4 | A night-shift service premise with threatening rules |
| [Game Of Life](https://www.roblox.com/games/85776559327018) | Strategy #4 | A board-game loop with choices, chance and an explicitly advertised solo bot mode |
| [Unscrew It!](https://www.roblox.com/games/109844970270991) | Puzzle #5 | Rotatable 3D screw puzzles, matching containers, limited space and authored levels |
| [Hot or Cold: Guess the Word!](https://www.roblox.com/games/100079017940927) | Puzzle #3 | Word guesses receive proximity feedback in a race against other players |
| [Dash World](https://www.roblox.com/games/80607040330429) | Obby & Platformer #6 | A platforming premise and creator-described level editor/community levels |
| [Tower Defense Simulator](https://www.roblox.com/games/3260590327) | Strategy #2 | Unit placement against enemy waves, bosses and unlocks |

These are advertised features, not newly observed play sessions. Several comparable descriptions explicitly require or emphasize other players; their solo usability was not verified. The sample shows adjacent lanes worth examining and makes a craft-only search unjustified. It does not prove that any proposed adaptation is unique. A specific pitch still needs a focused native Roblox search and closer comparable inspection.

## Success Formula screening

Every verdict below remains a **prototype hypothesis**. None has passed acquisition, retention or spending tests.

| Mechanic family | EXPLODE | LAST | EARN |
|---|---|---|---|
| One-input arcade | Clear near-miss/recovery footage is plausible; actual first-run appeal untested | Mastery and varying hazards plausible; cosmetic reskins alone insufficient | Appearance and presentation fit; spending motivation may be weak |
| Aiming/comedy | A readable exaggerated hit is plausible; own visual identity missing | Shot interactions and skill could vary attempts; depth untested | Cosmetic equipment plausible; paid accuracy/damage would undermine fair comparison |
| Combat/time control | Dramatic survival could communicate quickly; generic arena identity fails differentiation | Combinations and encounters plausible; balance burden high | Expression plausible; complete free combat must remain worthwhile |
| Swarm tactics | Crowd growth is legible; crowd count alone may be shallow | Conditional routes and counterplay needed; plain multiplication risks exhaustion | Cosmetic formations plausible; demand untested |
| Risk/extraction | A last-second escape is legible; first-ten-second action still needs design | Route decisions and threatened loot plausible; loss tolerance unknown | Appearance and safe presentation fit; avoid selling relief from an intentionally unpleasant loss loop |
| Spatial strategy | Visible cause/effect could work; a bag of tiny icons fails immediate readability | Combinations and ordering plausible; learning curve and dominant builds unresolved | Board/unit appearance plausible; willingness to pay unknown |
| Routing | A route visibly working or collapsing is legible | New constraints and optimization needed; authored-level cost unresolved | Presentation fits; functional freedom cannot be reserved for purchases |
| Observation horror | A recognizable wrong detail can create a strong moment | Long-term return is the weak law; surprises can be memorized | Expression may be secondary to immersion; EARN is unresolved |
| Movement/physics | A surprising traversal or failure is legible; own hook missing | Mastery and modular variations plausible; control quality decisive | Trails and appearance fit; demand untested |
| Placement defense | A counter or wave collapse is readable; conventional pitch fails distinction | Strategic variety plausible; content and balance burden high | Expression fits; paid power risks weakening strategy |

No family wins merely by having cheap models. Compare a small complete test from genuinely different families before expanding one. One-input movement, a short survival encounter and a compact spatial strategy problem would expose different strengths and costs; they are comparison formats, not selected projects.

For any eventual candidate, require one player to start immediately, perform the central action within ten seconds, complete a meaningful loop and choose another attempt. Friends should add an actual interaction or shared consequence. Test mobile input and the main technical risk before adding economies or collections. Observe comprehension, voluntary repetition and what players try differently; do not substitute an invented universal retention threshold.

## Evidence files and next decision

`Research Libraries/Roblox_Cross_Genre_2026-10-29/` contains the fresh chart snapshot, CSV, 10 comparable descriptions, a 15-reference ledger and the sample audit. It is separate from the earlier 918-resource library and the craft-heavy supplement; do not add the new counts without checking overlap.

The next game draft should explain one immediate fantasy, the actual controllable action, the visible consequence, why the next attempt differs, a sustainable asset/content pipeline and a major advantage over the closest Roblox neighbour. The current research has broadened the search space; it has not selected a replacement game.

Related: [[Roblox Design Bible - 2026-10-29]], [[2026-10-29 - Cross-Platform Mechanics for Roblox]], [[Roblox Experience Teardown and Iteration Method]].
