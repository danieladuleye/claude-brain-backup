---
tags: [roblox, game-concept, draft, solo-first, magic, prototype]
status: Superseded - not selected; user redirected research toward mobile and browser mechanics
created: 2026-10-29
aliases: [Build a Spell, Build a Spell Game Design Draft]
---

# Build a Spell!

**Turn one little fireball into a ridiculous spell you designed.** Split it into three, make it ricochet through a crowd, or freeze a charging line of enemies. Test it immediately, change a piece, and watch the result.

This preliminary proposal was set aside on October 29 when Daniel redirected the task toward adapting satisfying mobile, browser, and PC mechanics to Roblox. It is retained as an unselected draft, not the current recommendation. The art scope is small; spell logic, feedback, touch controls, and balance would be the substantial work. No Studio build was made or tested.

Related: [[Roblox Design Bible - 2026-10-29]], [[2026-10-29 - Cross-Platform Mechanics for Roblox]].

## The player fantasy

You are the wizard who makes an absurdly powerful spell, rather than choosing a finished ability from a giant menu. You see your decisions happen in the world: one bolt becomes a fan, the fan jumps between targets, and its impacts become explosions or freezing bursts.

The audience hypothesis is players who enjoy visible power growth, experimenting with combinations, and short action challenges. We need to test that audience directly. “Kids like magic” is too broad to validate this particular activity.

The working title is deliberately plain. A possible thumbnail shows a small wand firing three bright bolts that ricochet through a visible cluster of targets. Three large glyphs explain the transformation. The marketing moment must come from the playable system. An unreadable screen full of particles would fail the promise.

## What the player actually does

Walk into a compact arena with an equipped wand. Aim at a target or use the large cast button with forgiving aim assistance. Your spell hits an enemy, and the result clearly reflects the pieces fitted into three sockets:

| Socket | Prototype choices | Experienced difference |
|---|---|---|
| Shape | Single / Fan | Concentrated hit or three weaker bolts spread across targets |
| Travel | Direct / Ricochet | Reliable direct fire or a bounded jump to another nearby target |
| Impact | Burst / Freeze | Immediate area damage or less damage with temporary control |

That is **six components and eight recipes**, not an unrestricted spell programming language. Each socket has its own category. Reordering instructions, arbitrary nesting, infinite projectiles, player-authored code, and drawing recognition are outside the design.

Examples the first version should make legible:

- **Single + Direct + Burst:** a clear, quick hit against a threatening isolated target.
- **Fan + Direct + Burst:** spread damage across a broad group.
- **Single + Ricochet + Burst:** start at the front enemy and reach a nearby second target.
- **Fan + Ricochet + Freeze:** hold back a group while accepting weaker immediate damage and a longer recovery.

These are intended use cases, not established balance. Concentrated damage, split damage, ricochet falloff, blast radius, freeze duration, and cast recovery must create actual tradeoffs. If the last recipe is best in every encounter, the design has failed its central experiment.

## First ten seconds and first five minutes

The player spawns facing three conspicuous practice targets with the wand already equipped. The initial spell works immediately. The first hit exposes a large **Fan** glyph next to the wand. One tap equips it, and the next cast shows the split.

The opening target is to let the player cast and make one visible alteration within ten seconds. Treat that as a design target to observe, not a guaranteed onboarding time. Practice is always available, and there is no opening queue, paid prompt, daily claim, or class-selection wall.

After that:

| Stage | Desired experience | Teaching method |
|---|---|---|
| First casts | “I did that, and changing this piece changes my spell.” | One nearby target arrangement and one large choice |
| First short trial | Three brief waves approach the arena's crystal | Show the next formation before it arrives |
| First earned unlock | Buy Ricochet and use it on a staggered group | Put the workbench beside the cleared arena |
| First failure | Keep unlocked pieces and rewards from cleared waves | Immediate retry or a free recipe change |
| First repeat | Try a different recipe against a known problem | Let the player choose the next attempt |

The five-minute goal is two meaningfully different spells and a player-initiated repeat. We should observe whether it happens rather than add a longer tutorial to force it.

## The repeated loop

**See an incoming formation → choose a recipe → aim and cast → protect the crystal → earn Stars for cleared waves → unlock or fit a different component → try another formation.**

A trial has three short waves and a clear end. The player can stop with progress saved, retry, or enter a harder trial. Practice targets offer immediate experimentation without currency rewards. This avoids rewarding a harmless stationary target farm.

Enemy presentation starts with one simple golem or standard Roblox dummy. It advances on authored lanes toward the crystal. We do not need open-world navigation, melee combos, custom creature rigs, or a destructible environment to test the spell.

Three formation families create the first situations:

1. **Separated threats:** wasting spread matters; choose the first target and concentrate damage.
2. **A broad group:** cover several lanes before enemies reach the crystal.
3. **A staggered rush:** ricochet reach and temporary control can change the outcome.

Vary formation order, spacing, pace, and a limited set of fair starting positions. Preview the formation so changes support decisions instead of surprise damage. Use validated arrangements before attempting general procedural generation.

## Why the next attempt should differ

The satisfying action is casting a spell whose behavior you recognize as yours. Progress supports it through new capabilities, not just a larger damage total.

**Immediate goal:** solve the current formation with the pieces available.

**Session goal:** earn one component or complete one named trial with a recipe you made.

**Saved investment:** unlocked components, three free saved recipes, earned wand finishes, and a compact record of trial achievements.

**Return goal:** use a newly unlocked interaction, improve a previous trial result, or try another player's demonstrated recipe. A rotating featured trial can later offer a shared puzzle, with practice access preserved and no missed-day punishment.

The prototype's eight recipes will be exhausted. It is not an honest ten-hour content claim. If those eight do not create voluntary experimentation, adding seventy more is unlikely to repair the premise. If they do, a third choice in each socket creates 27 candidate recipes, which must still be checked for real differences and dominant strategies.

Possible later components include piercing travel, a slow heavy projectile, or a small push on impact. Approve each only after writing the old decision it changes and testing its interactions. They are candidates, not an initial feature commitment.

## Ownership and the visible artifact

The artifact is a **saved spell recipe you can demonstrate**. Its three glyphs appear on the wand and on a small display at your workbench. Selecting a display runs the same bounded practice demonstration used by ordinary gameplay.

Use system-generated recipe names initially, such as “Fan / Ricochet / Freeze.” This keeps the meaning legible and avoids adding custom text moderation. A player can feel ownership through a chosen recipe, earned finish, and achievement without requiring a bespoke house or enormous inventory.

A score must describe a comparable task. Keep equipment-compatible trial records separate from open progression totals. Paid cosmetic effects must not obscure hits, targets, or incoming hazards.

## One player, and better with friends

One player can enter immediately, complete all base trials, earn every functional component, save a recipe, and return. There is no opponent queue or friend requirement.

The first prototype proves that complete solo path. Once it works, the smallest social extension is an optional cooperative trial in the same arena. One player can slow a rush while another specializes in area damage. Both have an active casting role, and the same formations remain playable alone.

Co-op rules need explicit testing: adjust difficulty at wave boundaries; do not punish a remaining player for someone leaving; grant clear rewards to eligible active participants rather than the final hitter; preserve completed-wave rewards; prevent friendly damage and recipe theft. Someone arriving mid-wave should get immediate practice while the next entry boundary is made clear.

Players can inspect each other's three glyphs and try an example in non-rewarding practice. A practice demonstration can temporarily show a locked piece; owned components still govern progression trials. This creates an understandable next goal without selling another player's success.

The social promise is **“look what I made; now let's combine our roles.”** A leaderboard alone would not supply it. This extension is a separate scope gate, not a reason to postpone the solo test.

## Economy and randomness

Use one currency: **Stars**, earned at the end of a cleared wave. Grant and save cleared-wave rewards immediately; a later failure does not confiscate them. Practice and spectator mode award no Stars.

Illustrative first-test prices and rewards:

| Event | Stars | Purpose |
|---|---:|---|
| First cleared wave | 10 + a one-time 10 bonus | Make the first earned component reachable |
| Each later cleared wave | 10 | Preserve useful partial success |
| Ricochet unlock | 20 | Let the first earned purchase visibly change travel |
| Freeze unlock | 30 | Establish another reachable capability goal |
| Refit an owned recipe | 0 | Encourage experimentation |

Fan is an opening earned interaction, and the default Single, Direct, and Burst pieces are already usable. The first clear yields 20 Stars, buying Ricochet leaves zero, and three additional cleared waves can fund Freeze. This is a paper pacing example. Real trial duration, failure rate, comprehension, and enjoyment determine final pacing.

There are no power rolls in this prototype. Variation comes from the visible formations and the player's build. Later randomized offers must always include usable choices, preserve deterministic unlock routes, and avoid making a necessary component a rare drop.

Sources are cleared waves and the one-time opening bonus. Sinks are capability unlocks and later earned finishes. The small prototype economy ends when its useful goals end; do not invent prestige to disguise that boundary. Estimate later unlock and cosmetic costs from observed earning rates before expanding it.

## Monetization that fits

Candidate value is wand appearance, a readable cast palette, workbench presentation, and optional additional recipe-display space. The basic recipe editor, all functional components, and enough free save slots to experiment belong to the free path.

Do not sell spell damage, a required socket, an exclusive best component, or a revive at the moment of first failure. Do not charge players to change their mind about a recipe. Offers appear only after the player understands and values their creation.

**The commercial case is unproven.** Cosmetic relevance is a design fit, not evidence of willingness to pay. Once players care about showing a spell, test real product concepts and their effect on the free loop. If spending requires selling victory, the current EARN plan has failed.

## Production budget

| Area | Initial cap | Main uncertainty |
|---|---|---|
| World | One small arena, one workbench, one practice arrangement | Sightlines and comfortable camera framing |
| Enemies | One reusable dummy/golem on authored lanes | Readable movement and fair arrival timing |
| Spell construction | Three typed sockets, six components | Whether each choice is understood and used |
| Spell visuals | One bolt family, ricochet link, burst, freeze feedback | Cause and effect under simultaneous casts |
| Interface | Cast control, three socket choices, trial state, earned unlocks | Touch targeting and selection friction |
| Progress | One currency, bounded component ownership, three recipes | Reliable save/rejoin behavior |
| Trial content | Three short formation families | Different strategies versus one best answer |

The asset plan uses Roblox geometry, one standard rig, simple glyphs, and a few reusable effects. It does not require Blender creature production, licensed anime characters, copied branded graphics, or generated texture batches.

The coding burden is **medium**, chiefly deterministic hits, branching limits, ownership, feedback, and balance. Low art burden does not mean a weekend production promise. Log the time spent on the first fully working cast and one changed cast before estimating the rest.

## Technical constraints that protect the idea

These are design requirements to verify in implementation:

- The server owns the equipped recipe, cooldown, legal target set, hit resolution, damage, currency, and unlocks. The client requests a cast and presents feedback; it cannot submit its own damage or reward.
- Ricochet targets are selected from a bounded set of nearby unhit enemies. Each branch has a fixed budget and visited-target set. Burst and freeze effects do not generate new copies of the spell.
- The initial cap is three primary bolts, one ricochet per bolt, one impact effect per resolved hit, and a limited active enemy count. The exact visual cap can be lower on weak devices; gameplay outcomes must agree.
- Use logical projectile paths with local visuals rather than networked colliding balls and loose physics debris. This is a proposed implementation approach, not a measured performance result.
- Validate finite aim values, range, cast rate, ownership, and wave state. Credit each clear once. Rejoining and retrying must not duplicate unlocks or opening bonuses.
- A missing effect must not hide essential targeting information. Reduced-motion and sound-muted play still need understandable outcomes.

Roblox's current guidance supports multi-device action bindings, server validation, and explicit control of physics/rendering cost. See the linked research note for the primary references. A source recommendation is not a completed device or multiplayer test.

## Mobile and controller design

Use standard character movement, one large cast action, and soft assistance toward a clearly highlighted nearby target. Keep manual target selection available by tapping or aiming. Do not make tiny moving targets or rapid clicking the main difficulty.

Changing a recipe is tap-to-select: choose the socket, then choose one of its owned pieces. Avoid dragging cards across a phone screen. Pause a solo trial or restrict editing to its clear preparation window so the interface does not compete with incoming enemies. Co-op does not pause other players.

Test default camera framing, thumb overlap, controller focus, safe insets, device switching, and a busy spell scene. The performance gate is a measured low-end-device result with the maximum intended enemies and effects, not a promise based on a small map.

## The first build and the decision to continue

1. **Prove the action.** One cast, a clear hit, a satisfying result, then Fan. No broad reward catalogue.
2. **Prove a meaningful choice.** Add Ricochet and Freeze against the three formation families. Check all eight recipes.
3. **Complete the solo slice.** Add the three-wave trial, tiny economy, one earned unlock, saving, and rejoin recovery.
4. **Observe unfamiliar players.** Watch first casts, recipe predictions, failure recovery, and voluntary next attempts on phone and computer.
5. **Decide.** Fix a demonstrated comprehension problem, change the action if understood play is dull, or expand the successful interaction. Co-op and cosmetics follow that decision.

For an initial ten-person exploratory test, proposed local gates are: eight reach a first cast within twenty seconds without coaching; seven can predict Single versus Fan after using both; six voluntarily try another recipe or trial after a clear stopping point. Record exact denominators, devices, and deviations. These are our prototype decision thresholds, not Roblox industry benchmarks or statistical proof.

Keep the test invitation neutral. An automatic replay is not voluntary repetition. Ask what players would try next and, in a later session, observe whether that intention survives. A positive ten-person test justifies another test, not a revenue forecast.

Stop or change direction if understood play remains dull after two focused revisions; changing parts is mainly menu work; one recipe dominates the formation families; readable effects require expensive bespoke assets; touch input undermines control; or new content costs more than the small project can sustain. More currencies, rares, or spell names do not answer those failures.

Instrument load complete, first cast, first hit, first component change, first modified cast, trial entry, each wave clear, first unlock, saved recipe, and a player-initiated new trial. Track technical failures and device context separately. Validate event delivery in a published test experience before trusting dashboard funnels.

## Success Formula verdict

| Law or gate | Design verdict | What remains to prove |
|---|---|---|
| **EXPLODE** | Strong candidate: one wand becomes an absurd, visible spell within the opening | Title/thumbnail comprehension, qualified clicks, and immediate enjoyment |
| **LAST** | Plausible through recipes, encounter-dependent choices, mastery, saved creations, and optional cooperative roles | Voluntary repeats, later-session intent, strategy variety, and affordable additions |
| **EARN** | Coherent cosmetic and display route, commercially unproven | Whether players value identity enough to spend without paid victory |
| Empty-server viability | The complete base loop is designed for one player | Actual solo, save/rejoin, touch, and failure-recovery tests |
| Production fit | Low model burden, medium engineering and balance burden | Time logged for the first two casts and the complete solo slice |
| Market distinction | Quick solo spell construction is the intended advantage | Hands-on comparison with adjacent games and target-player preference |

**Prior recommendation, now superseded:** prototype this bounded spell-building toy. It was not selected; Daniel redirected research toward adapting mobile, browser, and PC mechanics. The current proposal is linked from [[Roblox Design Bible - 2026-10-29]].
