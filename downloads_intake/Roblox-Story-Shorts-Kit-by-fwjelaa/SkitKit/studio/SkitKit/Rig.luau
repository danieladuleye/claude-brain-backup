--!nocheck
-- SkitKit.Rig :: turns any R6 model into a puppet that is posed by forward kinematics.
--
-- bind() reads the six Motor6Ds once (so custom proportions and muscle meshes just work), then
-- disables every joint and anchors every part. pose() sets each part's CFrame directly, so the rig
-- looks identical in Edit mode, in a preview still and in the recorder. No Humanoid simulation,
-- no Animator, no physics.
--
-- Joint rotations are expressed in CHARACTER space (Roblox axes: +X right, +Y up, -Z forward)
-- and applied at the joint's own pivot.

local Rig = {}
Rig.__index = Rig

local JOINTS = {
	-- key      joint name         part1
	{ "head", "Neck", "Head" },
	{ "ra", "Right Shoulder", "Right Arm" },
	{ "la", "Left Shoulder", "Left Arm" },
	{ "rl", "Right Hip", "Right Leg" },
	{ "ll", "Left Hip", "Left Leg" },
}
Rig.JOINTS = JOINTS

local CORE = { "HumanoidRootPart", "Torso", "Head", "Right Arm", "Left Arm", "Right Leg", "Left Leg" }

local function findMotor(model, name)
	for _, d in model:GetDescendants() do
		if d:IsA("Motor6D") and d.Name == name then
			return d
		end
	end
	return nil
end

local function motorFor(model, part)
	for _, d in model:GetDescendants() do
		if d:IsA("Motor6D") and d.Part1 == part then
			return d
		end
	end
	return nil
end

-- which core part is `part` rigidly attached to? (follows welds through accessories and body meshes)
local function attachedCore(part, coreSet, seen)
	seen = seen or {}
	if coreSet[part] then
		return part
	end
	seen[part] = true
	for _, j in part:GetJoints() do
		local other
		if j:IsA("JointInstance") then
			other = (j.Part0 == part) and j.Part1 or j.Part0
		elseif j:IsA("WeldConstraint") then
			other = (j.Part0 == part) and j.Part1 or j.Part0
		elseif j:IsA("RigidConstraint") and j.Attachment0 and j.Attachment1 then
			local a = j.Attachment0.Parent == part and j.Attachment1 or j.Attachment0
			other = a.Parent
		end
		if other and other:IsA("BasePart") and not seen[other] then
			local c = attachedCore(other, coreSet, seen)
			if c then
				return c
			end
		end
	end
	return nil
end

function Rig.bind(model)
	if model:GetAttribute("SK_Bound") and Rig._cache and Rig._cache[model] then
		return Rig._cache[model]
	end
	local self = setmetatable({ model = model, parts = {}, joints = {}, extras = {} }, Rig)
	local coreSet = {}
	for _, n in CORE do
		local p = model:FindFirstChild(n)
		assert(p and p:IsA("BasePart"), model.Name .. " is not an R6 rig (missing " .. n .. ")")
		self.parts[n] = p
		coreSet[p] = true
	end
	local hrp, torso = self.parts.HumanoidRootPart, self.parts.Torso

	-- rest layout, read from the motors while they still hold the rig together
	-- Only the torso's offset from the root is kept, not its rotation: the actor's front is the torso's
	-- front. Some saved rigs have the HumanoidRootPart turned away from the body (one client rig: 60°),
	-- which would otherwise make every shot face the wrong way.
	local root = findMotor(model, "RootJoint") or findMotor(model, "Root Hip")
	if root and root.Part1 == torso then
		self.torsoRest = CFrame.new((root.C0 * root.C1:Inverse()).Position)
	else
		-- height only: a sideways offset in a saved file would put the actor off its mark
		self.torsoRest = CFrame.new(0, hrp.CFrame:PointToObjectSpace(torso.Position).Y, 0)
	end
	for _, j in JOINTS do
		local key, jname, pname = j[1], j[2], j[3]
		local m = findMotor(model, jname)
		local part = self.parts[pname]
		if m and m.Part0 == torso and m.Part1 == part then
			self.joints[key] = { part = part, rest = m.C0 * m.C1:Inverse(), pivot = m.C0.Position }
		else
			-- animation rigs rename joints or hang limbs off a split torso (UpperTorso/LowerTorso):
			-- use whichever motor drives this part, and measure from where the part sits now (rest pose)
			m = motorFor(model, part)
			local rest = torso.CFrame:ToObjectSpace(part.CFrame)
			local pivot = rest.Position
			if m and m.Part0 then
				pivot = torso.CFrame:PointToObjectSpace((m.Part0.CFrame * m.C0).Position)
			end
			self.joints[key] = { part = part, rest = rest, pivot = pivot }
		end
	end

	-- Poses assume limbs hang straight down at rest. A rig saved mid-animation (arms raised) would
	-- point every pose the wrong way, so such limbs get a geometric rest: hanging from the joint,
	-- in the torso's orientation, like a standard R6 rig.
	for key, side in { ra = 1, la = -1, rl = 1, ll = -1 } do
		local j = self.joints[key]
		if j.rest.UpVector.Y < 0.95 then
			local sz = j.part.Size
			local arm = key == "ra" or key == "la"
			local off = arm and Vector3.new(side * sz.X / 2, -(sz.Y / 2 - sz.X / 2), 0) or Vector3.new(-side * sz.X / 2, -sz.Y / 2, 0)
			j.rest = CFrame.new(j.pivot + off)
		end
	end

	-- everything else (hair, hats, muscle meshes, props glued to hands) follows a core part.
	-- The link is stored on the part (SK_Core / SK_Offset) because the welds are deleted below:
	-- Studio draws disabled welds as a tan rod across the face, which would show up in the film.
	for _, d in model:GetDescendants() do
		if d:IsA("BasePart") and not coreSet[d] then
			local coreName = d:GetAttribute("SK_Core")
			local core = coreName and self.parts[coreName]
			local offset = d:GetAttribute("SK_Offset")
			if not (core and offset) then
				core = attachedCore(d, coreSet) or torso
				if core == hrp then
					core = torso -- the root may be turned away from the body (see torsoRest)
				end
				offset = core.CFrame:ToObjectSpace(d.CFrame)
				d:SetAttribute("SK_Core", core.Name)
				d:SetAttribute("SK_Offset", offset)
			end
			table.insert(self.extras, { part = d, core = core, offset = offset })
		end
	end

	-- freeze: motors off (kept for their rest data), other joints removed, everything anchored
	for _, d in model:GetDescendants() do
		if d:IsA("Motor6D") then
			d.Enabled = false
		elseif d:IsA("JointInstance") or d:IsA("WeldConstraint") or d:IsA("RigidConstraint") then
			d:Destroy()
		elseif d:IsA("BasePart") then
			d.Anchored = true
			d.CanCollide = false
			d.CanQuery = false
			d.CanTouch = false
		end
	end
	local hum = model:FindFirstChildOfClass("Humanoid")
	if hum then
		hum.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
		hum.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
		hum.RequiresNeck = false
		hum.BreakJointsOnDeath = false
	end
	hrp.Transparency = 1

	-- hip height: distance from the HRP centre down to the soles, so actors stand on y = 0
	local legRest = self.torsoRest * self.joints.rl.rest
	self.hipHeight = -(legRest.Position.Y - self.joints.rl.part.Size.Y / 2)

	model:SetAttribute("SK_Bound", true)
	Rig._cache = Rig._cache or setmetatable({}, { __mode = "k" })
	Rig._cache[model] = self
	self._list, self._cfs = {}, {}
	return self
end

-- pose = { head = CFrame, ra = CFrame, la = CFrame, rl = CFrame, ll = CFrame } rotations in character space
-- rootCF = world CFrame of the HumanoidRootPart. solve() only computes; pose() also moves the parts.
function Rig:solve(rootCF, pose)
	local torsoCF = rootCF * self.torsoRest
	local out = { root = rootCF, torso = torsoCF }
	for key, j in self.joints do
		local rot = pose and pose[key] or CFrame.identity
		-- rotate about the joint's pivot, in torso space (= character space for R6)
		out[key] = torsoCF * CFrame.new(j.pivot) * rot * CFrame.new(-j.pivot) * j.rest
	end
	return out
end

function Rig:pose(rootCF, pose)
	local s = self:solve(rootCF, pose)
	local list, cfs = self._list, self._cfs
	table.clear(list)
	table.clear(cfs)
	local placed = { [self.parts.Torso] = s.torso, [self.parts.HumanoidRootPart] = rootCF }
	table.insert(list, self.parts.HumanoidRootPart)
	table.insert(cfs, rootCF)
	table.insert(list, self.parts.Torso)
	table.insert(cfs, s.torso)
	for key, j in self.joints do
		table.insert(list, j.part)
		table.insert(cfs, s[key])
		placed[j.part] = s[key]
	end
	for _, e in self.extras do
		table.insert(list, e.part)
		table.insert(cfs, (placed[e.core] or s.torso) * e.offset)
	end
	workspace:BulkMoveTo(list, cfs, Enum.BulkMoveMode.FireCFrameChanged)
	self.parked = false
	return s
end

-- hand position (bottom of the arm) from a solve() result
function Rig:hand(s, side)
	local key = side == "left" and "la" or "ra"
	return s[key] * CFrame.new(0, -self.joints[key].part.Size.Y / 2 + 0.15, 0)
end

function Rig:park()
	if not self.parked then
		self:pose(CFrame.new(0, -10000, 0), nil)
		self.parked = true
	end
end

function Rig:head()
	return self.parts.Head
end

return Rig
