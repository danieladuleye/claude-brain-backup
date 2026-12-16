# Client Server Responsibilities

## Decision guide
**Server**: currency, ownership, drop outcomes, timers that affect rewards, purchase receipts, save state, authorization, matchmaking decisions. **Client**: UI layout, camera motion, interpolation, anticipation VFX, local input affordances.

## Example: buying a pack
1. Client sends the identity of the pack definition or world object, *not* a trusted price.
2. Server checks the player and plot, pack stock, currency and cooldown.
3. Server reads authoritative price from its own catalog and commits currency + inventory change atomically in its in-memory player state.
4. Server sends a result; client updates visual state and plays effects. Duplicate requests must not produce duplicate rewards.

## Pitfalls
- Accepting client-reported balance.
- Placing server-authoritative timers only in the UI.
- Allowing a ProximityPrompt to bypass checks merely because it looks disabled.
- Unbounded remote payloads.

Source: https://create.roblox.com/docs/scripting/security/client-server-boundary
Last verified: 2026-10-08
