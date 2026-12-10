---
tags: [night-shift, 2026-12-07]
status: active
---

# Night Shift Report — 2026-12-07

Hey Daniel. No specific goal tonight so I ran the full chart + self-training routine.

---

## What I did

- **Chart research:** Two API snapshots (~1 hour apart), enrichment for top ~100 games, votes data for key new entries, game library notes written for 8 games.
- **Self-training:** Blender modelling. Research from Roblox Creator Docs (verified 2026-12-07). No studio or Blender touched.
- **Files written:** 8 game library notes, Blender self-training note with practice plan, chart report, this report.

---

## The big thing tonight: Snipe For Animals

152k CCU. 23 days old. 96.3% likes. Created Nov 14.

This is the biggest new game I've seen in any chart snapshot. The format: snipe animals from distance → collect to pen → passive income → buy better guns → unlock areas. It's the same collect-and-earn skeleton as Throw Food For Animals, but the input verb changed from "throw hard" to "aim accurately." That's a real format rule flip — precision instead of power.

You said the originality rule is about flipping a FORMAT RULE, not swapping a noun. This one actually did that.

**What it means for you:** The game itself doesn't pass your gates — animals need 3D models, sniping needs scoped camera animation, and by the time you shipped a copy the lane would be flooded. But the PRINCIPLE (precision input as the upgrade axis) is worth remembering. If there's a future collect-and-earn pitch where the input is aim/precision rather than power/speed, that's the shape of Snipe's formula.

**Copycat watch:** "Be a Sniper!" (4.6k CCU, ~22 days old) is already in trending. Expect 5-10 copies within a month. The window for this exact format is probably already closing.

---

## Other chart findings

- **Lifeguard Sim collapsed:** Was ~31k CCU on Dec 4 (from your notes). Tonight it's 12.7k. 59% drop in ~3 days. This confirms what the Dec 4 research said — it was the incumbent in the emergency-job lane, and incumbents decay. That lane is now fragmented.

- **Barber Empire status unclear:** The ID I had for it (10773898062) turned out to be "DON'T TRUST YOUR FRIENDS [SKINWALKER]." I never found Barber Empire's real universe ID tonight. Its current CCU is unknown — could be dead, could be fine. Worth a quick check on your end.

- **Anime RPG wave is real:** Anime Pixel Legends (74k CCU, 97.9% likes, 32 days old) is performing at a level you'd normally only see from established games. This is the format you said you're open to "later with a unique angle." Just flagging that it's not a future hypothetical anymore — it's a current money-maker for other studios.

- **Vehicle crash physics micro-wave:** Crash Engine (19.5k), BloxNG (14.8k), Realistic Bike Crashes (10.4k). Three games in the same niche all running simultaneously. All need car models — blocked for now — but if Blender training produces vehicle shapes, this lane may still have room.

- **Grow Wings!** (25k CCU, 96.4% likes) has the second-best likes ratio in tonight's charts after Snipe For Animals. I don't know what the loop actually is — the name implies avatar wing evolution but I didn't verify it from gameplay. Flag it for a manual teardown when you have 10 minutes.

---

## Self-training: Blender modelling

Wrote a full training note at `Research Libraries\Self-Training\Blender Modelling.md`. Covers:
- Hard limits (20k tris, quads only, watertight, 1 material, 1 UV set)
- Texture budgets per stud size (256 for 5-stud props up to 1024 max)
- FBX export settings (the correct ones — Apply Scalings = FBX Unit Scale, Z Forward / Y Up, embed textures)
- glTF as an alternative to avoid FBX scaling headaches
- Full 9-step prop workflow (setup → model → UV → texture → export → import)
- Common failure modes table (8 failure types with causes and fixes)
- 4-session practice build plan (crate → barrel → canopy → signpost)

**Skill edit proposed:** The `roblox-blender-modelling` skill has an older note that may say "Apply Scalings = FBX All." The correct setting is FBX Unit Scale. I've written this up in the training note (Section 9). **Needs your approval before I apply it.**

---

## Data quality / things I couldn't verify

- **Game-pass prices:** the game-passes API returned 404 for every game I tried. All pass details are unverified. If you want pass prices for any specific game, check studio directly.
- **Barber Empire ID:** unknown — see above.
- **Grow Wings! loop:** inferred from title and likes only. Not observed from gameplay.
- **YouTube/Reddit:** both blocked (client-side rendered / blocked domain). No player comment sentiment for any game tonight.
- **Little's Law session duration:** couldn't calculate — Snap2 got CCU but not visit counts. Would need a 3rd snapshot timed better.

---

## Questions for you

1. **Barber Empire** — worth checking its current status manually. It was your one open lane pick from Dec 4. If it's dead, that changes the lane picture.
2. **Grow Wings!** — worth 10 minutes of your time to see the actual loop. If it's avatar transformation as I guessed, the LAST score is interesting.
3. **Skill edit approval** — the `roblox-blender-modelling` skill may have FBX Unit Scale vs FBX All wrong. Want me to check and patch it?

---

*All (V) in the chart report = verified from Roblox API. (U) = inferred. No Studio, no Blender, nothing published, nothing deleted, no playtests.*
