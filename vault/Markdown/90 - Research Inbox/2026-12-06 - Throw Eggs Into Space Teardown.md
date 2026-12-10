---
tags: [game-teardown, loop-design, pet-game, viral, research]
status: reference
date: 2026-12-06
---

# Throw Eggs Into Space — Game Loop Teardown

**Peak CCU:** ~200k. Simple baseplate map, zero 3D budget, insane retention.

## Map Layout
- Baseplate with 4 border walls
- Decorative buildings *outside* the border (hides emptiness without costing gameplay space)
- Everything happens in one pen — no teleports, no lobbies

## Core Loop (60-second new player experience)
1. **Spawn → immediate tutorial** — no cutscene, no menu. First thing you see is the throw button
2. **Press E / tap button** → egg launches, camera follows it up
3. **Altitude line + max distance tracker** shown mid-flight — instant feedback, goal visible
4. **Mutation zone** — as egg rises, sky changes to rarity zones (visual escalation)
5. **Egg catches a mutation mid-air** → falls back down
6. **Crack-open hatch animation** — screen shakes, colors shift per rarity, dopamine spike
7. **First pet: 1-in-50k** — feels rare but lands fast → false sense of luck/progress
8. **Place pet in pen** → 5-second training loop
9. **On-screen boost orbs appear during training** — tap to get boost → more power
10. **Throw again** → hits 100m this time → hatches 1-in-100k pet
11. **Buy trails** (slight boost + cosmetic flex)
12. **Repeat forever**

## Why It Works
- **Zero friction entry** — tutorial IS the game, not a gate before it
- **Variable reward schedule** — every throw could get a mutation
- **Progress visible in real numbers** (100m → 500m → etc.) — classic incremental hook
- **Pet placement = territory** — social proof visible in the pen
- **Rarity gates keep grind alive** — 1-in-50k feels achievable, 1-in-1M is the dream
- **Camera follows egg** — natural spectator moment, shareable

## What To Steal for Daniel
- **Instant tutorial = instant game** — first input is the core mechanic, not a menu
- **Distance tracker** — simple number that grows = dopamine, works for any throw/launch game
- **Sky zone system** — cheap visual escalation (just color/fog changes at altitude thresholds)
- **Boost orbs during downtime** — training wait = tapping minigame = no dead air
- **Hatch animation with color escalation** — screen shake + color shift = perceived rarity worth

## Monetization Notes
- Trails sold in-game (cosmetic + minor boost)
- Passes likely: 2x eggs, auto-collect, speed boosts
- **50k Robux age-gate note:** Someone told Daniel that if the target audience is mainly kids, pay the fee since adults rarely play those. Daniel's counter: make something all ages want → save the 50k and maximize audience size. Agreed — the 50k wall kills casual adult discovery.

## Competitive Concern
- Space egg games will flood fast now that it peaked 200k
- The mechanic itself is not protectable — it's the polish, the numbers, and the rarity system
- If cloning this direction: differentiate with a different "thing" thrown + different mutation system
