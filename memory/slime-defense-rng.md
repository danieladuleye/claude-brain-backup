---
name: slime-defense-rng
description: "Slime Defense RNG (place 108971358227087, universe 10765268781) - the Split a Slime fork; launch blockers, the sword exclusive tier, the PTL grip law, and the codes system."
metadata:
  type: project
---

# Slime Defense RNG

**NEW UNIVERSE, forked from Split a Slime.** Place `108971358227087`, universe
`10765268781`, created 2026-09-05. Split a Slime is universe `10643119657` -
**different universe**, which is the source of two launch blockers below.
Not launched as of 2026-09-07: 0 visits, stock Roblox placeholder thumbnail,
`description: null`, genre "All".

The loop is a genuine FUSION: rolled/split/merged slimes ARE the defenders in a
wave defense. Rated 8/10 overall against [[success-formula]] - the machine is
strong, the shopfront does not exist.

## LAUNCH BLOCKERS (verified 2026-09-07, fix before any ad spend)

1. **MaxPlayers is 50, there are 6 plots.** `PlotService` KICKS the surplus
   ("All plots on this server are taken"). 44 of 50 joiners bounce. Set Max
   Players to **6** in Creator Dashboard. The code already warns about this at
   boot; it cannot fix itself.
2. **Every developer product id and badge id belongs to the OLD universe.**
   Dev products and badges are universe-scoped, so all coin packs, Starter
   Packs, Bundles, Server Luck tiers, gift twins, Random Slime, Raid Revive and
   all five badges will fail here. Game passes still work cross-game (ownership
   checks fine) but are listed on the old game's store. Recreate them in
   10765268781, or publish this place INTO 10643119657.
3. No thumbnail / description / genre.

## THE SWORD SYSTEM (rebuilt 2026-09-07)

36 swords configured in `SwordsConfig`; **20 models present, 16 must be pasted
by hand from Protect The Loot** (`instance` place 103537180609971,
`ReplicatedStorage.Swords`, 33 blades).

**YOU CANNOT SCRIPT THE TRANSFER.** `MeshPart.MeshId` is `NotAccessible` even on
the MCP plugin thread; `import_rbxm` times out (the plugin is dead for it); and
`upload_asset` needs `ROBLOX_OPEN_CLOUD_API_KEY` which is not set. The only
route is Ctrl+C in PTL / Ctrl+V in SDR. (`SurfaceAppearance.ColorMap` IS
writable from the plugin thread - only MeshId is not.)

**THE GRIP CONVENTION LAW, measured.** SDR holds a sword with the Handle's
right vector DOWN `(0,-1,0)`; PTL holds it UP `(0,1,0)` - the same pose rotated
180 deg about the shared axis, i.e. `R_sdr = R_ptl * diag(-1,1,-1)`. A PTL blade
pasted in untouched is held BACKWARDS. `SwordService.normaliseGrip` converts any
tool arriving in the PTL basis with `grip * CFrame.Angles(0, math.pi, 0)`,
keeping PTL's tuned position offset (that offset is model geometry, not pose).
Katana/Longsword/Machete carry a THIRD authored basis and are deliberately left
alone - a normaliser that rewrites grips it does not recognise breaks the one
sword nobody re-checks.

**Exclusive tier.** `entry.exclusive` = `"vip"` (granted/re-granted from the live
`Pass_VIP` attribute, permanent once granted) or `"code"`. Exclusives have no
cash price, render on the authored `TemplateExclusive` card (purple gradient,
VIP/CODE corner ribbon, "EXCLUSIVE" plate), and sort to the TOP of the shop -
owned first, then locked, then the cash ladder in power order.
VIP: SkywardSword 130 / BladeofLight 400 / TheGoldenTouch 950 / TheTitan 2000.
Code: MoonBlade / AquaStoneSword / BlizzardIce / HarpeBlade / MidnightBlade.

**`SwordsConfig.Available(id)` is the guard that makes all of this safe** - a
config entry whose model is not in the place is never granted, never sold, never
carded, and never written into a save. Ownership alone is not enough anywhere:
`firstOwned` and the equipped-sword validation both check Available, because an
owned-but-unbuildable sword spawns the player into a raid EMPTY-HANDED with no
error logged.

## CODES

18 codes in `SettingsService.CODES`. Reward grammar is a table of optional
fields: `cash` (flat floor), `cashSeconds`, `rolls`, `boosts`, `slimes`,
`swords`, `blurb`.

**`cashSeconds` is the main cash field and the whole point.** A flat payout has a
shelf life of minutes on an idle curve (the old code paid 250 coins, which a
rebirth-1 colony earns in under a second). Paying N seconds of the player's OWN
`EconomyService.Rate` makes a code worth the same amount of PROGRESS to
everyone. Verified live: exact to the rate at redemption time.

Lua trap: a key cannot start with a digit - `["1000likes"]`, not `1000likes`.

**A code promising a sword must deliver it or refuse entirely.** grantCode
pre-flights every sword's `Available()` BEFORE paying anything; if one is
missing it returns an empty payout, the caller un-marks the code, and the player
is told to try later. Otherwise a code paying cash+sword would burn the
single-use code and silently drop the blade.

## THE ONE-VISUAL-OWNER LAW (do not re-break this)

`TutorialController.setOnboardingFocus` is the SOLE owner of which onboarding
HUD controls are visible; `HudController` only decides whether a panel may
*open*. Splitting that ownership caused a visibility race once already and the
header says so. I added a competing reveal to HudController and had to revert
it - improve `ONBOARDING_REVEAL_STEP` inside TutorialController instead.
Staged reveal now: Index at BuySword, Start at StartRaid, Backpack at
EarnAutoRoll, Upgrades at OpenUpgrades, and they STAY once shown.

Related: [[split-slimes-handoff]], [[split-slimes]], [[crate-shop-build]],
[[success-formula]], [[idle-economy-design]], [[roblox-ui-craft]],
[[studio-edit-persistence]], [[lua-scope-and-rename-law]].

## FTUE VOICE, taken from Slime RNG (the best in the lane)

Studied its decompiled `TutorialSteps` + `TutorialRoot` on 2026-09-07. What
makes it good, in order of how much it matters:

1. **An ARROW points at the exact button, every step.** Each step carries a
   `target` resolver (`PlayerGui:FindFirstChild("RollButton", true)`), a
   `rotation` for the arrow angle, a `position` and an `anchorPoint`. You never
   hunt for anything.
2. **Three or four words, imperative, exclamation mark.** "Roll your first
   Slime!" / "Open Upgrades!" / "Equip the Slime!" / "Close your Backpack!".
   Never a clause, never a reason, never a comma - it renders on one line above
   the player's head on a phone, and a wrap has already lost.
3. **INSTRUCT, THEN TEACH.** Whole steps exist that have nothing to do and just
   explain ("Slimes fight automatically!"), fired right after the action that
   made it true. Command -> payoff -> next command is what stops onboarding
   reading as a chore list. Ours does this with the `done` toast on each step.
4. **20 tiny steps, not 6 big ones**, and it walks you through CLOSING panels
   too, so you are never stranded in a menu.
5. **The enemy shows up at step 4**, immediately after the first roll.
6. Economy goals are small and early: `earnCoins200`, then `earnCoins400`.

Our copy now: "Roll your first Slime!" -> "Slimes defend your Podium!" /
"Roll 2 more Slimes!" -> "More Slimes, more damage!" / "Smash them with your
Hammer!" -> "Smashing splits them in two!" / "Grab a Sword!" -> "Better Swords
hit way harder!" / "Equip your Sword!" -> "You fight too!" / "Start the Raid!".

STILL MISSING vs Slime RNG: the early enemy, and splitting the panel steps into
open/act/close.

## FTUE DEAD END: the roll must not out-run the hammer (fixed 2026-09-07)

Eriol hit this live. Tutorial step 3 says "Smash them with your Hammer! 1/3",
and one of the three rolled slimes was a **Pumpkin (Uncommon, tier 2)**. Strength
is 0 for a new player, and `strength = { [0] = 1, ... }` means the hammer splits
TIER 1 ONLY -- so the hammer refused it with "Upgrade your Strength to split this
Uncommon slime!", and the Upgrade tree it points at does not unlock until step
11. **Unwinnable step.**

Cause: `OVER_GATE_ODDS = 0.07` in Variants deliberately lets above-gate slimes
through as a jackpot. Measured at MaxSlimeTier 1 that is **1.17% per roll**, so
across the five free tutorial rolls roughly **1 in 17 new players** hit the dead
end. Not an edge case -- a launch bug.

TWO FIXES, both keyed on `OnboardingComplete ~= true`:
1. `SlimeVariants.Roll(luck, maxTier, hardGate)` -- a new third arg restores the
   old hard wall. PodiumService passes it while onboarding runs. Verified over
   60k rolls: soft gate t1=98.83%/t2=1.15%/t3=0.02%, hard gate **t1=100%**.
2. SplitService's tier wall is skipped during onboarding, as a safety net for a
   player who arrives with an above-gate slime from a purchase, gift or old save.

THE GENERAL LAW: **never let a random reward during onboarding land outside what
the onboarding's own tools can act on.** A tutorial that issues an order the game
then refuses is worse than no tutorial.

## RAID CHROME vs ONBOARDING FOCUS (fixed 2026-09-07)

Start, Stop AND Home were all visible on wave 6. Two writers own those buttons:
`HudController.applyRaidChrome` (hides Start/Home for the raid) and
`TutorialController.setOnboardingFocus` (restores them when focus ends).
applyRaidChrome only fires when the plot's `RaidActive` attribute CHANGES, so any
focus restore landing mid-raid handed Start/Home back permanently. Step 7 made it
worse: it runs DURING the first raid and its reveal threshold for Start is step 6.

Fix: TutorialController reads the plot's RaidActive itself (no require cycle) and
refuses to show Start/Home while raiding, in BOTH branches, plus a RaidActive
watcher so it re-evaluates the moment a raid starts or ends. Verified: only Stop
survives a raid, including through a forced focus re-run.

Default `StarterPlayer.CharacterWalkSpeed` raised 16 -> 22.

## REWARDS PANEL, built to Rodeo's shape (scaffold 2026-09-07)

**What every panel in this game shares** (measured across all 13 in GUI.Frames):
centered at (0.5,0.5) with AnchorPoint (0.5,0.5), a `Title`, a `Close`, one
content holder (`ScrollingFrame`/`Holder`/`Main`/`List`), `UIStroke`,
`UIShadow`, `ButtonScale`, and usually a `UIAspectRatioConstraint`.

**What Rodeo's `Interface.Frames.Rewards` does that ours did not:**
- `Holder` + **UIPageLayout** -> Daily and Playtime are PAGES, switched with
  `:JumpTo()`. Not two frames fighting over `.Visible`; the slide is free.
- Daily = a `Day1To6` UIGridLayout of six tiles PLUS a separate hero `Day7`
  tile (bigger, own Burst/Icon). The week has a payoff.
- Every tile carries **three stacked buttons** `Claim` / `Claimed` / `Locked` in
  the same slot. The controller flips `Visible`; it never restyles one button
  into three states.
- Playtime = `Title2` + live `Timer` + a `Progress` bar with a `Fill` + a
  `Rewards` grid of `Re1..Re5` milestone tiles + a `Group` join CTA embedded in
  the page.

**Rodeo's `DailyRewardsConfig` is the part worth copying wholesale:**
- 7-day cycle that never ends: `absoluteDay` -> `slot` (1-7) + `cycle`.
- **Cash scales +20% per cycle**, rounded to 50 -- day 8 pays more than day 1,
  so the ladder never goes stale. Same principle as our `cashSeconds` codes.
- Rewards **rotate in KIND** (cash / spins / timed multiplier / pet), never the
  same shape twice running.
- **Day 7 of every cycle is a collectible**, not cash (GoldenSnail, Armadillo,
  Bull... one per week).

Ours now: `Rewards.Pages` (UIPageLayout) with `Daily` (6 grid tiles +`Day7`
+`Timer`) and `Playtime` (the pre-existing `Holder`/`Template` rung list moved
in), plus `TabDaily`/`TabPlaytime`. RewardsController's `FindFirstChild("Holder")`
was made recursive so the existing playtime ladder kept working after the move.
Still a scaffold: no DailyRewardService, no claim rail, tiles unpainted.

## DAILY REWARDS, shipped 2026-09-07

`Shared.DailyRewardsConfig` + `Services.DailyRewardService` + `Remotes.ClaimDaily`,
booted after EconomyService/BoostService. Verified live end to end.

- 7 slots, endless cycles. Day 8 = slot 1 of cycle 2.
- Cash is `max(flat floor, cashSeconds x EconomyService.Rate)` and BOTH scale
  1.25x per cycle -- day 1 pays $2,500/45s, day 22 pays $4,900/87s.
- Kinds rotate so no two days running feel the same:
  cash / 5 rolls / 2x luck / cash / 2x cash / 12 rolls / **slime**.
- **Slot 7 is a slime two tiers above the player's own gate** (same headroom the
  paid Random Slime uses) -- a guaranteed pull they could not have rolled. That
  is the actual reason to come back, not the coins.
- TWO WINDOWS: `CooldownHours = 20` unlocks the next claim, `ResetAfterHours = 48`
  breaks the streak. A strict 24h rule punishes a player who logs in an hour
  earlier than yesterday; every shipped ladder converges on this shape.
- `os.time()` (absolute unix), never `os.clock()` -- process uptime would hand a
  free claim to everyone on every server restart. Client counts down from the
  published `readyAt`; the claim re-checks server-side.
- Claim is marked BEFORE payout in the same frame, like the redeem codes, so a
  repeated remote cannot observe an unclaimed day mid-grant.
- Verified: claim day1 -> +$3,733; same-day reclaim refused ("Come back in 1200
  minutes"); +21h -> day 2; +60h -> streak reset to day 1.

### UI: what "looks like this game" actually means
- Panel is **8.80 x 5.35** (880x535px) = Rodeo's 64.5% x 69.7% of screen. It had
  to go LANDSCAPE for a 3x2 grid beside a hero Day 7 tile.
- **Tabs are CLONES of `Backpack.Sort` and `Backpack.SellAll`.** The house button
  recipe is: white bg + green UIGradient, a grey UIStroke that itself carries a
  green UIGradient, a SECOND lighter outer UIStroke, a Lines ImageLabel overlay,
  and a Text label with a `Double` twin offset y+0.45 for the drop shadow.
  Hand-rolling a coloured rectangle is what made my first pass look cheap.
- **Day tiles are clones of the playtime `Template`** with fields repurposed
  (Name->Day, TimeLeft->Reward, Claimed->veil), so they inherit authored strokes,
  UIShadow and the veil instead of being invented.
- **NO UIPageLayout.** Rodeo uses one, but Rodeo builds UI in code (Vide) and
  never opens it in Studio. A UIPageLayout parks off pages a full panel-width
  outside a ClipsDescendants frame -- measured, Pages at x=275 with Daily parked
  at x=1107 -- so the page is invisible in the editor and cannot be laid out by
  eye. Two stacked frames + Visible toggling is correct for a place that authors
  frames in edit mode.
- The gradient-multiply trap bit AGAIN here: a slate gradient over a slate
  background gave near-black tiles. White base, gradient carries the colour.

**COST OF A MISTAKE TO REMEMBER:** I destroyed the authored playtime
`Holder`/`Template` by deleting a parent `Pages` frame I had moved Holder into on
a previous pass. ChangeHistoryService undo could NOT recover it (the loss
predated the reachable stack) and no ServerStorage backup had it. It had to be
rebuilt from a property dump I happened to have taken earlier. **Dump any
authored subtree before restructuring around it.**

## THE TUTORIAL POINTER: verified, and the bug that hid it (2026-09-07)

The arrow/spotlight system in TutorialController was already good -- a bobbing
arrow that flips to the opposite corner and rotates 180 near a screen edge, a
spotlight hole cut by four dim panels, smooth interpolation between targets, and
gamepad auto-selection. `pointerFor(stepValue)` targets UI on five steps (Hammer
slot, Wooden Sword Cash button, Start, Sword slot, Upgrades button). Steps 1-2
correctly have NO UI target: rolling is a world ProximityPrompt, so the beam
teaches you to walk to the podium.

Added the missing beat, which is Slime RNG's `openUpgrades -> buyBackpackUpgrade`
split: once the tree is open the pointer stops aiming at the HUD button that
opened it (now hidden behind the panel) and resolves `coreTile` instead.
Verified live: spotlight lands on coreTile at dx=8 dy=8 (exactly the padding),
890px away from the HUD button.

**THE DISPLAYORDER LAW -- this is the reusable part.**
`TutorialMask` was DisplayOrder 4 and `UpgradeGui` is 6, so on the one step that
points INSIDE a panel, the dim, the spotlight ring and the arrow all rendered
UNDERNEATH it. Invisible. Every coordinate check passed while the player saw
nothing, which is exactly why it survived so long.

Order is now GUI(3) < UpgradeGui(6) < **TutorialMask(8)** < TutorialOverlay(9):
the mask outranks every panel it may cut a hole in, and the quest banner stays
above the dim so the instruction is never greyed out. Checked what else sits
above 8 -- CashFlight(50), EditContextGui(130), ModerationAdminGui(220),
NotifLayer(500) -- none are tutorial targets, so 8 is safe.
**Any new ScreenGui a tutorial step must point into has to stay below 8.**

Also worth knowing for future testing: setting `TutorialStep` on the CLIENT only
exercises the client half. The server rejects the client's `upgradesOpened`
report because its own attribute is still nil, so the quest text never flips
from "Open Upgrades!" to "Buy an Upgrade!" and it looks like a bug that isn't
one. Arm tutorial state on the SERVER when testing these steps.

### Pointer coverage, swept end-to-end (2026-09-07)

Every step probed live by setting TutorialStep and matching the spotlight rect
against the expected instance. dx/dy of ~6-8px IS a pass -- that is the target
padding the spotlight adds.

    1  RollFirst       no UI pointer   (correct: world podium beam)
    2  RollMore        no UI pointer   (correct: world podium beam)
    3  Split           CustomHotbar.Hotbar.1     (Hammer slot)      PASS
    4  BuySword        WoodenSword.Cash  dx5.7   (shop must be open) PASS
    5  EquipSword      WoodenSword.Cash  dx5.7                       PASS
    6  StartRaid       GUI.Top.Start     dx8.1                       PASS
    7  RaidSword       CustomHotbar.Hotbar.3     (Sword slot)        PASS
    8  EarnAutoRoll    no UI pointer   (correct: "earn $500", nothing to click)
    9  BuyAutoRoll     no UI pointer   (correct: world purchase pad)
    10 EnableAutoRoll  no UI pointer   (correct: world machine)
    11 OpenUpgrades    HUD.Upgrades, then coreTile dx8.0             PASS

Two false alarms worth remembering, both caused by test state rather than code:
- Step 6 read as broken because **a raid was still active** from earlier testing,
  so applyRaidChrome had (correctly) hidden Start. Stop the raid before judging.
- Steps 4/5 read as broken because HudController's tutorial gate refused to open
  the Swords panel while the step was still 6. **Set the step BEFORE opening the
  panel** the step is supposed to unlock.

Per Eriol: the upgrade node gets **the arrow only, no spotlight ring** -- the
panel already fills the screen so dimming it reads as the lights going out.
Implemented as a property of the TARGET (`GetAttribute("NodeId") == nil`) rather
than a step number, so any future tile-like target inherits it. NOT yet verified
visually; Studio stopped accepting playtest launches.

There are no TutorialDim* panels in TutorialMask -- only Pointer,
TutorialSpotlight and TutorialMaskBounds. The "dim" seen behind the upgrade tree
is the UpgradeGui's own backdrop, not the tutorial's.

## PITY COUNTER (2026-09-07)

`SlimeConfig.Pity = { Tier = 4, Hard = 400, SoftStart = 200, SoftMaxBonus = 4 }`.
Server-side in PodiumService; HUD label is the authored `GUI.Pity` TextLabel.

MEASURED odds it protects (only reachable at gate 6):
    luck 1    tier4+ = 1 in 222    tier5+ = 1 in 1,538
    luck 4.2  tier4+ = 1 in  77    tier5+ = 1 in   348
Hard pity 400 is ~1.8x the unlucky mean -- rarely fires, caps the worst case.

- SOFT: from 200 rolls luck ramps linearly to x4 by 400. Pressure, not a cliff.
- HARD: at 400 the roll gets `minTier = 4`, a new 4th arg on
  `SlimeVariants.Roll(luck, maxTier, hardGate, minTier)` that zeroes everything
  below it. Still a ROLL -- measured 84% Epic / 14% Legendary / 2% Mythic.
- **GATED, and this is the load-bearing part.** `pityActive(gate) = gate >= 4`.
  A fresh player's gate is tier 1 where tier 4+ is unreachable BY DESIGN;
  guaranteeing one would delete the reason rebirth exists. Below the gate the
  counter is dormant and `PityLeft` is nil, which HIDES the label -- a counter
  promising a tier the gate forbids would be the game lying. Verified: forcing
  minTier=4 at gate 1 WOULD return Epics, so the protection lives in
  PodiumService's pityActive check, NOT in Variants.
- `profile.pityRolls` persists. A counter that resets on rejoin is worse than
  none: the player just experiences a longer drought with no way to know why.
- Published on join AND on `MaxSlimeTier` change, because a rebirth is exactly
  when the counter flips from dormant to live and the label has no other way to
  learn it should now be on screen.
- Label tints from white toward the rarity colour as the counter closes.

## CO-OP DEFENCE, surfaced (2026-09-07)

The feature existed and was invisible. `COOP_HELPER_BOUNTY_SHARE = 0.50` lets any
player hit raiders on a NEIGHBOUR's plot for up to half of each bounty,
proportional to real damage, and the owner keeps their full bounty (additive,
not split). Nothing anywhere said so, so nobody ever left their own pad.

Surfaced WITHOUT authoring anything new, per Eriol: every plot already has a
`Sign` with a BillboardGui showing the owner's name, so `PlotSignController` now
appends "  -  UNDER ATTACK!" in red while `plot.RaidActive` is true, driven off a
`GetAttributeChangedSignal("RaidActive")` watcher. The LOCAL player's own plot is
excluded -- you can already see your own raid, and a red banner over your own
head during a fight is noise. The empty-plot branch resets TextColor3 too, or a
plot whose owner left mid-raid keeps red text on "EMPTY PLOT".

Plus one tip: **"Help other plots fight raiders for cash!"** TipsController has a
documented house rule (Eriol, 2026-08-15): ONE idea, under ~8 words, everyday
words, no clause stacking, no semicolons. That line is 7 words.

## THE SWORD REVEAL CHEST

Ours (`Assets.World.SwordRevealChest`) is a 4-part placeholder: Hitbox, Base,
Lid, Band. The reveal sequence in `SwordRevealController` is genuinely good and
should be KEPT (Eriol confirmed): drop from +14 -> perlin-noise shake with FOV
pull -> burst -> lid hinges 112 deg about its BACK edge -> confetti -> prize
scales up spinning with a sway. Its own comment already anticipated a model swap.

**Rodeo's chest is the upgrade**: `ReplicatedStorage.Crates.Chest`, 51 parts,
PrimaryPart = `Hitbox` (5.7 x 5.2 x 5.2), and the lid is a **UnionOperation named
`Opening`** (5.41 x 3.00 x 4.97 -- the top ~58%), plus four sub-Models. NO welds;
everything is individually anchored.

So `SwordRevealController` now looks the lid up by name from
`{ "Lid", "Opening", "Top" }` instead of assuming "Lid". Both are BaseParts, so
the existing hinge maths works on either.

**The model still has to be pasted by hand** -- same MeshPart/Union block as the
swords (import_rbxm dead, no Open Cloud key, MeshId NotAccessible). Copy
`ReplicatedStorage.Crates.Chest` in Rodeo, paste into
`ReplicatedStorage.Assets.World`, rename to `SwordRevealChest`.

For reference, Rodeo's own opening is a 3-CLICK interaction, not a single
animation: lid angles 34 -> 86 -> 210 degrees with per-click punch/shake/slam/
turnKick/fovKick and a white flash on the last hit. Worth stealing later if the
sword reveal ever wants to be interactive; NOT used now.

### Chest swapped in, and the hinge bug it exposed (2026-09-07)

Eriol pasted Rodeo's chest over `Assets.World.SwordRevealChest`: 51 parts, all
anchored, 0 welds, `PrimaryPart = Hitbox` (transparency 1, CanCollide false --
safe as a cutscene prop), lid is the `Opening` UnionOperation, 5.7 x 5.2 x 5.2
vs the old placeholder's 4.6 x 2.8 x 3.4.

**The old hinge maths was wrong in two ways, and only the new chest exposed it:**

1. It hinged about the lid's back edge at its CENTRE height
   (`lid.CFrame * CFrame.new(0, 0, size.Z*0.5)`). On the 0.75-tall placeholder
   lid the missing -Y term was 0.37 studs and invisible. On this 3.0-tall lid it
   is 1.5 studs, and **the lid detached and flew off the chest entirely.**
   Correct hinge is the back-BOTTOM edge: `CFrame.new(0, -size.Y/2, -size.Z/2)`.
2. +Z edge with a POSITIVE angle stands the lid straight up in FRONT of the
   chest, covering the interior the reveal exists to show. -Z with a NEGATIVE
   angle drops it away from the lens.

Final: `off = CFrame.new(0,-size.Y/2,-size.Z/2)`,
`(lid.CFrame*off) * CFrame.Angles(math.rad(-100),0,0) * off:Inverse()`.
-100 picked by eye across 75/95/115 (75 barely opens, 115 overhangs the back).

**THE TECHNIQUE WORTH REUSING:** none of this needed a playtest. Clone the model
into Workspace several times in EDIT MODE, apply the candidate transforms at
different angles side by side, point `workspace.CurrentCamera` at them and
screenshot. A hinge/pivot problem is visible instantly and you can compare
angles in one frame. Far faster and more reliable than trying to catch a 0.5s
window mid-cutscene, especially while Studio is dropping playtests.

Lid lookup is now `{ "Lid", "Opening", "Top" }` so either chest works. Verified
live: full reveal ran with no errors, prize (Infinity Blade) spun up correctly.

## WHERE THE CONSOLE TOGGLE ACTUALLY IS (checked in the live dashboard 2026-09-07)

It is NOT in Studio (it left Game Settings years ago), and it is NOT on either
page people expect:
- experience **Configure > Settings** has Name/Description/Genre/Audience/Beta
  mode/APIs/Owner. No devices.
- place **Configure > Places > (place) > Access** has ONLY Maximum Visitor Count
  and Social Slots. No devices.

The reason nothing is there: the experience is **gated behind the maturity
questionnaire**. The Settings page carries a banner -- "Your experience is
limited to 16+ users and trusted friends" with a **Reach more players** button,
and a **Questionnaire** item in the Configure sidebar. Until that is completed
Roblox restricts the audience and does not offer the device options.

So the order is: complete the questionnaire -> the age rating resolves -> device
availability (incl. Console) becomes settable. **Eriol must answer it himself**
-- it is a compliance attestation about the game's own content and not something
to answer on someone's behalf.

Confirmed live at the same time: MaxPlayers now **6** (the 44-of-50 kick blocker
is dead), Genre **Simulation / Incremental Simulator** (the legacy
games.roblox.com API still reports "All" -- ignore it), Audience **Public**,
description still **empty**.

## RENAMED "Roll a Slime Army!" -- and the handle catastrophe (2026-09-09)

An external agent (ChatGPT, driving the same MCP) was asked to fix floating
swords and reported: *"Fixed sword floating by resetting all 36 sword Handles to
local origin."* That sentence is the bug. It moved every Handle to (0,0,0) and
left the blade meshes at their authored world position (~78, 21, -242), so
**33 of 36 swords had their Handle 185-280 studs from their own blade.**

**WHY THAT IS FATAL AND SILENT.** Tool parts are joined by `WeldConstraint`,
which captures its offset *when it becomes active at runtime*, not in edit mode.
So in the editor everything still looks placed; the damage only appears on
equip, when the blade welds itself 250 studs from the hand. Nothing warns.

**THE HANDLE LAW.** A Tool's Handle is not a pivot and not a marker -- it is the
part the hand closes around. `Handle.CFrame` must sit *inside the hilt of its own
geometry*. The engine builds one Motor6D `RightGrip` with
`C0 = RightGripAttachment.CFrame`, `C1 = Tool.Grip`; with Grip's position at
zero the Handle's origin lands exactly in the palm. So you place the Handle at
the grip point and let Grip carry the POSE, never the position correction.
Diagnostic, one line: max distance from Handle to any other BasePart. Healthy is
2-4 studs (blade length). Anything above ~8 is detached.

**EXACT RECOVERY, no eyeballing.** `ReplicatedStorage.Swords` still holds the 33
pristine PTL tools, and `Assets.Weapons.EnemyModels` holds Katana / Machete /
Longsword. For each broken tool: find a BasePart whose NAME is unique in both
copies and whose Size matches, then
`Handle.CFrame = liveRef.CFrame * pristineRef.CFrame:ToObjectSpace(pristine.Handle.CFrame)`.
That transfers the handle's placement through any rigid transform without
needing to know the original world position. 20/20 restored to 1.97-3.71 studs.

**VERIFIED IN A LIVE SESSION, both distance and pose.** Equip each tool on the
character, then measure (a) Handle -> RightHand and (b) the blade tip direction
expressed in the hand's frame. All 36 now read hand->handle 0.08-0.44 studs and
tip direction **(0, 0, -1)** in hand space, deviation under 0.06 -- except
Katana/Longsword/Machete which carry their authored tilt (up to 0.16 Y) and are
still deliberately left alone. One shared basis across the whole ladder is the
actual definition of "the handles are right".

## THE MAXPLAYERS WARNING IS GONE. DO NOT RE-ADD IT.

Eriol has now said three times that server size is 6. `Players.MaxPlayers` reads
60 in the local file and warned on every production boot, so the warning was
wrong every time it fired -- and a boot warning that is always wrong teaches you
to ignore the console. Removed from `PlotService.init`. The real protection is
unchanged and lives in `assign`: a joiner with no free plot is TELEPORTED back
into matchmaking, never kicked. `Players.MaxPlayers` is read-only at runtime and
cannot be set from Luau; it is a dashboard setting only.

## AUDITING ANOTHER AGENT'S ANALYTICS: check DIRECTION and CLASS

GPT built `Shared.AnalyticsFunnel` + `ServerScriptService.AnalyticsBootstrap`
with six remote hooks. **Four could never fire**, and the failure was silent
because a funnel that records nothing looks exactly like a funnel nobody reached:

    FinishLoading   no code anywhere fires OR listens to it
    EquipTool       same -- the remote exists, the traffic does not
    SwordPurchased  is SERVER->CLIENT. Hooking OnServerEvent on it was dead AND
                    an inlet: only an exploiter could ever trigger it, to push
                    invented steps into the funnel
    ClaimDaily      is a RemoteFunction, so an IsA("RemoteEvent") test skipped it

**LAW: before hooking `OnServerEvent`, prove the remote is (a) a RemoteEvent and
(b) actually fired by a client.** Grep for `FireServer` on that exact name. And
make the mismatch WARN rather than return quietly.

Also: GPT claimed an 11-step tutorial funnel. It did not exist -- `AnalyticsFunnel`
was referenced by nothing but `AnalyticsBootstrap`. Built properly now, driven
off the SERVER's own `TutorialStep` attribute rather than a client report:
TutorialService writes that attribute from six different places and every one
lands in the funnel for free, and it cannot be forged. Step 12 = "Tutorial
complete", because without a terminal step you cannot tell a finisher from
someone who quit on the last instruction. **Monotonic** -- TutorialService
legitimately rewrites the step backwards, and counting step 6 twice reports a
conversion rate above 100%.

## PERFORMANCE MODE NOW OWNS THE LIGHTING

The toggle reached `Shared.Effects`, `IdleController` and admin weather, and
touched neither of the two things that actually cost frames on a phone. New
`Controllers.PerformanceController` (registered in `Client`'s boot list) owns
GlobalShadows, the authored Lighting PostEffects, and the 48 decorative Beams.

- Captures AUTHORED values once at boot. DepthOfField ships *disabled*, so a
  naive restore-to-`true` would switch it on for anyone who ever used the toggle.
  Verified: perf off restores Bloom/SunRays/ColorCorrection true, DoF false.
- **Only the effects present at boot.** RareRoll, AdminEventController and the VR
  fade each create their OWN named PostEffect; a blanket sweep would switch one
  off mid-cutscene and never switch it back, because that system knows when it
  is done and this one does not. Same reason boot-time beams only -- the
  tutorial's guide beam is built at runtime.

## THE REVIVED-SLIME CENTRE PILE: measured, and my hypothesis was WRONG

I had claimed `renderedWidth()` was returning a huge value for a downed slime,
collapsing `usable` to its floor of 1 so every anchor landed on `boundary.center`.
Measured it by cloning WanderService and exposing the local: anchors are
**radii 12-65 studs, closest pair 11.2** at every body width. `homeForSlot` was
never the problem. Live test: pile 12 slimes on the centre, call SendHome ->
12/12 true, closest pair 11.47. Full wipe-then-stop on 36 slimes -> 36 distinct
spots, **0 overlapping pairs**.

So the fix had already landed; Eriol was looking at the LIVE PUBLISHED build,
which predates it. **When a bug report comes with a screenshot from the Player,
check whether the fix is published before re-diagnosing it.**

One real hole found and closed anyway: `restoreColony` (the paid Raid Revive
path) is the only other place that clears `Downed`, and clearing `Downed` is what
phases a slime back onto every screen. It had no SendHome. Today it is
unreachable because a revive always follows `stopRaid`, but the pairing
"clear Downed" + "send home" must hold everywhere or the heap comes back.

## FULL AUDIT, 2026-09-09 (post-rename)

### Launch blocker #2 is RESOLVED -- correcting this file's own stale entry
Every developer product WAS recreated in the new universe. Verified with
`MarketplaceService:GetDeveloperProductsAsync()`, which returns only the CURRENT
universe's products: **43 products live in 10765268781**, and all 17 ids in
`MonetizationConfig` plus all 26 sword product ids are in that set. Zero
orphans. The 3 game passes (VIP / 2x Cash / 2x Luck) are cross-game anyway.
**That is the definitive test** -- `GetProductInfo` resolving an id proves
nothing, because it resolves any product in any universe.

Still open: **description is EMPTY and IconImageAssetId is 0.** Those two are
now the whole of the shopfront blocker.

5 badges resolve (Welcome / First Wave / Waves 50 / Waves 100 / Tutorial).
Badge universe ownership cannot be read from Luau -- check the dashboard.

### THE INVISIBLE STARTER PACK (found and fixed)
`GUI.Right` is authored `Visible = false`; its ONLY child is
`StarterPackQuickPurchase`. QuickPurchaseController bound the card, built its
reward carousel and set `starterCard.Visible = true` -- inside a hidden parent.
**A child cannot out-vote its parent**, so a live 80 R$ monetization surface was
invisible in every session that has ever run. Both now driven off the same
`sellable` flag. **When a wired UI "never shows up", walk the whole ancestor
chain's Visible before touching the controller.**

### ECONOMY: all four diagnostics pass
- **Ladder**: income = 1.6 x rarity^0.48. Rarity steps x6/tier, income steps a
  measured **x2.37/tier**, flat across tiers 1-5 (x1.92 into 6). Sub-linear on
  purpose -- if income tracked rarity, one lucky pull would end the game.
  50 base species, income 2.6 -> 288; 305 with mutations, up to 2628.
- **Prestige**: BASE_COST 100k, COST_SCALE **4.5**, reward 1.25^n ->
  cost/reward = **3.60x**. Above the 2-3x ideal band but below the 4.5x wall,
  and deliberately tuned there (the file documents the 6 -> 4.5 move).
- **Sink scaling**: the finite tree is only $2.14M over 61 nodes, but `Endless`
  continues forever -- costScale **1.55-1.75/level** against value growth
  1.05-1.12 (multiply mode) or an asymptotic `limit` (approach mode). Cost
  outruns value ~1.5x per level permanently, so **cash can never outrun the
  sinks** -- the exact failure [[split-slimes-handoff]] recorded is designed out.
- **Seesaw**: finite chains cost x3.40/level vs value x1.32. Intentional.

### EXPLOIT SURFACE: clean, and a scanning lesson
34 server remote handlers. A grep for `type(`/`os.clock` near the
`OnServerEvent:Connect` line flagged 16 as unvalidated -- **all false
positives**. This codebase validates inside the named handler function, not at
the connect site. Spot-checked the three that would actually pay:
- `OfflineService.settle` clears `pending[player]` **before** paying, so
  spamming the remote returns 0. Idempotent.
- `UpgradeService.buy` has a 25ms cooldown, string type+length checks, tree
  membership, and a SERVER-owned rebirth gate on the synthesised endless tail.
- `RebirthService` has an `inFlight` guard.
**Scan for the guard in the function, never at the connect line.**

### PERF: 759 descendants removed from every client's join payload
`ReplicatedStorage.Swords` (the PTL source backup, 297 parts / 263 MeshParts)
was a full duplicate of the live shelf, replicated to every client, referenced by
zero runtime code. Moved to `ServerStorage.Backups.PTLSwordsSource` -- still
there for handle recovery, no longer shipped. ReplicatedStorage 3340 -> 2586.

Remaining bloat, flagged not touched (ships in the .rbxl, does not replicate):
`ServerStorage.Backups` = **21,523 instances** (Design 13,429 + LegacyArchive
6,660). No RBX_ANIMSAVES anywhere.

### STILL OPEN
- Description + thumbnail (the only real launch blockers left).
- **7 daily reward tiles have blank Icon AND Button images** and RewardsController
  never writes `.Image` -- it only locates the tiles. Needs asset ids.
  (The 13 upgrade icons ARE all filled now.)
- Flyer laser/hover never watched in a live wave-5 fight.
- The 102 CustomKit modules in the Modules place are unaudited.

## REWARDS PASS, 2026-09-10 (Eriol's report: "playtime is broken")

### THE READY-BUT-PAYS-NOTHING BUG: os.clock() again
`PlaytimeRewardService` measured the session with **`joinedAt[player] = os.clock()`**
and `elapsed = os.clock() - joinedAt`. `os.clock()` is the process's **CPU time**,
not elapsed real time -- it advances slower than the wall under load. But
`publish` hands the client `PlaytimeStart = os.time() - elapsed` and the panel
counts down against the REAL clock from there. So the two drift apart across a
session: the card reaches **READY**, the player clicks, the server says
"not ready" and pays nothing. Both sides are now `os.time()`, so the countdown
and the payout agree by construction.

**This is [[roblox-timing-and-input-laws]]'s os.clock law biting a second time in
this game.** The rule is not "don't put os.clock in an attribute" -- it is
**never measure a duration with os.clock if anything else measures the same
duration with os.time.** One of them is CPU time and they diverge.

### "???" ON EVERY PLAYTIME CARD
`RewardsController` had its **own private copy** of KINDS + the timing formula,
computed the label, and then threw it away: `slot.name.Text = "???"` hardcoded in
two places. Deliberate (a comment says the reward "stays hidden until the claim
notification reveals it") but wrong in practice -- twenty identical mystery boxes
give you nothing to wait FOR, and the Daily tab one click away names every one of
its rewards.

Fixed by lifting the ladder into **`ReplicatedStorage.Shared.PlaytimeRewards`**
(pure maths, no state) and requiring it from BOTH sides, which also kills the
duplicate-formula drift risk. Cash rungs are priced in the player's own income
(`max(rate * 90 * tier, 1500 * tier)`), and the client can compute that exactly
because EconomyService publishes the rate on the **`Income`** attribute -- same
formula the server grants with, so the card cannot promise a number the payout
disagrees with. Live: `$68.5k / 2x Luck 6m / $143.8k / 2x Cash 7m / Free Slime`.

Trap avoided: `rungLabel` sits above the `local player` declaration (line 105), so
the rate is PASSED IN rather than read from an upvalue that is not in scope yet.
The [[lua-scope-and-rename-law]] trap, caught by checking declaration order.

### THE BLACK SLAB ON LOCKED DAILY TILES
`Locked` is a full-tile TextLabel with `BackgroundTransparency = 0.50` over
near-black + UICorner + UIStroke -- a dim veil that reads as a black box sitting
inside days 2-7. Neutralised (bg/text/stroke fully transparent) while keeping the
instance so the controller's `locked.Visible` toggle still works. The countdown
under the grid already says when the next day opens and only one day is ever
claimable, so nothing is lost.

### "Come back in 1200 minutes."
The daily cooldown is 20 hours and the refusal printed raw minutes, so it always
read as a four-digit number nobody parses as "tomorrow". Now
**"Next reward in 19h 50m."**

### VERIFIED WORKING END TO END
- Daily: claim paid **+34,243 exactly** as the tile advertised; re-claim refused;
  `readyAt` advanced 20h; slot marked claimed; timer counts down live.
- Daily tiles paint correctly from `DailyJson` (DAY n / reward label / CLAIMED).
- Group reward: `BoostService.GroupId = 275563434`, `Boost_group = 1.5` live,
  `GroupRewardClaimed` persists.
- Playtime: rungs due at 5/10/17/24/32/41/50/60 min, endless, kinds rotate.
- A non-ready playtime tile now has `button.Active = false`, so it cannot even be
  clicked early.

Still cosmetic-only: the 7 daily tiles' `Button`/`Icon` images are blank, but the
tiles carry their own gold gradient so they render fine -- it is a missing icon,
not a hole.

## REWARD REVEAL + ICONS (Eriol's spec, 2026-09-10)

### The playtime card is a wrapped box until you open it
Name reads **"Reward"** and the button wears the authored gift-box art. On a
successful claim the row swaps to the reward's own picture and names it. Sealed
state is per-session, like the claims themselves.

**`ReplicatedStorage.Shared.RewardIcons`** holds the map, and every id is
already in this place -- lifted off the authored panels so reward art matches
art the player already reads elsewhere instead of inventing a sixth visual
language:
- **cash, 5 steps** -- the HUD coin, then the four Robux cash-pack icons from
  `Frames.Shop` page 6 ($250k/$500k/$1m/$10m). Thresholds 50k / 250k / 1M / 10M,
  so the picture itself tells you roughly how big the payout was.
- **luck, 4 clovers** -- the x2/x4/x6/x8 icons from the Admin Abuse luck events,
  stepped by DURATION (8/14/22 min) because every playtime luck rung is x2 and
  only the window length climbs.
- **2x Cash** -- the pass icon from Shop page 5.
- **rolls** -- `rbxassetid://127230950167667`, the dice Eriol supplied.
- **slime** -- NOT a fixed icon: the variant's own `indexImage`.

### THE SLIME RUNG IS ASYNC -- and that is why it needs a listener
A slime rung does not hand over a slime. It grants a FreeRoll and fires
`PodiumService.TryAutoRoll`, whose body sits inside a `task.spawn` -- `onClick`
returns `true` immediately at line 611 and the reel resolves later. So the claim
returns long before the slime exists, and `onClick` never returns the variant.

`RollResult` looks like the obvious channel and is a **dead remote** -- created in
`Server` and fired by nothing.

The real channel is `Remotes.SlimeFx` `{kind="launch", slime=<Model>, plot=...}`,
and the model carries its id on the **`Variant`** attribute. So the card claims
with a generic slime and `awaitSlime(rung)` swaps in the real one when the launch
lands -- self-disconnecting, 15s timeout, so it cannot mislabel a later roll.

### DAILY: never expires, and it was always infinite
Eriol's rule: **rewards must not expire.** `resolve()` used to wipe the streak to
0 past `ResetAfterHours` (48). Removed -- progress only moves forward. The 20h
cooldown still paces it, so the ladder cannot be rushed, it just cannot be lost.
The constant is kept with a comment so the decision is visible rather than merely
absent. Verified: streak 12, away **90 days** -> comes back at **nextDay 13**.

The ladder was ALREADY endless and already rolled the window -- `WeekStart(nextDay)`
means the panel draws the week you are in. Verified: after D7 it shows **DAY 8-14**,
at day 30 it shows **DAY 29-35**, cash riding CashPerCycle 1.25
($34,243 -> $42,804 -> $83,601).

Daily tiles are now AUTHORED in edit mode (day text, reward text, icon) so the
panel reads correctly in Studio, and `paintDaily` re-picks the icon at runtime so
a cycle-20 cash day shows the big pack rather than the starter coin.

## NUMBERS AND NAMES (Eriol, 2026-09-10)

### Rewards must be ROUND numbers
Anything priced in seconds-of-income came out looking like a meter reading --
$34,243 / $42,804 / $83,601. Three different shapes, none of which reads as a
reward. **`ReplicatedStorage.Shared.NiceNumber.Round`** rounds to two significant
figures, and it is applied at the SOURCE (daily publish + claim, playtime grant,
and the client's `cashAmountFor`) not just in the label -- a tile saying $34k
while the wallet gains 34,243 is a small lie. Verified: promised $34,000, paid
$34,000.

Two sig figs rather than a fixed step, because this economy spans five orders of
magnitude and a fixed step is either far too coarse early or far too fine late.

### THE TRAILING ".0" -- and there were TWO formatters
`"$100.0k"` is not more precise than `"$100k"`. Both `UpgradeConfig.Format` and
`CashController.format` did `%.1f` unconditionally; a real fraction still keeps
it (15.6M stays 15.6M). **Fix BOTH or they disagree** -- I fixed UpgradeConfig,
then found the rebirth progress bar still reading "$100.0k" because that one goes
through CashController. Swept afterwards: zero `"%.1f%s"` formatters left.

### DAY 7'S SLIME IS DECIDED UP FRONT
First attempt showed "Rare Slime" -- a category, not a reward. You cannot picture
it and you cannot want it. Eriol was blunt about it and right.

Now `slimeForDay(player, profile, day)` rolls the slime the first time the day is
**displayed**, stores it per-day in the profile, and the claim grants *that* id
rather than rolling fresh. So the tile shows the slime's real name and its own
`indexImage`, and hands over exactly what it advertised. Verified: promised
Mushy, stable across republishes, delivered Mushy.

**The stored-per-day part is load-bearing.** Rolling at display time without
storing would re-roll on every publish (which runs on a 60s loop), so the reward
would change shape while the player looked at it -- worse than a vague one.

### A reveal you never get to see is not a reveal
Claiming day 7 sets streak 7 / nextDay 8, and `WeekStart(8)` rolled the panel
straight to week two -- so the slime you just won flashed past. `publish` now
draws the week of `info.streak` while the cooldown is still running, and only
moves to the new week once the next reward unlocks (which is also when there is
something new to look at).

### THE RIGHT-HAND RAIL IS RETIRED, deliberately
I found `GUI.Right`'s Starter Pack card bound, carouselled and rendering nothing,
and "fixed" it visible. Eriol does not want the surface. It is now
`right.Visible = false` **with a comment saying so**, because an authored `false`
with no explanation is exactly what made me turn it on in the first place.

### Rebirth panel icons
The three "you will receive" tiles shipped with placeholders. Cash and Luck now
use the game's own HUD coin and boost clover. The third is not a stat -- it reads
"Unlock Tier N" -- so its picture is **a slime of that tier**, rebuilt each
rebirth, so you can see the rarity you are about to be able to roll.

Trap hit here: my "add the require if missing" guard tested
`not source:find("SlimeVariants")`, which was already true because the code I had
just inserted mentions it. The require was never added, it **compiled fine**, and
`SlimeVariants.List` would have been a nil index at runtime. Same family as
[[lua-scope-and-rename-law]]: check for the DECLARATION, never for the name.

## ECONOMY RESTRUCTURE, 2026-09-10 (shipped)

Report artifact: https://claude.ai/code/artifact/746cf85a-a057-4353-83de-ed5a857c47e2

### THE FINDING: the raid paid 1.5-7% of standing still
`waveClearReward` was `50 + 25 * wave` and a kill was `MaxHealth / 3` -- **flat
curves in a game whose income compounds** (colony x rarity x level x endless
income chain x rebirth mult). Simulated against the live modules:

    wave 10   raid $716     idle over the same ~60s $33,864   2.1%
    wave 20   raid $1,759   idle $114,143                     1.5%
    wave 50   raid $9,898   idle $620,089                     1.6%

Worse than pointless: knockouts are temporary and there is no cash penalty, but
downed slimes stop earning while down, so an active raid was a small net LOSS
against leaving the game open. **The core fusion mechanic was the one system in
the codebase still quoting a flat number** while codes, daily and playtime all
already paid in `cashSeconds`.

**FIXED**: `incomeWorth(player, seconds)` + `killBounty(player, raider)` in
RaidService. `KILL_SECONDS = 3`, `WAVE_CLEAR_SECONDS = 55`, old flat values kept
as a FLOOR (a new colony earns ~nothing/s, so a pure multiple pays a rookie zero).
Payouts rounded through `NiceNumber`.

**WEIGHT THE CLEAR, NOT THE KILL -- this is the reusable lesson.** Raider count
climbs with the wave (4 -> capped 14), so a flat seconds-per-KILL rate drifts
upward with the roster: 7s/kill modelled 1.3x idle at wave 1 and **2.8x by wave
100**. Moving the value onto the per-wave clear holds it at **1.88x (w1) ->
1.28x (w100)** against realistic durations (~20s + 4s/raider). It also puts the
reward on FINISHING rather than grinding bodies. Verified live: $51,962 in 8.5s
of raiding vs $20,063 idling.

Ordering bug caught in my own edit: the second kill site pays `rewardReceiver`
(the plot OWNER, since a neighbour may land the kill) but I priced it off the
hitter. **Price a reward off whoever is being PAID.**

### Rebirth 4.5 -> 3.5
Ratio 3.60 -> **2.80**, inside the 2-3 band every shipped ladder converges on.
Was: R6 at 4.6h, R7 17h, R8 **60h** -- the ladder was over at R6 for anyone but a
daily player, and R6 is where tier unlocks stop mattering. Now R8 at 11.7h. That
is a real compression; the config comment already says raise this first if the
tail feels thin, so it wants live data not another model.

### Endless upgrade tail
The four MULTIPLY-mode stats were costing 1.55-1.72 per level for 1.05-1.12 value
(ratios 1.41-1.64) against a published norm near 1.1 (Idle Idol shipped cost and
reward both at 1.1). Now income 1.32 / luck 1.34 / podium 1.33 / bounty 1.35 ->
**ratios 1.19-1.29**. The six APPROACH-mode stats are left high on purpose: they
asymptote to a hard `limit`, so they are deliberate cash sinks, not a ladder.

### The rarity ladder is correct -- do not touch
`1.6 * rarity^0.48`: rarity x6/tier, income **x2.37/tier**, flat tiers 1-5. The
exponent is load-bearing -- if income tracked rarity one-for-one a single lucky
pull would end progression.

### A claim I had to withdraw
My first draft said raid levelling was "completely invisible -- no number, no bar,
no toast" and listed surfacing it as fix #2. **Wrong**: `playLevelUpFx` already
bursts on every combat level-up and the tip rotation already carries "Fight raids
to level up your slimes". Adding a toast would have been noise during a raid.
Check whether feedback already exists before scheduling work to add it.

## THE SLIME PILE: ACTUAL ROOT CAUSE, 2026-09-10

Third attempt, and this one is the mechanism rather than a symptom.

```lua
local nextSlotByFolder = setmetatable({}, { __mode = "k" })   -- WanderService:277
```

**Weak-keyed**, sitting three lines under a comment that explains that exact
failure for its sibling table:

> STRONG, swept below: weak-keyed Instance caches empty themselves on GC (the
> wrapper is collectable), which re-rolled every think timer

`brains` got fixed. `nextSlotByFolder` did not. When the GC collects the folder
wrapper -- which happens while the folder is still perfectly alive in the tree --
the counter resets to 0 and the next slimes are handed slots 1, 2, 3... **that
living slimes already hold**.

`homeForSlot(index)` is DETERMINISTIC. A duplicated slot is not "two slimes near
each other", it is two slimes on the *identical coordinate*. Enough of them and
the colony collapses into one stack mid-plot.

**Why it never reproduced**: a short test never GCs. My earlier runs measured
36 slimes, 0 overlapping pairs, and passed -- because nothing had been alive long
enough to be collected. Eriol's session had.

Fixed: strong table + `nextSlot(folder)` that, when the counter is missing for a
folder, rebuilds it from the highest slot any living slime holds -- so a duplicate
cannot be issued even once, on a fresh server or after any future refactor.

**THE LAW: if a deterministic function maps an index to a position, the index
allocator is safety-critical. It may never live in a weak table.**

## LUCK COULD NOT REACH PAST THE TIER GATE (2026-09-10)

`MaxSlimeTier = 1 + rebirths`, and `SlimeVariants.Roll` zeroes every tier above
the gate no matter how large the multiplier is. Measured, 20,000 rolls, rebirth-1
account (gate 2) with a x64 event live: **t5 and t6 at 0.00%**. No rare pull means
no rare-roll cutscene, so both the paid product and the admin event looked
completely dead while the luck maths was working perfectly.

Eriol's call, and correct: *"so its hard to get rare slimes when server luck has
been paid for??? dont fuck with the players"*. A 499-Robux product that cannot
produce an Epic is a broken product. My first patch only fixed the admin path and
defended the paid clamp -- wrong.

Now: **paid ServerLuck lifts the gate +2** (the figure this game already uses for
the paid Random Slime and daily slot 7, so it is consistent not invented);
**admin luck events lift it to the top tier** (a show should make Mythics).
`AdminLuckEvent` is the discriminator -- set by AdminEventService, never touched
by monetisation. Verified: paid now t3 17% / t4 11%, admin t5 6.5% / t6 3%.

## RAID SPEED TOGGLE (2026-09-10)

Top-bar button cloned from Stop, visibility mirrored to Stop, 1x/2x.

**Scaling `dt` alone is not enough**: every cooldown compares against `os.clock()`,
so raiders would slide at 2x while swinging at 1x. The fight now runs on a
VIRTUAL clock (`raidClock`) advanced by the scaled dt, and the three `reactAt`
sites read `preciseNow` instead of `os.clock()`. `raidWait(plot, seconds)` divides
the spawn gap and the wave breather too, so "2x" means the whole fight.

Client sends **no value** -- it asks the server to toggle and the server picks from
the legal set. A client-named multiplier would let someone fast-forward a wave
into an instant payout. Speed resets to nil at raid end so it never leaks forward.
