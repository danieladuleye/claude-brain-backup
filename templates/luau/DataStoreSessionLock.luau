--!strict
-- DataStoreSessionLock.luau
-- Production-safe DataStore persistence with UpdateAsync session locking,
-- failed-load protection, periodic autosave, and BindToClose flush.

local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")

local DataStoreSessionLock = {}

export type ProfilePayload = {
	SessionJobId: string?,
	SessionLockedAt: number?,
	Data: { [string]: any },
}

local STORE_NAME = "PlayerProfiles_v1"
local LOCK_TIMEOUT_SEC = 1800 -- 30m stale lock recovery if a server crashed without releasing
local AUTOSAVE_INTERVAL_SEC = 90

local store = DataStoreService:GetDataStore(STORE_NAME)
local activeProfiles: { [Player]: { [string]: any } } = {}

local function deepCopy(t: { [string]: any }): { [string]: any }
	local out: { [string]: any } = {}
	for k, v in pairs(t) do
		out[k] = if type(v) == "table" then deepCopy(v) else v
	end
	return out
end

local function withRetry(fn: () -> any, attempts: number?): (boolean, any)
	local tries = attempts or 3
	for i = 1, tries do
		local ok, res = pcall(fn)
		if ok then
			return true, res
		end
		if i < tries then
			task.wait(2 ^ i)
		end
	end
	return false, "Max retries exceeded"
end

function DataStoreSessionLock.load(player: Player, defaultData: { [string]: any }): { [string]: any }?
	local key = "Player_" .. player.UserId
	local jobId = if game.JobId ~= "" then game.JobId else "Studio_" .. tostring(os.clock())
	local now = os.time()
	local loadedData: { [string]: any }? = nil

	local ok, err = withRetry(function()
		return store:UpdateAsync(key, function(old: unknown): ProfilePayload?
			local record = if type(old) == "table" then (old :: ProfilePayload) else nil
			if record and record.SessionJobId and record.SessionJobId ~= jobId then
				local lockAge = now - (record.SessionLockedAt or 0)
				if lockAge < LOCK_TIMEOUT_SEC then
					-- Still owned by another live server; abort write so we don't overwrite newer progress
					return nil
				end
			end

			local data = if record and type(record.Data) == "table" then record.Data else deepCopy(defaultData)
			loadedData = data
			return {
				SessionJobId = jobId,
				SessionLockedAt = now,
				Data = data,
			}
		end)
	end, 3)

	if not ok or not loadedData then
		warn("[DataStore] Load failed or session locked for", player.UserId, err)
		player:SetAttribute("DataLoaded", false)
		return nil
	end

	player:SetAttribute("DataLoaded", true)
	activeProfiles[player] = loadedData
	return loadedData
end

function DataStoreSessionLock.save(player: Player, releaseLock: boolean): boolean
	if player:GetAttribute("DataLoaded") ~= true then
		return false
	end
	local data = activeProfiles[player]
	if not data then
		return false
	end

	local key = "Player_" .. player.UserId
	local jobId = if game.JobId ~= "" then game.JobId else "Studio_" .. tostring(os.clock())
	local snapshot = deepCopy(data)

	local ok, err = withRetry(function()
		return store:UpdateAsync(key, function(old: unknown): ProfilePayload?
			local record = if type(old) == "table" then (old :: ProfilePayload) else nil
			if record and record.SessionJobId and record.SessionJobId ~= jobId then
				-- Another server stole/owns the lock; never overwrite it
				return nil
			end
			return {
				SessionJobId = if releaseLock then nil else jobId,
				SessionLockedAt = if releaseLock then nil else os.time(),
				Data = snapshot,
			}
		end)
	end, 3)

	if not ok then
		warn("[DataStore] Save failed for", player.UserId, err)
		return false
	end
	return true
end

function DataStoreSessionLock.get(player: Player): { [string]: any }?
	return activeProfiles[player]
end

function DataStoreSessionLock.bindLifecycle()
	Players.PlayerRemoving:Connect(function(player: Player)
		DataStoreSessionLock.save(player, true)
		activeProfiles[player] = nil
	end)

	game:BindToClose(function()
		local players = Players:GetPlayers()
		local remaining = #players
		for _, player in ipairs(players) do
			task.spawn(function()
				DataStoreSessionLock.save(player, true)
				remaining -= 1
			end)
		end
		while remaining > 0 do
			task.wait()
		end
	end)

	task.spawn(function()
		while true do
			task.wait(AUTOSAVE_INTERVAL_SEC)
			for _, player in ipairs(Players:GetPlayers()) do
				if player:GetAttribute("DataLoaded") == true then
					task.spawn(DataStoreSessionLock.save, player, false)
				end
			end
		end
	end)
end

return DataStoreSessionLock
