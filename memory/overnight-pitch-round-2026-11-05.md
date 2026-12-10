---
name: overnight-pitch-round-2026-11-05
description: "The 2026-11-05 overnight idea round (Claude vs Codex): three pitches, with Egg Hatchery [Anomaly] (candling) as the top pick; lane hit-rate data and reusable chart-scan scripts. None approved."
metadata:
  node_type: memory
  type: project
  originSessionId: 45465b72-f902-4c96-82e6-ad03a8b5644c
  modified: 2026-11-05T16:42:34.826Z
---

Daniel asked for the best simple idea while he slept, as a contest against Codex. Outcome: no new game picked; Daniel went back to Soccer Card Empire.

- **Current lead (2026-11-05, after the teardowns):** Score for Your Club!, a soccer manager where you take the key chances yourself with a swipe (Score! Hero style) and play async opponents' saved clubs. It reuses Tackle and Sell Soccer Cards. Vault: `90 - Research Inbox/2026-11-05 - Pitch - Score for Your Club`. Not approved yet.
- **Daniel wants pack opening (2026-11-05):** "something along the lines of unpacking... pack open". Current pitch: Pack a Walkout!, a soccer pack collector with EA FC-style walkouts and Challenges as a duplicate sink. It reuses the card shop's opener, roster and mutations, without the shop chores. Vault: `2026-11-05 - Pitch - Pack a Walkout`. Lane data: soccer cards 16 titled, 4 launched in 90 days; Break For Soccer Cards 544 → 3k in 5 days.
- **ROUND CLOSED (2026-11-05): Daniel is sticking with Soccer Card Empire** (see [[card-shop-rework-handoff]]). Every new pitch was rejected; Shoot for Packs was "just ass". Don't re-pitch new games unless he asks.
- **Rejected: Shoot for Packs!** A penalty where the scoring zone decides the pack tier, then his BounceRow opener, then a card wall for cash; cards boost the next shot. Daniel wants HIS soccer pack opener at the centre ("just pick a good shit"). Vault: `2026-11-05 - Pitch - Shoot for Packs`.
- **Pack a Rich Fit, rejected:** "thats just dumb". He means the soccer card pack opener, not avatar items.
- **Older: Pack a Rich Fit!** Crates of famous catalog items (Dominus, Valk, Korblox, Headless) that you wear instantly. Fit Value drives runway cash, which buys crates. The avatar lane is huge (DTI 66.6k, Catalog Avatar Creator 54.1k); no titled "rich avatar" game in the last 90 days. Vault: `2026-11-05 - Pitch - Pack a Rich Fit`.
- **Pack Real Players, rejected (2026-11-05):** "a high % of roblox avatars are baconhair default avatars... wheres the fun". Random players' avatars are boring cards; the desirable thing is the items, not the people.
- **Older pitch: Pack Real Players!** Packs where every card is a real Roblox player's avatar (via Roblox thumbnail and HumanoidDescription APIs), including you in pack 1. Your own card's rating rises as you play. IP-clean, the content grows with the playerbase, and no exact competitor was found in search. Vault: `2026-11-05 - Pitch - Pack Real Players`. Open question: policy on showing other users' avatars, so ship an opt-out.
- **Pack a Walkout, blocked (2026-11-05):** "the problem is the players model themselves... jerseys from the marketplace... it isnt worth it cuz of dmca". Daniel won't risk a DMCA on football IP. Real names, faces and badges carry the same risk, so pitches need IP-clean collectibles (generic powers, animals, elements, his own designs).
- **Score for Your Club, not picked (2026-11-05):** "those games arent really appealing to me cuz the gameplay is buns ... the npc club players are clanky". The manager games' simulated NPC matches put him off, and ours would need the same NPC players. His taste is a gate that data can't pass: before pitching, check whether he likes how the reference games actually play.
- Also found: "+1 Domain Expansion" (Oct 30) is a word-for-word +1 Anime Eyes reskin at 45 CCU, so swapping the template's noun doesn't carry it.
- **Daniel's verdict (2026-11-05): Pick 1 rejected.** Anomaly reads as Halloween or creepypasta, and eggs are oversaturated (see [[roblox-concept-graveyard]]). Crack a Safe was promoted to the lead pitch.
- **Pick 1, rejected: Egg Hatchery [Anomaly].** Hold eggs to a lamp (real egg candling). The silhouette shows whether the egg matches its label. Hatch real ones into earning animals; missed anomalies hunt the farm at night, and captured ones become the top-paying Anomaly Index. Animals come from `Assets\01 Projects\Loose Places\67 Animal Pack.rbxl`, **license unchecked**.
- **Pick 2: Crack a Safe!** No creatures, emptiest lane; reuses the gold bar and ore meshes from [[gold-bars-game]].
- **Pick 3: Metal Detect the Beach.** Evergreen, in the Prospecting! line, with the tide as the reset.

**Why:** a lane hit-rate measurement (share of titled games at 500+ CCU in search) showed egg 46%, anime 35%, anomaly 19%, and slime only 2%. Obvious noun mashups were all tried and dead, so pitches must win on mechanic, not noun.

**How to apply:** the full doc is vault `90 - Research Inbox/2026-11-05 - Overnight idea round - three pitches`. Re-run lane checks with `Research Libraries/Roblox_Chart_Snapshot_2026-11-05/tools` (sat.py, dist.py; needs `PYTHONIOENCODING=utf-8`). Related: [[roblox-concept-graveyard]], [[game-goal-and-pitch-gate]].
