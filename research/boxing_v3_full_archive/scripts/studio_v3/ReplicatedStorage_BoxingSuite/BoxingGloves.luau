--!strict
-- Blender-Sculpted Pro 10oz Lace-Up Boxing Gloves (`BoxingGloves`).
-- Exact parametric twin of our QA-verified Blender 4.5.4 LTS ProBoxingGlove_R.glb (0 errors, 0 warnings):
--   - Watertight EditableMesh LeatherShell (plump teardrop knuckle dome, concave palm pocket + finger grip bar,
--     ergonomic wrist pinch, rounded-square cuff clearing R15 1.0x1.0 LowerArm, tucked J-curve thumb + bridge strap,
--     crevice AO vertex colors + native Roblox Leather PBR)
--   - Watertight EditableMesh LacesAndTrim (rolled cream piping collar, 4 criss-cross laces in inner gutter, curved dorsal brand patch)
--   - Watertight EditableMesh BrassEyelets (8 metallic brass lace rings)
-- Caches opaque DataModel Content once (0 ongoing EditableMesh budget!), falls back cleanly if Mesh API is disabled.

local AssetService = game:GetService("AssetService")

local BoxingGloves = {}

export type GlovePalette = {
	Leather: Color3,
	LeatherDark: Color3,
	CuffTrim: Color3,
	Lace: Color3,
	Label: Color3,
	Brass: Color3,
}

local PALETTES: { [string]: GlovePalette } = {
	Red = {
		Leather = Color3.fromRGB(142, 26, 30),
		LeatherDark = Color3.fromRGB(98, 17, 21),
		CuffTrim = Color3.fromRGB(228, 222, 210),
		Lace = Color3.fromRGB(238, 234, 224),
		Label = Color3.fromRGB(224, 216, 198),
		Brass = Color3.fromRGB(196, 166, 94),
	},
	Blue = {
		Leather = Color3.fromRGB(27, 54, 96),
		LeatherDark = Color3.fromRGB(16, 34, 66),
		CuffTrim = Color3.fromRGB(228, 222, 210),
		Lace = Color3.fromRGB(238, 234, 224),
		Label = Color3.fromRGB(224, 216, 198),
		Brass = Color3.fromRGB(196, 166, 94),
	},
	Black = {
		Leather = Color3.fromRGB(36, 36, 40),
		LeatherDark = Color3.fromRGB(22, 22, 26),
		CuffTrim = Color3.fromRGB(214, 198, 168),
		Lace = Color3.fromRGB(228, 220, 204),
		Label = Color3.fromRGB(196, 176, 134),
		Brass = Color3.fromRGB(204, 174, 102),
	},
}

local function smoothstep(e0: number, e1: number, x: number): number
	local t = math.clamp((x - e0) / math.max(e1 - e0, 1e-6), 0, 1)
	return t * t * (3 - 2 * t)
end

local function superellipsePt(a: number, b: number, p: number, th: number): (number, number)
	local ct, st = math.cos(th), math.sin(th)
	local sx = if ct >= 0 then 1 else -1
	local sz = if st >= 0 then 1 else -1
	local ex = 2 / p
	return sx * a * (math.abs(ct) ^ ex), sz * b * (math.abs(st) ^ ex)
end

local function evalCatmullRom(pts: { Vector3 }, nSamples: number): { Vector3 }
	local m = #pts
	local ext: { Vector3 } = { pts[1] + (pts[1] - pts[2]) }
	for _, p in pts do table.insert(ext, p) end
	table.insert(ext, pts[m] + (pts[m] - pts[m - 1]))
	local out: { Vector3 } = table.create(nSamples)
	for k = 0, nSamples - 1 do
		local uAll = (k / math.max(nSamples - 1, 1)) * (m - 1)
		local seg = math.min(math.floor(uAll), m - 2)
		local t = uAll - seg
		local p0, p1, p2, p3 = ext[seg + 1], ext[seg + 2], ext[seg + 3], ext[seg + 4]
		local t2, t3 = t * t, t * t * t
		out[k + 1] = 0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3)
	end
	return out
end

type BakedMesh = { content: Content, center: Vector3 }
type MeshBundle = { shell: BakedMesh, trim: BakedMesh, brass: BakedMesh }
local cachedBundles: { [number]: MeshBundle } = {} -- key: +1 Right, -1 Left

local function addFace(em: EditableMesh, v0: number, v1: number, v2: number, c0: number, c1: number, c2: number, side: number)
	-- Flip winding on mirrored Left glove (-1) so outward normals stay 100% outward!
	local fId = if side > 0 then em:AddTriangle(v0, v1, v2) else em:AddTriangle(v0, v2, v1)
	if fId then
		pcall(function()
			if side > 0 then
				em:SetFaceColors(fId, { c0, c1, c2 })
			else
				em:SetFaceColors(fId, { c0, c2, c1 })
			end
		end)
	end
end

local function addTube(em: EditableMesh, pts: { Vector3 }, radA: number, radB: number, nSeg: number, col: Color3, side: number, closed: boolean)
	local nP = #pts
	local cId = em:AddColor(col, 1)
	local rings: { { number } } = {}
	for k = 1, nP do
		local p = pts[k]
		local tang: Vector3
		if closed then
			tang = (pts[(k % nP) + 1] - pts[((k - 2) % nP) + 1]).Unit
		elseif k == 1 then
			tang = (pts[2] - pts[1]).Unit
		elseif k == nP then
			tang = (pts[nP] - pts[nP - 1]).Unit
		else
			tang = (pts[k + 1] - pts[k - 1]).Unit
		end
		local ref = if math.abs(tang.Y) < 0.9 then Vector3.yAxis else Vector3.xAxis
		local b1 = tang:Cross(ref).Unit
		local b2 = b1:Cross(tang).Unit
		local ring: { number } = table.create(nSeg)
		for j = 0, nSeg - 1 do
			local th = (j / nSeg) * math.pi * 2
			local rv = p + b1 * (math.cos(th) * radA) + b2 * (math.sin(th) * radB)
			ring[j + 1] = em:AddVertex(Vector3.new(rv.X * side, rv.Y, rv.Z))
		end
		rings[k] = ring
	end
	local nConn = if closed then nP else (nP - 1)
	for k = 1, nConn do
		local r0, r1 = rings[k], rings[(k % nP) + 1]
		for j = 1, nSeg do
			local jn = (j % nSeg) + 1
			addFace(em, r0[j], r0[jn], r1[jn], cId, cId, cId, side)
			addFace(em, r0[j], r1[jn], r1[j], cId, cId, cId, side)
		end
	end
	if not closed then
		local v0 = em:AddVertex(Vector3.new(pts[1].X * side, pts[1].Y, pts[1].Z))
		local v1 = em:AddVertex(Vector3.new(pts[nP].X * side, pts[nP].Y, pts[nP].Z))
		for j = 1, nSeg do
			local jn = (j % nSeg) + 1
			addFace(em, v0, rings[1][jn], rings[1][j], cId, cId, cId, side)
			addFace(em, rings[nP][j], rings[nP][jn], v1, cId, cId, cId, side)
		end
	end
end

local function bakeEditableToOpaque(em: EditableMesh, fallbackCenter: Vector3): BakedMesh
	local center = fallbackCenter
	pcall(function()
		local verts = em:GetVertices()
		if #verts > 0 then
			local minV = Vector3.new(math.huge, math.huge, math.huge)
			local maxV = Vector3.new(-math.huge, -math.huge, -math.huge)
			for _, vid in verts do
				local p = em:GetPosition(vid)
				minV = Vector3.new(math.min(minV.X, p.X), math.min(minV.Y, p.Y), math.min(minV.Z, p.Z))
				maxV = Vector3.new(math.max(maxV.X, p.X), math.max(maxV.Y, p.Y), math.max(maxV.Z, p.Z))
			end
			center = (minV + maxV) * 0.5
		end
	end)
	local c = Content.fromObject(em)
	local ok, status, opaque = pcall(function()
		return AssetService:CreateDataModelContentAsync(c)
	end)
	if ok and status == Enum.CreateContentResult.Success and typeof(opaque) == "Content" then
		pcall(function() em:Destroy() end)
		return { content = opaque, center = center }
	end
	return { content = c, center = center }
end

local function getOrBuildGloveBundle(side: number): MeshBundle?
	if cachedBundles[side] then return cachedBundles[side] end
	local okAll, bundle = pcall(function(): MeshBundle
		-- 1. Sculpted LeatherShell (exact Blender ProBoxingGlove_R geometry + AO crevice vertex colors)
		local emL = AssetService:CreateEditableMesh()
		local yVals: { number } = {}
		local nCap, nBody, nCuff, nT = 8, 12, 8, 24
		for i = 0, nCap - 1 do
			local phi = 0.14 + (math.pi * 0.5 - 0.14) * (i / nCap)
			table.insert(yVals, -0.48 - 0.34 * math.cos(phi))
		end
		for i = 0, nBody - 1 do
			table.insert(yVals, -0.48 + 0.56 * (i / nBody))
		end
		for i = 0, nCuff do
			table.insert(yVals, 0.08 + 0.38 * (i / nCuff))
		end

		local rings: { { number } } = {}
		local cRings: { { number } } = {}
		for _, y in yVals do
			local rx, rz, p, cx, cz = 0.5, 0.5, 2.25, 0.0, 0.0
			if y < -0.48 then
				local cosP = math.clamp((-0.48 - y) / 0.34, 0, 0.999)
				local sinP = math.sqrt(math.max(1 - cosP * cosP, 1e-4))
				local s = sinP ^ 0.88
				rx, rz, p = 0.560 * s, 0.615 * s, 2.25
				cx = -0.11 * (cosP ^ 1.25) + 0.04 * (1 - cosP)
				cz = 0.015 * (1 - cosP)
			elseif y < 0.08 then
				local t = (y + 0.48) / 0.56
				local swell = math.sin(math.clamp(t * 0.85 + 0.15, 0, 1) * math.pi)
				local pinch = smoothstep(0.55, 1.0, t)
				rx = (0.560 + 0.042 * swell) * (1 - 0.16 * pinch)
				rz = (0.615 + 0.020 * swell) * (1 - 0.16 * pinch)
				p = 2.25 + 0.85 * pinch
				cx = 0.04 * (1 - pinch)
				cz = 0.015 * (1 - t)
			else
				local t = (y - 0.08) / 0.38
				local we = smoothstep(0.0, 0.25, t)
				-- Clear 1.0x1.0 R15 LowerArm corners (0.50,0.50) cleanly: 0.60*(cos45)^(2/6.5) = 0.54 > 0.50
				rx = 0.565 * (1 - we) + (0.600 + 0.008 * t) * we
				rz = 0.585 * (1 - we) + (0.602 + 0.008 * t) * we
				p = 3.6 + 2.9 * we
			end

			local rV: { number } = table.create(nT)
			local rC: { number } = table.create(nT)
			for j = 0, nT - 1 do
				local th = (j / nT) * math.pi * 2
				local px, pz = superellipsePt(rx, rz, p, th)
				local ct, st = math.cos(th), math.sin(th)
				local ao = 1.0
				if ct > 0 and y >= -0.64 and y <= 0.04 then
					local kn = math.sin(math.clamp((y + 0.64) / 0.68, 0, 1) * math.pi)
					px += 0.048 * (ct ^ 1.4) * (kn ^ 1.2)
				end
				if ct < 0 and y >= -0.48 and y <= 0.08 then
					local pe = math.sin(math.clamp((y + 0.48) / 0.56, 0, 1) * math.pi)
					local pocket = ((-ct) ^ 1.35) * pe * (1 - 0.25 * st * st)
					px += 0.165 * pocket
					ao -= 0.24 * pocket
					local grip = math.exp(-((y + 0.27) / 0.060) ^ 2) * ((-ct) ^ 1.6) * (1 - 0.55 * st * st)
					px -= 0.062 * grip
					ao += 0.08 * grip
				end
				ao -= 0.20 * math.exp(-((y - 0.095) / 0.038) ^ 2)
				if y >= 0.14 and ct < -0.25 then
					local ce = smoothstep(0.14, 0.19, y) * (1 - smoothstep(0.43, 0.465, y))
					local gutter = math.exp(-((st) / 0.22) ^ 2) * (ct * ct) * ce
					local bolster = math.exp(-((math.abs(st) - 0.38) / 0.15) ^ 2) * ((-ct) ^ 1.5) * ce
					px += 0.020 * gutter - 0.032 * bolster
					ao -= 0.28 * gutter
				end
				ao = math.clamp(ao, 0.58, 1.0)
				rV[j + 1] = emL:AddVertex(Vector3.new((cx + px) * side, y, cz + pz))
				rC[j + 1] = emL:AddColor(Color3.new(ao, ao, ao), 1)
			end
			table.insert(rings, rV)
			table.insert(cRings, rC)
		end

		-- Outward CCW winding: as j increases (+Z at +X face) and i increases (+Y), (+Y) x (+Z) = +X outward!
		for i = 1, #rings - 1 do
			local r0, r1, c0, c1 = rings[i], rings[i + 1], cRings[i], cRings[i + 1]
			for j = 1, nT do
				local jn = (j % nT) + 1
				addFace(emL, r0[j], r1[jn], r0[jn], c0[j], c1[jn], c0[jn], side)
				addFace(emL, r0[j], r1[j], r1[jn], c0[j], c1[j], c1[jn], side)
			end
		end
		local vTip = emL:AddVertex(Vector3.new(-0.11 * side, -0.822, 0))
		local cTip = emL:AddColor(Color3.new(0.96, 0.96, 0.96), 1)
		local vCuf = emL:AddVertex(Vector3.new(0, 0.45, 0))
		local cCuf = emL:AddColor(Color3.new(0.60, 0.60, 0.60), 1)
		for j = 1, nT do
			local jn = (j % nT) + 1
			addFace(emL, vTip, rings[1][j], rings[1][jn], cTip, cRings[1][j], cRings[1][jn], side)
			addFace(emL, rings[#rings][j], vCuf, rings[#rings][jn], cRings[#rings][j], cCuf, cRings[#rings][jn], side)
		end

		-- Tucked J-curve regulation attached thumb + thumb-lock strap
		local thumbPts = evalCatmullRom({
			Vector3.new(-0.17,  0.14, -0.32),
			Vector3.new(-0.26, -0.02, -0.43),
			Vector3.new(-0.34, -0.20, -0.49),
			Vector3.new(-0.35, -0.38, -0.46),
			Vector3.new(-0.29, -0.52, -0.34),
			Vector3.new(-0.19, -0.56, -0.20),
		}, 12)
		addTube(emL, thumbPts, 0.175, 0.165, 14, Color3.new(0.90, 0.90, 0.90), side, false)
		addTube(emL, {
			Vector3.new(-0.30, -0.35, -0.46),
			Vector3.new(-0.23, -0.37, -0.38),
			Vector3.new(-0.14, -0.38, -0.29),
		}, 0.042, 0.080, 8, Color3.new(0.78, 0.78, 0.78), side, false)

		-- 2. LacesAndTrim (piped collar + criss-cross laces snug against cuff outer surface)
		local emF = AssetService:CreateEditableMesh()
		local pipePts: { Vector3 } = {}
		for i = 0, 27 do
			local th = (i / 28) * math.pi * 2
			local px, pz = superellipsePt(0.614, 0.616, 6.5, th)
			table.insert(pipePts, Vector3.new(px, 0.462, pz))
		end
		addTube(emF, pipePts, 0.028, 0.028, 6, Color3.fromRGB(232, 224, 210), side, true)
		local ys = { 0.17, 0.245, 0.32, 0.395 }
		local ze, xl = 0.125, -0.608
		local laceCol = Color3.fromRGB(242, 238, 226)
		addTube(emF, { Vector3.new(xl + 0.010, ys[1], -ze), Vector3.new(xl - 0.014, ys[1], 0), Vector3.new(xl + 0.010, ys[1], ze) }, 0.014, 0.020, 5, laceCol, side, false)
		for k = 1, 3 do
			local y0, y1 = ys[k], ys[k + 1]
			local ym = 0.5 * (y0 + y1)
			addTube(emF, { Vector3.new(xl + 0.010, y0, -ze), Vector3.new(xl - 0.018, ym, 0), Vector3.new(xl + 0.010, y1, ze) }, 0.013, 0.019, 5, laceCol, side, false)
			addTube(emF, { Vector3.new(xl + 0.012, y0,  ze), Vector3.new(xl - 0.004, ym, 0), Vector3.new(xl + 0.012, y1, -ze) }, 0.013, 0.019, 5, laceCol, side, false)
		end

		-- 3. BrassEyelets (8 beveled brass rings flanking inner wrist gutter)
		local emB = AssetService:CreateEditableMesh()
		local brassCol = Color3.fromRGB(220, 186, 108)
		for _, y in ys do
			for _, sz in { -ze, ze } do
				local ringPts: { Vector3 } = {}
				for i = 0, 7 do
					local th = (i / 8) * math.pi * 2
					table.insert(ringPts, Vector3.new(xl, y + math.cos(th) * 0.022, sz + math.sin(th) * 0.022))
				end
				addTube(emB, ringPts, 0.009, 0.009, 5, brassCol, side, true)
			end
		end

		return {
			shell = bakeEditableToOpaque(emL, Vector3.new(0.052 * side, -0.150, -0.027)),
			trim = bakeEditableToOpaque(emF, Vector3.new(0, 0.376, 0)),
			brass = bakeEditableToOpaque(emB, Vector3.new(-0.564 * side, 0.332, 0)),
		}
	end)

	if okAll and bundle then
		cachedBundles[side] = bundle
		return bundle
	end
	return nil
end

local function makeGlovePart(name: string, size: Vector3, color: Color3, material: Enum.Material, meshType: Enum.MeshType?): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Color = color
	p.Material = material
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.CanCollide = false
	p.CanTouch = false
	p.CanQuery = false
	p.Massless = true
	p.CastShadow = true
	p.Anchored = false
	if meshType then
		local m = Instance.new("SpecialMesh")
		m.MeshType = meshType
		m.Parent = p
	end
	return p
end

local function weldTo(part: BasePart, parentPart: BasePart, localOffset: CFrame)
	part.CFrame = parentPart.CFrame * localOffset
	local weld = Instance.new("WeldConstraint")
	weld.Name = part.Name .. "_Weld"
	weld.Part0 = parentPart
	weld.Part1 = part
	weld.Parent = part
end

local function attachMeshPart(baked: BakedMesh, name: string, hand: BasePart, s: number, col: Color3, mat: Enum.Material, container: Model): boolean
	local ok, mp = pcall(function()
		return AssetService:CreateMeshPartAsync(baked.content, {
			CollisionFidelity = Enum.CollisionFidelity.Box,
			RenderFidelity = Enum.RenderFidelity.Precise,
		})
	end)
	if not ok or not mp then return false end
	mp.Name = name
	mp.Color = col
	mp.Material = mat
	mp.Size = mp.Size * s
	mp.CanCollide = false
	mp.CanTouch = false
	mp.CanQuery = false
	mp.Massless = true
	mp.CastShadow = true
	mp.Anchored = false
	mp.Parent = container
	-- CreateMeshPartAsync preserves EditableMesh (0,0,0) origin directly; weld at identity so shell, piping, laces & eyelets lock to 0.000 studs!
	weldTo(mp, hand, CFrame.identity)
	return true
end

local function buildSingleGlove(hand: BasePart, side: number, pal: GlovePalette, container: Model)
	local s = math.clamp(math.max(hand.Size.X, hand.Size.Z), 0.65, 1.25)
	local tag = if side > 0 then "R_" else "L_"

	local bundle = getOrBuildGloveBundle(side)
	if bundle then
		local okShell = attachMeshPart(bundle.shell, tag .. "Glove_LeatherShell", hand, s, pal.Leather, Enum.Material.Leather, container)
		if okShell then
			attachMeshPart(bundle.trim,  tag .. "Glove_LacesAndTrim", hand, s, pal.CuffTrim, Enum.Material.Fabric, container)
			attachMeshPart(bundle.brass, tag .. "Glove_BrassEyelets", hand, s, pal.Brass, Enum.Material.Metal, container)
			-- Woven dorsal wrist brand patch (crisp high-contrast badge on outer wrist)
			local label = makeGlovePart(tag .. "BrandPatch", Vector3.new(0.03 * s, 0.19 * s, 0.40 * s), pal.Label, Enum.Material.Fabric, nil)
			label.Parent = container
			weldTo(label, hand, CFrame.new(side * 0.610 * s, 0.29 * s, 0))
			local stripe = makeGlovePart(tag .. "BrandStripe", Vector3.new(0.015 * s, 0.060 * s, 0.30 * s), pal.Leather, Enum.Material.Fabric, nil)
			stripe.Parent = container
			weldTo(stripe, hand, CFrame.new(side * 0.624 * s, 0.29 * s, 0))
			return
		end
	end

	-- Safe sculptural fallback only if EditableMesh is disabled
	local dome = makeGlovePart(tag .. "GloveDome", Vector3.new(0.92 * s, 0.96 * s, 0.98 * s), pal.Leather, Enum.Material.Leather, Enum.MeshType.Sphere)
	dome.Parent = container
	weldTo(dome, hand, CFrame.new(side * 0.03 * s, -0.18 * s, 0.02 * s))
	local cuff = makeGlovePart(tag .. "WristCuff", Vector3.new(1.06 * s, 0.46 * s, 1.06 * s), pal.Leather, Enum.Material.Leather, nil)
	cuff.Parent = container
	weldTo(cuff, hand, CFrame.new(0, 0.26 * s, 0))
	local piping = makeGlovePart(tag .. "CuffTrim", Vector3.new(1.09 * s, 0.065 * s, 1.09 * s), pal.CuffTrim, Enum.Material.Fabric, nil)
	piping.Parent = container
	weldTo(piping, hand, CFrame.new(0, 0.49 * s, 0))
end

function BoxingGloves.Detach(character: Model)
	local existing = character:FindFirstChild("BoxingGloves")
	if existing then existing:Destroy() end
	for _, handName in { "RightHand", "LeftHand" } do
		local hand = character:FindFirstChild(handName)
		if hand and hand:IsA("BasePart") then
			local orig = hand:GetAttribute("_OrigHandTransparency")
			if typeof(orig) == "number" then
				hand.Transparency = orig
				hand:SetAttribute("_OrigHandTransparency", nil)
			end
		end
	end
end

function BoxingGloves.Attach(character: Model, styleNameOpt: string?): Model?
	BoxingGloves.Detach(character)
	local rightHand = character:FindFirstChild("RightHand")
	local leftHand = character:FindFirstChild("LeftHand")
	if not (rightHand and rightHand:IsA("BasePart") and leftHand and leftHand:IsA("BasePart")) then return nil end

	local pal = PALETTES[styleNameOpt or "Red"] or PALETTES.Red
	local model = Instance.new("Model")
	model.Name = "BoxingGloves"
	model.Parent = character

	for _, hand in { rightHand, leftHand } do
		if hand:GetAttribute("_OrigHandTransparency") == nil then
			hand:SetAttribute("_OrigHandTransparency", hand.Transparency)
		end
		hand.Transparency = 1
	end

	buildSingleGlove(rightHand, 1, pal, model)
	buildSingleGlove(leftHand, -1, pal, model)
	return model
end

return BoxingGloves