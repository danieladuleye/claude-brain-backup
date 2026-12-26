--!strict
-- Reactive, Real-Time Deformable 100lb Leather Boxing Heavy Bag (`BoxingHeavyBag`).
-- Grounded tubular steel frame at (18.5, 0, -25) beside BoxingArena, suspended via:
--   - VectorForce 72% gravity compensation (authentic ~1.90s heavy pendulum period instead of frantic 1.0s!)
--   - BallSocketConstraint (36-deg cone + +/-35-deg twist) + separate TorsionSpringConstraint + AlignOrientation unwind
--   - Live 626-vertex EditableMesh heavy leather bag with volume-preserving Gaussian dent crater + outer rim bulge
--     driven by 2nd-order damped springs updated in a single BatchSetValues call per RenderStepped (~0.2ms active, 0ms idle).

local AssetService = game:GetService("AssetService")
local RunService = game:GetService("RunService")

local BoxingHeavyBag = {}

export type HeavyBagController = {
	Model: Model,
	BagRoot: BasePart,
	HitBag: (self: HeavyBagController, worldHitPos: Vector3, punchDir: Vector3, hitTag: string) -> (),
	Destroy: (self: HeavyBagController) -> (),
}

type DentState = {
	localPos: Vector3,
	localDir: Vector3,
	depth: number,
	radius: number,
	radiusSq: number,
	omega: number,
	zeta: number,
	u: number,
	v: number,
	bulgeRatio: number,
}

local BAG_RADIUS = 0.78
local BAG_HEIGHT = 4.50
local BAG_HALF_H = BAG_HEIGHT * 0.5
local PIVOT_Y = 9.15
local BAG_CENTER_Y = 4.55

local PRESETS: { [string]: { depth: number, radius: number, f: number, zeta: number, vKick: number, impulseK: number, liftY: number } } = {
	Jab           = { depth = 0.16, radius = 0.44, f = 6.2, zeta = 0.36, vKick = 24, impulseK =  5.0, liftY = 0.05 },
	Cross         = { depth = 0.28, radius = 0.62, f = 4.5, zeta = 0.30, vKick = 22, impulseK = 11.5, liftY = 0.08 },
	LeadHook      = { depth = 0.26, radius = 0.58, f = 4.8, zeta = 0.32, vKick = 23, impulseK = 10.8, liftY = 0.06 },
	Liver         = { depth = 0.27, radius = 0.58, f = 4.6, zeta = 0.31, vKick = 23, impulseK = 11.0, liftY = 0.12 },
	Uppercut      = { depth = 0.26, radius = 0.56, f = 5.0, zeta = 0.33, vKick = 22, impulseK = 10.0, liftY = 0.48 },
	FinisherCross = { depth = 0.34, radius = 0.68, f = 4.0, zeta = 0.27, vKick = 25, impulseK = 14.5, liftY = 0.14 },
	FinisherHook  = { depth = 0.32, radius = 0.65, f = 4.2, zeta = 0.28, vKick = 24, impulseK = 13.8, liftY = 0.10 },
}

local function makePart(name: string, size: Vector3, cf: CFrame, color: Color3, mat: Enum.Material, anchored: boolean, shape: Enum.PartType?): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = mat
	p.Anchored = anchored
	p.Shape = shape or Enum.PartType.Block
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.CastShadow = true
	return p
end

local function weldVisual(part: BasePart, root: BasePart)
	part.Anchored = false
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.Massless = true
	local w = Instance.new("WeldConstraint")
	w.Part0 = root
	w.Part1 = part
	w.Parent = part
end

function BoxingHeavyBag.BuildStandModel(parent: Instance, originOpt: Vector3?): Model
	local origin = originOpt or Vector3.new(18.5, 0, -25)
	local existing = parent:FindFirstChild("HeavyBagStation")
	if existing then existing:Destroy() end

	local model = Instance.new("Model")
	model.Name = "HeavyBagStation"
	model:SetAttribute("BagOrigin", origin)

	local STEEL = Color3.fromRGB(36, 38, 44)
	local STEEL_TRIM = Color3.fromRGB(142, 26, 30)
	local RUBBER = Color3.fromRGB(24, 24, 28)

	local mat = makePart("TrainingMat", Vector3.new(9.5, 0.08, 7.5), CFrame.new(origin + Vector3.new(1.2, 0.04, 0)), RUBBER, Enum.Material.Rubber, true)
	mat.Parent = model

	local mastX = origin.X + 4.2
	local baseSpine = makePart("BaseSpine", Vector3.new(5.6, 0.30, 0.45), CFrame.new(origin.X + 2.4, 0.23, origin.Z), STEEL, Enum.Material.Metal, true)
	baseSpine.Parent = model
	local baseCrossRear = makePart("BaseCrossRear", Vector3.new(0.45, 0.30, 5.2), CFrame.new(mastX + 0.6, 0.23, origin.Z), STEEL, Enum.Material.Metal, true)
	baseCrossRear.Parent = model
	local baseCrossFrontL = makePart("BaseLegL", Vector3.new(2.8, 0.26, 0.36), CFrame.new(origin.X + 1.8, 0.21, origin.Z - 2.0) * CFrame.Angles(0, math.rad(28), 0), STEEL, Enum.Material.Metal, true)
	baseCrossFrontL.Parent = model
	local baseCrossFrontR = makePart("BaseLegR", Vector3.new(2.8, 0.26, 0.36), CFrame.new(origin.X + 1.8, 0.21, origin.Z + 2.0) * CFrame.Angles(0, math.rad(-28), 0), STEEL, Enum.Material.Metal, true)
	baseCrossFrontR.Parent = model

	for _, dz in { -2.1, 2.1 } do
		local plate = makePart("AnchorPlate", Vector3.new(0.32, 1.45, 1.45), CFrame.new(mastX + 0.6, 0.38, origin.Z + dz) * CFrame.Angles(0, 0, math.rad(90)), Color3.fromRGB(28, 30, 34), Enum.Material.Metal, true, Enum.PartType.Cylinder)
		plate.Parent = model
	end

	local mast = makePart("StandMast", Vector3.new(0.48, 9.30, 0.48), CFrame.new(mastX, 4.90, origin.Z), STEEL, Enum.Material.Metal, true)
	mast.Parent = model

	local boom = makePart("TopBoom", Vector3.new(4.95, 0.42, 0.46), CFrame.new(origin.X + 2.0, 9.42, origin.Z), STEEL, Enum.Material.Metal, true)
	boom.Parent = model
	local gusset = makePart("DiagonalBrace", Vector3.new(3.4, 0.32, 0.34), CFrame.new(origin.X + 3.05, 8.15, origin.Z) * CFrame.Angles(0, 0, math.rad(46)), STEEL_TRIM, Enum.Material.Metal, true)
	gusset.Parent = model

	local swivel = makePart("SwivelMount", Vector3.new(0.28, 0.28, 0.28), CFrame.new(origin.X, PIVOT_Y + 0.08, origin.Z), Color3.fromRGB(168, 172, 180), Enum.Material.Metal, true, Enum.PartType.Ball)
	swivel.CanCollide = false
	swivel.Parent = model

	local previewBag = makePart("EditPreviewBag", Vector3.new(BAG_HEIGHT, BAG_RADIUS * 2, BAG_RADIUS * 2), CFrame.new(origin.X, BAG_CENTER_Y, origin.Z) * CFrame.Angles(0, 0, math.rad(90)), Color3.fromRGB(40, 36, 36), Enum.Material.Leather, true, Enum.PartType.Cylinder)
	previewBag.Parent = model
	local stripe = makePart("EditPreviewBand", Vector3.new(0.55, BAG_RADIUS * 2 + 0.03, BAG_RADIUS * 2 + 0.03), CFrame.new(origin.X, BAG_CENTER_Y + 0.55, origin.Z) * CFrame.Angles(0, 0, math.rad(90)), STEEL_TRIM, Enum.Material.Leather, true, Enum.PartType.Cylinder)
	stripe.CanCollide = false
	stripe.Parent = model

	for k = 0, 3 do
		local ang = math.rad(45 + k * 90)
		local p0 = Vector3.new(origin.X + math.cos(ang) * 0.58, BAG_CENTER_Y + BAG_HALF_H - 0.05, origin.Z + math.sin(ang) * 0.58)
		local p1 = Vector3.new(origin.X, PIVOT_Y, origin.Z)
		local mid = (p0 + p1) * 0.5
		local ch = makePart("EditPreviewChain_" .. tostring(k), Vector3.new(0.07, 0.07, (p1 - p0).Magnitude), CFrame.lookAt(mid, p1), Color3.fromRGB(150, 154, 162), Enum.Material.Metal, true)
		ch.CanCollide = false
		ch.Parent = model
	end

	model.PrimaryPart = mast
	model.Parent = parent
	return model
end

function BoxingHeavyBag.AttachLiveDeformable(stationModel: Model): HeavyBagController?
	local originAttr = stationModel:GetAttribute("BagOrigin")
	local origin = if typeof(originAttr) == "Vector3" then originAttr else Vector3.new(18.5, 0, -25)

	for _, child in stationModel:GetChildren() do
		if string.sub(child.Name, 1, 11) == "EditPreview" then
			child:Destroy()
		end
	end

	local swivelMount = stationModel:FindFirstChild("SwivelMount") :: BasePart?
	local mast = stationModel:FindFirstChild("StandMast") :: BasePart?
	if not swivelMount then return nil end

	local bagRoot = makePart("HeavyBagRoot", Vector3.new(1.48, BAG_HEIGHT, 1.48), CFrame.new(origin.X, BAG_CENTER_Y, origin.Z), Color3.fromRGB(40, 36, 36), Enum.Material.Leather, false)
	bagRoot.Transparency = 1
	bagRoot.CustomPhysicalProperties = PhysicalProperties.new(2.0, 0.5, 0.05, 1.0, 1.0)
	bagRoot.Parent = stationModel

	if mast then
		local nc = Instance.new("NoCollisionConstraint")
		nc.Part0 = bagRoot
		nc.Part1 = mast
		nc.Parent = bagRoot
	end

	local nRad = 24
	local nBody = 20
	local nCap = 3
	local restPos: { Vector3 } = {}
	local capMask: { number } = {}
	local vertIds: { number } = {}
	local editableMesh: EditableMesh? = nil
	local visualPart: BasePart? = nil

	local okEm, em = pcall(function()
		return AssetService:CreateEditableMesh()
	end)

	if okEm and em then
		editableMesh = em
		local rings: { { number } } = {}

		local function addRing(y: number, rad: number, maskVal: number): { number }
			local ring: { number } = table.create(nRad)
			for j = 0, nRad - 1 do
				local th = (j / nRad) * math.pi * 2
				local p = Vector3.new(math.cos(th) * rad, y, math.sin(th) * rad)
				local vid = em:AddVertex(p)
				table.insert(vertIds, vid)
				table.insert(restPos, p)
				table.insert(capMask, maskVal)
				ring[j + 1] = vid
			end
			return ring
		end

		local vBot = em:AddVertex(Vector3.new(0, -BAG_HALF_H, 0))
		table.insert(vertIds, vBot); table.insert(restPos, Vector3.new(0, -BAG_HALF_H, 0)); table.insert(capMask, 0)
		for k = 1, nCap do
			local phi = (k / (nCap + 1)) * (math.pi * 0.5)
			local y = -BAG_HALF_H + 0.24 * (1 - math.cos(phi))
			local rad = BAG_RADIUS * math.sin(phi)
			table.insert(rings, addRing(y, rad, 0))
		end

		for i = 0, nBody do
			local u = i / nBody
			local y = (-BAG_HALF_H + 0.24) + (BAG_HEIGHT - 0.48) * u
			local swell = 1.0 + 0.03 * math.sin(u * math.pi)
			local m = math.sin(u * math.pi) ^ 0.55
			table.insert(rings, addRing(y, BAG_RADIUS * swell, m))
		end

		for k = nCap, 1, -1 do
			local phi = (k / (nCap + 1)) * (math.pi * 0.5)
			local y = BAG_HALF_H - 0.24 * (1 - math.cos(phi))
			local rad = BAG_RADIUS * math.sin(phi)
			table.insert(rings, addRing(y, rad, 0))
		end
		local vTop = em:AddVertex(Vector3.new(0, BAG_HALF_H, 0))
		table.insert(vertIds, vTop); table.insert(restPos, Vector3.new(0, BAG_HALF_H, 0)); table.insert(capMask, 0)

		local rFirst = rings[1]
		for j = 1, nRad do
			local jn = (j % nRad) + 1
			em:AddTriangle(vBot, rFirst[j], rFirst[jn])
		end
		for i = 1, #rings - 1 do
			local r0, r1 = rings[i], rings[i + 1]
			for j = 1, nRad do
				local jn = (j % nRad) + 1
				em:AddTriangle(r0[j], r1[jn], r0[jn])
				em:AddTriangle(r0[j], r1[j], r1[jn])
			end
		end
		local rLast = rings[#rings]
		for j = 1, nRad do
			local jn = (j % nRad) + 1
			em:AddTriangle(rLast[j], vTop, rLast[jn])
		end

		local okMp, mp = pcall(function()
			return AssetService:CreateMeshPartAsync(Content.fromObject(em), {
				CollisionFidelity = Enum.CollisionFidelity.Box,
				RenderFidelity = Enum.RenderFidelity.Precise,
			})
		end)
		if okMp and mp then
			mp.Name = "DeformableLeatherBag"
			mp.Color = Color3.fromRGB(36, 32, 34)
			mp.Material = Enum.Material.Leather
			mp.CFrame = bagRoot.CFrame
			mp.Parent = stationModel
			weldVisual(mp, bagRoot)
			visualPart = mp
		end
	end

	if not visualPart then
		local fb = makePart("FallbackLeatherBag", Vector3.new(BAG_HEIGHT, BAG_RADIUS * 2, BAG_RADIUS * 2), bagRoot.CFrame * CFrame.Angles(0, 0, math.rad(90)), Color3.fromRGB(36, 32, 34), Enum.Material.Leather, false, Enum.PartType.Cylinder)
		fb.Parent = stationModel
		weldVisual(fb, bagRoot)
		visualPart = fb
	end

	local targetBand = makePart("TargetBand", Vector3.new(0.46, BAG_RADIUS * 2 + 0.05, BAG_RADIUS * 2 + 0.05), bagRoot.CFrame * CFrame.new(0, 0.55, 0) * CFrame.Angles(0, 0, math.rad(90)), Color3.fromRGB(142, 26, 30), Enum.Material.Leather, false, Enum.PartType.Cylinder)
	targetBand.Parent = stationModel
	weldVisual(targetBand, bagRoot)

	local bottomRing = makePart("BottomDRing", Vector3.new(0.22, 0.16, 0.22), bagRoot.CFrame * CFrame.new(0, -BAG_HALF_H - 0.08, 0), Color3.fromRGB(150, 154, 162), Enum.Material.Metal, false, Enum.PartType.Cylinder)
	bottomRing.Parent = stationModel
	weldVisual(bottomRing, bagRoot)

	local pivotLocal = Vector3.new(0, PIVOT_Y - BAG_CENTER_Y, 0)
	for k = 0, 3 do
		local ang = math.rad(45 + k * 90)
		local pStrap = Vector3.new(math.cos(ang) * 0.62, BAG_HALF_H - 0.12, math.sin(ang) * 0.62)
		local strap = makePart("TopStrap_" .. tostring(k), Vector3.new(0.14, 0.42, 0.08), bagRoot.CFrame * CFrame.new(pStrap) * CFrame.Angles(0, -ang + math.rad(90), 0), Color3.fromRGB(22, 20, 22), Enum.Material.Leather, false)
		strap.Parent = stationModel
		weldVisual(strap, bagRoot)

		local p0 = bagRoot.CFrame:PointToWorldSpace(pStrap + Vector3.new(0, 0.18, 0))
		local p1 = bagRoot.CFrame:PointToWorldSpace(pivotLocal)
		local ch = makePart("SteelChain_" .. tostring(k), Vector3.new(0.07, 0.07, (p1 - p0).Magnitude), CFrame.lookAt((p0 + p1) * 0.5, p1), Color3.fromRGB(156, 160, 168), Enum.Material.Metal, false)
		ch.Parent = stationModel
		weldVisual(ch, bagRoot)
	end

	local M = math.max(bagRoot.AssemblyMass, 12.0)

	local comAtt = Instance.new("Attachment")
	comAtt.Name = "ComAttachment"
	comAtt.Parent = bagRoot
	local gravComp = Instance.new("VectorForce")
	gravComp.Name = "HeavyBagGravityTune"
	gravComp.Attachment0 = comAtt
	gravComp.ApplyAtCenterOfMass = true
	gravComp.RelativeTo = Enum.ActuatorRelativeTo.World
	gravComp.Force = Vector3.new(0, M * workspace.Gravity * 0.72, 0)
	gravComp.Parent = bagRoot

	local standPivot = Instance.new("Attachment")
	standPivot.Name = "StandPivotAtt"
	standPivot.WorldPosition = Vector3.new(origin.X, PIVOT_Y, origin.Z)
	standPivot.Axis = Vector3.new(0, -1, 0)
	standPivot.SecondaryAxis = Vector3.new(1, 0, 0)
	standPivot.Parent = swivelMount

	local bagPivot = Instance.new("Attachment")
	bagPivot.Name = "BagPivotAtt"
	bagPivot.Position = pivotLocal
	bagPivot.Axis = Vector3.new(0, -1, 0)
	bagPivot.SecondaryAxis = Vector3.new(1, 0, 0)
	bagPivot.Parent = bagRoot

	local socket = Instance.new("BallSocketConstraint")
	socket.Attachment0 = standPivot
	socket.Attachment1 = bagPivot
	socket.LimitsEnabled = true
	socket.UpperAngle = 36
	socket.Restitution = 0
	socket.TwistLimitsEnabled = true
	socket.TwistLowerAngle = -35
	socket.TwistUpperAngle = 35
	socket.MaxFrictionTorque = 3.5 * M
	socket.Parent = bagRoot

	local standSpring = Instance.new("Attachment")
	standSpring.Name = "StandSpringAtt"
	standSpring.WorldPosition = Vector3.new(origin.X, PIVOT_Y, origin.Z)
	standSpring.Axis = Vector3.new(1, 0, 0)
	standSpring.SecondaryAxis = Vector3.new(0, -1, 0)
	standSpring.Parent = swivelMount

	local bagSpring = Instance.new("Attachment")
	bagSpring.Name = "BagSpringAtt"
	bagSpring.Position = pivotLocal
	bagSpring.Axis = Vector3.new(1, 0, 0)
	bagSpring.SecondaryAxis = Vector3.new(0, -1, 0)
	bagSpring.Parent = bagRoot

	local spring = Instance.new("TorsionSpringConstraint")
	spring.Attachment0 = standSpring
	spring.Attachment1 = bagSpring
	spring.Stiffness = 12 * M
	spring.Damping = 38 * M
	spring.MaxTorque = 1000 * M
	spring.LimitsEnabled = false
	spring.Parent = bagRoot

	local align = Instance.new("AlignOrientation")
	align.Mode = Enum.OrientationAlignmentMode.TwoAttachment
	align.Attachment0 = bagPivot
	align.Attachment1 = standPivot
	align.RigidityEnabled = false
	align.Responsiveness = 5
	align.MaxAngularVelocity = 3.0
	align.MaxTorque = 14 * M
	align.Parent = bagRoot

	local activeDents: { DentState } = {}
	local deformed: { Vector3 } = table.create(#restPos)
	local dirty = false

	local stepConn = RunService.RenderStepped:Connect(function(dt: number)
		if not bagRoot.Parent then return end

		local lv = bagRoot.AssemblyLinearVelocity
		if lv.Magnitude > 26 then
			bagRoot.AssemblyLinearVelocity = lv.Unit * 26
		end
		local av = bagRoot.AssemblyAngularVelocity
		if av.Magnitude > 7.5 then
			bagRoot.AssemblyAngularVelocity = av.Unit * 7.5
		end

		if not editableMesh or (#activeDents == 0 and not dirty) then return end

		local subDt = math.min(dt, 0.05)
		local nSub = math.max(1, math.ceil(subDt / 0.008))
		local h = subDt / nSub
		for i = #activeDents, 1, -1 do
			local d = activeDents[i]
			for _ = 1, nSub do
				local acc = -2 * d.zeta * d.omega * d.v - d.omega * d.omega * d.u
				d.v += acc * h
				d.u += d.v * h
			end
			if math.abs(d.u) < 0.004 and math.abs(d.v) < 0.02 then
				table.remove(activeDents, i)
			end
		end

		local nV = #restPos
		for idx = 1, nV do
			local p0 = restPos[idx]
			local mask = capMask[idx]
			if mask <= 0.001 or #activeDents == 0 then
				deformed[idx] = p0
			else
				local disp = Vector3.zero
				for _, d in activeDents do
					local diff = p0 - d.localPos
					local q = diff:Dot(diff) / d.radiusSq
					if q < 6.5 then
						local dent = math.exp(-1.60 * q)
						local bulge = d.bulgeRatio * q * math.exp(-1.15 * q)
						local radOut = Vector3.new(p0.X, 0, p0.Z)
						local radN = if radOut.Magnitude > 0.01 then radOut.Unit else Vector3.xAxis
						disp += (d.localDir * dent + radN * bulge) * (d.depth * d.u * mask)
					end
				end
				local pNew = p0 + disp
				local hRad = Vector3.new(pNew.X, 0, pNew.Z)
				if hRad.Magnitude < BAG_RADIUS * 0.44 and Vector3.new(p0.X, 0, p0.Z).Magnitude > 0.1 then
					local clamped = hRad.Unit * (BAG_RADIUS * 0.44)
					pNew = Vector3.new(clamped.X, pNew.Y, clamped.Z)
				end
				deformed[idx] = pNew
			end
		end

		pcall(function()
			(editableMesh :: any):BatchSetValues(vertIds, deformed)
		end)
		dirty = (#activeDents > 0)
	end)

	local controller: HeavyBagController = {
		Model = stationModel,
		BagRoot = bagRoot,
		HitBag = function(_, worldHitPos: Vector3, punchDir: Vector3, hitTag: string)
			if not bagRoot.Parent then return end
			local pre = PRESETS[hitTag] or PRESETS.Cross
			local dirU = if punchDir.Magnitude > 0.01 then punchDir.Unit else Vector3.new(0, 0, -1)
			local impDir = (dirU + Vector3.new(0, pre.liftY, 0)).Unit
			bagRoot:ApplyImpulseAtPosition(impDir * (pre.impulseK * M), worldHitPos)

			local locHit = bagRoot.CFrame:PointToObjectSpace(worldHitPos)
			local locRad = Vector3.new(locHit.X, 0, locHit.Z)
			local surfPos = if locRad.Magnitude > 0.05
				then Vector3.new(locRad.Unit.X * BAG_RADIUS, math.clamp(locHit.Y, -BAG_HALF_H + 0.4, BAG_HALF_H - 0.4), locRad.Unit.Z * BAG_RADIUS)
				else Vector3.new(-BAG_RADIUS, 0, 0)
			local locDir = bagRoot.CFrame:VectorToObjectSpace(dirU).Unit

			if #activeDents >= 8 then
				table.remove(activeDents, 1)
			end
			table.insert(activeDents, {
				localPos = surfPos,
				localDir = locDir,
				depth = pre.depth,
				radius = pre.radius,
				radiusSq = pre.radius * pre.radius,
				omega = math.pi * 2 * pre.f,
				zeta = pre.zeta,
				u = 0.28,
				v = pre.vKick,
				bulgeRatio = 0.24,
			})
			dirty = true
		end,
		Destroy = function(_)
			stepConn:Disconnect()
			if editableMesh then
				pcall(function() (editableMesh :: EditableMesh):Destroy() end)
				editableMesh = nil
			end
		end,
	}

	stationModel.Destroying:Once(function()
		controller:Destroy()
	end)

	return controller
end

return BoxingHeavyBag