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

| Archetype | Repeated structure | Why it can work | Common failure |
|---|---|---|---|
| **Acquire/extract** | Leave safety → claim item → survive → return → convert | Risk and ownership, clear retreat decision | Empty run distance, unfair theft |
| **Collect/reveal** | Obtain roll → discover identity → complete/upgrade | Surprise, set goals, social rarity | Long passive waiting, opaque odds |
| **Incremental/tycoon** | Produce → invest → expand efficiency → unlock | Compounding decisions, visible growth | Optimal play becomes entirely idle |
| **Skill mastery** | Observe challenge → execute → fail/learn → succeed | Competence and deliberate practice | Frustration without readable errors |
| **Risk/reward roguelite** | Enter → choose threats/rewards → exit/die → meta improve | Variable choices and recoverable failures | Randomness erases agency |
| **Builder/creative** | Imagine → construct → inspect/share → iterate | Agency, expression, user-generated stories | No discovery, awkward tools or clear prompts |
| **Social deception** | Observe people → infer motives → act → reveal | Human uncertainty and stories | Exclusion, collusion, long idle downtime |
| **Cooperative survival** | Gather → specialize → respond to hazard → survive | Coordination and emergent memorable rescues | Solo users cannot enjoy it |
| **Race/time trial** | Choose line → execute → compare split → retry | Learnable skill, small improvement | Poor feedback on why time differs |
| **Shop/crafting** | Source → produce/craft → price → sell → reinvest | Optimization plus tangible items | Excess menu work, no interesting decisions |
| **Exploration** | Seek clue → choose path → discover → update map/tool | Curiosity and surprise | Content exhausts with no systemic variability |
| **Combat/RPG** | Scout → position → attack → loot → build character | Mastery, buildcraft, anticipation | Degenerates to stat-check button spam |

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
