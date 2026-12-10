---
tags: [roblox, testing, qa, playtest, release]
aliases: [Roblox Test Strategy, Roblox Regression Strategy]
---

# Roblox Engineering Test Pyramid

Reviewed 2026-10-11. Roblox gameplay is stateful and distributed across server, clients, assets, and the Studio DataModel. Static source review is necessary, but it cannot prove network replication, input handling, purchase flows, or the experience seen by a player.

## Test at the cheapest useful level

| Layer | Catches | Good evidence |
|---|---|---|
| Source and type checks | Syntax, type mismatches, obvious dead code, formatting drift | Actual command and clean output with tool/version |
| Pure logic tests | Price math, state transitions, validation rules, reward selection, configuration invariants | Deterministic inputs/outputs, no live services |
| Service/integration tests | Module boundaries, event wiring, persistence adapters, remote contracts | Controlled fake services or test place and explicit scenario |
| Studio edit-mode inspection | Correct object, parent, class, properties, source placement, hierarchy | Read-back of the targeted DataModel objects |
| Studio playtest | Real lifecycle, input, replication, physics, UI, animation, audio | Started and ended session, client/server observations, output |
| Multiplayer / device checks | Race conditions, late join, server/client split, touch, gamepad, load | Named roles/devices, scenario steps, per-role results |
| Publish / live check | Permissions, moderation, live config, telemetry, live persistence | Explicitly requested publication plus current live evidence |

Do not claim a more expensive layer from a cheaper one. A type check is not a runtime test; a Studio playtest is not a live production verification.

## Design a testable Roblox feature

For a feature, define:
- **Owner:** which service owns authoritative state?
- **Input:** which client inputs or external events can arrive?
- **Transitions:** what states are legal and how does the feature move between them?
- **Outputs:** which UI, remotes, assets, and saved fields change?
- **Failure path:** what happens on invalid input, disconnect, timeout, unavailable asset, or save failure?
- **Evidence:** which observable action and state prove each important claim?

Keep game rules and calculations in focused modules where they can be tested independently of the full experience. Avoid fragile tests that assert incidental hierarchy details when the meaningful requirement is player-visible behavior.

## Reusable scenario set

Adapt these to the feature. Do not run every case for every small change.

### Lifecycle

- Fresh join, character spawn, death/respawn, leave/rejoin.
- Repeated open/close or equip/unequip to expose duplicate connections and stale state.
- Late join and server shutdown when the feature owns shared state or persistence.

### Networking and authority

- Valid request from the correct client.
- Missing, malformed, oversized, stale, duplicated, or rate-spammed request.
- Attempt to claim another player's target or award.
- Two clients issue competing actions at the same time.
- Join a fresh server and confirm server state does not depend on one client's local objects.

### Persistence and economy

- First-time data, valid existing data, malformed/old schema, failed load, failed save, retry, and reconnect.
- Duplicate receipt or retry request does not grant twice.
- Temporary test data cannot hit the real production store.
- Currency totals stay in range and important transactions are auditable.

### UI and input

- Keyboard/mouse, touch, gamepad focus, viewport resize, safe area, text scaling/localization, and low-end performance where relevant.
- Button press gives immediate feedback, disables duplicate actions if necessary, handles latency/error, and restores state.
- Menus do not steal focus or leave stale connections when hidden or respawned.

### Assets and visual work

- Asset permission/load in the target experience.
- Intended camera distance, movement, dark/light environment, and screen sizes.
- Correct dimensions, transparency/corners, pivot, scale, attachment, and LOD where relevant.
- Lifecycle cleanup for effects and temporary instances.

## TestService and frameworks

Roblox's TestService exists for controlled engine tests and exposes result collection and execution settings. Its API changes and is not the same as a complete test framework. Review the current [TestService API](https://create.roblox.com/docs/reference/engine/classes/TestService) before building around it. Popular community libraries such as TestEZ can supply test organization, but confirm the currently maintained version, license, and runner contract before adopting.

Do not introduce a test runner just to claim the project has tests. Start by identifying a repeated bug class and one scenario that would catch it, then select the smallest harness that runs reliably with the actual project workflow.

## OpenGameEval as an agent benchmark idea

Roblox's [OpenGameEval](https://github.com/Roblox/open-game-eval) is a public, MIT-licensed framework for reproducible agent tasks in a stateful Studio environment. It illustrates a useful evaluation design: isolate task fixtures, separate observation from editing, run executable checks, and inspect a simulated play session. Its hosted API requires a Studio Evaluations key; model-based runs also require the chosen provider key. It is not a required dependency for ordinary project QA.

Borrow its testing principle locally: make a small disposable place for repeated agent work, define expected DataModel/runtime outcomes, then record whether inspection preceded editing. Keep production places and credentials out of external benchmark submissions.

## Evidence record

For each completed test pass, record:
- Target place/project (avoid exposing private IDs in public docs).
- Build/source revision or Studio version where relevant.
- Test layer and exact scenario.
- Input and observed outcome.
- Output/errors/warnings and whether they were pre-existing.
- Devices, player counts, and roles actually exercised.
- What was not exercised.

## Related notes

[[Release Test Matrix]], [[Roblox Studio Agent Safety and MCP Workflow]], [[Production Data Persistence Checklist]], [[Roblox Remote Security]], [[Performance Investigation Workflow]]
