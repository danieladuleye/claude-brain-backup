# Release Test Matrix

| Scenario | Must confirm |
|---|---|
| Brand-new player | one clear action, no blank data, rewards granted once |
| Empty server / solo start | one player can start, progress and complete the core loop without waiting for another player |
| Returning player | state restored, stale timers resolved correctly |
| Two clients | only owner can edit assets, state consistent |
| Latency / rapid clicks | requests remain idempotent, UI recovers |
| Respawn mid-cutscene | camera, cursor, controls and GUI return |
| Purchase + disconnect | no loss or duplicate grant |
| Mobile | buttons, prompt reach, keyboard, safe areas |
| Console | gamepad focus, action hints, no mouse-only flow |
| Server shutdown | save & receipts reconcile |
| Long session | no growing connection/instance leak |
| Shared visual template change | inspect every clone/display/interaction consumer and verify all runtime contexts after replacement |

## Studio-verified example — shared pack visual, 2026-10-02

A shared booster-pack template change was checked on the conveyor, carried/placed interaction, billboard and prompt, and the pack-opening viewport. The original root-part/tool-handle contract was preserved. Use this as a coverage pattern when changing another shared template; the specific asset and place are not a universal Roblox requirement.

## Expanded verification guidance

Use [[Roblox Engineering Test Pyramid]] to select a proportionate test layer and record evidence. Static checks, edit-mode inspection, Studio playtests, multiplayer/device validation, and live publish checks prove different things. Do not report one as another.

For repeated agent workflows, create a disposable place with a known starting state and explicit expected DataModel/player-visible outcomes. Roblox's OpenGameEval demonstrates executable checks in stateful Studio sessions, but its hosted evaluation uses API credentials and is not required for normal game QA.

