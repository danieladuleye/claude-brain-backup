---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (pyl-npc-animation-law)
---

# NPC Animation Law

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

From an exhaustive teardown of **Protect Your Loot** (`place:103237268662120`) on 2026-07-31, done because Steal's henchmen jittered and never played attack, hurt or death animations.

**THE LAW: the server writes INTENT to attributes; the client performs it.** PYL's own comment says why: *"server-side playback on anchored rigs replicates unreliably, which is exactly why heroes (client-driven) animated while placed units stood frozen."* Never move NPC animation playback to the server to "fix" it.

The shape: `UnitAnimator` (server, ~50 lines) only writes `AnimState` / `AnimSpeed` for stances and `AnimEvent = "Kind@"..os.clock()` for one-shots. Every client's `UnitAnimController` watches `GetAttributeChangedSignal` on those and plays via **`Animator:LoadAnimation`** (never `Humanoid:`), lazily, cached in `rigs[unit].tracks[name]`. Attack fade `0.05` with pitch `0.95 + rnd*0.2`. Death splits: **client plays the fall, server owns the fade and the removal**, so a corpse can't vanish out from under its own animation.

PYL trick worth stealing: **priority is looked up by ROLE, not by asset name.** When a swordsman remaps `Punch1 -> SwordSlash`, the priority is still read under `Punch1`. Steal's `AnimConfig.Priority` is keyed by asset name only, so a remapped attack silently falls through to the `or Action` default.

**The three defects this found in Steal — all confirmed, all fixed:**

1. **`UnitAnimController.init()` waited on `workspace.Plots`. The plots are at `workspace.Map.Base.Plots`.** It blocked 10s on a child that cannot exist, returned, and `bind()` was never called for a single rig — so no `AnimEvent` listener was ever connected and Attack/Shoot/Slam/Charge/Cast/Hurt/KO were dead on every client. The server-driven idle/run still worked, which is exactly why units *looked* alive while never doing anything. **One wrong path, whole feature dead, no error message.**

2. **THE JITTER: `PlacementService` tested only `Motor6D` and `Weld` when deciding what was already jointed — omitting `WeldConstraint`,** which is what every template uses for accessories. So every hat and all 29 of the Sniper's gun parts were judged unattached and got a *second* rigid weld to the **anchored** HumanoidRootPart. That gives the Head two rigid paths home (animated Neck→Torso→RootJoint→HRP, and fixed Head→Hat→weld→HRP): an over-constrained loop in one anchored assembly, which the solver breaks arbitrarily each rebuild, pinning and unpinning the animated bones. Fix is a **transitive reachability walk** from the root across all three joint classes — mark what can already *reach* root, not what each joint names.

3. **`UnitAnimator.hurt` and `UnitAnimator.knockOut` were fully written and called by NOTHING.** Zero call sites in the entire place. Units died via a bare `unit:Destroy()` on the same frame health hit zero. Wired into `RaidService.DamageUnit` and `hitUnit`; pass the attacker's position so the client can pick HurtLeft/Right/Middle.

Related: `steal-game`, [[Optimization Laws]].

