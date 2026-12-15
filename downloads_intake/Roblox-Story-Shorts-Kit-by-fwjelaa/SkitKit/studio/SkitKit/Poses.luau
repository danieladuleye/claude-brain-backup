--!nocheck
-- SkitKit.Poses :: the R6 pose library and the pose maths.
--
-- A pose is data:
--   head = { yaw = deg, pitch = deg, roll = deg }    +yaw turns to the character's left, +pitch looks up
--   ra / la / rl / ll = { aim = Vector3, twist = deg }  aim = direction from shoulder/hip to hand/foot,
--                                                    character space: +X right, +Y up, -Z forward
--                     or { rot = Vector3(pitch, yaw, roll) } raw degrees about the pivot
--   lift = studs (root up/down: crouch < 0, sit about -1), lean = Vector3(pitch, yaw, roll) degrees about the feet
-- Unlisted joints rest (arms hanging). Resolve once, blend as CFrames, so in-betweens never flip.

local U = require(script.Parent.Util)
local V = Vector3.new
local DOWN = V(0, -1, 0)

local P = {}
local LIB = {}
P.LIB = LIB

-- rotation taking the hanging limb (pointing down) to `dir`, then twisting it about its own length
function P.aim(dir, twist)
	local d = dir.Unit
	local dot = math.clamp(DOWN:Dot(d), -1, 1)
	local swing
	if dot > 0.9999 then
		swing = CFrame.identity
	elseif dot < -0.9999 then
		swing = CFrame.fromAxisAngle(V(1, 0, 0), math.pi) -- straight up: swing forward over the top
	else
		swing = CFrame.fromAxisAngle(DOWN:Cross(d).Unit, math.acos(dot))
	end
	return swing * CFrame.fromAxisAngle(DOWN, math.rad(twist or 0))
end

local function jointCF(spec, isHead)
	if spec == nil then
		return CFrame.identity
	end
	if typeof(spec) == "CFrame" then
		return spec
	end
	if isHead then
		return CFrame.Angles(0, math.rad(spec.yaw or 0), 0)
			* CFrame.Angles(math.rad(spec.pitch or 0), 0, 0)
			* CFrame.Angles(0, 0, math.rad(spec.roll or 0))
	end
	if spec.aim then
		return P.aim(spec.aim, spec.twist)
	end
	if spec.rot then
		return U.rad3(spec.rot)
	end
	return CFrame.identity
end

-- spec table -> resolved pose { head, ra, la, rl, ll = CFrame, lift = n, lean = Vector3 }
function P.resolve(spec)
	if spec == nil then
		spec = LIB.idle
	elseif type(spec) == "string" then
		local s = LIB[spec]
		assert(s, "unknown pose '" .. spec .. "'")
		spec = s
	end
	if spec._resolved then
		return spec._resolved
	end
	local r = {
		head = jointCF(spec.head, true),
		ra = jointCF(spec.ra),
		la = jointCF(spec.la),
		rl = jointCF(spec.rl),
		ll = jointCF(spec.ll),
		lift = spec.lift or 0,
		lean = spec.lean or Vector3.zero,
	}
	spec._resolved = r
	return r
end

function P.blend(a, b, x)
	if x <= 0 then
		return a
	elseif x >= 1 then
		return b
	end
	return {
		head = a.head:Lerp(b.head, x),
		ra = a.ra:Lerp(b.ra, x),
		la = a.la:Lerp(b.la, x),
		rl = a.rl:Lerp(b.rl, x),
		ll = a.ll:Lerp(b.ll, x),
		lift = a.lift + (b.lift - a.lift) * x,
		lean = a.lean:Lerp(b.lean, x),
	}
end

-- layer `b` on top of `a` (b's rotations applied after a's), used for walk cycles and life noise
function P.add(a, b)
	return {
		head = a.head * b.head,
		ra = b.ra * a.ra,
		la = b.la * a.la,
		rl = b.rl * a.rl,
		ll = b.ll * a.ll,
		lift = a.lift + b.lift,
		lean = a.lean + b.lean,
	}
end

-- mirror a resolved pose left <-> right (handy for "the other hand")
function P.mirror(r)
	local function m(cf)
		local rx, ry, rz = cf:ToEulerAnglesXYZ()
		return CFrame.fromEulerAnglesXYZ(rx, -ry, -rz)
	end
	return {
		head = m(r.head),
		ra = m(r.la),
		la = m(r.ra),
		rl = m(r.ll),
		ll = m(r.rl),
		lift = r.lift,
		lean = Vector3.new(r.lean.X, -r.lean.Y, -r.lean.Z),
	}
end

-- procedural gait. phase in radians (advance by distance / stride * 2pi), amount 0..1
function P.gait(phase, amount, kind)
	local run = kind == "run"
	local legA = math.rad(run and 48 or 26) * amount
	local armA = math.rad(run and 62 or 22) * amount
	local s = math.sin(phase)
	local bob = (run and 0.22 or 0.08) * amount * math.abs(math.cos(phase))
	return {
		head = CFrame.identity,
		ra = CFrame.Angles(-s * armA, 0, 0),
		la = CFrame.Angles(s * armA, 0, 0),
		rl = CFrame.Angles(s * legA, 0, 0),
		ll = CFrame.Angles(-s * legA, 0, 0),
		lift = bob,
		lean = V(run and -10 * amount or -2 * amount, 0, 0),
	}
end

-- tiny always-on motion so a held frame never looks frozen (the reference never holds still)
-- talking: the head nods on the beat of speech (about 2.6 nods a second, down-strokes stronger),
-- with a small side-to-side sway and a little shoulder bounce. amp 1 = normal, 1.6 = shouting
function P.talk(t, seed, amp)
	amp = amp or 1
	local beat = t * 2.6 * math.pi * 2 + seed
	local nod = math.sin(beat)
	nod = (nod > 0 and nod or nod * 0.45) * math.rad(7) * amp -- down-stroke (pitch -) is the accent
	local sway = math.sin(beat * 0.37 + seed * 2) * math.rad(4) * amp
	local bounce = math.max(0, math.sin(beat)) * 0.03 * amp
	return {
		head = CFrame.Angles(-nod, sway, sway * 0.4),
		ra = CFrame.Angles(math.sin(beat * 0.5) * math.rad(3) * amp, 0, 0),
		la = CFrame.Angles(-math.sin(beat * 0.5) * math.rad(3) * amp, 0, 0),
		rl = CFrame.identity,
		ll = CFrame.identity,
		lift = bounce,
		lean = Vector3.zero,
	}
end

function P.life(t, seed, amp)
	amp = amp or 1
	local n = function(k, s)
		return U.noise(t * (0.55 + 0.1 * k), seed * 7.3 + k) * math.rad(s) * amp
	end
	return {
		head = CFrame.Angles(n(1, 2.2), n(2, 2.6), n(3, 1.4)),
		ra = CFrame.Angles(n(4, 2.0), 0, n(5, 1.5)),
		la = CFrame.Angles(n(6, 2.0), 0, n(7, 1.5)),
		rl = CFrame.identity,
		ll = CFrame.identity,
		lift = U.noise(t * 0.9, seed + 11) * 0.025 * amp,
		lean = V(U.noise(t * 0.5, seed + 13) * 0.8, 0, U.noise(t * 0.45, seed + 17) * 0.6) * amp,
	}
end

----------------------------------------------------------------------------------------------------
-- LIBRARY. Right arm = ra (character's right, +X). Mirror with P.mirror when you need the left.
----------------------------------------------------------------------------------------------------
local F, UP, R = V(0, 0, -1), V(0, 1, 0), V(1, 0, 0)

LIB.rest = { ra = { aim = V(0.05, -1, 0) }, la = { aim = V(-0.05, -1, 0) } }
LIB.idle = { head = { pitch = 2 }, ra = { aim = V(0.12, -1, -0.06) }, la = { aim = V(-0.12, -1, -0.06) } }
LIB.talk = { head = { pitch = 4, roll = -3 }, ra = { aim = V(0.45, -0.45, -0.8), twist = -20 }, la = { aim = V(-0.12, -1, -0.05) } }
LIB.talk2 = { head = { pitch = 6, roll = 3 }, ra = { aim = V(0.7, -0.55, -0.5) }, la = { aim = V(-0.7, -0.55, -0.5) } }
LIB.shrug = { head = { roll = 9, pitch = 4 }, ra = { aim = V(0.8, -0.45, -0.4), twist = 40 }, la = { aim = V(-0.8, -0.45, -0.4), twist = -40 }, lift = 0.05 }
LIB.point = { head = { pitch = 3 }, ra = { aim = V(0.08, 0.05, -1) }, la = { aim = V(-0.1, -1, 0) } }
LIB.pointUp = { head = { pitch = 18 }, ra = { aim = V(0.15, 1, -0.25) } }
LIB.pointSelf = { head = { pitch = 4 }, ra = { aim = V(-0.55, 0.1, -0.85) } }
LIB.holdUp = { head = { pitch = 6, yaw = 6 }, ra = { aim = V(0.3, 0.85, -0.45), twist = 0 }, la = { aim = V(-0.1, -1, -0.05) } }
LIB.holdOut = { head = { pitch = -4 }, ra = { aim = V(0.18, -0.15, -1) }, la = { aim = V(-0.18, -0.15, -1) } }
LIB.holdOne = { ra = { aim = V(0.2, -0.25, -1) }, la = { aim = V(-0.1, -1, 0) } }
LIB.grab = { head = { pitch = -14 }, ra = { aim = V(0.1, -0.55, -0.85) }, lean = V(-8, 0, 0) }
LIB.armsCrossed = { head = { pitch = 6, roll = -4 }, ra = { aim = V(-0.62, -0.08, -0.78), twist = 90 }, la = { aim = V(0.62, 0.02, -0.78), twist = -90 } }
LIB.handsUp = { head = { pitch = 14 }, ra = { aim = V(0.4, 1, -0.15) }, la = { aim = V(-0.4, 1, -0.15) }, lift = 0.05 }
LIB.handsOnHead = { head = { pitch = 10 }, ra = { aim = V(-0.42, 0.9, -0.25) }, la = { aim = V(0.42, 0.9, -0.25) } }
LIB.flex = { head = { pitch = 8 }, ra = { aim = V(1, 0.55, 0), twist = -90 }, la = { aim = V(-1, 0.55, 0), twist = 90 }, lift = 0.05 }
LIB.phoneEar = { head = { roll = 7, pitch = 2 }, ra = { aim = V(-0.38, 0.9, -0.3), twist = 0 }, la = { aim = V(-0.12, -1, -0.05) } }
LIB.drink = { head = { pitch = 14 }, ra = { aim = V(-0.3, 0.72, -0.8) } }
LIB.chin = { head = { pitch = 5, roll = 5 }, ra = { aim = V(-0.32, 0.62, -0.8) }, la = { aim = V(0.5, -0.35, -0.8) } }
LIB.facepalm = { head = { pitch = -16 }, ra = { aim = V(-0.35, 0.82, -0.58) } }
LIB.laugh = { head = { pitch = 18 }, ra = { aim = V(-0.45, -0.6, -0.65) }, la = { aim = V(0.45, -0.6, -0.65) }, lean = V(6, 0, 0) }
LIB.wave = { head = { roll = -6 }, ra = { aim = V(0.65, 0.78, -0.1) } }
LIB.defend = { head = { pitch = -6 }, ra = { aim = V(0.25, 0.35, -0.9) }, la = { aim = V(-0.25, 0.35, -0.9) }, lean = V(6, 0, 0) }
LIB.lookDown = { head = { pitch = -28 }, ra = { aim = V(0.12, -1, -0.06) }, la = { aim = V(-0.12, -1, -0.06) } }
LIB.lookUp = { head = { pitch = 30 }, ra = { aim = V(0.15, -1, 0.05) }, la = { aim = V(-0.15, -1, 0.05) } }
LIB.lookBack = { head = { yaw = 70 }, ra = { aim = V(0.12, -1, 0) }, la = { aim = V(-0.12, -1, 0) } }
LIB.sneak = { head = { pitch = -6 }, ra = { aim = V(0.25, -0.5, -0.85) }, la = { aim = V(-0.25, -0.4, -0.85) }, lean = V(-12, 0, 0), lift = -0.15 }
LIB.windup = { head = { pitch = 24 }, ra = { aim = V(0.25, -0.8, 0.5) }, la = { aim = V(-0.25, -0.8, 0.5) }, lean = V(9, 0, 0) }
LIB.sneeze = { head = { pitch = -26 }, ra = { aim = V(0.3, -0.6, 0.75) }, la = { aim = V(-0.3, -0.6, 0.75) }, lean = V(-14, 0, 0) }
LIB.throwBack = { head = { pitch = 6, yaw = -10 }, ra = { aim = V(0.35, 0.75, 0.55) }, la = { aim = V(-0.4, -0.2, -0.85) }, lean = V(6, -12, 0) }
LIB.throw = { head = { pitch = 0, yaw = 6 }, ra = { aim = V(0.05, 0.1, -1) }, la = { aim = V(-0.35, -0.75, 0.4) }, lean = V(-10, 14, 0) }
LIB.carry = { ra = { aim = V(0.15, 0.95, 0.25) }, la = { aim = V(-0.1, -1, -0.05) } }
LIB.sit = { head = { pitch = 3 }, ra = { aim = V(0.15, -0.55, -0.8) }, la = { aim = V(-0.15, -0.55, -0.8) }, rl = { aim = V(0.05, 0, -1) }, ll = { aim = V(-0.05, 0, -1) }, lift = -0.82 }
LIB.sitRelax = { head = { pitch = 10, roll = 6 }, ra = { aim = V(0.6, -0.8, 0.1) }, la = { aim = V(-0.6, -0.8, 0.1) }, rl = { aim = V(0.15, 0.05, -1) }, ll = { aim = V(-0.15, 0.05, -1) }, lift = -0.82, lean = V(10, 0, 0) }
LIB.kneel = { head = { pitch = 10 }, ra = { aim = V(0.2, 0.2, -1) }, la = { aim = V(-0.2, 0.2, -1) }, rl = { aim = V(0.05, -0.25, 1) }, ll = { aim = V(-0.05, -0.25, 1) }, lift = -1.55 }
LIB.crouch = { head = { pitch = 4 }, ra = { aim = V(0.3, -0.6, 0.5) }, la = { aim = V(-0.3, -0.6, 0.5) }, rl = { aim = V(0.05, -1, -0.35) }, ll = { aim = V(-0.05, -1, -0.35) }, lift = -0.35, lean = V(-10, 0, 0) }
LIB.jump = { head = { pitch = 10 }, ra = { aim = V(0.3, 1, -0.2) }, la = { aim = V(-0.3, 1, -0.2) }, rl = { aim = V(0.05, -1, 0.35) }, ll = { aim = V(-0.05, -1, -0.15) } }
LIB.superman = { head = { pitch = 60 }, ra = { aim = V(0.08, 1, 0.1) }, la = { aim = V(-0.35, -1, 0.1) }, rl = { aim = V(0.08, -1, 0.06) }, ll = { aim = V(-0.08, -1, 0.06) } }
LIB.tumble = { head = { pitch = 15, roll = 10 }, ra = { aim = V(0.95, 0.55, 0.1) }, la = { aim = V(-0.9, 0.7, -0.1) }, rl = { aim = V(0.5, -1, 0.3) }, ll = { aim = V(-0.4, -1, -0.4) } }
LIB.flail = { head = { pitch = 25 }, ra = { aim = V(0.6, 1, 0.2) }, la = { aim = V(-0.7, 0.9, -0.2) }, rl = { aim = V(0.3, -1, -0.5) }, ll = { aim = V(-0.3, -1, 0.4) } }
LIB.panicRun = { head = { pitch = 18 }, ra = { aim = V(0.45, 1, 0.1) }, la = { aim = V(-0.45, 1, 0.1) } }
LIB.dazed = { head = { pitch = -8, roll = 14 }, ra = { aim = V(0.25, -1, 0.05) }, la = { aim = V(-0.3, -1, -0.1) }, lean = V(0, 0, 6) }
LIB.ko = { head = { yaw = 25 }, ra = { aim = V(1, 0.2, 0) }, la = { aim = V(-1, 0.4, 0) }, rl = { aim = V(0.3, -1, 0) }, ll = { aim = V(-0.3, -1, 0) } }
LIB.slapBack = { ra = { aim = V(0.9, 0.45, 0.2) }, lean = V(0, -10, 0) }
LIB.slap = { ra = { aim = V(-0.5, 0.2, -0.85) }, lean = V(-4, 14, 0) }
LIB.handOff = { head = { pitch = -12 }, ra = { aim = V(0.05, -0.35, -1) } }
LIB.reach = { head = { pitch = -6 }, ra = { aim = V(0.12, -0.05, -1) }, lean = V(-8, 0, 0) }
LIB.lift = { head = { pitch = 12 }, ra = { aim = V(0.25, -0.55, -0.8) }, la = { aim = V(-0.25, -0.55, -0.8) }, lean = V(8, 0, 0), lift = -0.35 }
LIB.eat = { head = { pitch = 4, roll = -4 }, ra = { aim = V(-0.3, 0.62, -0.72), twist = 20 }, la = { aim = V(-0.1, -1, -0.05) } }
LIB.bow = { head = { pitch = -22 }, lean = V(-24, 0, 0) }

P.F, P.UP, P.R = F, UP, R
return P
