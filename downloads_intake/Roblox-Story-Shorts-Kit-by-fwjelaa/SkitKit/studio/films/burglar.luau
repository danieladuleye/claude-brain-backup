--!nocheck
-- DEMO 2 :: "A burglar broke into our house at 3 AM" (17.6 s voice, 19 shots)
-- Format beats: night setup + clock insert, sneak montage, the precious object (rays + glint),
-- "I said, bro", the vanish gag, Gorilla-Dad reveal behind him, slow turn, silent glare, run, punchline.
local V = Vector3.new
local CF = CFrame.new
local A = CFrame.Angles

local GRIP = CF(0, -0.35, -0.1) * A(math.rad(-90), 0, 0) -- shake upright in the hand
local FRIDGE = V(11.2, 0, -5.0) -- burglar's spot in front of the fridge
local DAD_BEHIND = V(12.6, 0, -7.0) -- between him and the fridge, over his left shoulder
local KID = V(-3, 0, -3)

local film = {
	id = "burglar",
	duration = 17.87,
	cast = { burglar = "Burglar", kid = "Kid", dad = "Dad" },
	props = { shake = "Shake", clock = "Clock", door = "CellDoor" },
	cues = {
		{ t = 1.35, sfx = "ding", gain = -12 },
		{ t = 5.35, sfx = "sparkle" },
		{ t = 9.75, sfx = "pop", gain = -10 },
		{ t = 9.9, sfx = "slurp" },
		{ t = 11.2, sfx = "slurp" },
		{ t = 13.9, sfx = "dun", gain = -7 },
		{ t = 15.2, sfx = "zip" },
		{ t = 17.25, sfx = "crash", gain = -12 },
	},
}

film.shots = {
	-- 00 "A burglar broke"
	{ t0 = 0.00, t1 = 0.86, set = "HouseFront",
		cam = { from = V(9, 3.2, 15), at = V(-4, 3.2, -5), move = "push", amount = 0.08 },
		actors = { burglar = { path = { { 0, V(-1, 0, 5), yaw = -150 }, { 0.86, V(-5.5, 0, -4), yaw = -150, walk = true } },
			keys = { { 0, "sneak", face = "suspicious" } } } } },
	-- 01a "into our house"
	{ t0 = 0.86, t1 = 1.25, set = "HouseFront",
		cam = { from = V(-1, 3.4, 4.5), at = V(-7.5, 3.6, -8.6), move = "push", amount = 0.08 },
		actors = { burglar = { path = { { 0, V(-7.5, 0, -6.8), yaw = 180 }, { 0.36, V(-7.5, 2.6, -9.4), yaw = 180 } },
			keys = { { 0, "jump", face = "smug" } } } } },
	-- 01b "at 3 AM."
	{ t0 = 1.25, t1 = 2.20, set = "HomeNight",
		cam = { on = "clock", dir = V(0.15, 0, 1), dist = 5.2, tilt = 6, move = "push", amount = 0.2 },
		props = { clock = { at = CF(-11, 2.3, -9.4) * A(0, math.pi, 0) } } },
	-- 02 "He tiptoed past the TV,"
	{ t0 = 2.20, t1 = 3.56, set = "HomeNight",
		cam = { shot = "FULL", on = "burglar", dir = V(0.25, 0, 1), tilt = 2, track = true, move = "static" },
		actors = { burglar = { path = { { 0, V(-1, 0, -7.2), yaw = 90 }, { 1.36, V(6.5, 0, -7.2), yaw = 90, walk = true } },
			keys = { { 0, "sneak", face = "suspicious" } } } } },
	-- 03 "past the fridge,"
	{ t0 = 3.56, t1 = 4.38, set = "HomeNight",
		cam = { shot = "MS", on = "burglar", dir = V(-0.35, 0, 1), tilt = 6, follow = true, move = "push", amount = 0.06 },
		actors = { burglar = { path = { { 0, V(7.5, 0, -5.6), yaw = 90 }, { 0.82, V(11.2, 0, -5.0), yaw = 150, walk = true } },
			keys = { { 0, "sneak", face = "suspicious" }, { 0.5, "sneak", face = "smug" } } } } },
	-- 04 "and grabbed my"
	{ t0 = 4.38, t1 = 4.90, set = "HomeNight",
		cam = { shot = "FULL", on = "burglar", dir = V(1, 0, 0.8), dist = 7.5, tilt = 6, move = "push" },
		actors = { burglar = { at = FRIDGE, yaw = -150, keys = { { 0, "reach", face = "smug" }, { 0.2, "holdOne", face = "smug", blend = 0.1 } } } },
		props = { shake = { hand = "burglar", grip = GRIP, from = 0.2 } } },
	-- 05 "dad's protein shake."
	{ t0 = 4.90, t1 = 6.05, set = "HomeNight",
		cam = { on = "shake", dir = V(0.25, 0, 1), dist = 3.6, tilt = 3, move = "push", amount = 0.18 },
		actors = { burglar = { at = FRIDGE, keys = { { 0, "holdUp", face = "grin" } } } },
		props = { shake = { hand = "burglar", grip = GRIP } },
		fx = { { "rays", t = 0.05, dur = 1.1, at = "shake", size = 4.4 }, { "glint", t = 0.38, dur = 0.6, at = "shake", size = 1.8, lift = 0.6 } } },
	-- 06 "I said,"
	{ t0 = 6.05, t1 = 6.60, set = "HomeNight",
		cam = { shot = "MCU", on = "kid", angle = 10, move = "push" },
		actors = { kid = { at = KID, yaw = 20, keys = { { 0, "idle", face = "deadpan" } } } } },
	-- 07 "bro."
	{ t0 = 6.60, t1 = 7.42, set = "HomeNight",
		cam = { shot = "CU", on = "kid", angle = -12, move = "push", amount = 0.12 },
		actors = { kid = { at = KID, yaw = 20, keys = { { 0, "idle", face = "deadpan" } } } } },
	-- 08 "Anything but that."
	{ t0 = 7.42, t1 = 8.36, set = "HomeNight",
		cam = { shot = "MS", on = "kid", angle = 8, move = "push" },
		actors = { kid = { at = KID, yaw = 20, keys = { { 0, "defend", face = "terrified" }, { 0.45, "talk2", face = "terrified" } } } } },
	-- 09 "He laughed."
	{ t0 = 8.36, t1 = 9.06, set = "HomeNight",
		cam = { shot = "MCU", on = "burglar", angle = 12, tilt = 12, move = "push" },
		actors = { burglar = { at = FRIDGE, keys = { { 0, "holdOne", face = "smug" }, { 0.15, { head = { pitch = 18 }, ra = { aim = V(0.2, -0.25, -1) }, la = { aim = V(0.45, -0.6, -0.65) }, lean = V(6, 0, 0) }, face = "laugh" } } } },
		props = { shake = { hand = "burglar", grip = GRIP } } },
	-- 10 "Then he heard"
	{ t0 = 9.06, t1 = 9.62, set = "HomeNight",
		cam = { shot = "CU", on = "burglar", angle = -8, tilt = 8, move = "push", amount = 0.14 },
		actors = { burglar = { at = FRIDGE, keys = { { 0, "holdOne", face = "laugh" }, { 0.32, { head = { yaw = -22, pitch = 4 }, ra = { aim = V(0.2, -0.25, -1) } }, face = "shocked", blend = 0.08 } } } },
		props = { shake = { hand = "burglar", grip = GRIP } } },
	-- 11 "slurping behind him."  (the shake vanishes out of his hand)
	{ t0 = 9.62, t1 = 10.71, set = "HomeNight",
		cam = { shot = "MS", on = "burglar", angle = 20, tilt = 6, move = "push" },
		actors = { burglar = { at = FRIDGE, keys = { { 0, { head = { pitch = -26 }, ra = { aim = V(0.2, -0.25, -1) } }, face = "shocked" }, { 0.5, { head = { pitch = -26, roll = 8 }, ra = { aim = V(0.2, -0.25, -1), twist = 60 } }, face = "terrified", blend = 0.15 } } } },
		props = { shake = { hand = "burglar", grip = GRIP, to = 0.12 } },
		fx = { { "puff", t = 0.1, dur = 0.4, at = "burglar.hand", dir = V(0, 1, 0), reach = 1.4, count = 7, size = 0.7, spread = 1, streaks = 0 } } },
	-- 12 "Dad was drinking the shake."
	{ t0 = 10.71, t1 = 12.01, set = "HomeNight",
		cam = { shot = "MS", on = "burglar", angle = -18, tilt = 12, dist = 7.5, move = "push", look = V(0.7, 1.7, 0) },
		actors = {
			burglar = { at = FRIDGE, keys = { { 0, "idle", face = "terrified" } } },
			dad = { at = DAD_BEHIND, keys = { { 0, "drink", face = "relieved" } } },
		},
		props = { shake = { hand = "dad", grip = GRIP } } },
	-- 13 "The burglar turned around,"
	{ t0 = 12.01, t1 = 13.22, set = "HomeNight",
		cam = { shot = "MS", on = "burglar", angle = 8, tilt = 6, move = "push", amount = 0.1, look = V(0, 0.8, 0) },
		actors = {
			burglar = { path = { { 0, FRIDGE, yaw = 0 }, { 0.35, FRIDGE, yaw = 0 }, { 1.21, FRIDGE, yaw = 150, ease = "inout" } },
				keys = { { 0, "idle", face = "terrified" } } },
			dad = { at = DAD_BEHIND, keys = { { 0, "drink", face = "glare" } } },
		},
		props = { shake = { hand = "dad", grip = GRIP } } },
	-- 14 "slowly."  (burglar's eye view, looking up at Dad)
	{ t0 = 13.22, t1 = 13.85, set = "HomeNight",
		cam = { shot = "MS", on = "dad", angle = -10, tilt = 24, dist = 6.5, move = "push", amount = 0.08 },
		actors = { dad = { at = DAD_BEHIND, keys = { { 0, "drink", face = "glare" }, { 0.3, "idle", face = "glare", blend = 0.2 } } } },
		props = { shake = { hand = "dad", grip = GRIP } } },
	-- 15 "Dad didn't say a word."
	{ t0 = 13.85, t1 = 15.07, set = "HomeNight",
		cam = { shot = "CU", on = "dad", angle = 8, tilt = 8, move = "push", amount = 0.16, ease = "smooth" },
		actors = { dad = { at = DAD_BEHIND, keys = { { 0, "idle", face = "glare" } } } },
		fx = { { "bubble", t = 0.45, dur = 0.7, at = "dad", size = 1.6, offset = V(1.0, 0.75, 0) } } },
	-- 16 "The burglar ran so fast,"
	{ t0 = 15.07, t1 = 16.48, set = "HouseFront",
		cam = { from = V(4, 2.6, 13), at = V(-1, 3, -2), move = "static", follow = true, on = "burglar" },
		actors = { burglar = { path = { { 0, V(0, 0, -8.2), yaw = 10 }, { 0.5, V(0.5, 0, -2), yaw = 10, run = true }, { 1.41, V(-14, 0, 9), yaw = -60, run = true, ease = "linear" } },
			keys = { { 0, "panicRun", face = "scream" } } } },
		fx = { { "puff", t = 0.05, dur = 0.6, at = V(0, 0, -7.5), dir = V(0, 0.4, 1), reach = 4, count = 12, spread = 0.7, streaks = 3 } } },
	-- 17 "he broke back into jail."
	{ t0 = 16.48, t1 = 17.87, set = "Jail",
		cam = { from = V(0, 4.4, 10), at = V(0, 3.4, -3), move = "push", amount = 0.08 },
		actors = { burglar = { path = { { 0, V(7, 0, 5), yaw = -55 }, { 0.5, V(0, 0, 0.5), yaw = 180, run = true }, { 0.75, V(0, 0, -4.5), yaw = 180, run = true }, { 0.95, V(0, 0, -3.2), yaw = 0 } },
			keys = { { 0, "panicRun", face = "scream" }, { 0.9, { head = { pitch = 6 }, ra = { aim = V(0.25, 0.35, -1) }, la = { aim = V(-0.25, 0.35, -1) } }, face = "relieved", blend = 0.12 } } } },
		props = { door = { path = { { 0, V(3.3, 4.85, -2) }, { 0.78, V(3.3, 4.85, -2) }, { 0.95, V(0, 4.85, -2), ease = "out" } } } } },
}

function film.setup(K, force)
	local L = K.SetLib
	local made = {}
	if L.ensure("set", "HouseFront", force) then
		table.insert(made, "HouseFront")
	end
	if L.ensure("set", "Home", force, { night = true }) then
		table.insert(made, "HomeNight")
	end
	if L.ensure("set", "Jail", force) then
		table.insert(made, "Jail")
	end
	for _, p in { "Shake", "Clock", "CellDoor" } do
		if L.ensure("prop", p, force) then
			table.insert(made, p)
		end
	end
	for _, c in L.buildCast({ "Burglar", "Kid", "Dad" }, force) do
		table.insert(made, c)
	end
	return "burglar setup: " .. (#made > 0 and table.concat(made, ", ") or "nothing new")
end

return film
