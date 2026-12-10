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
