# Roblox Game Design, Marketing, Ads and LiveOps — Complete Research Compendium
**Compiled expanded edition:** October 15, 2026. **40 chapters**, approximately **38,173 chapter words**, **64 verified/indexed entries in the expanded dated register**. General-purpose design reference; not a project-specific document.

**Navigation:** For independent source files, worksheets and direct links, see [README.md](README.md). This compiled book preserves individual original chapter text; relative links inside chapters are relative to their source directory and may require opening the separate file.

---

# PART — FOUNDATIONS: IDEATION, MECHANICS, AND THE CORE LOOP


---

> **Original chapter:** [01_Foundations/01_CORE_LOOP_DESIGN.md](01_Foundations/01_CORE_LOOP_DESIGN.md)

# Universal game-loop design: designing something players WANT to repeat

**Primary references:** [Roblox core loops](https://create.roblox.com/docs/production/game-design/core-loops), [Tizzy loop taxonomy](https://prepublish.ai/youtube-transcript/CRCcsYEB_6A), [GMTK on feedback loops](https://www.youtube.com/watch?v=H4kbJObhcHw), [GMTK on engagement](https://www.youtube.com/watch?v=hbzGO_Qonu0).

## 1. Five units that people confusingly call 'the loop'

1. **Input/action:** the player jumps, aims, taps, carries, places, trades, votes, shoots, finds, or talks. Usually 0.1–5 seconds.
2. **Micro-loop:** observation → choice → action → feedback → correction. A moment-to-moment interaction chain, often seconds.
3. **Core loop:** a meaningful completed unit of play, e.g. search → dig → clean → sell → upgrade. Duration is genre-dependent.
4. **Session loop:** chooses a goal → earns progress → hits milestone → chooses next objective or stops. Spans minutes or more.
5. **Long-term/meta loop:** builds collection/mastery/identity/social progress over multiple sessions and returns voluntarily.

A technically complete action need not form a *fun* core loop. 'Click to gain 1 cash' has action and reward but often little choice, surprise or evolving situation.

## 2. The feedback circuit

**Perceived state → meaningful action → immediate legible consequence → changed state → new question.**

| Link | Design question | Warning sign |
|---|---|---|
| Perceived state | What can the player see or infer right now? | Important information exists only in hidden UI |
| Choice | What can they do that leads to different outcomes? | Always one dominant action with no judgment |
| Input | Is it understandable on the target device? | Complex hidden gestures, tiny touch targets |
| Response | Does the world clearly acknowledge the action? | Silent delays, invisible stat increments |
| Reward/cost | Does the result feel proportionate and fair? | Huge success/failure detached from player action |
| Next goal | Does success create an intelligible opportunity? | Player freezes, asks 'now what?' |

**Example, farming:** See plots/seed → choose seed → plant → grow/harvest visible object → money/collection advances → buy more land/tool. **Example, obby:** Observe obstacle → attempt timing → land or recover → see new challenge/checkpoint → retry. **Example, social roleplay:** Find partner → perform role action → get expressive response → create story → seek more interactions. Notice that the ideal loop differs.

## 3. Loop archetypes, with pros and traps

| Archetype                 | Repeated structure                                       | Why it can work                             | Common failure                                |
| ------------------------- | -------------------------------------------------------- | ------------------------------------------- | --------------------------------------------- |
| **Acquire/extract**       | Leave safety → claim item → survive → return → convert   | Risk and ownership, clear retreat decision  | Empty run distance, unfair theft              |
| **Collect/reveal**        | Obtain roll → discover identity → complete/upgrade       | Surprise, set goals, social rarity          | Long passive waiting, opaque odds             |
| **Incremental/tycoon**    | Produce → invest → expand efficiency → unlock            | Compounding decisions, visible growth       | Optimal play becomes entirely idle            |
| **Skill mastery**         | Observe challenge → execute → fail/learn → succeed       | Competence and deliberate practice          | Frustration without readable errors           |
| **Risk/reward roguelite** | Enter → choose threats/rewards → exit/die → meta improve | Variable choices and recoverable failures   | Randomness erases agency                      |
| **Builder/creative**      | Imagine → construct → inspect/share → iterate            | Agency, expression, user-generated stories  | No discovery, awkward tools or clear prompts  |
| **Social deception**      | Observe people → infer motives → act → reveal            | Human uncertainty and stories               | Exclusion, collusion, long idle downtime      |
| **Cooperative survival**  | Gather → specialize → respond to hazard → survive        | Coordination and emergent memorable rescues | Solo users cannot enjoy it                    |
| **Race/time trial**       | Choose line → execute → compare split → retry            | Learnable skill, small improvement          | Poor feedback on why time differs             |
| **Shop/crafting**         | Source → produce/craft → price → sell → reinvest         | Optimization plus tangible items            | Excess menu work, no interesting decisions    |
| **Exploration**           | Seek clue → choose path → discover → update map/tool     | Curiosity and surprise                      | Content exhausts with no systemic variability |
| **Combat/RPG**            | Scout → position → attack → loot → build character       | Mastery, buildcraft, anticipation           | Degenerates to stat-check button spam         |

## 4. The seven-axis decomposition (adapted from Tizzy)

For any candidate game, create a table with these columns:

| Axis | Ask | Examples of meaningful changes |
|---|---|---|
| **Fantasy** | What action fantasy is implied by the name? | Steal → rescue; survive → hunt; build → sabotage |
| **Signature mechanic** | What must the player *actually do*? | Skill-timed kick vs auto-buy; puzzle routing vs generic touch |
| **RNG information** | When does the player *learn* the outcome? | Value visible in world, after pickup, after return, after craft |
| **Level topology** | How does geometry affect decisions? | Branching route, risky shortcut, safe pockets, exploration |
| **Tension rhythm** | Where does anticipation rise and resolve? | Constant chase, pressure/safe alternation, timer, social bidding |
| **Progression** | What expands with investment? | Speed, action verbs, reach, capacity, automation, skill, choices |
| **Collection/identity** | What is accumulated and shown? | Catalog, trophies, pet lineup, unique builds, group reputation |

**Rule:** A 'twist' matters when it changes decisions, information, emotions or social consequences. Reskinning an egg as a football or pumpkin usually does not change the mechanical loop, though it may reach a different fantasy/audience.

## 5. Repeatability and player agency

A healthy repeated unit usually has at least one **variable** that the player cares about: (a) execution skill, (b) risk decision, (c) route/position, (d) changing information, (e) changing reward, (f) social interaction, (g) construction/optimization, or (h) story expression.

**Exercise:** Record ten loops. Note whether any *decision* was different. If not, ask if the repetition still feels satisfying for its sensory rhythm; some idle/casual games deliberately favor low mental demand. Do not inject unnecessary complexity merely because the table says so.

**Dominant strategy test:** If one action is best in every situation, why would anyone vary it? Add situational trade-offs (safe-small reward vs risky-large reward) *only if* players can perceive the alternatives.

## 6. Pacing as a tension waveform

A rhythm might be **anticipate → attempt → resolve → breathe → choose next**. Another can alternate safe planning and intense execution. Avoid endless 'danger' with no relief, and avoid suspense stretched into a long timer with no meaningful actions while waiting. Cozy and contemplative games deliberately use lower-intensity waves. Emotional rhythm must match the fantasy.

Diagram your loop by 5-second chunks. Mark **A** action, **C** decision, **T** tension, **R** reward, **W** involuntary wait. A high proportion of **W** before the first reward deserves investigation.

## 7. Progression must feed back into what players DO

A multiplier alone may amplify rewards but can fail to create novel play. Meaningful progression can unlock **new routes**, **stronger tool physics**, **different risk management**, **customizable builds**, **player expression**, or **new mastery**. The best upgrade is not always the highest number; it is often the upgrade the player can *feel* on the next run.

Use the **next-action test:** after buying the item, can the player describe a different decision they will make next? If not, the upgrade may be pure numeric inflation. Pure numeric inflation is not always bad; incremental games often make that the central joy. Evaluate against genre intent.

## 8. First fun and retention are different

A mechanic can be fun for 20 seconds but exhaust its interest in 10 minutes. Conversely, a complex economy may sustain weeks once learned but repel nearly everyone before understanding. Study three levels separately:

- **0–60 seconds:** promise matched, control discovered, feedback experienced.
- **First full loop:** meaningful success or recoverable failure, acquired progress, new objective.
- **3+ sessions:** a genuinely different objective or possibility emerges without requiring coercive daily checking.

These are **study windows**, not fixed stopwatch requirements.

## 9. Seven falsifiable loop tests

1. **Value before reward:** Remove money/rare prizes in a prototype. Is basic action still pleasant?
2. **Novelty exhaustion:** After 10–20 repeats, can players explain what changed?
3. **Observation:** Watch new users without instruction. What action do they try first?
4. **Next goal:** Ask after first win, 'What would you do now?' A clear answer indicates legibility.
5. **Failure fairness:** Ask after a loss, 'Why did that happen, and could you prevent it?'
6. **Shortcut abuse:** Is sitting still, exploiting a system, or leaving the game running the rational path?
7. **Choice:** Are people using different viable strategies or just the one number-optimal routine?

## 10. Sample loop pitch cards (portable)

**Rescue simulator:** *See endangered creature → navigate hazard → rescue → transport → build sanctuary → unlock unusual species.* Unique axis: emotional connection and traversal. Potential test: can users rescue within first session without tutorial wall?

**Delivery chase:** *Accept package → choose fast/risky path → deliver before timeout → customize vehicle → harder contracts.* Unique axis: route optimization, consequences of poor decisions. Test: do players vary routes or just drive straight?

**Craft-and-trade:** *Discover material → experiment with recipe → appraise result → sell/trade → upgrade workshop.* Unique axis: discovery, economy. Test: does crafting feel like an action or like processing a form?

**Social showroom:** *Make thing → arrange display → invite feedback → iterate → collaborate.* Unique axis: social judgment and expression. Test: can a new player create something they are proud to show in one session?

**Time-trial combat:** *Choose loadout → attempt encounter → analyze error → upgrade/build → retry for better medal.* Unique axis: mastery, not randomness. Test: can players state what they learned when they fail?

---

**Core takeaway:** A loop is not simply a formula you repeat. It is a series of **decisions, consequences and motivations** that people freely choose to repeat. A visually expensive loop can still fail this test.


---

> **Original chapter:** [01_Foundations/02_GAME_IDEATION_AND_MARKET.md](01_Foundations/02_GAME_IDEATION_AND_MARKET.md)

# Game ideation, niche choice and market validation

**Source basis:** Tizzy's [idea mining](https://prepublish.ai/youtube-transcript/BNdHkeKRUdE), [off-platform mechanic research](https://prepublish.ai/youtube-transcript/8q6kdFVL_fY), [supply and demand](https://prepublish.ai/youtube-transcript/dUmh6GAvJ-E), [comparative game design](https://prepublish.ai/youtube-transcript/CRCcsYEB_6A), and Roblox's [design-for-platform](https://create.roblox.com/docs/production/game-design/design-for-roblox).

## 1. Start from a fantasy, not a feature checklist

Weak: "A game with pets, abilities, rebirths, crates, ten currencies, codes and weather." Strong: "Steal a strange creature from a dangerous laboratory and make it yours." Strong: "Build an impossible roller coaster your friends can ride." Strong: "Keep a sinking ship alive together as one player steers and another repairs." The strongest pitch *can be imagined before an interface appears*.

**Fantasy formula:** `player verb + emotionally distinctive object or situation + consequence`.

What makes a fantasy *clickable* is audience-specific. A few players want to be a wizard, others want to play a life simulator. Don't assume the youngest audience, highest search volume or newest meme is appropriate for every game.

## 2. Where to look for research signals

- **Existing Roblox experiences:** old successes, breakout titles, niche games, underplayed genres, player comments, experience thumbnails and first 5 minutes.
- **Off-Roblox games:** Steam genres and tags, browser portals (e.g., CrazyGames), mobile game videos, Minecraft servers, Garry's Mod formats, party and tabletop mechanics.
- **Fantasy outside games:** children's imaginary scenarios, movies, sports, hobbies, classroom dares, playful anxieties, jobs, social roles.
- **User demand:** complaints such as "I love X but wish it had Y"; repeated requests; tutorials with strong organic interest.
- **Technical viability:** number of input actions, network responsiveness, mobile performance, asset burden, required concurrency and AI/pathfinding complexity.

**Never equate 'this game is popular' with 'any clone of this is a good opportunity'.** Differentiate novelty, saturation, audience reach and production quality.

## 3. The validated-opportunity dossier

Write one page per promising concept with:

| Field | Example answer |
|---|---|
| Core verb | Repair |
| Core fantasy | "We are a ridiculous crew keeping an airship from exploding" |
| Existing proof of interest | Co-op chaos games elsewhere; a handful of Roblox examples |
| Gap | Existing competitors require long sessions or complex controls |
| Simple prototype | One room, three repairable failures and one shared timer |
| Audience | Friends seeking 5-minute chaotic co-op, but solo mode possible |
| Distinguishing mechanic | Players have complementary roles, only one can steer |
| Failure mode | Needs friends online; anonymous matchmaking may feel empty |
| First-session test | Can two strangers complete a rescue without voice chat? |
| Why return? | Randomized emergencies, cosmetics, records, new ship layouts |

## 4. Demand × clarity × differentiation × feasible quality

Score each idea 1–5 for:

- **Recognizability:** can unfamiliar players instantly predict what they do?
- **Audience evidence:** do people already voluntarily play/watch related experiences?
- **Meaningful differentiation:** does your game change decisions, emotion or social stories?
- **Minute-one accessibility:** mobile + console + mute, not a wall of rules?
- **Replay variability:** skill, risk, novelty, social dynamics or creation?
- **Progression potential:** reasons for increasingly interesting *actions*?
- **Production leverage:** achievable with time/assets/team you possess?
- **Authentic marketing:** at least three readable, truthful visual promises?

Treat scores as a *discussion tool*. Weight gameplay feasibility high for a solo developer. Do not pretend that a sum like 33/40 scientifically predicts visits.

## 5. Market positioning matrix

**Crowded and lookalike:** low effort to understand but hard to stand out. **Crowded but meaningfully different:** existing demand and room for a new action. **Unproven but clear fantasy:** validate with cheap prototypes. **Novel and hard to explain:** often needs a demonstrable short clip, not a 40-page GDD.

One useful 2×2: horizontal = recognizable vs unfamiliar format; vertical = shallow reskin vs genuinely different action. Target the upper-middle: recognizable entry, distinct repeated play.

## 6. Translate rather than trace

When adapting an idea, identify the **invariant pleasure** and rebuild it for Roblox. E.g., the pleasure of negotiation from a browser shop game might become rapid NPC offers and humorous reversals rather than reproducing a whole PC management interface. The pleasure of tactical position might become one button and clever arena geometry, not ten hotkeys.

Do not copy brand identities, copyrighted models, thumbnail artwork or other creators' unique assets. Respect Roblox rules about non-unique experiences and metadata.

## 7. Validation in three increasingly expensive steps

**Step A: Concept recognition.** Show title/thumbnail alone to 5–10 unfamiliar people. Ask them to describe the expected verb. Record confusion. This tests packaging clarity, *not retention*.

**Step B: Ugly prototype.** Make the promised action playable with placeholder art. Have unfamiliar people try it without live instruction. Record first action, first outcome, frustration and whether they voluntarily repeat. This tests *basic play*.

**Step C: Small cohort/beta.** Instrument the first-loop funnel and meaningful repeated actions. Track 30/60/180-second bounce, first full-loop completion, next-loop starts, performance, return days and qualitative feedback. This tests a limited audience, not guaranteed mass appeal.

**Avoid building the shop, rebirth, daily rewards and 50 collectible tiers before confirming Step B.**

## 8. Red flags that predict expensive mistakes

- "It's successful because the original is successful."
- "We'll add the fun part later."
- "Players will stay because there are hundreds of upgrades."
- "Our twist is a new theme, but the controls and decisions are identical."
- "The trailer shows an action that's not in the first five minutes."
- "Every minute needs to be full of flashing rewards."
- "We need 20 systems at launch because competitors have 20."
- "Nobody will play it solo; we'll add solo support after release" when friend matchmaking is unproven.

## 9. The 10-idea sprint

1. Choose two audience fantasies (e.g. builder + rescue, survival + food, sports + shop).
2. Write five primary verbs for each (deliver, escape, negotiate, hide, perform, build, judge…).
3. Combine a verb with an unusual physical consequence.
4. Reduce every concept to the first 20 seconds in one sentence.
5. Eliminate ideas with no viable low-asset prototype.
6. Compare each surviving concept with 3 current reference games on the seven-axis matrix.
7. Pick the strongest *mechanical* distinction, not only a theme.
8. Storyboard the first complete loop and first upgrade.
9. Test a greybox with unfamiliar players.
10. Keep an evidence log explaining which idea you rejected, and why.

**Output:** three playable-prototype candidates, not one enormous design document.


---

> **Original chapter:** [01_Foundations/03_MECHANIC_PATTERNS.md](01_Foundations/03_MECHANIC_PATTERNS.md)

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


# PART — CREATOR RESEARCH AND ORIGINAL TRANSCRIPT SYNTHESIS


---

> **Original chapter:** [02_Research/00_EVIDENCE_COVERAGE_AND_RESEARCH_METHOD.md](02_Research/00_EVIDENCE_COVERAGE_AND_RESEARCH_METHOD.md)

# Evidence coverage, verification and research workflow

## What was actually checked

- **21 caption pages**, one per Tizzy upload visible in the [indexed channel catalog](https://prepublish.ai/youtube-channel/tizzyrblx12), were opened via web research. Direct caption links and individual notes are in the transcript atlas and CSV.
- The **four highest-priority caption sources** (design taxonomy, five viral qualities, measuring stats, monetization) and **LiveOps** were inspected in particular detail. Other recordings receive more concise summaries; the atlas is not a sentence-by-sentence annotation.
- Official Creator Hub docs were checked for core loops, design for Roblox, discovery, funnels, monetization, economies and paid random items. These should supersede influencer videos on policy or platform algorithm details.
- Relevant Game Maker's Toolkit, GDC, Razbuten, GameAnalytics and open-source reference resources were separately identified. **Most of these additional videos are curated for future study, not claimed to be transcript-reviewed.**
- `_JyiKfNNqls`: both the YouTube page and an alternate transcript URL failed to resolve. The correct title/content remains **unknown**.

## What this library means by 'analyzed'

**For a transcript-backed entry:** source page found, captions available, claim/theme extracted, design action derived, caveat documented, link preserved. **Not** proof the speaker's financial figures are true, a product remains current, or their exact demonstration was independently reproduced in Roblox Studio.

**For a supplementary video:** title, origin and link verified where possible, plus a reason to watch. These are called *curated*, not *fully analyzed*.

**For game examples:** unless directly tested, examples reflect a speaker's account of a game at the time of recording. Do not treat them as the current mechanics of the live game.

## Reliability order

1. A live playable build, instrumented outcomes and observed representative users are the best evidence of **that build's** actual player experience.
2. Official platform documentation is the best evidence for Roblox API/policy/discovery definitions.
3. Original developer GDC talks/postmortems and creator video captions offer situated experience, not controlled scientific proof.
4. Aggregators and public comments offer ideas and cross-references, often not independently checked.
5. Our design prescriptions are **hypotheses** until tested.

## How to capture new videos (repeatable protocol)

1. Record the canonical YouTube URL, creator, publication date, duration and topic.
2. Try video captions or an accessible authorized transcript page. Store **the URL**, not a full republished copyrighted transcript.
3. Extract speaker's **claim**, **evidence/example**, **hidden assumption**, **condition where it fails**, **principle**, and **testable design implication**.
4. Tag claims by area: `IDEA`, `FANTASY`, `ACTION`, `LOOP`, `RNG`, `TENSION`, `LEVEL`, `FTUE`, `PROGRESSION`, `SOCIAL`, `LIVEOPS`, `DATA`, `DISCOVERY`, `MARKETING`, `MONETIZATION`, `PROCESS`.
5. If a creator gives a numeric benchmark, note the date, sample, cohort and whether it is a stated target, anecdote or verified measurement.
6. Compare any current platform-specific advice to **official** docs; mark differences and expiration risk.
7. Write one mini-experiment that might disprove the advice. Save outcome with date, cohort/device and build version.

### Source-analysis card

```text
Source ID:
Video/link:
Creator, publication date:
Transcript access: full captions / partial / none
Main claim:
Example the speaker gives:
What the source actually demonstrates:
What it DOES NOT demonstrate:
Game genres where this might apply:
Alternative explanation:
Low-cost test (player action, condition, metric, guardrail):
Source confidence: primary / transcript / indirect / hypothesis
Next check date:
```

## Common errors to avoid

**Survivorship bias:** a successful creator discusses their hits, not the full distribution of unseen failures. **Selection bias:** players who reach late zones are already unusual. **Causal confusion:** a retention increase that coincided with a patch may come from traffic-source changes. **Overgeneralization:** an action game's useful chase mechanic may make a cozy game worse. **Metric gaming:** AFK playtime can grow without improved enjoyment. **Compliance drift:** Roblox paid-item and discovery requirements can change.

## Revisit schedule (manual checklist, not an automatic service)

- Before every release: official monetization, paid RNG, input, performance and current analytics definitions.
- Every 30–60 days during active research: creator channel uploads and major discovery documentation changes.
- After each player test: update tested hypotheses and add observed player behavior to the decision log.


---

> **Original chapter:** [02_Research/01_TIZZY_21_TRANSCRIPT_ATLAS.md](02_Research/01_TIZZY_21_TRANSCRIPT_ATLAS.md)

# Tizzy RBLX: 21 indexed videos, transcript-backed design atlas

**Coverage:** The caption page for each listed video was opened and its major claim synthesized; highest-impact videos received deeper review. This is **not** a reprint of the captions nor a claim the speaker's earnings/CCU are independently verified. Some captions are auto-generated and may mishear names. The source channel inventory may not be exhaustive. For every row, click **Caption transcript** to inspect the primary spoken material directly.

**How to use:** Select a design problem → choose an entry below → extract a falsifiable principle → compare to official docs where appropriate → run one prototype/test. Each note separates what the speaker says from a generalized suggested application and a caveat.

### Contents by theme

| Theme | Best entries |
|---|---|
| Loop anatomy, innovation | 01, 06, 15 |
| Market/ideas/differentiation | 08, 13, 18, 21 |
| First session, fantasy, game feel | 04, 05, 12 |
| Iteration, team, execution | 02, 07, 16, 20 |
| Discovery and packaging | 09, 10, 14, 17, 19 |
| Long-term retention, LiveOps | 03, 04, 06 |
| Products and economy | 11, 12 |

### Quick transcript catalog

| # | Date | Video | Captions | Primary angle |
|---:|---|---|---|---|
| 01 | 2026-09-23 | [Roblox Game Design Explained Like You're 5 Yrs Old](https://www.youtube.com/watch?v=CRCcsYEB_6A) | [Caption transcript](https://prepublish.ai/youtube-transcript/CRCcsYEB_6A) | design taxonomy |
| 02 | 2026-09-14 | [I made ANOTHER $44,052/mo roblox game (3rd one in a row)](https://www.youtube.com/watch?v=E_tVm3bc5Xo) | [Caption transcript](https://prepublish.ai/youtube-transcript/E_tVm3bc5Xo) | execution |
| 03 | 2026-08-05 | [How I Keep My $131,230/mo Roblox Game Alive (Live Ops Tutorial)](https://www.youtube.com/watch?v=TVdqb9O0RMw) | [Caption transcript](https://prepublish.ai/youtube-transcript/TVdqb9O0RMw) | live ops |
| 04 | 2026-07-28 | [I Found 5 Things That Guarantee a Viral Roblox Game](https://www.youtube.com/watch?v=FnsIL4zPCQg) | [Caption transcript](https://prepublish.ai/youtube-transcript/FnsIL4zPCQg) | design pillars |
| 05 | 2026-07-20 | [My Roblox Game Makes $119,300/mo (38K CCU, here's how)](https://www.youtube.com/watch?v=LZOohZHsJus) | [Caption transcript](https://prepublish.ai/youtube-transcript/LZOohZHsJus) | execution/data |
| 06 | 2026-07-13 | [I Made ANOTHER $25,070/mo Roblox Game (13.1k CCU)](https://www.youtube.com/watch?v=nggNvUILQ1I) | [Caption transcript](https://prepublish.ai/youtube-transcript/nggNvUILQ1I) | depth pvp map |
| 07 | 2026-07-06 | [My Roblox game makes $28,910/mo, here's what I learned...](https://www.youtube.com/watch?v=EZzztgpSaTU) | [Caption transcript](https://prepublish.ai/youtube-transcript/EZzztgpSaTU) | iteration/testing |
| 08 | 2026-06-29 | [How I Make My Roblox Games Go Viral Everytime](https://www.youtube.com/watch?v=4ms4cp2mrtM) | [Caption transcript](https://prepublish.ai/youtube-transcript/4ms4cp2mrtM) | demand |
| 09 | 2026-06-24 | [How I Make High Quality Roblox Thumbnails with AI](https://www.youtube.com/watch?v=az7em1IoBhA) | [Caption transcript](https://prepublish.ai/youtube-transcript/az7em1IoBhA) | packaging |
| 10 | 2026-06-20 | [BIG UPDATE! New Roblox Algorithm Changes June 2026](https://www.youtube.com/watch?v=pu2o80prNV8) | [Caption transcript](https://prepublish.ai/youtube-transcript/pu2o80prNV8) | discovery |
| 11 | 2026-06-15 | [Roblox Game Monetization Explained Like You're 5](https://www.youtube.com/watch?v=zoz3PSMqets) | [Caption transcript](https://prepublish.ai/youtube-transcript/zoz3PSMqets) | monetization |
| 12 | 2026-06-10 | [How to Improve Your Roblox Game Stats FAST](https://www.youtube.com/watch?v=HFcegpPPvpI) | [Caption transcript](https://prepublish.ai/youtube-transcript/HFcegpPPvpI) | metrics |
| 13 | 2026-06-06 | [The #1 Reason Nobody Finds Your Roblox Game (How To Get Players)](https://www.youtube.com/watch?v=dUmh6GAvJ-E) | [Caption transcript](https://prepublish.ai/youtube-transcript/dUmh6GAvJ-E) | positioning |
| 14 | 2026-06-01 | [Roblox's 500 Highly Engaged Players Update Explained Like You're 5](https://www.youtube.com/watch?v=Rkgbcv6omPg) | [Caption transcript](https://prepublish.ai/youtube-transcript/Rkgbcv6omPg) | historical policy |
| 15 | 2026-05-29 | [Only the top 1% of Roblox developers know this...](https://www.youtube.com/watch?v=0pMW1T0rdUI) | [Caption transcript](https://prepublish.ai/youtube-transcript/0pMW1T0rdUI) | design mindset |
| 16 | 2026-05-26 | [How to pump out high quality Roblox games FAST](https://www.youtube.com/watch?v=7tYPvXYlif8) | [Caption transcript](https://prepublish.ai/youtube-transcript/7tYPvXYlif8) | scope |
| 17 | 2026-05-23 | [Roblox Sponsored Ads Explained Like You're 5 Years Old](https://www.youtube.com/watch?v=owMnhg3fn_M) | [Caption transcript](https://prepublish.ai/youtube-transcript/owMnhg3fn_M) | marketing |
| 18 | 2026-05-19 | [I paid a top dev $300 to teach me how he finds Roblox game ideas...](https://www.youtube.com/watch?v=8q6kdFVL_fY) | [Caption transcript](https://prepublish.ai/youtube-transcript/8q6kdFVL_fY) | ideation |
| 19 | 2026-05-16 | [The Roblox Algorithm Explained Like You're 5 Years Old](https://www.youtube.com/watch?v=inWzxY26NXo) | [Caption transcript](https://prepublish.ai/youtube-transcript/inWzxY26NXo) | historical discovery |
| 20 | 2026-05-13 | [This AI-Made Roblox Game is PRINTING Money (Steal His Strategy)](https://www.youtube.com/watch?v=RQe-MLgY_Zc) | [Caption transcript](https://prepublish.ai/youtube-transcript/RQe-MLgY_Zc) | AI/scoping |
| 21 | 2026-05-11 | [How to find AND STEAL Roblox game ideas before they blow up!](https://www.youtube.com/watch?v=BNdHkeKRUdE) | [Caption transcript](https://prepublish.ai/youtube-transcript/BNdHkeKRUdE) | trend analysis |

---

## Individual video analyses

### 01. Roblox Game Design Explained Like You're 5 Yrs Old

**Video:** https://www.youtube.com/watch?v=CRCcsYEB_6A  
**Original captions:** https://prepublish.ai/youtube-transcript/CRCcsYEB_6A  
**Principle [C]:** The difference between a copied theme and a meaningful design twist.

**What the transcript teaches [C]:** Breakdown axis: fantasy/primary verb, distinguishing mechanic, repeated loop, player-facing RNG timing, level topology, source and timing of tension, progression and collection. He contrasts Ride a Pet, Steal an Egg, Escape Tsunami for Brainrots, Kick a Lucky Block, Dig and Clean, and Surf and Rescue. A repeated safe-base → acquire → return → improve skeleton can be adapted in genuinely different ways.

**Transferable experiment/application [H]:** Make a seven-column comparison table for three peer games. Change one dimension that alters players’ *choices*, not merely icons or visual theme. Try moving reward information before vs after an extraction and observe whether risk-taking changes.

**Evidence limit / failure case:** The speaker’s “20% change” and CCU predictions are anecdotes/heuristics, not a measurable threshold. Different games may share a broad loop yet differ hugely in execution.

### 02. I made ANOTHER $44,052/mo roblox game (3rd one in a row)

**Video:** https://www.youtube.com/watch?v=E_tVm3bc5Xo  
**Original captions:** https://prepublish.ai/youtube-transcript/E_tVm3bc5Xo  
**Principle [C]:** Execution and team culture outweigh mechanically interesting brainstorming.

**What the transcript teaches [C]:** Mostly a mindset/execution talk rather than a detailed design lesson. He acknowledges team members responsible for programming/level design, advocates keeping commitments, learning from failure and doing more than consuming educational content.

**Transferable experiment/application [H]:** For any new concept write observable acceptance criteria for its first loop, give the prototype a deadline and test with strangers. Treat designs as production decisions rather than limitless wish lists.

**Evidence limit / failure case:** Revenue numbers are self-reported. Motivation advice is neither quantitative design evidence nor a substitute for testing.

### 03. How I Keep My $131,230/mo Roblox Game Alive (Live Ops Tutorial)

**Video:** https://www.youtube.com/watch?v=TVdqb9O0RMw  
**Original captions:** https://prepublish.ai/youtube-transcript/TVdqb9O0RMw  
**Principle [C]:** LiveOps has two tempos: rapid patches and planned content updates.

**What the transcript teaches [C]:** He distinguishes hotfix/patch work (errors, security, exploits, tweaks) from larger scheduled updates. Planning incorporates qualitative feedback, quantitative data and competitor research. He argues a game can die when owners exploit their audience rather than respond to it.

**Transferable experiment/application [H]:** Maintain two backlogs. Patch problems as discovered. Update with an explicit player need, expected behavior change, primary metric and guardrail. Build content from systems that already exist, not arbitrary extra mechanics.

**Evidence limit / failure case:** He says the player is “usually” right; vocal feedback is not representative of every player. Analytics alone also has confounders.

### 04. I Found 5 Things That Guarantee a Viral Roblox Game

**Video:** https://www.youtube.com/watch?v=FnsIL4zPCQg  
**Original captions:** https://prepublish.ai/youtube-transcript/FnsIL4zPCQg  
**Principle [C]:** Five high-level factors: clickable fantasy, onboarding, social interaction, simple depth, shareable moments.

**What the transcript teaches [C]:** He frames a clickable fantasy as an immediately understandable imaginative activity. The first actions should *demonstrate* the mechanic and payoff. Companions create stories, uncomplicated controls hide room for mastery, and high-emotion moments can become organic clips.

**Transferable experiment/application [H]:** Write a one-sentence player fantasy with an action verb. Prototype the opening from a blank account. Identify an emergent moment a friend would recount. Remove early UI that does not help the promised activity.

**Evidence limit / failure case:** The headline claims a “guarantee”; there is none. The video’s optimistic early-retention figures are his preferred targets, not official cross-genre thresholds.

### 05. My Roblox Game Makes $119,300/mo (38K CCU, here's how)

**Video:** https://www.youtube.com/watch?v=LZOohZHsJus  
**Original captions:** https://prepublish.ai/youtube-transcript/LZOohZHsJus  
**Principle [C]:** Turn a marketable idea into a complete, polished first-session experience.

**What the transcript teaches [C]:** A successful game story stressing recognizable audience desires, fast first-session comprehension, substantial iteration and peer observation. His commentary connects action feedback, tutorial design and the emotional value of what the player acquires.

**Transferable experiment/application [H]:** For a new prototype, write the exact first-minute promise and film five unseen testers. Evaluate whether controls, feedback and rewards match what the acquisition creative implied.

**Evidence limit / failure case:** Case-study success is not a controlled experiment. His revenue/CCU and the causes attributed to them are unverified.

### 06. I Made ANOTHER $25,070/mo Roblox Game (13.1k CCU)

**Video:** https://www.youtube.com/watch?v=nggNvUILQ1I  
**Original captions:** https://prepublish.ai/youtube-transcript/nggNvUILQ1I  
**Principle [C]:** A simple repeated action can gain depth from level geometry and unpredictable players.

**What the transcript teaches [C]:** He discusses defending and rolling collectible objects with PvP variance. Instead of adding ten actions, movement geometry, hiding, elevations, and optional interaction can create different escapes and emergent stories. He reports iterative economy adjustments.

**Transferable experiment/application [H]:** Draw the layout as a decision graph: exposed route, risky shortcut, defensive position, escape or retreat option. Test whether 10 attempts produce different choices; count dominant strategies.

**Evidence limit / failure case:** PvP benefits some games but can destroy fairness/safety for others. Social design must match player intent.

### 07. My Roblox game makes $28,910/mo, here's what I learned...

**Video:** https://www.youtube.com/watch?v=EZzztgpSaTU  
**Original captions:** https://prepublish.ai/youtube-transcript/EZzztgpSaTU  
**Principle [C]:** Iteration and honest external tests beat polishing unseen assumptions.

**What the transcript teaches [C]:** An account of production learning, quality thresholds, shipping, tracking outcomes and recruiting capable collaborators. Several sections concern management and business rather than game mechanics.

**Transferable experiment/application [H]:** Schedule a plain greybox playtest before final art. List first-loop blockers and prioritize the ones that prevent comprehension or reliability.

**Evidence limit / failure case:** Sustained results depend on factors outside a single stated rule, including market timing, creative production and team execution.

### 08. How I Make My Roblox Games Go Viral Everytime

**Video:** https://www.youtube.com/watch?v=4ms4cp2mrtM  
**Original captions:** https://prepublish.ai/youtube-transcript/4ms4cp2mrtM  
**Principle [C]:** Market opportunity comes from finding proven demand plus unmet expression.

**What the transcript teaches [C]:** He looks beyond Roblox for popular fantasies/mechanics from Steam, browser games, other platforms and cultural trends. He distinguishes audiences that want an activity from what Roblox already supplies.

**Transferable experiment/application [H]:** Create a market evidence dossier: other Roblox examples, another gaming platform, public interest signals, a clearly underserved player type. Prototype the missing action.

**Evidence limit / failure case:** He acknowledges that game predictions can fail. Popularity elsewhere is only evidence of potential demand, not proof of Roblox traction.

### 09. How I Make High Quality Roblox Thumbnails with AI

**Video:** https://www.youtube.com/watch?v=az7em1IoBhA  
**Original captions:** https://prepublish.ai/youtube-transcript/az7em1IoBhA  
**Principle [C]:** Thumbnail composition is part of the product promise.

**What the transcript teaches [C]:** A thumbnail creation tutorial whose transferable lesson is legibility: one focal activity, emotion, clear action/consequence, and polish that remains readable at small sizes.

**Transferable experiment/application [H]:** Make 3 thumbnails for a prototype using actual assets; have unfamiliar players say what gameplay they expect. Compare the answer with the first playable minute.

**Evidence limit / failure case:** Fancy rendered marketing images can raise wrong-audience clicks and make bounce worse. AI tools are not a substitute for gameplay clarity.

### 10. BIG UPDATE! New Roblox Algorithm Changes June 2026

**Video:** https://www.youtube.com/watch?v=pu2o80prNV8  
**Original captions:** https://prepublish.ai/youtube-transcript/pu2o80prNV8  
**Principle [C]:** Discovery metrics were changing in June 2026; understand the ranking questions, not a magic formula.

**What the transcript teaches [C]:** He describes attention to play-through rate, first-play bounce, play days, playtime and related signals, including platform-specific funnel problems. His account is time-sensitive and should be verified against current Roblox Discovery docs.

**Transferable experiment/application [H]:** Create a diagnostic split: thumbnail/exposure issue vs short-session bounce vs low return days. Segment mobile/PC/console and organic/ad sources.

**Evidence limit / failure case:** Use Roblox Creator Hub for the current metric names/definitions. Historical advice can age quickly.

### 11. Roblox Game Monetization Explained Like You're 5

**Video:** https://www.youtube.com/watch?v=zoz3PSMqets  
**Original captions:** https://prepublish.ai/youtube-transcript/zoz3PSMqets  
**Principle [C]:** Monetization should respond to what players value without breaking the loop.

**What the transcript teaches [C]:** He analyzes existing purchases, experiments with stronger tiers of popular paid speed products, and observes players behaving unexpectedly (AFK in an active game). He explicitly cautions that an automatic collector can destabilize an economy.

**Transferable experiment/application [H]:** Before adding an offer, trace player behavior and map the economy. For each product, ask what repeated action it removes or changes and whether the free game still feels good. Price-test responsibly.

**Evidence limit / failure case:** Other parts advocate aggressive recurring consumables and protection offers. Do not copy without considering player trust, minors and platform policy. Creator revenue claims are self-reported.

### 12. How to Improve Your Roblox Game Stats FAST

**Video:** https://www.youtube.com/watch?v=HFcegpPPvpI  
**Original captions:** https://prepublish.ai/youtube-transcript/HFcegpPPvpI  
**Principle [C]:** Treat metrics as a diagnosis followed by an experiment.

**What the transcript teaches [C]:** He uses qualitative observations, quantitative funnels and competitor study to make an educated change. He associates poor average session time with weak immediate feedback/core loop, D1 with first-time experience, D7 with longer goals/social content, and sales with offer design.

**Transferable experiment/application [H]:** Run an add/remove/improve experiment, select one target outcome, log important tutorial stages and watch real players. Keep the build and acquisition cohort fixed when comparing.

**Evidence limit / failure case:** The metric-to-cause mapping is a *heuristic*, not a valid proof: low D1 may be performance, broken save data, bad targeting or poor gameplay.

### 13. The #1 Reason Nobody Finds Your Roblox Game (How To Get Players)

**Video:** https://www.youtube.com/watch?v=dUmh6GAvJ-E  
**Original captions:** https://prepublish.ai/youtube-transcript/dUmh6GAvJ-E  
**Principle [C]:** A market can have demand but be crowded with nearly identical offerings.

**What the transcript teaches [C]:** He frames copycat waves as supply-demand and “blue ocean” positioning. Distinctive fantasy and original, truthful thumbnails can recruit a different audience even when the underlying loop is related.

**Transferable experiment/application [H]:** Map three clusters: exact clones, adjacent formats, underserved fantasies. Write a one-line differentiation statement and ask whether it changes the user’s actual experience.

**Evidence limit / failure case:** Do not disguise identical experiences with cosmetic metadata changes, and do not use someone else’s thumbnail or protected assets.

### 14. Roblox's 500 Highly Engaged Players Update Explained Like You're 5

**Video:** https://www.youtube.com/watch?v=Rkgbcv6omPg  
**Original captions:** https://prepublish.ai/youtube-transcript/Rkgbcv6omPg  
**Principle [C]:** Historical 500-engaged-player discovery discussion.

**What the transcript teaches [C]:** Time-bound video about initial Roblox eligibility/testing and acquisition constraints as understood in June 2026. Useful background for how quickly platform gates can change.

**Transferable experiment/application [H]:** Before a release, check the current official discovery/ad eligibility and experience requirements. Keep records of the policy date rather than treating creator videos as evergreen.

**Evidence limit / failure case:** Do not apply the historical 500-player requirement as a current blanket rule.

### 15. Only the top 1% of Roblox developers know this...

**Video:** https://www.youtube.com/watch?v=0pMW1T0rdUI  
**Original captions:** https://prepublish.ai/youtube-transcript/0pMW1T0rdUI  
**Principle [C]:** Game design is a specialized skill separate from implementation.

**What the transcript teaches [C]:** Meta-design argument: knowing how to script, model and ship is not identical to choosing the right game experience. Observing why a game is replayed is more important than simply recognizing its objects.

**Transferable experiment/application [H]:** Write a mechanic intention statement for each feature: expected emotion, choice changed, interaction frequency and measurement. Delete features lacking a defensible purpose.

**Evidence limit / failure case:** The title is promotional; “top 1%” is not an established empirical group here.

### 16. How to pump out high quality Roblox games FAST

**Video:** https://www.youtube.com/watch?v=7tYPvXYlif8  
**Original captions:** https://prepublish.ai/youtube-transcript/7tYPvXYlif8  
**Principle [C]:** Scope by a playable vertical slice, then iterate quickly.

**What the transcript teaches [C]:** Practical production discussion: speed comes from focusing on core systems, building a team/workflow around clear outcomes and removing unnecessary scope.

**Transferable experiment/application [H]:** Ship one repeatable, instrumented core-loop slice with beginning, decision, outcome, reward and follow-up motivation before adding dozens of optional layers.

**Evidence limit / failure case:** Rapid shipping can backfire without smoke testing, device support or quality standards.

### 17. Roblox Sponsored Ads Explained Like You're 5 Years Old

**Video:** https://www.youtube.com/watch?v=owMnhg3fn_M  
**Original captions:** https://prepublish.ai/youtube-transcript/owMnhg3fn_M  
**Principle [C]:** Ads are an acquisition and learning tool, not a repair for an unfun game.

**What the transcript teaches [C]:** Overview of how paid discovery can be tested using creatives and data. Different traffic sources have different intent and retention characteristics.

**Transferable experiment/application [H]:** Test small ad variants after first-loop bugs are resolved. Compare users by source and true quality (playthrough, retained sessions, repeat actions), not just cost per click.

**Evidence limit / failure case:** Advertising logistics change; refer to current Roblox ads docs. Organic RFY ranking signals exclude ad-acquired engagement under current FAQ.

### 18. I paid a top dev $300 to teach me how he finds Roblox game ideas...

**Video:** https://www.youtube.com/watch?v=8q6kdFVL_fY  
**Original captions:** https://prepublish.ai/youtube-transcript/8q6kdFVL_fY  
**Principle [C]:** Find Roblox-ready ideas in web games, Steam, mods and adjacent platforms.

**What the transcript teaches [C]:** He discusses a paid lesson in concept discovery: adapt underlying games/fantasies and mechanics from elsewhere while simplifying them for Roblox expectations and touch input.

**Transferable experiment/application [H]:** Choose a compelling verb from a proven non-Roblox game. Sketch a 30-second Roblox interpretation with one or two inputs. Validate via a small prototype and playtests.

**Evidence limit / failure case:** Do not treat inspiration as permission to copy proprietary maps, branding, art or exact designs.

### 19. The Roblox Algorithm Explained Like You're 5 Years Old

**Video:** https://www.youtube.com/watch?v=inWzxY26NXo  
**Original captions:** https://prepublish.ai/youtube-transcript/inWzxY26NXo  
**Principle [C]:** Historical model of discovery and early cohort performance.

**What the transcript teaches [C]:** Earlier algorithm overview covering recommendations, beta/initial user testing, session health and genre comparisons. Some details precede a later June update.

**Transferable experiment/application [H]:** Use as background for why initial cohorts and onboarding matter; rely on updated official Discovery documentation for present-day decisions.

**Evidence limit / failure case:** Algorithm details, precise thresholds and product nomenclature become outdated.

### 20. This AI-Made Roblox Game is PRINTING Money (Steal His Strategy)

**Video:** https://www.youtube.com/watch?v=RQe-MLgY_Zc  
**Original captions:** https://prepublish.ai/youtube-transcript/RQe-MLgY_Zc  
**Principle [C]:** Efficient production and familiar structures can enable faster experiments.

**What the transcript teaches [C]:** Case study about AI-assisted game production, manageable scope and choosing clear, already recognizable loops. The commercial result is creator-reported.

**Transferable experiment/application [H]:** Use AI/code tools to produce cheap prototypes and quick alternatives, then verify usability and fun with human testing. Make production quality support the mechanic, not substitute for it.

**Evidence limit / failure case:** AI-produced content does not independently prove commercial viability or good player experience.

### 21. How to find AND STEAL Roblox game ideas before they blow up!

**Video:** https://www.youtube.com/watch?v=BNdHkeKRUdE  
**Original captions:** https://prepublish.ai/youtube-transcript/BNdHkeKRUdE  
**Principle [C]:** Spot demand early and validate before saturated copying arrives.

**What the transcript teaches [C]:** Early-idea trend research: monitor emerging game fantasies, identify the underlying action, compare timing and competition, then propose a differentiated concept.

**Transferable experiment/application [H]:** Maintain a weekly idea ledger with source date, category, novelty axis, first-loop pitch, effort and evidence. Score ideas using the templates rather than gut feeling alone.

**Evidence limit / failure case:** Emerging CCU spikes might be temporary, purchased, boosted by events or explained by timing. Study repeated demand.

---

## What needs independent validation

- **CCU and revenue:** self-report, not an audited average developer outcome.
- **A “20% twist”:** lacks a metric and cannot predict success; classify *which* element changed and how players react.
- **Specific first-minute/D1 targets:** creator aspirations rather than Roblox platform-wide performance standards.
- **Cutscenes improving early session length:** may help understanding, or simply hold a connected player who cannot act; measure downstream behavior.
- **Paid speed / consumable products:** may sell but also reshape pacing, perceived fairness and economy; validate nonpayer health.
- **Algorithms:** rely on [current Roblox Discovery](https://create.roblox.com/docs/discovery) and [Discovery FAQ](https://create.roblox.com/docs/discovery-faq) first.
- **Competitor mechanics:** his discussion records games at a specific time. Perform an independent live audit before claiming any game still works that way.

## Open research item

**User-provided YouTube ID:** `_JyiKfNNqls`. Attempts to open the page and corresponding Prepublish transcript URL failed. Identity and transcript are **not confirmed**; do not silently replace it with a different Tizzy video.


---

> **Original chapter:** [02_Research/02_TIZZY_CROSS_VIDEO_SYNTHESIS.md](02_Research/02_TIZZY_CROSS_VIDEO_SYNTHESIS.md)

# Tizzy cross-video synthesis: recurring principles, tensions and independent conclusions

Read alongside the [21-video transcript atlas](01_TIZZY_21_TRANSCRIPT_ATLAS.md). These are **our synthesis** across creator-caption sources, not a direct quote or universally proven recipe.

## 1. The ten transferable takeaways

| # | Recurring claim | Concrete design action | How to falsify |
|---:|---|---|---|
| 1 | Start with an immediately understandable **fantasy** | Express it as a verb + outcome, then draw the first 10 seconds | Unfamiliar players predict the wrong gameplay from title/art |
| 2 | Existing demand reduces market uncertainty | Identify repeated interest across Roblox and another platform | The audience says the original appeal depended on features your adaptation removes |
| 3 | Derivative structure is not automatically bad | Decompose references into seven axes | 'Different' feature does not change decisions or emotion |
| 4 | **Simple controls, strategic/social depth** | Preserve one or two core inputs; deepen level geometry and situations | Most players use a single automatic/optimal tactic indefinitely |
| 5 | Teach through **cause and effect** | One visible action followed by immediate, comprehensible result | First-loop completion needs verbal coaching |
| 6 | Value is felt through clear **feedback** | Input → response → reward, with distinct but proportional presentation | Without reward VFX, action feels empty; with VFX alone, boring action remains boring |
| 7 | Interpreting **metrics needs hypotheses** | Qualitative + quantitative + competitor baseline → single change | Metric moves opposite to prediction, or cohort mix explains movement |
| 8 | Content updates should **serve a player need** | Patch bugs quickly; plan deliberate content changes | Players have more stuff but repeat-loop engagement falls |
| 9 | Monetization must preserve the economy/loop | Map existing purchasing needs and system interactions | Best-selling convenience erases the main activity |
| 10 | Quality is an execution discipline | Reliable tiny vertical slice, user testing, iterative improvement | Beautiful assets mask failed input or weak onboarding |

## 2. A precise meaning of the '20% twist'

Tizzy uses a rough percentage to encourage adapting proven systems. **Do not calculate a literal 20%.** Design systems are not equal-sized components. Changing a centerpiece mechanic may matter more than swapping ten cosmetic components.

**Weak variant:** Replace a collectible egg with a marble, but acquisition, timing, routes, danger and progression remain identical.

**Stronger variant:** Keep 'acquire and secure a reward' but replace linear traversal with puzzle-based route planning, or replace purely automatic claim with a visible timing/risk action. Then players experience meaningfully changed **agency**, **skill**, **information** or **social tension**.

**Good exercise:** Compare references across fantasy, action, RNG, environment, threat, progression and collection. Circle every difference, then score how much it changes a decision in the first two minutes. A different shape on a thumbnail may still be a great acquisition hook, but it is not automatically deeper gameplay.

## 3. Three useful tensions in his content

### Tension A: 'Ship quickly' vs 'deliver high-quality polish'

Both can be right at different stages. Use fast greyboxes to test the loop; enforce polish **at the interaction points players repeatedly touch** before meaningful traffic. Low-value decoration can wait. Broken controls, unclear reward transitions and early soft locks cannot.

### Tension B: 'Cutscenes can save onboarding' vs 'get straight to the fun'

An opening cinematic may explain stakes, while consuming time before agency. Compare **interactive demonstration**, **2–4s skippable context**, and **long cutscene** by first meaningful action, tutorial completion, bounce, second-loop start and subjective clarity. A longer connected session caused by forced viewing is not necessarily higher satisfaction.

### Tension C: 'Sell repeated dev products' vs 'don't wreck an active economy'

Repeated offers can monetize well, but a convenience item that automates the core verb can cannibalize play. Separate quality-of-life from bypass-the-game. A convenience product is safest when it removes *drudgery* while retaining *decisions* and *fair access*.

### Tension D: 'Copy existing demand' vs 'avoid template saturation'

Differentiate what is being copied: a **genre's shared grammar** (fine) versus another developer's exact game, branding, art, code or unique authored design (not justified). Simple does not mean identical. Platform documentation also discourages nonunique thumbnails and place content.

### Tension E: 'Short-term metrics' vs 'long-term value'

A 30-second video animation, constant rewards or AFK bonus can inflate limited metrics while reducing agency, trust and tomorrow's willingness to return. Inspect multiple horizons and actual meaningful actions, not one isolated dashboard tile.

## 4. Proposed unified workflow (not Tizzy's verbatim methodology)

**Research:** Find demand → map neighboring games → extract player fantasy and mechanic.  
**Design:** Choose signature verb → outline full loop → sketch two decisions → choose rewards/progression.  
**Prototype:** Make it playable on phone and computer → watch strangers → remove friction.  
**Instrument:** First action/complete loop/second voluntary attempt → cohort retention.  
**Iterate:** Define one hypothesis → one build change → compare similar cohorts → preserve guardrails.  
**Expand:** Add long-term/collection/social layer → maintain fair economy → launch content updates carefully.  
**Distribute:** Honest thumbnail/title → measure PTR, bounce, play days and co-play, not just gross visits.

## 5. Cross-source reconciliation

| Tizzy insight | External support | Where it needs qualification |
|---|---|---|
| Short obvious repeated interaction | Roblox [Core Loops](https://create.roblox.com/docs/production/game-design/core-loops) | Different genres have very different time horizons |
| Action-based first-time teaching | Roblox [Onboarding](https://create.roblox.com/docs/production/game-design/onboarding), [GMTK level teaching](https://www.youtube.com/watch?v=dBmIkEvEBtA) | Some accessibility needs benefit from optional explicit instructions |
| Fix the weakest funnel stage | Roblox [Funnel Events](https://create.roblox.com/docs/production/analytics/funnel-events) | Funnels describe *where*, not necessarily *why* |
| Current signals matter for discovery | Roblox [Discovery](https://create.roblox.com/docs/discovery) | Signals/weights and eligibility can change; May and June videos are dated |
| Social play and player stories matter | Roblox discovery's co-play signal and design-for-Roblox guidance | Never assume coercive PvP improves retention |
| More monetization options | Roblox [Monetization](https://create.roblox.com/docs/production/monetization) | Respect price transparency, minors, real scarcity, per-player restrictions |
| Balance sinks and sources | Roblox [Economy Balancing](https://create.roblox.com/docs/production/game-design/balance-virtual-economies) | Revenue up does not imply a healthier or more fun economy |

## 6. 'Game design sauce' translated into reusable heuristics

- **Clickable** does not mean dishonest: players should discover the advertised activity immediately.
- **Fun now, depth later:** first-loop clarity and longer-term choices are complementary but separately measurable.
- **Agency beats inflation:** bigger numbers are meaningful when they alter opportunity or choices in the intended genre.
- **Risk needs recovery:** difficult actions should feel legible, fair and worth retrying.
- **RNG is information design:** when players learn a reward changes tension as much as the table itself.
- **Social is a spectrum:** showing, gifting, comparing, helping, racing and stealing have different costs and benefits.
- **Retention is a symptom, not a fix:** identify the stage and mechanism of frustration or boredom.
- **Update strategically:** adding more content is not automatically improving the most repeated minute.
- **Make hypotheses specific:** 'more dopamine' is not a test; 'faster visible success improves second-attempt rate' is.

## 7. Methodological warning

This corpus is dominated by **one successful creator's reported experiences**. It is a valuable practitioner viewpoint, not a balanced field-wide experiment. Intentionally counterweight it with GMTK, GDC, official documentation, user observation, people who fail to retain, and contradictory case studies.


# PART — GAME SYSTEMS: FTUE, PROGRESSION, SOCIAL


---

> **Original chapter:** [03_Systems/01_FTUE_GAME_FEEL_LEVELS.md](03_Systems/01_FTUE_GAME_FEEL_LEVELS.md)

# First-time user experience (FTUE), game feel, readability and levels

**Read with:** [Roblox design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox), [Roblox onboarding](https://create.roblox.com/docs/production/game-design/onboarding), [GMTK: Super Mario 3D World's 4 Step Level Design](https://www.youtube.com/watch?v=dBmIkEvEBtA), [Razbuten's first-time gaming study](https://www.youtube.com/watch?v=ax7f3JZJHSw), [Level Design Book](https://book.leveldesignbook.com/).

## 1. First play is a product promise being tested

A player clicked something because a title, thumbnail, friend or description implied a fantasy. Their first two minutes should **confirm that promise through an action**. Polished menus, legal pages, intro cinematics or cosmetic selection may be necessary but should not dominate the early experience if they postpone what attracted the player.

The first player journey:

`game entered → loaded/control available → sees objective → attempts input → world responds → earns meaningful outcome → understands next goal → voluntarily repeats`.

Track **time between steps** and **percentage who reach each step**. A smooth-looking UI doesn't prove comprehension.

## 2. Teach by interaction: introduce → develop → twist → test

Adapt the four-step principle discussed in GMTK's Mario analysis:

1. **Introduce:** show the central mechanic in a safe, forgiving setting.
2. **Develop:** repeat the same skill with slightly more complexity.
3. **Twist:** combine it with a new condition that changes the judgment.
4. **Test:** offer a situation where the user can demonstrate understanding.

This is a portable level-teaching pattern, not a requirement for four literal rooms or a mandatory tutorial. In a management game, 'rooms' may be upgrade choices; in a race, turns; in a trading game, offers.

**Example:** A new grappling mechanic: first reachable ledge → longer gap with obvious target → moving anchor → short section using both grappling and jump. Never start with the moving anchor and three paragraphs of controls.

## 3. FTUE design checklist

| Question | Healthy sign | Problem sign |
|---|---|---|
| What do I do first? | Visible goal and one obvious interaction | Six competing highlighted buttons |
| Why does it matter? | Action produces visible consequence | Explanation without demonstration |
| Can I recover from mistakes? | Quick retry and clear loss | Hard reset and lost items |
| Do I see future aspiration? | Teaser of reachable next area/build | Entire map looks the same |
| Can I continue without reading? | Contextual label/arrow, spatial cues | Unskippable instructions |
| Can I skip instructions as an expert? | Non-destructive skip/replay | Tutorial must always be repeated |
| Does the first reward belong to me? | Visible handoff/inventory/display | Item silently becomes counter |
| Can I stop/rejoin? | Progress saved predictably | First reward or tutorial state is lost |

## 4. Game feel: readable, proportional response

A satisfying action often combines **anticipation**, **commitment**, **impact**, **after-effect**, **recovery**, and **persistent consequence**.

For a swing: mild anticipation → tool moves with useful timing → target reacts → particle/sound/camera cue → tool resets → material visibly breaks. For a purchase: click state → response → cash changes correctly → upgrade visibly manifests → follow-up affordance appears.

**Polish hierarchy:** (1) functional accuracy, (2) immediate visual feedback, (3) readable timing, (4) sound cues as supplement, (5) restrained particles/secondary motion. Effects should not mask a late or incorrect server response.

**Animation timing test:** Does the effect communicate actual successful interaction? A brilliant white flash for a rejected purchase feels confusing. A reveal effect before the reward exists server-side can feel dishonest. Separate client anticipation from server-confirmed outcome.

## 5. A 'dopamine' critique without vague adjectives

Instead of asking for 'more satisfying', diagnose:

- **Anticipation:** Is there an identifiable moment just before impact?
- **Contrast:** Does success look/sound distinct from background motion?
- **Legibility:** Can the player see the object, result and rarity without UI noise?
- **Rhythm:** Is the entire effect stretched too long? Is there dead air?
- **Control:** Can repeated animations be skipped/reduced after novelty wears off?
- **Ownership:** Does the object visibly move into the player's inventory/collection?
- **Consistency:** Does the same input have predictable response?

Test short vs long animation using both player preference and **second-loop starts**. Camera shakes and sound need accessibility controls.

## 6. Mobile, console and muted-play design

Roblox recommends designing for its mobile-heavy audience. Use context-aware input cues, large targets, minimal precise gestures, clear camera states and at least one usable path without sound. Controller focus should have deterministic navigation. Avoid putting primary actions inside tiny draggable UI. A game that works with a mouse may be broken when the player must move a thumbstick and tap a 12px label during pursuit.

**Functional device matrix:** starting tutorial, basic action, reward acquisition, item use/placement, opening all major panels, closing panels, cancellation, respawn/rejoin, purchase cancellation. Verify each with mouse/keyboard, touch, controller and poor network where supported.

**Silent gameplay test:** Mute all audio and ask a new player to discover (i) the core verb, (ii) when an interaction succeeded, (iii) how to progress. Restore sound only to add emotion and secondary signals.

## 7. Layouts create decisions

- **Landmark:** high-recognition object indicates goal or navigation.
- **Line of sight:** shows what a player might aspire to reach.
- **Chokepoint:** puts player into exposure or a meaningful collision.
- **Branch:** creates a choice only when paths differ in safety, speed, reward or knowledge.
- **Safe pocket:** produces tension and relief, and gives users a planning moment.
- **Verticality:** changes how users move/see and may enable creative juke opportunities.
- **Shortcut:** rewards expertise, but can destroy variety if dominant and riskless.
- **Social theater:** public area where achievements can be witnessed.

The [Level Design Book](https://book.leveldesignbook.com/) is a free, evolving reference for level design study. Use its ideas as hypotheses and analyze actual player path heatmaps or recordings when possible.

## 8. Failure should be informative

After any failure, answer:

**What happened?** Visible and brief reaction. **Why?** Specific readable signal. **Could I have avoided it?** Yes when mastery is intended. **What did I lose?** Proportional stake. **How quickly can I retry?** Fast enough to keep the motive alive.

Random mistakes, ragdoll bugs, unannounced skill thresholds and inconsistent inputs feel unfair because the user cannot improve through understanding. Never confuse 'hard' with 'unpredictable'.

## 9. Practical first-session evaluation

Recruit five unfamiliar players per significant iteration if feasible; don't instruct them beyond opening the game. Video-record with permission. Write down:

- first visual focus; first intended and unintended actions;
- time to playable control, first success, first full loop, first chosen repeat;
- where they asked for help; UI elements they never noticed;
- whether a failure appeared fair;
- whether they understood the next aspirational goal;
- whether the trailer/thumbnail promise was delivered.

Do not overinterpret sample sizes this small statistically; small tests are for finding obvious usability failures. Quantitative experiments need appropriately sized randomized cohorts.


---

> **Original chapter:** [03_Systems/02_PROGRESSION_ECONOMY_RNG.md](03_Systems/02_PROGRESSION_ECONOMY_RNG.md)

# Progression, game economy, rarity and collection architecture

**References:** [Roblox balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Roblox economy analytics](https://create.roblox.com/docs/production/analytics/economy-events), [Machinations](https://machinations.io/docs/framework-basics), [GDC: Mark Rosewater on game design](https://www.youtube.com/watch?v=QHHg99hwQGY), [open-source incremental-game analysis](https://github.com/jmyoon1/awesome-incremental-games-analysis).

## 1. A progression system must answer three questions

**What improves?** Ability, reach, speed, variety, autonomy, collection, status, narrative, mastery.  
**Why is that desirable?** It makes a previously hard or impossible action different, or expresses the player's identity.  
**What new problem follows?** A fresh route, unlock, choice, enemy, recipe, set or social challenge.

Purely numerical games can be satisfying when the visible number growth *is the fantasy*. But adding passive multipliers to every genre is not universally appropriate.

## 2. Currency economy as a directed graph

A simple economy has **sources/faucets**, **storage**, **sinks**, **converters**, **caps**, and **feedback**.

`Gameplay actions + passive systems + events + purchases → Currency balance → upgrades/consumables/cosmetics → changed gameplay`.

**Currency creation / minute** (rough illustrative model):

`Earn_rate = successful_loops_per_min × reward_per_success + passive_rate + event_rate`.

`Net_change = Earn_rate – expense_rate`.

But this aggregate hides meaningful distribution. Track **median player**, **highly engaged player**, **new player**, **nonpayer**, **payer** separately. Whales and AFK users can distort averages.

**Sink integrity:** A currency with many sources and no meaningful sinks inflates. A sink with no compelling use may be ignored. A sink necessary just to repair intentionally broken pacing can become exploitative monetization.

## 3. Upgrade affordability model

For upgrade `i`:

`Expected_next_upgrade_time = max(0, Price_i – Starting_currency) / Expected_net_earn_rate`.

If a loop can fail:

`Expected_loop_reward = P(success) × Success_reward + P(failure) × Recovery_reward – Expected_costs`.

Then:

`Expected_earn_rate = Expected_loop_reward / Expected_loop_duration`.

This is a *first approximation*. Timed stock, wait times, simultaneous passive income, random large jackpots and player skill require richer simulation/Monte Carlo. Calculate an **early novice** and **experienced player** scenario; tuning only the ideal route leads to excessive real grind.

### Example (made-up numbers, not benchmark)

Suppose a run takes 40 seconds. A success (75% chance) yields 100 coins; failure (25%) yields 10; cost = 5. Expected reward is `0.75×100 + 0.25×10 – 5 = 72.5`. Approximate earn/min is `108.75`. A 450-coin upgrade from zero takes roughly **4.14 minutes** of continuous such loops. With a 5-second return/placement overhead, duration is 45 seconds and time-to-upgrade rises to about 4.66 minutes. Real players may make pauses or mistakes; test observed cohorts.

## 4. The cost of automatic systems

**Good automation:** reduces repetitive cleanup *after* the fun action, unlocking more interesting decisions. **Risky automation:** replaces the signature action, so the optimal strategy becomes AFK. Before adding offline income or auto-collect, map which player actions it substitutes for. If the player can progress faster by not playing, either embrace the idle genre intentionally or rebalance around active agency.

**Guardrails:** active progress rate, session variety, inflation, server performance, fairness of social leaderboards, secondary account farming, save abuse, and how the tutorial feels to an unpaid new player.

## 5. RNG information is as important as RNG mathematics

Tizzy's pre-acquisition vs post-acquisition framing concerns **what a player sees**. The server may select an outcome at a different time. Separately model:

- **Generate:** random item enters world/table.
- **Commit:** server records result and ownership.
- **Reveal:** player learns item/rarity.
- **Protect/transport:** player can gain/lose it before it is secured.
- **Convert:** item becomes progression, display, currency or craft input.

Moving **reveal** can change anticipation and risk appetite while keeping probability tables constant. Moving **commit** affects implementation and fairness; keep random results secure and validated.

## 6. Designing readable drop tables

For mutually exclusive reward categories, `ΣP(category)=1` (100%). If a category contains equally likely item variants, `P(specific item)=P(category)/count_in_category`, provided selection inside that category is indeed uniform. If not, compute per-item weights explicitly.

**Expected value:** `EV = Σ P(item_i) × Value(item_i)`. EV helps model average output, but isn't enough by itself. Two drop tables can have identical EV and radically different frustration/variance. Track median reward, long streaks without improvement, early guarantees and real choice availability.

**Duplicate handling:** Are duplicates tradable, recyclable, mergeable, or just dead inventory? Without a sink or distinct use, a player's late-game rewards may feel worthless. Consider item family completion, future crafting, skill/collection relevance and non-coercive social exchange.

## 7. Probability and frustration

With an independent item drop chance `p` per attempt, probability of *not* getting it after `n` attempts is `(1-p)^n`. The probability of at least one after `n` is `1 - (1-p)^n`.

For a 1% item, after 100 independent attempts:

`P(at least one) = 1 – 0.99^100 ≈ 63.4%`.

So '1 in 100' is **not** a guarantee after 100. Showing that clearly can avoid misunderstanding. Guarantees/pity mechanics change the distribution and must be modeled separately. In paid contexts, check current policy requirements and disclose real final probabilities.

## 8. Rarity should serve the game fantasy

- **Aspiration:** player sees a cool achievable future, not just a mathematically microscopic prize.
- **Utility:** uncommon rewards alter choices, appearance, status or collection progress.
- **Identity:** collection items should be recognizable at a glance.
- **Transparency:** clear rarity, sources and odds where required.
- **Progress alternatives:** common rewards still advance toward something.
- **Trade-offs:** not every 'rare' item must be objectively stronger in all dimensions.

## 9. Progression curve shapes

- **Linear cost:** simple/learnable, may flatten after many levels.
- **Exponential cost:** preserves time-to-next-upgrade under multiplicative income, but can create walls.
- **Polynomial:** smoother medium-term scaling.
- **Step-gated:** price spikes at zones/chapters, communicates milestones but may block casual cohorts.
- **Softcap/logarithmic:** limits power creep without an abrupt wall, but needs honest UI.
- **Branching tree:** enables different builds, at cost of explanation/balancing.

Do not choose a multiplier such as `1.15^n` just because another game uses it. Derive prices from **expected upgrade time** and how upgrades change activity. Use a spreadsheet or simulator.

## 10. Collection and prestige systems

A good index communicates: which objects exist, what is owned, how to obtain missing entries, what constitutes a completed set, and why the player cares. Locked slots may create curiosity, but can also make goals seem hopeless. Socially displayed rare items are status objects; if every item has a dozen unreadable visual mutations, distinctions collapse. Consider display hierarchy.

Prestige/rebirth should unlock a new strategic or expressive layer rather than merely replaying the same economy at higher numbers. A reset should make the next cycle feel **different**, faster, or more autonomous in a way the player can anticipate.

## 11. Economy stress tests

1. Complete a 'normal' and a perfect-speed loop and compare earnings/minute.
2. Simulate 1h/10h/100h active play and equal offline time.
3. Run 1,000 synthetic players at different skill levels, not one average user.
4. Check first three upgrades, midgame plateau, late-game inflation and sinks.
5. Inspect whether owned items still have use or trade value after duplicates.
6. Model the effect of every paid multiplier on the free economy and PvP fairness.
7. Estimate how much currency a player can generate by exploit/farm behavior; harden server authority.
8. Run an event-scarcity scenario, an unlucky RNG scenario and a fast-progress scenario.
9. Verify purchase cancellation/refund/error doesn't grant phantom goods.
10. Re-measure after balance updates; changing reward yields ripples through all earlier costs.


---

> **Original chapter:** [03_Systems/03_SOCIAL_RETENTION_LIVEOPS.md](03_Systems/03_SOCIAL_RETENTION_LIVEOPS.md)

# Replayability, social dynamics, D1–D30 and LiveOps

**References:** [Tizzy LiveOps captions](https://prepublish.ai/youtube-transcript/TVdqb9O0RMw), [Tizzy replayability/level design](https://prepublish.ai/youtube-transcript/nggNvUILQ1I), [Roblox retention](https://create.roblox.com/docs/production/analytics/retention), [Roblox content updates](https://create.roblox.com/docs/production/game-design/content-updates), [GameAnalytics on retention cohorts](https://www.gameanalytics.com/blog/how-to-think-about-retention-in-games).

## 1. Three different retention problems

**First-session interest:** Did I understand the premise and enjoy one loop? A weak opening can hide an excellent late game.  
**Second/third session motivation:** Do I have an unfinished, appealing goal, mastery target, friend/social reason or curiosity?  
**Long-term sustainability:** Does the game evolve with players' abilities and social systems without invalidating their progress?

D1, D7 and D30 retention measure returning cohorts at fixed offsets, but calendar-day conventions and segmentation depend on the analytics product. Do not treat all low D7 cases as insufficient daily rewards.

## 2. Reasons people voluntarily return

| Return motive | Healthy design form | Unhealthy version |
|---|---|---|
| **Unfinished goal** | Reach next accessible zone, craft build | Arbitrary 30-hour time wall |
| **Mastery** | Improve personal best, new obstacle layout | Difficulty spikes without agency |
| **Collection** | Finish a named set, discover new use | Inflated list of filler drops |
| **Social connection** | Friend project, club, shared base | Pressure to invite to access basic fun |
| **Expression** | Build/style/showcase unique result | Forced purchase to be noticed |
| **Novelty** | Fresh map/challenge/season with choice | Daily checklist disconnected from core loop |
| **Narrative curiosity** | Discover next chapter/character | Story gated by deceptive purchase |
| **Competition** | Fair ranked race or leaderboard | Dominance permanently bought with cash |
| **Comfort/routine** | Low-friction familiar play | Anxiety from fake expiring timers |

## 3. Social mechanics as a ladder

**Level 0:** Other players are visible.  
**Level 1:** Players can display, compare and react (nonverbal signals).  
**Level 2:** Players can help or gift (low-cost collaboration).  
**Level 3:** Cooperative tasks reward coordination, but solo still works where intended.  
**Level 4:** Friendly competitive tasks use equal/sensible conditions.  
**Level 5:** Conflict, theft and sabotage create higher stakes but need fairness boundaries.

Do not leap from **visibility** to **forced theft** without proving the audience actually values involuntary conflict. Some genres thrive on making friends comfortable; others thrive on adversarial drama.

## 4. Social stories are content the studio did not script

Players retell narrow escapes, accidental saves, rivalries, surprising trades, collaborative builds and comedic failures. To enable such stories, create clear rules with enough situational variance that the outcome is not wholly scripted. The system should also support consent, moderation, accessibility and grief prevention.

**Design question:** If two friends play for 15 minutes, what can happen that would *not* happen in a solo session? If the only difference is a +10% friend cash bonus, co-play may feel transactional rather than fun.

## 5. Variety without feature bloat

Use *combinatorial novelty*: a small set of mechanics interacting in new ways. E.g., an arena with three hazard patterns × two routes × a temporary reward modifier yields changing decisions without 10 new UIs. But if modifiers are invisible or random with no reaction time, this becomes noise.

Variety axes: **opponents**, **routes**, **hazards**, **rewards**, **time pressure**, **role selection**, **friend behavior**, **weather affecting action**, **missions**, **crafting recipes**, **map seeds**.

Avoid feature count as a proxy for gameplay depth. Ask whether the added element meaningfully affects the next five completed loops.

## 6. LiveOps model: patches vs updates

### Patches

Urgent correctness, stability, exploitation, control mismatch, broken progression, performance regression, economy emergency. Roll out based on severity and risk, not a weekly announcement cadence. Test save and purchase safety.

### Content updates

New maps, branches, collection families, missions, events, collaborations, cosmetic goals, mastery challenges. Each should have a **player-centered reason** and primary outcome: more repeat runs, deeper cooperative play, improved D7 return, restored fairness, or meaningful new activity.

### Experimental changes

Single-variable/controlled changes to onboarding, pricing, reward pacing, tutorial framing. Capture causal assumptions separately from patches and content drops whenever possible.

## 7. Update selection rubric

Score candidates on:

1. **Observed demand:** does user behavior or feedback support this?
2. **Core-loop relevance:** does it strengthen what people do most?
3. **Long-term variety:** does it create different situations, not only count inflation?
4. **Maintenance cost:** is it reusable or a new permanent liability?
5. **Player fairness:** does it preserve effort, trust and solo/new-user viability?
6. **Measurement clarity:** can we know whether it helped?

Create a visible **bug/patch** column separate from **content** and **experiment**. Tizzy emphasizes combining three data sources: qualitative, quantitative and competitor observation, then making intentional updates.

## 8. Suggested recurring research cadence (optional)

**Daily after release:** check crashes, data-loss, purchase failures, current-player feedback, top funnel blockers.  
**Weekly:** inspect device/traffic cohorts, first-loop and repeat attempts, new progress plateaus, social participation, suspicious currency flows.  
**Per meaningful update:** define desired metric and guardrail, note versions, inspect 1-day and 7-day cohorts, read player comments.  
**Monthly:** review whether progression goals have become exhausted, sources/sinks remain stable, and social systems generate positive stories.

This is an *operating template*, not an automatic watch or a fixed guarantee of growth.

## 9. 'Return tomorrow' test

Ask a satisfied player after a session: **What would you like to do next time?** If they can name a reachable goal, new challenge or person they want to play with, there is a genuine return motive. If their answer is only 'collect daily login reward,' the game may be missing an intrinsic next-step appeal.

## 10. The hidden cost of daily systems

Daily streaks, rotating events and limited stock can create return opportunities. They can also manipulate anxiety, punish vacations, confuse younger players and distort design priorities. Prefer predictable, honest cadence, reasonable make-up options, meaningful content and the ability to enjoy the core experience without daily attendance.


# PART — MONETIZATION, METRICS, DISCOVERY


---

> **Original chapter:** [04_Growth/01_MONETIZATION_AND_PLAYER_TRUST.md](04_Growth/01_MONETIZATION_AND_PLAYER_TRUST.md)

# Monetization design: products that support fun instead of selling relief from frustration

**Read first:** [Roblox monetization](https://create.roblox.com/docs/production/monetization), [paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items), [virtual economy balancing](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Tizzy monetization captions](https://prepublish.ai/youtube-transcript/zoz3PSMqets).

## 1. Monetization is downstream of a compelling loop

If the free player never discovers a fun action, no starter pack fixes the underlying product. A successful product should answer a real, understandable player desire and preserve what made the game interesting to begin with.

Before adding any paid item, write:

**Player desire → product effect → what main gameplay remains → potential nonpayer harm → economy impact → disclosure/policy needs → measurable outcome.**

## 2. Product categories and their trade-offs

| Product class | Potential player value | Design hazard |
|---|---|---|
| Cosmetics/trails | Status, identity, celebration | Invisible or unreadable in world |
| Emotes/poses | Social play | Spam/harassment, poor console access |
| Conveniences | Skip repetitive chores | Removes enjoyable decision loop |
| Permanent multipliers | Faster progression | Crushes pacing and fairness; needs economy rebalancing |
| Limited consumable boosts | Optional temporary goal assistance | May create pressure/arms race |
| Character/base slots | Creativity and flexible loadout | Artificially limit core expression |
| Starter bundle | Simple early offer of value | Interrupts or confuses first-time users |
| Event cosmetics | Aspirational social marker | Fake scarcity, too-frequent FOMO |
| Direct item purchases | Clear ownership | Paid best-in-slot destroys competition |
| Random paid rewards | Surprise and collection | Legal/platform restrictions; harm from opaque probabilities |
| Private/party features | Shared play | Makes core social experience paywalled |

Roblox supports multiple product types. Verify current purchase flow, eligibility, subscription and randomized-item restrictions in official docs before implementation.

## 3. Essential fairness questions

- Can a nonpayer have a satisfying first 30 minutes and see a credible route to goals?
- Does a payer win because they purchased the *answer* to a skill game?
- Did we deliberately make a chore worse to sell its removal?
- Is the real price visible before action, not hidden in a high-pressure pop-up?
- If timed, is availability **genuinely** limited and represented accurately?
- Does one purchase multiply cash in a way that erases zone/upgrade balance?
- Do products interact multiplicatively in unexpectedly extreme ways?
- Can young players understand the offer, outcome and consequences?

## 4. Monetization that conflicts with the loop

**Case A: Active retrieval game.** A paid auto-collector takes over item acquisition. The principal activity may disappear. Better alternatives could remove base chores or change cosmetics while leaving the core decision intact.

**Case B: Skill racing.** Paid raw speed becomes the only winning factor. Better to offer visual identity, creative customization, practice utilities or separated fair modes.

**Case C: Cooperative survival.** Paying to bypass hazards invalidates teamwork. More appropriate optional cosmetic ship/base personalization may preserve co-op stakes.

**Case D: Idle management.** An automation product may *support* the core fantasy because optimization and automation are the game's main action. Different genres legitimately differ.

## 5. Revenue metrics are not the sole criterion

Measure **payer conversion**, **revenue per paying user**, **per-user product usage**, **repeat buyers**, but alongside **retention**, **negative feedback**, **session active action**, **economy inflation**, **refund/cancellation errors**, **social inequity** and **nonpayer progress**.

A product can sell well *because* it fixes artificially painful gameplay. That is not automatically a good or durable design decision. Improve underlying pacing before monetizing inconvenience.

## 6. Paid RNG: concrete Roblox obligations

Current Creator Hub documentation says random items purchasable directly or indirectly via Robux require actual numerical outcome-odds disclosure (with details for large lists), and per-user restrictions must be enforced using policy information. This can apply to in-game currency bought with Robux, probability modifiers and luck boosts; follow the detailed official examples. Restrictions vary by player/region.

If an item is random **only** as a reward for gameplay that doesn't use purchasable currency, Roblox distinguishes that from paid random items in its documentation; still consider voluntary transparency and fairness.

**Do not paraphrase vague 'rare chance' as compliance.** The policy requires actual numbers. Check the official policy again at implementation and release time.

## 7. Placement of purchase prompts

Good placement follows *understood utility*: user has experienced a normal workflow and can recognize what a product changes. Bad placement occurs at spawn, as a penalty for a first failure, or during high-pressure gameplay. The platform's monetization guidance warns against inaccurate countdowns and overly pushy wording toward minors.

Use clear dismissal, no repeated nagging on every action, no accidental purchase interactions and no pretend limited stock.

## 8. Price testing responsibly

Create a product experiment with: eligible audience, cost, value, display placement, exposure count, payer conversion, downstream session behavior, refund/negative sentiment and economy guardrails. Test one meaningful variable at a time when possible. Do not make claims about 'best prices' from a tiny sample or a different game's audience.

## 9. Go/no-go rubric

Approve a paid feature only when the base game still functions, its promised value is transparent, system interactions have been simulated or playtested, current Roblox policy is met, player understanding is observed and nonpayer progression remains intentionally playable.


---

> **Original chapter:** [04_Growth/02_ANALYTICS_AND_EXPERIMENTS.md](04_Growth/02_ANALYTICS_AND_EXPERIMENTS.md)

# Game analytics and experiment design: from dashboard to better decisions

**References:** [Roblox Discovery](https://create.roblox.com/docs/discovery), [Funnel Events](https://create.roblox.com/docs/production/analytics/funnel-events), [Engagement](https://create.roblox.com/docs/production/analytics/engagement), [Retention](https://create.roblox.com/docs/production/analytics/retention), [Economy Events](https://create.roblox.com/docs/production/analytics/economy-events), [GameAnalytics cohorts](https://www.gameanalytics.com/blog/how-to-think-about-retention-in-games), [Tizzy metrics captions](https://prepublish.ai/youtube-transcript/HFcegpPPvpI).

## 1. Start with a question, not a giant event taxonomy

Questions → important milestones → event definition → consistent measurement → cohort comparison → decision. A hundred unreviewed events can create noise and maintenance burdens. Track the first complete loop, high-value repeats, progress milestones, purchase safety and social return actions.

## 2. Generic event funnel (rename for each game)

| Step | General event | What drop-offs may indicate |
|---:|---|---|
| 1 | `session_playable` | Load/character/UI problems |
| 2 | `first_core_action_started` | Initial objective inaccessible/unclear |
| 3 | `first_action_outcome` | Input/skill difficulty, feedback |
| 4 | `first_reward_secured` | Reward transition, perceived ownership |
| 5 | `first_upgrade_or_goal` | Progression explanation/economy |
| 6 | `first_full_loop_completed` | Main game cycle too complex/long |
| 7 | `second_loop_started` | Success didn't motivate repetition |
| 8 | `second_loop_completed` | Depth/replayability or rising friction |

Not every genre needs rewards/upgrades. Social sandbox versions might log `first_creation_shared`, `first_interaction_with_other_player`, `second_creation_started`. Use semantics native to the fantasy.

## 3. Metrics and their different meanings

- **PTR / playthrough rate:** did an impression on Home turn into game entry? Packaging and target audience influence it, not just gameplay.
- **First-play bounce:** short first sessions, including current `<60 sec` and `61–180 sec` segments in Roblox Discovery docs. Load/controls/promise mismatch are candidates.
- **Time to first core action:** leading indicator of FTUE clarity; requires instrumentation.
- **First-loop completion:** success of the actual advertised loop, not tutorial box dismissal.
- **Repeat-action rate:** fraction who voluntarily start another action, not just remain connected.
- **Play days per user:** how often cohorts return; not interchangeable with length of one session.
- **Co-play:** intentional return with friends when platform supports it; relevant for social systems.
- **D1/D7/D30 retention:** day-offset return, with cohort definitions per dashboard.
- **Median active session vs total session:** helps distinguish idle/AFC/forced video time from interactive value.
- **Conversion/revenue:** economic outcomes; important but not proof of enjoyment.

## 4. The difference between an observation and a cause

**Observation:** 62% of new users stop before collecting a first object.  
**Hypothesis:** the object affordance is unclear on mobile.  
**Evidence:** replay shows mobile users tapping unresponsive area; desktop users succeed.  
**Experiment:** enlarge hit region and add a context cue for mobile only.  
**Primary measure:** `first_object_collected / session_playable`, within comparable mobile cohorts.  
**Guardrails:** unintended pickups, frame time, day-one return, task quality.  
**Decision:** keep only if improvement holds and negative effects remain acceptable.

Never say a metric 'proves' a design theory without ruling out acquisition changes, platform distribution, event timing, overlapping releases and implementation defects.

## 5. Segmentation before interpretation

Always consider **device**, **country/language** where legitimate, **source of traffic**, **new vs returning**, **experience version**, **progression level**, **solo vs friends**, and **network/performance cohort**. Treat users' privacy appropriately; avoid collecting sensitive personal information or over-segmenting tiny groups.

**Selection-bias trap:** Players who reach level 50 will usually have better retention because reaching level 50 requires engagement. Don't assume level 50's existence *caused* retention. Randomized exposure or careful causal analysis is required.

## 6. A/B experiment template

```
Experiment ID / date:
Observed problem:
Qualitative evidence:
Quantitative baseline (cohort and sample size):
Hypothesis and mechanism:
Treatment vs control (exact difference):
Exposure/assignment design:
Primary metric:
Secondary metric:
Guardrail metrics:
Start/end, exclusions, seasonality:
Result with uncertainty and segments:
Decision: keep / roll back / iterate / not enough evidence
Learning and next experiment:
```

**Sample-size caution:** with 10 participants, a 20-point swing may be noisy. Don't overstate certainty. When a formal significance/power analysis isn't feasible, say it's a directional pilot and ask for more data.

## 7. Diagnosing a poor metric (hypothesis tree)

| Symptom | Test FIRST | Alternative explanations |
|---|---|---|
| Low PTR | Title/thumbnail promise and audience targeting | Game appeared to uninterested cohorts |
| High <60s bounce | Loading, first action, control, expectations | Device crash, slow network, wrong content rating |
| Good first loop, low repeats | Next goal legibility, action fatigue | External interruptions, finite-game intent |
| Good first-session, low D7 | Long-term goals, content exhaustion, co-play | Weak notification/return path; genre naturally finite |
| Low payer conversion | No relevant offers, poor placement clarity | Audience low spend preference; access limits |
| Monetization up, playtime down | Pay-to-skip/core loop cannibalization | Event-driven cohort changes |
| Huge session time, poor D1 | AFK/idling, mandatory wait, misleading acquisition | A highly niche audience with long one-off sessions |
| High failure at one funnel stage | UI/geometry/skill/checkpoint | Event logging bug |

## 8. Clean instrumentation rules

- Events should fire after **server-validated state changes** where appropriate.
- Use monotonically ordered timestamps and idempotent first-time milestones.
- A first action, completed action and claimed reward are *different events*.
- Log expected/actual RNG outcome distributions in safe aggregate form.
- Don't count blocked/soft-locked users as successful tutorial completions.
- Verify analytics on actual published test experiences as Roblox requires for certain event types.
- Keep a data dictionary with a precise definition, version, owner, date and expected frequency for every metric.
- Back up player progress; tests must not corrupt real save data.

## 9. Metric interpretation examples

**Example A:** PTR up after spectacular ad creative, 0–60s bounce worse. It may be a promise mismatch; inspect first-play recording and acquired audience.

**Example B:** 5-minute session survival rises after an unskippable 20-second animation, but first reward and second run rates drop. Cosmetic 'engagement' masked friction.

**Example C:** Daily rewards improve daily logins but active repeated actions per returning user fall. Returns may be transactional rather than fun.

**Example D:** Social gifting raises friend co-play but increases spam. Keep the core positive effect while tightening consent/cooldowns.

## 10. The decision cycle

**Observe → triangulate → hypothesize → change minimally → measure comparable cohorts → evaluate guardrails → write down learning.** A designer should be willing to roll back a beautiful feature if it consistently worsens the player experience.


---

> **Original chapter:** [04_Growth/03_MARKETING_AND_DISCOVERY.md](04_Growth/03_MARKETING_AND_DISCOVERY.md)

# Marketing, thumbnails, discovery and launch decisions

**References:** [Roblox Discovery](https://create.roblox.com/docs/discovery), [Roblox Discovery FAQ](https://create.roblox.com/docs/discovery-faq), [Tizzy on demand/saturation](https://prepublish.ai/youtube-transcript/dUmh6GAvJ-E), [Tizzy 2026 algorithm update](https://prepublish.ai/youtube-transcript/pu2o80prNV8), [thumbnail tutorial](https://prepublish.ai/youtube-transcript/az7em1IoBhA).

## 1. Discovery is a sequence of separate promises

`Exposure → attention → click/play → successful first session → repeated play → return → share/co-play.` Each stage has distinct causes. More impressions do not fix a bad tutorial. Better onboarding does not compensate for an unreadable thumbnail if nobody clicks.

Roblox's current docs describe the recommended-for-you pipeline in retrieval and ranking stages. Key recommendation signals include **play-through rate, first-play bounce, play days and playtime**, with **co-play, qualified sessions and spend** also contributing. These reflect the audience who organically joins from recommendations; the FAQ says sponsored ad traffic is not counted for those organic RFY signals. Recheck before major campaigns because definitions change.

## 2. An effective thumbnail asks one question

What activity/feeling will the user imagine? Ideally one dominant subject/verb/consequence is legible at tiny display size. A polished render is not itself a reason to play. Prefer showing the promised gameplay verb over generic characters posed around giant currency numbers.

**Three-thumbnail test:** Recruit people unfamiliar with the idea, flash each image briefly, ask "What would you be doing in this game?" Then show 20 seconds of actual gameplay. The best image isn't necessarily the most beautiful; it's the one that reaches the *intended audience* and sets realistic expectations.

## 3. Promise alignment

| Thumbnail implies... | First play must offer... |
|---|---|
| Crazy chase | A readable chase soon after entry |
| Building skyscrapers | An actual building tool and early satisfying result |
| Rare collection | A visible collection acquisition mechanism |
| Physical destruction | Immediate, tactile destructible environment |
| Social betrayal | Real player-dependent uncertainty and fairness |
| Trading/negotiation | Understandable offer/counteroffer interaction |

Repeatedly advertising content only reachable after hours creates avoidable early bounce and mistrust.

## 4. Standing out in a crowded niche

Avoid near-identical titles, copied thumbnails, directly reused templates and superficial swaps masquerading as a different experience. Study the underlying demand and serve it with a new differentiating decision, social dynamic or fantasy. The visual promise should reflect *real* differences; metadata alone is not a competitive moat.

## 5. Campaign feedback loop

Hypothesis → creative variant → tagged traffic → CTR/PTR → bounce → complete-loop rate → day-return metrics. Never optimize solely for cheap visits. Ads can help acquire the sample needed for learning, but paid users may have different expectations from Home recommendation users.

**Example:** Video creative A shows a race; B shows a trading shop. A gets more initial clicks but B leads to a higher proportion completing the actual trader loop. If the experience is a shop, B may be the strategically better acquisition channel even if its raw CTR is smaller.

## 6. Safe launch decision checklist

- Repeat-loop gameplay works without developer coaching.
- Device input and camera states behave on phone/PC/controller.
- Saving, data grants and paid products survive server transitions and errors.
- Thumbnail doesn't promise a nonexistent central action.
- Funnel milestones and failure causes are instrumented and validated.
- Official age/content/policy requirements are met.
- First-session retention is reviewed by traffic/device, not just blended.
- A short post-launch patch plan exists, with no advertising required to mask known bugs.

## 7. Always distrust algorithm hacks

Thresholds from historical videos and creator rumor quickly age. Optimizing a single metric through forced AFK time or misleading creatives may harm user experience and longer-term results. Good product-market fit is not a numeric exploit; it is a genuine audience that recognizes a promise and enjoys its fulfillment.


# PART — REUSABLE DESIGN TEMPLATES


---

> **Original chapter:** [05_Templates/01_COPY_PASTE_DESIGN_TEMPLATES.md](05_Templates/01_COPY_PASTE_DESIGN_TEMPLATES.md)

# Copy-paste game design templates — use in ANY Roblox project

All templates below are intentionally **genre-neutral**. Replace square bracket fields. Do not assume every title needs collection, cash, rebirth, PvP or a persistent base.

## Template 1 — one-page game concept (before coding)

```markdown
# Game idea: [working title]
**One-sentence fantasy:** As a player, I [verb] [object] to [emotionally distinctive consequence].
**Target audience and platform:** [who wants this, desktop/mobile/console needs]
**Three real reference experiences:** [titles + links + what to learn]
**Core difference:** [changes decisions, not just names/skins]
**Micro-loop:** see [state] → choose [action] → get [feedback].
**Core loop:** [A] → [B] → [C] → [change] → repeat.
**First 20 seconds:** [exact sequence under user control]
**First meaningful reward:** [what/why it matters]
**Next 15-minute goal:** [what evolves]
**Return motive:** [what player wants tomorrow and why]
**Social mode:** [solo, visible, help, race, PvP, co-op]
**Progression axis:** [ability/reach/mastery/expression/collection]
**Major design risk:** [one sentence]
**Smallest prototype:** [assets and mechanics absolutely required]
**How to decide if fun:** [observation, event, cohort or playtest question]
**Explicitly out of scope:** [three tempting features]
```

## Template 2 — seven-axis competitor dossier

| Axis | Competitor A | Competitor B | Proposed game |
|---|---|---|---|
| Fantasy/primary verb | [ ] | [ ] | [ ] |
| Signature interaction | [ ] | [ ] | [ ] |
| Core loop | [ ] | [ ] | [ ] |
| Visible RNG timing | [ ] | [ ] | [ ] |
| Level topology and paths | [ ] | [ ] | [ ] |
| Tension type/rhythm | [ ] | [ ] | [ ] |
| Upgrade/collection goal | [ ] | [ ] | [ ] |
| Social system | [ ] | [ ] | [ ] |
| Difference that changes a decision | [ ] | [ ] | [ ] |

**Evidence:** video source, in-game observation, date, notes about what wasn't verified.

## Template 3 — first 60 seconds as player journey

```text
Time / current visible state / available input / action / response / next prompt:
0-5s:   [ ]
5-10s:  [ ]
10-20s: [ ]
20-35s: [ ]
35-60s: [ ]
Mandatory waiting before first core action: [ ] seconds
Is gameplay promised by thumbnail active yet? [yes/no]
What could confuse an uncoached mobile player? [ ]
What happens if input fails/is missed? [ ]
When is the next voluntary repeat possible? [ ]
```

*These time ranges are drafting aids, not universal timing standards.*

## Template 4 — loop impact scorecard

```text
Mechanic being evaluated:
Core fantasy it serves:
Times used per average session (estimated/observed):
What choice does it introduce/change?
What new information becomes visible?
What skill can players improve?
What emotion does it create?
What happens on failure? Is it fair and fast to retry?
What new goal follows a success?
How does it affect mobile, console, sound-off usability?
Does automation or monetization remove this mechanic?
What would happen if we removed it?
Measurement: [one primary metric and one guardrail]
Decision: KEEP / REWORK / CUT / NEED TEST
```

## Template 5 — five-unfamiliar-player test sheet

| Tester code | Platform | Time to action | First result | Full loop? | Started second? | Stuck where? | What did they think next? |
|---|---|---:|---:|---|---|---|---|
| P1 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| P2 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| P3 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| P4 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| P5 | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

Ask after play (not during): "What was the game about?", "When did you first have fun?", "What confused you?", "What would you do next time?", "What part felt unfair?" Note permission before recording. Five users identify obvious UX failures; they cannot establish population retention differences.

## Template 6 — economy source/sink worksheet

| Source or sink | Currency | Trigger/condition | Expected value | Frequency | Paid effect? | Inflation/abuse risk |
|---|---|---|---:|---:|---|---|
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

Then list **price levels**, **expected income by novice/median/expert**, **time to next important unlock**, **max passive earning**, **unlucky scenario**, **item duplicate sink**, **paid multiplier interaction**, and **what activity changes** after upgrade. Use [official economy docs](https://create.roblox.com/docs/production/game-design/balance-virtual-economies) for expected value and resource balancing.

## Template 7 — RNG/reveal design

```text
What outcome types exist and why players value each:
Who/what determines probabilities:
How outcome is committed server-side:
When does player learn tier/identity:
What action can player take based on this information:
Do duplicates have a meaningful use:
Is luck/pity mathematically specified:
Are any random outcomes purchasable directly or indirectly via Robux:
If yes: policy eligibility, actual numerical odds, and player-specific restrictions checked on [date]:
```

## Template 8 — instrumented first loop

```text
Game version:
Target platform/cohort:
Session playable event:
First meaningful action event:
First important outcome event:
First progress/ownership event:
First complete loop event:
Second loop initiated event:
What counts as a valid completion:
What happens if the player disconnects midway:
Failure causes tracked:
Average and median event-to-event times:
Primary retention/return metric:
Data quality check:
```

## Template 9 — game feature hypothesis

```text
Problem statement (actual observed behavior):
Three plausible causes:
Chosen cause to test:
Change proposed (one main variable):
Target players:
Expected behavioral mechanism:
Primary measure / baseline:
Guardrail measure:
Minimum test scope:
Implementation and test time:
What result would make us CUT this feature:
Actual result + caveats:
Decision/owner/date:
```

## Template 10 — ethical product review

```text
Offer name and actual price:
Player need it addresses:
Do users experience the need before offer appears:
Is free core play still good:
Does this remove the game's main action:
Does this create mandatory pay-to-compete advantage:
Does it depend on fake scarcity / pressure:
Is the outcome definite or random:
Are odds, eligibility and purchase restrictions correct:
Currency multiplier / economy side effects:
Cancellation, duplicate purchase and error behavior:
Measurements: payer, nonpayer, active play, retention, economy:
Verdict: APPROVE / REWORK / REJECT:
```

## Template 11 — weekly LiveOps planning

```text
Week ending:
Biggest urgent patch risks:
Biggest repeat-loop friction:
Top 3 observed player requests:
Primary dashboard concern:
Competing explanation from cohort mix:
What comparable games are doing (date/source):
Patch release items:
One metric-driven experiment:
One meaningfully new content/goal item:
Rollout/backout plan:
Next review date:
```

## Template 12 — postmortem

```text
What was the original design promise:
What we shipped / date:
What players actually did:
What worked unexpectedly:
Where the first-loop funnel lost players:
Which design assumptions were wrong:
Which changes had measured improvement:
Which metrics were not instrumented properly:
Any negative consequences for nonpayers/new users:
What we'd reuse in a completely different game:
What we'd explicitly never repeat:
Next falsifiable hypothesis:
```


---

> **Original chapter:** [05_Templates/02_DESIGN_REVIEW_AND_HANDOFF.md](05_Templates/02_DESIGN_REVIEW_AND_HANDOFF.md)

# Reusable design review: assistant ↔ developer/Codex handoff

Use this file when dividing roles between **game designer/researcher** and **programmer/artist** on any game. This is not the implementation backlog of a particular project.

## 1. What the designer provides

- A 1-sentence fantasy and a **player-controlled** first 20-second sequence.
- A complete core loop with inputs, world state, reward, consequences and next goal.
- The **experience goal** of each interaction (e.g., 'risky but fair', 'short anticipation and strong result').
- A list of meaningful decisions and where players can master the mechanic.
- Progression/economy rules with exact formulas and reset criteria where known.
- Failure, recovery, fairness and soft-lock behavior.
- Target device, sound-off and solo/co-play expectations.
- Metrics/events and test criteria by milestone.
- Source evidence for borrowed design principles, with claims distinguished from hypotheses.
- Explicit out-of-scope items to prevent feature creep.

## 2. What the developer implements and verifies

- Input, camera, animation and state transitions reliably in every supported mode.
- Server-authoritative rewards, persistence, currency changes, validation and purchases.
- Cross-device UX with smoke tests and accessibility safeguards.
- Instrumentation of important funnel, failure and economy events.
- Reusable systems rather than duplicated ad hoc templates.
- Performance/latency thresholds based on target devices.
- Versioned release, rollback and defect tracking.

## 3. Avoid untestable 'polish' requests

Bad: "Make the reveal more dopamine."  
Better: "Player chooses to reveal, result is server-confirmed, anticipation lasts no more than [testable target], object remains fully visible, outcome label becomes readable after landing, input is available again, animation is skippable, and 3/5 novice users understand they received the item."

Bad: "Make the chase intense."  
Better: "In 10 trials, players recognize chase start visually without audio; loss has a clear visible reason; after a loss they can retry; the pursuer cannot remain in an invalid physics state; two viable routes create different choices."

Bad: "Make shop easier."  
Better: "New touch and controller testers can find, open, understand the cost, cancel and reopen the shop without help; currency and product outcome remain correct after a failed purchase."

## 4. Feature acceptance card

```text
System:
Why it should exist (fantasy + player choice):
Entry condition:
Core player input:
Server validation/state transitions:
Success feedback:
Failure feedback/retry:
Expected new behavior:
Dependencies / economic interactions:
Desktop test:
Mobile test:
Controller test:
Audio-off test:
Rejoin / save test:
Instrumentation:
Acceptance threshold (playtest observation, not just visual opinion):
Relevant sources:
Known assumptions:
Out of scope:
```

## 5. Prioritizing design work vs implementation work

**Designer's immediate job:** identify the single user-behavior uncertainty with the largest downside. For example, whether 70% of beginners can perform the advertised action, whether a core loop remains fun after 10 repeats, whether a progression upgrade actually changes choice.

**Developer's immediate job:** build the smallest system allowing that uncertainty to be tested without confounding bugs. Avoid assigning developers dozens of cosmetics before the experiment they are supposed to enable.

## 6. Reusability principle

Take research patterns, audit templates, economy math and instrumentation standards from game to game. **Do not blindly reuse a core loop, UI hierarchy, currency curve, loot table or monetization strategy** without revalidating the new audience and fantasy.


# PART — VIDEO, TOOLS, RESEARCH REFERENCE


---

> **Original chapter:** [06_Reference/01_VIDEO_LEARNING_LIBRARY.md](06_Reference/01_VIDEO_LEARNING_LIBRARY.md)

# Video and channel learning library: primary study routes

**Status labels:** `TRANSCRIPT REVIEWED` means source captions were accessible and summarized in the 21-video atlas. `CURATED` means a verified video/title, **not** a claim we have analyzed every spoken sentence. `CHANNEL` means a recommended collection, not a complete indexed catalog.

## A. Tizzy RBLX — 21 transcript-reviewed indexed videos

**Channel:** https://www.youtube.com/@TizzyRBLX12/videos  
**Complete original video + caption link table:** [Tizzy 21-video transcript atlas](../02_Research/01_TIZZY_21_TRANSCRIPT_ATLAS.md)  
**Independent third-party structured playbook (not Tizzy's official website):** https://www.robloxdev.academy/  
**Indexed channel inventory:** https://prepublish.ai/youtube-channel/tizzyrblx12

**Recommended sequence for designers:**

1. [Game Design Explained Like You're 5](https://www.youtube.com/watch?v=CRCcsYEB_6A) → seven-axis mechanic breakdown.
2. [5 Things That Guarantee a Viral Roblox Game](https://www.youtube.com/watch?v=FnsIL4zPCQg) → clickable fantasy, early teaching, social depth.
3. [How to Improve Your Roblox Game Stats FAST](https://www.youtube.com/watch?v=HFcegpPPvpI) → observation/funnels/hypothesis cycles.
4. [Another $25,070/mo Game](https://www.youtube.com/watch?v=nggNvUILQ1I) → simple loop depth, maps and emergent PvP.
5. [How I Make Games Go Viral](https://www.youtube.com/watch?v=4ms4cp2mrtM) → idea and audience research.
6. [Monetization Explained](https://www.youtube.com/watch?v=zoz3PSMqets) → product effects and economy risks.
7. [Keeping a Game Alive](https://www.youtube.com/watch?v=TVdqb9O0RMw) → patches, updates and LiveOps.
8. [The #1 Reason Nobody Finds Your Game](https://www.youtube.com/watch?v=dUmh6GAvJ-E) → market saturation/unique metadata.
9. [June 2026 Algorithm Changes](https://www.youtube.com/watch?v=pu2o80prNV8) → historical platform changes, cross-check official docs.
10. [First top-game case study](https://www.youtube.com/watch?v=LZOohZHsJus) → first-session execution and iteration.

For all 21, their transcript links and unique conclusions, read the atlas. The speaker's advertised earnings and 'guarantee' titles are not audited facts.

## B. Official Roblox Creator Hub videos [CURATED]

| Video | Link | Why it's useful |
|---|---|---|
| Core Loops | https://www.youtube.com/watch?v=gkFKF9A-snY | Action → repeated cycle → progression engine. Linked in Creator Hub docs. |
| Sketch Series: Onboarding Techniques | https://www.youtube.com/watch?v=dXqZC4x2Vn8 | Make the first session intuitively teach the core action. |
| Sketch Series: Retention Metrics | https://www.youtube.com/watch?v=LpAU6TheAZ4 | Cohort thinking and diagnosis. |
| Content Updates | https://www.youtube.com/watch?v=kQIyqMdh7Os | Planning sustainable updates. Embedded in official docs. |
| Build Games That Bring Players Together, RDC 2026 | https://www.youtube.com/watch?v=LIKiUlkTqZc | Social play, co-play, live-service cases. Verify specific claims in video. |

## C. Game Maker's Toolkit [CURATED]

**Channel/home:** https://gamemakerstoolkit.com/

| Video | Direct video | Reusable concept |
|---|---|---|
| How Games Use Feedback Loops | https://www.youtube.com/watch?v=H4kbJObhcHw | Positive/negative feedback, runaway winner effects and comeback mechanisms. |
| How to Keep Players Engaged (Without Being Evil) | https://www.youtube.com/watch?v=hbzGO_Qonu0 | Pacing, novelty, anticipation, goals, future possibilities and meaningful challenge. |
| Super Mario 3D World's 4 Step Level Design | https://www.youtube.com/watch?v=dBmIkEvEBtA | Introduce, develop, twist, test: a powerful reusable teaching method. |

**Study task:** take any game concept and draw one loop with positive reinforcement, one balancing feedback loop, and a four-stage teaching sequence. The point isn't to copy a 3D platformer; it is to learn how the relationship between systems shapes decisions.

## D. GDC Festival of Gaming [CURATED]

| Video/talk | Link | Reusable concept |
|---|---|---|
| Magic: The Gathering — 20 Years, 20 Lessons | https://www.youtube.com/watch?v=QHHg99hwQGY | Restrictions breed creativity, player psychology, emotional investment, iterating complex systems. |
| Threes! creator on teaching mechanics | https://www.gamedeveloper.com/design/video-i-threes-i-creator-shares-tips-on-making-great-game-tutorials | Tutorials that empower rather than patronize. Developer write-up linking the original GDC talk. |

**Channel:** https://www.youtube.com/@Gdconf  
Search this channel by topic: onboarding, economy balancing, level design, live-service updates, player motivation, game feel, UX usability, animation feedback and production postmortems.

## E. Razbuten and Masahiro Sakurai [CURATED]

| Creator/video | Link | Learning objective |
|---|---|---|
| Razbuten — What Games Are Like For Someone Who Doesn't Play Games | https://www.youtube.com/watch?v=ax7f3JZJHSw | Game literacy assumptions; what veteran players think is 'obvious' may not be obvious. |
| Razbuten — What Minecraft Is Like For Someone Who Doesn't Play Games | https://www.youtube.com/watch?v=_76lcBpDbvw | Independent goals, discovery and novice confusion in sandboxes. |
| Masahiro Sakurai — About This Channel | https://www.youtube.com/watch?v=7M-DnOIeasA | Entry point to short lessons by an experienced game director. |
| Masahiro Sakurai — Creative Works | https://www.youtube.com/watch?v=frNXwWqZpkI | Context for his game-design perspective. |

**Masahiro Sakurai channel:** https://www.youtube.com/@sora_sakurai_en

## F. Additional channels for systematic study [CHANNEL, not transcript-reviewed]

- **Design Doc:** game design explanations, difficulty, tutorial techniques, feedback.
- **Adam Millard / The Architect of Games:** depth, variety, mastery, systems design.
- **Extra Credits:** game-design vocabulary, feedback systems, early engagement.
- **AI and Games:** AI opponent behavior and navigation as play systems.
- **GDC:** longer first-person case studies and honest postmortems.
- **Game Maker's Toolkit:** structured critical analysis across genres and years.
- **Razbuten:** novices, accessibility and hidden genre knowledge.
- **Masahiro Sakurai:** short, concrete lessons in controls, experience and process.

**Verification policy:** these channel names were cross-checked through established community resource lists, but not every linked upload has been reviewed. Do not report them as 100+ transcripts analyzed.

## G. A 6-week self-directed study plan

| Week | Study | Output |
|---|---|---|
| 1 | Tizzy design taxonomy, Roblox core loops, GMTK feedback loops | Seven-axis analysis of 5 games |
| 2 | Tizzy viral factors, Roblox onboarding, Mario four-step level design, Razbuten | 3 designs for first 60 seconds |
| 3 | Tizzy stats video, Roblox funnels and cohort docs, GameAnalytics | Data dictionary + A/B test card |
| 4 | Tizzy monetization, Roblox virtual economy & random item rules | Economy map + paid-feature side effect audit |
| 5 | Tizzy LiveOps, GMTK engagement, social research | Four-update plan tied to player objectives |
| 6 | Tizzy market videos, Roblox discovery FAQ, thumbnail testing | Idea shortlist + truthful creative tests |

After each watched video, write **one rule, one exception, one experiment**. Passive watching won't establish design skill by itself.


---

> **Original chapter:** [06_Reference/02_DOCS_GITHUB_TOOLS.md](06_Reference/02_DOCS_GITHUB_TOOLS.md)

# Official docs, GitHub repositories, industry research, simulators

Every item includes **why it belongs in a reusable design library**. Official Roblox links may change; check current revisions before relying on specific platform rules. Repositories vary in maintenance and license. A listing is not a security or quality endorsement.

## A. Roblox first-party design reference (highest-priority platform source)

| Source | URL | Use it for |
|---|---|---|
| Game design hub | https://create.roblox.com/docs/production/game-design | Index for design, onboarding, retention and LiveOps. |
| Design for Roblox | https://create.roblox.com/docs/production/game-design/design-for-roblox | Audience, device/behavior expectations, mobile-first decisions. |
| Core loops | https://create.roblox.com/docs/production/game-design/core-loops | Minute-to-minute, repeated action, progression engine. |
| Prototyping | https://create.roblox.com/docs/production/game-design/prototyping | Validate mechanics cheaply before production art. |
| Onboarding | https://create.roblox.com/docs/production/game-design/onboarding | First-time user experience principles. |
| Introduction to quest design | https://create.roblox.com/docs/production/game-design/introduction-to-quest-design | Short/medium/long objectives. |
| Content updates | https://create.roblox.com/docs/production/game-design/content-updates | Sustain content cadence without overwhelming team. |
| Balance virtual economies | https://create.roblox.com/docs/production/game-design/balance-virtual-economies | Sinks, faucets, expected value and event design. |
| Monetization foundations | https://create.roblox.com/docs/production/game-design/monetization-foundations | Building useful offers and shop design. |
| Monetization documentation | https://create.roblox.com/docs/production/monetization | Current policy, honesty and product design. |
| Paid random items | https://create.roblox.com/docs/production/monetization/paid-random-items | Numerical odds and per-player restrictions. |
| Discovery | https://create.roblox.com/docs/discovery | Home recommendations signals, ranking/retrieval distinctions. |
| Discovery FAQ | https://create.roblox.com/docs/discovery-faq | Moving windows, genre considerations, paid vs organic traffic. |
| Analytics overview | https://create.roblox.com/docs/production/analytics | Dashboard capabilities and broader metrics. |
| Funnel events | https://create.roblox.com/docs/production/analytics/funnel-events | Instrument onboarding, progression and shop stages. |
| Economy events | https://create.roblox.com/docs/production/analytics/economy-events | Cash flows by source/sink/player stage. |
| Engagement analytics | https://create.roblox.com/docs/production/analytics/engagement | Time, retention, behavior segments. |
| Retention analytics | https://create.roblox.com/docs/production/analytics/retention | D1, D7, D30 and cohorts. |
| Monetization analytics | https://create.roblox.com/docs/production/analytics/monetization | Conversion and product outcomes. |

**Note:** Some nested paths may redirect as docs evolve; the [game design hub](https://create.roblox.com/docs/production/game-design) and [analytics hub](https://create.roblox.com/docs/production/analytics) are robust entrypoints. Specific dated statements in influencer videos yield to current official documentation.

## B. GitHub: first-party source and high-value independent collections

| Repository | Direct link | Best use | Reliability caveat |
|---|---|---|---|
| Roblox Creator Docs | https://github.com/Roblox/creator-docs | Read original Markdown source and history of platform docs. | First-party docs; verify latest branch/content. |
| Roblox core loops Markdown | https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/core-loops.md | Study detailed core-loop examples. | First-party. |
| Roblox design for Roblox Markdown | https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/design-for-roblox.md | Audience behavior and FTUE constraints. | First-party. |
| Roblox funnel events Markdown | https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/funnel-events.md | Reproducible instrumentation reference. | First-party. |
| Roobyx / awesome-game-design | https://github.com/Roobyx/awesome-game-design | Broad literature, conferences, video education, community resources. | Independent curated list. |
| kjaylee / awesome-game-design | https://github.com/kjaylee/awesome-game-design | GDDs, postmortems, balancing, LiveOps, production/QA checklists. | Independent; cross-check specifics. |
| FronkonGames / Awesome-Gamedev | https://github.com/FronkonGames/Awesome-Gamedev | Very broad design, programming, narrative, tools. | Large resource dump; source quality varies. |
| jmyoon1 / awesome-incremental-games-analysis | https://github.com/jmyoon1/awesome-incremental-games-analysis | Examines open-source incremental economies and documented patterns. | Repo authors report AI-assisted analysis; check cited code before treating numbers as genre laws. |
| TabooHarmony / roblox-brain | https://github.com/TabooHarmony/roblox-brain/blob/main/skills/design/roblox-game-design/references/full.md | Community-origin design reference and loop audit. | Not Roblox official. |
| brockmartin / roblox-game-skill | https://github.com/brockmartin/roblox-game-skill | Community Roblox-specific checklists. | Inspect repo and underlying rationale. |
| GlorisMoon / game-econ-sim | https://github.com/GlorisMoon/game-econ-sim | Experimental sources/sinks and upgrade simulations. | Verify code/test coverage and license; not battle-tested. |
| Rytsia1 / Game-Economy-Simulator | https://github.com/Rytsia1/Game-Economy-Simulator | Monte Carlo-style balancing exploration. | General project; inspect accuracy. |

**A repository being public does not mean its assets or branded game are free to reuse.** Check licensing, dependency safety and game IP separately.

## C. Design systems and economy modeling

| Resource | URL | Best use |
|---|---|---|
| Machinations framework basics | https://machinations.io/docs/framework-basics | Model resource flows and feedback loops in visual form. |
| Machinations level progression | https://machinations.io/docs/level-progression | Simulate unlock progression and resource ramps. |
| The Level Design Book | https://book.leveldesignbook.com/ | Space, circulation, encounters, visual language and level process. |
| Game Developer economy spreadsheet essay | https://www.gamedeveloper.com/design/my-approach-to-economy-balancing-using-spreadsheets | Balance with inspectable formulas rather than guessed upgrade costs. |
| GameAnalytics retention guide (2026) | https://www.gameanalytics.com/blog/how-to-think-about-retention-in-games | Cohort-based reading and non-universal benchmarks. |
| GameAnalytics funnel reporting | https://www.gameanalytics.com/blog/exploring-gaming-funnels | Where people exit sequential flows. |
| GameAnalytics engagement tracing | https://www.gameanalytics.com/blog/engagement-tracing-retention | Compare cohorts by meaningful prior actions. |
| GameAnalytics mid-core retention | https://www.gameanalytics.com/blog/mid-core-success-part-2-retention | Relationship between core loop, economy, events and returns. |
| Game Maker's Toolkit | https://gamemakerstoolkit.com/ | Reusable game design concepts with case examples. |
| Roblox Dev Academy (independent) | https://www.robloxdev.academy/ | Tizzy-derived organized lesson map; corroborate with captions and docs. |

## D. Why curated references beat blindly collecting 1,000 links

For each resource added to this library, record the *problem it solves*, confidence tier, last-check date, and a concrete experiment or design pattern. Prefer a smaller set of inspectable sources over an impressive but unverified directory. Remove dead links, misleading claims, and broken repos when discovered.

## E. Research questions still worth studying

- What changed in Roblox recommendation/documentation **after** the videos cited here?
- For each hit game archetype, what happens after **50 repeated loops**, not just the first one?
- Which social mechanics improve co-play *without* increasing griefing or social pressure?
- Which upgrades change player behavior, not only number growth?
- Which monetization products are valued without weakening nonpayers' access to fun?
- How often do title/thumbnail concepts attract the **wrong** cohort?
- Which economy formulas are stable under highly uneven player skill and AFK behavior?
- How does silent mobile usability differ from the desktop videos most reviewers capture?

Use the templates to turn these broad questions into small, testable studies.


---

> **Original chapter:** [06_Reference/03_GLOSSARY_AND_MATH.md](06_Reference/03_GLOSSARY_AND_MATH.md)

# Game-design glossary and compact quantitative reference

**Core loop:** the series of meaningful, repeated actions that builds progression. Different from any small action animation.

**Micro-loop:** action, response and correction during moment-to-moment play.

**Meta-loop:** long-term progress across multiple runs or days (account, collection, mastery, community).

**Fantasy:** who/what the player imagines doing, summarized as a verb and situation; not merely visual skin.

**Game feel:** tactile response of controls, movement, animations, feedback and presentation as experienced by player.

**Juice:** polish that amplifies legible actions and their consequences. Excess juice can make the game less usable.

**FTUE:** first-time user experience; everything from join and control discovery to understanding/finishing the first loop.

**Affordance:** visible clue about how an element can be used, such as a handle looking grab-able.

**Signifier:** cue that signals what to interact with, like a highlight or button glyph.

**Telegraph:** readable clue about an incoming attack or event, giving the player time to respond.

**Agency:** ability to make choices that produce meaningful, understandable consequences.

**Skill ceiling:** maximum mastery possible. A simple-to-enter game can have a high ceiling if good decisions matter.

**Dominant strategy:** a generally optimal option that removes reasons to choose alternatives.

**Tension:** anticipation built by interesting uncertainty, risk, stakes or time limits. Not interchangeable with friction.

**Friction:** time/confusion/inputs that obstruct the intended experience without creating a worthwhile decision.

**RNG:** random number generation. Distinguish outcome selection from reveal timing and player's perception.

**EV / expected value:** `EV(X)=Σp_i × x_i`, an average over many draws; not what a single user will necessarily obtain.

**Variance:** how much possible outcomes spread around mean. High variance can create rare highs and long unrewarded streaks.

**Sink:** currency/resource removed from active supply through an action (purchase, upgrade, crafting).

**Faucet/source:** action or mechanic that creates new currency/resources.

**Inflation:** growth of currency supply relative to meaningful things to buy; destroys effective scarcity.

**Softcap:** gradual diminishing marginal returns on a statistic, rather than a hard maximum.

**Pity system:** a guarantee/increasing chance or fail-safe after unsuccessful draws; must be modeled, not merely claimed.

**Prestige:** voluntary reset of short-term progression in exchange for meta-progress.

**D1/D7/D30:** fraction of an install/first-session cohort returning one/seven/thirty days later, subject to platform definition.

**CCU:** concurrent users, a point-in-time count; not equivalent to daily unique users or long-term retention.

**DAU:** daily active users; a count of unique daily users, not total visits.

**PTR:** play-through rate from organic recommended-for-you impression to play under Roblox's current definitions.

**First-play bounce:** proportion of new users ending their initial session quickly; Roblox currently highlights under-60 and 61–180-second segments.

**ARPPU:** average revenue per paying user in a period (revenue divided by number of paying users), not per total user.

**Payer conversion:** paying users divided by eligible users in a defined cohort/window.

**Cohort:** group of players sharing a defined property (e.g., first joined in same week on mobile via Home).

**Funnel:** ordered stages where loss between adjacent steps reveals a problem location, not necessarily the root cause.

**Experiment guardrail:** metric that must not worsen unacceptably while optimizing a primary target.

**Selection bias:** people who choose an action are not randomly comparable to those who don't.

**Survivorship bias:** studying only successful launched titles hides the designs that followed similar rules and failed.

**Instrumented event:** explicitly logged and validated player action or state transition used for analytics.

**LiveOps:** continuous maintenance, fixes, content updates, events and communication for an ongoing experience.

**Negative feedback loop:** design/system forces that reduce runaway advantage and support recovery.

**Positive feedback loop:** accumulated power improves future power gathering. Useful for progression, can create a snowball.

## Mini calculations

**Funnel step completion:** `users_completed_stage_k / users_eligible_for_stage_k`, with strict event window/cohort definition.

**Loss across a step:** `1 - stage_k_plus_1_users / stage_k_users`, only with consistently de-duplicated users and an appropriate window.

**At least one success in n independent attempts:** `1 - (1-p)^n`.

**Expected income/minute:** `(P(success)*reward_success + P(fail)*reward_failure - cost_per_attempt) / mean_duration_minutes`. Formula assumes stable rates and no simultaneous earnings.

**Estimated upgrade time:** `(price - current_balance)/expected_net_income_per_minute` when numerator positive and income positive. Approximate only.

**Daily retained fraction:** `returning_unique_first_day_cohort_players / eligible_first_day_cohort_players`, aligned to your analytics platform's temporal definitions.

**Goodhart's warning:** optimizing a proxy (time connected, clicks, monetization conversion) can harm the underlying player enjoyment it was intended to represent.


---

> **Original chapter:** [06_Reference/04_COMPETITOR_CASE_STUDY_WORKBOOK.md](06_Reference/04_COMPETITOR_CASE_STUDY_WORKBOOK.md)

# Portable competitor-study workbook: learn the system, not the decoration

**Status:** Framework based on Tizzy's game comparisons and general design sources. Examples are **described as they appeared in the source video**, not directly inspected current versions of live experiences. This document is reusable for any niche.

## A. Comparative source cases (as discussed by Tizzy)

| Experience | Fantasy | Signature action / context | Player-visible reward information | Distinguishing tension / topology |
|---|---|---|---|---|
| **Steal an Egg** | Steal desirable egg | Enter field and transport object, interact/contest | World spawn, final hatch identity after securing | Pursuit + player interference; linear traversal/restock urgency |
| **Escape Tsunami for Brainrots** | Escape wave and secure prize | Push deeper, shelter, move again | Value often visible before acquisition | Pressure-valve rhythm with safe pockets |
| **Kick a Lucky Block** | Kick object to release item | Timing/skill action before transport | Roll visible before carrying | Timing check plus return danger |
| **Ride a Pet** | Explore and hatch pets | Exploration and object acquisition | Spawn + delayed reveal, per cited video | Broader exploration/time-based anticipation |
| **Dig and Clean** | Discover old treasure | Search/dig/clean action chain | Some information after extraction | Mechanical task of restoration rather than continuous chase |
| **Surf and Rescue** | Rescue creatures | Traverse ocean/approach rescue | Reward availability in world / transport | Surf movement and creature hazard |
| **Build a Base and Steal** | Acquire and defend | Protect base and interfere with opponents | Shared/displayed collectables | Emergent human behavior and map geometry |

**Source:** [Tizzy's September 23 design transcript](https://prepublish.ai/youtube-transcript/CRCcsYEB_6A) with PvP follow-up [July 13](https://prepublish.ai/youtube-transcript/nggNvUILQ1I). These descriptions should not be treated as exact or current after updates.

## B. Replay study protocol

For **each** target, create a blank account where practical and record the first **3 complete action loops** without skipping. Then record **10 additional loops** for variability and quality of life. Consider playing with sound muted and testing mobile/console where supported.

Record:

1. Why an unfamiliar user would click (fantasy/marketing promise).
2. First 5 seconds: camera, focal subject, nearest action and competing elements.
3. First **controllable** interaction and its response.
4. Time from entry to first meaningful reward.
5. Full core-loop stages, travel, action, risk, downtime, repeat.
6. What physically changes after a successful run.
7. Next upgrade cost vs expected earn rate, and visible effect of first purchase.
8. Number of meaningful choices on loop 1 vs loop 10.
9. Rewards visible to other players, and any emergent story.
10. What a new player loses when failing and how fast they can recover.
11. Which gameplay actions are optional vs mandatory vs purchasable.
12. What the title/thumbnail promised and whether reality matched.

## C. Timing tally worksheet

| Run # | Choose/prepare | Travel/wait | Core action | Danger | Resolution/reward | Upgrade/goal | Total | Key decision |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | | | | | | | | |
| 2 | | | | | | | | |
| 3 | | | | | | | | |
| 10 | | | | | | | | |

Calculate the ratio of **involuntary waiting / total loop duration** and whether travel has actual changing decisions. High waiting is not universally bad in an idle/casual social game, but should be a deliberate goal.

## D. Seven-axis peer decomposition worksheet

| Axis | Reference A | Reference B | Reference C | New concept |
|---|---|---|---|---|
| Fantasy | | | | |
| Signature interaction | | | | |
| RNG/reveal | | | | |
| Level topology | | | | |
| Tension/rhythm | | | | |
| Progression | | | | |
| Collection/identity | | | | |
| Social dynamics | | | | |
| First-loop repeat appeal | | | | |
| **Meaningful choice difference** | | | | |

## E. Failure analysis grid

- **Looks alike, plays alike:** superficial derivative; market/novelty risk.
- **Looks new, plays identical:** distinct packaging can still draw attention but may disappoint users.
- **Looks familiar, plays meaningfully different:** accessible format with real design innovation.
- **Looks new, plays new:** potential breakthrough but higher explanation/acquisition risk.

**Do not make success claims from screenshots alone.** The real competitive product is the experience of the repeated minute.


# PART — 2026 DEEP RESEARCH: DESIGN TO GROWTH AND LIVEOPS


---

> **Original chapter:** [07_Deep_Research/01_DESIGN_FIRST_GROWTH_SYSTEM.md](07_Deep_Research/01_DESIGN_FIRST_GROWTH_SYSTEM.md)

# The game-success system: from a genuinely good loop to sustained growth
**Scope:** genre-independent, platform-specific examples labelled. **Evidence:** [Roblox design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox), [Core Loops](https://create.roblox.com/docs/production/game-design/core-loops), [Prototyping](https://create.roblox.com/docs/production/game-design/prototyping), [Discovery](https://create.roblox.com/docs/discovery), [MDA original paper](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/), [Self-determination / PENS](https://selfdeterminationtheory.org/player-experience-of-needs-satisfaction-pens/).

## Is the loop more important than polish or marketing?
**Mostly yes, but the literal claim is too absolute.** A game that is attractive but boring to operate will usually lose people once the novelty wears off. Roblox itself explicitly says to ensure that the game is fun to play and that rapid first-time engagement matters; its prototyping guide emphasizes finding the fun before production. However, good *design* includes clarity, feel, accessibility, presentation, pacing, target-audience fit and feedback. Bad implementation can hide a good loop; terrible load times can prevent anyone reaching it; no distribution means nobody discovers it. Conversely, a simple repetitive loop can be the right design for a relaxed idle audience. There is no universally optimal complexity or mandatory combat/skill requirement.

A useful **multiplicative mental model**, not a measured law, is:
`Outcome ≈ audience demand × promise-to-game fit × first-session comprehension × repeat enjoyment × reliable execution × distribution × sustainable operations`.
If any factor is nearly zero, improving the others often has diminishing returns. This explains why beautiful graphics cannot compensate for a dull central activity, why great gameplay may remain unknown without distribution, and why ads to a broken beta buy churn instead of momentum.

## Five layers of fun
1. **Fantasy:** Player understands what they get to be/do. One sentence should produce a mental image. Examples: run a haunted hotel; steal magical ingredients; drive a collapsing train; raise dangerous fish.
2. **Verb:** A player's action itself has readable input, responsive movement, consequence and pleasing feedback. A generic click with no variation can be appropriate only when low-friction accumulation is the target fantasy.
3. **Repetition:** Players can repeat a small set of actions without instruction, and the interaction generates useful variation. Test 10 repeats *without* assuming every player needs deep strategy.
4. **Progression:** The world or player changes meaningfully: ability, scale, efficiency, reach, risk, mastery, expression, collection, or social reputation. Ask what new activity opens up, not only what multiplier grows.
5. **Social and long-term:** People gain reasons to return that are consistent with the fantasy, such as friends, collections, mastery, fresh challenges, new locations, new creations, or surprising interactions. Daily rewards can remind players, not manufacture this desire by themselves.

## The MDA method: design backward from the feeling
The academic Mechanics–Dynamics–Aesthetics framework separates what developers implement from what players experience. Write:
- **Desired experience (aesthetics):** 'I barely escaped with a valuable thing while a friend watched.'
- **Dynamics to induce it:** uncertain pursuit, visible value, a meaningful decision to risk more, recoverable failure.
- **Mechanics to implement:** pursuit AI, exit locations, carrying restrictions, risk/reward table, clear animation and feedback.
Then test whether real players feel what you intended. A mechanic list is not evidence of a successful dynamic.

## Competence / autonomy / relatedness, adapted from PENS
- **Competence:** Players can understand what happened and improve. Test: after failure they can explain why and what they'll try differently.
- **Autonomy:** Players can pursue different goals, strategies or self-expression. Test: observe whether choices exist and matter; don't force complexity into deliberately cozy games.
- **Relatedness:** Players feel connected through co-play, help, comparison, showing a creation, or familiar community. Test: is a second player helpful or meaningful rather than just another character in a server?
Research on PENS supports these as drivers of enjoyment, but it does not provide a recipe guaranteeing revenue, ranking or retention.

## Before production, run four gates
**Gate A: Audience and promise.** Who specifically wants it? What existing activity or fantasy demonstrates interest? What is new? Does the thumbnail honestly show the verb? Reject generic 'everyone can play' segmentation.

**Gate B: Greybox prototype.** One map, one action, one meaningful resolution, one repeat; no giant shop, rebirth, pet catalog or artwork requirement. Watch 5–10 unfamiliar people play with minimal coaching. This is a qualitative sample, not statistical proof.

**Gate C: Prototype with progression.** Add only one upgrade that changes the next attempt, plus one long-term goal. Check whether the second and fifth repetition are compelling. Add an economy only if it improves the loop.

**Gate D: Publishable vertical slice.** Functional start, save/load, device controls, basic telemetry, polished moment of payoff, restart path, moderation and failure handling. Only now consider meaningful paid traffic.

## Failure archetypes: diagnosis rather than random feature additions
| Symptom | Likely possibility | Cheapest discriminating test |
|---|---|---|
| Players leave immediately | Promise mismatch, load problem, controls, confusing action | Record first minute + track join/load/first-action steps |
| Players understand the loop, leave after 2 repeats | Verb lacks variation, payoff weak, too much downtime | Playtest 10 repeats with timer and observation |
| Session is long but D1 weak | No compelling next-session goal, friends absent, sessions artificially stretched | Exit interviews, next-day return cohort analysis |
| D1 okay but D7 weak | Content exhausted, progression too flat, repetitive event | Cohort-by-stage progression audit |
| Big thumbnail PTR but high bounce | Creative oversells or promises a different game | Ask players what they expected before joining |
| Revenue high, retention falling | Perceived unfairness or predatory pricing, difficulty paywalls | Payer/non-payer cohorts and player interviews |
| Update spike vanishes instantly | Update only attracted visits, didn't deepen loop | Compare returners 7/14 days after event vs prior matched cohorts |

## A reusable 'kill, iterate, scale' rule
At each gate state one *hypothesis*, one *observable disconfirmation*, and an affordable next test. Examples:
- Hypothesis: 'Players will voluntarily try a second route because the risk/reward difference is visible.' Disconfirm: fewer than a small meaningful number notice the routes in observed tests. Action: change signage/layout or remove fake choice.
- Hypothesis: 'Our video accurately conveys the core action.' Disconfirm: strangers describe a different game when shown 2 seconds. Action: rewrite visual promise.
- Hypothesis: 'New progression adds strategic depth.' Disconfirm: players use exactly one optimal path despite options. Action: rebalance trade-offs or reduce false complexity.

**Bottom line:** learn game design first because it determines *what players do and why they care*. But success is a chain, not a single magic ingredient. Marketing magnifies the quality of the product and the size of the mismatch alike.


---

> **Original chapter:** [07_Deep_Research/02_MARKET_RESEARCH_AND_POSITIONING.md](07_Deep_Research/02_MARKET_RESEARCH_AND_POSITIONING.md)

# Market research, game concepts, genre positioning and demand validation
**References:** [Roblox design for audience](https://create.roblox.com/docs/production/game-design/design-for-roblox), [Roblox Discovery](https://create.roblox.com/docs/discovery), [Chris Zukowski's How To Market A Game](https://howtomarketagame.com/), [How To Market A Game talks](https://howtomarketagame.com/talks-and-appearances/). Industry advice about Steam must be adapted, not treated as Roblox platform law.

## Make ideas with an actual customer hypothesis
An idea is not 'a simulator with 20 pets.' It is a promise to a specific kind of player: 'Run a tiny bakery where giant customers keep breaking everything.' Identify the *job* (relax, compete, collect, flex, create, roleplay, discover, master), emotional outcome, repeat verb, and familiar reference. A well-defined audience can be smaller than 'everyone' but more reachable and satisfied.

## Three kinds of opportunity
- **Existing demand, poor execution:** players clearly want a fantasy but existing games are frustrating, inaccessible, slow or cluttered. Risk: incumbents can fix it; improvement may not stand out in a thumbnail.
- **Existing mechanics, new fantasy:** combine a proven loop with an unusual setting or social relationship. Risk: shallow reskin; only meaningful if it changes choices/feel/target audience.
- **Novel action or social format:** weak direct precedent but strong observable interest in the action elsewhere. Risk: the fantasy may be difficult to explain; test the first action before building economy.

## Competitive study method: 12-column record
For a game, record: audience; promise as shown in tile; actual first 30 seconds; first complete loop; time to reward; repeated verb; decisions/variance; progression unlocks; social reasons to care; paid products/pressures; update rhythm; observed friction. Use timestamped, first-hand observation. Do not copy internal secrets or infer revenue from views. Repeat this across direct competitors and adjacent genres.

**Direct competitors** share the player fantasy or genre. **Adjacent competitors** satisfy the same emotional need with a different format. Example: a soccer trick-shot game competes directly with sports skills games, but also indirectly with timed obbies for players seeking mastery. Research both.

## Opportunity scoring, intentionally imperfect
Score 1–5 for: (a) evidence of demand, (b) thumbnail legibility, (c) differentiating mechanic, (d) intrinsic repeat fun, (e) achievable for your team, (f) device fit, (g) sustainable extension path, (h) social potential. Weight the first four more heavily for consumer appeal, *but* don't let an average hide a fatal flaw (e.g., can't be played solo yet requires a large CCU).

**Sample sheet columns:** `concept, audience, promise, proof_links, competitors, prototype_action, novel_decision, worst_risk, smallest_test, result, decision, owner`.

## Trend research done responsibly
Study platform charts, search autocomplete, recent uploads and actual gameplay clips rather than taking TikTok view counts as proof of demand. If a trend jumps suddenly, ask whether a small team can release before it saturates; whether the theme remains understandable after the meme dies; whether localization matters; and whether a core mechanic exists independent of trend names.

**Trend-watch routine, weekly:** save 5 rising experiences; play 2 for 15 minutes; watch 3 creator videos; write 1 recurring player complaint; identify 1 designable gap; prototype 1 variation. No forced quota if evidence is bad.

## Positioning map
Use two axes that matter to players, not creators: 'calm vs high-tension' and 'solo-friendly vs requires friends'; or 'hands-on skill vs idle'; or 'creative expression vs collection'. Place competitor experiences based on actual play, not thumbnail assumptions. Look for **underserved combinations** with evidence of desire; empty quadrants might be empty for a reason.

## Creative positioning test
Write 3 candidate one-line promises. Give each to 5 unbriefed people; ask 'what would you do?', 'would you try it?', 'what did you expect to see in the first minute?', 'what makes it different?'. Test a quick greybox or clip. Keep records of answers verbatim. A false-positive concept test is common when friends are polite.

## Why marketing begins in pre-production
The strongest promotion assets are often native consequences of the design: a clipable escape, ridiculous physical collision, stunning transformation, clever trade, chaotic co-op moment, or impressive construction. A game that cannot produce any easily intelligible moment is harder to promote organically. Do not invent a 'viral moment' disconnected from gameplay; build a genuinely fun interaction that can also be filmed.

## Red flags
- 'All Roblox players' as the audience; 'algorithm' as the only distribution strategy.
- Zero competitor research because the idea feels original.
- Claiming current CCU numbers without date/source.
- Copying thumbnails, title, experience source code, or trademarked branding from another creator.
- Treating Roblox and Steam conversion funnels as identical.

## Deliverable: opportunity one-pager
**Audience:** Who will enjoy this more than alternatives? **Promise:** What happens in one sentence? **First 30 seconds:** What does the user physically do? **One repeat:** Exact observable steps. **Difference:** Which decision/dynamic is unique? **Trade-off:** What must be removed to keep it simple? **Market evidence:** 3 links and observations. **Prototype:** Smallest playable implementation. **Kill criteria:** What result ends the idea? **Growth asset:** One real 7-second clip of its core verb.


---

> **Original chapter:** [07_Deep_Research/03_DISCOVERY_ALGORITHM_AND_SEO.md](07_Deep_Research/03_DISCOVERY_ALGORITHM_AND_SEO.md)

# Roblox discovery, metadata, exposure and player acquisition
**Current primary:** [Roblox Discovery](https://create.roblox.com/docs/discovery), [Acquisition analytics](https://create.roblox.com/docs/production/analytics/acquisition), [Publish games / metadata](https://create.roblox.com/docs/production/publishing/publish-games-and-places), [Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails), [Analytics overview](https://create.roblox.com/docs/production/analytics). Snapshot reviewed 2026-10-15. Treat older guru algorithm formulas as historical claims.

## Understand the platform funnel
**Impressions** (the game is surfaced) → **play-through** (someone enters) → **first-play survival** (player doesn't bounce) → **meaningful play** → **play days and return** → **co-play/spend** → **sustained distribution**. Acquisition sources are not interchangeable. The Home recommendation system uses retrieval (candidate selection) and ranking (personalized ordering). Roblox explicitly says external, sponsored and search signals can help an experience be considered in retrieval, **but the ranking stage uses users acquired through Recommended For You** rather than simply taking retention from any paid/user source. Don't claim that buying ads directly increases organic rank; ad campaigns may help discovery indirectly, and effects depend on the organically acquired audience's behavior.

## Read the live key signals correctly
Official current documentation prioritizes play-through rate, first-play bounce, play days per user and playtime per user; also considers intentional co-play, among other signals. Their definitions and weights can change. Highly localized audience mix, holidays, device distribution and competition may move traffic even if game quality has not changed. **Never promise a fixed CCU/retention threshold to 'trigger the algorithm.'** Use benchmarks visible for *similar games* inside your dashboard, not influencer claims.

## Metadata is a truthful sales pitch
**Name:** Short and distinct, signals verb + fantasy. Avoid keyword-spam strings, copied names, misleading 'FREE ROBUX' claims, gratuitous title changes. **Icon:** One clear subject, readable at tiny size, promise the action. **Thumbnail:** Communicate actual gameplay or update, not an attractive scene unrelated to the game. **Description:** First sentence identifies genre and actual interaction; subsequent sentences highlight social/replay features that exist. **Category/genre:** correct taxonomy. **Preview:** enough authentic in-game content to confirm the fantasy.

## The thumbnail-read experiment
1. Prepare three *genuinely distinct* concepts of the same true gameplay, not near-identical color swaps.
2. Show each at approximately its real mobile tile size for 1–2 seconds.
3. Ask unbriefed testers: 'What action would you perform?' Log precise verb.
4. Observe whether ad/organic traffic completes the promised first action and returns.
5. Do not maximize click/play-through while ignoring bounce. A lie is a bad growth strategy.

**Asset dimensions are platform-dependent.** Roblox's thumbnail documentation specifies 16:9 thumbnails and recommends high-resolution 1920×1080 for uploaded images. Icons use different image placement/cropping; inspect on supported devices and verify Creator Hub requirements as they evolve.

## Search relevance vs Home recommendations
Search responds to intent and relevance, including semantic understanding; titles/descriptions help people locate a game matching their query. Home is personalized recommendations, not a straightforward SEO keyword position. A unique game with a clear title can benefit from both; stuffing trending terms into metadata while promising unrelated content can reduce discovery.

## Weekly discovery diagnostic
- Acquisition mix: Home, Search, sponsored, external, friends, other sources; new vs returning, device/geo splits.
- Impression-to-play through by creative and source.
- First-play bounce buckets (not just overall session length).
- Funnel: initial load → first action → first success/failure → repeat action → return.
- Return metrics by first-play source (don't mix paid, organic and lapsed without labels).
- Intentional co-play and referral/share participation.
- Notes for calendar effects and major competitor launches.

## If the game is invisible
Check (a) public eligibility/metadata quality, (b) correct genre and search relevance, (c) whether there is even a small stream of users to generate observations, (d) whether arrivals bounce quickly, (e) poor thumbnail promise vs actual gameplay, and (f) crashes, loading, device incompatibility. Paid ads can buy a *diagnostic* sample if budget allows, but do not scale unresolved churn.

## If impressions jump but conversions fall
Traffic may have expanded to less-matched users. Audit the same creative by source and device, and compare date windows. Avoid overreacting to two-day noise. The platform explicitly notes that rates can dip during discovery expansion. A temporary top-funnel dip is not sufficient evidence to rewrite the game.

## Launch and update interactions
Experience events can appear in game details and event surfaces; update posts and eligible notification flows can reach opted-in players. Use a public event page and a meaningful change in the actual game so the advertised promise is fulfilled immediately.

## Anti-patterns
'New update' every day with no content; massive giveaway bait; ads pointed at an unavailable feature; incorrect genre tag; heavy UI blocking first playable action; hiding real first action behind a long tutorial; optimizing Robux spend instead of player satisfaction; relying on fake social proof or copied IP.


---

> **Original chapter:** [07_Deep_Research/04_PAID_ADS_MANAGER_PLAYBOOK.md](07_Deep_Research/04_PAID_ADS_MANAGER_PLAYBOOK.md)

# Paid growth: Roblox Ads Manager field manual (October 2026)
**Primary:** [Roblox Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager), [Roblox Acquisition](https://create.roblox.com/docs/production/analytics/acquisition), [Roblox Discovery](https://create.roblox.com/docs/discovery). These are operational platform facts as documented when researched on 2026-10-15, not a guarantee of cost or performance.

## Two fundamentally different 'ads' activities
1. **Buying player acquisition:** paying Roblox Ads Manager to show *your experience* in Home/Search through sponsored tiles; goal is getting relevant new players and measuring their quality.
2. **Earning from advertising:** monetizing *inside your game* through rewarded video, immersive ad formats or compliant brand integrations. These are NOT the same revenue and attribution system. In-game advertising is covered in Chapter 12.

## How Ads Manager currently works
Creator eligibility: age 13+ with verified email to access; pay by card (18+ for card) or converted Robux ad credits (13+). Converting earned/purchased Robux to credits is irreversible. Minimum conversion is **1 credit**, **not** a universal minimum *campaign budget* claim. Campaigns can use **daily** or **lifetime** budgets; choose a cap and be cautious with auto-reload.

Objectives documented: **Plays** finds players likely to start playing; **Earnings** (limited availability) seeks players likely to spend; **Engagement** targets age-checked highly engaged players toward the Roblox Kids and Select threshold. Objectives and eligibility may evolve. For a new, unproven game, Plays is typically more diagnostically useful than optimizing prematurely for payers.

Ads support audience targeting: all/new/recent/lapsed players, with specific audience availability thresholds for retargeting, plus optional device/age/location/genre targeting. Campaigns use automated bidding. Sponsored placements appear on Home and Search. They accept up to ten **16:9 creatives per campaign**, distributed evenly, with per-creative reporting. The platform warns copied/unoriginal experiences can perform poorly and receive limited recommendations. Do not confuse daily ad credit availability with money available for operating expenses.

## The *only* rational reason to run early ads
Buy sufficient traffic to learn whether the experience fulfills a promise. Do **not** assume a sponsored influx purchases organic ranking; official discovery documentation distinguishes retrieval and ranking. Define the test before funding it: 'Players acquired from creative A finish the core loop at a higher rate than B, without worsening D1.' Otherwise, ad spend is just a purchase of sessions.

## Practical campaign preflight (10 gates)
- Game is public and can be joined reliably, with no major data-loss/softlock bugs.
- 1st meaningful action occurs without creator explanation.
- Core loop has been observed repeatedly by people unfamiliar with game.
- Metrics are instrumented: time-to-first-action, first complete loop, second loop, D1 cohort, crashes.
- Icon, name, description and campaign creative depict the *actual first experience*.
- Analytics access and attribution tracking are set up; check eligibility for full dashboard.
- Paid conversion is tracked separately from organically recommended users.
- Finite total loss limit set in affordable credits; no unattended auto-reload.
- Campaign time window avoids simultaneous major game changes, where possible.
- Predefined pause criteria: crash spike, bad first-play bounce, unexpected spend, poor completion.

## A/B testing ads, without pretending the cheapest click wins
Design 3 variants with genuinely different *promises*: A shows high-stakes action; B shows satisfying progression; C shows social spectacle. All are truthful. Keep target audience and time as comparable as feasible. Examine the chain:
`Impressions → clicks → plays → first-loop completion → meaningful engaged plays → second session → D1/D7 → 7/30-day attributable value`.
**CTR** = clicks/impressions; **click-to-play** = plays/clicks; **CPP** = spend/plays. Compare these with cohort-quality measures; a cheap creative that attracts the wrong audience is a false win.

Example (hypothetical): Creative A costs 50 credits for 500 plays (CPP 0.10 credits) and 10% finish the first loop = 50 completions; creative B costs 50 credits for 300 plays (0.167 credits) and 40% finish = 120 completions. B is *more expensive per play, cheaper per activated player*. Factor in D1 and revenue before scaling. Not a real Roblox benchmark.

## Attribution cautions
Roblox Ads Manager attributes plays and earnings differently for new/recent/resurrected users, including multi-day windows for some groups. Data may take up to 48 hours to arrive, and attributable events can accrue for up to 30 days. Therefore:
- Do not interpret campaign earnings or ROAS immediately after one day as final.
- Never merge campaign-attributed revenue with organic revenue as if they're completely separate people; official attribution can credit later organic sessions back to the original ad.
- Revenue, visits and impressions are not interchangeable. Report new users and resurrected users separately.
- View Robux and dollar conversions with the applicable earning and spending rates. 1 Robux spent on ads is not equal to 1 earned Robux of cash proceeds.

## Scale/pause/diagnose decision table
| Situation | Better next move |
|---|---|
| High impressions, low clicks | Rework truthful visual promise; audience mismatch |
| Good clicks, low starts | Inspect experience listing, eligibility, join errors and deceptive creative |
| Good starts, high 0–60s bounce | Stop scaling; repair first play, performance, or expectation mismatch |
| Good first-loop completion, poor repeat | Improve variation or next objective before buying more |
| Good initial D1 with modest paid cohort | Repeat comparable campaign with cautious budget increase, review D7 |
| High attributed revenue but poor payer sentiment | Audit monetization coercion, chargeback/complaints, and long retention |
| Paid cohort good, organic cohort weak | Check Home audience fit and creative expectations; paid users aren't organic users |

## Economic sanity model
Suppose spend = 100 credits and paid plays = 1,000; `CPP = 0.10 credits/play`. Suppose 200 players finish first loop: `CPA_activation = 100/200 = 0.50 credits/activated player`. If 60 return D1, `cost per D1 returner = 1.67 credits` (not equivalent to long-run LTV). These outputs are *sample arithmetic only*, not guidance on target prices. Before scaling estimate `contribution value per newly acquired player` in the same monetary units; do not equate gross Robux player spend with developer cash earnings.

## Campaign experiment card
`Name, creative hypothesis, audience, objective, target period, max cost, assets, preflight QA, baseline period, primary success metric, guardrails (bounce/crash), attribution window, pause conditions, result, next action`.

## Important official specifics to recheck before every major campaign
Current platform docs mention up to 10 creative variants, Home/Search placements, up to 48-hour report lag, up to 30-day attribution, Plays/Earnings/Engagement objectives, targeting groups and ad-credit conversion terms. Products are actively changing; prefer the official document over any older YouTube guide or tutorial screenshots.


---

> **Original chapter:** [07_Deep_Research/05_CREATIVES_ICONS_THUMBNAILS_CLIPS.md](07_Deep_Research/05_CREATIVES_ICONS_THUMBNAILS_CLIPS.md)

# Game creative strategy: titles, thumbnails, trailers and short-form content
**Primary:** [Roblox thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails), [Roblox Ads Manager creatives](https://create.roblox.com/docs/production/promotion/ads-manager), [Roblox discovery metadata](https://create.roblox.com/docs/discovery), [Roblox publishing metadata](https://create.roblox.com/docs/production/publishing/publish-games-and-places).

## Marketing creative is product communication, not decoration
A picture must answer 'what game am I about to play?' at a glance. Good visuals sell a *particular fantasy*, not just polished lighting. Never use a scene that looks exciting but isn't part of playable content. Distinguish these assets:
- **Icon / small tile:** establishes identity, fantasy, principal verb, and dominant character/object at very small scale.
- **Sponsored thumbnail (16:9):** dramatizes a moment that actually happens; can test angle/emotion/action.
- **Experience detail thumbnails:** help players validate the promise and assess depth; show authentic features and updates.
- **Short-form clip:** demonstrates a complete exciting interaction and consequence quickly.
- **Update/event thumbnail:** answers 'what's new, and why should I return?'.

## A rigorous creative production workflow
1. Choose a factual hook: escape pursuer, surprise crafting outcome, player betrayal, multi-player chaos, decoration makeover, giant transformation.
2. Identify the **one action** that must be instantly readable. Action composition > clutter of 10 rare items.
3. Build 3 distinct compositions: close action/emotion, progress contrast, and social outcome. Avoid 3 tiny color variations.
4. Capture real gameplay references to prevent visual false promises.
5. Design for actual tile size and mobile readability: silhouettes, isolated contrast, intentional camera, minimal critical microtext.
6. Use a 2-second blind test: 'What is happening? What kind of game is it?'
7. Run measured distribution, inspect both play-through and downstream first-play bounce.
8. Archive assets and decisions; only then decide which concept to keep. Creative fatigue is a hypothesis to diagnose, not an excuse to change images daily.

## Useful creative structures (not universal rules)
- **Action + risk:** the avatar carrying a valuable object is almost caught.
- **Before/after:** small shabby room → spectacular customizable room, as long as customization exists.
- **Mystery → answer:** strange unopened object with legible consequence.
- **Power fantasy:** weak tool vs giant outcome when upgrades genuinely create that power.
- **Social spectacle:** two real players facing off over a steal, trade or racing moment.
- **Comedic physics:** credible absurd in-game collision, not AI-generated action the code cannot produce.

## Short video concepts: a clip is a tiny story
`First frame hook (result or danger) → action proof → reversal/reaction → payoff → optional clear invitation`. A 6–20 second clip can work well when the action is self-explanatory, but this is a creative heuristic, not a validated length requirement. Loop the final frame back to the first for aesthetic pleasure where appropriate, without deceiving viewers. Show genuine gameplay and use captions to clarify rather than falsify it.

**Example clip storyboard, any game:** 0–1s: 'Can I get away with this?' visually; 1–4s: risk and player decision; 4–8s: unexpected near-miss; 8–12s: payoff; 12–14s: title + authentic action. Production can require more or less time depending on genre.

## Diagnose creative by the *whole funnel*
| Outcome | Interpretation to test |
|---|---|
| Lots of clicks but high bounce | Untrue promise, wrong audience, poor first play |
| Low click rate, strong playtime | Game may be enjoyable but communicated poorly |
| Great first session, no return | Improve progression/social; creative changes alone unlikely |
| High video engagement, poor plays | Audience watched for entertainment, not interest in playing |
| Strong organic videos, weak paid ads | Paid audience/placement/creative mismatch; different context |

## Creative testing record
Maintain `asset_id, hypothesis, gameplay_reference, aspect_ratio, tested_platform, date, audience, exposure, click/plays, first-loop completion, early bounce, D1, decision, notes`. Avoid comparing creatives displayed to different audience cohorts as if it were a randomized experiment. Official Ads Manager can evenly distribute up to ten thumbnails within a campaign; still inspect differences and small samples.

## Distribution assets beyond Roblox
- TikTok / Reels / Shorts: film authentic hook with in-game footage; use platform-appropriate captions and disclose paid creators.
- YouTube: devlog with clear theme, '100 days building X' only if it genuinely documents the period, challenge videos with stakes, update showcases.
- Creator materials: stable game link, 10-second explanation, clipable moments, permission to capture/monetize gameplay, media kit.
- Roblox group or owned community: clear changelog, votes, screenshots and next update plan; no spam.

## Standards and copyright
Roblox authentic-style gameplay imagery is ideal when it represents real actions. Never copy another game's distinctive thumbnail, brand, artist work, assets or presentation wholesale. Do not promise cash, Robux or paid outcomes that aren't available. For paid posts, make sponsor disclosure unmistakable under relevant legal and platform rules.

## Pre-launch creative audit, six questions
1. Would a stranger correctly identify what they do in the first minute?
2. Is the hero action actually possible in the shipped experience?
3. Does the visual work on a small phone?
4. Is the asset meaningfully different from obvious competitor images?
5. Can the first 10 seconds of gameplay fulfill the implied fantasy?
6. Can we learn something from testing this distinct hypothesis against alternatives?

## October 2026: do not confuse Home thumbnail personalization with Ads Manager
[Roblox's thumbnail personalization documentation](https://create.roblox.com/docs/production/publishing/thumbnails) says **2–5 active Home Page thumbnails** engage algorithmic personalization by audience segment. It reports **qualified PTR**, not raw CTR, and in a Roblox-reported test drove an average +8.5% increase; your outcome is not guaranteed. Keep multiple genuinely different authentic thumbnails active and monitor segment performance, especially around updates. **Ads Manager** is separate and allows up to ten sponsored creatives per campaign with paid-impression reporting. Read [Chapter 16](16_2026_PLATFORM_UPDATES_THAT_CHANGE_STRATEGY.md) to avoid mixing test methods.


---

> **Original chapter:** [07_Deep_Research/06_CONTENT_AND_CREATOR_MARKETING.md](07_Deep_Research/06_CONTENT_AND_CREATOR_MARKETING.md)

# Organic content, influencers, YouTubers, TikTok and creator collaborations
**Sources:** [Roblox share links/attribution](https://create.roblox.com/docs/production/promotion/share-links), [Experience events](https://create.roblox.com/docs/production/promotion/experience-events), [FTC endorsement disclosures](https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers), [How To Market A Game](https://howtomarketagame.com/). The YouTube/TikTok tactics here are operating hypotheses, not verified platform algorithm formulas.

## Content cannot manufacture a fun gameplay loop
A game with demonstrable skill, drama, humor, discovery, customization or social friction offers repeatable *stories*. A marketing strategy should reveal those stories to the audience that wants them. If every clip needs fake reactions or shots of nonexistent gameplay, repair design before mass content production.

## The 4 content channels
**Developer channel:** transparent devlogs, design problems/solutions, behind-the-scenes, prototype polls, milestones. Strength: trust and warm early followers; weakness: fellow developers may not be customers.

**Gameplay short-form:** visually self-explanatory action, competitive highlights, satisfying loops, funny fails. Strength: can reach players rather than creators; weakness: views rarely convert automatically to active users.

**Creator coverage:** established Roblox creators play a real, clipable version for their audience. Strength: trusted recommendation and visible social proof; weakness: content can attract mismatched audience; paid coverage is not guaranteed growth.

**Player-made content:** users voluntarily share runs, builds, collections, records, trades or roleplay. Strength: scalable authentic word-of-mouth; weakness: requires a game that creates shareworthy moments and appropriate community rules.

## Creator outreach system (repeatable)
1. Select creators whose *audience plays games like yours*. Don't choose solely by follower count.
2. Study 3 recent relevant videos and note their formats: challenge, horror reactions, tutorials, building, friendly competition, roleplay. Don't pretend to have studied unexamined videos.
3. Create a small outreach list: `creator, platform, average relevant views, content fit, contact policy, idea, proposed reward/payment, status, link, tracking_source`.
4. Contact professionally and briefly, with playable link, 10-second hook, one unique challenge idea, clear disclosure of financial relationship, no guarantee of scripted praise.
5. Supply one-page creator kit: tested game link, what is fun, controls, where to find filming moments, asset rights, support contact, embargo if any, and a *unique Roblox share link* for attribution.
6. Avoid fake promises about views or pay-per-play; agree on deliverables and usage rights before payment. Use transparent invoices/contracts where appropriate.
7. After release, track views, share-link arrivals, actual plays, loop completion, D1 cohort and audience feedback. A million views with poor retained players is still weak user acquisition.

## Campaign formats creators can actually turn into stories
- **Challenge:** race to complete a meaningful in-game objective; success and failure both entertaining.
- **Social sabotage/cooperation:** a friend affects the outcome in a fair, legible way.
- **Discovery:** find a strange collectible, event or secret with a real reveal.
- **Skill improvement:** novice vs experienced player attempt or time trial.
- **Customization flex:** a creation, character or base transforms from plain to impressive.
- **Community event:** creator hosts a controlled competition or creative showcase with clear rules and no harmful pressure.

## Organic distribution planning, not spam
One good update can produce: short trailer, 2–3 separate interesting clips, creator challenge pitch, player clip contest, Roblox event listing, patch notes with visuals, community Q&A. Repurpose *different angles* rather than copy/paste captions to every community. Respect subreddit, Discord, TikTok and Roblox promotional rules.

## Attribution: track audience, not vanity metrics
Roblox share links support unique trackable campaigns and optional LaunchData; make a different link per creator, organic account, social platform or post series. Use them for actual visits and downstream cohort analysis. Do not assume all views click, all clicks start, or all starts retain. Optionally give a small, fair welcome cosmetic if legitimately supported and compliant; an in-game reward must never be fake or misrepresented.

## Influencer business risks
**Misaligned reach:** broad gaming audience not interested in your exact genre. **Bought/shallow engagement:** fake likes or off-platform giveaway participation. **Operational mismatch:** huge traffic arrives while server/save system fails. **Creative mismatch:** creator only films the rare endgame while new players experience 10 minutes of menus. **Legal/ethical:** undisclosed sponsorship or misleading endorsements. FTC guidance says material connections, including free valuable perks, should be clearly disclosed within the post/video, not only hidden in the description. Rules vary by jurisdiction; treat FTC as a key U.S. example rather than universal legal advice.

## Better than 'pay a giant YouTuber'
Start with a few smaller creators whose community enjoys the exact core fantasy. Use distinct tracked links. Compare **cost per retained/activated new player**, not cost per follower or CPM of raw video views. A smaller honest video can outperform a large irrelevant one. Treat creator outreach as a two-way editorial collaboration rather than forcing positive reviews.

## Example collaboration one-page brief
**Game:** 1 sentence. **Audience:** specific. **Unique hook:** a moment playable by a new user. **Creator's story:** title idea and challenge, not scripted opinion. **Access:** public link/test access, device support, known issues. **Deliverable:** format, duration window, number of posts. **Disclosure:** conspicuous sponsorship. **Tracking:** share link slug and schedule. **Payment:** negotiated fixed fee + rights and due date. **Success:** played/activated/returning cohorts. **Fallback:** contact when servers have issues. **Usage:** whether you may repost their footage with attribution.


---

> **Original chapter:** [07_Deep_Research/07_LIVEOPS_OPERATING_SYSTEM.md](07_Deep_Research/07_LIVEOPS_OPERATING_SYSTEM.md)

# LiveOps operating system: running a game after launch
**Official references:** [LiveOps essentials](https://create.roblox.com/docs/production/game-design/liveops-essentials), [LiveOps planning](https://create.roblox.com/docs/production/game-design/liveops-planning), [Content updates](https://create.roblox.com/docs/production/game-design/content-updates), [Experience events](https://create.roblox.com/docs/production/promotion/experience-events), [Experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications), [Configs](https://create.roblox.com/docs/production/configs), [Experiments](https://create.roblox.com/docs/production/experiments).

## What LiveOps actually is
Not just a weekly update with a new currency. Live operations includes reliably operating the live experience: observing player behavior, collecting feedback, shipping relevant content, handling bugs, supporting communities, balancing economies, communicating changes, evaluating outcomes, and repeating sustainably. Roblox describes four components: content cadence, major updates, QoL improvements and bug fixes. A great launch without a sustainable way to extend the fantasy eventually exhausts content; a bad launch with weekly cosmetics doesn't create fun retroactively.

## Three distinct update layers
**Maintenance:** saves, anti-cheat, mobile/controller controls, performance, exploit patch, data migrations, player reports, fairness issues. Mandatory before marketing scale; can beat flashy content in long-term value.

**Content cadence:** extend existing systems cheaply: new vehicles, maps, fish, quests, decorations, weapons, pets, missions, cosmetic sets. Ideally build a *content pipeline* rather than hand-author every feature. A 'new egg' that requires rewriting major modules is a production architecture problem.

**Major expansion:** changes what players can do or how they interact: new game mode, trading, guilds, cooperative bosses, complex skills, world expansion, creator tools. Expansions should earn development cost and help at least one target cohort. More features do not automatically mean higher quality.

Roblox notes many games release content cadence updates around **two weeks to one month**, and suggests keeping a cadence release under roughly three weeks' effort for sustainability. These are examples/recommendations, not an obligation for solo developers.

## The event design brief, mandatory fields
- **Player value:** What unusual play, spectacle, discovery or expression is new?
- **Audience:** first-time, midgame, endgame, returners or community; which users are underserved?
- **Behaviour:** What action should the event make enjoyable? How does it connect to the normal loop?
- **Duration:** long enough for normal schedules and devices, not predicated on staying online all day.
- **Reward:** fair and predictable value; special cosmetic or event-specific resource; transparent odds where random.
- **Economy:** resource influx, sinks, unexpected stockpiling/price inflation, permanent progress consequences.
- **Comms:** teaser, event page, opt-in notification, in-game display, reminder, follow-up.
- **Operations:** timezone, launch/stop controls, rollback plan, data migration and owner.
- **Measurement:** participation, drop-off, average loops, return rates, payer vs free cohort, complaints, post-event retention.

## The LiveOps pipeline: T-14 to T+14 example
**T-14:** choose measurable goal, draft event concept, compare economy sources/sinks; plan time/size and analytics. **T-10:** asset work, data/event design, technical tests, player feedback poll. **T-7:** publish eligible event page; give community a clear honest reason to RSVP; create teaser; if using Roblox off-platform featuring, check current submission timing/criteria. **T-3:** QA mobile/console, load, server performance, rollback, economy exploit tests; finalize assets and capture. **T-1:** announce exact timing and requirements; ensure all features togglable through configs. **T0:** roll out, monitor telemetry and community reports. **T+1:** review crashes, drop-off, economy inflation, direct complaints; hotfix. **T+7:** compare pre/during/post normalized cohorts. **T+14:** postmortem, preserve good reusable systems, archive event.

This example is adjustable. Don't create advance hype if the feature isn't ready. Never let an arbitrary content calendar force broken patches.

## Choose events with a design taxonomy
- **System remix:** familiar actions have altered rules for a few days; strong because it costs fewer new assets.
- **Collaborative milestone:** players cooperate toward a clear goal; risk is that late joiners feel irrelevant. Include individual progress and clear rules.
- **Competition:** fair time trial/tournament for mastery; risk is exploit/latency/unequal stats. Use divisions or normalization if needed.
- **Collection hunt:** unique items found through normal play; risk is misleading rarity/exhaustion and unfair offline-time pressure.
- **Creative contest:** players create and exhibit; risk is content moderation overhead, judging transparency.
- **World event:** a visible dramatic encounter or environment transformation; risk is server performance/load and timezone exclusion.
- **Narrative chapter:** advances story and introduces mechanics; risk is costly one-and-done content.
- **Community milestone:** celebrate gameplay achievements; avoid artificial purchased engagement.

## Economy risk controls
Roblox's economy guide emphasizes currency sources/sinks and expected-value modeling. Estimate resource creation per event attempt × attempts × eligible players, break out new and veteran players, and assess the effect of event multipliers. Consider an isolated event currency and capped rewards when appropriate so temporary rewards don't permanently collapse core prices. Check edge cases (parallel claims, rejoin, exploit scripts, server rollbacks).

## Re-engagement tools: precise limitations
**Events & Updates:** Roblox event listing on experience page, opt-in event reminders, public event detail link. The official docs currently describe up to 10 ongoing/upcoming events, update announcements at most once every three days, max 60 characters, and eligible event featuring submissions. Verify current eligibility/RSVP rules rather than assuming featuring.

**Experience notifications:** opted-in users **13+**, personalized moments (e.g. player's project finished), not generic deceptive ad spam. Roblox docs mention minimum 100 visits, opt-in and rate limits including one notification per user per day from a game; delivery is not guaranteed. Use them for actual user-relevant triggers rather than false time pressure.

**Configs:** server-side runtime feature flags/values can support event activation or safe rollback without new publication. Changes must be designed and tested; do not use client input as trusted reward grant.

**Experiments:** causal A/B tests for onboarding, progression, pricing and other controlled configs, generally 14–60 days under current docs. Small games often lack power for fine-grained treatment effects; rely on qualitative tests and simple cohorts when underpowered.

## Event postmortem that actually improves future work
Record predicted vs realized: signups/RSVPs, event start attendance, eligible participation, percent completing first event action, normal core-loop activity changes, economy resource creation vs sinks, complaints/bug count, game crash and latency, payer/non-payer experience, D1/D7 among visitors and pre-event matched cohorts. Distinguish an event-driven acquisition spike from sustained retention. Then make one concrete change to your process (e.g. start QA sooner, smaller reward pool, better first event task, fewer repeated notification pushes).

## Sustainable cadence for a tiny studio
Use two alternating lanes: **stability/quality** and **content/expansion**. Keep one small backlog of reusable templates (items/maps/cosmetic themes), plus one longer feature lane. Automate routine asset generation, release checklists and smoke tests. During exams, illness or burnout, release a truthful QoL patch rather than promising an enormous event. A sustainable four-week roadmap often beats frantic weekly crashes.

## Conditions where LiveOps is not the answer
If newcomers do not understand the first action, fix FTUE; if action itself is boring, redesign; if currency resets, fix saves; if players dislike a paywall, don't sell a bigger pass. LiveOps extends something worth doing. It cannot substitute for finding the fun.


---

> **Original chapter:** [07_Deep_Research/08_COMMUNITY_SOCIAL_REFERRALS.md](07_Deep_Research/08_COMMUNITY_SOCIAL_REFERRALS.md)

# Community building, social game design, referrals, events and reactivation
**Primary sources:** [Player invite prompts](https://create.roblox.com/docs/production/promotion/invite-prompts), [Share links](https://create.roblox.com/docs/production/promotion/share-links), [Experience events](https://create.roblox.com/docs/production/promotion/experience-events), [Experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications), [Self-determination / relatedness research](https://selfdeterminationtheory.org/player-experience-of-needs-satisfaction-pens/).

## Social is not 'a Discord server and an Invite Friends button'
People invite friends for a **specific shared outcome**. Possible reasons: play together, compete on fair terms, trade, show off a build, help each other overcome an obstacle, stage a prank without abuse, participate in an event, or have a relaxing place to hang out. The game should still have a solo path unless meaningful simultaneous co-play is central to the product's promise.

## Social loop types
- **Cooperative production:** friends produce or transport more effectively by coordinating roles. Check that solo players aren't rendered helpless.
- **Friendly competition:** leaderboards/records/races; require rules, fair skill comparisons and anti-cheat.
- **Spectatorship/status:** rare item is visible and interesting, but not disruptive or humiliating to others.
- **Trade/negotiation:** user-generated exchanges; server-authoritative ownership and reversibility rules prevent duping/scamming.
- **Co-creation:** builders perform for each other; creates endless soft content but needs tools and moderation.
- **World events:** people see the same change and share the story; consider event scaling on low-population servers.

## Natural invitation timing
A person just achieved something worth sharing, found a challenge requiring a partner, or unlocked a mini-game with a friend option. Prompt only where the inviter understands the value. Roblox's official invite APIs support customized invite text, recipients and optional LaunchData, plus a Friend Invite Reward System. Check eligibility with SocialService; don't spam the prompt at spawn or at every interaction.

## Referral rewards without manipulation
Rewards can encourage exploration, but should not pressure users into coercing friends. Make both inviter/invitee value truthful, moderate, and not a condition for basic progression. Limit repeated farming with server-authoritative validation, not just client counters. Avoid hidden conditions or rewards that push players into buying items.

## Community content calendar
**Weekly:** one piece of useful progress communication (build peek, patch fix, interesting player spotlight) and a feedback question tied to a decision. **Monthly:** one show-and-tell event or playtest if the community likes them; not compulsory. **Major update:** advance communication, creator previews, patch notes, event page, postmortem recap. Match pace to what you can actually ship.

## Separate feedback types
- **Bug reports:** reproducible steps, device, timestamp, impact, frequency, server ID if available.
- **Feature request:** desired outcome/problem, not automatically the user's suggested implementation.
- **Sentiment:** frustration, delight, boredom, confusion; ask what prompted it.
- **Behavioral evidence:** actual funnel/retention/economy differences; not a replacement for interviews.
- **Safety:** abuse/scam/content complaints; handle quickly and privately, under platform rules.

## Lapsed-player experience
Returning after weeks can be intimidating if prices/quests/maps changed. Design a soft 'what's new' entry: one meaningful new goal, a quick reminder of current progress, optional reorientation, no mandatory shopping pop-up. Personalized notifications (opted-in and 13+) can point to real progress or content. Segment lapsed from genuinely new users in campaigns; the two groups have different friction.

## Social analytics that matter
Intentional co-play days, percent of sessions with a friend, invitation prompt shown → invite sent → invite accepted → player completed first loop, new vs returning referral cohorts, trade satisfaction and safety incidents, participant time with vs without friends. Be cautious about causation: engaged users may be more likely to invite friends even if invites themselves did not cause their engagement.

## Manage without burnout
Set communication expectations, moderation roles, escalation paths and response windows. Community tools should respect user privacy and age rules. Publishing personal profiles, private messages, direct personal identifiers, or offering off-platform age-restricted services can create serious safety issues. For younger audiences, prefer platform-supported social tools and human moderation practices.


---

> **Original chapter:** [07_Deep_Research/09_ANALYTICS_GROWTH_DIAGNOSTICS.md](07_Deep_Research/09_ANALYTICS_GROWTH_DIAGNOSTICS.md)

# Growth analytics and experimentation: detecting what is wrong and what to fix
**Primary:** [Analytics overview](https://create.roblox.com/docs/production/analytics), [Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard), [Funnels](https://create.roblox.com/docs/production/analytics/funnel-events), [Acquisition](https://create.roblox.com/docs/production/analytics/acquisition), [Retention](https://create.roblox.com/docs/production/analytics/retention), [Experiments](https://create.roblox.com/docs/production/experiments), [Performance analytics](https://create.roblox.com/docs/production/analytics/performance).

## A metric is a question, not the goal of game design
**DAU** tells you how many distinct people play per day, not whether they're happy. **Session time** can be satisfying engagement or merely waiting/AFK. **Retention** shows return behavior, not the exact cause. **Revenue** can be positive without the economy being fair or sustainable. Combine metrics with observation and player explanations.

## Instrument a generic experience
Every game should have a clearly named first-session funnel that matches *its actual core loop*: `join_started → world_loaded → first_input → first_meaningful_action → first_outcome → first_reward_or_progress → loop_repeated → session_exit`.
For non-reward games, rename `reward_or_progress` to `first_storybeat` or `first_creation`. Add progression: `starter_goal_set → first_upgrade → next_area → first_advanced_action → midgame_milestone`. Add shop: `opened_shop → viewed_offer → attempted_purchase → receipt_confirmed` but avoid logging purchase outcomes incorrectly. Roblox's official funnel system uses AnalyticsService funnel APIs and user-friendly steps.

**Every event** should have: event_name, player identifier handled securely inside platform, timestamp, stage/zone, platform/device, version/build number, variant where applicable. Use standardized fields and avoid personally identifying/sensitive freeform data. Debounce duplicate transitions; test in a real published environment before believing reports.

## Key retention cohorts
D0 first play; D1 second-day return; D7 seventh-day return; D30 thirtieth-day return. Roblox reports cohort-based views and rolling windows; always check the dashboard's actual definition, denominator and timezone. D1 low often points toward weak introduction/promise or first engagement; D7 low may reflect progression depletion; D30 low may reflect long-term goal exhaustion, but these are hypotheses, not guaranteed diagnoses.

## Acquisition splits you need
Home recommendation vs Search vs Sponsored vs off-platform share links vs friends/social vs events; new vs recently active vs resurrected; mobile vs PC vs console; key language/region; first gameplay version; payer vs non-payer (for relevant outcomes). Never use blended average as proof a specific campaign worked when traffic composition changed.

## Core diagnostic trees
**Low acquisition:** check metadata relevance and creative play-through, source mix, eligibility and search. **High early exits:** instrument join/load/controls/action; observe novice recording; audit performance. **Low repeat:** check action variety, wait time, payoff pacing, perceived agency. **Low D1 despite good FTUE:** show visible next-session goal and returner experience; test two versions. **Low D7:** inspect progression stage distribution, mastery opportunities and freshness. **Monetization issues:** shop view-to-purchase funnel, willingness-to-pay interviews, offer trust, economy sinks, payer vs free retention. **Event failure:** compare actual participant cohorts, not just total DAU spike.

## A/B testing: distinguish causal evidence
Roblox Experiments currently supports in-game and matchmaking tests and requires active config keys; docs specify experiments lasting 14–60 days and minimum detectable effect estimates. **Small samples produce high uncertainty.** One weekend with 200 players may be enough for qualitative insight, not a reliable 1-point D1 uplift test. Predeclare primary metric and a harm guardrail. Avoid trying 20 changes simultaneously; seasonality and acquisition mix can confound before/after comparisons.

**Example test:** New tutorial A vs B. Primary: first meaningful loop completion rate. Secondary: early bounce, D1, mean session time. Guardrails: mobile performance, error and stuck-player rate. Mechanism: A invites immediate action; B starts with text screens. Interpretation: if A improves completion but lowers D1, examine longer-term player expectations instead of shipping unconditionally.

## Beware of survivorship and selection bias
A player who bought a pass may play more *because they were already more engaged*, not because the pass created engagement. Co-play correlates with retention but self-selection can matter. Paid traffic might appear low quality because targeting differs. An update DAU spike may be just extra ads. When assigning a cause, use randomized experiments when possible or compare carefully matched cohorts, alongside interviews.

## Practical seven-metric weekly scorecard
1. New unique players by acquisition source.
2. First-play bounce, split by device/source.
3. First-loop completion and median time-to-first-outcome.
4. Second-loop attempt and voluntary restart.
5. D1/D7 cohorts by version and source.
6. Social/co-play or feature engagement aligned with the actual fantasy.
7. Error/crash and payer trust indicators (purchase success, complaints) alongside contribution revenue.

Run a short written review: 'What moved?', 'Was it a cohort mix change?', 'What behavior explains the move?', 'Which test is smallest?', 'What is the stop condition?' Avoid building a giant dashboard with no decisions attached.

## Funnel mathematics, with a caveat
Suppose 1,000 entrants; 700 load; 420 act; 210 complete the first loop; 120 try a second; 40 return D1. Then step-wise conversion rates are 70%, 60%, 50%, ~57%, ~33% (return rate denominator matters). Total first-loop activation = 21% of entrants. These are **illustrative values only**. Distinguish conditional step rates from absolute rates. For an event that can be skipped or repeated, a simple linear funnel may misrepresent behavior.

## Data quality checklist
Versioned event schema; sample events checked by live session; no events duplicated on reconnect; single source of truth for currency/purchase outcomes; stage-specific funnel definitions; cohorts not mixing newly acquired with returners; timezone known; retention sample sizes visible; suppressed/small demographic groups not overinterpreted; platform outages and campaign dates annotated.


---

> **Original chapter:** [07_Deep_Research/10_ECONOMICS_ROI_ADS_AND_FORECASTING.md](07_Deep_Research/10_ECONOMICS_ROI_ADS_AND_FORECASTING.md)

# Game business math: acquisition economics, paid campaigns and lifetime value
**Primary sources:** [Roblox Ads Manager metrics](https://create.roblox.com/docs/production/promotion/ads-manager), [Roblox monetization analytics](https://create.roblox.com/docs/production/analytics/monetization), [Roblox economy balancing](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Roblox analytics](https://create.roblox.com/docs/production/analytics).

## Define the units before doing math
**Impression:** sponsored tile shown. **Click:** user clicks tile. **Play:** Roblox campaign-reported start of a session; not necessarily a new unique player. **New user:** distinct account first joining. **Activation:** a design-specific meaningful event (first full loop, first creation), not a platform-wide universal definition. **Retained user:** from a specific cohort returns within the selected retention convention. **Gross Robux spend:** Robux users spent on purchases. **Developer proceeds:** what developer earns after platform mechanics and applicable accounting; not necessarily equal to gross spend. **Cash proceeds:** conversion/out-of-pocket values where allowed. Keep them separate.

## Acquisition funnel formulas
- `CTR = clicks / impressions`
- `click_to_play = attributed_plays / clicks` (note attribution windows may differ)
- `PTR = plays / impressions` for chosen channel and platform-defined variant.
- `CPP = ad_spend / ad_attributed_plays` (Roblox Ads Manager directly reports CPP).
- `CPNU = ad_spend / paid_new_unique_players`, if available.
- `activation_rate = activated_new_players / new_players_with_observable_eligibility`.
- `CPA_activated = ad_spend / activated_new_players`.
- `payer_conversion = paying_users / eligible_unique_users`.
- `ARPDAU = revenue / DAU` for the appropriately defined currency/time window.
- `ARPPU = revenue / paying_users`.
- `D1 = cohort_users_who_return_on_D1 / eligible_D0_cohort`.
- `D7 = cohort_users_who_return_on_D7 / eligible_D0_cohort`.
- `ROAS = campaign_attributed_earnings_USD / campaign_spend_USD` (only after valid conversion; Roblox campaign value and attribution rules apply).
- `blended_CAC = total_acquisition_spend / acquired_unique_players` with a clear spend/source policy.

## LTV without magical multipliers
`Cohort observed value through day 30 = total net attributable developer contribution from an acquired cohort during D0–D30 / unique acquired users in the cohort`.
One can estimate longer periods, but uncertainty rises sharply for young games. Use observed time windows and label any modelled 'day 90 LTV' as projection. Do not treat anecdotal D1 as proof that a campaign will recover ad spend. You need assumptions for revenue by age of cohort, active days, conversion, expenses and changes in game design.

### Cash-flow sanity example (all fictional)
Imagine ad spend of **$30 USD** and 600 *new unique* players = **$0.05 CAC**. If cohort contribution after 30 days is **$0.03 per acquired player**, then total contribution = $18 and day-30 ROAS = **0.6**, meaning not recouped within 30 days. A further $0.02 projected would reach $30 (ROAS 1.0), but only if supported by evidence, not wishful thinking. For Roblox, convert appropriately and *never* value every Robux earned at an unverified or arbitrary USD exchange rate. Campaign objectives/reporting may include Creator Rewards and in-game ads, as documented, and exclude some subscription revenue.

## How to budget when you have no data
Stage 1: spend nothing or a very small capped test, recruit friends and relevant testers, instrument. Stage 2: limited acquisition experiment to estimate early bounce and activation. Stage 3: if activation, cohorts and integrity look healthy, increase in controlled steps with a cap you can afford to lose. Stage 4: compare actual source/creative cohorts, and stop if marginal cost of quality players exceeds conservative observed value. Don't borrow money expecting a 'viral spike'.

## Opportunity cost matters
A developer hour spent adding a monetization frame could instead fix a broken movement input or spawn an event. Rank tasks by expected player value and confidence, not simply estimated Robux revenue. ROI for your own time can be estimated as `incremental net value / (development hours × realistic opportunity cost)` but such figures are usually speculative until tested.

## Forecasting error bars
Run three scenarios: conservative (weak return), base (observed trajectory), optimistic (good but evidence-based). For each: cohort size, activated %, D1/D7, revenue by cohort age, player-acquisition cost, content-maintenance cost, platform fees/conversion, downside. Record assumption owner and evidence link. Update the forecast monthly rather than claiming guaranteed profit.

## Example sensitivity table (hypothetical, not benchmark)
| Metric | Case A | Case B | Why it matters |
|---|---:|---:|---|
| 1,000 paid-new users | 1,000 | 1,000 | Same acquisition volume |
| Cost per new user | $0.04 | $0.04 | Same budget = $40 |
| First-loop activation | 20% | 45% | Better experience reaches more players |
| D1 cohort return | 6% | 15% | Better early satisfaction / next-session pull |
| Day-30 contribution per paid user | $0.02 | $0.06 | Net value hypothesis |
| Total day-30 value | $20 | $60 | B has ROAS 1.5 before additional overhead |

The table does **not** imply doubling retention automatically triples earnings; values are freely chosen to teach decision discipline.

## Source-of-truth monetary ledger
Keep accounting fields: `date, ad_account, game, campaign, objective, credit_spend, fiat_spend, conversion_assumption, attributable_plays, new_users, activated_users, D1, D7, attribution_window, observed_cohort_proceeds, net_operating_cost, confidence, notes`.

**Never do this:** convert a Roblox ad cost in credits to a fake '$0.003 per Robux' without validating rate/timing. The Ads Manager UI and DevEx rules change; account for current rates, taxes/fees and the fact paid Robux/ad credits and earned Robux are not identical.


---

> **Original chapter:** [07_Deep_Research/11_BUILDING_A_GAME_PRODUCTION_QA.md](07_Deep_Research/11_BUILDING_A_GAME_PRODUCTION_QA.md)

# Building a game: production method, architecture, QA, publishing and release controls
**Primary:** [Roblox Prototyping](https://create.roblox.com/docs/production/game-design/prototyping), [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox), [Performance optimization](https://create.roblox.com/docs/performance-optimization), [Security tactics](https://create.roblox.com/docs/scripting/security/security-tactics), [Publishing games](https://create.roblox.com/docs/production/publishing/publish-games-and-places), [Rojo](https://github.com/rojo-rbx/rojo), [Wally](https://github.com/UpliftGames/wally), [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore).

## End-to-end stages
**Discovery:** audience, fantasy, competitor research, core-loop hypotheses, vertical-slice risk list.

**Preproduction:** paper/studio prototype to find fun; choose scope; select art language and device plan; design first-action onboarding; write a one-page GDD and objective acceptance criteria. Don't spec 30 systems before proving one.

**Vertical slice:** one genuinely playable loop, one reward/goal, one example upgrade, readable UX, reliable save state, clear failure/retry. Show externally and learn.

**Production:** expand data-driven content, durable economy, quests, social features, monetization, cross-device controls, localization, quality. Add runtime configs, analytics and test coverage before complexity compounds.

**Release candidate:** two full clean-room device playtests; save/load across servers; receipt idempotence; performance budgets, moderation compliance, metadata screenshots, marketing tracking, incident procedure.

**Launch:** small observable audience, monitor error/retention/funnels, prioritized hotfixes, increment distribution only when healthy.

**LiveOps:** operating cadence, economic safety, events, community feedback and growth experiments.

## Scope-control principles
- **One mechanic at a time:** know which design question the implementation answers.
- **Vertical slice before content volume:** 1 good item/tool/map before 100 clones.
- **Reusable data-driven systems:** define content in tables and templates; costly to update every individual prefab manually.
- **Performance as a design constraint:** mobile-friendly interactions and geometry from day one.
- **Source/logic ownership:** clearly distinguish code that lives on the server vs client, authored UI/asset instances, and feature flags.
- **Definition of done:** playable, instrumented, tested on relevant devices, failure paths, no data corruption, rollback documented.

## Client-server trust
Roblox explicitly warns that exploiters can trigger remotes and proximity prompts, alter local state and network ownership. The server must validate prices, distances, cooldowns, eligible items, ownership, trade outcomes, reward RNG, currency deltas and progression. Client is for interaction visuals and prediction, not final truth. Anti-exploit decisions should be threat-modelled per new feature.

**Purchases:** grants must handle repeated receipts safely, check ownership where appropriate, and preserve progress across disconnect/rejoin. Use careful session locking and data migration; ProfileStore is an available community library, not a substitute for actual design and tests.

**Live updates:** don't migrate persistent data with an ad-hoc script and no rollback; keep versioned data schema, test copies, recovery route and a support log.

## Player experience is affected by performance
Roblox documents performance through client FPS, client/server memory and join time; low mobile performance makes control feel less responsive. Test weak devices, not only a fast desktop. Watch first-join time, 30-minute memory accumulation, 60-FPS smoothness when feasible, NPC/server simulation cost, streaming and replication budget. Avoid designing an environment so asset-heavy that users leave before core action.

## Cross-platform QA matrix
| System | Phone | PC | Controller | Multi-player | Rejoin |
|---|---|---|---|---|---|
| First action | Touch target, camera | Mouse/key | Focus/glyph | Multiple spawns | Skip replay appropriately |
| Core action | No text-size overflow | Response timing | Bind/selection | Authoritative sync | State consistency |
| Inventory | Reachable taps | Drag/click | Focus order | Replication | Ownership persists |
| Save/economy | Intermittent connection | Standard | Standard | No dupes | No losses |
| Purchases | Overlay safe | Receipts | UI focus | No double-grants | Idempotent |
| Event | Can see timer | Full VFX | Interact | Server consistency | Missed/replayed reward |

## Regression smoke test for every update
Start with fresh player; complete first action; complete one full loop; buy/test upgrade; exit/rejoin; check saved state; simulate double claim; test lack of currency; check UI and cutscene precedence; check phone/PC/controller; check social interactions with two clients; verify config rollback; confirm basic analytics events occurred; observe error/server metrics. Keep this in a reusable test document, not in someone's memory.

## Studio/source workflow and libraries
- **Roblox Studio:** scene authoring and multiplayer device testing.
- **Rojo:** maps filesystem source to Roblox experience, compatible with VS Code/Git; particularly useful for AI-assisted code review and versioning.
- **Wally:** third-party dependency/package manager; audit pinned versions and licenses.
- **ProfileStore:** third-party session-locked player profile persistence, not for global leaderboards.
- **Git:** commit small testable diffs, avoid two agents overwriting same scripts; use rollback tags before risky data schema changes.
- **Roblox analytics / Experiments / Configs:** operational instrumentation and controlled releases.

## AI-assisted development workflow
Give coding agents a precise brief: current experience architecture, expected files/instances, input behavior, server authority, supported devices, scope exclusions, test cases, rollout flag, definition of done. Require a *before-state inventory* before major restructures. Ask for a focused change log, exact instances modified, migration risk, test results and unresolved issues. Evaluate actual Studio result, not optimistic status updates.

## Production risk register, prioritize by blast radius
Save corruption, paid purchase bugs, broken onboarding, console lockout, impossible progress state, crashing/slow join, unfair exploits, economy inflation, duplicated rewards, confusing UI, content-moderation violations, assets with wrong rights, runtime network incidents. Assign risk owner and rollback plan for every critical category.

## Launch gate: ship only when...
A stranger can complete the intended first loop; returning users keep progress; all advertised features exist; principal purchases work correctly; no known high-frequency stuck-state; supported devices are usable; baseline analytics is validated; game maturity/compliance completed; community support path exists; emergency rollback is possible; the team can monitor initial sessions and fix critical issues.


---

> **Original chapter:** [07_Deep_Research/12_AD_MONETIZATION_AND_FAIRNESS.md](07_Deep_Research/12_AD_MONETIZATION_AND_FAIRNESS.md)

# Monetization beyond Robux products: rewarded video, integrated ads and player trust
**Primary:** [Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads), [Ad integrations](https://create.roblox.com/docs/production/promotion/ad-integrations), [Monetization foundations](https://create.roblox.com/docs/production/game-design/monetization-foundations), [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Platform safety](https://create.roblox.com/docs/safety).

## Separate the models
**Gamepass:** one-time purchased benefit. **Developer product:** repeatable purchase; for rewarded video ads, Roblox explicitly requires the reward to be granted via an eligible developer product. **Subscription:** recurring benefit, requires sustained value. **Season pass:** timed, task-based free/premium progression. **Rewarded advertising:** player opts to watch a video to receive a clearly named reward. **Brand integration:** compensated brand placement/promotion, with specific platform disclosure and moderation rules.

## Rewarded video ad facts (2026 docs, eligibility changes possible)
- Ad duration roughly **6–30 seconds**, click-to-play opt-in; safe placement at natural pauses.
- Reward must be specific, meaningful, available via developer product, and **not randomized**; never promise Robux, never block required progression behind ad viewing.
- Official docs recommend benefits comparable in value to roughly **3–10 Robux**, not a revenue guarantee or mandatory price.
- Publisher: age 13+, ID verification, 2FA, good standing. Game: public/unrestricted, approved maturity questionnaire, and roughly **2,000 unique visitors per month**, among other eligibility rules.
- Ad serving varies by region/eligibility; client should check availability near the moment of showing an offer; server should grant valid receipt-based rewards.
- Metrics include ad opportunities, requested/filled, impressions, rewards, fill rate, EPM and opt-in; compare placements carefully.
- Show ads only to eligible users and observe PolicyService/Roblox restrictions; Roblox documentation says video ads only for 13+.

## Rewarded ad design that does not destroy retention
Good context: after finishing a level, a *voluntary* bonus supplies one additional attempt, cosmetic item or small resource grant. Bad context: surprise full-screen ad while being chased; character dies during video; random reward with hidden probabilities; gameplay locked behind ad view; broken completion grants. The player must know reward and conditions beforehand, and receive it after completion.

## Brand and immersive integrations
Custom sponsored content, brand portals and off-platform product placements can count as advertising even if they are creative in-world assets. Roblox's ad integrations page requires registration, labelling, review and standards compliance for applicable integrations. A brand asking you to add a billboard is not automatically exempt from disclosure. Check all platform policy and legal requirements before publishing.

## Monetization as economic design
The goal should be a voluntary value exchange. Monetizable benefits include cosmetics, capacity, personalization and convenience where appropriate. Avoid an early mandatory paywall that destroys the fantasy for free players; avoid presenting a price only after deliberately making the game unplayable. Measure post-purchase retention and complaints, not just conversion.

## Fair RNG
Random reward tables affect perceived fairness, session pacing, economy and monetization. Distinguish optional non-monetized random drops, directly bought random products and rewards from ads. Platform policy may restrict paid random items by age/location; verify current PolicyService and disclosure requirements. Rewarded video ad rewards **cannot be randomized** under Roblox's documented format.

## Economic impact of in-game ad rewards
Let `eligible_viewers × ads_per_viewer × reward_amount` approximate maximum generated currency. Compare this to normal earnings and intended price pacing; add sinks or smaller grants if the event drives inflation. If users are running videos instead of playing because rewards dominate, you're training people away from the actual core loop.

## A/B rollout and ethics
Test in small controlled groups where supported. Guardrails: D1/D7, negative feedback, average actual active engagement, payer conversion, reward errors, crashes. Monitor whether ads are offered equally appropriately; no misleading opt-in or false urgency. Test *value and placement* before scaling impression count.

## Rewards opportunity matrix
| Natural break | Possible ad reward | Why it might fit | Risk |
|---|---|---|---|
| Between levels | One replay token | Lets players retry skill game | Can trivialize challenge if overgranted |
| In crafting lobby | Fixed batch of materials | Clear value | Inflation, repeated farming |
| After building | Cosmetic paint | Encourages expression | Inappropriate as forced unlock |
| After a tough encounter | Small fixed booster | Eases frustration | Players feel pressured to watch |
| During fast combat | None | Avoid game disruption | Unexpected ad can create loss |

## Monetization health dashboard
Paying new users; payer conversion; spending per payer; free-player D1/D7; returning payer D1/D7; purchase funnel drop-off; refund/complaint sentiment; paid reward economy output; ad opt-in and completion; item sales by level; effective contribution (not raw gross spend). Correlations require interpretation. High spend by a tiny frustrated cohort is not a healthy long-term outcome.


---

> **Original chapter:** [07_Deep_Research/13_PLAYER_MOTIVATION_AND_PLAYTESTING.md](07_Deep_Research/13_PLAYER_MOTIVATION_AND_PLAYTESTING.md)

# The science and practice of enjoyable gameplay: player needs, variation and playtests
**Evidence:** [MDA](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/), [PENS](https://selfdeterminationtheory.org/player-experience-of-needs-satisfaction-pens/), [PENS/GEQ scale validation](https://doi.org/10.1016/j.ijhcs.2018.05.003), [Roblox prototyping](https://create.roblox.com/docs/production/game-design/prototyping), [Roblox core loops](https://create.roblox.com/docs/production/game-design/core-loops), [Sakurai game design channel](https://www.youtube.com/@sora_sakurai_en).

## One emotion, one action, one challenge
Define the primary emotion: triumph, suspense, absurdity, serenity, curiosity, pride, teamwork, creativity. For that experience list the observable player action, the changing world state, the tension point, and the feedback that confirms an outcome. MDA's insight is that code doesn't directly deliver emotion; it permits dynamics players experience as emotional outcomes. Example: a tight chase is not 'NPC follow()'; it requires fair pursuit, readability, meaningful escape paths and a clear near-miss.

## Player need test, not a fake 'dopamine' formula
**Competence:** controls responsive; objectives legible; failure causal; skill can improve. **Autonomy:** meaningful strategy/goals; multiple plausible routes or expressive decisions where genre calls for them. **Relatedness:** shared achievement and recognizable identity. Need satisfaction research is evidence of motivation and enjoyment, not proof that one exact reward schedule guarantees 'dopamine' or virality. Designers should not frame coercive engagement as a scientific necessity.

## Variable rewards vs meaningful uncertainty
Random rarity can create anticipation, but is only one form of variety. Alternatives: skill result, route outcome, social choice, opponent behavior, crafting combinatorics, creation showcase, procedurally rearranged obstacles, challenges to personal best. A game that is nothing but an expensive random reveal may sustain some collectors and bore players seeking agency. **Ask: if you remove the rare reward, can the player still enjoy the action?** This is a useful hypothesis test, not a law: incremental and pure-gacha audiences sometimes enjoy accumulation primarily.

## First-session affordances
The first affordance should read with little text: glowing interactable, obvious motion, a nearby safe first action, feedback after correct attempt. Stage additional teaching at points of need. A huge tutorial obscures the fantasy and hurts early play. Use progressively disclosed complexity for RPGs and creators, where 30-second comprehension of *all systems* is unrealistic.

## The 10-loop diary
With tester consent, record loops 1–10 and mark: time to beginning, action duration, involuntary waiting, meaningful choice, difficulty, clarity of consequence, visible reward/progression, emotional reaction, next voluntary attempt. Classify one of four failure causes: *never understood*, *understood but boring*, *had fun but exhausted novelty*, or *fun but blocked by bugs/performance*. These require different fixes.

## Playtest facilitation: do less talking
Tell players: 'Play as if I am not here. Please say what you expected and what surprised you. There are no right answers.' Avoid explaining objectives mid-test. Ask neutral questions: 'What do you think you can do here?', 'What happened?', 'Why did you choose that?', 'What would you try next?', 'Would you return tomorrow, and for what?' Don't ask 'Wasn't that cool?' or 'Should I add 100 new eggs?'. Observe actual behavior and record exact moments of uncertainty.

## Test across 3 cohorts
**Total novice:** doesn't know genre/UI conventions. **Genre player:** knows the loop but not the game. **Returning player:** has unlocked content and knows how to win. These players can disagree correctly. A veteran may crave speed while a beginner wants clarity; solve by paced disclosure or optional skip, not by treating one cohort as definitive.

## Playtest-to-decision worksheet
For every observed problem capture: user segment, reproducible timestamp, expected action, observed action, probable design cause, alternative hypotheses, smallest intervention, owner, test method, confidence. Prioritize **frequency × severity × confidence × expected cost**. A spectacular edge-case video bug may be less urgent than a silent common confusion affecting half of first-session testers.

## When simplicity wins
A cozy idle game may deliberately avoid high cognitive load; a pet collector may derive joy from anticipation and display; a roleplay sandbox may depend mostly on player-authored stories. Adding complex tactical choices because a designer read 'gameplay needs decisions' can hurt target audience. Evaluate an idea relative to its chosen emotional promise.

## Why polish still matters
Animations, camera, sound, UI, latency and physics are often *part of the action-to-feedback loop*. A tackle that should feel powerful but triggers 0.5 seconds late is design broken by execution. Distinguish decorative polish (shiny menus) from experiential polish (controls, readable threat, timely payoff). The latter is not optional even in a greybox.


---

> **Original chapter:** [07_Deep_Research/14_LEGAL_SAFETY_POLICY_AND_TRUST.md](07_Deep_Research/14_LEGAL_SAFETY_POLICY_AND_TRUST.md)

# Trust, advertising disclosures, moderation, IP, age and platform policy
**Primary:** [Roblox ad integrations](https://create.roblox.com/docs/production/promotion/ad-integrations), [Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads), [Roblox safety](https://create.roblox.com/docs/safety), [Roblox experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications), [FTC influencer guide](https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers), [Roblox discovery policy](https://create.roblox.com/docs/discovery). This is practical design guidance, not legal advice.

## Compliance is part of game design
A misleading ad, stolen title art, exploit-vulnerable currency, unmoderated user-generated text or inappropriate off-platform outreach can harm players, trigger moderation and destroy the business. Plan policy before launching ads, influencers, contests or random rewards.

## Key principles
- **Don't deceive:** never promise Robux, real cash or content that isn't in the game. A title/thumbnail must correspond to actual gameplay.
- **Disclose paid promotions:** compensated in-game brand assets must follow Roblox ad integration review/registration and labelling requirements. Paid creator posts must clearly state sponsorship under applicable platform/legal rules. In the U.S., FTC guidance covers free perks and non-cash compensation.
- **Age/geo eligibility:** Roblox provides PolicyService for region and age-specific restrictions, including ad eligibility, external links and paid random items. Use supported APIs and current policy for actual account-level rules.
- **Don't coerce:** rewarded videos are voluntary, may not block progression, and reward claims must be accurate and non-random.
- **Protect privacy:** avoid collecting children's off-platform contact details, birthdates, real addresses or messages as marketing leads. Follow Roblox community and age rules.
- **Respect IP:** copied competitor art/code/assets, unlicensed music, logos of real teams/players/brands or cloned thumbnails may expose you to takedowns. Use your own or properly licensed assets.
- **Secure the economy:** server-authoritative validation for currency, grants, premium entitlements, trading and progress. Don't expose exploit methods or prize-manipulation features.
- **Moderate communities:** contests and UGC need reporting/escalation policies; avoid encouraging harassment or targeted griefing.

## Giveaways and competitions
Write eligibility, rewards, exact dates, selection method, regional limitations and rules clearly. Do not imply an ordinary Robux or cash giveaway is endorsed by Roblox. Be especially careful with prizes tied to spending, random chance, sweepstakes or off-platform sharing because the legal and platform consequences vary. Safer alternatives: transparent skill events, cosmetic participation rewards, or in-game achievement recognition.

## Influencer campaign checklist
Material relationship disclosed in the video/post itself; deliverables and usage rights confirmed; truthful claims; trackable link; no fake view guarantees; no undisclosed pay-for-positive-review condition; creator audience appropriate; in-game reward not misleading; rules and creator agreements recorded.

## Crisis response
If a monetization grant fails, stop the offer, preserve receipts/logs, repair idempotency, make affected players whole where verified, post a clear message, and test before resuming. If a suspicious exploit corrupts economy, disable vulnerable feature via flag, preserve server evidence, hotfix validation and audit persistent profiles. If ad artwork violates policy, stop spend and replace with compliant creative, not a disguised duplicate.

## Review often
The Roblox policies, age-checking and advertising tools evolve. This is a snapshot from October 2026, not a permanent eligibility document. Before a paid launch, re-read the official linked policies rather than relying on saved numeric thresholds.


---

> **Original chapter:** [07_Deep_Research/15_RESEARCH_AND_CASE_STUDY_ENGINE.md](07_Deep_Research/15_RESEARCH_AND_CASE_STUDY_ENGINE.md)

# The research engine: studying videos, competitors, marketing and LiveOps without being fooled
**Use:** repeatable process for any genre. Sources: [Roblox official design index](https://create.roblox.com/docs/production/game-design), [GDC talks index](https://gdconf.com/), [Game Maker's Toolkit](https://gamemakerstoolkit.com/), [How To Market A Game talks](https://howtomarketagame.com/talks-and-appearances/), [Tizzy channel](https://www.youtube.com/@TizzyRBLX12/videos), [MDA paper](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/).

## Tiered evidence
**A: platform primary** current Roblox Creator Hub or official policy, best for what functionality/rules exist. **B: peer-reviewed** game psychology/UX research, useful for mechanism but context-dependent. **C: direct practitioner talk** first-person account, valuable but biased and often hard to reproduce. **D: independently observed** timestamped gameplay, direct stats with date/source. **E: aggregator/commentary** secondary synthesis, useful lead but verify. **H: hypothesis** our idea awaiting experiments. Never label a speaker's public self-reported income as audited fact, and never label linked YouTube captions as personally watched if only summary/access exists.

## How to analyze a tutorial/video transcript deeply
1. Catalog URL, speaker, exact title, upload date, video duration, transcript access type (official captions / machine-generated / summarized / unavailable).
2. Extract each **claim** with its context (e.g. 'long tutorials reduce FTUE conversion').
3. Classify it: platform fact, psychological theory, observed case, creator anecdote, hypothesis, sales pitch, out-of-date.
4. Identify proposed **mechanism** (why it should cause the outcome).
5. Record **conditions/exceptions** (which genres, audience segments, devices, social settings).
6. Find corroboration/contradiction in Roblox docs, research papers, different creators and your own tests.
7. Translate to one actionable test: intervention, success metric, downside guardrail, falsification.
8. Do not redistribute full copyrighted transcripts without permission; store links plus original analytical notes.

## 10-question game case-study template
Who is it for? What fantasy is promised? What is the 0–30s experience? What verb is repeated? What makes repeated attempts different? What resources enter/exit? Why return tomorrow? Why invite friends? What monetization changes player decisions? How does its marketing promise connect to gameplay? Then list 3 strengths, 3 weaknesses and 3 hypotheses worth prototyping.

## 8-question LiveOps case study
What changed? Why was change needed? How much reusable content? What audience? How was event surfaced? What economy risks? What changed in player behavior? Did post-event retention persist beyond acquisition spike? If performance data isn't public, label 'unknown' rather than inventing improvements.

## 8-question marketing case study
Who was targeted? What creative promised? Which distribution channel? What source-qualified traffic arrived? What early bounce/activation occurred? Did players return? What did campaign cost (confirmed, not rumor)? Did it improve incremental developer contribution? Which result could be selection or seasonality bias?

## Library extension protocol
**Every new video/article/game** earns a record: stable source URL, accessed_at, publisher/creator, topic, evidence category, two-sentence original summary, claim(s), limitations, generalizable design rule, exception, experiment, relation to other indexed entries, freshness recheck date. Duplicate entries should point to the canonical record. Archive a quarterly changelog for Roblox changes to ad objectives, attribution, discovery, rewarded videos and notifications.

## A curriculum outside Tizzy
**Design theory:** Robin Hunicke / MDA; Raph Koster's *A Theory of Fun*; Mark Brown / GMTK; Masahiro Sakurai; design director talks at GDC. **Player psychology:** PENS research and validated surveys. **Practical Roblox:** official Core Loops / Prototyping / Onboarding / Analytics. **User acquisition:** Creator Hub Ads Manager and Discovery; Chris Zukowski for broad marketing methodology (do not blindly transpose Steam tactics). **Live services:** Roblox LiveOps planning / content updates / economy design. **Production:** official performance, security, publishing; Rojo, Wally, ProfileStore. **Feedback:** qualitative playtests, funnel cohort analytics and controlled experiments.

## Research anti-patterns
Never confuse confident speaking with evidence; selectively quote successful creators; assume a '7 secrets' video is an algorithm specification; treat a screenshot of estimated Robux as audited earnings; generalize a teen audience's playtime to all games; apply 2023 ads tutorials to 2026 without checking current tools; copy full scripts/asset IDs without permission; or use a single game to prove causality.

## Monthly knowledge review
Choose two high-stakes claims from the library. Check current Roblox docs for policy/product changes. Play two current games yourself and record what they *actually* do. Compare one pair of opposing design views. Run one new design or creative hypothesis test. Update source ledger with result, date, confidence and what would change your mind.


---

> **Original chapter:** [07_Deep_Research/16_2026_PLATFORM_UPDATES_THAT_CHANGE_STRATEGY.md](07_Deep_Research/16_2026_PLATFORM_UPDATES_THAT_CHANGE_STRATEGY.md)

# 2026 platform details that materially change strategy: check these first
**Verified as documented October 15, 2026; platform may change.** This file resolves frequently confused claims from older Roblox guru videos.

## 1. Home thumbnail personalization is a separate system from ad creatives
[Official Roblox Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails) says activating **2–5 Home Page thumbnails** triggers thumbnail personalization, which learns which image is strongest for different recommendation audiences on the Home page. It does not simply choose one globally. Dashboard reports Home impressions, qualified plays, qualified play-through rate and winning segment. Roblox reports that in a test the feature produced an average +8.5% improvement in qualified PTR; this is **Roblox's aggregate test claim, not a forecast for your game**. They recommend retaining multiple active thumbnails and testing new ideas at major updates.

In contrast [Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager) allows up to **10 distinct sponsored creative thumbnails per campaign**. The two mechanisms should not be described as one A/B test or configured the same way. **Research action:** compare *Home thumbnail personalized QPTR* separately from *Sponsored campaign CTR / CPP / downstream activation*. Neither alone proves retention.

## 2. Creator Rewards replaced old Engagement-Based Payouts
[Creator Rewards](https://create.roblox.com/docs/creator-rewards) describes Daily Engagement and Audience Expansion reward types, including detailed eligibility and a 60-day holding period. [Deprecated Engagement-Based Payouts](https://create.roblox.com/docs/production/monetization/engagement-based-payouts) says the old program was replaced effective **July 24, 2025**. Do not advise 'Premium Payout farming' based on old tutorials. Current program rules may depend on active spenders, minimum time and audience definition; review latest framework before forecasting revenue. [Monetize Your Games](https://create.roblox.com/docs/monetize-experiences) and the Monetization dashboard provide current alternatives.

## 3. Roblox explicitly separates paid and organic ranking signals
[Discovery FAQ](https://create.roblox.com/docs/discovery-faq): engagement/retention/monetization from ad-acquired users do **not** directly enter Recommended For You ranking signals. Paid sources can help retrieval/discovery, but organic Home recommendation cohort performance controls organic ranking. A high budget does not buy a pass on a weak first loop.

## 4. New-game recommendations can begin immediately
The same [Discovery FAQ](https://create.roblox.com/docs/discovery-faq) says new games don't wait 28 days before consideration. Signals start from first-session PTR and bounce, then gradually include later play days. Don't wait for a mythical '30-day unlock'; equally, don't promise instant wide distribution because a few friends enjoyed the beta.

## 5. Sponsored goals and reporting evolved
[Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager) currently names **Plays**, **Earnings (limited)** and **Engagement** objectives, with automated bidding, tailored audiences and detailed attribution; plays/earnings data can lag up to 48 hours, with accrual windows reaching 30 days. Older guides discussing exclusively CPM-bidding or obsolete 'user ads' should be reverified.

## 6. Analytics supports configs and deliberate experiments
[Experiments](https://create.roblox.com/docs/production/experiments) supports controlled tests with declared metrics, typically lasting 14–60 days, and [Configs](https://create.roblox.com/docs/production/configs) supports staged changes, targeted variants and live value updates. Don't change prices, balance and tutorial independently during one uncontrolled ad test then attribute the outcome solely to the thumbnail.

## 7. Events can be a legitimate distribution surface
[Experience events](https://create.roblox.com/docs/production/promotion/experience-events) provides public detail pages, RSVP/notifications, update announcements, event attribution, and selected off-platform featuring. The doc lists specific event limit and featuring eligibility details that can change. Make events worth attending, not empty countdowns.

## 8. Rewarded videos have strict rules
[Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads) has creator/experience eligibility conditions, opt-in requirements, fixed rewards via developer products, no random rewarded item, no forced progression, 13+ ad eligibility and reporting by placement. These are not generic unrestricted ad popups.

## 9. Creator-earnings headlines are not a typical creator's income
[Roblox platform monetization page](https://create.roblox.com/docs/monetize) highlights success of top creators, but this is a highly selected group. Do not use top-1,000 means or viral YouTuber screenshots to forecast a new developer's income. Use your cohort proceeds and actual campaign costs.

## Practical implication
Prioritize truthful creative → meaningful first action → low bounce → repeat enjoyment → returning cohorts → social repeatability → sustainable content and monetization. Use Home personalization, paid ads, events, Creator Rewards and content creators as *multipliers*, not substitutions for gameplay.

## 10. August 2026: reported real-time alerts, conditional configs and a practical Uplift Games case
[Roblox official August 24, 2026 article](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform) describes real-time performance alerts, experiment early-warning guardrails, improved segmentation and conditional configs. In a first-party interview, Adopt Me! developers described testing trading-matchmaking variables, discovering that friend-currency incentives encouraged spam, and catching a technical error with fish rendering during an event using crash/frame-rate signals. **Transfer lesson:** all design incentives can be gamed; instrument guardrails and preserve rollback. This is a real first-party-reported studio case, not an independently audited experiment. See `19_EVIDENCE_BACKED_ROBLOX_CASE_STUDIES.md`.


---

> **Original chapter:** [07_Deep_Research/17_BENCHMARKS_CAUSALITY_AND_GAME_SUCCESS_MYTHS.md](07_Deep_Research/17_BENCHMARKS_CAUSALITY_AND_GAME_SUCCESS_MYTHS.md)

# Benchmarks, causality and game-success myths: how to avoid fooling yourself
**Research as of 2026-10-15.** Sources: [Roblox Analytics](https://create.roblox.com/docs/production/analytics), [Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard), [Roblox Retention](https://create.roblox.com/docs/production/analytics/retention), [Roblox Discovery FAQ](https://create.roblox.com/docs/discovery-faq), [GameAnalytics 2026 gaming benchmarks](https://www.gameanalytics.com/reports/2026-mobile-pc-gaming-benchmarks), [Roblox Prototyping](https://create.roblox.com/docs/production/game-design/prototyping).

## Important distinction: benchmarks are not promises
In its 2026 report, GameAnalytics analyzed thousands of non-Roblox mobile games and gives an overall mobile median around 22% D1, slightly below 4% D7, and 0.7–0.8% D30. It describes a sample of more than 16,000 mobile games. This is **not** a Roblox genre benchmark, not a target for our projects, not a claim about a typical Roblox player's behavior, and not the same as the Roblox Creator Dashboard cohort methodology. A competitive multiplayer Roblox game's audience, device composition, session definitions, content cadence and social graph are different from hypercasual mobile games. A statistic is meaningless without the denominator, cohort, genre, geography, observation window, and acquisition source.

Better comparison order: **(1) your own previous cohort, (2) Roblox Creator Dashboard *similar games* benchmarks, (3) a matched competitor or genre case with documented sampling, (4) adjacent-platform reports for broad direction only**. Roblox says similar-games benchmark scorecards are available with at least 100 DAU and show 50th–90th percentile bands. Verify present eligibility. You cannot legitimately claim to know another specific Roblox game's D1 retention solely from its public CCU and like ratio.

## Cohorts and metrics commonly misinterpreted
**D1 ≠ first-day session length.** Roblox's retention report groups users by first-play date and measures if they return on subsequent days. If someone stays for 50 minutes once and never returns, they may improve initial engagement but are *not* retained D1. Always check the precise dashboard label/definition rather than assuming D1 means exactly 24 hours from join.

**DAU ≠ CCU.** Daily unique users versus concurrent users online at a moment. A flashy event can spike CCU briefly without meaningful daily retention. A game with long sessions can have higher CCU than another with equal DAU. Neither number alone establishes quality.

**Ad impressions ≠ game impressions ≠ plays ≠ unique users.** Each funnel step has its own denominator and attribution. A player can return several times, creating multiple sessions. Qualified play-through is not raw CTR, and thumbnail personalization optimizes qualified outcomes rather than mere curiosity clicks.

**ARPPU ≠ ARPDAU ≠ LTV.** Average revenue per payer, per daily active user, and cumulative user value across a defined horizon are different measures. Developer financial value is not identical to gross Robux spend or ad spend in credits.

**Payer conversion ≠ ethical quality.** A conversion lift that co-occurs with more buyer regret, complaints, or churn may be a long-term loss. Reputation and fair progression matter.

## Six common causal traps
### 1. Survivorship bias
You see a wildly successful tycoon with 10 rebirth tiers; you don't see hundreds of failures that used the same tiers. The evidence is that successful games *can* use that mechanic, not that the mechanic *caused* success. Better approach: look for contrasting games where the mechanic is present and absent, then test the mechanism itself.

### 2. Concurrent changes
A new thumbnail, new event, cheaper starter pack and huge ad campaign all launch on Friday. D1 rises. You cannot confidently say which change caused it. Use rollout stages, experiment assignments, comparable cohorts and a change log. If segmentation impossible, say 'associated with,' not 'caused.'

### 3. Wrong population
A video ad brings thrill-seeking viewers into a slow relaxing builder; the game appears to have terrible activation. This may be a mismatch between *the creative's promise* and *the intended audience*, not necessarily a universally bad game. Look at organic, paid, referrals and returning cohorts separately.

### 4. Novelty spike
A new collectible makes people return for 24 hours. The effect collapses by day 7. Evaluate matched cohorts and the baseline core loop after rewards have been claimed; short-term activity can mask underlying fatigue.

### 5. Volume illusion
One campaign spends ten times more and produces ten times more plays: not evidence that its creative is better. Compare per-impression conversion, cost per activated user, D1/D7 and incremental revenue in matching windows.

### 6. Dashboard definitions drift
Metric definitions, ad attribution, dashboard eligibility and Roblox discovery architecture change. Keep a dated source register and write the precise metric definition used at time of analysis. A video from 2023 might use the right words but the wrong system.

## Diagnose the shape, not just the level
| Symptom | Likely categories to inspect | Fastest next evidence |
|---|---|---|
| Low Home impressions | audience match, insufficient organic evidence, market competition | source mix, relevant cohorts, metadata consistency |
| High impressions, poor PTR | icon/title/thumbnail lack clarity or relevance | 2–5 truthful Home thumbnail variants and qPTR |
| Good PTR, awful first-play bounce | misleading promise, join/performance bug, first action unclear | first-session video + 0–30 second funnel |
| Good 1st loop, low second loop | no next goal, repetition fatigue, low reward value | replay interview and return-loop funnel |
| Decent D1, weak D7 | shallow progression, no social, no midterm goals, content exhaustion | D1 vs D7 cohorts; segment by progression reached |
| Revenue up, sentiment down | coercion/paywall/trust issue, economy imbalance | refund/complaint topics; non-payer usability |
| CCU spikes after update, then collapses | event novelty, notification-driven visit without durable value | event versus baseline cohorts, event completion and repeat |

## A sample field diagnosis, explicitly hypothetical
A game receives 100,000 Home impressions, 5,000 detail/play starts, 4,000 successful joins, 2,000 first actions, 1,100 complete the loop, 250 start a second run, and 180 return D1. The right questions differ by step: why did 1,000 starts fail to become successful joins (device joins, errors, loading)? Why did 2,000 joiners never do the first action (clarity, pacing, network)? What did 850 loop-completers dislike about repeating (depth, next goal, length)? Is D1=180/4,000, or does the dashboard define a different valid acquired-user denominator? The sample numbers *only* illustrate analysis, not realistic game performance.

## A/B testing isn't magic
Randomization creates the potential for causal inference, but only with sufficient sample, correct assignment, stable measurement and no systematic spillover. In social multiplayer experiences, teammates in different experiments can interact and contaminate treatments. Returning players may remember old UIs. Event timing can alter audience. Check concurrent players' treatment states and server assignment. For a small audience, do rapid qualitative studies and simple observational funnels rather than declaring a statistically significant win from 40 plays.

## Seven claims we should refuse without evidence
- 'Roblox pushes every new game for 28 days.' Official FAQ says there is no required 28-day wait.
- 'Spending Robux on ads directly improves RFY organic ranking.' Ads can help retrieval/discovery consideration, but ad-acquired behavior is excluded from organic RFY ranking signals.
- 'A bright icon guarantees clicks.' Contrast improves legibility; proposition/audience fit still decides quality and qualified play-through.
- 'A 30-minute average session is proof the game is fun.' AFK, social idle, and an unskippable grind may inflate time while frustrating players.
- 'Player count proves the design is good.' Distribution, influencer attention, budgets and temporary events are confounders.
- 'More updates always improve retention.' Buggy, irrelevant or economy-breaking updates can actively harm the experience.
- 'If my loop is good, marketing isn't needed.' Even high-quality games require an effective promise, audience matching and discovery.

## Research worksheet: make any claim falsifiable
`Claim → target audience → evidence source/date → measurement definition → alternative explanations → low-cost test → minimum useful improvement → safety/trust guardrail → interpretation → next action`.

**Rule:** Describe data as data, creator opinion as opinion, and a design hypothesis as a hypothesis. Never convert a correlation into guaranteed growth advice.


---

> **Original chapter:** [07_Deep_Research/18_NON_TIZZY_VIDEO_RESEARCH_PROGRAM.md](07_Deep_Research/18_NON_TIZZY_VIDEO_RESEARCH_PROGRAM.md)

# Beyond Tizzy: a reusable video and research curriculum for game creators
**Status:** Curated source index and structured research exercises. These creators/videos are **not presented as comprehensively transcript-analyzed**. Confirm URLs/titles and use the original material when making a precise attribution. Sources: [Roblox Creator Hub game-design index](https://create.roblox.com/docs/production/game-design), [GMTK](https://gamemakerstoolkit.com/), [GDC](https://www.youtube.com/@Gdconf), [Masahiro Sakurai](https://www.youtube.com/@sora_sakurai_en), [How to Market a Game](https://howtomarketagame.com/).

## Why study more than one design guru
Tizzy excels at commercially simple Roblox loop observation and iteration. But a transferable skill set also needs formal systems thinking, pacing, tutorials, game feel, UX, economy balancing, qualitative research, marketing, attribution, production constraints and honest postmortems. These disciplines often disagree; the disagreement is useful when it generates a testable question instead of a copied formula.

## Curriculum A: The mechanics behind fun
1. [Roblox: Core loops (official video)](https://www.youtube.com/watch?v=gkFKF9A-snY) — map interaction, repeated loop and progression engine. Exercise: diagram one existing game with arrows and write its smallest repeated action.
2. [Game Maker's Toolkit: How Games Use Feedback Loops](https://www.youtube.com/watch?v=H4kbJObhcHw) — positive reinforcement and balancing forces. Exercise: identify one snowballing and one stabilizing system in your economy.
3. [GMTK: How to Keep Players Engaged (Without Being Evil)](https://www.youtube.com/watch?v=hbzGO_Qonu0) — motivation, clear goals, anticipation and avoiding manipulative overreliance on habit. Exercise: remove daily prizes and see if players still voluntarily repeat.
4. [MDA original paper](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/) — mechanics yield dynamics yield experiences. Exercise: design backwards from the emotion 'I pulled off a clever comeback'.
5. [The Art of Game Design: A Book of Lenses](https://www.schellgames.com/art-of-game-design) — question-driven design rather than following a formula. Exercise: ask what problem your mechanic actually solves.

## Curriculum B: Teaching, accessibility and first play
1. [Roblox: Onboarding techniques](https://www.youtube.com/watch?v=dXqZC4x2Vn8) and [official onboarding docs](https://create.roblox.com/docs/production/game-design/onboarding) — demonstrate, don't bury players in panels.
2. [GMTK: Super Mario 3D World's Four-Step Level Design](https://www.youtube.com/watch?v=dBmIkEvEBtA) — introduce, deepen, twist, test one mechanic. Exercise: draft three escalating challenges without introducing new controls.
3. [Razbuten: What Games Are Like for Someone Who Doesn't Play Games](https://www.youtube.com/watch?v=ax7f3JZJHSw) — observe hidden expertise assumptions.
4. [Roblox: Greyboxing](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment) — verify navigation, scale and risk with temporary assets.
5. [Roblox: Prototyping](https://create.roblox.com/docs/production/game-design/prototyping) — paper vs Studio prototype and why early iteration saves months.

## Curriculum C: Systems, economies and progression
1. [GDC: Magic: The Gathering, 20 Years, 20 Lessons](https://www.youtube.com/watch?v=QHHg99hwQGY) — player psychology, complexity, lessons from iteration; transfer principles rather than borrowing trading-card specifics.
2. [Roblox: Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies) — sources, sinks, scarcity, pacing and historical cohorts.
3. [Roblox: Quest design](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design) — meaningful objectives that channel people through existing loops, not endless chores.
4. [Roblox: Season pass design](https://create.roblox.com/docs/production/game-design/season-pass-design) — measure content affordability, accessibility and rewards.
5. [Masahiro Sakurai: Creating Games](https://www.youtube.com/@sora_sakurai_en) — short first-person lessons on controls, clarity, feedback, player comfort, design tradeoffs. Choose a relevant upload by its actual title and record the lesson; don't assume the channel's entire catalog was reviewed.

## Curriculum D: Marketing, creator partnerships and discovery
1. [Roblox: Discovery and RFY](https://create.roblox.com/docs/discovery) — separate retrieval from ranking and differentiate organic from paid user engagement.
2. [Roblox: Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager) — learn ad credits, campaign objectives, attribution, pause/scale.
3. [Roblox: Acquisition Analytics](https://create.roblox.com/docs/production/analytics/acquisition) — share links, cohorts, campaign source diagnosis.
4. [Roblox: Home thumbnail personalization](https://create.roblox.com/docs/production/publishing/thumbnails) — test 2–5 relevant truthful variants for qualified play-through.
5. [How To Market A Game](https://howtomarketagame.com/) — indie studio positioning, pitch clarity and launch sequencing. **Transfer principles, not Steam-specific wishlisting/conversion mechanics**, to Roblox.
6. [FTC: influencer disclosures](https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers) — disclosure requirements where promotions are paid or otherwise materially incentivized; local rules may differ.

## Curriculum E: Running games, retaining players and managing production
1. [Roblox: LiveOps essentials](https://create.roblox.com/docs/production/game-design/liveops-essentials) — updates, new systems, QoL, fixes, capability limits.
2. [Roblox: Content updates](https://www.youtube.com/watch?v=kQIyqMdh7Os) — plan sustainable cadence, don't chase weekly spectacle for its own sake.
3. [Roblox: RDC 2026 Social Play presentation](https://www.youtube.com/watch?v=LIKiUlkTqZc) — investigate co-play as a source of content. Treat specific claims as unverified until you read/watch the original.
4. [Roblox: Experiments](https://create.roblox.com/docs/production/experiments) — evaluate controlled improvements, guardrails and statistical caveats.
5. [Roblox: Performance optimization](https://create.roblox.com/docs/performance-optimization) — onboarding is impossible if the client cannot run the game.
6. [GDC channel](https://www.youtube.com/@Gdconf) — search for retrospective lessons, production failures, live-service postmortems and case studies. Record direct titles and dates when chosen.

## Channels and what each specializes in
| Source | Strongest contribution | Transfer warning |
|---|---|---|
| Game Maker's Toolkit | critical design, pacing, systems, feedback | examples skew premium/console/PC; translate to Roblox audience |
| GDC Festival of Gaming | developer testimony and postmortems | presenters selectively share; distinguish experience from controlled study |
| Masahiro Sakurai | moment-to-moment play, UX, affordances | Nintendo design priorities aren't Roblox discovery rules |
| Razbuten | novice perspective and game literacy | mostly qualitative; don't overgeneralize small observations |
| Design Doc / Adam Millard | conceptual analysis across genres | theory and critiques, not Roblox analytics |
| How To Market A Game | indie positioning and audience identification | heavily Steam-centric; no Roblox wishlist funnel |
| Roblox Creator Hub | platform-specific production, paid growth, analytics, compliance | changing product docs; date-stamp citations |
| Tizzy RBLX | Roblox-specific pattern recognition and growth hypotheses | creator self-reports and titles not scientific proof |

## Required note template after *every* video
`Title + URL + upload date + accessed date + status (watched full/captions reviewed/curated only) + 3 actual claims with timestamps + 1 counterexample + 1 transferable rule + 1 falsifiable prototype experiment + confidence + related chapter + quote provenance`.

Do **not** paste or reproduce entire copyrighted transcripts into the library. Write original analysis, link primary footage, include only brief quotations when needed and allowed.

## Topic-based search terms for continued study
Search on original creators' sites/channels for: `game design core loop prototyping`, `free to play economy sources sinks`, `game retention day 1 playtesting`, `game monetization ethics kids`, `GDC onboarding postmortem`, `game marketing creative testing`, `liveops event design`, `multiplayer social emergence`, `compulsion loops versus enjoyment`, `game analytics attribution incrementality`, `social video game clip marketing`, `Roblox rewarded video ads`.

## Mini-exams to test if the research is becoming usable knowledge
**Exam 1:** Given a visually polished game with 75% join-to-first-action but 10% first-to-second-loop progression, give three distinct root causes and a prototype for each.

**Exam 2:** Given two creatives where A has higher CTR and B has higher qualified-play conversion, choose a testing plan and defend it without presuming platform algorithm outcomes.

**Exam 3:** Propose a four-week LiveOps schedule for a solo creator that can survive one missed release without breaking saves or economy.

**Exam 4:** Create a monetization proposal where a non-payer can still enjoy the core fantasy. Explain how it protects balance and how it would be measured.

**Exam 5:** Interview a player who quit after 40 seconds; separate what they did, what they said, what you inferred, and what would falsify your inference.

**Aim:** graduates of this library should be able to independently diagnose a game, not just recite Tizzy's phrasing.


---

> **Original chapter:** [07_Deep_Research/19_EVIDENCE_BACKED_ROBLOX_CASE_STUDIES.md](07_Deep_Research/19_EVIDENCE_BACKED_ROBLOX_CASE_STUDIES.md)

# Case studies grounded in Roblox primary sources: what we can actually learn
**Method:** Each case distinguishes a reported observation from a generalized principle and an unverified hypothesis. No fabricated retention, revenue or player-psychology figures. These are reusable examples for learning design, operations, economics and analytics across genres.

## 1. Adopt Me! — unexpected consequences of incentive design
**Primary August 24, 2026 interview:** [Roblox: Optimize Testing and Live Updates with Roblox's Analytics and Experimentation Platform](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform).

**Reported observation:** Uplift Games developed a way for players to earn special currency by playing with friends. Players began spamming friend requests to acquire the currency. The team noticed a rise in private servers as people tried to avoid the spam. This is the most instructive example of **Goodhart's law-like incentive failures**: reward a proxy (inviting/friending) and players optimize the proxy, which can damage the desired experience (enjoyable social interaction). The studio also tested its revamped pet-trading hub using metrics such as server size, matchmaking signals, trade frequency and engagement before full rollout.

**Transferable rule:** Never reward a social action based solely on a countable trigger if the player can farm that trigger without generating the social outcome. Design for **mutually enjoyable co-play** rather than spammy invites; measure whether the recipient *also* had a good experience. Put anti-abuse conditions in place and anticipate that incentives change player behavior.

**Hypothesis to test:** A 'complete one cooperative challenge together' reward could produce better high-quality co-play than a 'send 3 invites' reward. Counterexample: a coercive cooperative reward might annoy solo players. Measure opt-out, repeat co-play, invite complaints, and satisfaction; don't assume any single design will fix it.

## 2. Adopt Me! — a small technical classification produced large player-facing consequences
**Same primary interview:** During a summer fishing event, the developers observed crashes and frame-rate degradation. Their investigation found fish had been marked as scenery, triggering expensive backdrop repaints. They fixed the technical issue after reading crash and performance metrics.

**Transferable rule:** Quality and systems design cannot be separated from performance. A novel mechanic that causes FPS drops destroys the same retention you hope the update improves. Measure device-specific issues *by build version*, and always keep rollback procedures. Technical QA is player-experience design.

**Hypothesis:** For a content update, a rollback flag and a device-stratified smoke test may preserve more retained players than squeezing in one more cosmetic asset. Test through incident frequency and performance, not just creator intuition.

## 3. Jailbreak — cadence content versus system expansion
**Source:** [Roblox LiveOps Essentials](https://create.roblox.com/docs/production/game-design/liveops-essentials) explicitly illustrates both *content cadence* and *major updates* with Jailbreak.

**Observed documentation:** Roblox distinguishes content additions that build on existing systems (vehicles, quests, items etc.) from costly expansions that change the mechanics available. The same game can use both lanes, avoiding a full-engineering project for every update.

**Transferable rule:** When designing the original game, choose at least one mechanic that makes content cheap to extend. If adding a collectible requires bespoke server logic and UI every time, you have an authoring-pipeline problem. Reserve substantial engineering for additions that meaningfully change what players can do.

**Hypothesis:** A data-driven catalog and event settings reduce release defects and content cost. Measure time-to-ship and regression bugs over several updates; don't claim that data-driven content alone guarantees retention.

## 4. Doors — quality-of-life and bug-fix releases are part of LiveOps
**Source:** [Roblox LiveOps Essentials](https://create.roblox.com/docs/production/game-design/liveops-essentials) uses Doors as an example for QoL and bug fixes.

**Observed documentation:** Roblox notes UX, accessibility, visual and performance changes can substantially improve the player experience even without flashy new content. Not all 'updates' are feature additions. Maintenance can prevent frustration, preserve trust and allow users to engage with the core mechanics.

**Transferable rule:** Log user-friction bugs in the same roadmap as shiny features. A freeze after a reward, lost progress, unfair death or impossible mobile button can be a bigger growth constraint than the lack of another zone.

**Hypothesis:** Improving input consistency and loading for low-end devices should reduce early-bounce rates for affected device cohorts. Measure by device; full-population averages may conceal it.

## 5. Adopt Me! — thematic content adds variety without replacing the fantasy
**Source:** [Roblox Content Updates](https://create.roblox.com/docs/production/game-design/content-updates) uses themed Adopt Me! releases to illustrate coordinated content across multiple existing game systems.

**Observed documentation:** Roblox recommends building new content around existing systems and a theme, rather than introducing a totally disconnected currency or minigame each week.

**Transferable rule:** A themed release can simultaneously refresh cosmetics, collections, tasks, environment art and social screenshots. This creates several kinds of reasons to return without needing five independently coded progression systems.

**Hypothesis:** Themed coordinated content can improve player comprehension and sharing over unrelated item drops. Validate against event completion, organic referral cohorts and technical stability.

## 6. Jailbreak — environmental hints can teach without a tutorial wall
**Source:** [Roblox Onboarding Techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques) describes visual cues in Jailbreak that imply escape routes, allowing players to infer possibilities for themselves.

**Observed documentation:** Visual hints communicate actions in context and support international audiences. The game can let players *discover* mechanics, gaining a sense of competence, while still providing enough guidance to avoid confusion.

**Transferable rule:** Prefer showing an affordance near the action rather than explaining it through long modal dialogue. If a player fails to notice, add a staged hint based on elapsed idle time or failed attempts. Don't confuse a lack of textual tutorials with good onboarding: the physical game world must communicate clearly.

**Hypothesis:** Environment-first instructions can shorten time-to-first-interaction and improve first-loop understanding, especially on mobile. Test with new players and disabled sound.

## 7. Roblox platform itself — discovery is a multi-stage system
**Sources:** [Discovery](https://create.roblox.com/docs/discovery) and [Discovery FAQ](https://create.roblox.com/docs/discovery-faq).

**Documented platform behavior:** Search, ads, friends and other sources can help a game be considered for recommendation retrieval, while *organic* Home Recommended for You ranking is driven by engagement signals from people originally discovered through that surface. Ads-acquired behavioral signals do not directly get counted into that ranking. This is a major reason marketing and design need separate analytics.

**Transferable rule:** Optimize **honest positioning** to attract the audience for whom the game works, and optimize **retention/fun** for their continuing engagement. Buying broad traffic and getting weak play quality is not a growth strategy. Sponsored placements do not permanently poison organic ranking either.

**Hypothesis:** A tightly targeted creative that communicates the actual first action may bring fewer raw clicks but more qualified players. Test creative by first-loop completion and subsequent D1, not CTR alone.

## 8. Interpreting public competitor success without inside access
You can inspect what a publicly playable game *does* and use its visible UI, pacing, updates, metadata, play session and map layout as design evidence. You cannot observe its internal ad spend, true source-mix, exact profitability, acquisition cohorts, D1, influencer contract, or experiment history. Treat an analysis of a popular game as **a design decomposition and candidate mechanism**, not a proof that the mechanic caused the game's public success.

**Structured cross-game study:** Study five experiences sharing one underlying fantasy but varying one dimension such as manual skill, risk, social interference, collection depth, time-to-reward or monetization. For each experience record the first action, first complete loop, first new goal, mobile UX, perceived repetition changes after 10 loops, what friends can meaningfully do, last visible update, and mismatches between title/icon and actual first play. Separate the facts you personally observed from assumptions you couldn't verify.

## Case-study log template
`Game/source/version/date/genre, primary source URL, observed behavior, reported metric [if verified], creator claim [if not verified], underlying mechanic, alternative explanation, potential applicability, cheap prototype, ethical/technical risks, confidence, test result`.

**Final principle:** Case studies generate good questions. Your own prototypes and player observations answer them for your own audience.


# PART — OPERATING SYSTEM AND WORKSHEETS


---

> **Original chapter:** [08_Operating_Templates/01_REUSABLE_GROWTH_AND_LIVEOPS_TEMPLATES.md](08_Operating_Templates/01_REUSABLE_GROWTH_AND_LIVEOPS_TEMPLATES.md)

# Reusable practical templates: any Roblox game or game genre
Use these after reading chapters 01–16 in `07_Deep_Research/`. Every template is usable as a standalone planning artifact. No project names, secrets or real account identifiers are assumed.

## Template 1. One-page game opportunity brief
```text
Concept code / date:
Target audience and situation:
Fantasy/one-sentence promise:
Three named, dated relevant comparable games:
Why their audiences play / what they complain about:
Distinctive core action (physical input):
One full repeat loop:
Meaningful difference in actions, information, decisions or feeling:
Reason to play after 10 repeats:
Reason to return next day/week:
Solo and multiplayer experience:
Constraints (devices, production, art, data):
3 biggest risks:
Smallest playable prototype:
5-player qualitative test tasks:
Hypothesis and potential disconfirming observations:
Decision (build / revise / stop) and reviewer:
```

## Template 2. 10-repeat loop observation sheet
```text
Tester category: novice / genre user / veteran
Device and input:
Test version:
Session timer and first meaningful action time:
Loop #, time, choice made, risk, delay, surprise, reward, voluntary next attempt:
1 ... 10 ...
Spontaneous moments of delight (timestamp + exact behavior):
Spontaneous moments of confusion (timestamp + exact behavior):
When player tried to quit / actually quit:
Did they understand the reward? The next step?
What did they SAY vs what did they DO?
Cause hypothesized: promise / controls / action / consequence / pacing / repetition / technical
One minimal design change; next test date:
```

## Template 3. Launch readiness scorecard
```text
[ ] Correct title, category, description, icon and authentic thumbnail
[ ] Game is public / appropriate publishing eligibility and compliance
[ ] New user can complete first action without help
[ ] First full core loop and second repeat are operational
[ ] Data persists across reconnect and unexpected disconnect
[ ] Products/receipts work once, without dupes or lost goods
[ ] New/returning/paid cohort instrumentation verified in live environment
[ ] UI/camera/mobile/controller focus and close button verified
[ ] Performance and join times tested on lower-end devices
[ ] Server validation for currency, purchases, prompts and teleports
[ ] Event, ad, UGC, paid-random items policy evaluated where relevant
[ ] Error reporting, support path, rollback and owner defined
[ ] Prelaunch video/media kit and share links prepared
[ ] Small initial marketing budget cap (including zero) recorded
[ ] 48-hour live monitoring responsibilities clear
Decision + launch date + blocked items:
```

## Template 4. Paid ad campaign brief
```text
Campaign/date/owner:
Game and tested build version:
Objective (Plays / Earnings limited / Engagement as available):
Hypothesis: [creative/promise] brings [audience] players who [downstream action]
New / lapsed / all audience; region/device restrictions:
Three creatives each with distinct concept and true game footage reference:
Daily/lifetime spend cap:
Tracking/attribution source, period, reporting lag:
Primary: activated NEW unique players or quality of paid cohort
Secondary: sponsored CTR, CPP, first-loop completion, D1, D7, observed value
Safety guards: join errors, early bounce, purchase failures, complaints
Stop conditions and review schedule:
Cohort analysis date (after attribution data stabilizes):
Result / conclusion / whether test underpowered:
Decision: scale / redesign / pause / learn:
```

## Template 5. Creator collaboration agreement checklist
```text
Creator/contact platform and public channel:
Audience fit and 3 relevant recent posts reviewed:
Gameplay/story idea and time required for recording:
Fee/perks: none / product access / payment; disclosure requirement:
Posting type(s), deliverable count, timing, agreed live URLs:
Game access link and unique campaign share link:
Requested creative rights/repost rights; expiration:
Must truthfully represent real gameplay; no required positive opinions:
Moderation/age/legality check:
Support contact for technical issues:
Success: attributed qualified plays, loop completion, D1/D7
Payout and proof of publication record:
```

## Template 6. LiveOps four-week planner
```text
Month/operating owner:
Primary player segment: newcomer / midgame / endgame / returner
Issue in current live game, evidence and affected metric:
Week 1: stability and onboarding patch, release note + QA gate
Week 2: reusable content drop tied to existing loop
Week 3: player feedback study + economy/analytics tune
Week 4: limited event or substantial content release IF READY
Long feature lane being developed separately:
Feature flags and rollback plan:
Community communication schedule and required creative assets:
Developer available time and stop conditions:
Events avoided due to sustainability/policy concerns:
```

## Template 7. Event definition and postmortem
```text
Event name/theme/date/timezones:
Core-game loop action affected:
Reason for event besides 'limited time':
Eligible audience and solo accessibility:
Entry flow, first reward/time-to-fun, retention incentive:
Duration, quest/collection requirements, permanent vs temporary rewards:
Currency sources/sinks expected value, cap and inflation risk:
Public event page and notification compliance:
Pre-launch QA: save, claim, exploit, 2-player sync, mobile, low FPS
Feature flag, rollback, oncall contact:
Pre-event matched cohort/control definition:
During: participation, completion, repeat, crashes, spend/sentiment
After: D1/D7 and engagement vs pre-event baseline
Unexpected effects on economy and player trust:
Decision: keep, repeat with changes, sunset; owner and date:
```

## Template 8. Dashboard experiment card
```text
Problem diagnosed with link to source data:
Control user experience:
Treatment user experience (exact difference):
Hypothesis and mechanism:
Population and exclusion/eligibility:
Allocation method (randomized Roblox Experiment or observational)
Primary behavior metric:
Guardrails: device crash, early bounce, payer/free disparity, economy
Minimum detectable effect / sample feasibility:
Start/end window, confounding events, power limits:
Outcome and uncertainty:
What result would disconfirm the hypothesis:
Rollout decision / next iteration:
```

## Template 9. Organic video content brief
```text
Actual in-game moment (timestamp/screenshot reference):
Target viewers and what they already know:
Instant hook (visual, not only text):
Setup/action / complication / payoff / call-to-action:
9:16 framing safe zone, readable mobile captions:
Version of game that shows this actually exists:
Creator rights, music/audio rights, disclosures where applicable:
Platform and separate Roblox tracked share link:
Views, link visits, starts, first-loop completed, D1:
Observation and next variant:
```

## Template 10. Player report triage
```text
Report category: bug / content / data / purchase / exploit / harassment
Timestamp, version, device/platform, server context (privacy-safe)
What player attempted, what actually occurred:
Severity and estimated prevalence:
Ability to reproduce / source of evidence:
Account impact (currency, saved items, safety):
Immediate mitigation flag or communication:
Owner and tested fix:
Regression test and rollout record:
Compensation if legitimate verified loss:
Closure response and documentation change:
```

## Template 11. Weekly executive game-health review
```text
Week, game, version, ad/event dates, segment definition:
Acquisition: Home/Search/Sponsored/Share/Friends mix and new uniques:
Promise: Home QPTR and paid ad CTR/PTR, clearly separated:
First experience: bounce, load, first loop, first restart by device:
Retention: D1/D7 by acquisition cohort and old/new version:
Progress: stage completion and bottlenecks:
Social: invited/co-play and safety reports:
Economic: source/sink inflation, revenue per cohort, complaints:
Technical: join time, FPS, errors, memory, rollback events:
Top three insights, which data could be misleading:
Top ONE change to test and one thing NOT to build:
Owners, deadlines, test method, follow-up review:
```

## Template 12. Research note for any video, doc, paper or competitor
```text
Title/author/date/url/access-date:
Type: Roblox official / original research / developer talk / direct observation / commentary
Verification: read / captions reviewed / skimmed / video linked-only / unavailable
Exact claim (paraphrased) and speaker's evidence:
Underlying design or marketing mechanism:
Who it applies to / exceptions:
Conflicting evidence:
Generalizable rule (with uncertainty):
One test for any game:
How result would change the library:
Related entries and recheck date:
```


---

> **Original chapter:** [08_Operating_Templates/02_90_DAY_MARKETING_AND_GAME_BUILD_PLAN.md](08_Operating_Templates/02_90_DAY_MARKETING_AND_GAME_BUILD_PLAN.md)

# A repeatable 90-day build–market–operate program (not a promise of release in 90 days)
Adapt the timeline to scope and available hours. For complicated RPGs or large teams this may represent only a prototype tranche; for simple prototypes it may be enough to launch. The key is gates and evidence, not calendar deadlines.

## Days 1–14: Define audience and find intrinsic fun
Study at least 3 relevant Roblox games and 2 adjacent inspirations. Develop 3 fantasy/verb/loop ideas. Give each one-line promise to unfamiliar people; choose one based on potential, differentiation, feasibility and evidence, not hype. Greybox the main action immediately. Log time to first action, clarity and unprompted repeat. Kill or reshape the concept if the core action is not engaging enough for its intended audience. Start a tiny development diary with real captures to see if the action communicates visually.

**Deliverables:** audience brief, competitor table, one-page GDD, simple playable prototype, 10-loop test notes, versioned risk register.

## Days 15–30: Prove a full loop and market promise
Connect the action to a meaningful progression loop with one upgrade and one next goal. Create three small truthful thumbnails and 2 clips based on the actual game. Test them qualitatively; log anticipated gameplay vs what testers experienced. Add save/load, simple non-payer UI and device controls. Recruit new non-creator testers, not just friends who can navigate a confusing project.

**Gate:** users can independently complete a full loop and choose another; main bug rate is acceptably low. If not, stay at this stage rather than piling on content.

## Days 31–45: Create vertical slice and measurement
Build a distinct first-time experience, early/midgoal progression, server-authoritative economy, basic analytics funnel and simple social proof where useful. Check mobile performance early. Prepare a basic creator/media kit and one unique attribution share link per distribution source. Design for end-to-end play, not a showroom video.

**Gate:** first-session action progression, saves/receipts and input UX pass; measurement can identify where users get stuck.

## Days 46–60: Closed testing and technical hardening
Test novice, genre and experienced users separately. Instrument meaningful choices and unintended waiting. Document one failure hypothesis per issue. Check anti-cheat, data, purchases, server synchronization and old-device reliability. Write community rules and data/privacy-safe support process. Prepare marketing assets and a campaign hypothesis; no obligation to buy traffic.

**Gate:** stable vertical slice, meaningful repeat, truthful packaging, no known destructive exploit/purchase issues.

## Days 61–75: Controlled release and learn
Ship to a small appropriate audience under applicable Roblox publishing requirements. Observe source-specific onboarding, bounce, loop completion, D1. Avoid large ad spend until initial cohorts show plausible satisfaction and real defects are fixed. Use small targeted outreach and honest short clips. If buying ads, set a lifetime/daily cap and clear pause criteria. Don't falsely promise the platform will recommend a game after a specific number of ad impressions.

**Gate:** test enough different users to form a useful qualitative picture and check cohort metrics with honest uncertainty.

## Days 76–90: Iterate and prepare an operating cadence
Fix the highest-leverage loop or friction problem based on observed behavior. Begin small, sustainable content cadence and a genuinely useful event only if the game is ready. Plan a monthly LiveOps cycle with reliability lane, content lane, optional expansion lane. Consider additional ad traffic only if returning cohorts and early activation justify it. Archive data and experiment decisions in the same format for the next game.

**Deliverables:** current state scorecard, first update release note, an event brief if suitable, acquisition/cost ledger, tested asset variants, 3 next-month experiments and a clear stop/pivot/scale decision.

## Weekly recurring operations once launched
- Monday: analytics/quality review, note changes in paid vs organic cohorts.
- Tuesday: watch two users/recorded sessions, collect support issues.
- Wednesday: choose one small change or A/B hypothesis, avoid unrelated feature creep.
- Thursday: QA and launch safely (or defer if unstable), schedule honest comms.
- Friday: check technical regression and purchase reliability, review marketing by down-funnel outcome.
- Weekend: optional live event/community presence only when staffed; rest and support capacity matter.

## What never changes
A genuinely enjoyable main action comes first. Marketing validates demand and communicates it. Paid distribution is an experiment, not a rescue strategy. LiveOps must deepen the fantasy without burning out the creator. Fair monetization and reliability support both satisfaction and long-term economics.


# PART — SOURCE REGISTRY AND METHODS


---

> **Original chapter:** [09_Research_Sources/SOURCE_REGISTER_GUIDE.md](09_Research_Sources/SOURCE_REGISTER_GUIDE.md)

# Verified sources and review boundaries

`source_register_2026.csv` contains current direct official Roblox documents and independently identifiable papers, educator hubs and GitHub repositories used to develop this expansion. The `verification` column distinguishes *source/abstract/landing page reviewed* from *full transcript watched*. **No claim is made that every associated video was fully watched.**

The 21 previously indexed Tizzy transcripts, their coverage caveats, specific videos and creator synthesis are still in `02_Research/`. This supplement broadens beyond them. Some official Roblox pages can be updated without notice; recheck when designing paid campaigns, rewarded video and policies. New sources in the expanded register: **64**. Most are first-party Roblox references, plus game-design research, tools, and selected independent industry work.

**Research chronology:** October 15, 2026, local project edition. This file records available findings, not a live feed.



# PART III — STATISTICS, ECONOMY, REWARD PSYCHOLOGY AND 2026 TRENDS (NEW)

# New research expansion — Statistics, Economy, Progression, Reward Psychology, Trends

**Date:** October 15, 2026. **Scope:** universal Roblox game design, not one project.

This expansion contains 12 source-grounded deep research chapters, a simulated game-economy laboratory, and a 50-item checked source register. The financial and retention formulas are general design tools; the model's synthetic inputs are not measured Roblox player behavior. **No blanket claims that all cited videos were fully viewed or transcribed.** Official Roblox documentation and GDC session abstracts were checked; academic sources have named evidence limitations.

## Deep research contents

- [01_METRIC_DICTIONARY_AND_MEASUREMENT.md](10_Metrics_Economy_Retention/01_METRIC_DICTIONARY_AND_MEASUREMENT.md)
- [02_ECONOMY_ARCHITECTURE_AND_RESOURCE_FLOWS.md](10_Metrics_Economy_Retention/02_ECONOMY_ARCHITECTURE_AND_RESOURCE_FLOWS.md)
- [03_SCALING_CURVES_UPGRADES_AND_PRESTIGE.md](10_Metrics_Economy_Retention/03_SCALING_CURVES_UPGRADES_AND_PRESTIGE.md)
- [04_RANDOMNESS_RARITIES_FAIRNESS.md](10_Metrics_Economy_Retention/04_RANDOMNESS_RARITIES_FAIRNESS.md)
- [05_STATISTICS_EXPERIMENTS_AND_CAUSALITY.md](10_Metrics_Economy_Retention/05_STATISTICS_EXPERIMENTS_AND_CAUSALITY.md)
- [06_DOPAMINE_MOTIVATION_AND_NON_EXPLOITATIVE_ENGAGEMENT.md](10_Metrics_Economy_Retention/06_DOPAMINE_MOTIVATION_AND_NON_EXPLOITATIVE_ENGAGEMENT.md)
- [07_GAME_FEEL_FEEDBACK_AND_SATISFYING_SYSTEMS.md](10_Metrics_Economy_Retention/07_GAME_FEEL_FEEDBACK_AND_SATISFYING_SYSTEMS.md)
- [08_RETURN_RETENTION_SOCIAL_AND_LIVEOPS.md](10_Metrics_Economy_Retention/08_RETURN_RETENTION_SOCIAL_AND_LIVEOPS.md)
- [09_OCT_2026_ROBLOX_TRENDS_AND_MARKET_METHOD.md](10_Metrics_Economy_Retention/09_OCT_2026_ROBLOX_TRENDS_AND_MARKET_METHOD.md)
- [10_ECONOMY_DESIGNER_WORKFLOW_AND_STRESS_TESTS.md](10_Metrics_Economy_Retention/10_ECONOMY_DESIGNER_WORKFLOW_AND_STRESS_TESTS.md)
- [11_GAME_IDEA_RESEARCH_GATE_AND_SCORECARD.md](10_Metrics_Economy_Retention/11_GAME_IDEA_RESEARCH_GATE_AND_SCORECARD.md)
- [12_SIMULATOR_CASE_STUDY_AND_INTERPRETATION.md](10_Metrics_Economy_Retention/12_SIMULATOR_CASE_STUDY_AND_INTERPRETATION.md)

---


---

<!-- Source chapter: 10_Metrics_Economy_Retention/01_METRIC_DICTIONARY_AND_MEASUREMENT.md -->

# 01 — Roblox statistics: definitions, instrumentation, and how to read them

**Scope:** Any Roblox game, from a two-minute obby to a persistent MMO. **Evidence:** Roblox official Creator Hub analytics, retention, engagement, monetization, discovery, and event-type documentation (see Source Register). **Updated:** 2026-10-15. **Non-goal:** invented platform-wide benchmark thresholds.

## The measurable player journey

`Impression → Play-through → Join/load → First meaningful action → First success → First upgrade/reward → Second loop → First session ends → Return D1 → Return D7 → Return D30 → Become advocate/payer`.

Instrument the *behaviors*, not just the surfaces (a player opening the shop does not mean buying; clicking a goal is not completing it). The useful question is: *Which stage most strongly separates players who return from those who don't?* Correlation is not causal proof, but it directs experiments.

## A working metric dictionary

| Metric | Practical definition | Common interpretation trap | Diagnostic action |
|---|---|---|---|
| DAU | Distinct accounts active within a calendar day as counted by Roblox | Distinct users are not session count; day/timezone rules matter | Segment new vs returning |
| WAU/MAU | Distinct active users in seven/roughly 30-day windows | DAU/MAU varies with growth spikes | Show numerator/denominator and dates |
| D1 retention | Share of D0 first-play cohort active next day | Not same as 'returned sometime this week' | Compare identical acquisition cohorts |
| D7, D30 | D0 first-play cohort active on day 7/day 30 | Day 7 is NOT cumulative all users who returned any time in days 1–7 | Use fully matured cohorts only |
| First-session survival S(t) | Share of first sessions still running t minutes after join | AFK users can inflate | Inspect 1m/3m/5m/10m/20m; pair with action events |
| Bounce | Short first sessions, using Roblox's current breakdown | Treating any short play as dissatisfaction can mislead | Inspect device performance, loading, expectation match |
| Sessions per DAU | Number of valid sessions divided by daily active unique users | Sessions differ from users | Determine whether repeats are intentional |
| Average session time | Total session duration / sessions | AFK artificially extends duration; medians and percentiles matter | Examine activity markers and distribution |
| Engagement/play days | Distinct active days per user over a window | Big launch cohort with one session can conceal a sticky small core | Cohort and source segment |
| Loop completion rate | Users completing a defined loop / eligible users who begin it | Count only eligible population | Funnel by repeat number and device |
| Time to first fun (TTFF) | Seconds from control granted to first satisfying meaningful action/outcome | Arbitrary benchmark like '30 seconds' may not suit genre | Observe sessions; measure P50/P75/P90 |
| First-upgrade latency | Elapsed active minutes until first upgrade | Time online ≠ effort; passive income biases | Split by player archetype |
| Payer conversion | Daily payers / DAU on Roblox daily monetization view | Lifetime conversion has different denominator | Don't mix daily and cohort stats |
| ARPDAU | Daily revenue / DAU | Don't confuse with ARPPU | Plot over time alongside retention |
| ARPPU | Revenue / paying players in *same* measurement period | Can rise as the number of payers falls | Pair with payer rate and revenue distribution |
| Revenue per new user (7/30-day) | Revenue accrued by a new-user cohort / new users in that cohort | Not equal to lifetime value | Use cohort revenue; watch censoring |
| PTR / first-play bounce / play-days | Roblox Recommended For You signals per documentation | Signals apply to eligible organic Home recommendation traffic, not every external visitor | Use official Home-recommendation reporting |
| CCU | Concurrent players at instant/interval | Doesn't imply retention by itself | Calculate distribution by daypart and peak |

Roblox's game benchmark comparisons are useful **within the platform's comparable-games groups**, not universal 'D1 must be X%' rules. Creator Hub states 100+ DAU can unlock comparison scorecards; qualifications can change. Source: https://create.roblox.com/docs/production/analytics

## Correct cohort calculations

For players whose FIRST join is calendar day D0:

`D1 = distinct cohort members active on D0+1 / distinct first-day cohort members`

`D7 = distinct cohort members active on D0+7 / D0 cohort size`

`D30 = distinct cohort members active on D0+30 / D0 cohort size`

Example (invented numbers to illustrate definitions): 1,000 new players on October 1; 320 return October 2 → D1=32%; 100 active October 8 → D7=10%; 35 active October 31 → D30=3.5%. The numbers are NOT Roblox benchmark recommendations. Do not use Oct 1 D30 data before Oct 31 arrives; partial cohort windows create downward bias. Document platform timezone and cohort conventions. Roblox's official 'day 7' definition is exactly that day, not everyone active *by* day 7.

## Revenue unit math

`ARPDAU = daily Robux revenue ÷ DAU` and `ARPPU = daily Robux revenue ÷ daily payers` therefore `ARPDAU = daily payer fraction × ARPPU`, assuming matched scope/currency/time.

Example: 5,000 DAU, 100 unique daily payers, 10,000 Robux earned: conversion 2%, ARPPU 100 Robux, ARPDAU 2 Robux. **Do not confuse Robux spent in the game with cash received after fees and cash-out rules; use the correct net basis for business forecasts.**

`Cohort 30-day revenue per acquired user = 30-day revenue from the same acquisition cohort / its original size`.

For ads, `Payback ratio = net revenue attributable to acquired cohort over chosen horizon / ads spend`. Evaluate acquisition sources separately, then check selection bias. 28-day algorithm signals are not the same as lifetime financial payback.

## Game metrics hierarchy

**North-star candidate:** engaged return days per acquired player (or meaningful completed loops per returning player). This avoids chasing superficial session duration. **Primary readout:** new-user first-session survival, D1, D7, D30, unique loops, time-to-first-success. **Drivers:** action success, difficulty, wallet health, value of upgrades, content exhaustion. **Guardrails:** crash rate, lag, failed saves, perceived unfairness, refund/complaint indicators, server errors, mobile accessibility, forced-purchase fatigue.

The developer's task is not to chase a single number. An update that raises session time while reducing next-day return or increasing complaints may be unhealthy. Metrics need each other.

## Segmentation strategy: compare like with like

Always split, where data volume allows: new/returning, device, source (recommendations vs paid vs social), experience maturity (D0–D2 / D3–D7 / D8–D30 / veteran), progression band, and first-session completion. **Do not create giant cross-products of filters:** sparse groups invite noisy conclusions and potential privacy issues.

**Example diagnostic:** D1 falls after an upgrade price increase. Is it mainly new mobile users? Is the first upgrade bought later? Did time-to-first-fun change? Did a client regression happen? Don't blame the economy until checking device and source mix. Simpson's paradox can make aggregate metrics fall even when each individual segment improves, or vice versa.

## Event taxonomy for a reusable Roblox game

The Roblox `AnalyticsService` supports economy, funnel, and custom events (official docs):

- Funnel `FTUE`: `Joined → ControlsReady → FirstAction → FirstSuccess → FirstReward → FirstUpgrade → SecondLoop`.
- Funnel `Progression`: `TierEntered → GoalReached → NextTierUnlocked → NewTierUsed`.
- Funnel `Monetization`: `ShopOpen → ProductDetail → PurchasePrompt → PurchaseGranted`; handle checkout failures separately and grant server-authoritatively.
- Economy source: gameplay, passive income, quests, onboarding, events, Robux currency bundles.
- Economy sink: upgrades, crafting, rerolls, consumables, cosmetics, optional prestige.
- Custom values: active seconds, fail reason, loop duration, missed input, sessions to tier, recent difficulty.

Roblox economy events must be emitted from the **server in a published experience**; source/sink amounts are positive and use post-transaction ending balances. Prefer server-side authoritative tracking and track grants after successful delivery. Roblox limits event rate and categorical cardinality, so batch noisy counters and read the *current* limitations page: https://create.roblox.com/docs/production/analytics/event-types . The official API and overview sometimes list different currency cardinality limits; use the current runtime documentation and dashboard, not a hard-coded assumption.

## Interpretation cheatsheet

| Observation | Plausible explanations | Check next |
|---|---|---|
| High CTR/PTR, massive <60s bounce | Promotional fantasy does not match gameplay, loading lag, confusing first act | Watch silent first-time playtests, device latency |
| Good 5m survival, weak D1 | Fun once, no visible future goal or social reason | Exit intent interviews, next-session goal comprehension |
| Good D1, poor D7 | Progression dead-end, upgrades too fast/slow, repetitive midgame | Time-to-tier distribution, cohort purchase delays |
| Healthy D7, weak D30 | Veterans exhaust content or have no meaningful long-term mastery | Endgame goals, player-generated variety |
| Session duration rises, retention falls | AFK/idle design, hostage timer, harder grind | Active actions per minute, qualitative sentiment |
| ARPPU rises, conversion drops | Reliance on few buyers, hard paywall | Payer distribution, non-payer experience |
| Wallet mean rises, median stable | Small rich tail drives mean | P10/P50/P90 wallet and new-veteran separation |
| New users increase, ratios fall | Broad discovery reached less aligned audience | Source and cohort-normalized comparisons |

## Review cadence

Daily after launch: critical faults, acquisition, 1m/3m/5m funnel, economy anomalies, sales receipt failures. Weekly: cohort curves, top sources/sinks, price-affordability times, monetization, mobile/console performance. Per release: before/after by **cohort**, same weekdays, same source/device, and launch anomalies. Monthly: long-term survival, spending concentration, late-game economy, difficulty drift, LiveOps opportunity.

## Sources

- https://create.roblox.com/docs/production/analytics
- https://create.roblox.com/docs/production/analytics/retention
- https://create.roblox.com/docs/production/analytics/engagement
- https://create.roblox.com/docs/production/analytics/monetization
- https://create.roblox.com/docs/production/analytics/funnel-events
- https://create.roblox.com/docs/production/analytics/economy-events
- https://create.roblox.com/docs/production/analytics/event-types
- https://create.roblox.com/docs/discovery



---

<!-- Source chapter: 10_Metrics_Economy_Retention/02_ECONOMY_ARCHITECTURE_AND_RESOURCE_FLOWS.md -->

# 02 — Build a virtual game economy from the ground up

**Rule 1:** An economy is a *pacing and decision system*, not simply a cash counter. **Rule 2:** Price an upgrade by the time and engagement required to earn it, not by whether its digits look impressive. **Rule 3:** Every rewarded unit must have a source, an intended use, and a consequence for other systems.

**Research base:** Roblox [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Economy events](https://create.roblox.com/docs/production/analytics/economy-events), [Quest design](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design), Oxford researcher Vili Lehdonvirta's [GDC sink-design talk](https://www.gdcvault.com/play/1020524/Economic-Balancing-and-Improved-Monetization), and [Machinations systems modeling](https://machinations.io/docs/framework-basics). Gameplay models and proposed defaults below are **our design synthesis**, not Roblox's official numerical rules.

## 1. Begin with player fantasy and economy actions

Decide what the player is trying to *become*: a more capable runner, wealthier shopkeeper, talented builder, elite fighter, legendary collector. Then write 3 tangible choices the player should face after 2, 15 and 90 minutes. If the only choice is 'buy the cheapest available multiplier', progression will be a spreadsheet disguised as a game.

For each resource, create a resource card: `Name / purpose / creation / consumption / earned rate / wallet cap (if any) / persistence / transferable? / can Robux buy it? / failure states / telemetry`. Typical currencies: soft cash, premium currency, event tokens, XP (non-spendable progression), unique items. Avoid multiple currencies without genuinely distinct jobs.

## 2. Draw source/pool/sink map

```text
Gameplay victory ──────────┐
Daily quest ────────────────┼──→ COINS WALLET ────→ Permanent upgrades
Offline generation ────────┤                  ├──→ Crafting/materials
Robux bundle (optional) ───┘                  ├──→ Consumables
                                            └──→ Cosmetics/collection
Permanent upgrades ──→ Improved action capability ──→ More/different gameplay opportunities
```

Specify units: Coins/active-minute, coins/loop, coins/day, coins per player. **Identity:** `Wallet(t+1) = Wallet(t) + ∑Sources - ∑Sinks`; if transfers exist, each trade increases one player's wallet and decreases another's, *not* global currency stock. Transaction tax destroys currency and is a sink; transfer alone is not.

## 3. Stocks vs flows vs prices (a common design confusion)

- **Stock**: total outstanding currency at a point in time; per-player wallet distribution matters.
- **Flow**: new currency minted and spent per active hour/day.
- **Sinks**: money permanently removed, *including upgrade spending*.
- **Price level**: how expensive goods are *relative to earning capacity*, not nominal digits.
- **Inflation**: properly refers to falling purchasing power or rising prices; endlessly growing wallets in a fixed-price non-tradable simulator is often **reward devaluation** or economic saturation, not a true market-price inflation process.
- **Velocity**: whether currency circulates or lies idle; with no player trading, it often means earning/spending frequency, not a conventional macroeconomics multiplier.

Roblox's economy documentation recommends monitoring sources minus sinks and average wallet balance. These are **diagnostic indicators, not requirements that every player's net accumulation be zero**. A healthy progression game deliberately lets players save for larger upgrades. Analyze by tier and by whether desired purchases remain available.

## 4. Decide your economy type first

**Closed, non-tradable upgrades:** Best for a small solo project. Every player has their own price curve; no speculation or exploits through transfers. Balance challenge is time-to-next-purchase and diminishing returns.

**Tradable collectibles:** Has scarcity, exchange ratios, liquidity, hoarding, item supply shocks, duplication exploits, arbitrage and insider economic risks. Requires separate item issuance, permanent sinks, trade logs, price distribution monitoring and anti-dupe server architecture.

**Passive-income or idle:** Income can grow without direct input. Model active, AFK and offline separately, then place practical caps if necessary. A 24-hour return should feel useful but should not trivialize 20 minutes of play unless that is the intended identity.

**Energy/timer economy:** Makes time a resource; risks coercive waiting. Use when anticipation is intrinsically meaningful, not to frustrate players into paying.

**Skill-based:** Cosmetic economy or skill-adjacent unlocks are often better than power that invalidates fairness. Economy should not erase mastery.

## 5. The player-resource budget method

Start with expected sessions and loops before tuning costs.

Illustrative *design exercise*:
- Target first meaningful win within 35 seconds after controls become available.
- Early player earns 100 coins per 40-second loop ≈ 150 coins per active minute, ignoring travel/menus.
- Desired first upgrade within 3 completed loops: price roughly 300 coins if no bonus currency exists.
- Desired second upgrade after ~5 additional base loops: price roughly 500 coins, or adjust for the first upgrade's improved earn rate.
- Quest payout of 200 coins creates the equivalent of two extra loops, *unless* quests also slow or alter gameplay.

The general calculation:

`Expected minutes to affordability ≈ max(0, price - current balance - guaranteed grants) / net coins per active minute`.

But the formula ignores discrete purchases, randomness, risk, AFK, and multi-stage earning rates; use a simulator for those. 'Time-to-afford' is often more important than 'price' as a balancing unit.

## 6. Model player archetypes, not an average human

At minimum simulate: 15-minute casual, 45-minute typical, multi-hour power user, free-to-play, optional purchaser, and new user facing failure. Model skill success chance and interruptions independently from time spent. If 90% of the audience can afford the first upgrades but 10% constantly fail a required action, simple economics won't fix it. Likewise, an economy tuned to grinders can make casual players feel the game is impossible.

Use percentiles P10/P50/P90 for wallet, active minutes to upgrade, time spent in early tier, items opened, and loops completed. **An average can hide a truly awful lower tail.**

## 7. Meaningful sinks that don't feel punitive

- Permanent upgrade costs: a sunk investment with a lasting benefit.
- Crafting conversions: controlled material destruction for predictable rewards.
- Cosmetic collections and decorations: optional status, expressive choice.
- Limited-use tools: meaningful situational utility, not mandatory replacement taxes.
- Optional quality-of-life: convenience with transparent value; preserve a fun base experience.
- Prestige/rebirth: deliberate exchange of short-term assets for a compelling new layer; needs actual play difference.

Bad sinks: arbitrary decay of purchased progress, unexplained account resets, repair taxes on basic actions, opaque gambling-like loops, made-up scarcity or false offer timers. A player should feel they *want* to spend, rather than feeling punished for having money.

## 8. Resource conservation under updates and events

Before releasing a 2× reward weekend, estimate `added currency = extra coins per loop × anticipated qualifying loops × active players`; account for changed playtime, likely higher activity, stacking boosts, quests, offline multiplier, VIP, new sources and current wallet stock. Test not only *this week* but post-event affordability and premium-currency displacement.

Separate event currency works well when an event has an isolated shop and no need to permanently inject general wealth. Roblox's official economy-balancing guide explicitly discusses event currency and sinks. If event rewards include permanent gear, their future power still interacts with the main economy even when the event coin is isolated.

## 9. Make the economy server-authoritative

Grant sources once per valid event; deduct cost atomically or ensure failure-safe transaction semantics. Write idempotent developer-product receipt handling and resilient save/rollback strategy. Never let a client declare its currency or item rewards. Analytics must record successful state changes, not failed attempts. Maintain balances if servers crash or a purchase finalizes after disconnect. Limit item-transfer exploits if trading is enabled.

## 10. An economy health diagnostic table

| Symptom | Instrument | Likely tests |
|---|---|---|
| Rich veteran wallets, no purchases | Wallet P50/P90 by age band, purchasing frequency | More expressive late sinks or new goals; don't just arbitrarily take funds |
| Newbies never buy upgrade 1 | First purchase rate and active time-to-afford | Reduce early cost, add initial earned reward, explain upgrade value |
| Reward boost collapses progression | Source/sink ratio and days-to-tier | Reduce stacking, cap offline boost, adjust output curve or event wallet |
| Cheap items ignored | SKU purchase share vs affordance | Item has no desirable function; visibility alone isn't always the issue |
| Everyone buys identical path | SKU choices by stage | Offer meaningful tradeoffs or make clear optimal progression intentionally |
| Frequent unexpected negative balances | Server ledger reconciliation | Likely duplicate deductions, race or save bug |
| Rare items saturate after new content | Supply per active player over time | Rarity, collection sinks, direct reward placement, price/value coherence |

## Bottom line

A balance change is not 'raise all prices 5×'. It is: identify a pacing problem, trace the resource flow causing it, predict impact for each archetype, test the smallest change, measure time to afford and repeat play, preserve trust.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/03_SCALING_CURVES_UPGRADES_AND_PRESTIGE.md -->

# 03 — Scaling, upgrades, pricing curves, prestige, and pacing

This chapter is a *math-backed design toolkit*, not a recommendation that all games use exponential costs.

## Before choosing a formula: name the experience you want

Three common economic pacing goals:

1. **Early generosity:** visible improvement nearly every few actions and no confusing waiting.
2. **Middle game:** alternating short wins and longer project goals; ideally 2+ viable spending choices.
3. **Late game:** prestige, mastery, expression, social value or novel strategy. Merely adding zeros to prices is not satisfying endgame.

The price curve is subordinate to these goals and to how reward rate scales with upgrades.

## Common formulas and their uses

| Type | Equation | Advantages | Risks |
|---|---|---|---|
| Linear cost | `C(n)=a+b*n` | Easily understood, simple | Affordability becomes trivial if earnings multiply |
| Geometric cost | `C(n)=C0 * r^n`, r>1 | Predictable increasing gaps, common in incrementals | Explosive numbers, bad with slow rewards |
| Power cost | `C(n)=C0*(n+1)^p` | Slower acceleration than exponential, adjustable | Can flatten when income grows exponentially |
| Piecewise tier | `C(n)=base[tier]*(growth)^step` | Control specific unlock pacing | Boundary discontinuities need care |
| Diminishing benefits | `B(n)=Bmax*(1-exp(-k*n))` | Prevents infinite power creep | Players may feel upgrades become pointless |
| Multiplicative output | `R(n)=R0*q^n` | Strong compounding fantasy | Can overpower world too quickly |
| Softcap | beyond cap `effective(x)=cap + alpha*(x-cap)` | Keeps outliers under control | Undisclosed hidden softcaps damage trust |

Beware treating `C0*r^n` as a complete economy. If reward production scales with `q^n`, the *effective effort* for upgrade n behaves roughly like `(r/q)^n` loops, excluding other rewards. If `r≈q`, upgrades can have constant effort; if `r>q`, grind rises exponentially; if `r<q`, upgrades become progressively easier. Tuning only price and ignoring reward growth produces terrible pacing.

## Affordability in loops, not currency digits

At upgrade level `n`:

`Expected loops to next purchase ≈ (C(n)-wallet) / expected reward per loop at level n`.

Example A: upgrade price doubles, reward per loop doubles: price rises but **effort per upgrade may stay flat**. Example B: price triples, reward doubles: relative effort grows 50% every tier (3/2). Example C: price doubles, reward grows 3×: purchases accelerate and can reach saturation rapidly.

### Worked example (hypothetical)

Start price = 100 coins, cost growth r=1.6, base earning 25/loop, reward growth q=1.35 after each upgrade.

| Upgrade n | Price C(n) | Coins earned per loop | Expected loops for price (ignores carryover) |
|---:|---:|---:|---:|
| 0 | 100.0 | 25.00 | 4.00 |
| 1 | 160.0 | 33.75 | 4.74 |
| 2 | 256.0 | 45.56 | 5.62 |
| 3 | 409.6 | 61.51 | 6.66 |
| 4 | 655.4 | 83.04 | 7.89 |
| 5 | 1048.6 | 112.10 | 9.35 |

This **very roughly** grows grind 1.185× per upgrade, because 1.6/1.35 ≈1.185. Whether that is enjoyable depends on action variation and reward feedback. Use carryover and random payouts in simulation.

## Return on investment (ROI) for an income upgrade

`Payback loops = upgrade price / (new average reward/loop - old average reward/loop)`.

Hypothetical 600-coin upgrade changes 50→75 coins per loop: +25 coins/loop; payback = 24 loops. If a casual user plays 8 loops per day, payback takes ~3 active days. If game has 20 meaningful loops total, that purchase is nearly useless. Utility isn't just ROI, though: faster movement or new capabilities can be intrinsically fun.

**Beware multiplicative buffs stacking:** 2× cash + VIP 1.5× + event 3× + rebirth 2× = 18× output, not 8.5×. Define mutually exclusive buffs, additive categories, caps, or deliberate scaling. Simulate the true maximum stack.

## Piecewise pacing design

Start by filling a **time budget sheet**:

| Milestone | Desired *active* time since start (illustrative only) | Required action diversity | Core feeling |
|---|---:|---|---|
| First satisfying reward | <1 min | 1 | 'I understand this' |
| First meaningful upgrade | 2–4 min | 1–2 | 'I became stronger' |
| First meaningful choice | 5–10 min | 2+ choices | 'I have agency' |
| New mechanic / tier | 12–25 min | 2–3 | 'The world changed' |
| First return-session goal | after natural stop | 1 persistent goal | 'I know what to do next' |
| Long-term aspirational goal | weeks | mastery/social/progression | 'There's a journey' |

These time windows are **prototyping hypotheses**, not industry benchmarks. Tune them to the actual game genre and measured session lengths. Do not treat 3-minute 'first upgrade' as universal.

If a progression tier takes 30 minutes but typical active session is 12 minutes, split it into meaningful sub-goals that persist across sessions; otherwise players leave thinking they achieved nothing.

## Rebirth and prestige: reset is a price, not an entire feature

A healthy prestige offers *new decisions, new feedback, or a changed power curve*. Formula option: lifetime earnings thresholds for prestige rank n: `T(n)=T0*g^n`. Prestige bonus `1 + b*n` can become less meaningful as n rises; consider access to new mechanics or specialization. Check resets don't delete favorite collectibles or make early chores tedious. A bad rebirth is 'lose everything to earn the same money slightly faster'.

## Time gates vs engagement gates

- **Time gate:** wait X real hours. Great when used as anticipation around a meaningful payoff; bad when blocking all gameplay.
- **Action gate:** complete Y interesting repetitions. Great if interactions remain varied; bad if an AFK macro suffices.
- **Skill gate:** demonstrate mastery. Great for motivated players; may need an accessible alternative.
- **Social gate:** rely on other players. Can add life but can be disastrous for solo-first experiences.
- **Collection gate:** acquire a set. Gives a visible target; rare drop bottlenecks may become punishing.

Test the gate as *experienced frustration*, not only objective elapsed time.

## Failure and loss tuning

Expected earned reward per attempt: `p_success*reward_success + (1-p_success)*reward_failure - expected_cost`. If reward_failure=0 and `p_success` differs sharply by device/skill, new players may face wildly different economies. Consider partial-progress rewards to preserve agency and reduce dead sessions. Never tune success probability against only top player skill.

## When to stop escalating digits

Signs: price readability problems, no new decisions, two-minute old-game chores per reset, zero variation in repeated action, earnings so large that pickup animations feel meaningless, new users demotivated by seeing unreachable figures. Introduce horizontal progression (styles, challenges, collections, skill) instead of extra numerical inflation.

## Spreadsheet/simulator knobs to expose

Base rewards, chance of failure, reward variance, cost curve, production multiplier, offline earnings, passive cap, event payouts, daily gifts, quest payouts, currency purchase, player hours, item set rarity, pity logic, prestige thresholds and caps. Pair every knob with user-experienced milestones and objective telemetry.

Cross-check with: https://create.roblox.com/docs/production/game-design/balance-virtual-economies and https://machinations.io/docs/framework-basics . See included simulation script in `11_Lab_Tools`.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/04_RANDOMNESS_RARITIES_FAIRNESS.md -->

# 04 — RNG, rarity, collection and probability without broken economies

Randomness can introduce surprise. It does NOT independently create good play. The player must enjoy acquiring, using, trading (if allowed), displaying, or deliberately pursuing the outcome. Good RNG produces varied stories; bad RNG becomes an opaque grind.

## Probability sanity check

For independent pulls with rare-item chance `p`:

- Probability of **no** rare in n pulls = `(1-p)^n`.
- Probability of **at least one** rare in n = `1-(1-p)^n`.
- Expected number of pulls until first rare = `1/p`.
- The **median** time to first rare is the smallest `n` with `1-(1-p)^n ≥ 0.5`, approximately `ln(0.5)/ln(1-p)`.

Example with `p=1%` (not a recommended drop rate): expected first rare = 100 pulls; after 100 pulls, chance of having received at least one = `1 - 0.99^100 ≈ 63.4%`; **36.6%** still have none. A displayed '1 in 100' is not a promise of one in 100 attempts.

If each roll costs 2 minutes, 100 pulls is ~200 active minutes. If runs are 10 seconds, only ~17 minutes. **Probability must be evaluated with time-to-pull** and how long a user actually plays.

## Expected value does not guarantee a good experience

A pack cost of 200 coins with nominal reward expectation 250 coins looks generous. But if 99% of outcomes are worth 10 and 1% worth 24,010, most players lose value. **Median, percentiles and worst-case drought** affect perceived fairness more than arithmetic mean. Distinguish value in actual gameplay, resale value and visual prestige.

## Pity and protection mechanisms

- **Hard pity:** guaranteed rare at a fixed threshold n. Simpler to explain, sets maximum drought.
- **Soft pity:** increasing probability after threshold; must calculate and disclose conditional outcomes where required.
- **Duplicate protection:** reroll or convert duplicates to materials; may alter rarity supply drastically.
- **Collection crafting:** every attempt creates progress toward a deterministic long-term reward, even with bad luck.
- **Direct goal route:** offer a nonrandom path to aspirational item, especially when random rewards are paid.

For pity with a capped n guarantee, expected attempts can be calculated as `E[N]=Σ_{k=0}^{n-1} P(N>k)`. If the chance changes with k, do not use simple `1/p` or an unchanged published base drop rate. For duplicate protection, outcomes become player-state dependent; odds must be recalculated if relevant policy requires it.

## Rarity is a stock-flow problem

`Expected new copies of item/day = eligible pulls/day × actual item probability`, plus event grants/trading changes. An item can be 1 in 10,000 yet common in a game with millions of daily pulls. Relative supply per *active collector* matters more than the headline odds.

Track: pulls per active user, outcomes by tier, per-user dry streak P50/P90/P99, duplicate share, items minted/destroyed, collection completion rate, rare item usage, and abandoned sessions after disappointments. For trading economies also monitor listing depth, realized sale price, gross transfers, transaction tax and suspicious duplications.

## Player trust and Roblox policy

**Roblox requires probability disclosures for paid randomized virtual items**, including indirect Robux-purchased currency and paid luck modifiers. Actual numeric probabilities of possible final outcomes must be clear and accurate. Restricted players must be handled with `PolicyService` (`ArePaidRandomItemsRestricted`) and relevant trading restrictions. The policy discusses specific alternative treatments. See: https://create.roblox.com/docs/production/monetization/paid-random-items . 

The presence of a free route does **not** automatically remove policy obligations from paid routes. A 1-in-N aesthetic label is not a substitute for the required actual disclosed odds where paid RNG applies.

## Responsible design

Don't manipulate players into escalating spending during disappointment. Avoid paid 'near miss' theatrics that imply a prize almost happened when it could not, fake odds, surprise purchase prompts, exploitative countdowns, and social shame for not buying. A transparent pity system, visible collection goals, useful commons, and deterministic progress can make RNG exciting without making frustration the monetization engine. Research links youth loot-box engagement to problematic gambling indicators; cross-sectional associations do not prove individual causation. Evidence: https://www.sciencedirect.com/science/article/pii/S0306460326001486 and https://pubmed.ncbi.nlm.nih.gov/31881408/ .

## Tests

1. Is the 90th-percentile first-rare time tolerable for the intended audience?
2. Does 100% duplicate conversion crash the value of crafting materials?
3. What happens with maximum purchase buffs during a 2× event?
4. Would a player still enjoy 10 attempts with only ordinary rewards?
5. Are commons satisfying to use or merely trash?
6. Are odds truthful for every permitted purchase path and user state?



---

<!-- Source chapter: 10_Metrics_Economy_Retention/05_STATISTICS_EXPERIMENTS_AND_CAUSALITY.md -->

# 05 — Actual statistical reasoning for live games

A/B tests are the right tool when a balance or UX change has ambiguous impact. Simple before/after comparisons are vulnerable to release hype, weekday mix, acquisition changes, seasonality, other experiments, external trends and platform changes. Roblox provides [Experiments](https://create.roblox.com/docs/production/experiments), [Configs](https://create.roblox.com/docs/production/game-design/analytics-essentials), and analytics to support iteration.

## The A/B test contract

Before launch write:

- **Hypothesis:** 'Lowering first-upgrade price from 400 to 250 improves first upgrade completion, thereby increasing D1, without reducing session depth.'
- **Population:** new users first joining after test start, consistent platform/source inclusion criteria.
- **Unit of randomization:** account-level persistent assignment; for shared-world mechanics, consider spillover and cluster assignment.
- **Primary success metric:** D1 for a fully matured new-user cohort (or first-loop completion for quick iteration).
- **Mechanism metric:** first-upgrade acquisition rate, active seconds to purchase.
- **Guardrails:** session survival, fail/save errors, earnings saturation, player complaints, payer behavior.
- **Stop plan:** minimum eligible cohort size, fixed analysis window, handling of multiple metrics, no repeated uncorrected peeking.
- **Decision threshold:** smallest improvement worth shipping, uncertainty interval, cost of a false positive.

## The most common statistics mistake

Testing 17 variants, checking every hour, and shipping the highest observed metric gives false confidence even if no variant truly helps. Multiple testing and peeking increase false-positive risk. If you can't preregister a properly powered test, label the result exploratory and replicate. Do not treat 'P < 0.05' as a magic game quality certificate.

## Understand sampling uncertainty

For a binary return metric, with n new users and observed proportion p, simple approximate standard error is `SE(p)=sqrt(p*(1-p)/n)`. For two independent cohorts A and B, `SE(pB-pA)≈sqrt(pA(1-pA)/nA + pB(1-pB)/nB)`. An illustrative 95% interval is estimated difference ±1.96 SE, under standard independence/large-sample assumptions. Prefer suitable experiment-platform methods when available.

**Worked purely fictional example:**

- A: 1,000 new users, 300 returned D1, 30%.
- B: 1,000 new users, 350 returned D1, 35%.
- Difference = +5 percentage points, relative uplift 16.7%.
- SE≈2.09pp; approximate 95% difference interval ≈ +0.9pp to +9.1pp.

That is more informative than shouting 'up 17%!'. Small cohorts may produce broad intervals that still include substantial harm; the decision must account for economic impact and guardrails. If user assignment is not random or retention days are immature, the confidence interval itself doesn't cure bias.

## Median versus mean and tails

Economy wallets are often long-tailed. Compute P10/P25/P50/P75/P90/P99, not just averages. `mean price-afford time=12 minutes` could conceal 25% of new players who never buy an upgrade; classify never-purchased separately instead of dropping them. For time-to-event, censor players who haven't yet progressed at observation end. Survival analysis (Kaplan-Meier-style) is often more appropriate than averaging only completers, because that creates survivorship bias.

## Cohort lifetime value and forecasting

30-day revenue per *original* new user cohort is observable after maturation; 'true LTV' is a prediction requiring retention/revenue decay assumptions. Forecast with a low/base/high scenario. Avoid assuming old viral cohorts behave like new paid cohorts. Measure acquisition spend/earned revenue with matching currency/cost basis and attribution model. A positive in-game Robux ratio does not imply positive real-world profit after creator compensation and platform policies.

**Example of estimated payback sensitivity (all fabricated):** If acquisition costs 8 Robux per new player; 30-day cohort revenue is 10 Robux/player *gross spent*; conversion to developer-earned net receipts may make payback negative. Need **net** realized income, not price tags. This is a warning against naive ROAS comparisons.

## Difference-in-differences / interrupted time series (observational fallback)

When randomization is impossible, compare a treated group and similar untreated group before and after a change: `(After_treated−Before_treated)−(After_control−Before_control)`. This only approximates causal impact under assumptions such as parallel trends, no other shocks, consistent event definitions, and limited spillovers. Never label an observational association 'proved'.

## Power before polish

If you have dozens of new users daily, an experiment on D30 requires long observation and will be noisy. Instead, detect huge problems with first-session action funnels and usability interviews; then check D1 as sample accumulates. Do not claim an invented global 'D1 of 30% guarantees success'. Official Roblox similar-game benchmarks are conditional, and discovery includes multiple personalized signals. See https://create.roblox.com/docs/production/analytics and https://create.roblox.com/docs/discovery .

## Robust diagnostic process

1. Check metric instrumentation and maturity.
2. Check client/server errors, save failures, performance regressions.
3. Look for cohort/source/device mix changes.
4. Identify a specific funnel stage, not merely D1.
5. Form several competing explanations.
6. Choose the smallest variable change that distinguishes them.
7. Preregister the metric and guardrails.
8. Run or replicate; then decide with uncertainty.

## What not to 'optimize' without context

Session duration can rise because of AFK; coin sinks can rise because of punitive mandatory fees; cash purchases can rise because a new update impoverished free players; a daily streak can inflate returns while making users resent the game. Qualitative interviews, player wellbeing and play quality are first-class guardrails.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/06_DOPAMINE_MOTIVATION_AND_NON_EXPLOITATIVE_ENGAGEMENT.md -->

# 06 — Reward psychology: designing delight instead of addiction

## The phrase 'induce dopamine' is an oversimplification

Dopamine isn't a single player-happiness meter that can be raised with particles, timers, or a rare-drop sound. Foundational reward-learning work by Wolfram Schultz describes dopaminergic responses to **deviations between predicted and observed rewards**; Kent Berridge and colleagues distinguish motivational *wanting*, hedonic *liking*, and learning. Reward uncertainty can influence anticipation, but more uncertainty is not automatically more fun, better for retention, or safe. References: [Schultz 1997](https://www.sciencedirect.com/science/article/pii/S0959438897800074); [Berridge et al. 2009](https://pmc.ncbi.nlm.nih.gov/articles/2756052/); [Robinson & Berridge 2025](https://www.annualreviews.org/content/journals/10.1146/annurev-psych-011624-024031).

The practical objective is **meaningful anticipation, satisfying execution, recognition of accomplishment, and genuine reasons to return**. These are design goals, not promises about specific neurochemical effects.

## Four ingredients of a satisfying reward moment

1. **Agency:** the player did something (chose, aimed, timed, risked, mastered).
2. **Legible consequence:** the world reacts immediately, clearly and proportionately.
3. **Value:** the outcome helps the game fantasy, not just an arbitrary larger number.
4. **Continuation:** the new state changes what the player wants to attempt next.

A dramatic 4-second chest animation without value or player choice can become tiring. A simple clean hit with clear physical impact and a tactical advantage may remain fun for much longer.

## Intrinsic motivation research

Self-determination theory (Ryan, Rigby, Przybylski, 2006) links game enjoyment and motivation to the experience of **competence** (I can get better), **autonomy** (I choose), and **relatedness** (I belong or interact meaningfully). The literature has limitations and debates; avoid treating these as a plug-and-play biological checklist. Source: https://selfdeterminationtheory.org/research/virtual-environments-and-video-games/ and research critique https://arxiv.org/abs/2405.12639 .

**Translate to mechanics:**
- Competence: visible skill growth, readable mistakes, better outcomes for mastery, reachable challenge.
- Autonomy: strategic routes, ways to spend, collectible targets, loadouts, optional side goals.
- Relatedness: observable player achievements, collaborative objectives, friend-play, fair competitions.

## Feedback hierarchy: communicate before decorating

Every successful action should answer, as quickly as practical:

**Did it register? → What happened? → Why does it matter? → What can I do next?**

Stack feedback layers from functional to expressive:

- Immediate input confirmation: character/tool response even with sound muted.
- Spatial consequence: hit reaction, recoil, bounce, displacement, contact animation.
- Value confirmation: +resource, target change, progress increment.
- Brief celebration: particles, trail, shader or screen-space accent aligned with reward magnitude.
- Closure: animation resolves promptly and returns control.

For small repeated actions, avoid long compulsory cutscenes or camera control theft. For rare high-impact achievements, a slightly longer celebration may be justified, ideally with skip/accessibility options.

## Anticipation without manipulation

**Good anticipation:** a clearly signposted upgrade that the player can work toward and see progress on; a boss whose attack telegraphs create suspense; a collection whose remaining targets are visible; an optional limited event whose time and rewards are genuinely accurate.

**Risky manipulation:** opaque randomized pricing, synthetic near-misses, aggressive streak penalties, deliberately underpowered free play to force a sale, guilt-based social pressure, rewards withholding until frustration, false scarcity. These can yield short-term metrics while harming experience and trust, especially on a platform used by minors. Roblox disallows misleading countdowns and recommends avoiding high-pressure monetization language with minors: https://create.roblox.com/docs/production/monetization .

## Reward rhythm and surprise design (hypotheses to test)

- **Micro feedback** with every major action, not every animation frame: contact, score, pickup, placement.
- **Small guaranteed successes** early: a first win helps learn the system.
- **Visible short goal**: one attainable next target, not a screen of 40 upgrades.
- **Occasional surprise**: alternate events, cosmetic variants or emergent social moments, not constant slot-machine behavior.
- **Earned mastery**: precision bonuses, route efficiency, combo skills, timing.
- **Rare celebration proportionate to rarity**: three layers can suffice (anticipation → reveal → settle).
- **Contrast**: common rewards fast and pleasant; unusual rewards distinct but not so loud that they become visual noise.

The actual intervals must come from test data, not a universal dopamine timing table. No credible peer-reviewed study gives a magic 'sparkle every X seconds' formula that ensures retention.

## Practical player interviews

Ask after a playtest: 'Which moment felt best? What were you trying to do then? When did you feel in control? When did you feel forced to wait? What would make you choose to return tomorrow?' Don't lead with 'Did our dopamine effects work?' Record observed behavior separately from self-report.

## Wellbeing guardrails

Let players stop at natural breakpoints; preserve progress; avoid streaks that punish reasonable absence; make notifications useful rather than incessant; don't disguise chance or paid offers; avoid manipulative pressure on children. A healthy return is **I want to play that again**, not **I fear losing something if I don't log in**.

## Related reading

- https://www.sciencedirect.com/science/article/pii/S0306460326001486 (2026 systematic review of loot boxes and adolescents; associations ≠ definitive causation)
- https://create.roblox.com/docs/production/game-design/onboarding
- https://create.roblox.com/docs/production/game-design/onboarding-techniques
- https://create.roblox.com/docs/production/game-design/introduction-to-quest-design



---

<!-- Source chapter: 10_Metrics_Economy_Retention/07_GAME_FEEL_FEEDBACK_AND_SATISFYING_SYSTEMS.md -->

# 07 — Game feel lab: designing a satisfying action

**Research base:** GDC's [Juice It or Lose It](https://www.gdcvault.com/play/1016487/juice-it-or-lose), [Game Maker's Toolkit: Why Does Celeste Feel So Good to Play?](https://www.youtube.com/watch?v=yorTG9at90g), Roblox [Onboarding Techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques) and [UI/UX](https://create.roblox.com/docs/production/game-design/ui-ux-design). Game-feel patterns below are analysis and prototyping heuristics, not a fixed set of mandatory effects.

## Game feel isn't the count of VFX

A game feels satisfying when player intent, game response, and resulting world state connect reliably. **Input → action → contact → reaction → outcome** must be legible and responsive. Excessive screenshake, blocking reveals, poorly timed sounds, or overlapping UI can hide causality and make the interaction feel worse.

## The feedback pipeline

| Stage | Goal | Good signs | Failure modes |
|---|---|---|---|
| Input | Signal control immediately | Character/tool begins response | Unexplained input delay |
| Wind-up | Convey force & timing | Short anticipation, readable timing | Excessive animation lock |
| Contact | Make result decisive | Contact spark, pose change, sound transient | No spatial consequence |
| Recoil/impact | Emphasize strength | Local camera impulse, object bounce | Global camera shake overload |
| Reward | Confirm player value | Collection entry, currency fly-to-wallet | Unexplained UI number jump |
| Settle | Return to game loop | Quick spring-back, controls restored | Stuck overlay or lingering particles |

**Design order:** action responsiveness > readability > audiovisual layering > spectacle. A beautifully animated event that causes a softlock is not polished.

## Anatomy of a satisfying pickup

1. World object already shows that it is interactable.
2. Player input is confirmed immediately.
3. Item lifts toward the receiver along a curved or direct path (short and predictable).
4. Target HUD/inventory entry highlights at arrival, not at an unrelated random time.
5. Quantity increases exactly once; no ghost animation from duplicate server event.
6. Audio has a quick attack and distinct timbre. Muted-game users still understand via motion.
7. Input is available for the next action promptly.

Avoid simulating literal physics when a controlled tween is more reliable across low FPS, mobile and network delay. Physicalizing a digital reward should increase understanding, not create gameplay latency.

## Animation shaping (tool-independent)

**Anticipation:** small scale down/back or weight shift before strong action.
**Impact:** brief squash/stretch, flash, punch and displacement aligned to event origin.
**Overshoot:** let a reward card or upgrade number pass its final size then settle.
**Secondary motion:** lagging accessories, trailing particles, subtle aftershock.
**Contrast:** common actions use compact effects; rare events have more layers.
**Completion:** a readable rest state and a clear next affordance.

Hypothetical timings for playtesting (never universal laws): input recognition within one or two rendered frames if local controls permit; contact accent 0.06–0.15s; micro-impact reaction 0.1–0.3s; common reward settle under ~0.6s; rare animation can be longer if optional/skippable. Reduce durations if they repeat every few seconds and block play.

## 'Juice' with discipline

GDC's famous [Juice It or Lose It](https://www.gdcvault.com/play/1016487/juice-it-or-lose) demonstrates how modest effects can turn a simple action into an expressive experience. Its lesson is NOT 'add effects forever'; it's to make an action's feedback more powerful and communicative. Grade each effect by *functional clarity*, *fun at 100 repetitions*, *performance cost*, and *accessibility*.

## Playtest without sound first

Ask: Can a player tell they succeeded without any audio? Can they tell why they lost? Can they distinguish normal rewards from rare ones at phone resolution? Can they press the next button before the celebration overstays? Does the camera remain under control? Does the reaction originate where the player looked and acted?

## Celeste's insight: forgiveness beats raw spectacle

GMTK examines Celeste's player-friendly systems such as buffered inputs and coyote time (for jumping just after leaving a platform). For other genres, analogous forgiving systems include forgiving tackle ranges, small input buffers, fair collision and forgiving timing windows. They should preserve challenge while reducing frustration from imperfect inputs. This is a **transferable design analogy**, not evidence these exact solutions work in every Roblox game.

## Feedback for failure

A failure needs three pieces: what happened, why, and next chance to improve. An instant reset plus readable mistake is often better than a long ragdoll and five-second cooldown. If a guard catches the player, communicate detection direction and mistake; respawn promptly; avoid total progress loss unless explicitly central to risk fantasy.

## Accessibility and performance

Avoid flashing full-screen effects, use option to reduce shake and particles, respect lower-end hardware, scale readability across devices, and allow animation skip for repeated reveals. Performance regressions are part of game feel, not a separate QA concern. Roblox's onboarding documents emphasize legible feedback with visuals because many players play without relying on audio.

## A reusable 'feel scorecard' (0–5 each)

Responsiveness, spatial causality, clarity without sound, emotional peak, return-to-control, mobile readability, repetition tolerance, performance. Iterate on the lowest scores first. This is an internal playtest rubric, not an industry validated scale.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/08_RETURN_RETENTION_SOCIAL_AND_LIVEOPS.md -->

# 08 — Why players voluntarily return: a retention operating system

Players return because the experience offers something desirable **today** that it didn't fully deliver yesterday. That can be mastery, unfinished progress, new content, another player, experimentation, collection, status, or genuine social play. 'Forced daily rewards' are not a substitute for any of these.

## Three different retention problems

**First-session survival:** Can I understand the premise and perform the fun action without confusion, bugs, or friction? Focus on first meaningful success, controls, visual clarity and expectation match. Roblox specifically recommends accessible FTUE and compares new-user first-session survival by elapsed minutes.

**D1 and D7:** Was the first experience satisfying? Is there a clear next objective and progression? Are players empowered to try different approaches? Roblox discusses D1 in relation to onboarding and D7 in relation to progression; they're diagnostic associations, not proof of single causes.

**D30+:** Are there aspirational goals, social ties, expanding content, mastery, collection and meaningful variety? Late-game content and regular LiveOps matter, but can be outweighed by poor underlying loop.

Docs: https://create.roblox.com/docs/production/analytics/retention and https://create.roblox.com/docs/production/game-design/liveops-essentials .

## The four layers of repeat play

1. **Action pleasure:** I enjoy performing the repeated interaction.
2. **Growth:** Practice or investment changes my capabilities or options.
3. **Ownership/story:** I acquire identity, possessions, memories, rivalries, completion, stakes.
4. **Future possibility:** Tomorrow has a meaningful new goal, event or social encounter.

A design that relies on only the fourth layer (daily bonuses) is fragile. A robust core loop should survive removal of streaks, shops and limited-time urgency during prototype tests.

## A positive session arc

`Enter → Reorient to goal → Execute enjoyable action → Receive feedback → Make progress → Reach a natural stopping point → See a clear next goal`.

Player exits should not feel like defeat by a menu; allow progress auto-save and show what was achieved. Provide a *reason* to return without making today's session feel unfinished because the game artificially withheld rewards.

## Retention levers and evidence quality

| Mechanic | Why it might work | Main risk | How to measure |
|---|---|---|---|
| Next-upgrade preview | Concrete next target | Goal too far away | Goal click + upgrade latency + D1 |
| Visible collection | Completion and identity | Endless duplicates | Collection progress, frustration reports, D7 |
| Daily rotating challenges | Low-cost session variety | Chore fatigue | Participation and D7 uplift by cohort |
| Social co-play | Friends generate emergent content | Harassment, nuisance, unfairness | Intentional co-play, satisfaction, retention |
| Short event with new modifier | Novelty in familiar mechanics | Economy inflation | Participation, feature re-use, post-event D7 |
| Mastery goals | Competence and achievement | Excludes low-skill players | Practice attempts, success curve, segment retention |
| Lightweight season track | Medium-length goals | FOMO, high production burden | Tier completion distribution, later returns |
| Offline progress | Returning feels productive | Trivializes active play | Claim rates, active loops after login |
| New content cadence | Reasons to revisit | Endless treadmill for solo dev | New/returner cohorts, update ROI |

All mechanisms are hypotheses unless tested for a given game.

## Fair difficulty and fail recovery

A productive difficulty curve has clear failure and quick reattempts. The player should understand the next improvement path. Difficulty ramps should be based on demonstrated player skill or tier, not only currency. Examine failure per loop by level, time-to-retry, quit-on-failure, and win/loss by device. A high difficulty game can retain an audience when mastery is central; simplicity isn't an excuse for a trivial or automatic experience.

## Social retention without forced dependency

Give solo players a complete loop. Let other players create visibility, collaboration and emergent strategy, not block access. Good patterns: visible achievements, optional shared goals, trading only with strong safeguards, cooperative risk-reward tasks, races with fair entrants. Avoid spammy invite prompts and invented friend-pressure incentives. Roblox has described an Adopt Me! social reward experiment where friend-request spam led to negative behavior, illustrating incentive spillovers; see [Roblox experimentation case study](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform).

## LiveOps cadence: what exactly changes?

Split updates into **content cadence** (new variations within existing systems), **major feature** (new strategy/role), **quality-of-life**, and **bug/performance**. Roblox names all four as core to LiveOps. Choose a schedule the team can sustainably maintain; a single developer cannot promise weekly map rebuilds without sacrificing design quality. Build a repeatable update template so each cycle tests one question rather than shipping a pile of unrelated additions.

Recommended internal plan for a small developer (hypothesis, not Roblox guidance): weekly lightweight balancing/bugs, content variations every 2–4 weeks, and larger features only when baseline retention justifies them. Don't force the schedule if it damages production health.

## Seasonal design without economy shocks

Event proposal checklist:
- What returning-player fantasy is refreshed?
- Does it change gameplay or merely add a reward?
- What resources are minted and destroyed?
- Are cosmetics, skill goals, or event-only currency safer than permanent income multipliers?
- Which cohorts benefit, and will a late entrant still have fun?
- What happens to the game on the **day after** the event?
- Are event dates and scarcity claims truthful?

## Diagnosis guide

**Low D1?** Observe first joins, check first-loop clarity/technical issues; don't add daily rewards as the first solution.

**Good D1, low D7?** Explore progression pacing, unfinished goals, second-session value and repeatability.

**Good D7, low D30?** Survey veterans; test horizontal depth, social variety and content lifecycle rather than simply multiplying incomes.

**Players play longer only while events run?** Check whether event rewards compensate for an uninteresting baseline; compare post-event return and gameplay engagement.

**Higher daily visits but more complaints?** Check for coercive streaks and grinding; drop them if the experience becomes worse.

## A 7-day retention research protocol

Day 1: playtest with 5 new players on different devices; observe; do not coach.
Day 2: inspect first session survival and funnel steps; fix one high-volume friction.
Day 3: analyze source mix and D1 mature cohorts; prepare hypothesis.
Day 4: alter one progression or goal presentation via experiment/config.
Day 5: gather qualitative reports, active action rate and failure signals.
Day 6: review outcome with uncertainty, do not claim causality from tiny sample.
Day 7: write decision log and next hypothesis. D7 outcome needs *later* cohort maturity; this protocol only begins collecting it.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/09_OCT_2026_ROBLOX_TRENDS_AND_MARKET_METHOD.md -->

# 09 — Roblox trends in October 2026: observations vs opportunities

**Date checked:** October 15, 2026. **Caution:** Rankings and CCU move throughout the day and depend on device, geography, and personalization; the Roblox charts snapshots indexed by search can disagree even one day apart. This page records directional evidence, **not permanent genre popularity rankings**. Do not make a launch decision from one snapshot.

## Strongest confirmed platform trend: longer-lasting value in discovery

Roblox's June 15, 2026 announcement reports expanding Recommended For You beyond a 7-day focus to **28 days** of longer-term user value: https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox . September 11 RDC 2026 emphasizes **age-aware discovery** and long-term retention, noting that younger players may enjoy shorter-form play whereas older players can prefer deeper persistent experiences: https://about.roblox.com/newsroom/2026/09/rdc-2026-the-world-needs-more-play . This makes one-hour novelty tricks a risky sole strategy. A small game should aim for a *simple entry and a genuine reason to return*.

## Observed game categories and illustrative titles

Official Roblox public charts observed in web-indexed October 2026 snapshots include long-standing persistent worlds and RP (Brookhaven, Adopt Me!), collection/steal-and-return formats (Steal An Egg, Break and Steal an Egg, Steal a Brainrot), survival/horror (99 Nights in the Forest, Dandy's World), skill/PvP arenas (RIVALS, Murder Mystery 2, Jujutsu Shenanigans), speed/obby loops (+1 Speed Keyboard Escape), fishing/collection (Fisch, Fish It!), and tycoon/simulation variants. These are **examples from chart snapshots**, not proof of their underlying revenue, D1/D30, successful advertising or exact mechanics. See https://www.roblox.com/charts?SortFilter=1&TimeFilter=0 .

Roblox's **September 2, 2026 Fall Games Preview** also spotlights FPS, strategy, racing, sports/football, role-play, horror and multiplayer arena games. That preview reveals platform investment and creative diversity, not demand forecasts: https://about.roblox.com/newsroom/2026/09/roblox-fall-games-preview .

The **2025 official search replay** lists Brookhaven, Grow a Garden, and Steal a Brainrot as leading searches, plus wide interest in sports, horror, survival and shooters; this is 2025 search data, **not** current 2026 CCU: https://about.roblox.com/newsroom/2025/12/roblox-replay-decoded-search-style .

## Trend = demand × saturation × fit × durability

Before committing, build a competitor sheet of 10–20 games in a narrow subcategory:

1. Promise in title/icon; what a five-second clip demonstrates.
2. First input and reward time measured by playing the game.
3. Central action and secondary loop.
4. Currency and progression structure.
5. Sources of genuine variability, player choice and social stories.
6. Active player estimate from chart snapshot (date/time) and rating, where available.
7. Recency, frequency, and nature of updates.
8. Mobile/console friction and technical performance.
9. Common critical reviews and unmet needs; claims are not verified facts.
10. Solo-dev production cost and ability to build *a different fantasy*.

A sudden CCU spike can come from promotion, events, seasonality or platform promotion. Don't label it growth unless several timepoints corroborate. A strong mature game doesn't prove its genre is open to entrants: incumbency and network effects matter.

## A repeatable trend-watch protocol

**Weekly:** Capture Roblox official charts on the same weekday and region/device, including *Top Trending*, *Top Playing*, and *Most Popular*. Record source URL, observed date, timezone, chart section, position, title, rating and stated CCU (if visible). Track early new entrants in the top 100, not just old giants.

**Monthly:** Review Roblox newsroom, roadmap, official Discovery docs, Search/Creator Hub new analytics, notable platform experiments, creators' public postmortems, and video conversations. Map each theme to market hypotheses. Only prioritize concepts whose *core action is compelling in an unpolished prototype*.

**Before idea selection:** Test 3 candidate fantasies with 5–10 target players each, study the best-fitting 10 competitors, evaluate mobile readiness and development burden, and check if players naturally repeat the key act without bonus rewards. A visually trendy premise is insufficient.

## Opportunity matrix (hypotheses, NOT predictions)

| Theme | Demand evidence | Possible opportunity | Risk for small studio |
|---|---|---|---|
| Carry/escape/extract | Several high-CCU 'steal' loop games | New motion challenge or player-skill variation | Crowded category and clone fatigue |
| Survival/horror | Long-running chart and preview examples | Short cooperative emergent situations | More complex AI and netcode |
| Low-input 'increase a stat' | Speed/escape chart appearances | Make moment-to-moment controls feel unusually good | Empty auto-click/idle design |
| Collect and trade | Collection games popular across years | Visible collection + deterministic goals + social status | Trading exploits and rarity saturation |
| Skill arenas | Strong recurrent PvP presence | Focused one-button mastery with depth | Matchmaking, balance, network prediction |
| Football/sports | Sports appearances and fall preview | Accessible short-session sports mechanic | Competition with highly skilled incumbents |
| Social roleplay | Evergreen incumbents | Niche social tools or playful micro-roleplay | Social-density cold start |
| 2D/turn-based | RDC 2026 announced new engine and notification tools | Smaller prototypes leveraging fresh platform support | New feature maturity / device support |

### RDC platform shifts worth monitoring

As of September 11 Roblox announced orthographic/2D tooling, turn-based notification systems beta planned in October, browser play later in 2026, and longer-term standalone/offline initiatives. Some are *planned*, not necessarily generally available today. Verify before using a feature as a production dependency: https://about.roblox.com/newsroom/2026/09/rdc-2026-the-world-needs-more-play .

## Trend-to-game-design translation

Don't copy a theme wholesale. Extract its psychological and mechanical contract: 'I can read the risk quickly', 'I show off something rare', 'I can try again instantly', 'My friends make unexpected situations'. Then ask: Can a single developer express that with a different fantasy and one memorable action? The next idea exercise should explicitly score **first-10-second clarity, 100-repeat tolerance, solo-first completion, progression robustness, social hooks, asset burden and market distinctiveness**.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/10_ECONOMY_DESIGNER_WORKFLOW_AND_STRESS_TESTS.md -->

# 10 — Professional balancing workflow: from spreadsheet to release

**Research roots:** Vili Lehdonvirta GDC 2014 sink design; Dan Hart's GDC 2011 *Balancing Your Game Economy: Lessons Learned*; Roblox economy balance guidance; Machinations system diagrams and feedback loops; community open-source simulators. The specific workflow is a synthesized method, not a claim that every successful Roblox developer follows it.

## Phase 1: paper design

Deliverables: 1-page fantasy, 1-minute action loop, resource inventory, economy sources/sinks network, session budget, progression milestones. Identify how a new player, a typical returning player and a veteran use each currency. Avoid adding paid items until the free progression is intelligible.

### Economy sheet structure

| Tab/CSV | Required columns |
|---|---|
| resources | id, spendable, earn_sources, sinks, tradeable, Robux_path, persistence |
| items | id, tier, category, output, rarity, sink_value, resale, unlock_rule |
| upgrades | id, level, price, cost_growth, output_growth, requirement, unlocks |
| rewards | action, base_reward, probability, cooldown, failure_reward, event_modifier |
| quests | id, frequency, objectives, reward, completion_probability |
| player profiles | profile, session_minutes, sessions/week, win_rate, spend_behaviour |
| event budgets | new_rewards, player_count, participation_rate, spending_destinations |
| telemetry | event, stage, unit, success_condition, segmentation_dimensions |

## Phase 2: solve the target time-to-milestone

1. Pick desired first successful loop and upgrade moments.
2. Estimate successful loops per active minute, accounting for travel, UI and failure.
3. Derive initial reward and price from desired attempts per milestone.
4. Derive growth rates using the ratio `cost_growth/reward_growth`.
5. Validate passive/time-gated paths by actual elapsed play/calendar time.
6. Cap unavoidable drudgery; add skills, options and content to support longer gaps.
7. Repeat for every player type. If the design works only at the mean, it does not work.

## Phase 3: simulate many players and extremes

Run seeded scenarios before implementation. Example included in `11_Lab_Tools/economy_simulator.py` and `example_economy_config.json`. Model distributions rather than exact identical sessions. The simulation cannot infer enjoyment or D1, and fictional player distributions are never 'industry norms'.

**Baseline**: normal earnings, normal prices, normal success chances.

**Rich-source event**: 2× weekend bonuses, extra quests, offline rewards, stacked passes. Ask whether first-week users skip the content ladder entirely and how veteran wallets change.

**Poor-performance segment**: low-end mobile players take longer to complete a loop, and are more likely to fail. Ask whether their economy falls behind despite similar intent.

**High-grinder segment**: near-maximum sessions, exploit-prevention controls, max upgrade levels, high wallet stock.

**Top-outcome unlucky player**: rare reward drought at P90/P99; measure worst-case affordability of a key item.

**Post-event drop**: rewards return to baseline after an event; is the base game still rewarding and do stockpiled wallets make purchases trivial?

**New payer**: rewards from Robux sources; verify no paywall necessary to access base loop; check bought value not instantly obsoleted by the next tier.

**Data corruption**: reconnect/save conflict, duplicate grants, negative balances, idempotency in receipt handling, item duplication. Economy security is economy design.

## Phase 4: test actual human behavior

Simulators assume player strategy, skill, boredom tolerance and purchase logic. Humans often hoard, buy inefficiently, switch goals, quit on frustration, or discover shortcuts. Conduct 5–10 observational sessions before extensive polish. Ask what players *wanted to buy* versus what spreadsheet thought they should buy. Track actual purchase preference by tier.

## Phase 5: launch minimal observability

Emit economy source/sink events server-side and maintain internal authoritative ledger. Add onboarding/progression funnels. Monitor wallet percentiles, price-to-wallet ratio, first-purchase latency, biggest production source, first-loop attrition and active progress. When rewards are traded, record transfers separately and detect irregular minting.

## Phase 6: balance with a decision log

For each candidate change: state symptom, competing causes, proposed parameter, expected effect by player type, instrumentation, A/B plan if sufficient volume, rollback option, and observed result. Use feature flags/config rather than emergency ad-hoc constants. A permanent reward nerf may be justified, but if players already spent time gaining progress, the change needs transparent communication and fairness assessment.

## Example two-dimensional sensitivity table

Explore `r_cost/r_income` and initial price-to-reward ratio independently:

| Cost growth / income growth | First purchase 2 loops | First purchase 5 loops | First purchase 10 loops |
|---|---|---|---|
| 0.95 | Early generosity, late saturation risk | Moderately paced then easier | High initial friction then relief |
| 1.00 | Same repeats-per-upgrade long term | Consistent upgrade effort | Constant high effort; early churn risk |
| 1.15 | Repetitions gradually lengthen | Growing mid-game friction | Grind can become severe |
| 1.40 | Dramatic grind growth | Rapid pacing wall | Likely excessive without richer alternate loops |

This table describes mathematical direction, not experimentally proven engagement outcomes.

## Reconciliation test

At any period boundary: `sum(ending_wallets)−sum(starting_wallets) = total_minted − total_destroyed + external_migration_adjustments` (adjust for players entering/leaving the sampled universe, transfers between sampled and unsampled players, returns/refunds, and data errors). Reconciliation failures often point to duplicate rewards or unmatched analytics, not a need to change economy prices.

## Reference: direct readings

- https://create.roblox.com/docs/production/game-design/balance-virtual-economies
- https://create.roblox.com/docs/production/analytics/economy-events
- https://www.gdcvault.com/play/1020524/Economic-Balancing-and-Improved-Monetization
- https://www.gdcvault.com/play/1015150/Balancing-Your-Game-Economy-Lessons
- https://machinations.io/docs/framework-basics
- https://github.com/Rytsia1/Game-Economy-Simulator
- https://github.com/GlorisMoon/game-econ-sim

Third-party repos are examples for study, not endorsed audited systems. Run code only after review; validate their assumptions independently.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/11_GAME_IDEA_RESEARCH_GATE_AND_SCORECARD.md -->

# 11 — The next stage: invent a *simple, buildable, market-aware* game

**Do not jump straight into the next idea yet.** The research stage should supply a disciplined design brief. We can score several original ideas after this library is complete; each must be evaluated against current market evidence and realistic solo-development constraints.

## The seven gating questions

1. **Hook:** Does the title/visual communicate the player fantasy in one sentence? Can the player *perform* its main action within seconds?
2. **Moment-to-moment fun:** Is the core action satisfying with placeholder models, no monetization and no collection ladder?
3. **Repetition:** Does that action offer challenge, emergence, meaningful choice or variation at repetition 5 and repetition 100?
4. **Progression:** Can upgrades change possibilities without invalidating skill or rendering the challenge trivial? Model time-to-afford.
5. **Return value:** Is there a reason to return besides loss aversion, coercive streaks or paid RNG?
6. **Production:** Can the first complete experience be built by one developer using simple geometry/meshes, high reuse and readable mobile controls?
7. **Market:** Is there documented demand for the fantasy and an understandable point of differentiation from mature competitors?

## Weighted decision matrix (internally proposed; not science)

| Dimension | Weight | How to score 1–5 |
|---|---:|---|
| Core action fun, even without progression | 25 | Independent playtest wants 'one more' |
| Immediate clarity/first-session execution | 15 | Stranger performs goal without lengthy explanation |
| Replayability and controlled variation | 15 | Fifth-to-100th loop can meaningfully differ |
| Realistic solo implementation | 15 | Minimal unique AI, netcode, maps, modeling |
| Progression economy is tuneable | 10 | Clear resources, predictable milestones, no runaway buffs |
| Voluntary D7/D30 reasons to return | 10 | Mastery, variety, social, long-term goal |
| Market distinctiveness + demand evidence | 10 | Competitor comparison, audience appeal |

Total = weighted average out of 5. Require minimum **3/5** in core action fun *and* practical implementation independently; don't rescue a weak core by polishing its UI.

## Game design experiment brief (copy, fill, test)

```text
Concept name:
Fantasy in ≤12 words:
Player's single repeated action:
Feedback and consequence of that action:
First 10 seconds sequence:
One complete 60-second loop:
What player can choose (not just click):
First upgrade effect on gameplay:
Mid-game new possibility:
Long-term return goal:
Solo-first behavior and optional social visibility:
One structural difference from comparable top games:
Production constraints (models, art, scripting, controls):
Currency sources and sinks:
Planned 3m/10m/30m milestone experience:
Most likely retention failure:
Hypothesis to test with 5 strangers:
Metrics tracked during prototype:
Stop/go test after prototype:
```

## Prototype must pass an uncomfortable test

Remove its notifications, earnings numbers, shop and rare drops temporarily. **Is the action still enjoyable?** If not, distinguish whether the game is deliberately an idle/collection experience (which can be legitimate) versus an action game attempting to disguise a dull primary mechanic. Some successful genres are driven by social creativity, expression or collecting rather than kinetic challenge; the point is to identify the *real* core value.

## Future deliverable after research

A small portfolio of feasible game pitches (not one arbitrary idea), with mechanics, first 30 seconds, game loop, economy model, two-week prototype brief, asset checklist, market comparables, risks, and a clear recommendation grounded in the current source register. No code until the best concept survives the design gate.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/12_SIMULATOR_CASE_STUDY_AND_INTERPRETATION.md -->

# 12 — Worked economy simulation: why increasing earnings can kill upgrade value

This is a **synthetic demonstration** generated from the included Python model. It is NOT a real Roblox-game data study, not an industry benchmark, and does not predict D1, D7, ARPDAU or fun.

## Inputs

360 imaginary players divided evenly into Casual (~10 minutes when active), Typical (~25 minutes) and Grinder (~70 minutes), each playing on *assumed* daily rates for 21 days. Everyone receives first victory reward 25 coins, 40-second action loops, upgrade price starts at 100 and rises 1.55× per level, and earning power rises 1.28× per level. The economy tops out at level 15. Each account auto-buys the next upgrade as soon as affordable.

## Simulated baseline result

| Model archetype | Median level after 21 days | Median wallet | Currency removed through upgrade sinks / currency minted |
|---|---:|---:|---:|
| Casual | 11 | ~4,239 | ~81% |
| Typical | 15 (MAX) | ~244,334 | ~35.5% |
| Grinder | 15 (MAX) | ~1,653,972 | ~7.4% |

See raw numbers in `11_Lab_Tools/demo_output/scenario_summary.csv`. The model has a **strong saturation problem**: typical and high-activity users run out of upgrades, earn compounding amounts, then cannot spend on meaningful progression. This is exactly why evaluating *only* first-session upgrade pacing is insufficient.

## How a real designer should interpret it

You might respond 'Add 50 more levels' or 'increase costs 10×'. Neither creates genuine enjoyment by itself. Better questions:

- Are 15 upgrades already enough **if** gameplay involves meaningful skill, collection and expression? Maybe the economy need not support infinite growth.
- Could a permanent unlock (new region, alternative ability, crafting) change the loop instead of adding another multiplier?
- Are high-end cosmetics, collections, construction or optional events valid non-punitive sinks?
- Should rewards plateau (while making other achievements aspirational) rather than compound permanently?
- Would a new game mode be a better long-term investment than bigger cash counters?

An economy design should be *complete enough for the game's desired lifetime*, not literally balanced to infinite time. This case is a math illustration of a content-exhaustion problem, not proof that sources and sinks must match every day.

## Test design: learning whether a change helped

After revising the config, compare the 10th/50th/90th percentile time to meaningful next unlock, percentage of players with no attainable/useful purchase, and time spent at cap. When measured in real Roblox, test **returning player engagement and negative feedback** too, not only sink ratio.

