--!nocheck
-- DEMO 1 :: "Grandma's slipper never misses" (16.8 s voice, 21 shots)
-- Format beats: hook + rule (0-1.6), escalation montage (ocean, bus), hit + launch, literal gag
-- (next week's news, missile), "I said, bro", ominous look, callback punchline.
local V = Vector3.new
local CF = CFrame.new
local A = CFrame.Angles
local r = math.rad

local GRAN_A = V(-5, 0, -3.5) -- in front of the sofa and back window
local GRAN_THROW = V(-9.5, 0, -2) -- facing the side window
local KID = V(3.5, 0, -5) -- TV behind him
local COUSIN = V(0, 0, -2) -- Canada, welcome sign behind-right
local HOLD = CF(0, -0.55, 0) * A(-math.pi / 2, 0, 0) -- slipper held toe-up in the right hand
local PAPER = CF(-1, 5.2, -6) * A(0, math.pi, 0)

local film = {
	id = "slipper",
	duration = 17.04,
	cast = { grandma = "Grandma", cousin = "Cousin", kid = "Kid" },
	props = { slipper = "Slipper", helmet = "Helmet", paper = "Newspaper", bus = "Bus" },
	cues = {
		{ t = 0.93, sfx = "sparkle" },
		{ t = 2.4, sfx = "pop" },
		{ t = 4.76, sfx = "whoosh" },
		{ t = 5.24, sfx = "crash", gain = -11 },
		{ t = 5.88, sfx = "whoosh" },
		{ t = 7.5, sfx = "whoosh" },
		{ t = 8.45, sfx = "impact", gain = -6 },
		{ t = 9.5, sfx = "boing" },
		{ t = 10.4, sfx = "whoosh" },
		{ t = 13.66, sfx = "zip" },
		{ t = 14.42, sfx = "dun", gain = -7 },
		{ t = 15.47, sfx = "thud", gain = -10 },
	},
}

film.shots = {
	-- 00 "My grandma's slipper"
	{ t0 = 0.00, t1 = 0.83, set = "Home",
		cam = { shot = "MS", on = "grandma", angle = -12, tilt = 10, move = "push", amount = 0.14, look = V(-0.5, 1.1, 0) },
		actors = { grandma = { at = GRAN_A, keys = { { 0, "holdUp", face = "smug" } } } },
		props = { slipper = { hand = "grandma", grip = HOLD } } },
	-- 01 "never misses."
	{ t0 = 0.83, t1 = 1.65, set = "Home",
		cam = { on = "slipper", dir = V(0.3, 0, 1), dist = 3.2, tilt = 3, move = "push", amount = 0.22 },
		actors = { grandma = { at = GRAN_A, keys = { { 0, "holdUp", face = "smug" } } } },
		props = { slipper = { hand = "grandma", grip = HOLD } },
		fx = { { "rays", t = 0.04, dur = 0.78, at = "slipper", size = 4.2 }, { "glint", t = 0.1, dur = 0.6, at = "slipper", size = 1.9, lift = 0.4 } } },
	-- 02 "My cousin said a"
	{ t0 = 1.65, t1 = 2.32, set = "Canada",
		cam = { shot = "MCU", on = "cousin", angle = -18, move = "push" },
		actors = { cousin = { at = COUSIN, keys = { { 0, "talk", face = "goofy" } } } } },
	-- 03 "bad word in Canada."
	{ t0 = 2.32, t1 = 3.52, set = "Canada",
		cam = { shot = "FULL", on = "cousin", angle = -24, tilt = 4, move = "push", amount = 0.08 },
		actors = { cousin = { at = COUSIN, keys = { { 0, "talk2", face = "laugh" }, { 0.35, "laugh", face = "laugh" } } } },
		fx = { { "say", t = 0.05, dur = 0.95, at = "cousin", text = "#$%&!", size = 2.4, lift = 0.25 } } },
	-- 04 "Grandma took off her"
	{ t0 = 3.52, t1 = 4.33, set = "Home",
		cam = { shot = "MCU", on = "grandma", angle = -10, tilt = 12, move = "push" },
		actors = { grandma = { at = GRAN_A, keys = { { 0, "idle", face = "glare" }, { 0.36, "grab", face = "angry", blend = 0.14 }, { 0.62, "holdUp", face = "angry" } } } },
		props = { slipper = { hand = "grandma", grip = HOLD, from = 0.62 } } },
	-- 05 "slipper and threw it"
	{ t0 = 4.33, t1 = 5.08, set = "Home",
		cam = { shot = "FULL", on = "grandma", angle = 75, tilt = 4, move = "push", amount = 0.1 },
		actors = { grandma = { at = GRAN_THROW, yaw = -90, keys = { { 0, "throwBack", face = "angry" }, { 0.4, "throw", face = "yell", blend = 0.07 } } } },
		props = { slipper = { hand = "grandma", grip = HOLD, release = 0.43, vel = V(-58, 5, 0), spin = V(900, 0, 240) } } },
	-- 06 "out the window."
	{ t0 = 5.08, t1 = 5.83, set = "Home",
		cam = { from = V(-4, 4.6, 7.5), at = V(-12.5, 4.6, -2), move = "push", amount = 0.08 },
		actors = { grandma = { at = GRAN_THROW, yaw = -90, keys = { { 0, "throw", face = "yell" } } } },
		props = { slipper = { path = { { 0, V(-12.2, 5.6, -2) }, { 0.17, V(-14.9, 5.7, -2), ease = "linear" } }, spin = V(900, 0, 0), to = 0.17 } },
		fx = { { "shards", t = 0.15, dur = 0.6, at = V(-14.3, 5.6, -2), dir = V(0.8, 0.9, 0), power = 0.55, count = 16, colors = { Color3.fromRGB(205, 235, 255), Color3.fromRGB(255, 255, 255) } } } },
	-- 07 "It flew over the ocean,"
	{ t0 = 5.83, t1 = 6.96, set = "Ocean",
		cam = { on = "slipper", dir = V(0.12, 0, 1), dist = 6, tilt = -12, track = true, move = "static", fov = 55 },
		props = { slipper = { at = A(0, math.pi / 2, 0), path = { { 0, V(30, 7, 0) }, { 1.13, V(-28, 7.6, 0), ease = "linear" } }, rot = { { 0, V(0, 0, -20) }, { 1.13, V(0, 0, 25) } } } },
		fx = { { "lines", t = 0, dur = 1.13, speed = 3 } } },
	-- 08 "turned left at a bus,"
	{ t0 = 6.96, t1 = 8.11, set = "City",
		cam = { from = V(36, 3.4, 1.5), at = V(0, 3.8, 2.5), move = "push", amount = 0.06, fov = 46 },
		props = {
			bus = { path = { { 0, V(-62, 0, 4) }, { 1.15, V(-10, 0, 4), ease = "linear" } } },
			slipper = { at = A(0, math.pi / 2, 0), path = { { 0, V(31, 6, 2) }, { 0.5, V(-3, 5.4, 2.5), ease = "linear" }, { 0.72, V(-6, 5.2, 8), ease = "out" }, { 1.15, V(-9, 5, 26), ease = "inq" } }, spin = V(0, 300, 0) },
		} },
	-- 09 "and hit him right"
	{ t0 = 8.11, t1 = 8.75, set = "Canada",
		cam = { shot = "MCU", on = "cousin", angle = -10, move = "push", shakes = { { 0.34, 2.6, 0.3 } } },
		actors = { cousin = { at = COUSIN, keys = { { 0, "talk", face = "goofy" }, { 0.35, "dazed", face = "shocked", blend = 0.06 } } } },
		props = { slipper = { path = { { 0, V(0.7, 5.2, 7) }, { 0.34, V(0.1, 4.6, -1.5), ease = "linear" }, { 0.64, V(1.8, 8.5, 1.5), ease = "out" } }, spin = V(800, 0, 0) } },
		fx = { { "stars", t = 0.36, dur = 0.28, at = "cousin" } } },
	-- 10 "in the head."
	{ t0 = 8.75, t1 = 9.35, set = "Canada",
		cam = { shot = "CU", on = "cousin", angle = 15, move = "push", amount = 0.1, roll = 6 },
		actors = { cousin = { at = COUSIN, keys = { { 0, "dazed", face = "dizzy" } } } },
		fx = { { "stars", t = 0, dur = 0.6, at = "cousin" } } },
	-- 11 "He flew so far,"
	{ t0 = 9.35, t1 = 10.39, set = "Canada",
		cam = { shot = "WIDE", on = "cousin", angle = -20, tilt = -2, move = "static" },
		actors = { cousin = { at = COUSIN, keys = { { 0, "dazed", face = "dizzy" } }, faces = { { 0.15, "scream" } },
			launch = { t = 0.15, vel = V(0, 40, -80), spin = V(620, 210, 90), g = 10 } } },
		fx = { { "puff", t = 0.12, dur = 0.6, at = "cousin.feet", dir = V(0, 1, 0), reach = 3, count = 10, spread = 0.9, streaks = 0 } } },
	-- 12 "he landed in"
	{ t0 = 10.39, t1 = 10.97, set = "Home",
		cam = { from = V(-1, 5.2, 3), at = V(-1, 5.2, -6), move = "static" },
		props = { paper = { at = PAPER, path = { { 0, V(-1, 5.2, -16) }, { 0.45, V(-1, 5.2, -6), ease = "out" } }, rot = { { 0, V(0, 0, 900) }, { 0.45, V(0, 0, 0), ease = "out" } } } } },
	-- 13 "next week's news."
	{ t0 = 10.97, t1 = 11.95, set = "Home",
		cam = { from = V(-1, 5.3, 1.2), at = V(-1, 5.2, -6), move = "push", amount = 0.15 },
		props = { paper = { at = PAPER } } },
	-- 14 "I said,"
	{ t0 = 11.95, t1 = 12.48, set = "Home",
		cam = { shot = "MCU", on = "kid", angle = 8, move = "push" },
		actors = { kid = { at = KID, yaw = -10, keys = { { 0, "idle", face = "deadpan" } } } } },
	-- 15 "bro,"
	{ t0 = 12.48, t1 = 12.88, set = "Home",
		cam = { shot = "CU", on = "kid", angle = -14, move = "push", amount = 0.1 },
		actors = { kid = { at = KID, yaw = -10, keys = { { 0, "idle", face = "deadpan" } } } } },
	-- 16 "that's a slipper,"
	{ t0 = 12.88, t1 = 13.62, set = "Home",
		cam = { shot = "MS", on = "kid", angle = 12, move = "push" },
		actors = { kid = { at = KID, yaw = -10, keys = { { 0, "talk", face = "deadpan" }, { 0.32, "talk2", face = "smug" } } } } },
	-- 17 "not a missile."
	{ t0 = 13.62, t1 = 14.36, set = "Ocean",
		cam = { on = "slipper", dir = V(0.35, 0, 1), dist = 9, tilt = -4, track = true, move = "static", fov = 55 },
		props = { slipper = { at = A(0, math.pi / 2, 0), path = { { 0, V(20, 9, -4) }, { 0.74, V(-20, 12, -4), ease = "linear" } } } },
		fx = { { "trail", t = 0, dur = 0.74, points = { V(20, 9, -4), V(-20, 12, -4) }, draw = 1, count = 70, size = 1.1, wobble = 0.15, color = Color3.fromRGB(235, 235, 240) },
			{ "lines", t = 0, dur = 0.74, speed = 3 } } },
	-- 18 "Grandma looked at me."
	{ t0 = 14.36, t1 = 15.42, set = "Home",
		cam = { shot = "CU", on = "grandma", angle = 0, tilt = 14, move = "push", amount = 0.2, ease = "smooth" },
		actors = { grandma = { at = GRAN_A, keys = {
			{ 0, { head = { yaw = 70, pitch = 2 }, ra = { aim = V(0.3, 0.85, -0.45) } }, face = "neutral" },
			{ 0.28, { head = { pitch = -4 }, ra = { aim = V(0.3, 0.85, -0.45) } }, face = "glare", blend = 0.6, ease = "smooth" },
		} } },
		props = { slipper = { hand = "grandma", grip = HOLD } } },
	-- 19 "Now I wear a"
	{ t0 = 15.42, t1 = 15.97, set = "Home",
		cam = { shot = "MCU", on = "kid", angle = 0, tilt = 4, move = "push" },
		actors = { kid = { at = V(8, 0, -0.75), keys = { { 0, "sit", face = "deadpan" } } } },
		props = { helmet = { head = "kid", grip = CF(0, 0.6, 0.08) }, slipper = { head = "kid", grip = CF(0.2, 1.45, 0.1) * A(0.5, 0.4, 0.25) } } },
	-- 20 "helmet to dinner."
	{ t0 = 15.97, t1 = 17.04, set = "Home",
		cam = { on = "kid", dist = 11, angle = -32, tilt = -10, move = "push", amount = 0.06, look = V(1.2, -0.6, 0) },
		actors = {
			kid = { at = V(8, 0, -0.75), keys = { { 0, "sit", face = "deadpan" } } },
			grandma = { at = V(11.9, 0, 1.2), yaw = -90, keys = { { 0, "sit", face = "smug" } } },
		},
		props = { helmet = { head = "kid", grip = CF(0, 0.6, 0.08) }, slipper = { head = "kid", grip = CF(0.2, 1.45, 0.1) * A(0.5, 0.4, 0.25) } } },
}

function film.setup(K, force)
	local L = K.SetLib
	local made = {}
	for _, s in { "Home", "Canada", "Ocean", "City" } do
		if L.ensure("set", s, force) then
			table.insert(made, s)
		end
	end
	for _, p in { "Slipper", "Helmet", "Bus" } do
		if L.ensure("prop", p, force) then
			table.insert(made, p)
		end
	end
	if L.ensure("prop", "Newspaper", force, { masthead = "NEXT WEEK'S NEWS", date = "FRIDAY, OCTOBER 31", headline = "KID LANDS FROM CANADA", sub = "Witnesses report a slipper." }) then
		table.insert(made, "Newspaper")
	end
	for _, c in L.buildCast({ "Grandma", "Cousin", "Kid" }, force) do
		table.insert(made, c)
	end
	return "slipper setup: " .. (#made > 0 and table.concat(made, ", ") or "nothing new")
end

return film
