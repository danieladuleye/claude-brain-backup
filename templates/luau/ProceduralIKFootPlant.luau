--!strict
-- ProceduralIKFootPlant.luau
-- R15 procedural foot placement using Roblox IKControl + slope-normal raycasting.
-- Place inside StarterCharacterScripts (or call from a client character controller).

local RunService = game:GetService("RunService")

local ProceduralIKFootPlant = {}

local function makeFootIK(humanoid: Humanoid, rootPart: BasePart, chainRoot: BasePart, endEffector: BasePart, name: string)
	local ik = Instance.new("IKControl")
	ik.Name = name
	ik.Type = Enum.IKControlType.Transform
	ik.ChainRoot = chainRoot
	ik.EndEffector = endEffector
	ik.SmoothTime = 0.05
	ik.Weight = 1

	local target = Instance.new("Attachment")
	target.Name = name .. "Target"
	target.Parent = rootPart

	ik.Target = target
	ik.Parent = humanoid
	return ik, target
end

function ProceduralIKFootPlant.attach(character: Model): RBXScriptConnection?
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	local rootPart = character:FindFirstChild("HumanoidRootPart") :: BasePart?
	local lUpper = character:FindFirstChild("LeftUpperLeg") :: BasePart?
	local lFoot = character:FindFirstChild("LeftFoot") :: BasePart?
	local rUpper = character:FindFirstChild("RightUpperLeg") :: BasePart?
	local rFoot = character:FindFirstChild("RightFoot") :: BasePart?

	if not (humanoid and rootPart and lUpper and lFoot and rUpper and rFoot) then
		return nil
	end

	local leftIK, leftTarget = makeFootIK(humanoid, rootPart, lUpper, lFoot, "LeftFootIK")
	local rightIK, rightTarget = makeFootIK(humanoid, rootPart, rUpper, rFoot, "RightFootIK")

	local rayParams = RaycastParams.new()
	rayParams.FilterType = Enum.RaycastFilterType.Exclude
	rayParams.FilterDescendantsInstances = { character }

	local function updateFoot(foot: BasePart, target: Attachment, ik: IKControl)
		local origin = foot.Position + Vector3.new(0, 1.8, 0)
		local hit = workspace:Raycast(origin, Vector3.new(0, -3.6, 0), rayParams)
		if hit then
			ik.Enabled = true
			-- Align foot surface with terrain normal; offset slightly above hit point by half foot height
			local pos = hit.Position + hit.Normal * 0.18
			local forward = rootPart.CFrame.LookVector
			local right = forward:Cross(hit.Normal).Unit
			local alignedForward = hit.Normal:Cross(right).Unit
			target.WorldCFrame = CFrame.fromMatrix(pos, right, hit.Normal, -alignedForward)
		else
			ik.Enabled = false
		end
	end

	return RunService.Heartbeat:Connect(function()
		if humanoid.Health <= 0 then
			leftIK.Enabled = false
			rightIK.Enabled = false
			return
		end
		updateFoot(lFoot, leftTarget, leftIK)
		updateFoot(rFoot, rightTarget, rightIK)
	end)
end

return ProceduralIKFootPlant
