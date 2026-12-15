--!nocheck
-- SkitKit.Player :: render(film, t) poses the whole picture for time t. It is a pure function of t:
-- nothing carries over between frames, so preview stills, live playback and the recorder agree.
--
-- FILM FORMAT (ReplicatedStorage.SkitKit.Films.<id>, a ModuleScript returning a table):
-- {
--   id = "slipper", duration = 15.4,
--   cast = { kid = "Kid", grandma = "Grandma" },        -- actor -> model in Workspace.SkitKit.Cast
--   props = { slipper = "Slipper" },                    -- prop -> model/part in Workspace.SkitKit.Props
--   shots = {
--     { t0 = 0, t1 = 1.1, set = "LivingRoom", light = nil,  -- light overrides the set's preset
--       cam = { shot = "MCU", on = "grandma", angle = 15, move = "push" },     -- see Cam
--       actors = {
--         grandma = { at = Vector3.new(0, 0, 0), yaw = 0,      -- set space; yaw 0 faces +Z (camera side), 90 faces +X
--                     keys = { {0, "idle", face = "smug"}, {0.55, "holdUp", face = "glare", blend = 0.12} },
--                     faces = { {0.3, "angry"} },        -- optional separate face track
--                     path = { {0, Vector3.new(0,0,0)}, {0.8, Vector3.new(0,0,-6), walk = true} },
--                     launch = { t = 0.4, vel = Vector3.new(0, 25, -60), spin = Vector3.new(400, 90, 0) },
--                     hop = { t = 0.2, h = 3, dur = 0.5 },
--                     talk = true,   -- head nods while speaking (or 1.6 for shouting, or { from, to, amount })
--                     life = 1 },
--       },
--       props = { slipper = { at = CFrame.new(...), path = {...}, spin = Vector3, hand = "grandma" | head = "kid", grip = CFrame } },
--       fx = { {"glint", t = 0.3, dur = 0.6, at = "grandma"}, ... },
--     },
--   },
--   cues = { {t = 3.2, sfx = "whoosh"} },               -- read by tools/post.py
-- }

local Lighting = game:GetService("Lighting")
local U = require(script.Parent.Util)
local Rig = require(script.Parent.Rig)
local P = require(script.Parent.Poses)
local Faces = require(script.Parent.Faces)
local Cam = require(script.Parent.Cam)
local Fx = require(script.Parent.Fx)
local Sets = require(script.Parent.Sets)

local V = Vector3.new
local Player = {}

local function kitFolder(name)
	local kit = workspace:FindFirstChild("SkitKit")
	if not kit then
		kit = Instance.new("Folder")
		kit.Name = "SkitKit"
		kit.Parent = workspace
	end
	local f = kit:FindFirstChild(name)
	if not f then
		f = Instance.new("Folder")
		f.Name = name
		f.Parent = kit
	end
	return f
end
Player.folder = kitFolder

----------------------------------------------------------------------------------------------------
-- lighting: snapshot the place's own settings once, apply set presets, restore at the end
----------------------------------------------------------------------------------------------------
local LIGHT_PROPS = { "ClockTime", "Brightness", "Ambient", "OutdoorAmbient", "ExposureCompensation", "EnvironmentDiffuseScale", "EnvironmentSpecularScale", "ShadowSoftness", "FogEnd", "GeographicLatitude" }

-- The place's original lighting is stored ONCE in ServerStorage.SK_LightSnap (attributes) and only
-- removed by restore(), so overlapping or interrupted runs can never snapshot SkitKit's own presets.
local ATMOS_PROPS = { "Density", "Haze", "Color", "Decay", "Glare", "Offset" }

local function snapshotLighting()
	local ss = game:GetService("ServerStorage")
	local snap = ss:FindFirstChild("SK_LightSnap")
	if not snap then
		snap = Instance.new("Configuration")
		snap.Name = "SK_LightSnap"
		for _, k in LIGHT_PROPS do
			snap:SetAttribute(k, Lighting[k])
		end
		for _, c in Lighting:GetChildren() do
			if c:IsA("PostEffect") and not string.match(c.Name, "^SK_") then
				c:SetAttribute("SK_Was", c.Enabled)
			elseif c:IsA("Atmosphere") then
				for _, k in ATMOS_PROPS do
					c:SetAttribute("SK_" .. k, c[k])
				end
			end
		end
		snap.Parent = ss
	end
	local s = { snap = snap, atmos = nil }
	for _, c in Lighting:GetChildren() do
		if c:IsA("Atmosphere") then
			s.atmos = { inst = c }
		end
	end
	return s
end

local function ensureLook()
	-- the reference look: punchy colour, soft bloom, background slightly soft
	local function get(cls, name)
		local e = Lighting:FindFirstChild(name)
		if not e then
			e = Instance.new(cls)
			e.Name = name
			e.Parent = Lighting
		end
		return e
	end
	local cc = get("ColorCorrectionEffect", "SK_Grade")
	cc.Saturation, cc.Contrast, cc.Brightness, cc.TintColor = 0.18, 0.06, 0.02, Color3.new(1, 1, 1)
	local bl = get("BloomEffect", "SK_Bloom")
	bl.Intensity, bl.Size, bl.Threshold = 0.35, 22, 1.6
	local dof = get("DepthOfFieldEffect", "SK_DOF")
	dof.FarIntensity, dof.FocusDistance, dof.InFocusRadius, dof.NearIntensity = 0.28, 8, 14, 0
	return { cc, bl, dof }
end

local function applyLight(rt, name)
	if rt.lightName == name then
		return
	end
	rt.lightName = name
	local L = Sets.LIGHT[name] or Sets.LIGHT.interior
	for k, v in L do
		if k ~= "Atmosphere" then
			Lighting[k] = v
		end
	end
	Lighting.ShadowSoftness = 0.35
	Lighting.EnvironmentDiffuseScale = 1
	Lighting.EnvironmentSpecularScale = 0.6
	local a = rt.snapshot.atmos and rt.snapshot.atmos.inst
	if a and L.Atmosphere then
		a.Density, a.Haze, a.Color, a.Offset, a.Glare = L.Atmosphere.Density, L.Atmosphere.Haze, L.Atmosphere.Color, 0, 0
	end
end

----------------------------------------------------------------------------------------------------
function Player.prepare(film)
	local rt = { film = film, rigs = {}, props = {}, models = {} }
	local castFolder = kitFolder("Cast")
	for actor, modelName in film.cast or {} do
		local m = castFolder:FindFirstChild(modelName)
		assert(m, "cast model '" .. modelName .. "' (actor " .. actor .. ") not found in Workspace.SkitKit.Cast")
		rt.rigs[actor] = Rig.bind(m)
		rt.models[actor] = m
	end
	local propFolder = kitFolder("Props")
	for name, modelName in film.props or {} do
		local m = propFolder:FindFirstChild(modelName)
		assert(m, "prop '" .. modelName .. "' not found in Workspace.SkitKit.Props")
		for _, d in (m:IsA("BasePart") and { m } or m:GetDescendants()) do
			if d:IsA("BasePart") then
				d.Anchored = true
				d.CanCollide = false
			end
		end
		rt.props[name] = m
	end
	-- per-film face overrides, e.g. faces = { Brother = { shocked = "rbxassetid://..." } } (the client's own decals)
	for castName, map in film.faces or {} do
		Faces.CAST[castName] = map
	end
	local fxFolder = kitFolder("Fx")
	fxFolder:ClearAllChildren() -- effects left by an older run would otherwise freeze on screen
	rt.fx = Fx.context(fxFolder)
	rt.snapshot = snapshotLighting()
	rt.look = ensureLook()
	for _, e in Lighting:GetChildren() do
		if e:IsA("PostEffect") and not string.match(e.Name, "^SK_") then
			e.Enabled = false
		end
	end
	for _, e in rt.look do
		e.Enabled = true
	end
	-- park everything once
	for _, rig in rt.rigs do
		rig.parked = false
		rig:park()
	end
	return rt
end

-- puts the place's own lighting back (works even without a runtime, e.g. after an interrupted run)
function Player.restoreLighting()
	local snap = game:GetService("ServerStorage"):FindFirstChild("SK_LightSnap")
	if snap then
		for _, k in LIGHT_PROPS do
			local v = snap:GetAttribute(k)
			if v ~= nil then
				pcall(function()
					Lighting[k] = v
				end)
			end
		end
		snap:Destroy()
	end
	for _, c in Lighting:GetChildren() do
		if c:IsA("PostEffect") then
			if string.match(c.Name, "^SK_") then
				c.Enabled = false
			elseif c:GetAttribute("SK_Was") ~= nil then
				c.Enabled = c:GetAttribute("SK_Was")
				c:SetAttribute("SK_Was", nil)
			end
		elseif c:IsA("Atmosphere") then
			for _, k in ATMOS_PROPS do
				local v = c:GetAttribute("SK_" .. k)
				if v ~= nil then
					c[k] = v
					c:SetAttribute("SK_" .. k, nil)
				end
			end
		end
	end
end

function Player.restore(rt)
	Player.restoreLighting()
	if not rt then
		return
	end
	for _, rig in rt.rigs do
		rig:park()
	end
	for _, m in rt.props do
		m:PivotTo(CFrame.new(0, -11000, 0))
	end
	rt.fx:begin()
	rt.fx:finish()
end

----------------------------------------------------------------------------------------------------
-- actor staging (pure)
----------------------------------------------------------------------------------------------------
local function shotAt(film, t)
	local shots = film.shots
	for i, s in shots do
		if t >= s.t0 and t < s.t1 then
			return s, i
		end
	end
	if t >= shots[#shots].t1 then
		return shots[#shots], #shots
	end
	return shots[1], 1
end
Player.shotAt = shotAt

local function poseAt(keys, lt)
	if not keys or #keys == 0 then
		return P.resolve("idle")
	end
	local function target(k)
		return P.resolve(k[2] or k.pose)
	end
	local function progress(k, at)
		local blend = k.blend or 0.12
		if blend <= 0 then
			return 1
		end
		return U.ease(k.ease or "snap", (at - k[1]) / blend)
	end
	if lt < keys[1][1] then
		return target(keys[1])
	end
	local from = target(keys[1])
	local last = 1
	for i = 2, #keys do
		if keys[i][1] > lt then
			break
		end
		local prev = keys[i - 1]
		local x = (i - 1 == 1) and 1 or progress(prev, keys[i][1])
		from = P.blend(from, target(prev), x)
		last = i
	end
	if last == 1 then
		return target(keys[1])
	end
	return P.blend(from, target(keys[last]), progress(keys[last], lt))
end

local function faceAt(a, lt)
	local face = a.face
	for _, k in a.keys or {} do
		if k[1] <= lt and k.face then
			face = k.face
		end
	end
	for _, k in a.faces or {} do
		if k[1] <= lt then
			face = k[2]
		end
	end
	return face
end

-- distance travelled along a path up to time lt (for gait phase)
local function pathState(path, lt)
	if lt <= path[1][1] then
		return path[1][2], path[1].yaw, 0, nil
	end
	local dist = 0
	for i = 1, #path - 1 do
		local a, b = path[i], path[i + 1]
		local len = (b[2] - a[2]).Magnitude
		if lt < b[1] then
			local x = U.seg(lt, a[1], b[1])
			local e = U.ease(b.ease or ((b.walk or b.run) and "linear" or "smooth"), x)
			local yaw = (a.yaw and b.yaw) and U.lerp(a.yaw, b.yaw, U.ease("smooth", math.min(1, x * 3))) or (b.yaw or a.yaw)
			local gait = (b.walk and "walk") or (b.run and "run") or nil
			return a[2]:Lerp(b[2], e), yaw, dist + len * e, gait
		end
		dist += len
	end
	local k = path[#path]
	return k[2], k.yaw, dist, nil
end

-- full state of one actor at local time lt, in world space. Does not move anything.
local function actorState(rt, shot, name, lt, t)
	local a = shot.actors and shot.actors[name]
	local rig = rt.rigs[name]
	if not a or not rig then
		return nil
	end
	local origin = Sets.origin(a.set or shot.set)
	local pos = a.at or Vector3.zero
	local yaw = a.yaw or 0
	local gaitKind, phase = nil, 0
	if a.path then
		local p, y, dist, g = pathState(a.path, lt)
		pos, yaw = p, y or yaw
		if g then
			gaitKind = g
			phase = dist / (g == "run" and 5.5 or 3.6) * math.pi * 2
		end
	end
	local pose = poseAt(a.keys, lt)
	if gaitKind then
		pose = P.add(pose, P.gait(phase, 1, gaitKind))
	end
	-- talk = true (whole shot), a number (amount), or { from, to, amount } in local seconds
	if a.talk then
		local tk = a.talk
		local from, to, amt = 0, math.huge, 1
		if type(tk) == "number" then
			amt = tk
		elseif type(tk) == "table" then
			from, to, amt = tk[1] or 0, tk[2] or math.huge, tk[3] or 1
		end
		if lt >= from and lt < to then
			local fade = math.min(1, (lt - from) / 0.08, (to - lt) / 0.08)
			pose = P.add(pose, P.talk(lt - from, (#name * 3.1) % 6, amt * fade))
		end
	end
	if a.life ~= 0 then
		pose = P.add(pose, P.life(t, (#name * 13.7) % 97, a.life or 1))
	end
	local up = rig.hipHeight + pose.lift
	if a.hop then
		local x = U.seg(lt, a.hop.t, a.hop.t + (a.hop.dur or 0.45))
		up += (a.hop.h or 2.5) * 4 * x * (1 - x)
	end
	-- yaw 0 faces +Z (toward the open side of a set, where the camera usually is); +90 faces +X
	local root = origin * CFrame.new(pos) * U.yaw(180 + yaw) * CFrame.new(0, up, 0)
	-- lean about the feet
	if pose.lean.Magnitude > 1e-3 then
		local feet = CFrame.new(0, -rig.hipHeight, 0)
		root = root * feet * U.rad3(V(pose.lean.X, pose.lean.Y, pose.lean.Z)) * feet:Inverse()
	end
	if a.launch and lt >= a.launch.t then
		local L = a.launch
		local tt = lt - L.t
		local vel = origin:VectorToWorldSpace(L.vel or V(0, 20, -60))
		local g = L.g or 25
		local offset = vel * tt + V(0, -0.5 * g * tt * tt, 0)
		local spin = L.spin or V(540, 120, 60)
		root = CFrame.new(root.Position + offset) * root.Rotation * U.rad3(spin * tt)
		if not a.keepPose then
			pose = P.add(P.resolve(L.pose or "tumble"), P.life(t * 3, 5, 2))
		end
	end
	if a.root then -- explicit extra transform (e.g. lie flat, superman), applied about the body centre
		root = root * a.root
	end
	local solved = rig:solve(root, pose)
	return {
		root = root,
		pose = pose,
		solved = solved,
		head = solved.head.Position,
		hip = rig.hipHeight,
		hand = rig:hand(solved).Position,
		face = faceAt(a, lt),
	}
end

local function propCF(rt, shot, spec, lt, t, states)
	local origin = Sets.origin(spec.set or shot.set)
	local cf
	if spec.head then -- worn on an actor's head (helmet, hat), grip = offset from the head centre
		local st = states[spec.head]
		if st then
			cf = st.solved.head * (spec.grip or CFrame.identity)
		end
	end
	if not cf and spec.hand then
		local rig = rt.rigs[spec.hand]
		if spec.release and lt >= spec.release then
			-- thrown: leave the hand at `release` and fly ballistically (vel in set space, studs/s)
			local at = actorState(rt, shot, spec.hand, spec.release, shot.t0 + spec.release)
			if at then
				local c0 = rig:hand(at.solved, spec.side) * (spec.grip or CFrame.identity)
				local dt = lt - spec.release
				local vel = origin:VectorToWorldSpace(spec.vel or V(0, 8, -40))
				local pos = c0.Position + vel * dt + V(0, -0.5 * (spec.g or 12) * dt * dt, 0)
				cf = CFrame.new(pos) * c0.Rotation * U.rad3((spec.spin or V(720, 0, 0)) * dt)
			end
		else
			local st = states[spec.hand]
			if st then
				cf = rig:hand(st.solved, spec.side) * (spec.grip or CFrame.identity)
			end
		end
	end
	if not cf then
		local at = spec.at or CFrame.new()
		if typeof(at) == "Vector3" then
			at = CFrame.new(at)
		end
		if spec.path then
			local p = U.track(spec.path, lt)
			at = typeof(p) == "CFrame" and p or (CFrame.new(p) * at.Rotation)
		end
		cf = origin * at
		if spec.spin then
			cf = cf * U.rad3(spec.spin * lt)
		end
	end
	if spec.rot then -- keyed extra rotation, degrees: { {0, Vector3.new(0, 0, 900)}, {0.45, Vector3.zero, ease = "out"} }
		cf = cf * U.rad3(U.track(spec.rot, lt))
	end
	return cf
end

----------------------------------------------------------------------------------------------------
function Player.render(rt, t)
	local film = rt.film
	local shot = shotAt(film, t)
	local lt = t - shot.t0
	local dur = shot.t1 - shot.t0
	applyLight(rt, shot.light or (Sets.get(shot.set) and Sets.get(shot.set):GetAttribute("Light")) or "interior")

	local origin = Sets.origin(shot.set)
	local toWorld = function(v)
		return origin * v
	end
	local toWorldDir = function(v)
		return origin:VectorToWorldSpace(v)
	end

	-- stage actors
	local states = {}
	for name, rig in rt.rigs do
		local st = actorState(rt, shot, name, lt, t)
		if st then
			states[name] = st
			rig:pose(st.root, st.pose)
			Faces.set(rig, st.face, film.cast[name])
		else
			rig:park()
		end
	end
	-- props (a prop in the shot can also be a camera subject or an fx anchor, by name)
	local propStates = {}
	for name, m in rt.props do
		local spec = shot.props and shot.props[name]
		if spec and ((spec.from and lt < spec.from) or (spec.to and lt >= spec.to)) then
			spec = nil -- outside its visibility window (from / to, local seconds)
		end
		if spec then
			local cf = propCF(rt, shot, spec, lt, t, states)
			m:PivotTo(cf)
			propStates[name] = { root = cf, head = cf.Position, hip = 0, hand = cf.Position, isProp = true }
		else
			m:PivotTo(CFrame.new(0, -11000, 0))
		end
	end

	local cache = {}
	local function resolve(name, lq)
		if lq == lt and (states[name] or propStates[name]) then
			return states[name] or propStates[name]
		end
		local key = name .. "@" .. lq
		if cache[key] == nil then
			local st = actorState(rt, shot, name, lq, shot.t0 + lq)
			if not st and shot.props and shot.props[name] then
				local states2 = {}
				for n in rt.rigs do
					states2[n] = actorState(rt, shot, n, lq, shot.t0 + lq)
				end
				local cf = propCF(rt, shot, shot.props[name], lq, shot.t0 + lq, states2)
				st = { root = cf, head = cf.Position, hip = 0, hand = cf.Position, isProp = true }
			end
			cache[key] = st or false
		end
		return cache[key] or nil
	end

	local camCF, fov = Cam.compute(shot.cam, lt, dur, resolve, toWorld)

	rt.fx:begin()
	local env = {
		roll = rt.roll or 0, -- 90 while recording sideways: billboards turn with the camera, so fx counter-rotate
		resolve = resolve,
		toWorld = toWorld,
		toWorldDir = toWorldDir,
		cam = camCF,
		lt = lt,
		model = function(n)
			return rt.models[n]
		end,
	}
	for i, f in shot.fx or {} do
		local et = lt - (f.t or 0)
		if et >= 0 and et < (f.dur or 1) then
			env.lt = lt
			Fx.run(f, et, rt.fx, env, "fx" .. i .. "_" .. (f[1] or f.kind))
		end
	end
	rt.fx:finish()
	-- focus the background blur on the subject
	local dof = Lighting:FindFirstChild("SK_DOF")
	if dof and shot.cam and shot.cam.on and typeof(shot.cam.on) == "string" and states[shot.cam.on] then
		dof.FocusDistance = (states[shot.cam.on].head - camCF.Position).Magnitude
		dof.InFocusRadius = math.max(4, dof.FocusDistance * 0.5)
	end
	return camCF, fov, shot
end

----------------------------------------------------------------------------------------------------
-- camera output: portrait preview inside the landscape viewport, or the sideways recorder layout
----------------------------------------------------------------------------------------------------
function Player.layout(sideways)
	local vp = workspace.CurrentCamera.ViewportSize
	local Wv, Hv = vp.X, vp.Y
	if not sideways then
		local Hf = Hv
		local Wf = Hf * 9 / 16
		return { x0 = (Wv - Wf) / 2, y0 = 0, w = Wf, h = Hf, vw = Wv, vh = Hv }
	end
	local margin = 150 -- keeps Studio's floating toolbar and view cube out of the film
	local Hf = Hv
	local Wf = Hf * 16 / 9
	if Wf > Wv - 2 * margin then
		Wf = Wv - 2 * margin
		Hf = Wf * 9 / 16
	end
	return { x0 = (Wv - Wf) / 2, y0 = (Hv - Hf) / 2, w = Wf, h = Hf, vw = Wv, vh = Hv, sideways = true }
end

function Player.applyCamera(camCF, fov, lay)
	local cam = workspace.CurrentCamera
	cam.CameraType = Enum.CameraType.Scriptable
	local f = fov
	if lay.sideways then
		-- film's long axis runs along the viewport width: roll 90 degrees, convert the FOV
		local fs = 2 * math.atan(math.tan(math.rad(fov) / 2) * 9 / 16)
		f = math.deg(2 * math.atan(math.tan(fs / 2) * lay.vh / lay.h))
		camCF = camCF * CFrame.Angles(0, 0, math.rad(90))
	else
		f = math.deg(2 * math.atan(math.tan(math.rad(fov) / 2) * lay.vh / lay.h))
	end
	cam.FieldOfView = f
	cam.Focus = camCF * CFrame.new(0, 0, -10)
	cam.CFrame = camCF
end

return Player
