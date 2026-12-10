---
name: make-asmr
description: "Make ASMR! — creator-sim concept (perform ASMR interactions → publish videos → views/followers): v2 spec, 8.5-9/10 vs the formula, prototype-gate before build"
metadata: 
  node_type: memory
  type: project
  originSessionId: 4d895a5e-6326-4fc6-ad90-a2df1dd05b5d
  modified: 2026-08-01T20:13:06.283Z
---

# Make ASMR! (concept, greenlit-to-prototype 2026-08-01)

**Fantasy:** you're an ASMR creator. Take a viewer request → pick objects → perform their
interactions with accuracy/timing (satisfaction combo) → publish → earn Views, Followers, Cash →
unlock rarer objects + better gear. Ran through [[success-formula]] twice: v1 = 8/10, v2 = 8.5-9/10.

## The design laws locked in v2
- **Visual ASMR is a hard law**: many mobile players are MUTED — every sound needs a visual twin
  (squishy deforms, slime stretches/snaps, wax cracks along visible fault lines, soap separates
  into perfect slices). Sound is bonus, never required. One-time "🎧 best with sound" nudge.
- **Six interaction archetypes ONLY**: squish, stretch, slice, press, crack, pop. Every object is
  a reskin (shape/anim/particles/audio) of one archetype. New content = variants, not mechanics.
- **Combo/accuracy scoring is the depth** (formula #25): performance quality multiplies views —
  without it the loop is menu-clicking (the Pack-an-Order lesson: speed+accuracy is WHY task
  games hold 12-min sessions).
- **Content engine**: 6 mechanics × shapes × colours × rarities × mutations (golden/rainbow/
  jelly/galaxy). Colour-based requests ("Make a Pink Squishy Video") make recolors gameplay, not
  lazy content — you need pink objects to take pink requests.
- **Catalogue, NOT plot** (deliberate anti-clone stance) — two replacements required:
  (1) the recording table in the shared studio does the flexing (display shelf w/ rares, mic
  tier, background, follower count); (2) **published videos keep earning views OFFLINE** — the
  idle layer + D1 hook (log in to collect overnight views; sometimes one went viral overnight).
- **Video score** = object rarity + trend match + clean interactions + combo + visual variety +
  controlled viral multiplier. Viral pity: flops pay base views; hidden "buzz" raises viral odds
  until one pops.
- **Economy roles** (per [[kalb-economy-laws]]): Views = per-video score, NOT spendable; Cash =
  the only spend currency; Followers = prestige gating rank unlocks, never spent. First payouts
  BIG on a shallow ladder; first new object within ~2 min.
- **Trend cadence**: in-session rotation (few min) + daily trend (D1 return) + hourly trending
  challenge (mid-session anchor).
- **Money shot / marketing**: recording screen framed like a real phone camera (REC dot etc.) so
  every player clip looks like a real ASMR TikTok — the game self-generates its ad format.

## Lane (verify live charts before building)
Unbox ASMR ~36k CCU / 11-min sessions, ASMR Tower ~6.6k (user's numbers, 2026-08). Lane is
fragmenting into single-object loops: Place the Keycaps (sorting), Clean the Squishies
(find/clean/collect), Unbox ASMR (crates+workers), towers (aesthetic only). Differentiation =
ALL trending objects in one creator sim where you USE them to make viral videos. "ASMR" is the
click keyword — never rename to "Satisfying".

## v1 scope
~6 highly polished objects, 6 archetypes, ~15 requests, 5 mics, trends, viral chance, saving,
one shared studio. No trading/collabs/AI/plots. Monetization inside the fantasy: time (instant
edit, slots, trend-reroll), expression (backgrounds/skins/filters), collection (rare variants,
shelf), status (verified badge, rank titles).

## GATE BEFORE BUILDING (formula #9)
Prototype **squish + slice with the combo meter** and answer "is performing this fun for 10+
minutes?" before trends/requests/studio exist. Sound assets are the real production gate —
high-quality foley, don't Toolbox it. Also spec the first 90 seconds (request waiting → guided
squish → publish → big view counter) before build. Strategic: [[steal-game]] is the active
game — this queues behind it or replaces it based on Steal's NUMBERS, not novelty.
