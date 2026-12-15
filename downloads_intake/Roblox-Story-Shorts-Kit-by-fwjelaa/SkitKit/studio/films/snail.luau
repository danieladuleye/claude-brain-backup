--!nocheck
-- DEMO 3 :: "The new kid says he's the fastest in school" (14.8 s voice, 18 shots)
-- Format beats: brag, "I said, bro" x2 with literal cutaways (snail race, skateboard, going backwards),
-- the challenge, Gorilla-Dad stands up... and up... and up (bigger rig each beat), callback punchline.
local V = Vector3.new
local A = CFrame.Angles

local NEWKID = V(2, 0, -2)
local KID = V(6, 0, -1)
local BENCH = V(-14, 0, -8.3)
local SNAIL_FWD = A(0, -math.pi / 2, 0) -- snail's head toward +X (the race direction)

local film = {
	id = "snail",
	duration = 15.04,
	cast = { newkid = "NewKid", kid = "Kid", dad = "Dad", dadbig = "DadBig", dadhuge = "DadHuge" },
	props = { snail = "Snail" },
	cues = {
		{ t = 1.05, sfx = "sparkle" },
		{ t = 3.05, sfx = "whoosh" },
		{ t = 3.95, sfx = "ding", gain = -12 },
		{ t = 5.42, sfx = "sparkle" },
		{ t = 6.6, sfx = "boing", gain = -12 },
		{ t = 8.2, sfx = "thud" },
		{ t = 9.85, sfx = "dun", gain = -8 },
		{ t = 10.75, sfx = "thud", gain = -5 },
		{ t = 11.65, sfx = "impact", gain = -5 },
		{ t = 12.65, sfx = "zip" },
		{ t = 13.95, sfx = "sparkle" },
		{ t = 14.0, sfx = "pop", gain = -12 },
	},
}

film.shots = {
	-- 00 "The new kid says he's"
	{ t0 = 0.00, t1 = 0.92, set = "Track",
		cam = { shot = "MCU", on = "newkid", angle = 15, tilt = 12, move = "push" },
		actors = { newkid = { at = NEWKID, keys = { { 0, "flex", face = "smug" } } } } },
	-- 01 "the fastest in school."
	{ t0 = 0.92, t1 = 2.09, set = "Track",
		cam = { shot = "FULL", on = "newkid", angle = -18, tilt = 8, move = "push", amount = 0.1 },
		actors = { newkid = { at = NEWKID, keys = { { 0, "pointSelf", face = "smug" }, { 0.6, "flex", face = "grin" } } } },
		fx = { { "rays", t = 0.1, dur = 1.07, at = "newkid", size = 5 } } },
	-- 02 "I said,"
	{ t0 = 2.09, t1 = 2.62, set = "Track",
		cam = { shot = "MCU", on = "kid", angle = 10, move = "push" },
		actors = { kid = { at = KID, yaw = -20, keys = { { 0, "idle", face = "deadpan" } } } } },
	-- 03 "bro,"
	{ t0 = 2.62, t1 = 3.01, set = "Track",
		cam = { shot = "CU", on = "kid", angle = -14, move = "push", amount = 0.1 },
		actors = { kid = { at = KID, yaw = -20, keys = { { 0, "idle", face = "deadpan" } } } } },
	-- 04 "you lost a race"
	{ t0 = 3.01, t1 = 3.66, set = "Track",
		cam = { on = "snail", dir = V(0.15, 0, 1), dist = 12, tilt = -6, track = true, move = "static", look = V(-1.2, 0.8, 0) },
		actors = { newkid = { path = { { 0, V(-17, 0, -2.4), yaw = 90 }, { 0.65, V(-6, 0, -2.4), yaw = 90, run = true, ease = "linear" } },
			keys = { { 0, "idle", face = "angry" } } } },
		props = { snail = { at = SNAIL_FWD, path = { { 0, V(-13, 0, 2.4) }, { 0.65, V(-1, 0, 2.4), ease = "linear" } } } },
		fx = { { "lines", t = 0, dur = 0.65, speed = 3 } } },
	-- 05 "to a snail."
	{ t0 = 3.66, t1 = 4.38, set = "Track",
		cam = { from = V(41, 1.7, 3.5), at = V(28, 2.2, 0.5), move = "push", amount = 0.06 },
		actors = { newkid = { path = { { 0, V(19, 0, -2.4), yaw = 90 }, { 0.72, V(26.5, 0, -2.4), yaw = 90, run = true, ease = "linear" } },
			keys = { { 0, "panicRun", face = "shocked" } } } },
		props = { snail = { at = SNAIL_FWD, path = { { 0, V(26, 0, 2.4) }, { 0.72, V(33, 0, 2.4), ease = "linear" } } } },
		fx = { { "shards", t = 0.3, dur = 0.42, at = V(30.5, 8.6, 0), dir = V(0, 0.5, 0), power = 0.7, count = 22, colors = { Color3.fromRGB(255, 220, 0), Color3.fromRGB(80, 200, 255), Color3.fromRGB(255, 90, 120) } } } },
	-- 06 "He said,"
	{ t0 = 4.38, t1 = 4.98, set = "Track",
		cam = { shot = "MCU", on = "newkid", angle = -10, tilt = 10, move = "push" },
		actors = { newkid = { at = NEWKID, keys = { { 0, "talk", face = "angry" } } } } },
	-- 07 "The snail had a skateboard."
	{ t0 = 4.98, t1 = 5.94, set = "Track",
		cam = { on = "snail", dir = V(0.8, 0, 1), dist = 6.8, tilt = 8, move = "push", amount = 0.15, look = V(0, 1.0, 0) },
		props = { snail = { at = SNAIL_FWD, path = { { 0, V(0, 0, 2.4) }, { 0.96, V(1.4, 0, 2.4), ease = "linear" } } } },
		fx = { { "glint", t = 0.45, dur = 0.5, at = "snail", off = V(0.9, -0.9, 0), size = 1.4 } } },
	-- 08 "I said,"
	{ t0 = 5.94, t1 = 6.52, set = "Track",
		cam = { shot = "MCU", on = "kid", angle = -8, tilt = 6, move = "push" },
		actors = { kid = { at = KID, yaw = -20, keys = { { 0, "talk", face = "deadpan" } } } } },
	-- 09 "it was going backwards."
	{ t0 = 6.52, t1 = 7.67, set = "Track",
		cam = { from = V(0, 2.6, 14), at = V(0, 1.8, 0), move = "push", amount = 0.06 },
		actors = { newkid = { path = { { 0, V(-9, 0, -2.4), yaw = 90 }, { 1.15, V(7, 0, -2.4), yaw = 90, run = true, ease = "linear" } },
			keys = { { 0, "idle", face = "grin" } } } },
		props = { snail = { at = SNAIL_FWD, path = { { 0, V(4, 0, 2.4) }, { 1.15, V(-3, 0, 2.4), ease = "linear" } } } } },
	-- 10 "He got mad and said,"
	{ t0 = 7.67, t1 = 8.81, set = "Track",
		cam = { shot = "MCU", on = "newkid", angle = 10, tilt = 10, move = "push", shakes = { { 0.55, 1.6, 0.25 } } },
		actors = { newkid = { at = NEWKID, hop = { t = 0.42, h = 0.7, dur = 0.22 },
			keys = { { 0, "idle", face = "angry" }, { 0.4, { head = { pitch = -8 }, ra = { aim = V(0.5, -0.8, 0.3) }, la = { aim = V(-0.5, -0.8, 0.3) } }, face = "yell" } } } },
		fx = { { "anger", t = 0.25, dur = 0.85, at = "newkid", size = 3.4 } } },
	-- 11 "I'll race your dad."
	{ t0 = 8.81, t1 = 9.50, set = "Track",
		cam = { shot = "MS", on = "newkid", angle = 25, tilt = 6, move = "push" },
		actors = { newkid = { at = NEWKID, yaw = -35, keys = { { 0, "point", face = "yell" } } } } },
	-- 12 "Dad stood up."
	{ t0 = 9.50, t1 = 10.67, set = "Track",
		cam = { shot = "FULL", on = "dad", angle = 12, tilt = 12, dist = 10, follow = true, move = "push", amount = 0.08 },
		actors = { dad = { path = { { 0, BENCH }, { 0.32, BENCH }, { 0.6, BENCH + V(0, 0, 1.3) } },
			keys = { { 0, "sit", face = "glare" }, { 0.32, "idle", face = "glare", blend = 0.25, ease = "smooth" } } } } },
	-- 13 "And up."
	{ t0 = 10.67, t1 = 11.58, set = "Track",
		cam = { shot = "FULL", on = "dadbig", angle = 6, tilt = 20, dist = 15, look = V(0, -2.5, 0), move = "tilt", amount = 9 },
		actors = { dadbig = { at = BENCH + V(0, 0, 3), keys = { { 0, "idle", face = "glare" } } } } },
	-- 14 "And up."
	{ t0 = 11.58, t1 = 12.11, set = "Track",
		cam = { from = V(-2.5, 2.2, 13), at = V(-12.5, 11, -3.8), move = "push", amount = 0.05, fov = 55 },
		actors = {
			dadhuge = { at = BENCH + V(0, 0, 4.5), keys = { { 0, "idle", face = "glare" } } },
			newkid = { at = V(-6, 0, 5), yaw = -143, keys = { { 0, "defend", face = "terrified" } } },
		} },
	-- 15 "The new kid"
	{ t0 = 12.11, t1 = 12.60, set = "Track",
		cam = { shot = "CU", on = "newkid", angle = 6, tilt = 8, move = "push", amount = 0.12, shake = 0.6 },
		actors = { newkid = { at = NEWKID, keys = { { 0, "defend", face = "terrified" }, { 0.28, "handsOnHead", face = "scream", blend = 0.08 } } } } },
	-- 16 "ran so fast,"
	{ t0 = 12.60, t1 = 13.58, set = "Track",
		cam = { on = "newkid", dir = V(0.05, 0, 1), dist = 11, tilt = -4, track = true, move = "static", look = V(0, -0.8, 0) },
		actors = { newkid = { path = { { 0, V(-8, 0, 0), yaw = 90 }, { 0.98, V(28, 0, 0), yaw = 90, run = true, ease = "linear" } },
			keys = { { 0, "panicRun", face = "scream" } } } },
		fx = { { "lines", t = 0, dur = 0.98, speed = 4, count = 18 } } },
	-- 17 "he finally beat the snail."
	{ t0 = 13.58, t1 = 15.04, set = "Track",
		cam = { from = V(46, 2.6, -6), at = V(32, 2.2, 0.5), move = "push", amount = 0.06 },
		actors = { newkid = { path = { { 0, V(12, 0, -2.4), yaw = 90 }, { 0.38, V(34, 0, -2.4), yaw = 90, run = true, ease = "linear" }, { 0.6, V(37, 0, -2.4), yaw = 60, ease = "out" } },
			keys = { { 0, "panicRun", face = "scream" }, { 0.5, "handsUp", face = "happy", blend = 0.1 } } } },
		props = { snail = { at = SNAIL_FWD, path = { { 0, V(25, 0, 2.4) }, { 1.46, V(27.5, 0, 2.4), ease = "linear" } } } },
		fx = { { "shards", t = 0.32, dur = 0.9, at = V(30.5, 8.6, -1), dir = V(0, 0.5, 0), power = 0.8, count = 26, colors = { Color3.fromRGB(255, 220, 0), Color3.fromRGB(80, 200, 255), Color3.fromRGB(255, 90, 120) } } } },
}

function film.setup(K, force)
	local L = K.SetLib
	local made = {}
	if L.ensure("set", "Track", force) then
		table.insert(made, "Track")
	end
	if L.ensure("prop", "Snail", force) then
		table.insert(made, "Snail")
	end
	for _, c in L.buildCast({ "NewKid", "Kid", "Dad", "DadBig", "DadHuge" }, force) do
		table.insert(made, c)
	end
	return "snail setup: " .. (#made > 0 and table.concat(made, ", ") or "nothing new")
end

return film
