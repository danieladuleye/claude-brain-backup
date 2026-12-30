--!strict
-- MatchmakingQueueMemory.luau
-- Ephemeral cross-server matchmaking queue using MemoryStoreService SortedMap
-- + TeleportService:TeleportAsync party transfer skeleton.

local MemoryStoreService = game:GetService("MemoryStoreService")
local TeleportService = game:GetService("TeleportService")

local MatchmakingQueueMemory = {}

local queueMap = MemoryStoreService:GetSortedMap("MatchmakingQueue_v1")
local ENTRY_TTL_SEC = 120

export type QueueTicket = {
	leaderUserId: number,
	memberUserIds: { number },
	queuedAt: number,
}

function MatchmakingQueueMemory.enqueueParty(partyKey: string, ticket: QueueTicket): boolean
	local ok, err = pcall(function()
		queueMap:SetAsync(partyKey, ticket, ENTRY_TTL_SEC, ticket.queuedAt)
	end)
	if not ok then
		warn("[Matchmaking] Enqueue failed:", err)
		return false
	end
	return true
end

function MatchmakingQueueMemory.dequeueParty(partyKey: string)
	pcall(function()
		queueMap:RemoveAsync(partyKey)
	end)
end

function MatchmakingQueueMemory.popBatch(maxParties: number): { { key: string, value: QueueTicket } }
	local ok, items = pcall(function()
		return queueMap:GetRangeAsync(Enum.SortDirection.Ascending, maxParties)
	end)
	if not ok or type(items) ~= "table" then
		return {}
	end
	for _, entry in ipairs(items) do
		MatchmakingQueueMemory.dequeueParty(entry.key)
	end
	return items
end

function MatchmakingQueueMemory.teleportParty(placeId: number, players: { Player }, reserveServer: boolean?): boolean
	local options = Instance.new("TeleportOptions")
	options.ShouldReserveServer = if reserveServer ~= nil then reserveServer else true
	local ok, err = pcall(function()
		TeleportService:TeleportAsync(placeId, players, options)
	end)
	if not ok then
		warn("[Matchmaking] TeleportAsync failed:", err)
		return false
	end
	return true
end

return MatchmakingQueueMemory
