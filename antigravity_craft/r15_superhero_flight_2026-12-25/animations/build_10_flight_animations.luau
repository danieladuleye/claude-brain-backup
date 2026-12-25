-- Standalone Studio Generator for all 10 verified AAA R15 Superhero Flight KeyframeSequences.
-- Run in Roblox Studio Command Bar (Edit mode) to populate ReplicatedStorage.FlightSystem.Animations.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local fs = ReplicatedStorage:FindFirstChild("FlightSystem")
if not fs then
	fs = Instance.new("Folder")
	fs.Name = "FlightSystem"
	fs.Parent = ReplicatedStorage
end

local animFolder = fs:FindFirstChild("Animations")
if not animFolder then
	animFolder = Instance.new("Folder")
	animFolder.Name = "Animations"
	animFolder.Parent = fs
end
animFolder:ClearAllChildren()

local rad, deg, clamp = math.rad, math.deg, math.clamp
local PS, PD = Enum.PoseEasingStyle, Enum.PoseEasingDirection

local function ea(rx, ry, rz)
	return CFrame.fromOrientation(rad(rx or 0), rad(ry or 0), rad(rz or 0))
end

-- R15-safe shoulder composition: Rx pitch FIRST, outward Rz abduction SECOND, subtle Ry twist LAST
local function shoulder(side, pitchDeg, abductDeg, twistDeg)
	local s = (side == "Right") and 1 or -1
	local ab = math.max(abductDeg, 5)
	local tw = clamp(twistDeg or 0, -12, 12)
	return CFrame.Angles(rad(pitchDeg), 0, 0) * CFrame.Angles(0, 0, rad(s * ab)) * CFrame.Angles(0, rad(s * tw), 0)
end

local desc = Instance.new("HumanoidDescription")
local templateRig = Players:CreateHumanoidModelFromDescriptionAsync(desc, Enum.HumanoidRigType.R15)

local TREE = {
	{ part = "LowerTorso", parent = "HumanoidRootPart", att = "RootRigAttachment" },
	{ part = "UpperTorso", parent = "LowerTorso", att = "WaistRigAttachment" },
	{ part = "Head", parent = "UpperTorso", att = "NeckRigAttachment" },
	{ part = "RightUpperArm", parent = "UpperTorso", att = "RightShoulderRigAttachment" },
	{ part = "RightLowerArm", parent = "RightUpperArm", att = "RightElbowRigAttachment" },
	{ part = "RightHand", parent = "RightLowerArm", att = "RightWristRigAttachment" },
	{ part = "LeftUpperArm", parent = "UpperTorso", att = "LeftShoulderRigAttachment" },
	{ part = "LeftLowerArm", parent = "LeftUpperArm", att = "LeftElbowRigAttachment" },
	{ part = "LeftHand", parent = "LeftLowerArm", att = "LeftWristRigAttachment" },
	{ part = "RightUpperLeg", parent = "LowerTorso", att = "RightHipRigAttachment" },
	{ part = "RightLowerLeg", parent = "RightUpperLeg", att = "RightKneeRigAttachment" },
	{ part = "RightFoot", parent = "RightLowerLeg", att = "RightAnkleRigAttachment" },
	{ part = "LeftUpperLeg", parent = "LowerTorso", att = "LeftHipRigAttachment" },
	{ part = "LeftLowerLeg", parent = "LeftUpperLeg", att = "LeftKneeRigAttachment" },
	{ part = "LeftFoot", parent = "LeftLowerLeg", att = "LeftAnkleRigAttachment" },
}

local ATTS, SIZES = {}, {}
for _, ch in ipairs(templateRig:GetChildren()) do
	if ch:IsA("BasePart") then
		SIZES[ch.Name] = ch.Size
		ATTS[ch.Name] = {}
		for _, a in ipairs(ch:GetChildren()) do
			if a:IsA("Attachment") then ATTS[ch.Name][a.Name] = a.CFrame end
		end
	end
end

local function partMinY(cf, size)
	local _, _, _, _, _, _, r10, r11, r12 = cf:GetComponents()
	return cf.Position.Y - (math.abs(r10) * size.X + math.abs(r11) * size.Y + math.abs(r12) * size.Z) * 0.5
end

local function computeFK(rootCF, transforms)
	local world = { HumanoidRootPart = rootCF }
	for _, edge in ipairs(TREE) do
		world[edge.part] = world[edge.parent] * ATTS[edge.parent][edge.att] * (transforms[edge.part] or CFrame.identity) * ATTS[edge.part][edge.att]:Inverse()
	end
	return world
end

local function solveTwoBone(parentCF, rootAttName, upperName, midAttName, lowerName, endAttName, targetWorld, poleWorldDir, hingeSign, minBendDeg, maxBendDeg)
	local pName = upperName:find("Arm") and "UpperTorso" or "LowerTorso"
	local jointWorldCF = parentCF * ATTS[pName][rootAttName]
	local b1 = ATTS[upperName][midAttName].Position - ATTS[upperName][rootAttName].Position
	local b2 = ATTS[lowerName][endAttName].Position - ATTS[lowerName][midAttName].Position
	local L2 = -b2.Y

	local targetLocal = jointWorldCF:PointToObjectSpace(targetWorld)
	local dRaw = targetLocal.Magnitude
	local maxReach = math.sqrt(b1.X * b1.X + (-b1.Y + L2) * (-b1.Y + L2)) * 0.995
	local minReach = math.sqrt(b1.X * b1.X + math.max(0.05, math.abs(-b1.Y - L2)) ^ 2) * 1.05
	local d = clamp(dRaw, minReach, maxReach)

	local cosA = clamp((d * d - (b1.X * b1.X + b1.Y * b1.Y + L2 * L2)) / (2 * (-b1.Y) * L2), -1, 1)
	local bendAbs = clamp(math.acos(cosA), rad(minBendDeg or 6), rad(maxBendDeg or 138))
	local rxCF = CFrame.Angles(hingeSign * bendAbs, 0, 0)
	local vEnd = b1 + rxCF:VectorToWorldSpace(b2)
	local uLocal = vEnd.Unit
	local pProjLocal = b1 - uLocal * b1:Dot(uLocal)
	pProjLocal = (pProjLocal.Magnitude < 1e-4) and Vector3.new(0, 0, hingeSign > 0 and 1 or -1) or pProjLocal.Unit
	local basisLocal = CFrame.fromMatrix(Vector3.zero, uLocal, pProjLocal, uLocal:Cross(pProjLocal).Unit)

	local uTarget = (dRaw > 1e-4) and targetLocal.Unit or Vector3.new(0, -1, 0)
	local poleLocal = jointWorldCF:VectorToObjectSpace(poleWorldDir)
	local pProjTarget = poleLocal - uTarget * poleLocal:Dot(uTarget)
	pProjTarget = (pProjTarget.Magnitude < 1e-4) and Vector3.new(0, 0, hingeSign > 0 and 1 or -1) or pProjTarget.Unit
	local basisTarget = CFrame.fromMatrix(Vector3.zero, uTarget, pProjTarget, uTarget:Cross(pProjTarget).Unit)

	return basisTarget * basisLocal:Inverse(), rxCF
end

local function solveEndRot(parentWorldCF, desiredWorldRot)
	return parentWorldCF.Rotation:Inverse() * desiredWorldRot
end

local function solvePlantedLeg(rootCF, transforms, side, footWorldPos, footYawDeg, kneePoleWorld, footPitchDeg)
	local world = computeFK(rootCF, transforms)
	local footName, ankleName = side .. "Foot", side .. "AnkleRigAttachment"
	local desiredFootRot = CFrame.fromOrientation(rad(footPitchDeg or 0), rad(footYawDeg or 0), 0)
	local _, _, _, _, _, _, r10, r11, r12 = desiredFootRot:GetComponents()
	local halfSpan = (math.abs(r10) * SIZES[footName].X + math.abs(r11) * SIZES[footName].Y + math.abs(r12) * SIZES[footName].Z) * 0.5
	local ankleTarget = Vector3.new(footWorldPos.X, footWorldPos.Y + halfSpan + desiredFootRot:VectorToWorldSpace(Vector3.new(0, ATTS[footName][ankleName].Position.Y, 0)).Y, footWorldPos.Z)
	local R1, R2 = solveTwoBone(world.LowerTorso, side .. "HipRigAttachment", side .. "UpperLeg", side .. "KneeRigAttachment", side .. "LowerLeg", ankleName, ankleTarget, kneePoleWorld, -1, 6, 134)
	transforms[side .. "UpperLeg"] = R1
	transforms[side .. "LowerLeg"] = R2
	world = computeFK(rootCF, transforms)
	transforms[footName] = solveEndRot(world[side .. "LowerLeg"], desiredFootRot)
end

local function solveTrueKneel(rootCF, transforms, side, yawDeg)
	local world = computeFK(rootCF, transforms)
	local ltRotInv = world.LowerTorso.Rotation:Inverse()
	local lo, hi = 18, 72
	for _ = 1, 24 do
		local mid = (lo + hi) * 0.5
		transforms[side .. "UpperLeg"] = ltRotInv * CFrame.fromOrientation(rad(mid), rad(yawDeg or 0), rad(3))
		transforms[side .. "LowerLeg"] = CFrame.Angles(clamp(rad(-84 - mid), rad(-142), rad(-72)), 0, 0)
		local w = computeFK(rootCF, transforms)
		transforms[side .. "Foot"] = solveEndRot(w[side .. "LowerLeg"], CFrame.fromOrientation(rad(-18), rad(yawDeg or 0), 0))
		w = computeFK(rootCF, transforms)
		local minY = math.min(partMinY(w[side .. "UpperLeg"], SIZES[side .. "UpperLeg"]), partMinY(w[side .. "LowerLeg"], SIZES[side .. "LowerLeg"]))
		if minY < -0.02 then lo = mid else hi = mid end
	end
	local fThigh = (lo + hi) * 0.5
	transforms[side .. "UpperLeg"] = ltRotInv * CFrame.fromOrientation(rad(fThigh), rad(yawDeg or 0), rad(3))
	transforms[side .. "LowerLeg"] = CFrame.Angles(clamp(rad(-84 - fThigh), rad(-142), rad(-72)), 0, 0)
	local w = computeFK(rootCF, transforms)
	transforms[side .. "Foot"] = solveEndRot(w[side .. "LowerLeg"], CFrame.fromOrientation(rad(-18), rad(yawDeg or 0), 0))
end

local function solveHeadLook(rootCF, transforms, lookWorldDir, bankCounterRollDeg)
	local world = computeFK(rootCF, transforms)
	local fwd = lookWorldDir.Unit
	local upRef = (CFrame.fromAxisAngle(fwd, rad(bankCounterRollDeg or 0)) * Vector3.yAxis)
	local rel = world.UpperTorso.Rotation:Inverse() * CFrame.lookAt(Vector3.zero, fwd, upRef).Rotation
	local rx, ry, rz = rel:ToOrientation()
	transforms.Head = CFrame.fromOrientation(clamp(rx, rad(-40), rad(58)), clamp(ry, rad(-54), rad(54)), clamp(rz, rad(-22), rad(22)))
end

local function solveHeroPose(rootCF, ltPitch, ltYaw, utPitch, utYaw, utRoll, shAbduct, elbowDeg, lPitch, lAbduct, lElbow, lookDir)
	local t = {}
	local shPitch = -(ltPitch + utPitch) + 10
	local lo, hi = -1.52, -0.78
	for _ = 1, 26 do
		local mid = (lo + hi) * 0.5
		t.LowerTorso = CFrame.new(0, mid, 0.04) * ea(ltPitch, ltYaw, 0)
		t.UpperTorso = ea(utPitch, utYaw, utRoll)
		t.RightUpperArm = shoulder("Right", shPitch, shAbduct, -4)
		t.RightLowerArm = ea(elbowDeg, 0, 0)
		t.RightHand = ea(-8, 0, 0)
		local w = computeFK(rootCF, t)
		if partMinY(w.RightHand, SIZES.RightHand) > 0.00 then hi = mid else lo = mid end
	end
	t.LowerTorso = CFrame.new(0, (lo + hi) * 0.5, 0.04) * ea(ltPitch, ltYaw, 0)
	t.UpperTorso = ea(utPitch, utYaw, utRoll)
	t.RightUpperArm = shoulder("Right", shPitch, shAbduct, -4)
	t.RightLowerArm = ea(elbowDeg, 0, 0)
	t.RightHand = ea(-8, 0, 0)
	local p = rootCF.Position
	solvePlantedLeg(rootCF, t, "Left", Vector3.new(p.X - 0.80, 0, p.Z - 0.86), 14, Vector3.new(-0.36, 0.25, -1), 0)
	solveTrueKneel(rootCF, t, "Right", -6)
	t.LeftUpperArm = shoulder("Left", lPitch, lAbduct, -4)
	t.LeftLowerArm = ea(lElbow, 0, 0)
	t.LeftHand = ea(-4, 0, 0)
	solveHeadLook(rootCF, t, lookDir, 0)
	return t
end

local REF_ROOT = CFrame.new(0, 3.1924, 0)

local function P_Stand()
	return {
		LowerTorso = CFrame.identity, UpperTorso = ea(2, 0, 0), Head = CFrame.identity,
		RightUpperArm = shoulder("Right", 0, 7, 0), RightLowerArm = ea(10, 0, 0), RightHand = CFrame.identity,
		LeftUpperArm = shoulder("Left", 0, 7, 0), LeftLowerArm = ea(10, 0, 0), LeftHand = CFrame.identity,
		RightUpperLeg = ea(0, 0, 3), RightLowerLeg = ea(-4, 0, 0), RightFoot = CFrame.identity,
		LeftUpperLeg = ea(0, 0, -3), LeftLowerLeg = ea(-4, 0, 0), LeftFoot = CFrame.identity,
	}
end

local function P_Crouch(rootCF)
	local t = { LowerTorso = CFrame.new(0, -0.46, 0.04) * ea(-16, 6, -2), UpperTorso = ea(-12, -10, 3) }
	local p = rootCF.Position
	solvePlantedLeg(rootCF, t, "Left", Vector3.new(p.X - 0.68, 0, p.Z - 0.44), 10, Vector3.new(-0.32, 0.35, -1), 0)
	solvePlantedLeg(rootCF, t, "Right", Vector3.new(p.X + 0.68, 0, p.Z + 0.14), -10, Vector3.new(0.38, 0.72, -0.70), -14)
	t.RightUpperArm = shoulder("Right", -46, 22, -4); t.RightLowerArm = ea(58, 0, 0); t.RightHand = ea(-4, 0, 0)
	t.LeftUpperArm = shoulder("Left", 28, 24, 4); t.LeftLowerArm = ea(46, 0, 0); t.LeftHand = ea(-4, 0, 0)
	solveHeadLook(rootCF, t, Vector3.new(0, 0.34, -1), 0)
	return t
end

local function P_Launch(rootCF, liftY)
	local t = {
		LowerTorso = CFrame.new(0, liftY or 0.44, -0.06) * ea(-6, -6, -2), UpperTorso = ea(10, 8, 2),
		RightUpperArm = shoulder("Right", 168, 13, -4), RightLowerArm = ea(8, 0, 0), RightHand = ea(-4, 0, 0),
		LeftUpperArm = shoulder("Left", -42, 18, -4), LeftLowerArm = ea(36, 0, 0), LeftHand = ea(-6, 0, 0),
		LeftUpperLeg = ea(50, 2, -8), LeftLowerLeg = ea(-92, 0, 0), LeftFoot = ea(-38, 0, 0),
		RightUpperLeg = ea(-14, -2, 6), RightLowerLeg = ea(-10, 0, 0), RightFoot = ea(-44, 0, 0),
	}
	solveHeadLook(rootCF, t, Vector3.new(-0.04, 0.48, -0.88), 0)
	return t
end

local function P_Hover(rootCF, bob, chest, armLag, legLag)
	local t = {
		LowerTorso = CFrame.new(0, 0.08 + bob, 0) * ea(-6 + chest * 0.6, 6, -2 + bob * 3),
		UpperTorso = ea(10 + chest, -8, 3 - bob * 3),
		RightUpperArm = shoulder("Right", -6 + armLag * 5, 12 + armLag * 2, -4), RightLowerArm = ea(34 + armLag * 6, 0, 0), RightHand = ea(-6 + armLag * 4, 0, 0),
		LeftUpperArm = shoulder("Left", 4 - armLag * 4, 14 + armLag * 2, 4), LeftLowerArm = ea(22 + armLag * 5, 0, 0), LeftHand = ea(-6 + armLag * 4, 0, 0),
		LeftUpperLeg = ea(-6 + legLag * 4, 4, -7), LeftLowerLeg = ea(-18 - legLag * 5, 0, 0), LeftFoot = ea(-36 - legLag * 4, 0, 0),
		RightUpperLeg = ea(26 + legLag * 5, -4, 9), RightLowerLeg = ea(-58 - legLag * 6, 0, 0), RightFoot = ea(-42 - legLag * 4, 0, 0),
	}
	solveHeadLook(rootCF, t, Vector3.new(0, -0.04 + chest * 0.01, -1), 0)
	return t
end

local function P_Forward(rootCF, w)
	local t = {
		LowerTorso = CFrame.new(0, w * 0.08, 0) * ea(-54 + w * 2.2, 4 + w * 1.5, -2 + w * 1.5),
		UpperTorso = ea(8 - w * 1.2, -6 - w * 1.0, 2 - w * 1.0),
		RightUpperArm = shoulder("Right", -24 + w * 4, 22 + w * 2.5, -4), RightLowerArm = ea(18 + w * 3, 0, 0), RightHand = ea(-6 + w * 3, 0, 0),
		LeftUpperArm = shoulder("Left", -30 - w * 4, 24 - w * 2.5, -4), LeftLowerArm = ea(24 - w * 3, 0, 0), LeftHand = ea(-8 - w * 3, 0, 0),
		LeftUpperLeg = ea(-8 + w * 3, 2, -6), LeftLowerLeg = ea(-14 - w * 3, 0, 0), LeftFoot = ea(-48 - w * 3, 0, 0),
		RightUpperLeg = ea(22 - w * 3, -2, 8), RightLowerLeg = ea(-54 + w * 4, 0, 0), RightFoot = ea(-50 + w * 3, 0, 0),
	}
	solveHeadLook(rootCF, t, Vector3.new(0, 0.04, -1), 0)
	return t
end

local function P_BoostCoil(rootCF)
	local t = {
		LowerTorso = CFrame.new(0, -0.18, 0.18) * ea(-26, 8, -3), UpperTorso = ea(-14, -12, 3),
		RightUpperArm = shoulder("Right", -24, 24, -4), RightLowerArm = ea(108, 0, 0), RightHand = ea(-6, 0, 0),
		LeftUpperArm = shoulder("Left", -32, 26, -4), LeftLowerArm = ea(56, 0, 0), LeftHand = ea(-8, 0, 0),
		LeftUpperLeg = ea(46, 4, -10), LeftLowerLeg = ea(-100, 0, 0), LeftFoot = ea(-44, 0, 0),
		RightUpperLeg = ea(52, -4, 12), RightLowerLeg = ea(-112, 0, 0), RightFoot = ea(-46, 0, 0),
	}
	solveHeadLook(rootCF, t, Vector3.new(0, 0.02, -1), 0)
	return t
end

local function P_BoostBreak(rootCF)
	local t = {
		LowerTorso = CFrame.new(0, -0.05, 0) * ea(-56, 0, -4), UpperTorso = ea(2, -10, -2),
		RightUpperArm = shoulder("Right", 72, 20, -4), RightLowerArm = ea(54, 0, 0), RightHand = ea(-5, 0, 0),
		LeftUpperArm = shoulder("Left", -24, 24, -4), LeftLowerArm = ea(34, 0, 0), LeftHand = ea(-7, 0, 0),
		RightUpperLeg = ea(16, -2, 8), RightLowerLeg = ea(-48, 0, 0), RightFoot = ea(-50, 0, 0),
		LeftUpperLeg = ea(28, 2, -9), LeftLowerLeg = ea(-68, 0, 0), LeftFoot = ea(-50, 0, 0),
	}
	solveHeadLook(rootCF, t, Vector3.new(0, 0.03, -1), 0)
	return t
end

local function P_BoostLoop(rootCF, w)
	local t = {
		LowerTorso = CFrame.new(0, w * 0.04, -0.14) * ea(-76 + w * 1.4, -6 + w * 1.0, -4 + w * 1.2),
		UpperTorso = ea(12 - w * 1.0, -10 - w * 0.8, -3 - w * 0.8),
		RightUpperArm = shoulder("Right", 162 + w * 1.2, 16 + w * 0.8, -4), RightLowerArm = ea(8 + w * 1.5, 0, 0), RightHand = ea(-4, 0, 0),
		LeftUpperArm = shoulder("Left", -16 - w * 3.5, 20 + w * 2.0, -4), LeftLowerArm = ea(16 + w * 3.0, 0, 0), LeftHand = ea(-6 + w * 2.0, 0, 0),
		RightUpperLeg = ea(-10 + w * 2.2, -2, 6), RightLowerLeg = ea(-6 - w * 2.0, 0, 0), RightFoot = ea(-54 - w * 2.0, 0, 0),
		LeftUpperLeg = ea(16 - w * 2.2, 2, -9), LeftLowerLeg = ea(-48 + w * 3.0, 0, 0), LeftFoot = ea(-54 + w * 2.0, 0, 0),
	}
	solveHeadLook(rootCF, t, Vector3.new(0, 0.04, -1), 0)
	return t
end

local function P_Bank(rootCF, s, w)
	local t = {
		LowerTorso = CFrame.new(-0.14 * s, w * 0.06, 0) * ea(-52 + w * 2, 12 * s, 34 * s + w * 2.5),
		UpperTorso = ea(8 - w * 1.2, 10 * s, 8 * s - w * 1.2),
	}
	local ins, outs = (s > 0) and "Left" or "Right", (s > 0) and "Right" or "Left"
	t[ins .. "UpperArm"] = shoulder(ins, -28 + w * 3, 42 + w * 2, -4); t[ins .. "LowerArm"] = ea(22 + w * 2.5, 0, 0); t[ins .. "Hand"] = ea(-6, 0, 0)
	t[outs .. "UpperArm"] = shoulder(outs, -14 - w * 3, 48 - w * 2, -4); t[outs .. "LowerArm"] = ea(26 - w * 2.5, 0, 0); t[outs .. "Hand"] = ea(-6, 0, 0)
	t[ins .. "UpperLeg"] = ea(24 + w * 2, 2 * s, -14 * s); t[ins .. "LowerLeg"] = ea(-60 - w * 3, 0, 0); t[ins .. "Foot"] = ea(-48, 0, 0)
	t[outs .. "UpperLeg"] = ea(-10 - w * 2, -2 * s, 13 * s); t[outs .. "LowerLeg"] = ea(-16 + w * 2, 0, 0); t[outs .. "Foot"] = ea(-48, 0, 0)
	solveHeadLook(rootCF, t, Vector3.new(-0.36 * s, 0.04, -0.93), -12 * s)
	return t
end

local function P_AirBrake(rootCF, k)
	local t = {
		LowerTorso = CFrame.new(0, -0.08 * k, 0.14 * k) * ea(20 * k, -6 * k, 2 * k),
		UpperTorso = ea(12 * k, 8 * k, -2 * k),
		RightUpperArm = shoulder("Right", 46 * k, 34 + 6 * k, -6), RightLowerArm = ea(36 + 6 * k, 0, 0), RightHand = ea(-22 * k, 0, 0),
		LeftUpperArm = shoulder("Left", 52 * k, 38 + 6 * k, -6), LeftLowerArm = ea(30 + 6 * k, 0, 0), LeftHand = ea(-22 * k, 0, 0),
		LeftUpperLeg = ea(42 * k, 4, -10), LeftLowerLeg = ea(-42 * k - 8, 0, 0), LeftFoot = ea(14 * k, 0, 0),
		RightUpperLeg = ea(50 * k, -4, 10), RightLowerLeg = ea(-68 * k - 6, 0, 0), RightFoot = ea(10 * k, 0, 0),
	}
	solveHeadLook(rootCF, t, Vector3.new(0, -0.04, -1), 0)
	return t
end

local function P_Dive(rootCF, w)
	local t = {
		LowerTorso = ea(-112 + w * 1.5, -4 + w * 1.0, w * 1.5), UpperTorso = ea(-14 - w * 1.0, 4 - w * 0.8, -w * 1.0),
		RightUpperArm = shoulder("Right", -18 + w * 2.5, 14 + w * 1.5, -4), RightLowerArm = ea(16 + w * 2, 0, 0), RightHand = ea(-6, 0, 0),
		LeftUpperArm = shoulder("Left", -20 - w * 2.5, 14 - w * 1.5, -4), LeftLowerArm = ea(20 - w * 2, 0, 0), LeftHand = ea(-6, 0, 0),
		LeftUpperLeg = ea(-8 + w * 2, 2, -7), LeftLowerLeg = ea(-10 - w * 2, 0, 0), LeftFoot = ea(-54, 0, 0),
		RightUpperLeg = ea(10 - w * 2, -2, 7), RightLowerLeg = ea(-28 + w * 2, 0, 0), RightFoot = ea(-54, 0, 0),
	}
	solveHeadLook(rootCF, t, Vector3.new(0, -0.68, -0.73), 0)
	return t
end

local function lerpPose(a, b, uCore, uArms, uHead)
	local out = {}
	for _, e in ipairs(TREE) do
		local p = e.part
		local u = (p:find("Arm") or p:find("Hand")) and uArms or (p == "Head" and uHead or uCore)
		out[p] = (a[p] or CFrame.identity):Lerp(b[p] or CFrame.identity, clamp(u, 0, 1))
	end
	return out
end

local function buildKS(name, loop, priority, keyDefs, markers)
	local ks = Instance.new("KeyframeSequence")
	ks.Name = name; ks.Loop = loop; ks.Priority = priority
	for _, kd in ipairs(keyDefs) do
		local kf = Instance.new("Keyframe"); kf.Name = kd.name or "Keyframe"; kf.Time = kd.t
		local nodes = {}
		local hrpP = Instance.new("Pose"); hrpP.Name = "HumanoidRootPart"; hrpP.Weight = 0; hrpP.Parent = kf
		nodes.HumanoidRootPart = hrpP
		for _, e in ipairs(TREE) do
			local raw = kd.poses[e.part] or CFrame.identity
			if e.part ~= "LowerTorso" then raw = raw.Rotation end
			local p = Instance.new("Pose"); p.Name = e.part; p.Weight = 1; p.CFrame = raw
			p.EasingStyle = kd.style or PS.CubicV2; p.EasingDirection = kd.dir or PD.InOut
			p.Parent = nodes[e.parent]; nodes[e.part] = p
		end
		kf.Parent = ks
	end
	if markers then
		local existing = ks:GetKeyframes()
		for _, mk in ipairs(markers) do
			local host
			for _, kf in ipairs(existing) do if math.abs(kf.Time - mk.t) < 0.005 then host = kf; break end end
			if not host then
				host = Instance.new("Keyframe"); host.Time = mk.t
				local hrpP = Instance.new("Pose"); hrpP.Name = "HumanoidRootPart"; hrpP.Weight = 0; hrpP.Parent = host
				host.Parent = ks
			end
			local m = Instance.new("KeyframeMarker"); m.Name = mk.name; m.Value = mk.value or ""; m.Parent = host
		end
	end
	ks.Parent = animFolder
end

local standP, crouchP = P_Stand(), P_Crouch(REF_ROOT)
local launchP, launchCrestP = P_Launch(REF_ROOT, 0.44), P_Launch(REF_ROOT, 0.54)
local hover0 = P_Hover(REF_ROOT, 0, 0, 0, 0)
local fwd0 = P_Forward(REF_ROOT, 0)
local dive0 = P_Dive(REF_ROOT, 0)

-- 1. FlyTakeoff (with midpoint breakdowns so max segment turn < 115 deg)
local takeoffBreak1 = lerpPose(crouchP, launchP, 0.55, 0.48, 0.65)
takeoffBreak1.RightUpperArm = shoulder("Right", 68, 22, -4); takeoffBreak1.RightLowerArm = ea(42, 0, 0)
local takeoffBreak2 = lerpPose(launchCrestP, hover0, 0.52, 0.50, 0.50)
takeoffBreak2.RightUpperArm = shoulder("Right", 76, 16, 0)
buildKS("FlyTakeoff", false, Enum.AnimationPriority.Action, {
	{ t = 0.00, name = "Start", poses = standP, style = PS.CubicV2, dir = PD.In },
	{ t = 0.15, name = "Coil", poses = crouchP, style = PS.CubicV2, dir = PD.In },
	{ t = 0.22, name = "BlastBreak", poses = takeoffBreak1, style = PS.Linear, dir = PD.InOut },
	{ t = 0.34, name = "SkyPunch", poses = launchP, style = PS.CubicV2, dir = PD.Out },
	{ t = 0.48, name = "ApexCrest", poses = launchCrestP, style = PS.CubicV2, dir = PD.InOut },
	{ t = 0.56, name = "SettleBreak", poses = takeoffBreak2, style = PS.CubicV2, dir = PD.InOut },
	{ t = 0.64, name = "SettleHover", poses = hover0, style = PS.CubicV2, dir = PD.Out },
}, { { t = 0.18, name = "TakeoffBurst" } })

-- 2. FlyHover
buildKS("FlyHover", true, Enum.AnimationPriority.Movement, {
	{ t = 0.00, poses = hover0 },
	{ t = 0.60, poses = P_Hover(REF_ROOT, 0.24, 2.6, -0.45, -0.55) },
	{ t = 1.05, poses = P_Hover(REF_ROOT, 0.14, 1.4, 0.85, 0.75) },
	{ t = 1.65, poses = P_Hover(REF_ROOT, -0.22, -2.2, 0.35, 0.45) },
	{ t = 2.05, poses = P_Hover(REF_ROOT, -0.10, -0.8, -0.75, -0.65) },
	{ t = 2.40, poses = hover0 },
})

-- 3. FlyForward
buildKS("FlyForward", true, Enum.AnimationPriority.Movement, {
	{ t = 0.00, poses = fwd0 },
	{ t = 0.32, poses = P_Forward(REF_ROOT, 1) },
	{ t = 0.64, poses = fwd0 },
	{ t = 0.94, poses = P_Forward(REF_ROOT, -1) },
	{ t = 1.20, poses = fwd0 },
})

-- 4. FlyBoostStart
buildKS("FlyBoostStart", false, Enum.AnimationPriority.Action2, {
	{ t = 0.00, name = "Entry", poses = fwd0, style = PS.CubicV2, dir = PD.In },
	{ t = 0.11, name = "Coil", poses = P_BoostCoil(REF_ROOT), style = PS.Linear, dir = PD.InOut },
	{ t = 0.17, name = "SnapBreak", poses = P_BoostBreak(REF_ROOT), style = PS.Linear, dir = PD.InOut },
	{ t = 0.24, name = "MachOvershoot", poses = P_BoostLoop(REF_ROOT, 1.35), style = PS.CubicV2, dir = PD.Out },
	{ t = 0.38, name = "BoostLock", poses = P_BoostLoop(REF_ROOT, 0), style = PS.CubicV2, dir = PD.Out },
}, { { t = 0.14, name = "BoostSnap" } })

-- 5. FlyBoostLoop
local boost0 = P_BoostLoop(REF_ROOT, 0)
buildKS("FlyBoostLoop", true, Enum.AnimationPriority.Action, {
	{ t = 0.00, poses = boost0 },
	{ t = 0.18, poses = P_BoostLoop(REF_ROOT, 1) },
	{ t = 0.36, poses = boost0 },
	{ t = 0.54, poses = P_BoostLoop(REF_ROOT, -1) },
	{ t = 0.72, poses = boost0 },
})

-- 6 & 7. FlyBankLeft & FlyBankRight
local bankL0, bankR0 = P_Bank(REF_ROOT, 1, 0), P_Bank(REF_ROOT, -1, 0)
buildKS("FlyBankLeft", true, Enum.AnimationPriority.Movement, {
	{ t = 0.00, poses = bankL0 }, { t = 0.28, poses = P_Bank(REF_ROOT, 1, 1) },
	{ t = 0.54, poses = bankL0 }, { t = 0.78, poses = P_Bank(REF_ROOT, 1, -1) }, { t = 1.00, poses = bankL0 },
})
buildKS("FlyBankRight", true, Enum.AnimationPriority.Movement, {
	{ t = 0.00, poses = bankR0 }, { t = 0.28, poses = P_Bank(REF_ROOT, -1, 1) },
	{ t = 0.54, poses = bankR0 }, { t = 0.78, poses = P_Bank(REF_ROOT, -1, -1) }, { t = 1.00, poses = bankR0 },
})

-- 8. FlyAirBrake
buildKS("FlyAirBrake", false, Enum.AnimationPriority.Action, {
	{ t = 0.00, name = "Entry", poses = fwd0, style = PS.CubicV2, dir = PD.Out },
	{ t = 0.12, name = "CatchWind", poses = P_AirBrake(REF_ROOT, 1.0), style = PS.CubicV2, dir = PD.Out },
	{ t = 0.30, name = "WindHold", poses = P_AirBrake(REF_ROOT, 0.82), style = PS.CubicV2, dir = PD.InOut },
	{ t = 0.58, name = "HoverRecover", poses = hover0, style = PS.CubicV2, dir = PD.Out },
}, { { t = 0.10, name = "AirBrake" } })

-- 9. FlyDive
buildKS("FlyDive", true, Enum.AnimationPriority.Movement, {
	{ t = 0.00, poses = dive0 }, { t = 0.20, poses = P_Dive(REF_ROOT, 1) },
	{ t = 0.40, poses = dive0 }, { t = 0.60, poses = P_Dive(REF_ROOT, -1) }, { t = 0.80, poses = dive0 },
})

-- 10. SuperheroLanding (True Kneeling 3-Point Landing)
local impP = solveHeroPose(REF_ROOT, -34, 6, -24, -12, -12, 7, 12, -12, 22, 28, Vector3.new(0.04, -0.20, -0.97))
local sqP = solveHeroPose(REF_ROOT, -36, 6, -26, -12, -12, 7, 18, -16, 25, 32, Vector3.new(0.04, -0.28, -0.96))
local heroA = solveHeroPose(REF_ROOT, -30, 8, -22, -12, -12, 7, 8, -18, 24, 24, Vector3.new(0.0, 0.16, -0.99))
local heroB = solveHeroPose(REF_ROOT, -28, 8, -20, -12, -12, 7, 6, -21, 26, 22, Vector3.new(0.0, 0.20, -0.98))
local entryP = lerpPose(dive0, impP, 0.58, 0.55, 0.65)
entryP.LowerTorso = CFrame.new(0, -0.30, 0) * ea(-58, 4, -4)
local riseP = lerpPose(heroA, standP, 0.55, 0.40, 0.72)

buildKS("SuperheroLanding", false, Enum.AnimationPriority.Action3, {
	{ t = 0.00, name = "MeteorEntry", poses = entryP, style = PS.Linear, dir = PD.InOut },
	{ t = 0.06, name = "ImpactContact", poses = impP, style = PS.CubicV2, dir = PD.Out },
	{ t = 0.15, name = "MaxSquash", poses = sqP, style = PS.CubicV2, dir = PD.Out },
	{ t = 0.34, name = "HeroChinLift", poses = heroA, style = PS.CubicV2, dir = PD.InOut },
	{ t = 0.88, name = "MovingHold", poses = heroB, style = PS.CubicV2, dir = PD.In },
	{ t = 0.94, name = "RecoverMark", poses = lerpPose(heroB, riseP, 0.22, 0.12, 0.35), style = PS.CubicV2, dir = PD.InOut },
	{ t = 1.14, name = "PushStand", poses = riseP, style = PS.CubicV2, dir = PD.Out },
	{ t = 1.42, name = "Ready", poses = standP, style = PS.CubicV2, dir = PD.Out },
}, { { t = 0.06, name = "Impact" }, { t = 0.94, name = "Recover" } })

templateRig:Destroy()
print("Built all 10 AAA R15 Flight KeyframeSequences in ReplicatedStorage.FlightSystem.Animations")
