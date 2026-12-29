--!strict
-- ComboAndTelegraph.luau
-- Implements two high-retention @gognaa mechanics:
--   1. Combo Meter: decaying stack window with multiplier & reset callbacks
--   2. Telegraphed Danger: deterministic warning duration before server-verified impact

local RunService = game:GetService("RunService")

local ComboAndTelegraph = {}

export type ComboTracker = {
	count: number,
	expiresAt: number,
	windowSec: number,
	maxMultiplier: number,
	onChanged: ((count: number, multiplier: number) -> ())?,
	addHit: (self: ComboTracker) -> (number, number),
	step: (self: ComboTracker) -> (),
	reset: (self: ComboTracker) -> (),
}

function ComboAndTelegraph.newCombo(windowSec: number?, maxMultiplier: number?, onChanged: ((number, number) -> ())?): ComboTracker
	local self: ComboTracker = {
		count = 0,
		expiresAt = 0,
		windowSec = windowSec or 2.8,
		maxMultiplier = maxMultiplier or 3.0,
		onChanged = onChanged,
		addHit = function(s: ComboTracker): (number, number)
			s.count += 1
			s.expiresAt = os.clock() + s.windowSec
			local mult = math.min(s.maxMultiplier, 1 + (s.count - 1) * 0.1)
			if s.onChanged then
				s.onChanged(s.count, mult)
			end
			return s.count, mult
		end,
		step = function(s: ComboTracker)
			if s.count > 0 and os.clock() >= s.expiresAt then
				s:reset()
			end
		end,
		reset = function(s: ComboTracker)
			if s.count == 0 then
				return
			end
			s.count = 0
			s.expiresAt = 0
			if s.onChanged then
				s.onChanged(0, 1)
			end
		end,
	}
	return self
end

-- Spawns a readable ground-ring telegraph before executing `onImpact()` after `windupSec`.
-- Keep `onImpact` authoritative on the server and mirror the visual telegraph on clients.
function ComboAndTelegraph.spawnGroundTelegraph(
	position: Vector3,
	radius: number,
	windupSec: number,
	color: Color3?,
	onImpact: (() -> ())?
)
	local ring = Instance.new("Part")
	ring.Name = "DangerTelegraph"
	ring.Shape = Enum.PartType.Cylinder
	ring.Anchored = true
	ring.CanCollide = false
	ring.CanTouch = false
	ring.CanQuery = false
	ring.Material = Enum.Material.Neon
	ring.Color = color or Color3.fromRGB(255, 65, 65)
	ring.Transparency = 0.55
	ring.Size = Vector3.new(0.15, radius * 2, radius * 2)
	-- Cylinder's axis is X, so rotate 90 deg on Z to lay flat on the ground
	ring.CFrame = CFrame.new(position) * CFrame.Angles(0, 0, math.rad(90))
	ring.Parent = workspace

	local startAt = os.clock()
	local conn: RBXScriptConnection
	conn = RunService.Heartbeat:Connect(function()
		local alpha = math.clamp((os.clock() - startAt) / math.max(0.05, windupSec), 0, 1)
		ring.Transparency = 0.75 - (0.55 * alpha)
		if alpha >= 1 then
			conn:Disconnect()
			ring:Destroy()
			if onImpact then
				onImpact()
			end
		end
	end)
end

return ComboAndTelegraph
