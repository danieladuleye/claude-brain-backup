--!nocheck
-- SkitKit.Cam :: one camera per shot, framed off a subject, with exactly one move (the reference
-- never holds the camera still; the default move is a slow push-in).
--
-- cam = {
--   shot = "MCU",          ECU | CU | MCU | MS | FULL | WIDE | EWS   (how much of the subject is in frame)
--   on = "kid",            subject actor (or a Vector3 in set space)
--   angle = 0,             degrees around the subject from its front; + swings to the subject's left
--   dir = V3,              or: set-space direction from the subject toward the camera (good for props)
--   tilt = 8,              degrees the lens looks UP at the subject (low angle); negative looks down
--   over = "dad",          over-the-shoulder: camera sits behind this actor, looking at `on`
--   from = V3, at = V3,    explicit camera position / target in set space (overrides framing)
--   dist, fov = 50, look = V3 offset, roll = dutch degrees, side = 1 | -1 (OTS shoulder)
--   move = "push" | "pull" | "drift" | "crane" | "orbit" | "tilt" | "pan" | "whip" | "static",
--   amount = n, ease = "out",
--   follow = true          look-at keeps tracking the subject as it moves (pans with it)
--   track = true           camera travels with the subject, keeping its offset
--   whipTo = actor | V3, whipAt = seconds, whipDur = 0.16
--   shake = deg (constant), shakes = { {t, deg, dur}, ... } impulses that decay
-- }

local U = require(script.Parent.Util)
local V = Vector3.new

local Cam = {}

Cam.FRAMING = { -- visible height at the subject (studs) and where to aim relative to head centre
	-- tuned against the reference stills: faces sit a little above centre, the caption has headroom
	ECU = { h = 1.6, aim = 0.05 },
	CU = { h = 2.6, aim = -0.05 },
	MCU = { h = 4.0, aim = -0.4 },
	MS = { h = 5.8, aim = -1.0 },
	FULL = { h = 8.2, aim = -1.9 },
	WIDE = { h = 15, aim = -2.2 },
	EWS = { h = 34, aim = -2.2 },
}
Cam.DEFAULT_FOV = 50

local function horizontal(v)
	local h = V(v.X, 0, v.Z)
	return h.Magnitude > 1e-4 and h.Unit or V(0, 0, -1)
end

-- resolve(name, lt) -> { root = CFrame, head = Vector3 } in world space; toWorld(v3) maps set space -> world
function Cam.compute(spec, lt, dur, resolve, toWorld)
	spec = spec or {}
	local fov = spec.fov or Cam.DEFAULT_FOV
	local k = U.clamp01(lt / math.max(dur, 1e-3))
	local move = spec.move or "push"

	local function subjectAt(name, t)
		if typeof(name) == "Vector3" then
			return { root = CFrame.new(toWorld(name)), head = toWorld(name) }
		end
		local s = resolve(name, t)
		assert(s, "camera subject '" .. tostring(name) .. "' is not in this shot")
		return s
	end

	local f = Cam.FRAMING[spec.shot or "MCU"] or Cam.FRAMING.MCU
	local tFrame = spec.track and lt or 0
	local camPos, lookPos

	if spec.from then
		camPos = toWorld(spec.from)
		lookPos = spec.at and toWorld(spec.at) or (spec.on and subjectAt(spec.on, tFrame).head) or camPos + V(0, 0, -10)
	elseif spec.over then
		local a = subjectAt(spec.over, tFrame)
		local b = subjectAt(spec.on, tFrame)
		lookPos = b.head + V(0, f.aim * 0.6, 0) + (spec.look or Vector3.zero)
		local back = (a.head - lookPos)
		local backDir = back.Magnitude > 1e-3 and back.Unit or V(0, 0, 1)
		local right = horizontal(backDir):Cross(V(0, 1, 0)).Unit * (spec.side or 1)
		camPos = a.head + backDir * (spec.dist or 2.6) + right * 1.15 + V(0, 0.35, 0)
	else
		local s = subjectAt(spec.on, tFrame)
		lookPos = s.head + V(0, s.isProp and 0 or f.aim, 0) + (spec.look or Vector3.zero)
		local d = spec.dist or (f.h / (2 * math.tan(math.rad(fov) / 2)))
		local front = horizontal(s.root.LookVector)
		local dir = CFrame.Angles(0, math.rad(spec.angle or 0), 0):VectorToWorldSpace(front)
		if spec.dir then -- explicit set-space direction from subject to camera (props, odd rotations)
			dir = horizontal(toWorld(spec.dir) - toWorld(Vector3.zero))
		end
		local tilt = math.rad(spec.tilt or 8)
		camPos = lookPos + dir * d * math.cos(tilt) - V(0, d * math.sin(tilt), 0)
	end

	-- follow: keep aiming at the subject's current position
	if spec.follow and spec.on and typeof(spec.on) ~= "Vector3" then
		local now = subjectAt(spec.on, lt)
		lookPos = now.head + V(0, f.aim * 0.5, 0)
	end

	local e = U.ease(spec.ease or (move == "push" and "out" or "smooth"), k)
	local toLook = lookPos - camPos
	local fwd = toLook.Unit
	local right = fwd:Cross(V(0, 1, 0))
	right = right.Magnitude > 1e-4 and right.Unit or V(1, 0, 0)
	local amount = spec.amount

	if move == "push" then
		camPos += toLook * (amount or 0.12) * e
	elseif move == "pull" then
		camPos -= toLook * (amount or 0.15) * e
	elseif move == "drift" then
		camPos += right * (amount or 0.8) * (e - 0.5) * (spec.dir or 1)
	elseif move == "crane" then
		camPos += V(0, (amount or 6) * e, 0)
	elseif move == "orbit" then
		local rel = camPos - lookPos
		camPos = lookPos + CFrame.Angles(0, math.rad((amount or 20) * (e - 0.5) * (spec.dir or 1)), 0):VectorToWorldSpace(rel)
	elseif move == "tilt" then
		local dist = toLook.Magnitude
		lookPos += V(0, math.tan(math.rad((amount or 20) * e)) * dist, 0)
	elseif move == "pan" then
		local rel = lookPos - camPos
		lookPos = camPos + CFrame.Angles(0, math.rad((amount or 25) * (e - 0.5) * (spec.dir or 1)), 0):VectorToWorldSpace(rel)
	elseif move == "static" then
		camPos += right * 0.08 * (e - 0.5) -- "static" still breathes a little
	end

	if spec.whipTo and spec.whipAt then
		local w = U.ease("inout", U.seg(lt, spec.whipAt, spec.whipAt + (spec.whipDur or 0.16)))
		if w > 0 then
			local target = typeof(spec.whipTo) == "Vector3" and toWorld(spec.whipTo) or subjectAt(spec.whipTo, lt).head
			lookPos = lookPos:Lerp(target, w)
		end
	end

	local cf = CFrame.lookAt(camPos, lookPos)
	-- handheld life + shakes
	local sx, sy = U.noise(lt * 0.6, 3) * 0.35, U.noise(lt * 0.5, 5) * 0.35
	local amp = spec.shake or 0
	for _, s in spec.shakes or {} do
		local tt = lt - s[1]
		if tt >= 0 and tt < (s[3] or 0.3) then
			amp += s[2] * (1 - tt / (s[3] or 0.3))
		end
	end
	if amp > 0 then
		sx += U.noise(lt * 18, 7) * amp
		sy += U.noise(lt * 18, 9) * amp
	end
	cf = cf * CFrame.Angles(math.rad(sx), math.rad(sy), math.rad(spec.roll or 0))
	return cf, fov
end

return Cam
