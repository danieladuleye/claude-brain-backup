# Luau scripting notes (2026-12-30)

## Rules of thumb
- `--!strict` on new modules; type exported tables and function signatures; use `export type` for shared shapes.
- Input: use the Input Action System (InputContext > InputAction > InputBinding). One context per mode (PlayContext, MenuContext); Priority + Sink to block gameplay while menus are open. Give every action a keyboard, gamepad and touch binding. Replaces ContextActionService:BindAction for gameplay. Known bug reports: disabling sibling actions can break others; toggle Enabled on the context instead.
- Server Authority (server-run sim with client prediction) is the modern anti-cheat answer; don't hand-roll speed/teleport checks or rely on SetNetworkOwner tricks. Load the rbx-server-authority skill first.
- Audio: use AudioPlayer/AudioEmitter/AudioListener/Wire, not Sound/SoundGroup for new work.
- Wait for players to load with Player.Presence before starting rounds/tutorials.
- Remotes: validate every argument type and range on the server; rate-limit; never trust client-computed values.
- Data: key by UserId; use session locking (ProfileStore); handle BindToClose.
- Always check get_best_practices in the Roblox Studio MCP before coding: it lists current replacements.

## Links
- https://create.roblox.com/docs/input/input-action-system
- https://devforum.roblox.com/t/client-beta-input-action-system-is-now-available-to-publish-in-experiences/3890979
- https://create.roblox.com/docs/reference/engine/classes/InputContext
- https://create.roblox.com/docs/reference/engine/classes/InputAction
- https://luau.org/typecheck
