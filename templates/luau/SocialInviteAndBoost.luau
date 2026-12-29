--!strict
-- SocialInviteAndBoost.luau
-- Co-op virality helper:
--   1. PromptGameInvite safely via SocialService (client)
--   2. Server-side friend-in-server multiplier calculation (with cap so solo players aren't punished)

local Players = game:GetService("Players")
local SocialService = game:GetService("SocialService")

local SocialInviteAndBoost = {}

-- Client-side: opens Roblox's native friend invite modal if supported.
function SocialInviteAndBoost.promptInvite(player: Player)
	local ok, canInvite = pcall(function()
		return SocialService:CanSendGameInviteAsync(player)
	end)
	if ok and canInvite then
		pcall(function()
			SocialService:PromptGameInvite(player)
		end)
	end
end

-- Server-side: returns a bounded multiplier (e.g. +10% per friend in server, capped at +30%).
function SocialInviteAndBoost.getFriendMultiplier(player: Player, perFriendBonus: number?, maxBonus: number?): number
	local step = perFriendBonus or 0.10
	local cap = maxBonus or 0.30
	local friendCount = 0

	for _, other in ipairs(Players:GetPlayers()) do
		if other ~= player then
			local ok, isFriend = pcall(function()
				return player:IsFriendsWith(other.UserId)
			end)
			if ok and isFriend then
				friendCount += 1
			end
		end
	end

	return 1 + math.min(cap, friendCount * step)
end

return SocialInviteAndBoost
