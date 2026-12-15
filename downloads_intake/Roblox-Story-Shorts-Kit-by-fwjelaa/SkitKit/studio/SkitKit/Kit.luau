--!nocheck
-- SkitKit.Kit :: the entry point Claude calls through the Studio MCP.
--
-- Fresh-require pattern (require() caches modules, so clone the kit to pick up edits):
--   local tmp = game.ReplicatedStorage.SkitKit:Clone(); tmp.Name = "SK_Tmp"; tmp.Parent = game.ServerStorage
--   local K = require(tmp.Kit)
--   K.preview("slipper", 3.2)        -- poses frame t into the viewport, then call MCP screen_capture
--   K.record("slipper")              -- time-sliced sideways playback for tools/record.py
--   K.stop()                         -- restores lighting, parks the cast, removes overlays
--
-- Only Edit mode is used. Nothing here runs in Play mode, so the place's own scripts are untouched.

local CoreGui = game:GetService("CoreGui")
local RunService = game:GetService("RunService")
local Player = require(script.Parent.Player)

-- Studio throttles the Edit viewport (about 15 fps when the window isn't focused) while scripts keep
-- ticking at 60. Waiting on PreRender (fires once per rendered frame) guarantees every film frame is
-- actually drawn, whatever the render rate.
local function renders(n)
	for _ = 1, n do
		RunService.PreRender:Wait()
	end
end

local Kit = {}
Kit.Player = Player
Kit.Rig = require(script.Parent.Rig)
Kit.Poses = require(script.Parent.Poses)
Kit.Faces = require(script.Parent.Faces)
Kit.Cam = require(script.Parent.Cam)
Kit.Fx = require(script.Parent.Fx)
Kit.Sets = require(script.Parent.Sets)
Kit.Cast = require(script.Parent.Cast)
Kit.SetLib = script.Parent:FindFirstChild("SetLib") and require(script.Parent.SetLib)

function Kit.film(id)
	local m = script.Parent.Films:FindFirstChild(id)
	assert(m, "no film '" .. id .. "' in SkitKit.Films")
	return require(m)
end

-- builds whatever the film needs (sets, props, cast) through its setup(); force rebuilds everything
function Kit.setup(id, force)
	local film = Kit.film(id)
	assert(film.setup, "film '" .. id .. "' has no setup()")
	return film.setup(Kit, force)
end

local function overlayGui()
	local g = CoreGui:FindFirstChild("SK_Overlay")
	if not g then
		g = Instance.new("ScreenGui")
		g.Name = "SK_Overlay"
		g.IgnoreGuiInset = true
		g.DisplayOrder = 1000
		g.ResetOnSpawn = false
		g.Parent = CoreGui
	end
	g:ClearAllChildren()
	return g
end

local function frame(parent, x, y, w, h, color, z)
	local f = Instance.new("Frame")
	f.BorderSizePixel = 0
	f.Position = UDim2.fromOffset(x, y)
	f.Size = UDim2.fromOffset(w, h)
	f.BackgroundColor3 = color or Color3.new(0, 0, 0)
	f.ZIndex = z or 1
	f.Parent = parent
	return f
end

-- black everywhere outside the film rect
local function bars(g, lay, color)
	color = color or Color3.new(0, 0, 0)
	frame(g, 0, 0, lay.vw, lay.y0, color)
	frame(g, 0, lay.y0 + lay.h, lay.vw, lay.vh - lay.y0 - lay.h + 2, color)
	frame(g, 0, 0, lay.x0, lay.vh, color)
	frame(g, lay.x0 + lay.w, 0, lay.vw - lay.x0 - lay.w + 2, lay.vh, color)
end

-- barcode geometry, in units of the film rect's short side so record.py can find it from the rect alone
Kit.BARCODE = { bits = 16, cell = 0.03, gap = 0.012, xFromLeft = 2.2, yStart = 0.18 }

local function barcodeCells(g, lay)
	local B = Kit.BARCODE
	local c = lay.h * B.cell
	local cells = {}
	for i = 0, B.bits do -- cell 0 is a marker that is always white
		local x = lay.x0 - B.xFromLeft * c - c / 2
		local y = lay.y0 + lay.h * B.yStart + i * (c + lay.h * B.gap)
		cells[i] = frame(g, x, y, c, c, Color3.new(1, 1, 1), 5)
	end
	return cells
end

local function setBarcode(cells, n)
	for i = 1, Kit.BARCODE.bits do
		local bit = bit32.extract(n, Kit.BARCODE.bits - i)
		cells[i].BackgroundColor3 = bit == 1 and Color3.new(1, 1, 1) or Color3.new(0, 0, 0)
	end
end

-- The run token lives in a workspace attribute, so a stop() from a fresh clone of the kit also
-- stops a loop started by an older clone (each clone has its own module state).
Kit._rt = nil
local function token()
	return workspace:GetAttribute("SK_Token") or 0
end
local function bump()
	local n = token() + 1
	workspace:SetAttribute("SK_Token", n)
	return n
end

-- Decal textures load asynchronously: a face used for the first time would show the previous face
-- for a few frames. Preload every face, effect sprite and texture the film can show.
local function preload(rt)
	local list = {}
	for _, id in Kit.Faces.IDS do
		table.insert(list, id)
	end
	for _, id in Kit.Fx.IMG do
		table.insert(list, id)
	end
	for _, m in rt.models do
		table.insert(list, m)
	end
	for _, m in rt.props do
		table.insert(list, m)
	end
	pcall(function()
		game:GetService("ContentProvider"):PreloadAsync(list)
	end)
end

local function begin(id, roll)
	Kit.stop()
	game:GetService("Selection"):Set({})
	local film = Kit.film(id)
	local rt = Player.prepare(film)
	rt.roll = roll or 0
	preload(rt)
	Kit._rt = rt
	return film, rt
end

-- Pose frame t of a film into the Studio viewport (portrait framing with black side bars).
function Kit.preview(id, t, opts)
	opts = opts or {}
	local film, rt = Kit._rt and Kit._rt.film.id == id and Kit._rt.film, Kit._rt
	if not film or opts.fresh then
		film, rt = begin(id)
	end
	local lay = Player.layout(false)
	local g = overlayGui()
	if opts.bars ~= false then
		bars(g, lay, Color3.fromRGB(12, 12, 12))
	end
	local camCF, fov, shot = Player.render(rt, t)
	Player.applyCamera(camCF, fov, lay)
	return string.format("t=%.2f shot %s-%s set=%s", t, shot.t0, shot.t1, shot.set)
end

-- Live playback in the viewport (real time, portrait). For checking timing by eye.
function Kit.play(id, from, to)
	local film, rt = begin(id)
	local my = bump()
	local lay = Player.layout(false)
	local g = overlayGui()
	bars(g, lay, Color3.fromRGB(12, 12, 12))
	from = from or 0
	to = to or film.duration
	task.spawn(function()
		local t0 = os.clock()
		while token() == my do
			local t = from + (os.clock() - t0)
			if t >= to then
				break
			end
			local camCF, fov = Player.render(rt, t)
			Player.applyCamera(camCF, fov, lay)
			task.wait()
		end
	end)
	return "playing " .. id
end

-- Time-sliced recording for tools/record.py:
--   1. calibration: film rect magenta, barcode all white, for `calib` seconds
--   2. each film frame (fps) is held for `hold` RENDERED frames with its index in the barcode
--   3. done: film rect green for 1 s, then restore
-- Progress: workspace attributes SK_RecState ("calib" | "rec" | "done"), SK_RecFrame, SK_RecFrames.
function Kit.record(id, opts)
	opts = opts or {}
	local film, rt = begin(id, 90) -- sideways: billboards counter-rotate by the camera roll
	local my = bump()
	local fps = opts.fps or 60
	local hold = opts.hold or 2 -- rendered frames per film frame (not script ticks)
	local from = opts.from or 0
	local to = opts.to or film.duration
	local times = opts.times -- stills mode: show exactly these moments, one per barcode index
	local nframes = times and #times or math.floor((to - from) * fps + 0.5)
	local lay = Player.layout(true)
	local g = overlayGui()
	bars(g, lay)
	local cells = barcodeCells(g, lay)
	local cover = frame(g, lay.x0, lay.y0, lay.w, lay.h, Color3.fromRGB(255, 0, 255), 4)
	workspace:SetAttribute("SK_RecFrames", nframes)
	workspace:SetAttribute("SK_RecFrame", 0)
	workspace:SetAttribute("SK_RecState", "calib")
	workspace:SetAttribute("SK_RecLayout", string.format("%d,%d,%d,%d,%d,%d", lay.x0, lay.y0, lay.w, lay.h, lay.vw, lay.vh))
	task.spawn(function()
		local ok, err = pcall(function()
			setBarcode(cells, 65535)
			-- warm-up behind the magenta cover: visit every shot once so SurfaceGuis, billboards and
			-- decals are rasterised before frame 0 (first-time GUIs otherwise render blank for a moment)
			for _, shot in film.shots do
				for _, k in { 0.15, 0.6 } do
					local camCF, fov = Player.render(rt, shot.t0 + (shot.t1 - shot.t0) * k)
					Player.applyCamera(camCF, fov, lay)
					renders(1)
				end
			end
			local c0 = os.clock()
			while os.clock() - c0 < (opts.calib or 2) and token() == my do
				local camCF, fov = Player.render(rt, times and times[1] or from)
				Player.applyCamera(camCF, fov, lay)
				task.wait()
			end
			cover.Visible = false
			workspace:SetAttribute("SK_RecState", "rec")
			for i = 0, nframes - 1 do
				if token() ~= my then
					return
				end
				local t = times and times[i + 1] or (from + i / fps)
				local camCF, fov = Player.render(rt, t)
				Player.applyCamera(camCF, fov, lay)
				setBarcode(cells, i)
				workspace:SetAttribute("SK_RecFrame", i)
				renders(hold)
			end
			cover.BackgroundColor3 = Color3.fromRGB(0, 255, 0)
			cover.Visible = true
			setBarcode(cells, 65534)
			workspace:SetAttribute("SK_RecState", "done")
			task.wait(1.2)
		end)
		if not ok then
			workspace:SetAttribute("SK_RecState", "error: " .. tostring(err))
			warn("SkitKit.record: " .. tostring(err))
		end
		if token() == my then
			Kit.stop()
		else
			-- interrupted by a newer run or a stop(): that call already restored the lighting,
			-- so only tidy up this run's own actors and effects
			for _, rig in rt.rigs do
				rig:park()
			end
			rt.fx:begin()
			rt.fx:finish()
		end
	end)
	return string.format("recording %s: %d frames, hold %d, layout %s", id, nframes, hold, workspace:GetAttribute("SK_RecLayout"))
end

function Kit.stop()
	bump()
	Player.restore(Kit._rt)
	Kit._rt = nil
	local g = CoreGui:FindFirstChild("SK_Overlay")
	if g then
		g:Destroy()
	end
	local cam = workspace.CurrentCamera
	cam.CameraType = Enum.CameraType.Fixed
	cam.FieldOfView = 70
	return "stopped"
end

return Kit
