--!strict
-- PityAndLootTable.luau
-- Policy-compliant weighted RNG + hard pity counter + PolicyService restriction check.
-- Build both the UI odds display and the server roll from the SAME `outcomes` table.

local PolicyService = game:GetService("PolicyService")

local PityAndLootTable = {}
local rng = Random.new()

export type LootEntry = {
	id: string,
	weight: number,
	isPityTarget: boolean?,
}

-- Returns true if the player is restricted from paid random items (must be handled before Robux spend).
function PityAndLootTable.isPaidRandomRestricted(player: Player): boolean
	local ok, info = pcall(function()
		return PolicyService:GetPolicyInfoForPlayerAsync(player)
	end)
	if not ok or type(info) ~= "table" then
		-- Fail closed for paid random items if policy lookup fails
		return true
	end
	return info.ArePaidRandomItemsRestricted == true
end

-- Computes exact percentage odds summing to 100% for UI disclosure.
function PityAndLootTable.getDisclosurePercents(entries: { LootEntry }): { [string]: number }
	local totalWeight = 0
	for _, entry in ipairs(entries) do
		totalWeight += math.max(0, entry.weight)
	end

	local percents: { [string]: number } = {}
	if totalWeight <= 0 then
		return percents
	end

	for _, entry in ipairs(entries) do
		percents[entry.id] = (math.max(0, entry.weight) / totalWeight) * 100
	end
	return percents
end

-- Rolls an item on the server with optional hard pity (`pityCount >= pityThreshold` forces a pityTarget).
-- Returns `(chosenId, nextPityCount)`.
function PityAndLootTable.roll(
	entries: { LootEntry },
	pityCount: number,
	pityThreshold: number?
): (string?, number)
	if pityThreshold and pityCount + 1 >= pityThreshold then
		for _, entry in ipairs(entries) do
			if entry.isPityTarget then
				return entry.id, 0
			end
		end
	end

	local totalWeight = 0
	for _, entry in ipairs(entries) do
		totalWeight += math.max(0, entry.weight)
	end
	if totalWeight <= 0 then
		return nil, pityCount
	end

	local cursor = rng:NextNumber() * totalWeight
	local running = 0
	for _, entry in ipairs(entries) do
		running += math.max(0, entry.weight)
		if cursor <= running then
			local nextPity = if entry.isPityTarget then 0 else (pityCount + 1)
			return entry.id, nextPity
		end
	end

	local last = entries[#entries]
	if last then
		return last.id, if last.isPityTarget then 0 else (pityCount + 1)
	end
	return nil, pityCount
end

return PityAndLootTable
