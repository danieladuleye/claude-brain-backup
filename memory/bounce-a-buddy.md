---
name: bounce-a-buddy
description: "COMMITTED game (Jul 2026): Bounce a Buddy — aim once, launch a creature into your board, physics cascade through pegs pays out. Peglin lineage, verified-empty lane. Build state + design laws."
metadata: 
  node_type: memory
  type: project
  originSessionId: e8a2f739-8ef8-4a98-8144-96eaa23b6efe
  modified: 2026-07-26T22:35:10.548Z
---

**Place:** placeId 103237268662120, Studio place still named "Stop the Robbers" — RENAME PENDING (do a name-availability check first). Supersedes every prior concept in this place (robber TD → keyboard spelling → cleaning shop → number merge → this). Old pivot history is dead weight; only the laws below survived.

# THE CONCEPT (locked 2026-07-26)
**Bounce a Buddy!** — aim once, launch a collectible creature into your own board, and physics decides everything: it ricochets through a peg field, every hit pays with a rising combo, the cascade is different every single time. Peggle/Peglin lineage, reskinned from balls-and-slots to creatures-in-a-room.

**Origin:** user's own Codex research produced 5 concepts; I adjudicated. Codex ranked "Make a World!" #1 and this #2 — I flipped it (reasons below) and the user chose this.

**Why it won (the filter stack it survives):**
- **Per-rep variance** — physics generates the outcome, so rep 200 ≠ rep 1. This is the ONLY property that beats the boredom failure mode (see law 1).
- **Mobile-native** — point/drag to aim, release to fire. One thumb. Most of Roblox is on mobile; Peglin itself ships on phones.
- **Parts-only art** — buddies are spheres with welded eyes; VARIETY LIVES IN BEHAVIOUR (slime splits, ghost phases first wall, frog re-jumps on water, magnet warps coins, dragon ignites bumpers) = config table, not a modeling pipeline.
- **Lane verified EMPTY** — Roblox omni-search returns nothing for peg/plinko/pachinko OR bounce/creature-launch/ricochet vocabulary; all hits are obbies, bounce-castle RP, rhythm games, unstructured ragdoll sandboxes. No Peglin equivalent exists.
- Off-platform proof: Peglin 88% of 10,207 reviews, 500K–1M owners; Peggle franchise tens of millions.
- Fun at 1 CCU, plot-native, moderation-clean, one-week graybox, user's physics/juice/incremental engines all port.

**MODERATION LAW (user's call, respect it):** Roblox is hostile to plinko/casino framing (simulated gambling). NO plinko boards, coin-drop slots, wager imagery, or gambling vocabulary anywhere in the game or its marketing. Creature launching into a room = the safe skin. This is WHY the reskin exists.

# DESIGN LAWS EARNED THIS ROUND (apply to any game, not just this one)
1. **Identical-action death.** Any game where the player performs a byte-identical action every rep dies no matter how infinite the targets are — The Forge, Shape the Clay (33 CCU). Kills the whole craft family: carve/slice/clean/peel/polish/engrave. Variance must come from a SYSTEM (physics, combinatorics, procedural), not from swapping the target.
2. **Second-act law.** RNG/reward games collapse without a sink consuming the output: Slime RNG 1,309,649 → ~2,373 CCU in 9 weeks (99.8%) with nothing to spend rolls on. Sol's RNG holds 33,381 CCU at 2.6 years with 25-min sessions because auras are crafting materials. → winnings MUST buy board upgrades/pegs/buddies, never just display.
3. **"Reaction grammar" is a content JOB, not a content engine** — the flaw Codex missed in Make a World!: 80–120 objects each need a hand-built visual PLUS a visual per reaction result PLUS a rule per pair. Sounds procedural, is actually a distributed model treadmill (same defect that killed the cleaning shop).
4. **Mobile contraption UX is disqualifying** — multi-axis rotation/snapping building fails on phones (Codex found a Roblox contraption game at zero sessions). Killed Make It Work!.

**Shelved concepts (do not re-pitch as new):** Make a World! = highest ceiling, needs 2–3 months + art pipeline → the "after a hit funds it" swing. Pack for Anything! = two systems + authored interaction pairs, too slow to prove. Make It Work! = mobile UX dead. Run the Lost & Found! = identical-action family + admits weak thumbnail. Also verified-empty but rejected: slingshot-at-procedural-towers (Angry Birds-like; no Roblox equivalent, only Destruction Physics 783 / Destroy Buildings 876 sandboxes) — sole flaw is self-cannibalizing [[smash-and-grab]]'s destruction audience.

# BUILD STATE (2026-07-26)
World (all baked in editor per [[edit-mode-parts-only]], Plastic + Universal):
- workspace/Plots — 8 plots, ring radius 180, 56×56 pads, PlotId + OwnerUserId attrs, invisible neutral Spawn pads (RespawnLocation gotcha in [[roblox-ultimate-playbook]]).
- Each plot has **Board** (Model): Back panel 47×59, WallLeft/WallRight/WallTop/Catcher frame (bouncy CustomPhysicalProperties, elasticity .6–.75, low friction), Launcher nozzle at top center, **Pegs folder = 39 pegs** in 6 staggered rows (cylinders rotated 90° to face the player, Value attr).
- workspace/Hub (platform), workspace/Leaderboards (4 shells, restored from ServerStorage.MapArchive), Decor tree ring, Baseplate.
- ReplicatedStorage/Assets/Buddies/Basic — sphere body + 2 welded eyes w/ pupils, bouncy physical props (elasticity .82).

Scripts:
- Shared: PlotConfig, **BuddyConfig** (LaunchSpeed 78, MaxAimAngle 72°, ShotTimeout 14, PlaneZ 4, PegBaseValue 2, ComboStep .35, MaxCombo 12), SoundConfig, SoundPlayer, ButtonAnimator.
- Services: PlotService (claim/release/getPlot/toWorld, tested), CashService (leaderstats), SoundSetupService, **BuddyService** (spawns buddy, PINS IT TO THE BOARD PLANE — 2D playfield is why every bounce stays readable — scores peg hits w/ rising combo, pays out on retire, resets pegs, gives the player network ownership of the buddy for instant-feel bounces while scoring stays server-side).
- StarterPlayerScripts/**BuddyController** (client): projects pointer onto the board plane to aim, dotted trajectory preview, camera framed on the whole board, peg flash + floating combo-coloured numbers + **pitch climbing with the chain (the sound IS the score)**, mouse/touch/gamepad input.
- Remotes: LaunchBuddy, ShotEvent.

**IMMEDIATE TODO (Studio plugin disconnected mid-edit):** `ServerScriptService/Main` still calls the OLD service list — must be rewritten to require+init SoundSetupService, PlotService, CashService, BuddyService (BuddyService.init() is currently never called, so nothing runs). Then first playtest.

**KILL CRITERION (formula #24):** launch 50 times in a row with no upgrades and no economy. If shot 50 still makes you want shot 51 → build the second act. Bored by 20 → kill it with data, one week spent, not a month.

**Roadmap after graybox proves out:** buddy roster (behaviour-only variety) → player-placed pegs/bumpers/multiplier slots (the BABS "optimal layout" depth) → upgrade picks between shots (roguelike synergy = run-level variance) → room escalation → rarity chase + collection gallery. Style laws: [[human-code-style]] [[ui-scale-only]] [[target-all-platforms]] (console = 30% of a top game's players).
