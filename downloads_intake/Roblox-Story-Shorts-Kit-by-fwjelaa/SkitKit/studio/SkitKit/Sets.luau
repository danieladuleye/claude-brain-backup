--!nocheck
-- SkitKit.Sets :: quick set building. Every set lives in its own slot far from the origin, so sets
-- never overlap each other or anything else in the place. All coordinates are set-local:
-- the floor is y = 0, the camera usually looks toward -Z, actors stand around (0, 0, 0).
--
--   local b = Sets.new("Kitchen", { light = "interior" })
--   b:room(24, 18, 11, { wall = Color3, floor = Color3, floorMat = Enum.Material.WoodPlanks })
--   b:box("Counter", V(8, 3, 2.5), CFrame.new(0, 1.5, -7), Color3)
--   b:sign("DAD'S", V(2, 0.8), CFrame.new(...), { bg = Color3, fg = Color3 })
--   b:window(CFrame.new(-6, 6, -8.9), V(6, 5))

local V = Vector3.new

local Sets = {}
Sets.SLOT_X = 20000
Sets.SLOT_W = 600
Sets.LIGHT = {
	day = { ClockTime = 14.2, Brightness = 3, Ambient = Color3.fromRGB(110, 110, 115), OutdoorAmbient = Color3.fromRGB(150, 150, 155), ExposureCompensation = 0, Atmosphere = { Density = 0.25, Haze = 0.6, Color = Color3.fromRGB(205, 225, 255) } },
	interior = { ClockTime = 13.5, Brightness = 2, Ambient = Color3.fromRGB(128, 124, 120), OutdoorAmbient = Color3.fromRGB(150, 148, 145), ExposureCompensation = -0.1, Atmosphere = { Density = 0.1, Haze = 0, Color = Color3.fromRGB(220, 230, 255) } },
	evening = { ClockTime = 17.6, Brightness = 2.2, Ambient = Color3.fromRGB(120, 100, 95), OutdoorAmbient = Color3.fromRGB(150, 120, 110), ExposureCompensation = 0.2, Atmosphere = { Density = 0.3, Haze = 1.2, Color = Color3.fromRGB(255, 200, 160) } },
	-- indoors at night: warm and readable (the reference never goes dark or blue indoors)
	nightIn = { ClockTime = 0.3, Brightness = 1, Ambient = Color3.fromRGB(150, 140, 132), OutdoorAmbient = Color3.fromRGB(125, 122, 135), ExposureCompensation = 0.15, Atmosphere = { Density = 0.08, Haze = 0, Color = Color3.fromRGB(230, 225, 220) } },
	night = { ClockTime = 0.2, Brightness = 1.2, Ambient = Color3.fromRGB(70, 75, 100), OutdoorAmbient = Color3.fromRGB(80, 90, 130), ExposureCompensation = 0.3, Atmosphere = { Density = 0.2, Haze = 0, Color = Color3.fromRGB(120, 140, 200) } },
}

local B = {}
B.__index = B

local function root()
	local kit = workspace:FindFirstChild("SkitKit")
	if not kit then
		kit = Instance.new("Folder")
		kit.Name = "SkitKit"
		kit.Parent = workspace
	end
	local f = kit:FindFirstChild("Sets")
	if not f then
		f = Instance.new("Folder")
		f.Name = "Sets"
		f.Parent = kit
	end
	return f
end
Sets.root = root

function Sets.get(name)
	return root():FindFirstChild(name)
end

function Sets.origin(name)
	local m = Sets.get(name)
	assert(m, "set '" .. tostring(name) .. "' is not built")
	return m:GetAttribute("Origin")
end

-- builder. Rebuilding a set replaces it in place (same slot).
function Sets.new(name, opts)
	opts = opts or {}
	local folder = root()
	local old = folder:FindFirstChild(name)
	local slot
	if old then
		slot = old:GetAttribute("Slot")
		old:Destroy()
	else
		local used = {}
		for _, m in folder:GetChildren() do
			used[m:GetAttribute("Slot") or -1] = true
		end
		slot = 0
		while used[slot] do
			slot += 1
		end
	end
	local origin = CFrame.new(Sets.SLOT_X + slot * Sets.SLOT_W, 0, 0)
	local m = Instance.new("Model")
	m.Name = name
	m:SetAttribute("Slot", slot)
	m:SetAttribute("Origin", origin)
	m:SetAttribute("Light", opts.light or "interior")
	m.Parent = folder
	return setmetatable({ model = m, origin = origin }, B)
end

-- a builder over any model (used for props, which live outside the set slots)
function Sets.builder(model, origin)
	return setmetatable({ model = model, origin = origin or CFrame.identity }, B)
end

function B:part(name, size, cf, color, material, shape)
	local p = Instance.new("Part")
	p.Name = name or "Part"
	p.Shape = shape or Enum.PartType.Block
	p.Size = size
	p.CFrame = self.origin * cf
	p.Color = color or Color3.fromRGB(200, 200, 200)
	p.Material = material or Enum.Material.SmoothPlastic
	p.Anchored = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = self.model
	return p
end

function B:box(name, size, cf, color, material)
	return self:part(name, size, cf, color, material)
end

function B:wedge(name, size, cf, color, material)
	local p = Instance.new("WedgePart")
	p.Name = name or "Wedge"
	p.Size = size
	p.CFrame = self.origin * cf
	p.Color = color or Color3.fromRGB(200, 200, 200)
	p.Material = material or Enum.Material.SmoothPlastic
	p.Anchored = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = self.model
	return p
end

function B:ball(name, d, pos, color, material)
	return self:part(name, V(d, d, d), CFrame.new(pos), color, material, Enum.PartType.Ball)
end

function B:cyl(name, length, d, cf, color, material) -- cylinder axis = local X
	return self:part(name, V(length, d, d), cf, color, material, Enum.PartType.Cylinder)
end

function B:floor(w, d, color, material, y)
	return self:box("Floor", V(w, 1, d), CFrame.new(0, (y or 0) - 0.5, 0), color, material)
end

-- a three-walled room open toward +Z (where cameras usually stand), with a ceiling. front = true closes it
function B:room(w, d, h, o)
	o = o or {}
	local wall = o.wall or Color3.fromRGB(236, 230, 214)
	self:floor(w, d, o.floor or Color3.fromRGB(176, 120, 72), o.floorMat or Enum.Material.WoodPlanks)
	self:box("WallBack", V(w, h, 1), CFrame.new(0, h / 2, -d / 2 - 0.5), wall, o.wallMat)
	self:box("WallLeft", V(1, h, d), CFrame.new(-w / 2 - 0.5, h / 2, 0), wall, o.wallMat)
	self:box("WallRight", V(1, h, d), CFrame.new(w / 2 + 0.5, h / 2, 0), wall, o.wallMat)
	if o.front then
		self:box("WallFront", V(w, h, 1), CFrame.new(0, h / 2, d / 2 + 0.5), wall, o.wallMat)
	end
	if o.ceiling ~= false then
		self:box("Ceiling", V(w + 2, 1, d + 2), CFrame.new(0, h + 0.5, 0), o.ceilingColor or Color3.fromRGB(245, 245, 240))
	end
	if o.trim ~= false then
		local tc = o.trimColor or Color3.fromRGB(250, 250, 250)
		self:box("TrimBack", V(w, 0.5, 0.2), CFrame.new(0, 0.25, -d / 2 + 0.1), tc)
		self:box("TrimLeft", V(0.2, 0.5, d), CFrame.new(-w / 2 + 0.1, 0.25, 0), tc)
		self:box("TrimRight", V(0.2, 0.5, d), CFrame.new(w / 2 - 0.1, 0.25, 0), tc)
	end
	-- soft fill so interiors read bright like the reference
	local lamp = self:box("Fill", V(1, 1, 1), CFrame.new(0, h - 1, 0), Color3.new(1, 1, 1))
	lamp.Transparency = 1
	local pl = Instance.new("PointLight")
	pl.Range = math.max(w, d) * 0.9
	pl.Brightness = o.fill or 0.9
	pl.Color = o.fillColor or Color3.new(1, 1, 1)
	pl.Shadows = false
	pl.Parent = lamp
end

-- text sign: a thin board with a SurfaceGui label on its +Z face (toward the camera side)
function B:sign(text, size, cf, o)
	o = o or {}
	local depth = o.depth or 0.2
	local p = self:box("Sign_" .. text:sub(1, 12), V(size.X, size.Y, depth), cf, o.bg or Color3.fromRGB(30, 60, 160))
	local g = Instance.new("SurfaceGui")
	g.Face = o.face or Enum.NormalId.Back -- the +Z face: readable from the camera side of a set
	g.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	g.PixelsPerStud = 60
	g.LightInfluence = o.light or 0.4
	g.Parent = p
	local l = Instance.new("TextLabel")
	l.Size = UDim2.fromScale(1, 1)
	l.BackgroundTransparency = 1
	l.Text = text
	l.TextScaled = true
	l.Font = o.font or Enum.Font.FredokaOne
	l.TextColor3 = o.fg or Color3.new(1, 1, 1)
	l.RichText = true
	l.Parent = g
	local pad = Instance.new("UIPadding")
	pad.PaddingLeft = UDim.new(0.06, 0)
	pad.PaddingRight = UDim.new(0.06, 0)
	pad.PaddingTop = UDim.new(0.1, 0)
	pad.PaddingBottom = UDim.new(0.1, 0)
	pad.Parent = l
	if o.stroke then
		local s = Instance.new("UIStroke")
		s.Color = o.stroke
		s.Thickness = 3
		s.Parent = l
	end
	return p
end

-- window in a wall: frame + bright "outside" panel (a sky-blue card reads as daylight on camera)
function B:window(cf, size, o)
	o = o or {}
	local fc = o.frame or Color3.fromRGB(250, 250, 250)
	local out = self:box("WindowView", V(size.X, size.Y, 0.1), cf * CFrame.new(0, 0, -0.35), o.view or Color3.fromRGB(140, 200, 255), Enum.Material.Neon)
	out.Transparency = 0
	if o.grass ~= false then
		self:box("WindowGrass", V(size.X, size.Y * 0.32, 0.1), cf * CFrame.new(0, -size.Y * 0.34, -0.3), Color3.fromRGB(110, 190, 90), Enum.Material.Neon)
	end
	local t = 0.3
	self:box("WinTop", V(size.X + t * 2, t, 0.5), cf * CFrame.new(0, size.Y / 2 + t / 2, 0), fc)
	self:box("WinBot", V(size.X + t * 2, t, 0.8), cf * CFrame.new(0, -size.Y / 2 - t / 2, 0.15), fc)
	self:box("WinL", V(t, size.Y, 0.5), cf * CFrame.new(-size.X / 2 - t / 2, 0, 0), fc)
	self:box("WinR", V(t, size.Y, 0.5), cf * CFrame.new(size.X / 2 + t / 2, 0, 0), fc)
	if o.mullion ~= false then
		self:box("WinMid", V(0.18, size.Y, 0.3), cf, fc)
	end
	if o.curtains then
		self:box("CurtainL", V(1.1, size.Y + 1.2, 0.25), cf * CFrame.new(-size.X / 2 - 0.7, 0.2, 0.5), o.curtains, Enum.Material.Fabric)
		self:box("CurtainR", V(1.1, size.Y + 1.2, 0.25), cf * CFrame.new(size.X / 2 + 0.7, 0.2, 0.5), o.curtains, Enum.Material.Fabric)
	end
end

function B:door(cf, o)
	o = o or {}
	local d = self:box("Door", V(4, 7.5, 0.35), cf * CFrame.new(0, 3.75, 0), o.color or Color3.fromRGB(150, 95, 55), Enum.Material.Wood)
	self:box("DoorFrame", V(4.6, 7.9, 0.25), cf * CFrame.new(0, 3.95, 0.1), o.frame or Color3.fromRGB(250, 250, 250))
	self:ball("Knob", 0.35, (cf * CFrame.new(1.4, 3.6, -0.3)).Position, Color3.fromRGB(230, 190, 60), Enum.Material.Metal)
	if o.sign then
		self:sign(o.sign, V(2.6, 1.1), cf * CFrame.new(0, 5.6, -0.25), { bg = o.signBg or Color3.fromRGB(20, 20, 20), fg = o.signFg or Color3.fromRGB(255, 70, 60) })
	end
	return d
end

-- outdoor ground + simple skyline backdrop
function B:outdoor(o)
	o = o or {}
	-- ground stays inside the set's slot (Sets.SLOT_W) so neighbouring sets never overlap
	local size = math.min(o.size or 590, Sets.SLOT_W - 10)
	self:box("Ground", V(size, 1, 1000), CFrame.new(0, -0.55, 0), o.grass or Color3.fromRGB(100, 180, 80), Enum.Material.Grass)
	if o.road then
		self:box("Road", V(o.road, 1, 1000), CFrame.new(0, -0.5, 0), Color3.fromRGB(70, 72, 80), Enum.Material.Asphalt)
		for z = -280, 280, 12 do
			self:box("Dash", V(0.4, 0.05, 5), CFrame.new(0, 0.01, z), Color3.fromRGB(245, 245, 245))
		end
	end
end

function B:light(pos, color, brightness, range)
	local p = self:box("Light", V(0.5, 0.5, 0.5), CFrame.new(pos), Color3.new(1, 1, 1))
	p.Transparency = 1
	local l = Instance.new("PointLight")
	l.Color = color or Color3.new(1, 1, 1)
	l.Brightness = brightness or 1
	l.Range = range or 16
	l.Parent = p
	return p
end

-- insert a Creator Store model (scripts stripped), placed at `cf`, uniformly scaled to `height` studs
function B:asset(id, cf, height)
	local ok, asset = pcall(function()
		return game:GetService("InsertService"):LoadAsset(id)
	end)
	if not ok then
		warn("SkitKit.Sets: asset " .. tostring(id) .. " failed: " .. tostring(asset))
		return nil
	end
	for _, d in asset:GetDescendants() do
		if d:IsA("LuaSourceContainer") then
			d:Destroy()
		end
	end
	local m = asset:GetChildren()[1]
	if not m then
		return nil
	end
	m.Parent = self.model
	asset:Destroy()
	if m:IsA("Model") then
		if height then
			local _, size = m:GetBoundingBox()
			m:ScaleTo(m:GetScale() * height / size.Y)
		end
		-- put the bottom-centre of the model's bounding box on `cf` (cf's rotation turns it about that point)
		local bb, size = m:GetBoundingBox()
		local bottom = CFrame.new(bb.Position - V(0, size.Y / 2, 0))
		m:PivotTo(self.origin * cf * bottom:Inverse() * m:GetPivot())
	end
	for _, d in m:GetDescendants() do
		if d:IsA("BasePart") then
			d.Anchored = true
		end
	end
	return m
end

return Sets
