--!nocheck
-- SkitKit.Fx :: the reference channel's effect vocabulary, every effect a pure function of time.
-- Built from parts and billboards (no ParticleEmitters: particles can't be scrubbed or re-rendered
-- identically). Each shot lists effects as { kind, t = start, dur = seconds, ...options }.
--
--   puff     sneeze blast / dust burst: white spheres + streak lines along `dir`
--   glint    white sparkle that pops and spins (bald-head shine)
--   rays     thick yellow emphasis strokes radiating around a head, pulsing
--   stars    yellow dizzy stars orbiting a head
--   bubble   white "..." speech bubble that pops in, then shrinks out
--   say      speech bubble with any text ("#$%&!" for a censored word)
--   crack    floor crack decal + dust ring (landings)
--   flash    full-frame colour flash in front of the lens
--   aura     glowing ring at the feet + coloured highlight on the actor ("ultimate technique")
--   trail    dotted path that draws itself (smell trail, flight path)
--   shards   pieces bursting out with gravity (glass, broken console, debris)
--   anger    black shake marks around a head
--   lines    speed lines streaming past the camera

local U = require(script.Parent.Util)
local V = Vector3.new

local Fx = {}
Fx.IMG = {
	star = "rbxassetid://93276865868657",
	glint = "rbxassetid://138853051948967",
	bubble = "rbxassetid://84853075086842",
	crack = "rbxassetid://107501780768018",
	anger = "rbxassetid://88754031707813",
	wisp = "rbxassetid://87210067613108",
}
local YELLOW = Color3.fromRGB(255, 221, 0)
local FAR = CFrame.new(0, -12000, 0)

----------------------------------------------------------------------------------------------------
-- pool: instances persist across frames; anything not touched this frame is parked out of sight
----------------------------------------------------------------------------------------------------
local Ctx = {}
Ctx.__index = Ctx

function Fx.context(folder)
	return setmetatable({ folder = folder, pool = {}, touched = {} }, Ctx)
end

function Ctx:begin()
	table.clear(self.touched)
end

function Ctx:get(key, build)
	local inst = self.pool[key]
	if not inst or not inst.Parent then
		inst = build()
		inst.Name = key
		inst.Parent = self.folder
		self.pool[key] = inst
	end
	self.touched[key] = true
	return inst
end

function Ctx:finish()
	for key, inst in self.pool do
		if not self.touched[key] and inst.Parent then
			if inst:IsA("BasePart") then
				inst.CFrame = FAR
			end
			local h = inst:IsA("Highlight") and inst
			if h then
				h.Enabled = false
			end
		end
	end
end

function Ctx:clear()
	for _, inst in self.pool do
		inst:Destroy()
	end
	table.clear(self.pool)
end

local function part(shape, color, material)
	return function()
		local p = Instance.new("Part")
		p.Shape = shape or Enum.PartType.Block
		p.Anchored = true
		p.CanCollide = false
		p.CanQuery = false
		p.CanTouch = false
		p.CastShadow = false
		p.Material = material or Enum.Material.SmoothPlastic
		p.Color = color or Color3.new(1, 1, 1)
		p.TopSurface = Enum.SurfaceType.Smooth
		p.BottomSurface = Enum.SurfaceType.Smooth
		return p
	end
end

local function billboard(image, sizeStuds, onTop)
	return function()
		local p = part()()
		p.Transparency = 1
		p.Size = V(0.2, 0.2, 0.2)
		local bb = Instance.new("BillboardGui")
		bb.Name = "BB"
		bb.Size = UDim2.new(sizeStuds, 0, sizeStuds, 0)
		bb.LightInfluence = 0
		bb.AlwaysOnTop = onTop ~= false
		bb.MaxDistance = 10000
		bb.Parent = p
		if image then
			local im = Instance.new("ImageLabel")
			im.Name = "Img"
			im.BackgroundTransparency = 1
			im.AnchorPoint = Vector2.new(0.5, 0.5)
			im.Position = UDim2.fromScale(0.5, 0.5)
			im.Size = UDim2.fromScale(1, 1)
			im.Image = image
			im.Parent = bb
		end
		return p
	end
end

-- where an effect sits: "kid" (head), "kid.feet", "kid.hand", Vector3 in set space
local function anchor(spec, env)
	local at = spec.at
	local off = spec.off or Vector3.zero
	if typeof(at) == "Vector3" then
		return env.toWorld(at) + off, CFrame.new()
	end
	local name, sub = string.match(at or "", "^([^%.]+)%.?(.*)$")
	local s = env.resolve(name, env.lt)
	assert(s, "fx anchor '" .. tostring(at) .. "' is not in this shot")
	local root = s.root
	local p
	if sub == "feet" then
		p = (root * CFrame.new(0, -s.hip, 0)).Position
	elseif sub == "hand" then
		p = s.hand or s.head
	elseif sub == "front" then
		p = s.head + root.LookVector * 0.75 - V(0, 0.15, 0)
	else
		p = s.head
	end
	return p + root:VectorToWorldSpace(off), root
end

----------------------------------------------------------------------------------------------------
Fx.kinds = {}
local K = Fx.kinds

-- puff: dir defaults to the actor's facing. reach = studs travelled, count = spheres, streaks = lines
K.puff = function(spec, et, ctx, env, key)
	local origin, root = anchor(spec, env)
	local dir = spec.dir and env.toWorldDir(spec.dir) or root.LookVector
	dir = dir.Unit
	local dur = spec.dur or 0.7
	local count = spec.count or 14
	local reach = spec.reach or 9
	local size = spec.size or 1.5
	local spread = spec.spread or 0.32
	local right = dir:Cross(V(0, 1, 0))
	right = right.Magnitude > 1e-3 and right.Unit or V(1, 0, 0)
	local up = right:Cross(dir).Unit
	for i = 1, count do
		local h1, h2, h3, h4 = U.hash(i, 1), U.hash(i, 2), U.hash(i, 3), U.hash(i, 4)
		local delay = h1 * 0.14
		local life = dur - delay
		local tt = (et - delay) / life
		local p = ctx:get(key .. "_s" .. i, part(Enum.PartType.Ball))
		if tt <= 0 or tt >= 1 then
			p.CFrame = FAR
		else
			local a = (h2 - 0.5) * 2 * spread
			local b = (h3 - 0.5) * 2 * spread
			local d = (dir + right * a + up * b).Unit
			local dist = reach * U.ease("out", tt) * (0.45 + h4 * 0.7)
			local s = size * (0.35 + 1.35 * U.ease("out", tt)) * (0.7 + h2 * 0.6)
			p.Size = V(s, s, s)
			p.CFrame = CFrame.new(origin + d * dist)
			p.Transparency = 0.12 + 0.88 * tt ^ 1.6
		end
	end
	for i = 1, spec.streaks or 6 do
		local h1, h2, h3 = U.hash(i, 11), U.hash(i, 12), U.hash(i, 13)
		local delay = h1 * 0.1
		local tt = (et - delay) / (dur * 0.7)
		local p = ctx:get(key .. "_l" .. i, part(Enum.PartType.Block, Color3.new(1, 1, 1), Enum.Material.Neon))
		if tt <= 0 or tt >= 1 then
			p.CFrame = FAR
		else
			local off = right * (h2 - 0.5) * 2.2 + up * (h3 - 0.5) * 1.6
			local len = 2.5 + h2 * 2.5
			local head = origin + off + dir * reach * 1.25 * U.ease("out", tt)
			p.Size = V(0.07, 0.07, len)
			p.CFrame = CFrame.lookAt(head - dir * len / 2, head)
			p.Transparency = 0.1 + 0.9 * tt
		end
	end
end

K.glint = function(spec, et, ctx, env, key)
	local pos = anchor(spec, env)
	local dur = spec.dur or 0.7
	local p = ctx:get(key, billboard(Fx.IMG.glint, spec.size or 1.6, true))
	local pop = U.ease("back", U.seg(et, 0, 0.12))
	local fade = U.seg(et, dur - 0.18, dur)
	local s = pop * (1 + 0.08 * math.sin(et * 30))
	p.CFrame = CFrame.new(pos + (spec.lift and V(0, spec.lift, 0) or V(0, 0.55, 0)))
	local im = p.BB.Img
	im.Size = UDim2.fromScale(s, s)
	im.Rotation = (spec.spin or 70) * et + env.roll
	im.ImageTransparency = fade
end

K.rays = function(spec, et, ctx, env, key)
	local pos = anchor(spec, env)
	local n = spec.count or 10
	local sizeStuds = spec.size or 5
	local p = ctx:get(key, function()
		local q = billboard(nil, sizeStuds, spec.onTop ~= false)()
		for i = 1, n do
			local f = Instance.new("Frame")
			f.Name = "R" .. i
			f.BorderSizePixel = 0
			f.BackgroundColor3 = spec.color or YELLOW
			f.AnchorPoint = Vector2.new(0.5, 0.5)
			f.Parent = q.BB
		end
		return q
	end)
	p.CFrame = CFrame.new(pos)
	local dur = spec.dur or 1
	local vis = U.seg(et, 0, 0.06) * (1 - U.seg(et, dur - 0.1, dur))
	for i = 1, n do
		local f = p.BB:FindFirstChild("R" .. i)
		local a = (i / n) * math.pi * 2 + (spec.twist or 0.2)
		local pulse = 0.5 + 0.5 * math.sin(et * (spec.speed or 16) + i * 1.7)
		local r0 = 0.30 + 0.03 * pulse
		local len = (0.12 + 0.07 * pulse) * (0.8 + 0.4 * U.hash(i, 21))
		local r = r0 + len / 2
		f.Position = UDim2.fromScale(0.5 + math.cos(a) * r, 0.5 + math.sin(a) * r)
		f.Size = UDim2.fromScale(len, 0.035)
		f.Rotation = math.deg(a)
		f.BackgroundTransparency = 1 - vis
	end
end

K.stars = function(spec, et, ctx, env, key)
	local pos = anchor(spec, env)
	local n = spec.count or 3
	local dur = spec.dur or 1
	local vis = U.seg(et, 0, 0.1) * (1 - U.seg(et, dur - 0.12, dur))
	for i = 1, n do
		local p = ctx:get(key .. "_" .. i, billboard(Fx.IMG.star, spec.size or 0.75, false))
		local a = et * (spec.speed or 5) + i * math.pi * 2 / n
		local r = spec.radius or 1.0
		p.CFrame = CFrame.new(pos + V(math.cos(a) * r, 0.9 + 0.12 * math.sin(a * 2), math.sin(a) * r * 0.6))
		local im = p.BB.Img
		local s = vis * (0.85 + 0.15 * math.sin(et * 12 + i))
		im.Size = UDim2.fromScale(s, s)
		im.Rotation = et * 120 + i * 40 + env.roll
	end
end

K.bubble = function(spec, et, ctx, env, key)
	local pos = anchor(spec, env)
	local dur = spec.dur or 1
	local p = ctx:get(key, billboard(Fx.IMG.bubble, spec.size or 2.4, true))
	local s = U.ease("back", U.seg(et, 0, 0.16)) * (1 - U.ease("inq", U.seg(et, dur - 0.16, dur)))
	p.CFrame = CFrame.new(pos + (spec.offset or (spec.lift and V(0, spec.lift, 0)) or V(0.9, 1.6, 0)))
	p.BB.Img.Size = UDim2.fromScale(s, s)
	p.BB.Img.Rotation = env.roll
end

K.crack = function(spec, et, ctx, env, key)
	local pos = anchor(spec, env)
	local size = spec.size or 6
	local p = ctx:get(key, function()
		local q = part()()
		q.Transparency = 1
		local d = Instance.new("Decal")
		d.Face = Enum.NormalId.Top
		d.Texture = Fx.IMG.crack
		d.Parent = q
		return q
	end)
	local s = size * U.ease("out", U.seg(et, 0, 0.08))
	p.Size = V(math.max(s, 0.05), 0.05, math.max(s, 0.05))
	p.CFrame = CFrame.new(pos + V(0, 0.03, 0)) * CFrame.Angles(0, spec.yaw or 0.4, 0)
	local dust = spec.dust or 10
	for i = 1, dust do
		local q = ctx:get(key .. "_d" .. i, part(Enum.PartType.Ball))
		local tt = et / 0.6
		if tt >= 1 then
			q.CFrame = FAR
		else
			local a = i / dust * math.pi * 2 + U.hash(i, 31)
			local r = 0.8 + 2.4 * U.ease("out", tt)
			local sz = 0.9 + 1.1 * tt
			q.Size = V(sz, sz, sz)
			q.CFrame = CFrame.new(pos + V(math.cos(a) * r, 0.35 + 0.4 * tt, math.sin(a) * r))
			q.Transparency = 0.15 + 0.85 * tt
		end
	end
end

K.flash = function(spec, et, ctx, env, key)
	local p = ctx:get(key, part(Enum.PartType.Block, spec.color or Color3.new(1, 1, 1), Enum.Material.Neon))
	local dur = spec.dur or 0.25
	p.Color = spec.color or Color3.new(1, 1, 1)
	p.Size = V(12, 12, 0.05)
	p.CFrame = env.cam * CFrame.new(0, 0, -0.7)
	p.Transparency = math.clamp((spec.from or 0.15) + (1 - (spec.from or 0.15)) * U.seg(et, 0, dur), 0, 1)
end

K.aura = function(spec, et, ctx, env, key)
	local pos, root = anchor({ at = (spec.at or "") .. ".feet" }, env)
	local col = spec.color or Color3.fromRGB(120, 220, 255)
	local ring = ctx:get(key, part(Enum.PartType.Cylinder, col, Enum.Material.Neon))
	local r = (spec.radius or 2.6) * (1 + 0.06 * math.sin(et * 14))
	ring.Size = V(0.08, r * 2, r * 2)
	ring.CFrame = CFrame.new(pos + V(0, 0.05, 0)) * CFrame.Angles(0, 0, math.pi / 2)
	ring.Transparency = 0.45 + 0.15 * math.sin(et * 9)
	local name = string.match(spec.at or "", "^[^%.]+")
	local model = env.model(name)
	if model then
		local h = ctx:get(key .. "_hl", function()
			local hl = Instance.new("Highlight")
			hl.DepthMode = Enum.HighlightDepthMode.Occluded
			return hl
		end)
		h.Adornee = model
		h.Enabled = true
		h.FillColor = col
		h.OutlineColor = col
		h.FillTransparency = 0.7 + 0.1 * math.sin(et * 11)
		h.OutlineTransparency = 0.2
	end
end

-- trail: points = { V3, V3, ... } in set space; dots appear from first to last over `dur * draw`
K.trail = function(spec, et, ctx, env, key)
	local pts = spec.points
	local n = spec.count or 40
	local draw = spec.draw or 0.7
	local col = spec.color or Color3.fromRGB(92, 220, 80)
	local dur = spec.dur or 1
	local shown = U.seg(et, 0, dur * draw)
	for i = 1, n do
		local q = ctx:get(key .. "_" .. i, part(Enum.PartType.Ball, col, Enum.Material.Neon))
		local k = (i - 1) / (n - 1)
		if k > shown then
			q.CFrame = FAR
		else
			local f = k * (#pts - 1)
			local a = math.floor(f) + 1
			local b = math.min(a + 1, #pts)
			local p = env.toWorld(pts[a]):Lerp(env.toWorld(pts[b]), f - math.floor(f))
			local wob = math.sin(k * 25 + et * 6) * (spec.wobble or 0.25)
			local s = spec.size or 0.45
			q.Size = V(s, s, s)
			q.CFrame = CFrame.new(p + V(0, wob, 0))
			q.Transparency = 0.1
		end
	end
end

K.shards = function(spec, et, ctx, env, key)
	local origin, root = anchor(spec, env)
	local n = spec.count or 12
	local colors = spec.colors or { Color3.new(1, 1, 1), Color3.fromRGB(150, 230, 255), YELLOW }
	local dir = spec.dir and env.toWorldDir(spec.dir) or V(0, 1, 0)
	for i = 1, n do
		local h1, h2, h3 = U.hash(i, 41), U.hash(i, 42), U.hash(i, 43)
		local q = ctx:get(key .. "_" .. i, part(Enum.PartType.Block, colors[(i % #colors) + 1], Enum.Material.Neon))
		local tt = et
		if tt > (spec.dur or 1) then
			q.CFrame = FAR
		else
			local v = (dir * (6 + h1 * 6) + V((h2 - 0.5) * 9, 0, (h3 - 0.5) * 9)) * (spec.power or 1)
			local p = origin + v * tt + V(0, -0.5 * 30 * tt * tt, 0) * (spec.gravity or 1)
			local s = spec.size or 0.35
			q.Size = V(s, s * 0.25, s * 1.6)
			q.CFrame = CFrame.new(p) * CFrame.Angles(tt * 9 * h1, tt * 7 * h2, tt * 11 * h3)
		end
	end
end

-- say: white rounded speech bubble with text ("#$%&!" for a censored word, "HELLO??")
K.say = function(spec, et, ctx, env, key)
	local pos = anchor(spec, env)
	local dur = spec.dur or 0.8
	local p = ctx:get(key, function()
		local q = billboard(nil, spec.size or 2.6, true)() -- square, so the bubble can turn inside it
		local f = Instance.new("Frame")
		f.Name = "Bubble"
		f.AnchorPoint = Vector2.new(0.5, 0.5)
		f.Position = UDim2.fromScale(0.5, 0.5)
		f.Size = UDim2.fromScale(1, 0.62)
		f.BackgroundColor3 = spec.bg or Color3.new(1, 1, 1)
		f.BorderSizePixel = 0
		f.Parent = q.BB
		local c = Instance.new("UICorner")
		c.CornerRadius = UDim.new(0.45, 0)
		c.Parent = f
		local st = Instance.new("UIStroke")
		st.Thickness = 3
		st.Color = Color3.fromRGB(20, 20, 20)
		st.Parent = f
		local t = Instance.new("TextLabel")
		t.Name = "Text"
		t.BackgroundTransparency = 1
		t.Size = UDim2.fromScale(0.86, 0.8)
		t.Position = UDim2.fromScale(0.07, 0.1)
		t.Font = Enum.Font.FredokaOne
		t.TextScaled = true
		t.TextColor3 = spec.fg or Color3.fromRGB(20, 20, 20)
		t.Parent = f
		return q
	end)
	local s = U.ease("back", U.seg(et, 0, 0.14)) * (1 - U.ease("inq", U.seg(et, dur - 0.14, dur)))
	p.CFrame = CFrame.new(pos + (spec.lift and V(0, spec.lift, 0) or V(1.2, 1.5, 0)))
	p.BB.Bubble.Size = UDim2.fromScale(s, s * 0.62)
	p.BB.Bubble.Rotation = env.roll
	p.BB.Bubble.Text.Text = spec.text or "..."
end

K.anger = function(spec, et, ctx, env, key)
	local pos = anchor(spec, env)
	local p = ctx:get(key, billboard(Fx.IMG.anger, spec.size or 3.2, true))
	local s = 0.9 + 0.12 * math.sin(et * 40)
	p.CFrame = CFrame.new(pos + V(0, 0.2, 0))
	p.BB.Img.Size = UDim2.fromScale(s, s)
	p.BB.Img.Rotation = env.roll
end

K.lines = function(spec, et, ctx, env, key)
	local n = spec.count or 14
	local cam = env.cam
	for i = 1, n do
		local h1, h2, h3 = U.hash(i, 51), U.hash(i, 52), U.hash(i, 53)
		local q = ctx:get(key .. "_" .. i, part(Enum.PartType.Block, Color3.new(1, 1, 1), Enum.Material.Neon))
		local cycle = (et * (spec.speed or 2.5) + h1) % 1
		local a = h2 * math.pi * 2
		local r = 1.2 + h3 * 1.6
		local z = -14 + cycle * 16
		q.Size = V(0.03, 0.03, 2.5 + h1 * 2)
		q.CFrame = cam * CFrame.new(math.cos(a) * r, math.sin(a) * r * 1.6, z)
		q.Transparency = 0.3 + 0.7 * math.abs(cycle - 0.5) * 2
	end
end

function Fx.run(spec, et, ctx, env, key)
	local f = K[spec[1] or spec.kind]
	assert(f, "unknown fx '" .. tostring(spec[1] or spec.kind) .. "'")
	f(spec, et, ctx, env, key)
end

return Fx
