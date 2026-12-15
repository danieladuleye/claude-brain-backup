--!nocheck
-- CLIENT DEMO :: "My brother thinks bananas give him superpowers" (his own voice-over, first 22.3 s)
-- The brother is the client's own rig (Rigs.xenos_twin, from XENSOT CHARACTER.rbxm). Ends on the reveal:
-- the bully screamed because Dad was standing behind him.
local V = Vector3.new
local CF = CFrame.new
local A = CFrame.Angles

local HOLD = CF(0, -0.45, 0) -- banana sticks out of the fist along the arm
local JAR = CF(0, -1.7, -1.0) -- jar in front of the chest (relative to the head)
local KID = V(3.5, 0, -5)
local COUNTER = V(9.0, 0, -6.9)
local CAR = V(44, 1.7, -22)
local CARFRONT = V(38.3, 0, -22)
local BULLY = V(0, 0, -9.4)
local FACE_OFF = V(0, 0, -5.6)
local DAD_BACK = V(0, 0, -1.2)

local film = {
	id = "banana",
	duration = 23.2,
	cast = { bro = "Brother", kid = "Kid", dad = "Dad", dadbig = "DadBig", bully = "Bully" },
	props = { banana = "Banana", pile = "BananaPile", jar = "PickleJar", lid = "JarLid", mirror = "Mirror",
		car = "PrincipalCar", truck = "TowTruck", wallet = "Wallet", peels = "Peels" },
	-- the client's own face decals go here once he sends them, e.g. faces = { Brother = { shocked = "rbxassetid://..." } }
	-- (his shipped face 99715145409957 renders off-centre on the head in Studio, so the kit's faces are used for now)
	cues = {
		{ t = 1.0, sfx = "sparkle" },
		{ t = 3.9, sfx = "sparkle", gain = -12 },
		{ t = 6.8, sfx = "pop" },
		{ t = 7.7, sfx = "sparkle", gain = -12 },
		{ t = 12.85, sfx = "whoosh", gain = -12 },
		{ t = 13.3, sfx = "boing", gain = -12 },
		{ t = 15.0, sfx = "sparkle", gain = -12 },
		{ t = 19.4, sfx = "whoosh" },
		{ t = 19.75, sfx = "impact", gain = -8 },
		{ t = 21.95, sfx = "dun", gain = -6 },
	},
}

film.shots = {
	-- 00 "My brother thinks bananas"
	{ t0 = 0.00, t1 = 0.81, set = "Home",
		cam = { shot = "MCU", on = "bro", angle = 14, tilt = 10, move = "push" },
		actors = { bro = { at = V(-3, 0, -4), keys = { { 0, "holdUp", face = "smug" } } } },
		props = { banana = { hand = "bro", grip = HOLD } } },
	-- 01 "give him superpowers."
	{ t0 = 0.81, t1 = 2.11, set = "Home",
		cam = { on = "banana", dir = V(0.3, 0, 1), dist = 3.2, tilt = 3, move = "push", amount = 0.2 },
		actors = { bro = { at = V(-3, 0, -4), keys = { { 0, "holdUp", face = "smug" } } } },
		props = { banana = { hand = "bro", grip = HOLD } },
		fx = { { "rays", t = 0.05, dur = 1.25, at = "banana", size = 2.4 }, { "glint", t = 0.15, dur = 0.6, at = "banana", size = 1.4, lift = 0.5 } } },
	-- 02 "Dad eats 20 a day,"
	{ t0 = 2.11, t1 = 3.05, set = "Home",
		cam = { shot = "MS", on = "dad", angle = 18, tilt = 4, dist = 9.5, move = "push" },
		actors = { dad = { at = V(8, 0, -2.6), keys = { { 0, "eat", face = "happy" } } } },
		props = { banana = { hand = "dad", grip = HOLD }, pile = { at = V(8, 2.27, 0.5) } } },
	-- 03 "and dad is the"
	{ t0 = 3.05, t1 = 3.73, set = "Home",
		cam = { shot = "FULL", on = "dad", angle = -15, tilt = 12, dist = 13, move = "push" },
		actors = { dad = { at = V(0, 0, -6), keys = { { 0, "idle", face = "glare" }, { 0.2, "flex", face = "glare", blend = 0.1 } } } } },
	-- 04 "strongest man alive."
	{ t0 = 3.73, t1 = 4.79, set = "Home",
		cam = { shot = "MCU", on = "dad", angle = 10, tilt = 20, dist = 7.5, look = V(0, -0.6, 0), move = "push" },
		actors = { dad = { at = V(0, 0, -6), keys = { { 0, "flex", face = "glare" } } } },
		fx = { { "rays", t = 0.05, dur = 1.0, at = "dad", size = 7.5 } } },
	-- 05 "So my brother ate"
	{ t0 = 4.79, t1 = 5.31, set = "Home",
		cam = { shot = "MCU", on = "bro", angle = -10, tilt = 8, move = "push" },
		actors = { bro = { at = COUNTER, keys = { { 0, "eat", face = "happy" } } } },
		props = { banana = { hand = "bro", grip = HOLD } } },
	-- 06 "one and tried to"
	{ t0 = 5.31, t1 = 5.93, set = "Home",
		cam = { shot = "MS", on = "bro", angle = 12, tilt = 8, move = "push" },
		actors = { bro = { at = COUNTER, keys = { { 0, "holdOut", face = "smug" } } } },
		props = { jar = { head = "bro", grip = JAR }, lid = { head = "bro", grip = JAR * CF(0, 0.64, 0) } } },
	-- 07 "open a pickle jar."
	{ t0 = 5.93, t1 = 6.69, set = "Home",
		cam = { shot = "CU", on = "bro", angle = 15, tilt = 6, look = V(0, 0.1, 0), move = "push", shake = 0.5 },
		actors = { bro = { at = COUNTER, keys = { { 0, { head = { pitch = -6 }, ra = { aim = V(0.18, -0.15, -1) }, la = { aim = V(-0.18, -0.15, -1) }, lean = V(4, 0, 0) }, face = "angry" } } } },
		props = { jar = { head = "bro", grip = JAR }, lid = { head = "bro", grip = JAR * CF(0, 0.64, 0) } },
		fx = { { "anger", t = 0.1, dur = 0.66, at = "bro", size = 3.2 } } },
	-- 08 "It popped right open."
	{ t0 = 6.69, t1 = 7.61, set = "Home",
		cam = { on = "jar", dir = V(0.25, 0, 1), dist = 3.6, tilt = 8, move = "push", amount = 0.12 },
		props = {
			jar = { at = V(8.6, 3.78, -8.9) },
			lid = { path = { { 0, V(8.6, 4.42, -8.9) }, { 0.12, V(8.6, 4.42, -8.9) }, { 0.8, V(9.6, 10, -8.2), ease = "out" } }, spin = V(900, 300, 0) },
		},
		fx = { { "puff", t = 0.12, dur = 0.5, at = V(8.6, 4.45, -8.9), dir = V(0, 1, 0), reach = 1.6, count = 8, size = 0.6, spread = 0.9, streaks = 4 } } },
	-- 09 "He flexed at the mirror."  (seen through the mirror)
	{ t0 = 7.61, t1 = 8.59, set = "Home",
		cam = { from = V(-4, 3.8, 9.5), at = V(-4, 3.6, 1), fov = 58, move = "push", amount = 0.1 },
		actors = { bro = { at = V(-4, 0, 1), keys = { { 0, "idle", face = "smug" }, { 0.12, "flex", face = "grin", blend = 0.1 } } } },
		props = { mirror = { at = V(-4, 3.0, 3.0) } },
		fx = { { "rays", t = 0.2, dur = 0.78, at = "bro", size = 5 }, { "glint", t = 0.3, dur = 0.5, at = "bro", size = 1.4, lift = 0.9 } } },
	-- 10 "I said,"
	{ t0 = 8.59, t1 = 8.95, set = "Home",
		cam = { shot = "MCU", on = "kid", angle = 8, move = "push" },
		actors = { kid = { at = KID, yaw = -10, talk = true, keys = { { 0, "idle", face = "deadpan" } } } } },
	-- 11 "bro,"
	{ t0 = 8.95, t1 = 9.35, set = "Home",
		cam = { shot = "CU", on = "kid", angle = -14, move = "push", amount = 0.1 },
		actors = { kid = { at = KID, yaw = -10, talk = true, keys = { { 0, "idle", face = "deadpan" } } } } },
	-- 12 "mom opened that this morning."
	{ t0 = 9.35, t1 = 10.31, set = "Home",
		cam = { shot = "MS", on = "kid", angle = 12, move = "push" },
		actors = { kid = { at = KID, yaw = -10, talk = true, keys = { { 0, "talk", face = "deadpan" }, { 0.45, "shrug", face = "smug" } } } } },
	-- 13 "He ate two more"
	{ t0 = 10.31, t1 = 10.93, set = "Track",
		cam = { shot = "MS", on = "bro", angle = 10, tilt = 8, move = "push" },
		actors = { bro = { at = V(36, 0, -17), keys = { { 0, "eat", face = "happy" } } } },
		props = { banana = { hand = "bro", grip = HOLD }, peels = { at = V(36.8, 0, -16.2) } } },
	-- 14 "and tried to lift"
	{ t0 = 10.93, t1 = 11.53, set = "Track",
		cam = { from = V(42, 6.2, -20.6), at = V(38.3, 3.3, -22), fov = 55, move = "push", amount = 0.08 },
		actors = { bro = { at = CARFRONT, yaw = 90, keys = { { 0, "crouch", face = "smug" }, { 0.32, "lift", face = "angry", blend = 0.12 } } } },
		props = { car = { at = CAR } } },
	-- 15 "the principal's car."
	{ t0 = 11.53, t1 = 12.37, set = "Track",
		cam = { from = V(38.5, 3.4, -7), at = V(41.5, 2.4, -21), move = "push", amount = 0.08 },
		actors = { bro = { at = CARFRONT, yaw = 90, keys = { { 0, "lift", face = "angry" } } } },
		props = { car = { at = CAR } },
		fx = { { "anger", t = 0.1, dur = 0.74, at = "bro", size = 3.4 } } },
	-- 16 "Just then,"
	{ t0 = 12.37, t1 = 12.79, set = "Track",
		cam = { from = V(40.6, 5.4, -21.4), at = V(38.3, 3.6, -22), fov = 50, move = "push", amount = 0.1, shake = 0.6 },
		actors = { bro = { at = CARFRONT, yaw = 90, keys = { { 0, "lift", face = "angry" } } } },
		props = { car = { at = CAR } } },
	-- 17 "a tow truck lifted it from behind."
	{ t0 = 12.79, t1 = 14.19, set = "Track",
		cam = { from = V(40.5, 5.5, 3), at = V(44.5, 3.6, -21), move = "push", amount = 0.07 },
		actors = { bro = { at = CARFRONT, yaw = 90, keys = { { 0, "lift", face = "angry" }, { 0.55, "handsUp", face = "grin", blend = 0.12 } } } },
		props = {
			car = { path = { { 0, CAR }, { 0.25, CAR }, { 1.2, CAR + V(0, 1.6, 0), ease = "smooth" } }, rot = { { 0, V(0, 0, 0) }, { 0.25, V(0, 0, 0) }, { 1.2, V(0, 0, 9), ease = "smooth" } } },
			truck = { at = V(55.7, 2.1, -22) },
		} },
	-- 18 "Now he thinks he's the"
	{ t0 = 14.19, t1 = 14.87, set = "Track",
		cam = { shot = "MS", on = "bro", dir = V(0.8, 0, 1), tilt = 6, track = true, move = "static" },
		actors = { bro = { path = { { 0, V(19, 0, -25), yaw = 90 }, { 0.68, V(22.5, 0, -25), yaw = 90, walk = true } }, keys = { { 0, "idle", face = "smug" } } } } },
	-- 19 "strongest kid in school."
	{ t0 = 14.87, t1 = 15.87, set = "Track",
		cam = { shot = "MCU", on = "bro", dir = V(0.1, 0, 1), tilt = 12, move = "push" },
		actors = { bro = { at = V(23, 0, -25), keys = { { 0, "flex", face = "grin" } } } },
		fx = { { "rays", t = 0.05, dur = 0.95, at = "bro", size = 3.2 }, { "glint", t = 0.1, dur = 0.5, at = "bro", size = 1.2, lift = 0.9 } } },
	-- 20 "He ate three more and"
	{ t0 = 15.87, t1 = 16.73, set = "Track",
		cam = { shot = "MS", on = "bro", angle = -12, tilt = 8, move = "push" },
		actors = { bro = { at = V(2, 0, 0), keys = { { 0, "eat", face = "happy" } } } },
		props = { banana = { hand = "bro", grip = HOLD }, peels = { at = V(2.6, 0, 0.9) } } },
	-- 21 "walked up to the bully."
	{ t0 = 16.73, t1 = 17.53, set = "Track",
		cam = { over = "bully", on = "bro", dist = 3.6, side = 1, move = "push", amount = 0.06 },
		actors = {
			bro = { path = { { 0, V(0, 0, -1.2), yaw = 180 }, { 0.8, FACE_OFF, yaw = 180, walk = true } }, keys = { { 0, "idle", face = "smug" } } },
			bully = { at = BULLY, keys = { { 0, "armsCrossed", face = "smug" } } },
		} },
	-- 22 "Give me back my lunch money."
	{ t0 = 17.53, t1 = 18.51, set = "Track",
		cam = { shot = "MCU", on = "bro", angle = 20, tilt = 8, move = "push" },
		actors = { bro = { at = FACE_OFF, yaw = 180, talk = 1.6, keys = { { 0, "point", face = "yell" } } } } },
	-- 23 "The bully screamed and threw"
	{ t0 = 18.51, t1 = 19.55, set = "Track",
		cam = { shot = "MCU", on = "bully", angle = 12, tilt = 4, dist = 5.2, move = "push" },
		actors = { bully = { at = BULLY, talk = { 0, 0.55, 1.5 }, keys = { { 0, "handsOnHead", face = "scream" }, { 0.55, "throwBack", face = "terrified", blend = 0.1 }, { 0.82, "throw", blend = 0.06 } } } },
		props = { wallet = { hand = "bully", grip = CF(0, -0.2, 0), release = 0.86, vel = V(-1, 4, 20), spin = V(720, 360, 0), g = 6 } } },
	-- 24 "his wallet at him."  (it bonks him)
	{ t0 = 19.55, t1 = 20.23, set = "Track",
		cam = { shot = "MCU", on = "bro", angle = -5, tilt = 8, move = "push", shakes = { { 0.2, 1.8, 0.25 } } },
		actors = { bro = { at = FACE_OFF, yaw = 180, keys = { { 0, "idle", face = "smug" }, { 0.2, "dazed", face = "dizzy", blend = 0.06 } } } },
		props = { wallet = { path = { { 0, V(1.0, 4.4, -9.4) }, { 0.2, V(0.1, 4.05, -6.25), ease = "linear" }, { 0.62, V(0.6, 0.15, -7.4), ease = "inq" } }, spin = V(720, 0, 360) } },
		fx = { { "stars", t = 0.22, dur = 0.46, at = "bro" } } },
	-- 25 "My brother didn't see who"
	{ t0 = 20.23, t1 = 20.99, set = "Track",
		cam = { shot = "MCU", on = "bro", angle = 10, tilt = 10, move = "push" },
		actors = { bro = { at = FACE_OFF, yaw = 180, keys = { { 0, "holdUp", face = "grin" } } } },
		props = { wallet = { hand = "bro", grip = CF(0, -0.25, 0) } } },
	-- 26 "was standing behind him,"
	{ t0 = 20.99, t1 = 21.89, set = "Track",
		cam = { from = V(1.4, 2.6, -11.6), at = V(0.2, 6.2, -3), fov = 58, move = "push", amount = 0.06 },
		actors = {
			bro = { at = FACE_OFF, yaw = 180, keys = { { 0, "holdUp", face = "grin" } } },
			dadbig = { at = DAD_BACK, yaw = 180, keys = { { 0, "idle", face = "glare" } } },
		},
		props = { wallet = { hand = "bro", grip = CF(0, -0.25, 0) } } },
	-- 27 "dad."
	{ t0 = 21.89, t1 = 23.20, set = "Track",
		cam = { shot = "CU", on = "dadbig", angle = 0, tilt = 14, dist = 6.5, move = "push", amount = 0.18, ease = "smooth" },
		actors = { dadbig = { at = DAD_BACK, yaw = 180, keys = { { 0, "idle", face = "glare" } } } } },
}

function film.setup(K, force)
	local L = K.SetLib
	local made = {}
	for _, s in { "Home", "Track" } do
		if L.ensure("set", s, force) then
			table.insert(made, s)
		end
	end
	for _, p in { "Banana", "BananaPile", "PickleJar", "JarLid", "Mirror", "PrincipalCar", "TowTruck", "Wallet", "Peels" } do
		if L.ensure("prop", p, force) then
			table.insert(made, p)
		end
	end
	if L.adoptRig("Brother", "xenos_twin", force) then
		table.insert(made, "Brother (client rig)")
	end
	for _, c in L.buildCast({ "Kid", "Dad", "DadBig", "Bully" }, force) do
		table.insert(made, c)
	end
	return "banana setup: " .. (#made > 0 and table.concat(made, ", ") or "nothing new")
end

return film
