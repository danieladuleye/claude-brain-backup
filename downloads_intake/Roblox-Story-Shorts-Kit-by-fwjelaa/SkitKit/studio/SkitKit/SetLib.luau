--!nocheck
-- SkitKit.SetLib :: the reusable set and prop library. Every builder is idempotent: calling it again
-- rebuilds the set in its own slot. Coordinates are set-local (floor y = 0, open side +Z = camera side).
--
--   SetLib.sets.Home()            living room + kitchen corner + dining table (day)
--   SetLib.sets.Home({night=1})   same room at night (TV glow, lamp), built as "HomeNight"
--   SetLib.sets.HouseFront()      house exterior at night
--   SetLib.sets.Canada()          snowy town edge with a welcome sign
--   SetLib.sets.Ocean()           open water to the horizon, wave flecks so tracking shots read
--   SetLib.sets.City()            street crossing the frame, buildings behind
--   SetLib.sets.Jail()            cell block with bars (door is the CellDoor prop)
--   SetLib.sets.Track()           school running track, bleachers, bench, school building
--   SetLib.props.<Name>()         Slipper, Helmet, Shake, Clock, Newspaper, Snail, Bus, CellDoor

local Sets = require(script.Parent.Sets)
local U = require(script.Parent.Util)
local Fx = require(script.Parent.Fx)
local V, C = Vector3.new, Color3.fromRGB
local CF = CFrame.new
local MAT = Enum.Material

local SetLib = { sets = {}, props = {} }
local S, P = SetLib.sets, SetLib.props

local SPIRAL = "rbxassetid://111106500388672"

-- shared furniture -------------------------------------------------------------------------------
local function sofa(b, cf, color)
	color = color or C(64, 96, 170)
	b:box("SofaSeat", V(7, 1.3, 3), cf * CF(0, 0.65, 0), color, MAT.Fabric)
	b:box("SofaBack", V(7, 2.4, 0.9), cf * CF(0, 1.6, -1.05), color, MAT.Fabric)
	b:box("SofaArmL", V(0.9, 1.9, 3), cf * CF(-3.45, 0.95, 0), color:Lerp(C(0, 0, 0), 0.1), MAT.Fabric)
	b:box("SofaArmR", V(0.9, 1.9, 3), cf * CF(3.45, 0.95, 0), color:Lerp(C(0, 0, 0), 0.1), MAT.Fabric)
	b:box("Cushion1", V(2.9, 0.45, 2.4), cf * CF(-1.5, 1.5, 0.1), color:Lerp(C(255, 255, 255), 0.15), MAT.Fabric)
	b:box("Cushion2", V(2.9, 0.45, 2.4), cf * CF(1.5, 1.5, 0.1), color:Lerp(C(255, 255, 255), 0.15), MAT.Fabric)
end

local function chair(b, cf, color)
	color = color or C(150, 98, 58)
	b:box("Seat", V(1.9, 0.3, 1.9), cf * CF(0, 1.05, 0), color, MAT.Wood)
	b:box("ChairBack", V(1.9, 2.2, 0.25), cf * CF(0, 2.2, -0.85), color, MAT.Wood)
	for _, x in { -0.8, 0.8 } do
		for _, z in { -0.8, 0.8 } do
			b:box("Leg", V(0.2, 1.0, 0.2), cf * CF(x, 0.5, z), color:Lerp(C(0, 0, 0), 0.2), MAT.Wood)
		end
	end
end

local function pine(b, pos, h)
	h = h or 9
	b:cyl("Trunk", h * 0.25, 0.7, CF(pos + V(0, h * 0.12, 0)) * CFrame.Angles(0, 0, math.pi / 2), C(110, 72, 40), MAT.Wood)
	for i, k in { 1, 0.75, 0.5 } do
		local y = h * (0.25 + (i - 1) * 0.22)
		local d = h * 0.55 * k
		local p = b:ball("Needles", d, pos + V(0, y + d * 0.25, 0), C(40, 120, 70), MAT.Grass)
		p.Size = V(d, d * 0.7, d)
	end
end

local function bush(b, pos, d, color)
	local p = b:ball("Bush", d, pos + V(0, d * 0.35, 0), color or C(70, 150, 70), MAT.Grass)
	p.Size = V(d, d * 0.75, d)
end

----------------------------------------------------------------------------------------------------
function S.Home(o)
	o = o or {}
	local night = o.night
	local b = Sets.new(night and "HomeNight" or "Home", { light = night and "nightIn" or "interior" })
	local wall = C(236, 226, 204)
	b:room(30, 22, 11, { wall = wall, floor = C(176, 120, 72), fill = night and 1.1 or 0.9, fillColor = night and C(255, 214, 170) or nil })
	-- back wall: window left, TV centre-right, kitchen right
	b:window(CF(-7, 5.6, -10.6), V(7, 4.4), { curtains = C(214, 60, 50), view = night and C(25, 35, 80) or C(140, 200, 255), grass = not night })
	b:window(CF(-14.6, 5.6, -2) * CFrame.Angles(0, math.pi / 2, 0), V(6, 4.4), { curtains = C(214, 60, 50), view = night and C(25, 35, 80) or C(140, 200, 255), grass = not night })
	sofa(b, CF(-6, 0, -8.3))
	b:box("Rug", V(10, 0.06, 7), CF(-6, 0.03, -4), C(196, 84, 64), MAT.Fabric)
	-- TV
	b:box("TVStand", V(5.5, 1.6, 1.8), CF(3, 0.8, -9.9), C(92, 60, 40), MAT.Wood)
	b:box("TV", V(6.2, 3.5, 0.35), CF(3, 3.5, -10.45), C(18, 18, 20))
	local screen = b:box("Screen", V(5.8, 3.1, 0.06), CF(3, 3.5, -10.26), night and C(120, 175, 255) or C(36, 44, 58), night and MAT.Neon or MAT.Glass)
	if night then
		local l = Instance.new("SurfaceLight")
		l.Face = Enum.NormalId.Front
		l.Brightness = 1.4
		l.Range = 16
		l.Color = C(140, 180, 255)
		l.Parent = screen
	end
	-- kitchen corner
	b:box("Counter", V(5, 3, 2.6), CF(8.6, 1.5, -9.6), C(245, 245, 240))
	b:box("CounterTop", V(5.2, 0.25, 2.8), CF(8.6, 3.1, -9.6), C(60, 60, 66), MAT.Slate)
	b:box("Fridge", V(3.4, 7.2, 3), CF(12.9, 3.6, -9.4), C(242, 244, 248), MAT.SmoothPlastic)
	b:box("FridgeSeam", V(3.42, 0.08, 3.02), CF(12.9, 4.9, -9.4), C(170, 175, 185))
	b:box("FridgeHandle", V(0.2, 1.8, 0.25), CF(11.6, 5.9, -7.85), C(185, 190, 200), MAT.Metal)
	b:box("FridgeHandle2", V(0.2, 2.2, 0.25), CF(11.6, 3.2, -7.85), C(185, 190, 200), MAT.Metal)
	-- dining table (front right) with two chairs; left out at night so kitchen cameras have room
	if not night then
	b:box("TableTop", V(6, 0.3, 3.6), CF(8, 2.05, 1.2), C(160, 104, 62), MAT.Wood)
	for _, x in { 5.4, 10.6 } do
		for _, z in { -0.2, 2.6 } do
			b:box("TableLeg", V(0.3, 1.9, 0.3), CF(x, 0.95, z), C(130, 84, 50), MAT.Wood)
		end
	end
	chair(b, CF(8, 0, -0.9))
	chair(b, CF(11.9, 0, 1.2) * CFrame.Angles(0, -math.pi / 2, 0))
	b:box("Plate", V(1.4, 0.08, 1.4), CF(8, 2.24, 0.6), C(250, 250, 250))
	b:box("Plate2", V(1.4, 0.08, 1.4), CF(10.2, 2.24, 1.2), C(250, 250, 250))
	end
	-- decoration
	b:sign("HOME", V(3, 1.4), CF(-1, 7.2, -10.85), { bg = C(250, 245, 230), fg = C(214, 60, 50) })
	b:box("Frame1", V(2.2, 2.8, 0.2), CF(-12, 6, -10.85), C(60, 110, 160))
	b:box("Frame2", V(2.6, 2, 0.2), CF(8.6, 6.4, -10.85), C(230, 180, 60))
	b:cyl("Pot", 1.4, 1.6, CF(-13, 0.7, -9.2) * CFrame.Angles(0, 0, math.pi / 2), C(196, 104, 64), MAT.Slate)
	bush(b, V(-13, 1.2, -9.2), 2.6, C(70, 150, 70))
	b:box("ClockTable", V(2, 1.8, 1.6), CF(-11, 0.9, -9.4), C(92, 60, 40), MAT.Wood)
	if night then
		b:light(V(-11, 3, -8), C(255, 190, 120), 1.4, 14)
	end
	return b
end

function S.HouseFront()
	local b = Sets.new("HouseFront", { light = "night" })
	b:outdoor({ grass = C(52, 96, 56) })
	local siding = C(214, 196, 158)
	b:box("Front", V(26, 9, 1), CF(0, 4.5, -10), siding)
	b:box("SideL", V(1, 9, 14), CF(-13, 4.5, -16.5), siding)
	b:box("SideR", V(1, 9, 14), CF(13, 4.5, -16.5), siding)
	local roof = C(120, 52, 46)
	b:wedge("RoofL", V(28, 6, 8), CF(0, 12, -13.5) * CFrame.Angles(0, math.pi, 0), roof)
	b:wedge("RoofR", V(28, 6, 8), CF(0, 12, -18.5), roof)
	b:door(CF(0, 0, -9.4), { color = C(140, 60, 40) })
	for _, x in { -7.5, 7.5 } do
		b:window(CF(x, 4.6, -9.3), V(4.5, 3.6), { view = C(255, 214, 120), grass = false, frame = C(250, 250, 250) })
		b:light(V(x, 4.6, -7.6), C(255, 200, 120), 1.6, 12)
	end
	b:box("Path", V(4, 0.06, 12), CF(0, 0.03, -3), C(170, 160, 150), MAT.Slate)
	for x = -12, 12, 2 do
		if math.abs(x) > 2 then
			b:box("Fence", V(0.4, 2.2, 0.4), CF(x, 1.1, 3), C(240, 240, 240))
		end
	end
	b:box("FenceRailL", V(10, 0.3, 0.2), CF(-7, 1.7, 3), C(240, 240, 240))
	b:box("FenceRailR", V(10, 0.3, 0.2), CF(7, 1.7, 3), C(240, 240, 240))
	for _, x in { -10.5, -4.5, 4.5, 10.5 } do
		bush(b, V(x, 0, -8.6), 2.4, C(40, 100, 50))
	end
	local moon = b:ball("Moon", 26, V(-70, 90, -260), C(255, 248, 210), MAT.Neon)
	moon.CastShadow = false
	for i = 1, 60 do
		local s = b:ball("Star", 0.9 + U.hash(i, 3), V((U.hash(i, 1) - 0.5) * 520, 50 + U.hash(i, 2) * 140, -280), C(255, 255, 255), MAT.Neon)
		s.CastShadow = false
	end
	return b
end

function S.Canada()
	local b = Sets.new("Canada", { light = "day" })
	b:box("Snow", V(590, 1, 1200), CF(0, -0.5, 0), C(244, 248, 255), MAT.Snow)
	-- welcome sign
	for _, x in { -2.4, 2.4 } do
		b:box("Post", V(0.5, 5.5, 0.5), CF(4 + x, 2.75, -7), C(110, 72, 40), MAT.Wood)
	end
	b:sign("WELCOME TO<br/>CANADA 🍁", V(6.4, 3.2), CF(4, 5.1, -6.8), { bg = C(206, 36, 40), fg = C(255, 255, 255), depth = 0.35 })
	-- cabin
	b:box("Cabin", V(11, 6, 8), CF(-11, 3, -19), C(128, 82, 48), MAT.WoodPlanks)
	b:wedge("CabinRoofA", V(12.5, 3.2, 4.6), CF(-11, 7.6, -21.2), C(90, 60, 40))
	b:wedge("CabinRoofB", V(12.5, 3.2, 4.6), CF(-11, 7.6, -16.8) * CFrame.Angles(0, math.pi, 0), C(90, 60, 40))
	b:box("CabinSnow", V(12.8, 0.5, 9.4), CF(-11, 9.3, -19), C(250, 252, 255), MAT.Snow)
	b:box("CabinDoor", V(2.4, 4, 0.2), CF(-11, 2, -14.95), C(80, 50, 30), MAT.Wood)
	for i = 1, 14 do
		local x = (U.hash(i, 7) - 0.5) * 90
		local z = -14 - U.hash(i, 8) * 40
		if math.abs(x + 11) > 9 or z < -26 then
			pine(b, V(x, 0, z), 8 + U.hash(i, 9) * 7)
		end
	end
	for i = 1, 5 do
		local m = b:ball("Mountain", 160, V(-300 + i * 120, -30, -420), C(226, 232, 245), MAT.Snow)
		m.Size = V(170, 120 + i * 9, 120)
	end
	return b
end

function S.Ocean()
	local b = Sets.new("Ocean", { light = "day" })
	local water = b:box("Water", V(590, 1, 4000), CF(0, -0.5, 0), C(36, 120, 200), MAT.SmoothPlastic) -- stays inside its 600-stud slot
	water.Reflectance = 0.12
	for i = 1, 420 do
		local x = (U.hash(i, 11) - 0.5) * 700
		local z = 60 - U.hash(i, 12) * 260
		local w = b:box("Wave", V(1.6 + U.hash(i, 13) * 2, 0.06, 0.28), CF(x, 0.03, z) * CFrame.Angles(0, (U.hash(i, 14) - 0.5) * 0.5, 0), C(235, 248, 255), MAT.SmoothPlastic)
		w.CastShadow = false
	end
	local island = b:ball("Island", 80, V(-170, -14, -320), C(120, 190, 90), MAT.Grass)
	island.Size = V(120, 40, 80)
	local sand = b:ball("Sand", 80, V(-170, -16.5, -320), C(240, 220, 160), MAT.Sand)
	sand.Size = V(136, 40, 92)
	return b
end

function S.City()
	local b = Sets.new("City", { light = "day" })
	b:box("Road", V(590, 1, 16), CF(0, -0.5, 0), C(72, 74, 82), MAT.Asphalt)
	for x = -290, 290, 10 do
		b:box("Dash", V(4.5, 0.05, 0.4), CF(x, 0.01, 0), C(250, 250, 250))
	end
	b:box("WalkFar", V(590, 1.3, 7), CF(0, -0.35, -11.5), C(200, 200, 205), MAT.Concrete)
	b:box("WalkNear", V(590, 1.3, 7), CF(0, -0.35, 11.5), C(200, 200, 205), MAT.Concrete)
	b:box("Ground", V(590, 1, 400), CF(0, -0.6, -180), C(96, 170, 80), MAT.Grass)
	b:box("GroundNear", V(590, 1, 400), CF(0, -0.6, 180), C(96, 170, 80), MAT.Grass)
	local palette = { C(196, 92, 72), C(232, 214, 170), C(150, 196, 220), C(160, 214, 180), C(240, 200, 110), C(214, 170, 140) }
	for side = -1, 1, 2 do
		local x = -150
		local i = side > 0 and 50 or 0
		while x < 150 do
			i += 1
			local w = 12 + U.hash(i, 21) * 8
			local h = 14 + U.hash(i, 22) * 22
			local col = palette[(i % #palette) + 1]
			b:box("Building", V(w, h, 12), CF(x + w / 2, h / 2, 21 * side), col, MAT.SmoothPlastic)
			for wy = 3, h - 2, 4 do
				for wx = -w / 2 + 2, w / 2 - 2, 3.2 do
					local win = b:box("Win", V(1.8, 2.2, 0.15), CF(x + w / 2 + wx, wy, 14.95 * side), C(160, 210, 245), MAT.Glass)
					win.CastShadow = false
				end
			end
			x += w + 1.5
		end
	end
	for lx = -80, 80, 26 do
		b:box("LampPost", V(0.4, 9, 0.4), CF(lx, 4.5, -9.2), C(60, 64, 70), MAT.Metal)
		b:box("LampHead", V(2.2, 0.5, 0.8), CF(lx + 0.9, 9, -9.2), C(60, 64, 70), MAT.Metal)
	end
	return b
end

function S.Jail()
	local b = Sets.new("Jail", { light = "interior" })
	b:room(24, 18, 10, { wall = C(178, 180, 186), floor = C(120, 122, 128), floorMat = MAT.Concrete, wallMat = MAT.Concrete, trimColor = C(140, 142, 148) })
	-- bars along z = -2, leaving a door gap at x in [-1.6, 1.6]
	for bx = -11.6, 11.6, 0.8 do
		if math.abs(bx) > 1.7 then
			b:cyl("Bar", 9.6, 0.16, CF(bx, 4.8, -2) * CFrame.Angles(0, 0, math.pi / 2), C(40, 42, 48), MAT.Metal)
		end
	end
	b:box("RailTop", V(24, 0.4, 0.4), CF(0, 9.6, -2), C(40, 42, 48), MAT.Metal)
	b:box("RailBottom", V(24, 0.3, 0.3), CF(0, 0.15, -2), C(40, 42, 48), MAT.Metal)
	b:box("Bench", V(5, 1.2, 1.6), CF(6, 0.6, -7.5), C(110, 80, 60), MAT.Wood)
	b:window(CF(0, 7.4, -8.6), V(2.6, 1.8), { grass = false, mullion = false })
	for bx = -1, 1, 0.5 do
		b:cyl("WinBar", 1.9, 0.12, CF(bx, 7.4, -8.45) * CFrame.Angles(0, 0, math.pi / 2), C(40, 42, 48), MAT.Metal)
	end
	b:sign("JAIL", V(4.5, 1.6), CF(-7.5, 8, -1.7), { bg = C(30, 30, 34), fg = C(250, 210, 60) })
	b:sign("NO ESCAPING", V(4, 1.1), CF(7.5, 8.2, -1.7), { bg = C(200, 40, 40), fg = C(255, 255, 255) })
	return b
end

function S.Track()
	local b = Sets.new("Track", { light = "day" })
	b:outdoor({ grass = C(104, 186, 86) })
	b:box("Track", V(400, 1, 13), CF(0, -0.42, 0), C(204, 92, 62), MAT.Concrete)
	for _, z in { -6.4, -2.15, 2.15, 6.4 } do
		b:box("Lane", V(400, 0.05, 0.22), CF(0, 0.09, z), C(250, 250, 250))
	end
	-- finish line + banner
	for k = 0, 11 do
		b:box("Check", V(1, 0.06, 1.08), CF(30 + (k % 2) * 1, 0.1, -5.95 + k * 1.08), k % 2 == 0 and C(20, 20, 20) or C(250, 250, 250))
		b:box("Check2", V(1, 0.06, 1.08), CF(31 - (k % 2) * 1, 0.1, -5.95 + k * 1.08), k % 2 == 0 and C(250, 250, 250) or C(20, 20, 20))
	end
	for _, z in { -7.4, 7.4 } do
		b:box("Pole", V(0.4, 9, 0.4), CF(30.5, 4.5, z), C(240, 240, 240), MAT.Metal)
	end
	local ban = b:sign("FINISH", V(14.6, 2.2), CF(30.5, 8.2, 0) * CFrame.Angles(0, math.pi / 2, 0), { bg = C(30, 90, 200), fg = C(255, 255, 255) })
	local g2 = ban:FindFirstChildOfClass("SurfaceGui"):Clone()
	g2.Face = Enum.NormalId.Front
	g2.Parent = ban
	-- bleachers + bench
	for t = 0, 3 do
		b:box("Bleacher", V(40, 1.2, 2.4), CF(-6, 0.6 + t * 1.2, -12 - t * 2.4), C(170, 176, 186), MAT.Metal)
	end
	b:box("BenchSeat", V(6, 0.4, 1.6), CF(-14, 1.0, -8.6), C(60, 110, 200), MAT.Wood)
	b:box("BenchLegs", V(5.6, 0.8, 1.2), CF(-14, 0.4, -8.6), C(80, 80, 86), MAT.Metal)
	-- school building
	b:box("School", V(120, 20, 4), CF(0, 10, -34), C(178, 84, 64), MAT.Brick)
	for wx = -54, 54, 6 do
		for _, wy in { 6, 13 } do
			b:box("SchoolWin", V(3.4, 3.6, 0.2), CF(wx, wy, -31.9), C(170, 215, 245), MAT.Glass)
		end
	end
	b:sign("SCHOOL", V(16, 3.4), CF(0, 17.5, -31.8), { bg = C(250, 250, 245), fg = C(30, 60, 140) })
	for i = 1, 8 do
		bush(b, V(-60 + i * 15, 0, -28), 4 + U.hash(i, 4) * 2, C(60, 140, 70))
	end
	return b
end

----------------------------------------------------------------------------------------------------
-- props: built into Workspace.SkitKit.Props, pivot at a sensible grip point
----------------------------------------------------------------------------------------------------
local function propModel(name)
	local folder = workspace:FindFirstChild("SkitKit") and workspace.SkitKit:FindFirstChild("Props")
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "Props"
		folder.Parent = workspace.SkitKit
	end
	local old = folder:FindFirstChild(name)
	if old then
		old:Destroy()
	end
	local m = Instance.new("Model")
	m.Name = name
	m.Parent = folder
	return m, Sets.builder(m)
end

local function finish(m, pivotPart, upright)
	if upright then
		-- the pivot keeps the prop's built orientation: an unrotated anchor at the pivot part's centre
		-- (a rotated primary part, e.g. an upright cylinder, would otherwise tip the whole prop over)
		local anchor = Instance.new("Part")
		anchor.Name = "Pivot"
		anchor.Size = Vector3.new(0.05, 0.05, 0.05)
		anchor.Transparency = 1
		anchor.Anchored = true
		anchor.CanCollide = false
		anchor.CFrame = CFrame.new(pivotPart.Position)
		anchor.Parent = m
		pivotPart = anchor
	end
	m.PrimaryPart = pivotPart
	for _, d in m:GetDescendants() do
		if d:IsA("BasePart") then
			d.CanCollide = false
			d.CastShadow = d.Size.Magnitude > 0.6
		end
	end
	m:PivotTo(CFrame.new(0, -11000, 0))
	return m
end

function P.Slipper()
	local m, b = propModel("Slipper")
	local pink = C(255, 138, 190)
	local sole = b:box("Sole", V(0.95, 0.22, 2.1), CF(0, 0, 0), C(250, 240, 245), MAT.SmoothPlastic)
	b:box("Upper", V(1.0, 0.6, 1.0), CF(0, 0.38, -0.5), pink, MAT.Fabric)
	b:ball("Pom", 0.6, V(0, 0.75, -0.65), C(255, 200, 225), MAT.Fabric)
	b:box("Heel", V(0.95, 0.14, 1.0), CF(0, 0.16, 0.55), pink, MAT.Fabric)
	return finish(m, sole)
end

function P.Helmet() -- bike-style shell that sits above the eyes, so the face still acts
	local m, b = propModel("Helmet")
	local dome = b:ball("Dome", 1, V(0, 0, 0), C(214, 40, 44), MAT.SmoothPlastic)
	dome.Size = V(2.1, 1.3, 2.3) -- big enough to sit over a hair mesh (and funnier oversized)
	local stripe = b:ball("Stripe", 1, V(0, 0.015, 0), C(250, 250, 250), MAT.SmoothPlastic)
	stripe.Size = V(0.4, 1.32, 2.33)
	b:box("Visor", V(1.5, 0.1, 0.5), CF(0, -0.32, -1.18), C(250, 250, 250))
	return finish(m, dome)
end

function P.Shake()
	local m, b = propModel("Shake")
	local body = b:cyl("Body", 1.4, 0.7, CF(0, 0, 0) * CFrame.Angles(0, 0, math.pi / 2), C(214, 220, 232), MAT.SmoothPlastic)
	b:cyl("Cap", 0.35, 0.72, CF(0, 0.85, 0) * CFrame.Angles(0, 0, math.pi / 2), C(60, 190, 90), MAT.SmoothPlastic)
	b:cyl("Spout", 0.25, 0.25, CF(0, 1.12, 0) * CFrame.Angles(0, 0, math.pi / 2), C(60, 190, 90), MAT.SmoothPlastic)
	local label = b:box("Label", V(0.62, 0.5, 0.05), CF(0, 0, -0.36), C(250, 250, 252))
	label.Transparency = 1
	local g = Instance.new("SurfaceGui")
	g.Face = Enum.NormalId.Front
	g.PixelsPerStud = 200
	g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	g.Parent = label
	local t = Instance.new("TextLabel")
	t.Size = UDim2.fromScale(1, 1)
	t.BackgroundTransparency = 1
	t.Text = "DAD'S"
	t.TextScaled = true
	t.Font = Enum.Font.FredokaOne
	t.TextColor3 = C(214, 40, 44)
	t.Parent = g
	return finish(m, body)
end

function P.Clock()
	local m, b = propModel("Clock")
	local body = b:box("Body", V(2.2, 1.0, 0.8), CF(0, 0, 0), C(20, 20, 22))
	local face = b:box("Face", V(1.9, 0.75, 0.05), CF(0, 0, -0.42), C(10, 10, 12))
	local g = Instance.new("SurfaceGui")
	g.Face = Enum.NormalId.Front
	g.PixelsPerStud = 160
	g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	g.LightInfluence = 0
	g.Parent = face
	local t = Instance.new("TextLabel")
	t.Size = UDim2.fromScale(1, 1)
	t.BackgroundTransparency = 1
	t.Text = "3:00 AM"
	t.TextScaled = true
	t.Font = Enum.Font.Arcade
	t.TextColor3 = C(255, 50, 40)
	t.Parent = g
	return finish(m, body)
end

-- headline = { masthead, date, headline, sub }
function P.Newspaper(o)
	o = o or {}
	local m, b = propModel("Newspaper")
	local sheet = b:box("Sheet", V(6, 8, 0.05), CF(0, 0, 0), C(242, 238, 226), MAT.SmoothPlastic)
	local g = Instance.new("SurfaceGui")
	g.Face = Enum.NormalId.Front
	g.PixelsPerStud = 80
	g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	g.LightInfluence = 0.3
	g.Parent = sheet
	local function text(str, y, h, font, color, x, w)
		local t = Instance.new("TextLabel")
		t.Position = UDim2.fromScale(x or 0.05, y)
		t.Size = UDim2.fromScale(w or 0.9, h)
		t.BackgroundTransparency = 1
		t.Text = str
		t.TextScaled = true
		t.Font = font
		t.TextColor3 = color or C(20, 20, 20)
		t.Parent = g
		return t
	end
	text(o.masthead or "NEXT WEEK'S NEWS", 0.03, 0.1, Enum.Font.Fondamento)
	text(o.date or "FRIDAY, OCTOBER 31", 0.135, 0.04, Enum.Font.Garamond, C(80, 80, 80))
	local rule = Instance.new("Frame")
	rule.Position = UDim2.fromScale(0.05, 0.185)
	rule.Size = UDim2.fromScale(0.9, 0.006)
	rule.BackgroundColor3 = C(20, 20, 20)
	rule.BorderSizePixel = 0
	rule.Parent = g
	text(o.headline or "KID LANDS FROM CANADA", 0.21, 0.16, Enum.Font.GothamBlack)
	local photo = Instance.new("Frame")
	photo.Position = UDim2.fromScale(0.08, 0.41)
	photo.Size = UDim2.fromScale(0.5, 0.36)
	photo.BackgroundColor3 = o.photoBg or C(245, 205, 160)
	photo.BorderSizePixel = 0
	photo.Parent = g
	local im = Instance.new("ImageLabel")
	im.Size = UDim2.fromScale(1, 1)
	im.BackgroundTransparency = 1
	im.Image = o.photo or "rbxassetid://120297191764899"
	im.ScaleType = Enum.ScaleType.Fit
	im.Parent = photo
	local st = Instance.new("UIStroke")
	st.Thickness = 3
	st.Parent = photo
	text(o.sub or "Witnesses report a slipper.", 0.43, 0.3, Enum.Font.Garamond, C(60, 60, 60), 0.62, 0.33)
	for i = 0, 4 do
		local line = Instance.new("Frame")
		line.Position = UDim2.fromScale(0.08, 0.81 + i * 0.035)
		line.Size = UDim2.fromScale(0.84 - (i == 4 and 0.3 or 0), 0.012)
		line.BackgroundColor3 = C(150, 150, 150)
		line.BorderSizePixel = 0
		line.Parent = g
	end
	return finish(m, sheet)
end

function P.Snail(o)
	o = o or {}
	local m, b = propModel(o.name or "Snail")
	local board = b:box("Deck", V(1.3, 0.16, 3.6), CF(0, 0.55, 0), C(40, 40, 46))
	b:box("Grip", V(1.31, 0.03, 3.4), CF(0, 0.64, 0), C(230, 80, 60))
	for _, z in { -1.2, 1.2 } do
		b:box("Truck", V(1.0, 0.12, 0.25), CF(0, 0.42, z), C(170, 170, 175), MAT.Metal)
		for _, x in { -0.5, 0.5 } do
			b:cyl("Wheel", 0.24, 0.42, CF(x, 0.22, z), C(250, 210, 60))
		end
	end
	local green = C(150, 212, 110)
	b:box("Foot", V(0.9, 0.45, 2.8), CF(0, 0.88, 0.1), green, MAT.SmoothPlastic)
	b:ball("Head", 0.95, V(0, 1.45, -1.05), green, MAT.SmoothPlastic)
	b:box("Neck", V(0.8, 0.8, 0.7), CF(0, 1.05, -0.95), green, MAT.SmoothPlastic)
	for _, x in { -0.22, 0.22 } do
		b:cyl("Stalk", 0.7, 0.1, CF(x, 2.15, -1.12) * CFrame.Angles(0, 0, math.pi / 2), green)
		b:ball("Eye", 0.38, V(x, 2.55, -1.12), C(255, 255, 255))
		b:ball("Pupil", 0.18, V(x, 2.56, -1.29), C(15, 15, 15))
	end
	local shell = b:ball("Shell", 2.1, V(0, 2.0, 0.45), C(214, 140, 70), MAT.SmoothPlastic)
	shell.Size = V(1.2, 2.1, 2.1)
	for _, face in { Enum.NormalId.Left, Enum.NormalId.Right } do
		local d = Instance.new("Decal")
		d.Face = face
		d.Texture = SPIRAL
		d.Parent = shell
	end
	return finish(m, board)
end

function P.Bus()
	local m, b = propModel("Bus")
	local yellow = C(250, 196, 30)
	local body = b:box("Body", V(16, 5, 4.8), CF(0, 3.4, 0), yellow)
	b:box("Roof", V(15.6, 0.4, 4.6), CF(0, 6.05, 0), C(240, 186, 26))
	b:box("Windows", V(13, 1.7, 4.86), CF(-1, 4.6, 0), C(40, 60, 80), MAT.Glass)
	b:box("Stripe", V(16.04, 0.25, 4.86), CF(0, 3.3, 0), C(20, 20, 20))
	b:box("BumperF", V(0.4, 0.8, 4.9), CF(8.1, 1.2, 0), C(30, 30, 30))
	b:box("BumperB", V(0.4, 0.8, 4.9), CF(-8.1, 1.2, 0), C(30, 30, 30))
	b:box("Windshield", V(0.1, 2.2, 4.0), CF(8.02, 4.4, 0), C(40, 60, 80), MAT.Glass)
	for _, x in { -5, 5 } do
		for _, z in { -2.3, 2.3 } do
			b:cyl("Wheel", 0.7, 2.0, CF(x, 1.0, z) * CFrame.Angles(0, math.pi / 2, 0), C(25, 25, 28))
		end
	end
	local s = b:box("SideSign", V(7, 0.9, 0.05), CF(-1, 2.5, 2.43), yellow)
	s.Transparency = 1
	local g = Instance.new("SurfaceGui")
	g.Face = Enum.NormalId.Front
	g.Parent = s
	g.PixelsPerStud = 60
	g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	local t = Instance.new("TextLabel")
	t.Size = UDim2.fromScale(1, 1)
	t.BackgroundTransparency = 1
	t.Text = "SCHOOL BUS"
	t.TextScaled = true
	t.Font = Enum.Font.GothamBlack
	t.TextColor3 = C(20, 20, 20)
	t.Parent = g
	s.CFrame = body.CFrame * CF(-1, -0.9, 2.43) * CFrame.Angles(0, math.pi, 0)
	return finish(m, body)
end

function P.CellDoor()
	local m, b = propModel("CellDoor")
	local frame = b:box("Frame", V(3.2, 0.3, 0.3), CF(0, 4.7, 0), C(40, 42, 48), MAT.Metal)
	b:box("FrameB", V(3.2, 0.3, 0.3), CF(0, -4.6, 0), C(40, 42, 48), MAT.Metal)
	for x = -1.4, 1.4, 0.56 do
		b:cyl("Bar", 9.4, 0.16, CF(x, 0, 0) * CFrame.Angles(0, 0, math.pi / 2), C(40, 42, 48), MAT.Metal)
	end
	b:box("Lock", V(0.5, 0.8, 0.4), CF(1.2, 0, -0.1), C(200, 170, 60), MAT.Metal)
	return finish(m, frame)
end

function P.Banana(o) -- pivot at the middle; the curve opens toward +X, length along Y
	o = o or {}
	local m, b = propModel(o.name or "Banana")
	local y = C(250, 214, 60)
	local mid = b:cyl("Mid", 0.5, 0.26, CF(0, 0, 0) * CFrame.Angles(0, 0, math.pi / 2), y)
	b:cyl("Top", 0.42, 0.22, CF(0.09, 0.43, 0) * CFrame.Angles(0, 0, math.pi / 2 - 0.45), y)
	b:cyl("Bot", 0.42, 0.22, CF(0.09, -0.43, 0) * CFrame.Angles(0, 0, math.pi / 2 + 0.45), y)
	b:cyl("Stem", 0.2, 0.1, CF(0.2, 0.7, 0) * CFrame.Angles(0, 0, math.pi / 2 - 0.6), C(110, 80, 40))
	b:ball("Tip", 0.12, V(0.19, -0.68, 0), C(90, 60, 30))
	return finish(m, mid, true)
end

function P.BananaPile() -- a plate of bananas ("Dad eats 20 a day"); pivot = plate centre
	local m, b = propModel("BananaPile")
	local plate = b:cyl("Plate", 0.12, 3.2, CF(0, 0, 0) * CFrame.Angles(0, 0, math.pi / 2), C(250, 250, 250))
	local y, tipc = C(250, 214, 60), C(90, 60, 30)
	for i = 1, 14 do
		local a = i * 2.39
		local r = 0.35 + (i % 4) * 0.28
		local h = 0.16 + math.floor((i - 1) / 5) * 0.2
		local cf = CF(math.cos(a) * r, h, math.sin(a) * r) * CFrame.Angles(0, a, 0) * CFrame.Angles(0, 0, 0.25 * ((i % 3) - 1))
		b:cyl("B" .. i, 1.0, 0.24, cf, y)
		b:ball("T" .. i, 0.12, (cf * CF(0.52, 0, 0)).Position, tipc)
	end
	return finish(m, plate, true)
end

function P.PickleJar() -- pivot = jar centre (1.1 tall); the lid is its own prop so it can pop off
	local m, b = propModel("PickleJar")
	local glass = b:cyl("Glass", 1.1, 0.95, CF(0, 0, 0) * CFrame.Angles(0, 0, math.pi / 2), C(200, 235, 205), MAT.Glass)
	glass.Transparency = 0.35
	for i = 1, 4 do
		local a = i * 1.57
		b:cyl("Pickle" .. i, 0.8, 0.24, CF(math.cos(a) * 0.2, -0.08, math.sin(a) * 0.2) * CFrame.Angles(0.12 * i, 0, math.pi / 2 + 0.1 * (i - 2)), C(90, 140, 50))
	end
	b:cyl("Brine", 0.85, 0.9, CF(0, -0.1, 0) * CFrame.Angles(0, 0, math.pi / 2), C(190, 210, 120)).Transparency = 0.6
	local label = b:box("Label", V(0.5, 0.36, 0.05), CF(0, 0, 0.47), C(250, 245, 230))
	local g = Instance.new("SurfaceGui")
	g.Face = Enum.NormalId.Back
	g.PixelsPerStud = 200
	g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	g.Parent = label
	local t = Instance.new("TextLabel")
	t.Size = UDim2.fromScale(1, 1)
	t.BackgroundTransparency = 1
	t.Text = "PICKLES"
	t.TextScaled = true
	t.Font = Enum.Font.FredokaOne
	t.TextColor3 = C(40, 110, 40)
	t.Parent = g
	return finish(m, glass, true)
end

function P.JarLid()
	local m, b = propModel("JarLid")
	local lid = b:cyl("Lid", 0.18, 1.0, CF(0, 0, 0) * CFrame.Angles(0, 0, math.pi / 2), C(214, 170, 60), MAT.Metal)
	return finish(m, lid, true)
end

function P.Mirror() -- tall standing mirror; the pane is see-through so a camera can sit "in" it
	local m, b = propModel("Mirror")
	local fc = C(196, 150, 90)
	local pane = b:box("Pane", V(3.2, 5.4, 0.05), CF(0, 0, 0), C(205, 230, 255), MAT.Glass)
	pane.Transparency = 0.86
	b:box("FrameT", V(3.7, 0.25, 0.25), CF(0, 2.82, 0), fc, MAT.Wood)
	b:box("FrameB", V(3.7, 0.25, 0.25), CF(0, -2.82, 0), fc, MAT.Wood)
	b:box("FrameL", V(0.25, 5.9, 0.25), CF(-1.72, 0, 0), fc, MAT.Wood)
	b:box("FrameR", V(0.25, 5.9, 0.25), CF(1.72, 0, 0), fc, MAT.Wood)
	return finish(m, pane)
end

function P.PrincipalCar() -- a blue sedan, front toward -X, "PRINCIPAL" on its +Z side; pivot = body centre
	local m, b = propModel("PrincipalCar")
	local paint = C(40, 90, 200)
	local body = b:box("Body", V(9, 1.8, 4.2), CF(0, 0, 0), paint)
	b:box("Cabin", V(5, 1.7, 3.9), CF(0.4, 1.7, 0), paint)
	b:box("WinSide", V(4.4, 1.2, 3.95), CF(0.4, 1.75, 0), C(40, 60, 80), MAT.Glass)
	b:box("WinFront", V(0.1, 1.2, 3.4), CF(-2.12, 1.75, 0), C(40, 60, 80), MAT.Glass)
	b:box("Bumper", V(0.35, 0.6, 4.3), CF(-4.6, -0.5, 0), C(200, 200, 205), MAT.Metal)
	b:box("BumperR", V(0.35, 0.6, 4.3), CF(4.6, -0.5, 0), C(200, 200, 205), MAT.Metal)
	for _, x in { -2.9, 2.9 } do
		for _, z in { -2.05, 2.05 } do
			b:cyl("Wheel", 0.6, 1.7, CF(x, -0.9, z) * CFrame.Angles(0, math.pi / 2, 0), C(25, 25, 28))
		end
	end
	b:sign("PRINCIPAL", V(4.2, 0.8), CF(0, 0, 2.15), { bg = C(250, 250, 250), fg = C(30, 60, 140), depth = 0.1 })
	return finish(m, body)
end

function P.TowTruck() -- cab toward +X, crane boom over the rear (-X) with the hook at x = -7.2; pivot = cab
	local m, b = propModel("TowTruck")
	local orange = C(240, 140, 30)
	local cab = b:box("Cab", V(3.4, 3.4, 4.4), CF(0, 0.6, 0), orange)
	b:box("CabWin", V(0.1, 1.4, 3.8), CF(1.72, 1.4, 0), C(40, 60, 80), MAT.Glass)
	b:box("Bed", V(6.4, 1.2, 4.4), CF(-4.9, -0.5, 0), C(60, 60, 66), MAT.Metal)
	b:box("Boom", V(6.8, 0.5, 0.6), CF(-4.6, 3.2, 0) * CFrame.Angles(0, 0, -0.38), C(240, 200, 40), MAT.Metal)
	b:box("Cable", V(0.08, 2.2, 0.08), CF(-7.2, 3.1, 0), C(30, 30, 30))
	b:box("Hook", V(0.5, 0.5, 0.3), CF(-7.2, 1.9, 0), C(80, 80, 86), MAT.Metal)
	b:box("Light", V(0.8, 0.3, 0.8), CF(0, 2.45, 0), C(255, 120, 40), MAT.Neon)
	for _, x in { 1, -3.4, -6.6 } do
		for _, z in { -2.25, 2.25 } do
			b:cyl("Wheel", 0.7, 2, CF(x, -1.1, z) * CFrame.Angles(0, math.pi / 2, 0), C(25, 25, 28))
		end
	end
	return finish(m, cab)
end

function P.Wallet()
	local m, b = propModel("Wallet")
	local w = b:box("Wallet", V(0.62, 0.16, 0.46), CF(0, 0, 0), C(120, 70, 35))
	b:box("Fold", V(0.64, 0.03, 0.04), CF(0, 0, 0), C(80, 45, 20))
	b:box("Cash", V(0.5, 0.05, 0.3), CF(0.08, 0.1, 0), C(110, 190, 90))
	return finish(m, w)
end

function P.Peels() -- three banana peels on the floor; pivot = centre at floor level
	local m, b = propModel("Peels")
	local y = C(240, 200, 50)
	local base = b:box("Base", V(0.1, 0.1, 0.1), CF(0, 0, 0), y)
	base.Transparency = 1
	for i, off in { V(0, 0, 0), V(0.9, 0, 0.5), V(-0.7, 0, 0.7) } do
		local c = b:ball("Peel" .. i, 0.4, off + V(0, 0.12, 0), y)
		c.Size = V(0.45, 0.25, 0.45)
		for k = 0, 2 do
			local a = k * 2.1 + i
			local f = b:box("Flap" .. i .. k, V(0.6, 0.06, 0.2), CF(off + V(math.cos(a) * 0.35, 0.05, math.sin(a) * 0.35)) * CFrame.Angles(0, -a, 0), y)
			f.CastShadow = false
		end
	end
	return finish(m, base)
end

----------------------------------------------------------------------------------------------------
-- cast: the demo characters. Swap these specs (or adopt your own rigs) to make the channel's cast.
----------------------------------------------------------------------------------------------------
local Cast = require(script.Parent.Cast)
local HOODIE = "rbxassetid://82927616612034"
local ABS, ABS_BACK = "rbxassetid://94997503635661", "rbxassetid://106313849487093"
local STRIPES = "rbxassetid://133929750926332"
local DAD = { build = "big", skin = C(226, 172, 122), shirt = C(226, 172, 122), torsoDecal = ABS, backDecal = ABS_BACK,
	pants = C(34, 34, 38), sleeves = false, hair = 376548738, hairColor = C(196, 86, 40), face = "glare" }

SetLib.cast = {
	Kid = { skin = C(245, 210, 172), shirt = C(26, 26, 30), pants = C(26, 26, 30), torsoDecal = HOODIE, hair = 63690008, hairColor = C(22, 22, 24), face = "deadpan" },
	Dad = DAD,
	DadBig = setmetatable({ scale = 1.9 }, { __index = DAD }),
	DadHuge = setmetatable({ scale = 3.6 }, { __index = DAD }),
	Grandma = { skin = C(244, 208, 176), shirt = C(86, 140, 112), pants = C(92, 102, 132), hair = 451220849, hairColor = C(214, 214, 220), cap = { kind = "bun", color = C(214, 214, 220) }, face = "smug" },
	Cousin = { skin = C(234, 186, 146), shirt = C(222, 72, 52), pants = C(52, 72, 132), cap = { kind = "cap", color = C(40, 92, 200) }, face = "goofy" },
	Burglar = { skin = C(240, 202, 162), shirt = C(245, 245, 245), torsoDecal = STRIPES, backDecal = STRIPES, armsDecal = STRIPES, pants = C(30, 30, 34), cap = { kind = "beanie", color = C(28, 28, 30) }, face = "smug" },
	NewKid = { skin = C(244, 208, 176), shirt = C(214, 48, 48), pants = C(54, 84, 150), hair = 376548738, hairColor = C(250, 214, 80), face = "smug" },
	Bully = { skin = C(238, 196, 152), shirt = C(28, 70, 46), pants = C(70, 110, 170), cap = { kind = "cap", color = C(214, 40, 40) }, face = "smug" },
}

-- a rig converted from a .rbxm by tools/rbxm.py (SkitKit.Rigs.<module>) placed in the cast as <name>
function SetLib.adoptRig(name, moduleName, force, scale)
	local folder = workspace.SkitKit:FindFirstChild("Cast")
	local old = folder and folder:FindFirstChild(name)
	if old and not force then
		return false
	end
	if old then
		old:Destroy()
	end
	local mod = script.Parent:FindFirstChild("Rigs") and script.Parent.Rigs:FindFirstChild(moduleName)
	assert(mod, "no rig module Rigs." .. moduleName .. " (run tools/rbxm.py luau ... studio/rigs/" .. moduleName .. ".luau)")
	local m = require(mod)()
	m.Name = name
	for _, d in m:GetDescendants() do
		if d:IsA("BasePart") then
			d.Anchored = true
			d.CanCollide = false
		end
	end
	if scale and scale ~= 1 then
		m:ScaleTo(scale)
	end
	m:SetAttribute("SK_Custom", moduleName) -- buildCast never replaces a swapped-in rig
	m.Parent = folder
	return true
end

-- Swap a cast slot for a rig converted from .rbxm (tools/rbxm.py). Slots: Kid (main character),
-- Brother, Dad (+ DadBig 1.9x and DadHuge 3.6x, rebuilt from the same rig), Grandma, Cousin,
-- Burglar, NewKid, Bully, or any new name a film uses. Example: SetLib.useRig("Dad", "my_dad")
SetLib.SIZES = { DadBig = 1.9, DadHuge = 3.6 }
function SetLib.useRig(slot, moduleName)
	local done = { slot }
	SetLib.adoptRig(slot, moduleName, true)
	if slot == "Dad" then
		for name, sc in SetLib.SIZES do
			SetLib.adoptRig(name, moduleName, true, sc)
			table.insert(done, name)
		end
	end
	return "now using rig '" .. moduleName .. "' for " .. table.concat(done, ", ")
end

-- build (or rebuild with force) cast members into Workspace.SkitKit.Cast
function SetLib.buildCast(names, force)
	local folder = workspace:FindFirstChild("SkitKit") and workspace.SkitKit:FindFirstChild("Cast")
	if not folder then
		local kit = workspace:FindFirstChild("SkitKit") or Instance.new("Folder")
		kit.Name = "SkitKit"
		kit.Parent = workspace
		folder = Instance.new("Folder")
		folder.Name = "Cast"
		folder.Parent = kit
	end
	local built = {}
	for _, n in names do
		local old = folder:FindFirstChild(n)
		if old and force and not old:GetAttribute("SK_Custom") then
			old:Destroy()
			old = nil
		end
		if not old then
			local spec = SetLib.cast[n]
			assert(spec, "no cast spec '" .. n .. "'")
			local flat = {}
			for k, v in pairs(getmetatable(spec) and getmetatable(spec).__index or {}) do
				flat[k] = v
			end
			for k, v in pairs(spec) do
				flat[k] = v
			end
			Cast.build(n, flat, folder)
			table.insert(built, n)
		end
	end
	return built
end

-- build sets/props only when missing (force rebuilds)
function SetLib.ensure(kind, name, force, ...)
	if kind == "set" then
		local setName = name
		local args = { ... }
		if name == "Home" and args[1] and args[1].night then
			setName = "HomeNight"
		end
		if force or not Sets.get(setName) then
			S[name](...)
			return true
		end
	elseif kind == "prop" then
		local folder = workspace:FindFirstChild("SkitKit") and workspace.SkitKit:FindFirstChild("Props")
		local pname = (... and (...).name) or name
		if force or not (folder and folder:FindFirstChild(pname)) then
			P[name](...)
			return true
		end
	end
	return false
end

return SetLib
