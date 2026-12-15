--!nocheck
-- SkitKit.Cast :: builds the R6 cast from a short spec, or adopts an existing rig model.
--
-- Cast.build("Kid", {
--   skin = Color3, shirt = Color3, pants = Color3,
--   torsoDecal = "rbxassetid://..",          front-of-torso print (hoodie zip, muscles, tie); backDecal too
--   armsDecal = "rbxassetid://..",           print on all four sides of both arms (stripes)
--   sleeves = false, hands = true,           bare arms / skin-coloured hand blocks
--   hair = 63690008, hairColor = Color3,     any catalog hair/hat id; colour clears its texture
--   cap = { kind = "beanie" | "cap" | "bun", color = Color3 },   part-built headwear
--   hats = { id, ... },
--   scale = 1, build = "normal" | "big",     big = Dad: wide chest, thick arms
--   face = "neutral",
-- })
-- Cast.adopt(model) uses his own rig (any R6 model, custom meshes fine) as-is.

local InsertService = game:GetService("InsertService")
local Faces = require(script.Parent.Faces)
local V = Vector3.new

local Cast = {}

local STD = {
	-- rotation parts of the standard R6 joints (positions are computed from part sizes)
	root = CFrame.fromMatrix(Vector3.zero, V(-1, 0, 0), V(0, 0, 1), V(0, 1, 0)),
	neck = CFrame.fromMatrix(Vector3.zero, V(-1, 0, 0), V(0, 0, 1), V(0, 1, 0)),
	rs = CFrame.fromMatrix(Vector3.zero, V(0, 0, -1), V(0, 1, 0), V(1, 0, 0)),
	ls = CFrame.fromMatrix(Vector3.zero, V(0, 0, 1), V(0, 1, 0), V(-1, 0, 0)),
}

local function mkPart(name, size, color, parent)
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Color = color
	p.Material = Enum.Material.SmoothPlastic
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Anchored = true
	p.CanCollide = false
	p.Parent = parent
	return p
end

local function motor(name, p0, p1, c0, c1)
	local m = Instance.new("Motor6D")
	m.Name = name
	m.Part0 = p0
	m.Part1 = p1
	m.C0 = c0
	m.C1 = c1
	m.Parent = p0
	return m
end

local function attachAccessory(model, head, id, color)
	local ok, asset = pcall(function()
		return InsertService:LoadAsset(id)
	end)
	if not ok then
		warn("SkitKit.Cast: could not load accessory " .. tostring(id) .. ": " .. tostring(asset))
		return nil
	end
	local acc = asset:FindFirstChildWhichIsA("Accessory", true)
	if not acc then
		asset:Destroy()
		return nil
	end
	acc.Parent = model
	asset:Destroy()
	local handle = acc:FindFirstChild("Handle")
	local hAtt = handle and handle:FindFirstChildWhichIsA("Attachment")
	local target = hAtt and head:FindFirstChild(hAtt.Name)
	if handle then
		if target then
			handle.CFrame = head.CFrame * target.CFrame * hAtt.CFrame:Inverse()
		else
			handle.CFrame = head.CFrame * CFrame.new(0, 0.6, 0)
		end
		local w = Instance.new("WeldConstraint")
		w.Part0 = head
		w.Part1 = handle
		w.Parent = handle
		handle.Anchored = true
		handle.CanCollide = false
		if color then
			local mesh = handle:FindFirstChildWhichIsA("SpecialMesh")
			if mesh then
				mesh.TextureId = ""
				mesh.VertexColor = V(1, 1, 1)
			end
			if handle:IsA("MeshPart") then
				handle.TextureID = ""
			end
			handle.Color = color
		end
	end
	return acc
end

function Cast.build(name, spec, parent)
	spec = spec or {}
	local big = spec.build == "big"
	local skin = spec.skin or Color3.fromRGB(245, 205, 160)
	local shirt = spec.shirt or Color3.fromRGB(30, 30, 34)
	local pants = spec.pants or Color3.fromRGB(30, 30, 34)

	-- sizes: standard R6, or the "big" build (Dad): wide chest, thick arms, short-ish legs
	local T = big and V(3.2, 2.5, 1.6) or V(2, 2, 1)
	local A = big and V(1.55, 2.45, 1.55) or V(1, 2, 1)
	local L = big and V(1.45, 2.1, 1.4) or V(1, 2, 1)
	local H = V(2, 1, 1)

	local m = Instance.new("Model")
	m.Name = name
	local hrp = mkPart("HumanoidRootPart", V(T.X, T.Y, 1), skin, m)
	hrp.Transparency = 1
	local torso = mkPart("Torso", T, shirt, m)
	local head = mkPart("Head", H, skin, m)
	local hm = Instance.new("SpecialMesh")
	hm.MeshType = Enum.MeshType.Head
	hm.Scale = V(1.25, 1.25, 1.25)
	hm.Parent = head
	local ra = mkPart("Right Arm", A, spec.sleeves == false and skin or (spec.arms or shirt), m)
	local la = mkPart("Left Arm", A, spec.sleeves == false and skin or (spec.arms or shirt), m)
	local rl = mkPart("Right Leg", L, pants, m)
	local ll = mkPart("Left Leg", L, pants, m)
	if spec.hands then
		-- skin-coloured hand blocks glued to the arm ends (short sleeves look)
		for _, arm in { ra, la } do
			local hand = mkPart(arm.Name .. "Hand", V(A.X + 0.02, 0.55, A.Z + 0.02), skin, m)
			hand.CFrame = arm.CFrame * CFrame.new(0, -A.Y / 2 + 0.27, 0)
			local w = Instance.new("WeldConstraint")
			w.Part0, w.Part1 = arm, hand
			w.Parent = hand
		end
	end

	local hum = Instance.new("Humanoid")
	hum.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None
	hum.HealthDisplayType = Enum.HumanoidHealthDisplayType.AlwaysOff
	hum.RequiresNeck = false
	hum.Parent = m

	-- standard attachment names so catalog hair/hats find their place
	local function att(p, n, cf)
		local a = Instance.new("Attachment")
		a.Name = n
		a.CFrame = cf
		a.Parent = p
	end
	att(head, "HairAttachment", CFrame.new(0, 0.6, 0))
	att(head, "HatAttachment", CFrame.new(0, 0.6, 0))
	att(head, "FaceFrontAttachment", CFrame.new(0, 0, -0.6))
	att(head, "FaceCenterAttachment", CFrame.new(0, 0, 0))

	-- joints (standard R6 orientation, positions from sizes). Pivots: neck at the top of the torso,
	-- shoulders at the torso's top edge, hips at its bottom edge.
	hrp.CFrame = CFrame.new(0, L.Y + T.Y / 2, 0)
	motor("RootJoint", hrp, torso, STD.root, STD.root)
	motor("Neck", torso, head, CFrame.new(0, T.Y / 2, 0) * STD.neck, CFrame.new(0, -H.Y / 2, 0) * STD.neck)
	local sy = T.Y / 2 - A.X / 2
	motor("Right Shoulder", torso, ra, CFrame.new(T.X / 2, sy, 0) * STD.rs, CFrame.new(-A.X / 2, A.Y / 2 - A.X / 2, 0) * STD.rs)
	motor("Left Shoulder", torso, la, CFrame.new(-T.X / 2, sy, 0) * STD.ls, CFrame.new(A.X / 2, A.Y / 2 - A.X / 2, 0) * STD.ls)
	local hx = T.X / 2 - L.X / 2
	motor("Right Hip", torso, rl, CFrame.new(hx + L.X / 2, -T.Y / 2, 0) * STD.rs, CFrame.new(L.X / 2, L.Y / 2, 0) * STD.rs)
	motor("Left Hip", torso, ll, CFrame.new(-hx - L.X / 2, -T.Y / 2, 0) * STD.ls, CFrame.new(-L.X / 2, L.Y / 2, 0) * STD.ls)
	-- place the parts where the motors say (motors don't solve in Edit mode)
	torso.CFrame = hrp.CFrame
	for _, j in m:GetDescendants() do
		if j:IsA("Motor6D") and j.Name ~= "RootJoint" then
			j.Part1.CFrame = j.Part0.CFrame * j.C0 * j.C1:Inverse()
		end
	end
	if spec.hands then
		for _, n in { "Right Arm", "Left Arm" } do
			local arm = m[n]
			m[n .. "Hand"].CFrame = arm.CFrame * CFrame.new(0, -A.Y / 2 + 0.27, 0)
		end
	end

	if spec.torsoDecal then
		local d = Instance.new("Decal")
		d.Name = "Print"
		d.Face = Enum.NormalId.Front
		d.Texture = spec.torsoDecal
		d.Parent = torso
	end
	if spec.backDecal then
		local d = Instance.new("Decal")
		d.Name = "PrintBack"
		d.Face = Enum.NormalId.Back
		d.Texture = spec.backDecal
		d.Parent = torso
	end

	local fd = Faces.decal(head)
	fd.Texture = Faces.IDS[spec.face or "neutral"] or ""

	if spec.armsDecal then
		for _, arm in { ra, la } do
			for _, face in { Enum.NormalId.Front, Enum.NormalId.Back, Enum.NormalId.Left, Enum.NormalId.Right } do
				local d = Instance.new("Decal")
				d.Face = face
				d.Texture = spec.armsDecal
				d.Parent = arm
			end
		end
	end

	if spec.hair then
		attachAccessory(m, head, spec.hair, spec.hairColor)
	end
	-- simple part-built headwear (welded to the head; Rig.bind turns the weld into SK_Core data)
	local function glue(p)
		p.Anchored = true
		p.CanCollide = false
		local w = Instance.new("WeldConstraint")
		w.Part0, w.Part1 = head, p
		w.Parent = p
		return p
	end
	if spec.cap then
		local c = spec.cap
		local col = c.color or Color3.fromRGB(30, 30, 30)
		local hc = head.CFrame
		if c.kind == "beanie" then
			local dome = mkPart("Beanie", V(1.42, 0.95, 1.42), col, m)
			dome.Shape = Enum.PartType.Ball
			dome.Material = Enum.Material.Fabric
			dome.CFrame = hc * CFrame.new(0, 0.42, 0.02)
			glue(dome)
			local rim = mkPart("BeanieRim", V(0.32, 1.44, 1.44), col:Lerp(Color3.new(0, 0, 0), 0.25), m)
			rim.Shape = Enum.PartType.Cylinder
			rim.Material = Enum.Material.Fabric
			rim.CFrame = hc * CFrame.new(0, 0.3, 0.02) * CFrame.Angles(0, 0, math.pi / 2)
			glue(rim)
		elseif c.kind == "cap" then
			local dome = mkPart("Cap", V(1.36, 0.8, 1.36), col, m)
			dome.Shape = Enum.PartType.Ball
			dome.CFrame = hc * CFrame.new(0, 0.5, 0.03)
			glue(dome)
			local brim = mkPart("Brim", V(1.0, 0.08, 0.75), col, m)
			brim.CFrame = hc * CFrame.new(0, 0.38, -0.72)
			glue(brim)
		elseif c.kind == "bun" then
			local bun = mkPart("Bun", V(0.75, 0.75, 0.75), col, m)
			bun.Shape = Enum.PartType.Ball
			bun.Material = Enum.Material.Fabric
			bun.CFrame = hc * CFrame.new(0, 0.82, 0.25)
			glue(bun)
		end
	end
	for _, id in spec.hats or {} do
		attachAccessory(m, head, id, nil)
	end

	if spec.scale and spec.scale ~= 1 then
		m:ScaleTo(spec.scale)
	end
	m.Parent = parent
	return m
end

function Cast.adopt(model, parent)
	local m = model:Clone()
	m.Parent = parent
	return m
end

return Cast
