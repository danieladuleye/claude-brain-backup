--!strict
-- Server-authoritative Flight relay & validator.
-- Validates state enums, burst enums, payload types, rate limits, and position proximity,
-- broadcasts replicated animation states & VFX bursts to other players, and syncs late joiners.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local flightSystem = ReplicatedStorage:WaitForChild("FlightSystem")
local FlightConfig = require(flightSystem:WaitForChild("FlightConfig"))
local flightRemote = flightSystem:WaitForChild("FlightRemote") :: RemoteEvent

type PlayerFlightRecord = {
	state: string,
	boost: boolean,
	highSpeed: boolean,
	lastStateAt: number,
	lastBurstAt: number,
}

local records: { [Player]: PlayerFlightRecord } = {}

local function getRecord(player: Player): PlayerFlightRecord
	local rec = records[player]
	if not rec then
		rec = {
			state = "Ground",
			boost = false,
			highSpeed = false,
			lastStateAt = 0,
			lastBurstAt = 0,
		}
		records[player] = rec
	end
	return rec
end

local function isFiniteVector3(v: any): boolean
	if typeof(v) ~= "Vector3" then
		return false
	end
	return v.X == v.X and v.Y == v.Y and v.Z == v.Z
		and math.abs(v.X) < 1e6 and math.abs(v.Y) < 1e6 and math.abs(v.Z) < 1e6
end

local function getRootPosition(player: Player): Vector3?
	local char = player.Character
	if not char then
		return nil
	end
	local hrp = char:FindFirstChild("HumanoidRootPart")
	if hrp and hrp:IsA("BasePart") then
		return hrp.Position
	end
	return nil
end

flightRemote.OnServerEvent:Connect(function(player: Player, action: any, arg1: any, arg2: any, arg3: any, arg4: any)
	if typeof(action) ~= "string" then
		return
	end
	local now = os.clock()
	local rec = getRecord(player)

	if action == "State" then
		-- Rate-limit state updates cleanly (max ~25 Hz)
		if now - rec.lastStateAt < 0.035 then
			return
		end
		if typeof(arg1) ~= "string" or not FlightConfig.ValidStates[arg1] then
			return
		end
		local boost = (arg2 == true)
		local highSpeed = (arg3 == true)
		rec.state = arg1
		rec.boost = boost
		rec.highSpeed = highSpeed
		rec.lastStateAt = now

		-- Broadcast to every other player so remote rigs play the exact same KeyframeSequence & trails
		for _, other in Players:GetPlayers() do
			if other ~= player then
				flightRemote:FireClient(other, "RemoteState", player, arg1, boost, highSpeed)
			end
		end
	elseif action == "Burst" then
		-- Rate-limit bursts (prevent VFX spam) and sanity-check position against player root
		if now - rec.lastBurstAt < 0.22 then
			return
		end
		if typeof(arg1) ~= "string" or not FlightConfig.ValidBursts[arg1] then
			return
		end
		if not isFiniteVector3(arg2) then
			return
		end
		local rootPos = getRootPosition(player)
		if not rootPos or (arg2 - rootPos).Magnitude > 28 then
			return
		end
		local dir = isFiniteVector3(arg3) and arg3 or Vector3.new(0, 0, -1)
		local normal = isFiniteVector3(arg4) and arg4 or Vector3.yAxis
		rec.lastBurstAt = now

		for _, other in Players:GetPlayers() do
			if other ~= player then
				flightRemote:FireClient(other, "RemoteBurst", player, arg1, arg2, dir, normal)
			end
		end
	elseif action == "RequestSync" then
		-- Late joiner requests current state of all active flyers
		local snapshot: { { any } } = {}
		for other, otherRec in records do
			if other ~= player and other.Parent == Players and otherRec.state ~= "Ground" then
				table.insert(snapshot, { other, otherRec.state, otherRec.boost, otherRec.highSpeed })
			end
		end
		if #snapshot > 0 then
			flightRemote:FireClient(player, "SyncSnapshot", snapshot)
		end
	end
end)

Players.PlayerAdded:Connect(function(player: Player)
	getRecord(player)
	player.CharacterRemoving:Connect(function()
		local rec = records[player]
		if rec then
			rec.state = "Ground"
			rec.boost = false
			rec.highSpeed = false
		end
	end)
end)

Players.PlayerRemoving:Connect(function(player: Player)
	records[player] = nil
end)
