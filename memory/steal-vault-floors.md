---
name: steal-vault-floors
description: "Steal's multi-floor vault — the flat Holders folder that kept every call site working, the unlock ladder, and the boot-list trap that silently disabled three controllers"
metadata: 
  node_type: memory
  type: project
  originSessionId: 09e71787-47a3-4d60-928d-8902da44721f
  modified: 2026-07-31T20:43:39.682Z
---

Built 2026-07-31 for **Steal** ([[steal-game]]). Each plot's `Vault` was a bare Part with 8 holders; it is now a **Model** cloned from `ServerStorage.Templates.VaultTemplate` with stacked floors.

**Geometry (measured, do not guess):** floor decks top out at Y **1.15 / 16.55 / 31.95** — pitch **15.4**. `Floor1` is the PrimaryPart and is dimensionally identical to the old Vault Part (68 × 0.95 × 60 at Y 0.675), so `PivotTo(oldVault.CFrame)` aligns exactly and the holders land on identical relative offsets. The **Slope** runs Z 33.1 → 75.7 rising Y 0.61 → 16.1 at −20°. The **Ladder** sits at Z 81, 7 steps, Y 18.1 → 30.4. Raiders spawn at Z −85 and walk toward +Z, so the **front edge to jump off is low-Z (Z 25.75)**.

**THE KEY DECISION: one flat `Holders` folder holding `Holder1..HolderN`, floor N owning 8N−7..8N.** Every lookup in the game is `plot.Vault.Holders:FindFirstChild("Holder"..i)` — VaultService, RaidService, TutorialService and StatsController all do exactly that — so keeping that one shape made the floors cost **zero call-site changes**. It also fixed the duplicate `HolderIndex` the three authored floors shipped with (every floor had 1..8, so a floor-3 upgrade plate would have banked into a floor-1 slot). Rewrite `HolderIndex` on the holder **and on its UpgradePart and CollectPad**.

**Unlock ladder:** `UpgradeConfig.Values.vaultHolders = { [0]=8, 10, 12 … 32 }`, a 12-tile hex chain. A floor appears **whole** (deck, ramp, legs, ladder) the moment its first holder is paid for, then fills two slots at a time. Past the 3 authored floors, `Floor3+` is cloned from ServerStorage and stacked at +15.4 — cloned from the **template**, never from a live floor, or it inherits a StorePrompt and an index.

**Traps hit, in order:**
- **Reparenting holders out of a floor before sealing it** — the seal loop walks `floor:GetDescendants()`, so the holders it no longer owns stay lit and float in mid-air. Hit this **twice** (initial swap, then again in the floor-cloning path). Seal a holder *as it moves*.
- `part.Transparency = locked and 1 or part.Transparency` **reads its own output** — once hidden, a part's "shown" value is the 1 it was just set to, so it can never be revealed again. Stash a `ShownTransparency` attribute before hiding.
- **`local VaultService = {}` was declared 24 lines BELOW** where I added `function VaultService.SyncFloors` — would throw on a cold require. A `require` returning ok is not proof: **edit-mode module caching serves the pre-edit copy.**
- Strip `VaultHolder`/`VaultUpgrade`/`VaultCollect` tags off the ServerStorage template or `VaultService.init` attaches prompts to it.

**`ClientMain.ORDER` is a hand-maintained list and a controller missing from it fails SILENTLY** — no warning, module just never runs. `AnnounceController`, `EventFxController` and `VoteController` all existed, were correct, and had never booted: that was every "global announcement shows nothing", "luck event does nothing on screen" and "voting is broken" report at once. Check `Controllers` children against `ORDER` whenever a client feature does nothing.
