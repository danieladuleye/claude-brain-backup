--!strict
-- ClientVFXPool.luau
-- Zero-GC client-side ParticleEmitter pool for high-frequency combat/horde bursts.
-- Avoids Instance.new + Debris churn every frame.

local ClientVFXPool = {}
ClientVFXPool.__index = ClientVFXPool

export type Pool = {
	template: BasePart,
	free: { BasePart },
	container: Folder,
	maxSize: number,
	emitAt: (self: Pool, cframe: CFrame, countOverride: number?, recycleDelaySec: number?) -> (),
}

function ClientVFXPool.new(templatePart: BasePart, prewarmCount: number?, maxSize: number?, parentFolder: Folder?): Pool
	local container = parentFolder or Instance.new("Folder")
	if not parentFolder then
		container.Name = templatePart.Name .. "_VFXPool"
		container.Parent = workspace
	end

	local self = setmetatable({
		template = templatePart,
		free = {},
		container = container,
		maxSize = maxSize or 48,
	}, ClientVFXPool)

	local warm = math.min(prewarmCount or 12, self.maxSize)
	for _ = 1, warm do
		local clone = templatePart:Clone()
		clone.Anchored = true
		clone.CanCollide = false
		clone.CanTouch = false
		clone.CanQuery = false
		clone.Transparency = 1
		clone.Parent = container
		table.insert(self.free, clone)
	end

	return (self :: any) :: Pool
end

function ClientVFXPool:emitAt(cframe: CFrame, countOverride: number?, recycleDelaySec: number?)
	local node: BasePart? = table.remove(self.free)
	if not node then
		if #self.container:GetChildren() >= self.maxSize then
			return -- Cap reached; drop excess cosmetic burst to protect frame time
		end
		node = self.template:Clone()
		node.Anchored = true
		node.CanCollide = false
		node.CanTouch = false
		node.CanQuery = false
		node.Parent = self.container
	end

	local activeNode = node :: BasePart
	activeNode.CFrame = cframe

	local maxLifetime = 0
	for _, desc in ipairs(activeNode:GetDescendants()) do
		if desc:IsA("ParticleEmitter") then
			local emitCount = countOverride or desc:GetAttribute("EmitCount") or 12
			desc:Emit(emitCount)
			maxLifetime = math.max(maxLifetime, desc.Lifetime.Max)
		end
	end

	local delayTime = recycleDelaySec or math.max(0.25, maxLifetime)
	task.delay(delayTime, function()
		if activeNode.Parent then
			table.insert(self.free, activeNode)
		end
	end)
end

return ClientVFXPool
