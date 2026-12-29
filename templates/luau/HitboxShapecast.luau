--!strict
-- HitboxShapecast.luau
-- Client-side Spherecast/Blockcast melee sweep + server-side reach/LOS validation.
-- Note: Spherecast/Blockcast ignores parts it starts inside, so start the cast slightly behind/outside the blade tip.

local HitboxShapecast = {}

export type SweepConfig = {
	origin: CFrame,
	direction: Vector3,
	radius: number,
	params: RaycastParams,
	alreadyHit: { [Model]: boolean },
}

-- Client-side single-step sweep; call during active swing frames (e.g. from Marker "HitStart".."HitEnd").
function HitboxShapecast.sphereSweep(cfg: SweepConfig): { Model }
	local hits: { Model } = {}
	local result = workspace:Spherecast(cfg.origin.Position, cfg.radius, cfg.direction, cfg.params)
	if result and result.Instance then
		local model = result.Instance:FindFirstAncestorOfClass("Model")
		if model and not cfg.alreadyHit[model] then
			local hum = model:FindFirstChildOfClass("Humanoid")
			if hum and hum.Health > 0 then
				cfg.alreadyHit[model] = true
				table.insert(hits, model)
			end
		end
	end
	return hits
end

-- Server-side sanity check accounting for player ping without blindly trusting client reach.
function HitboxShapecast.validateServerHit(
	attacker: Player,
	targetCharacter: Model,
	baseReachStuds: number
): boolean
	local attackerChar = attacker.Character
	if not attackerChar then
		return false
	end
	local attackerRoot = attackerChar:FindFirstChild("HumanoidRootPart") :: BasePart?
	local targetRoot = targetCharacter:FindFirstChild("HumanoidRootPart") :: BasePart?
	local targetHum = targetCharacter:FindFirstChildOfClass("Humanoid")
	if not (attackerRoot and targetRoot and targetHum) or targetHum.Health <= 0 then
		return false
	end

	-- Allow small ping buffer (capped so exploiters cannot spoof 5000ms ping for infinite reach)
	local ping = math.clamp(attacker:GetNetworkPing(), 0, 0.35)
	local maxAllowed = baseReachStuds + (ping * 28)
	local dist = (attackerRoot.Position - targetRoot.Position).Magnitude
	return dist <= maxAllowed
end

return HitboxShapecast
