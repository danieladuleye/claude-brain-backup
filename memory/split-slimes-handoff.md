---
name: split-slimes-handoff
description: "Split a Slime session handoff: what shipped, the open bugs, and the numbers behind the balance decisions."
metadata: 
  node_type: memory
  type: project
  originSessionId: e17e4887-4232-4191-bb74-6d22f810d0be
  modified: 2026-08-27T14:31:24.315Z
---

State of place `82958929239357`. See [[split-slimes]] for the long-running build log.

## Fixed 2026-08-15 (the polish pass)

**"Slimes appear outside the plot" -- ROOT-CAUSED, two independent bugs.** It was never the Smasher knockback.
1. `SlimeFactory.surfaceOnPlot` clamped with a flat `inset = 0.2`, which pins the slime's **CENTRE** 0.2 studs from the pad lip. A grown slime is `4*scale` wide, so ~2 studs of body hung over the edge (measured: 1.80 overhang normal, 3.20 levelled). This is the LAST gate every spawn passes through (roll/split/restore/unstore), so no caller could avoid it. Now takes an optional `halfWidth`; `inset = max(0.2, halfWidth + 0.5)`. Verified: overhang now **-0.50** (inside the lip) at every size.
2. `SplitService.landingSpots` -> `freeSpot`'s **fallback** was the one placement path in the game with no pad test. All 35 candidates go through `usable()`; the fallback just pushed one body-width along the angle. A parent near the lip of a CROWDED yard exhausts every candidate (what a full colony does), so it fired exactly when the plot was busy -- which is why casual testing never reproduced it. Now clamps box -> out of podium circle -> box again.
- Also made the slam knockback's `clampCombatHop` radius the slime's own half-width instead of a flat `3`.
- `SlimeFactory.reseatPlot` read the clamp's **Y only** and never moved the slime laterally, so a drifted/saved-off-pad slime had its height repaired and its trespass preserved. It now `PivotTo`s the drift out.

**Settings Off button** -- the data path and the XOR were already fixed; the real fault was visual. Each button carries **TWO UIStrokes** (white under dark grey) and `paintButton` used `FindFirstChildOfClass`, so half the state cue never moved and On/Off looked nearly identical. Now paints every UIStroke child. (`SetPlates` no longer exists anywhere -- client and server both use `SetNames`. `AutoButtonColor` is already false everywhere.)

**Rewards panel** -- claim path verified sound end to end by inspection (every cross-service call resolves: `EconomyService.Rate/add`, `FoodShopService.Grant`, `BoostService.give`, `PodiumService.TryAutoRoll`, `AnalyticsService.Custom`; the module's internal table is named `SlimeAnalytics`, so grepping `function AnalyticsService.` finds nothing -- that is not a missing function). Client `rungFor` seconds formula matches the server's `RungFor` exactly. Two real gaps fixed: it was the **last controller skipping the scroll law** (Holder is a ScrollingFrame of scale cells with `CanvasSize {0,0}` + `AutomaticCanvasSize None`, so the 2nd grid row was unreachable on short/mobile viewports), and a refused claim threw the server's `reason` away and just buzzed. Now binds `ScrollSizing` (derives 4 columns from the authored 0.235 cell = the design's own count) and toasts the reason.

**Rich Diet discount now shows client-side.** The shelf printed `FoodConfig.cost` while the server billed `floor(cost * density)`, so the whole chain looked like it did nothing. `FoodController.priceOf` re-derives it from the `OwnedUpgrades` attribute through the shared `UpgradeConfig` (a second READER of one truth, not a second copy of the rule) and repaints on `OwnedUpgrades` change. Verified: Pumpkin $380 -> $209 at Rich Diet 5.

**Tips rewritten short (Eriol's ask).** Were one or two full sentences with subordinate clauses; now avg **7 words** (was ~14), longest 46 chars (was 98). Rule recorded in the file: one idea, under ~8 words, everyday words, no clause stacking, no semicolons.

## The economy pass, 2026-08-27 (measured, not guessed)

Config was read out of the live place and replayed second-by-second in Python. The whole
teardown is the **Slime Economy Teardown** artifact; the numbers that matter:

- **LUCK WAS BROKEN AND FOUR ROBUX PRODUCTS WERE SOLD AGAINST IT.**
  `SlimeVariants.rollWeights` did `if i > 1 then weight *= luck end` -- it multiplied every
  entry except **list index 1** (`meow`, one common). So luck drained meow's share and
  handed it back at identical rarity ratios; the odds between a common and a mythic never
  moved. Infinite luck was worth **1.21x**. Fixed to
  `weight = baseOdds * luck ^ (0.25 * (tier - 1))`. Exponent 0.25 chosen so the 2x Luck
  pass roughly halves rolls-per-rare at every point: tier 5+ goes 1 in 1,418 (base) ->
  1 in 369 (chain maxed) -> 1 in 169 (+pass) -> 1 in 31 (+x6 Server Luck), and a deep
  endgame stack still leaves tier 1 at 41%.
- **THE REMAINING HALF OF THAT PROBLEM IS THE GATE, NOT THE FORMULA.**
  `MaxSlimeTier = 1 + rebirths`, so a rebirth-0 player rolls tier 1 only -- and inside one
  tier there is nothing for luck to bias toward at any exponent. Luck is still worth ~1.07x
  to a player who has never rebirthed.
- **THREE UPGRADE CHAINS WERE READ BY NOTHING** -- `rollcost` (278,200), `feedpower`
  (320,600), `attackSpeed` (357,000) = **955,800 cash, 45% of the tree's value**, appearing
  only inside `UpgradeConfig`. `feedpower` is now wired in `FeedService`
  (`effectiveAmount = amount * feedpower / appetite`, owner via `SlimeQuery.ownerOf`,
  `UpgradeService` required lazily, skipped when `bypassAppetite`). The other two are in
  PodiumService / RaidService.
- **THE ECONOMY HAS NO SINK.** Solo run: whole reachable tree bought out at **16.7 min**,
  cash outruns every sink from **18.6 min**, and over four hours only **3.1% of income ever
  found a sink** (ends on 45M idle). Capacity ceiling and tree both close within a minute of
  each other. `CapacityHardCap` is deliberate (frame budget) so endless capacity is NOT the
  answer -- cosmetics/display is, and it also fills the empty §52 slot.
- **THE FOOD SHELF IS ONE SHARED SERVER POOL.** Cleared, the whole shelf is 79.2 growth /
  15,774 cash per 5-min cycle for *everyone* -- ~0.3% of one player's income. The feed
  cooldown (1.67/s) was never the limit; the shelf was, by **15x**. Now scales with live
  player count (`SCALE_WITH_PLAYERS` in FoodShopService; a joiner tops it up rather than
  re-rolling, so nobody can server-hop to reroll the shelf).
- **THE Lv1 SPLIT IS THE ONLY LOSING SPLIT** and it is the one the tutorial teaches. Two
  Lv0 babies at `BabyIncome 0.35` earn 70% of the Lv1 parent. Lv2 is +79%, Lv8 +48%,
  Lv20 +27%. `BabyIncome` 0.35 -> 0.5 makes children exactly match the parent, and makes
  EconomyService's own "immediately net-positive" comment true. SlimeConfig is the other
  agent's file.
- **ROLL COST IS ALWAYS EXACTLY 6 SECONDS OF INCOME** (`max(50*1.5^rebirths*tierMod,
  Rate*6)`), against a 5.78s reel cycle -- so rolling is neither sink nor gain, forever, at
  any colony size. Stable, but it can never be a decision.
- **RANDOM SLIME IS A NEAR-DEAD PRODUCT FOR NEW PLAYERS.** `BackpackService.GrantRandom`
  rolls against `MaxSlimeTier`, so a rebirth-0 buyer pays 24 R$ for a guaranteed tier-1
  common -- and its button is on screen from t=0. A paid roll should not obey the gate.
- **Monetization:** 36 developer products + 3 passes. Coin packs, both Starter Packs, both
  Bundles, Robux food and every gamepass granted **completely silently** -- now confirmed
  centrally in ProcessReceipt after the receipt is durable. Bundle ids wired
  (3703669639 / 3703670438) and their coin amounts cut 5M/15M -> 250k/150k, because both
  sell at 80 R$ and the old values beat the 480 R$ 10M pack ~90x.
- **Live dashboard prices are config x 0.8** for every product (49->40, 149->120, 599->480).
  Config is the list price; do not "fix" it to match.

## The economy after the 2026-08-27 pass — FINAL NUMBERS

Method and the four diagnostics are in [[idle-economy-design]]. Where it landed:

- **THE SINK WAS NEVER MISSING — NOTHING POINTED AT IT.** The "economy has no sink"
  finding was measuring a player who refuses to rebirth. Same config, 4 hours:
  never rebirths = **3.1%** of income spent, 4,211/s, 45M idle. Rebirths when dry =
  **96.5%** spent, **80,433/s**, 99 endless-tail levels. Nineteen times the income.
  The endless tails absorb a mature economy exactly as designed; they need
  `minRebirths 2`, reached at 28 min.
- **The rebirth nudge is the single most load-bearing prompt in the game.** It used
  to fire the moment the player could first AFFORD rebirth 1 — minutes before they
  ran dry, so it landed while the tree was still full and read as noise — then never
  spoke again. Now fires when `cash >= cost * 2` (banking, not saving), stays live
  through **rebirth 2** (the endless-tree unlock), once per level, and names the
  payoff. `RebirthController`.
- **`COST_SCALE` 6 -> 4.5.** Reward is 1.25^n, so cost/reward was 4.80x — each
  rebirth 4.8x longer than the last, putting R4 at 73 min and R5 at 5.6 HOURS. Now
  3.60x: R5 ~1.8h, all six tiers ~2.5h, R7 still 32h out.
- **Food price now scales with the player's income** (`FoodConfig.PriceFor`, called
  by both `FoodShopService` and `FoodController` — one rule, two readers). It was
  the only flat sink in the game and had decayed to **0.07%** of income. Pivot 434/s
  (below it nothing changes, so FTUE is untouched), exponent 0.85, cap 250x, snapped
  to a 1.25 ladder so the price does not creep while the panel repaints every second.
- **Side effect worth knowing:** giving cash somewhere to go took sink capture
  96.5% -> **99.6%** AND fixed a separate problem — "never splits" had scored 109% of
  optimal and "misses 70% of rolls" 106%, i.e. skipping the two signature verbs won.
  Both fell back to ~100%.
- **Soft tier gate.** `MaxSlimeTier = 1 + rebirths` used to hard-zero everything
  above it, so a rebirth-0 player rolled **9 of 50 slimes**, saw all nine in 3.3
  minutes, hit their first repeat at 24 seconds, and then watched the reel repeat for
  seventeen minutes. Now `weight *= 0.07 ^ (tier - maxTier)`: ~2.4 above-gate pulls
  in the first 207 rolls, tier 3+ at ~1 in 7,400. Rebirth 1 still multiplies tier-2
  odds 12.4x. `OVER_GATE_ODDS` in `SlimeVariants`; set 0 to restore the wall.
- **Ablation: only one player mistake is unrecoverable.** Never rebirthing = 9.7% of
  optimal, stuck 98 of 120 min. Everything else is fine: random upgrade order costs
  0%, AFK half the time 19%, and a casual player missing half their rolls finishes
  slightly AHEAD. The game is robust to stupidity everywhere except prestige.
- **Verified in a live playtest**, not just simulated: 37 services, 38 remotes, clean
  boot, soft gate confirmed server-side at t1=98.82/t2=1.167/t3=0.017.

See [[idle-economy-design]], [[be-the-captain]], [[studio-mcp-reconnect]], [[success-formula]].

## Still open
- **Nothing was verified in a live playtest this session** -- `start_playtest` has no `instance_id` parameter and THREE Studio windows were connected, so it timed out every attempt. Everything above is verified by compile check (`loadstring` on all 7 edited files) plus numeric simulation against the real Pad. The UI changes (settings contrast, rewards scroll, food prices, tips) still want one visual pass.
- Backpack / Food scrollers: `ScrollSizing` grid path rewritten earlier, only Index re-verified after.

## Balance numbers (measured, not guessed)
- **Boss stall root cause:** at wave 10 the boss hit for **101** vs a level-3 slime's **88 HP** -- a one-shot. Colony dps 160 vs 5,273 boss HP = 33s to kill, which never arrived because the colony evaporated. Fixed by `BOSS_HEALTH_MULT 7 -> 3.5` and a **no-one-shot cap: any hit <= 60% of the target's max HP**.
- **Side effect worth knowing:** because the cap is 60% of the *target's own* HP, hits-to-down is now **flat at 2 across every level**. Levelling buys offence only, not survivability.
- `KNOCKOUT_SECONDS = 15`. This drives how many grey slimes are on screen far more than knockout *frequency* does. Drop to 8-10 if the field still reads as noisy.
- **Podium is priced in leakers:** `PODIUM_LEAK_BUDGET = 10` flat at every wave (43 fully upgraded), 25% repair between waves.
- **A payback-optimal player NEVER rebirths** (simulated 385h, still R0). Rebirth is never locally optimal, so the loop is driven entirely by the rebirth-gated upgrades and the capacity ceiling. Those gates are load-bearing.

## Standing preferences confirmed
- **No dashes in player-facing text** (em dash or ` -- `). Only `warn()` strings may keep them.
- Two fonts only: **Montserrat ExtraBold** (body) and **Heavy/Black** (headings). Studio shows 900 as "Black"; the Luau enum calls it `Heavy`.
- `AutoButtonColor = false` everywhere.
- Only edit a slider fill's **X**; the Y is an editor decision.
- Player-facing copy is written for a young audience: short, plain, one idea.

## Map layout contract (set 2026-08-21, the radial rework)

The map was reworked from the old ring into a **6-plot radial layout around a hexagonal hub**.
These are the exact numbers -- treat them as the contract when adding or moving anything.

- **Plots sit at exactly k x 60 degrees**, radius **164.000**, pivot Y **-0.100810**, yaw = its own
  angle (each plot faces dead centre). Angle map: Plot1 -180, Plot2 -120, Plot3 -60, Plot6 0,
  Plot5 60, Plot4 120. Note the order is NOT numeric -- Eriol rearranged which plot sits where.
- The pad **is** the plot pivot (pad local offset is 0,0,0), so the pivot is the reliable handle.
- `Bottom` (the island underside): top flush with the pad at -0.101, bottom at **-12.870**,
  which is exactly the opaque water top. Thickness 12.769.
- **Hub** = `Leaderboards.Hub.Centre_Hub`, a regular hexagon MeshPart, 156.00 x 6.00 x 180.13
  (ratio 1.1547), **yawed 30 degrees so its FLATS face the plots, not its vertices**. Deck top 0.000,
  flat radius **78.00** verified by raycast in all six directions. `Centre_HubRock` sits under it.
- **Bridges** live in `workspace.Bridges` as Models `Bridge_Plot1..6`, **88 parts each**. They are
  **ARCHED**, spanning radius 77.54 -> 109.44, deck top -0.062 at the ends, deck 10.40 wide.
  THE ARCH LAW: use a **cosine profile**, y(z) = (rise/2)*(1 + cos(pi*z/halfLen)) -- NOT circular or
  parabolic. Cosine has **zero slope at both ends**, so the deck meets the flat hub and flat island
  with no kink; a circular/parabolic arc arrives at full slope and creates a visible crease.
  Rise 4.2 over span 31.9 = ratio **0.132**, max deck slope 22.4 deg. (A real Japanese moon bridge
  is ~0.36 rise/span -- far too steep to run up, it needs steps.)
  Recipe per bridge: 17 `Arch` segments (full pitch, NO gaps, so collision never breaks) sitting
  under 17 gapped `Plank` slats (deck still reads as planks); 2 `Abutment`s closing the end seams;
  14 `Post`s (0.60x3.00x0.60) which stay **vertical even where the deck tilts**; 12 `RailTop` + 12 `RailMid`
  segments spanning post-to-post; 14 `PostCap` accents (0.85x**0.70**x0.85 -- Eriol wanted these
  chunky; the original 0.25 was too thin). Abutments 12.00x1.55x2.40 at z=+/-15.60. Palette is Eriol's: Dark orange deck,
  Reddish brown timber, Rust rails, Bright orange caps. Studs on deck/abutments, Smooth on thin
  rails and posts.
  Placement idiom: `base * CFrame.new(x, DECK_TOP + archY(z), z) * CFrame.Angles(-atan(slope),0,0)
  * CFrame.new(0, -th/2, 0)` -- put the TOP face on the curve, then drop half the thickness along
  the part's OWN local Y, never world Y.
  Verified: 0.00 at hub -> crown 4.14 -> 0.02 at island, no gaps, worst step 0.664 (a plank gap),
  well under the 2.0 climb limit.

**Why 6 and not 8:** Eriol said "8 plots" but there are 6. Hexagon was chosen because facet count
must equal plot count -- an octagon leaves 2 dead frontages and its 45-degree flats fight 60-degree plots.
If the game ever goes to 8, the hub must become an octagon AND the ring re-spaced to 45.

**Nothing reads the layout attributes.** `RingCFrame` / `LayoutIndex` / `LayoutAngle` /
`PadElevation` / `WorldCentered` exist on every plot but appear in **zero** of 318 scripts. They
are breadcrumbs only. All gameplay code resolves plots **by name**
(`workspace.Plots:FindFirstChild(plotName)`), so geometry can be moved freely. I refreshed those
attributes to describe the current ring and added `RingRadius`.

**Plots are now byte-identical in local space** (verified by multiset diff of every part's
name/size/local position/yaw). Real drift that was fixed: Plot2's RaidSpawn row was a full slot
out (11.67 studs) and its border sat 0.06 low; Plot6's Buttons were 0.53 thick instead of 0.27.
Spawn points were matched by their **SpawnIndex attribute, not by proximity**, so index N is the
same physical spot on every plot. Rig/humanoid descendants were skipped so no Motor6D broke.

Build technique for the islands themselves is in [[stud-ground-technique]].

**Symmetry verification idiom (bridges, and anything mirrored).** Never compare geometry with
string keys built from `%.2f` floats -- `-0.00` vs `0.00` and 7.37 vs 7.38 produce dozens of FALSE
mismatches. Compare with a **tolerance-based nearest-match** instead (same name+colour, size within
0.02, then nearest local position within 0.02). With that, all 6 bridges verify at **0.0000 studs**
deviation and 0 unpaired mirror parts. Same trap applies to the plot diff -- see the RaidSpawn
name-collision note above.

**Mirror convention.** Bridge-local **+Z points outward toward the plot**. Looking outward from the
hub, the viewer's RIGHT is local **-X** (right = forward x up = Z x Y = -X). Eriol's "right side"
edits therefore live at local X<0.

**MaterialVariant vs SurfaceType -- do NOT confuse these.** This place has four MaterialVariants in
`MaterialService`, all `BaseMaterial = Plastic`: `Inlet`, `Studs`, `Universal` (ColorMap
rbxassetid://10509840768, StudsPerTile **2**) and `Weld`. That is a *different axis* from the legacy
per-face `SurfaceType.Universal` / `.Studs` enum. When Eriol says "the Universal material variant"
he means `part.MaterialVariant = "Universal"`.
A variant only renders when the part's `Material` equals the variant's `BaseMaterial`, so **always
set `Material = Plastic` first**, then the variant -- otherwise it silently does nothing.
All 528 bridge parts are now `Plastic / Universal`. Workspace census: 692 Universal, 234 Weld,
410 plain.

**Water level is a GAMEPLAY constraint, not just a look.** Players fall into the channels between
plots. To climb back out unaided the water surface must be within jump reach of the island top.
StarterPlayer uses `CharacterUseJumpPower = false`, `CharacterJumpHeight = **7.20**` (so JumpPower 50
is ignored -- read JumpHeight, not JumpPower). Island top is -0.101, so the walkable water surface
sits at **-4.60**, a 4.50 stud climb with 2.70 studs of margin. It was -11.52 (an 11.42 stud wall,
completely inescapable). Two planes, both CanCollide, keep their 1.37 spacing:
`Electric blue` top **-4.60** (transp 0.80, the surface you stand on) over `Medium blue` top **-5.97**
(opaque). Lowest bridge point -1.61 leaves 2.99 studs of clearance. Raising water also submerges the
bottom 4.6 of `Centre_Hub` and the island `Bottom`s, which is what makes hub and islands read at a
matching height above the waterline.

**`workspace.Cameras` are LOADING-SCREEN markers, not gameplay cameras.** `ReplicatedFirst.LS` reads
`Cameras.Cam1` as the base shot and `Cameras.Plot1..Plot6` to frame *your own* plot's podium and food
stall. The Model is `ModelStreamingMode = Persistent` on purpose -- the parts are 1 stud and far from
spawn, so without that they had not streamed in when LS runs. **They do not follow the plots**, so any
plot move silently breaks them (they were still on a two-revisions-old linear strip at X +/-194.7).
Fix by placing all six at ONE shared plot-local offset: camera `(24, 19, 22)` looking at `(-10, 4, 64)`,
which puts Podium 10.9 deg and Food 13.2 deg off centre at FOV 55. Keep `Cam1` synced to `Plot1`.

**capture_screenshot grabs a RUNNING PLAYTEST CLIENT if one is open**, even when the plugin's
`RunService:IsRunning()` reports false in Edit context. Symptom: the screenshot never changes and
shows the game HUD. Edit-DataModel writes still land correctly -- verify numerically (raycasts,
angle-to-target) instead of trusting the image, and ask Eriol to close the play window.

**Never let a modal block an automated/AFK session.** `ResultsController` showed the modal
"COLONY DEFEATED" screen (blur + hidden HUD) after every raid and waited for a button press. With
AutoRaid on and the player away, nobody pressed it, so the blur sat there forever while automation
kept running underneath. Fixed by gating the remote handler on
`plot:GetAttribute("AutoRaidEnabled") == true` (resolved via the standard idiom
`player:GetAttribute("Plot")` -> `workspace.Plots:FindFirstChild(plotName)`); when set, it fires
`actionRemote:InvokeServer("continue")` inside a `task.spawn` (InvokeServer yields, so it must not
block the event handler) and never calls `showResults`.
Why suppressing is safe -- **verified, not assumed**: `pendingRaidResults` is read ONLY by
`revivePendingRaid` and `handleResultAction`. It does **not** gate `RaidService.Start`, and
`AutomationService.runAutomation` restarts the raid itself every 0.5s while `AutoRaidEnabled` is set.
So the screen is purely cosmetic for an auto-raider. One gate only, in the remote handler -- a second
check inside `showResults` would be the "two entry points drift apart" trap their own HudController
comments warn about.
General law: session length and retention are what actually earn (ads scale with sessions x length,
IAP with retained buyers), so ANY modal that can outlive the player's attention is directly burning
revenue. Audit new UI for "what if they are AFK?".

**Studio gotcha:** with a playtest running, edit scripts via `find_and_replace_in_scripts`, NOT
`execute_luau` Source writes -- the latter are rolled back when the playtest stops. Also
`get_script_analysis` takes no `instance_id` and times out when several places are connected; check
syntax with `loadstring(script.Source)` inside `execute_luau` against the edit instance instead.



## Session 2026-09-02/03 -- what shipped, and the beta verdict

Release checklist artifact: https://claude.ai/code/artifact/3b59319e-702c-4de2-b1b3-39b8109d81bc
(24 items, 7 dependency-ordered phases, checkboxes persist in the browser.)

**Shipped and verified live**
- **Index mutation previews fixed.** The four mutation skins SHARE one grayscale mask and were told apart ONLY by `SurfaceAppearance.Color`; `Viewport3D.bakeColorMapsForViewport` baked the mask into TextureID and destroyed the PBR object, so every mutation rendered grey. Tinted skins now keep their SurfaceAppearance. Verified on all 5 pages.
- **Satchel disabled** (`StarterPlayerScripts.SatchelLoader.Disabled = true`) -- NOT deleted, because `TopbarController` requires TopbarPlus from inside `ReplicatedStorage.Satchel`.
- **Custom hotbar is live and modular**: `ReplicatedStorage.Modules.InventoryHotbar` with `.Start({ gui, describe })`; the ScreenGui LocalScript is a ~78-line bootstrap holding the only slime knowledge. Tiles are real Tools; select equips, re-select puts away; slime tiles show the SPECIES name only and the hover panel reveals mutation/damage/value.
- **Tutorial menu gate** in `HudController`: blocks every panel except the one the step needs (Food at 3-4, Upgrade at 10, Settings always). Enforced in `open()` AND in the Visible watcher AND on every non-panel frame, because `Rewards` had no watcher and stayed open.
- **Index milestone rewards**: shared schedule in `ReplicatedStorage.SlimeShared.IndexRewards` (5, then every 10, bundle every 50), granted in `IndexService`, claims persisted, back-fill marks old milestones claimed WITHOUT paying.
- **Chrome now derives its slide direction** from where each element sits (see [[roblox-ui-craft]]).
- **Upgrade-tree connector lines removed** from `UpgradeController`.
- **Notification ramps** reworked; **auto-roll 10s -> 8s** (raid 15 -> 12).

**BETA BLOCKERS -- 1 and 2 CLEARED 2026-09-03**
1. ~~Index reward grants never executed~~ **PROVEN WORKING.** Nothing was broken; it had simply never been exercised. The way to drive it is `!spawn me <variant> 1`, which goes through `SlimeFactory.spawn` -> `IndexService.Record` like every other spawn. Verified live: 5 -> "5 found! +$4.3k", 10 -> "10 found! 2x Luck" (`Boost_luck = 2` applied), discoveries 6-9 paid nothing, and the saved profile carries `indexRewards = {5, 10}` so a rejoin cannot re-pay.
2. ~~Bat and Edit have no TextureId~~ **RESOLVED AS A DELIBERATE BLANK.** All three tools (Hammer included) now render no art until Eriol supplies vectors. Ids go in `TOOL_ICONS` at the top of the hotbar bootstrap; `describe().icon` returning `""` means "decided: no art yet" and the module honours it OVER the Tool's own TextureId. Hammer's shipped TextureId was programmer placeholder art and one iconned tile beside two empty ones looked worse than three empty ones.
3. **No defence stat anywhere in the tree** -- hits-to-down is flat at 2 forever, so deep raids are an unbuyable wall.
4. **Overflow tray stops scrolling past one row** -- `AutomaticCanvasSize` ignores scale-sized children.
1 and 2 are an afternoon and should be done before anyone plays. 3 and 4 are shippable to a closed beta if testers are told.
