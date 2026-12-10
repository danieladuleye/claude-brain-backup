# Mechanic pattern library: choose systems by what they make players feel

A system should be added because it creates a **type of interesting experience**, not because another successful game has it. The examples below are design building blocks; none is a universal requirement.

## Action patterns

| Pattern | Player experience | Low-cost implementation concept | Misuse risk |
|---|---|---|---|
| **Timing window** | Satisfaction of precise execution | One visible power meter, one input | Repetitive perfect taps require no thinking |
| **Aim and trajectory** | Competence, surprising physics | Short aim cone or arc, forgiving early targets | Hard mobile input or inconsistent simulation |
| **Stealth/detection** | Observe, choose exposure | Sight cone + cover + reaction cue | Invisible rules and unfair capture |
| **Chase/escape** | Panic to relief | Pursuer with readable telegraphs, multiple paths | Movement stat trivializes encounters |
| **Positioning** | Outthink geometry | Raised platforms, chokepoints, shortcuts | Decorative maps with one dominant path |
| **Hold-vs-bank** | Risk management | Carry reward deeper for more, or secure it now | Punishes beginners excessively |
| **Reveal** | Anticipation and ownership | Distinctive random reward with clear rarity cues | Gambling-like exploitative pressure |
| **Construction** | Agency and visible authorship | Snap pieces, undo, shareable result | No meaningful tool clarity |
| **Trade/negotiation** | Read someone else's incentives | Counteroffer with feedback | Only one best price; hidden rigging |
| **Co-op dependency** | Shared struggle and trust | Two complementary roles | No fun if one player disappears |
| **Social rivalry** | Stories and competitive status | Challenges, races, friendly duels | Griefing and uneven power |
| **Collection/set** | Completion and identity | Curated index, set milestones | Too many filler objects, opaque gaps |
| **Optimizing routes** | Improvement through knowledge | Alternate route/time/energy costs | Faster route always trivial to discover |
| **Crafting discovery** | Experimentation and curiosity | Ingredient combinations and recoverable failures | Punitive hidden recipes |
| **Maintenance/repair** | Controlled chaos | State degrades; player prioritizes fixes | Endless busywork without decisions |
| **Supply and restock** | Shared-world anticipation | Genuine rotation with visible scarcity | Manipulative countdowns and forced schedules |
| **Procedural event** | Novel situations | Mix hazard, goal and reward modifiers | RNG changes outcome without player agency |
| **Player-generated challenge** | Pride and replay variety | Shareable obstacle/map seeds | Unmoderated or low-quality UGC |
| **Prestige/reset** | Meta-progress and accelerated rebirth | Reset resources for meaningful new feature | Mandatory repeated grind with no choice |

## The difference between **tension** and **friction**

**Tension**: player knows the stakes and has choices. **Friction**: player waits, fights UI, guesses hidden rules, or suffers random punishment. A long corridor, unskippable reveal, cooldown, or 10-second interaction can *look* like tense pacing on paper and be mere friction in use.

**Design test:** Ask players after an event whether they felt nervous/excited/curious or just impatient/confused. Record the actual behavior alongside answers.

## Reward placement as a design variable

**A: Before committing:** player sees a rare target first, decides whether risk is worthwhile. High agency, sometimes less reveal spectacle.

**B: During the action:** successful kick/search/skill check reveals a prize, which changes behavior halfway through.

**C: After securing:** object remains unknown until returned home; generates suspense but can make travel feel abstract.

**D: After waiting:** a delayed reveal or timed transformation; can encourage anticipation, but forced downtime must have another fun activity.

**E: Crafted/earned by choice:** player knows broad outcome, makes deliberate recipe/build/route decisions, and expresses mastery.

No placement is universally best. Pick the one that creates the decisions you want. If random paid outcomes exist, read Roblox's current [paid random item policy](https://create.roblox.com/docs/production/monetization/paid-random-items).

## Threat and relief patterns

- **Constant danger:** brief sessions and extraction escapes; powerful in short bursts, exhausting if extended.
- **Pressure valve:** safe pockets between timed waves. Makes players decide whether to retreat or push onward.
- **Countdown:** impending event; appropriate when choices matter before expiry.
- **Rival player:** unpredictable but can threaten fairness and accessibility.
- **Economy risk:** investment decisions can create stakes without chase or combat.
- **Social evaluation:** performance, creativity or fashion judged by others; moderate humiliation risk through safe interaction design.
- **No threat:** exploration, building and social sandbox can center comfort and curiosity instead.

## Progression dimensions (more than cash multipliers)

| Dimension | What advances | Example |
|---|---|---|
| **Power** | Win/collect faster | Stronger tool breaks tougher material |
| **Reach** | New space/routes | Movement ability crosses gap |
| **Efficiency** | Lower repetitive cost | Extra capacity reduces backtracking |
| **Variety** | New actions | Catching, fusing, bargaining, building |
| **Mastery** | Player grows, not just stats | Harder tactical opponents |
| **Expression** | Unique identity | Custom base, title, outfit, trail |
| **Understanding** | Learn a hidden but fair system | Recipe synergies, route shortcuts |
| **Social capital** | Trust and reputation | Group project, shared showroom |
| **Collection** | Finish and curate sets | Themed item families and progression milestones |
| **Autonomy** | Choose preferred path | Combat or trade routes both viable |

## Collision between systems

Add a system only after checking which other system it weakens:

- **Automatic collection** can remove the physical *return* action from a retrieval loop.
- **Infinite speed** can make chase or routing meaningless.
- **Offline income** can overtake active interaction if unchecked.
- **Powerful theft** can suppress newcomer investment and social goodwill.
- **Constant random rolls** can make earned skill irrelevant.
- **Hyper-rare rewards** can inspire some players but make realistic goals invisible to most.
- **Mandatory tutorials** can prevent the first promised action.
- **Complex multiplayer** can trap solo users in waiting rooms.

## 'Meaningful twist' checklist

1. Does it alter player decisions during a typical loop?
2. Does it produce an emotion/fantasy noticeably different from the reference?
3. Does it affect the action early, not after a long grind?
4. Does it have direct, unambiguous feedback?
5. Does the twist work with sound muted and on a phone?
6. Will it still be active in loop 20?
7. Could it create replay variety, mastery, player stories or a collection goal?
8. Can its effect be measured with a specific event/funnel?

If the only answer is 'it looks different', treat it as **positioning/aesthetic differentiation**, not mechanical innovation. Aesthetic identity still matters but is a separate design contribution.
