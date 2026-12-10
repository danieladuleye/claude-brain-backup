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

## Reserved-server routing update (checked 2026-11-13)

Current Creator Hub guidance uses HttpService:GenerateGUID(false) on the server and TeleportOptions.ReservedServerId. The first TeleportAsync using the GUID creates its reserved destination; retries must retain the same GUID so party members are not split. The connected Studio version accepted this property in an Edit-mode assignment. Legacy reserve/access-code methods are now deprecated in the current documentation. No network transfer was tested in this check.

Keep membership until departure or a known failure/timeout, match TeleportInitFailed events against the current transfer destination, and do not silently fall back to a public server for a private party. Treat a successful pcall as request initiation rather than arrival proof.

Sources: https://create.roblox.com/docs/projects/teleport-private-servers and https://create.roblox.com/docs/reference/engine/classes/TeleportService#TeleportInitFailed .
