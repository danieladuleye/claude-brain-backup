# Roblox Remote Security

## Threat model
An attacker can invoke replicated RemoteEvents/Functions with unexpected parameters. ProximityPrompts and ClickDetectors are **also client-triggered boundaries**, not trusted authorization.

## Validation sequence
1. Check player/session is valid and current action is allowed.
2. Check `typeof` and restrict string lengths, numeric finiteness, array lengths and IDs.
3. Lookup all prices, rarity and payouts **on server**.
4. Check world distance, ownership, item status and cooldown on the server.
5. Enforce per-player, per-action rate limits; never assume client debounce is security.
6. Atomically commit outcome to server-owned state; guard against duplicate processing.
7. Return a narrow result and log unexpected requests without spamming.

## Luau example (SERVER Script)
```luau
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local request = ReplicatedStorage.Remotes.BuyItem
local lastRequest: {[number]: number} = {}

request.OnServerEvent:Connect(function(player: Player, itemId: unknown)
    if typeof(itemId) ~= "string" or #itemId > 48 then return end
    local now = os.clock()
    if now - (lastRequest[player.UserId] or -math.huge) < 0.25 then return end
    lastRequest[player.UserId] = now
    -- Look up itemId in a server-controlled catalog.
    -- Validate ownership, balance and stock before updating state.
end)

game.Players.PlayerRemoving:Connect(function(player)
    lastRequest[player.UserId] = nil
end)
```
This is a **validation skeleton**, not a full purchase implementation. Server must verify a catalog and commit transaction safely.

## Special case
Roblox documents that some ProximityPrompt events lack server distance checking. Always validate action-specific state, timing and distance explicitly.

Source: https://create.roblox.com/docs/scripting/security/client-server-boundary
Last verified: 2026-10-08
