--!strict
-- Boxing Suite V2 Native Buffer Decoder & Shoemake Cubic S^3 Bezier 60Hz Reconstructor.
-- Reconstructs all 21 real-human mocap clips (OSU ACCAD Male2 CC-BY-3.0 + CMU 90_16 PD)
-- from smallest-3 32-bit packed control keys straight into native 60 FPS Linear KeyframeSequences.

local BoxingClipBuilderV2 = {}

local JOINT_ORDER = {
	"LowerTorso", "UpperTorso", "Head",
	"LeftUpperArm", "LeftLowerArm", "LeftHand",
	"RightUpperArm", "RightLowerArm", "RightHand",
	"LeftUpperLeg", "LeftLowerLeg", "LeftFoot",
	"RightUpperLeg", "RightLowerLeg", "RightFoot",
}

local LOWER_IDXS = { 1, 10, 11, 12, 13, 14, 15 }
local UPPER_IDXS = { 2, 3, 4, 5, 6, 7, 8, 9 }
local ALL_IDXS = { 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 }

local R15_TREE: { [string]: { string } } = {
	HumanoidRootPart = { "LowerTorso" },
	LowerTorso = { "UpperTorso", "RightUpperLeg", "LeftUpperLeg" },
	UpperTorso = { "Head", "RightUpperArm", "LeftUpperArm" },
	RightUpperArm = { "RightLowerArm" },
	RightLowerArm = { "RightHand" },
	LeftUpperArm = { "LeftLowerArm" },
	LeftLowerArm = { "LeftHand" },
	RightUpperLeg = { "RightLowerLeg" },
	RightLowerLeg = { "RightFoot" },
	LeftUpperLeg = { "LeftLowerLeg" },
	LeftLowerLeg = { "LeftFoot" },
}

local LOWER_MASK: { [string]: boolean } = {
	LowerTorso = true,
	LeftUpperLeg = true, LeftLowerLeg = true, LeftFoot = true,
	RightUpperLeg = true, RightLowerLeg = true, RightFoot = true,
}

local UPPER_MASK: { [string]: boolean } = {
	UpperTorso = true, Head = true,
	LeftUpperArm = true, LeftLowerArm = true, LeftHand = true,
	RightUpperArm = true, RightLowerArm = true, RightHand = true,
}

local INV_SQRT2 = 1 / math.sqrt(2)
local B64_LOOKUP = table.create(256, -1)
do
	local alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
	for i = 1, #alphabet do
		B64_LOOKUP[string.byte(alphabet, i)] = i - 1
	end
end

local function decodeBase64(b64: string): buffer
	local len = #b64
	local pad = 0
	if len >= 1 and string.byte(b64, len) == 61 then pad += 1 end
	if len >= 2 and string.byte(b64, len - 1) == 61 then pad += 1 end
	local outLen = math.floor(len * 3 / 4) - pad
	local buf = buffer.create(outLen)
	local o = 0
	local i = 1
	while i <= len do
		local c1 = B64_LOOKUP[string.byte(b64, i)]
		local c2 = B64_LOOKUP[string.byte(b64, i + 1)]
		local c3 = if i + 2 <= len then B64_LOOKUP[string.byte(b64, i + 2)] else -1
		local c4 = if i + 3 <= len then B64_LOOKUP[string.byte(b64, i + 3)] else -1
		if o < outLen then
			buffer.writeu8(buf, o, bit32.bor(bit32.lshift(c1, 2), bit32.rshift(c2, 4)))
			o += 1
		end
		if c3 >= 0 and o < outLen then
			buffer.writeu8(buf, o, bit32.band(bit32.bor(bit32.lshift(c2, 4), bit32.rshift(c3, 2)), 0xFF))
			o += 1
		end
		if c4 >= 0 and o < outLen then
			buffer.writeu8(buf, o, bit32.band(bit32.bor(bit32.lshift(c3, 6), c4), 0xFF))
			o += 1
		end
		i += 4
	end
	return buf
end

type Quat = { number } -- { x, y, z, w }

local function unpackQ32(w: number): Quat
	local k = bit32.band(bit32.rshift(w, 30), 3)
	local c0 = (bit32.band(bit32.rshift(w, 20), 1023) / 1022 * 2 - 1) * INV_SQRT2
	local c1 = (bit32.band(bit32.rshift(w, 10), 1023) / 1022 * 2 - 1) * INV_SQRT2
	local c2 = (bit32.band(w, 1023) / 1022 * 2 - 1) * INV_SQRT2
	local rem = math.max(0, 1 - (c0 * c0 + c1 * c1 + c2 * c2))
	local lk = math.sqrt(rem)
	if k == 0 then
		return { lk, c0, c1, c2 }
	elseif k == 1 then
		return { c0, lk, c1, c2 }
	elseif k == 2 then
		return { c0, c1, lk, c2 }
	else
		return { c0, c1, c2, lk }
	end
end

local function qMul(a: Quat, b: Quat): Quat
	local ax, ay, az, aw = a[1], a[2], a[3], a[4]
	local bx, by, bz, bw = b[1], b[2], b[3], b[4]
	return {
		aw * bx + ax * bw + ay * bz - az * by,
		aw * by - ax * bz + ay * bw + az * bx,
		aw * bz + ax * by - ay * bx + az * bw,
		aw * bw - ax * bx - ay * by - az * bz,
	}
end

local function qConj(q: Quat): Quat
	return { -q[1], -q[2], -q[3], q[4] }
end

local function qLog(q: Quat): Vector3
	local x, y, z, w = q[1], q[2], q[3], q[4]
	if w < 0 then
		x, y, z, w = -x, -y, -z, -w
	end
	local vn = math.sqrt(x * x + y * y + z * z)
	if vn < 1e-7 then
		return Vector3.new(2 * x, 2 * y, 2 * z)
	end
	local ang = 2 * math.atan2(vn, w)
	local s = ang / vn
	return Vector3.new(x * s, y * s, z * s)
end

local function qExp(rv: Vector3): Quat
	local ang = rv.Magnitude
	if ang < 1e-7 then
		local qx, qy, qz = 0.5 * rv.X, 0.5 * rv.Y, 0.5 * rv.Z
		local inv = 1 / math.sqrt(qx * qx + qy * qy + qz * qz + 1)
		return { qx * inv, qy * inv, qz * inv, inv }
	end
	local s = math.sin(0.5 * ang) / ang
	return { rv.X * s, rv.Y * s, rv.Z * s, math.cos(0.5 * ang) }
end

local function qSlerp(q0: Quat, q1: Quat, u: number): Quat
	local x0, y0, z0, w0 = q0[1], q0[2], q0[3], q0[4]
	local x1, y1, z1, w1 = q1[1], q1[2], q1[3], q1[4]
	local d = x0 * x1 + y0 * y1 + z0 * z1 + w0 * w1
	if d < 0 then
		x1, y1, z1, w1 = -x1, -y1, -z1, -w1
		d = -d
	end
	if d > 0.9995 then
		local rx = x0 + (x1 - x0) * u
		local ry = y0 + (y1 - y0) * u
		local rz = z0 + (z1 - z0) * u
		local rw = w0 + (w1 - w0) * u
		local inv = 1 / math.sqrt(rx * rx + ry * ry + rz * rz + rw * rw)
		return { rx * inv, ry * inv, rz * inv, rw * inv }
	end
	local th = math.acos(math.min(1, d))
	local invS = 1 / math.sin(th)
	local s0 = math.sin((1 - u) * th) * invS
	local s1 = math.sin(u * th) * invS
	return {
		s0 * x0 + s1 * x1,
		s0 * y0 + s1 * y1,
		s0 * z0 + s1 * z1,
		s0 * w0 + s1 * w1,
	}
end

local function evalCubicS3(keyTimes: { number }, keyQuats: { Quat }, nTotal: number, looped: boolean): { Quat }
	local K = #keyTimes
	local wTang: { Vector3 } = table.create(K)
	for i = 1, K do
		if i == 1 then
			if looped and K >= 3 then
				local dt0 = math.max(keyTimes[K] - keyTimes[K - 1], 1e-4)
				local dt1 = math.max(keyTimes[2] - keyTimes[1], 1e-4)
				local c0 = qLog(qMul(qConj(keyQuats[K - 1]), keyQuats[1])) / dt0
				local c1 = qLog(qMul(qConj(keyQuats[1]), keyQuats[2])) / dt1
				wTang[i] = 0.5 * (c0 + c1)
			else
				local dt1 = math.max(keyTimes[2] - keyTimes[1], 1e-4)
				wTang[i] = qLog(qMul(qConj(keyQuats[1]), keyQuats[2])) / dt1
			end
		elseif i == K then
			if looped and K >= 3 then
				wTang[i] = wTang[1]
			else
				local dt0 = math.max(keyTimes[K] - keyTimes[K - 1], 1e-4)
				wTang[i] = qLog(qMul(qConj(keyQuats[K - 1]), keyQuats[K])) / dt0
			end
		else
			local dt0 = math.max(keyTimes[i] - keyTimes[i - 1], 1e-4)
			local dt1 = math.max(keyTimes[i + 1] - keyTimes[i], 1e-4)
			local c0 = qLog(qMul(qConj(keyQuats[i - 1]), keyQuats[i])) / dt0
			local c1 = qLog(qMul(qConj(keyQuats[i]), keyQuats[i + 1])) / dt1
			wTang[i] = (dt1 * c0 + dt0 * c1) / (dt0 + dt1)
		end
	end

	local out: { Quat } = table.create(nTotal)
	local seg = 1
	for f = 0, nTotal - 1 do
		while seg < K - 1 and f > keyTimes[seg + 1] do
			seg += 1
		end
		local t0, t1 = keyTimes[seg], keyTimes[seg + 1]
		local dt = math.max(t1 - t0, 1e-5)
		local u = math.clamp((f - t0) / dt, 0, 1)
		local q0, q1 = keyQuats[seg], keyQuats[seg + 1]
		local a = qMul(q0, qExp(wTang[seg] * (dt / 3)))
		local b = qMul(q1, qExp(wTang[seg + 1] * (-dt / 3)))
		local p01 = qSlerp(q0, a, u)
		local p12 = qSlerp(a, b, u)
		local p23 = qSlerp(b, q1, u)
		local p012 = qSlerp(p01, p12, u)
		local p123 = qSlerp(p12, p23, u)
		out[f + 1] = qSlerp(p012, p123, u)
	end
	if looped and nTotal >= 2 then
		out[nTotal] = out[1]
	end
	return out
end

local function evalCubicVec3(keyTimes: { number }, keyVecs: { Vector3 }, nTotal: number, looped: boolean): { Vector3 }
	local K = #keyTimes
	local vTang: { Vector3 } = table.create(K)
	for i = 1, K do
		if i == 1 then
			if looped and K >= 3 then
				local c0 = (keyVecs[1] - keyVecs[K - 1]) / math.max(keyTimes[K] - keyTimes[K - 1], 1e-4)
				local c1 = (keyVecs[2] - keyVecs[1]) / math.max(keyTimes[2] - keyTimes[1], 1e-4)
				vTang[i] = 0.5 * (c0 + c1)
			else
				vTang[i] = (keyVecs[2] - keyVecs[1]) / math.max(keyTimes[2] - keyTimes[1], 1e-4)
			end
		elseif i == K then
			vTang[i] = if looped and K >= 3 then vTang[1] else (keyVecs[K] - keyVecs[K - 1]) / math.max(keyTimes[K] - keyTimes[K - 1], 1e-4)
		else
			local dt0 = math.max(keyTimes[i] - keyTimes[i - 1], 1e-4)
			local dt1 = math.max(keyTimes[i + 1] - keyTimes[i], 1e-4)
			local c0 = (keyVecs[i] - keyVecs[i - 1]) / dt0
			local c1 = (keyVecs[i + 1] - keyVecs[i]) / dt1
			vTang[i] = (dt1 * c0 + dt0 * c1) / (dt0 + dt1)
		end
	end

	local out: { Vector3 } = table.create(nTotal)
	local seg = 1
	for f = 0, nTotal - 1 do
		while seg < K - 1 and f > keyTimes[seg + 1] do
			seg += 1
		end
		local t0, t1 = keyTimes[seg], keyTimes[seg + 1]
		local dt = math.max(t1 - t0, 1e-5)
		local u = math.clamp((f - t0) / dt, 0, 1)
		local u2 = u * u
		local u3 = u2 * u
		local h00 = 2 * u3 - 3 * u2 + 1
		local h10 = u3 - 2 * u2 + u
		local h01 = -2 * u3 + 3 * u2
		local h11 = u3 - u2
		out[f + 1] = keyVecs[seg] * h00 + vTang[seg] * (dt * h10) + keyVecs[seg + 1] * h01 + vTang[seg + 1] * (dt * h11)
	end
	if looped and nTotal >= 2 then
		out[nTotal] = out[1]
	end
	return out
end

local function buildPoseTree(partName: string, transforms: { [string]: CFrame }, maskSet: { [string]: boolean }?): Pose
	local p = Instance.new("Pose")
	p.Name = partName
	p.EasingStyle = Enum.PoseEasingStyle.Linear
	p.EasingDirection = Enum.PoseEasingDirection.InOut
	if partName == "HumanoidRootPart" then
		p.Weight = 0
		p.CFrame = CFrame.identity
	elseif maskSet and not maskSet[partName] then
		p.Weight = 0
		p.CFrame = CFrame.identity
	else
		p.Weight = 1
		p.CFrame = transforms[partName] or CFrame.identity
	end
	local children = R15_TREE[partName]
	if children then
		for _, cn in children do
			buildPoseTree(cn, transforms, maskSet).Parent = p
		end
	end
	return p
end

export type ClipEntry = {
	name: string,
	duration: number,
	priority: string,
	looped: boolean,
	mask: string?,
	markers: { { t: number, name: string, value: string } },
	data: string,
}

function BoxingClipBuilderV2.BuildClip(entry: ClipEntry, fpsOpt: number?): KeyframeSequence
	local fps = fpsOpt or 60
	local buf = decodeBase64(entry.data)
	local nKept = buffer.readu16(buf, 0)
	local nTotal = buffer.readu16(buf, 2)
	local maskCode = buffer.readu8(buf, 4)

	local activeIdxs = if maskCode == 1 then LOWER_IDXS elseif maskCode == 2 then UPPER_IDXS else ALL_IDXS
	local maskSet: { [string]: boolean }? = if maskCode == 1
		then LOWER_MASK
		elseif maskCode == 2 then UPPER_MASK
		else nil

	local keyTimes: { number } = table.create(nKept)
	local keyPos: { Vector3 } = table.create(nKept)
	local keyProtL: { Vector3 } = table.create(nKept)
	local keyProtR: { Vector3 } = table.create(nKept)
	local keyQuatsByJoint: { [number]: { Quat } } = {}
	for _, jIdx in activeIdxs do
		keyQuatsByJoint[jIdx] = table.create(nKept)
	end

	local off = 5
	local invPos = 1 / 4096
	local invProt = 1 / 500
	for k = 1, nKept do
		keyTimes[k] = buffer.readu16(buf, off); off += 2
		if maskCode ~= 2 then
			local px = buffer.readi16(buf, off) * invPos; off += 2
			local py = buffer.readi16(buf, off) * invPos; off += 2
			local pz = buffer.readi16(buf, off) * invPos; off += 2
			keyPos[k] = Vector3.new(px, py, pz)
		else
			keyPos[k] = Vector3.zero
		end
		for _, jIdx in activeIdxs do
			local packed = buffer.readu32(buf, off); off += 4
			keyQuatsByJoint[jIdx][k] = unpackQ32(packed)
		end
		if maskCode ~= 1 then
			local ldy = buffer.readi8(buf, off) * invProt; off += 1
			local ldz = buffer.readi8(buf, off) * invProt; off += 1
			local rdy = buffer.readi8(buf, off) * invProt; off += 1
			local rdz = buffer.readi8(buf, off) * invProt; off += 1
			keyProtL[k] = Vector3.new(0, ldy, ldz)
			keyProtR[k] = Vector3.new(0, rdy, rdz)
		else
			keyProtL[k] = Vector3.zero
			keyProtR[k] = Vector3.zero
		end
	end

	-- Reconstruct smooth 60 FPS tracks via exact Shoemake Cubic S^3 Bezier & Hermite Vec3
	local fullPos = if maskCode ~= 2 then evalCubicVec3(keyTimes, keyPos, nTotal, entry.looped) else nil
	local fullProtL = if maskCode ~= 1 then evalCubicVec3(keyTimes, keyProtL, nTotal, entry.looped) else nil
	local fullProtR = if maskCode ~= 1 then evalCubicVec3(keyTimes, keyProtR, nTotal, entry.looped) else nil
	local fullQuats: { [number]: { Quat } } = {}
	for _, jIdx in activeIdxs do
		fullQuats[jIdx] = evalCubicS3(keyTimes, keyQuatsByJoint[jIdx], nTotal, entry.looped)
	end

	local markerByFrame: { [number]: { { name: string, value: string } } } = {}
	for _, m in entry.markers do
		local f = math.clamp(math.floor(m.t * fps + 0.5), 0, nTotal - 1)
		if not markerByFrame[f] then markerByFrame[f] = {} end
		table.insert(markerByFrame[f], { name = m.name, value = m.value })
	end

	local ks = Instance.new("KeyframeSequence")
	ks.Name = entry.name
	ks.Loop = entry.looped
	ks.Priority = (Enum.AnimationPriority :: any)[entry.priority] or Enum.AnimationPriority.Action

	local denom = math.max(nTotal - 1, 1)
	for f = 0, nTotal - 1 do
		local idx1 = f + 1
		local transforms: { [string]: CFrame } = {}
		for _, jIdx in activeIdxs do
			local jName = JOINT_ORDER[jIdx]
			local q = fullQuats[jIdx][idx1]
			if jIdx == 1 and fullPos then
				local p = fullPos[idx1]
				transforms[jName] = CFrame.new(p.X, p.Y, p.Z, q[1], q[2], q[3], q[4])
			elseif jIdx == 4 and fullProtL then
				local pl = fullProtL[idx1]
				transforms[jName] = CFrame.new(0, pl.Y, pl.Z, q[1], q[2], q[3], q[4])
			elseif jIdx == 7 and fullProtR then
				local pr = fullProtR[idx1]
				transforms[jName] = CFrame.new(0, pr.Y, pr.Z, q[1], q[2], q[3], q[4])
			else
				transforms[jName] = CFrame.new(0, 0, 0, q[1], q[2], q[3], q[4])
			end
		end

		local kf = Instance.new("Keyframe")
		kf.Name = string.format("K%03d", f)
		kf.Time = if f == nTotal - 1 then entry.duration else (f / denom) * entry.duration

		local fMarkers = markerByFrame[f]
		if fMarkers then
			for _, m in fMarkers do
				local km = Instance.new("KeyframeMarker")
				km.Name = m.name
				km.Value = m.value
				km.Parent = kf
			end
		end

		buildPoseTree("HumanoidRootPart", transforms, maskSet).Parent = kf
		kf.Parent = ks
	end

	return ks
end

-- Derive movement-compatible UPPER_BODY strike from any full-body strike with 65% hip-to-thorax torque compensation + VOR eye lock!
local function deriveUpperStrike(fullKs: KeyframeSequence, stanceLT: CFrame): KeyframeSequence
	local ks = Instance.new("KeyframeSequence")
	ks.Name = fullKs.Name .. "_Upper"
	ks.Loop = false
	ks.Priority = fullKs.Priority

	local stanceInv = stanceLT.Rotation:Inverse()
	for _, child in fullKs:GetChildren() do
		if child:IsA("Keyframe") then
			local transforms: { [string]: CFrame } = {}
			local ltCF = CFrame.identity
			for _, d in child:GetDescendants() do
				if d:IsA("Pose") then
					if d.Name == "LowerTorso" then ltCF = d.CFrame
					elseif UPPER_MASK[d.Name] then transforms[d.Name] = d.CFrame end
				end
			end
			-- Fold 65% of full-body hip yaw (45% pitch, 35% roll) into UpperTorso so walking punches still whip hard!
			local rx, ry, rz = (stanceInv * ltCF.Rotation):ToOrientation()
			local tx = CFrame.fromOrientation(math.clamp(rx * 0.45, -0.28, 0.28), math.clamp(ry * 0.65, -0.52, 0.52), math.clamp(rz * 0.35, -0.21, 0.21))
			if transforms.UpperTorso then
				transforms.UpperTorso = tx * transforms.UpperTorso
			end
			if transforms.Head then
				transforms.Head = transforms.Head * CFrame.Angles(0, -math.clamp(ry * 0.65, -0.52, 0.52) * 0.75, 0)
			end
			local kf = Instance.new("Keyframe")
			kf.Name = child.Name
			kf.Time = child.Time
			for _, m in child:GetChildren() do
				if m:IsA("KeyframeMarker") then m:Clone().Parent = kf end
			end
			buildPoseTree("HumanoidRootPart", transforms, UPPER_MASK).Parent = kf
			kf.Parent = ks
		end
	end
	return ks
end

-- Exact smooth piecewise-cubic envelope evaluator for 60Hz biomechanical victim & KO curves
local function evalEnv(knots: { { number } }, t: number): number
	local n = #knots
	if t <= knots[1][1] then return knots[1][2] end
	if t >= knots[n][1] then return knots[n][2] end
	local seg = 1
	while seg < n - 1 and t > knots[seg + 1][1] do seg += 1 end
	local t0, v0 = knots[seg][1], knots[seg][2]
	local t1, v1 = knots[seg + 1][1], knots[seg + 1][2]
	local u = math.clamp((t - t0) / math.max(t1 - t0, 1e-5), 0, 1)
	local s = u * u * (3 - 2 * u)
	return v0 + (v1 - v0) * s
end

local function extractPoseMap(ks: KeyframeSequence): { [string]: CFrame }
	local out: { [string]: CFrame } = {}
	local bestKf: Keyframe? = nil
	for _, ch in ks:GetChildren() do
		if ch:IsA("Keyframe") and (not bestKf or ch.Time < bestKf.Time) then
			bestKf = ch
		end
	end
	if bestKf then
		for _, d in bestKf:GetDescendants() do
			if d:IsA("Pose") and d.Name ~= "HumanoidRootPart" then
				out[d.Name] = d.CFrame
			end
		end
	end
	return out
end

local function makeProceduralClip(
	name: string, dur: number, prio: Enum.AnimationPriority, looped: boolean, maskSet: { [string]: boolean }?,
	markers: { { t: number, name: string, value: string } },
	evalFrame: (t: number) -> { [string]: CFrame }
): KeyframeSequence
	local ks = Instance.new("KeyframeSequence")
	ks.Name = name
	ks.Loop = looped
	ks.Priority = prio
	local steps = math.floor(dur * 60 + 0.5)
	local markerByF: { [number]: { { name: string, value: string } } } = {}
	for _, m in markers do
		local f = math.clamp(math.floor(m.t * 60 + 0.5), 0, steps)
		if not markerByF[f] then markerByF[f] = {} end
		table.insert(markerByF[f], { name = m.name, value = m.value })
	end
	for f = 0, steps do
		local t = if f == steps then dur else (f / steps) * dur
		local kf = Instance.new("Keyframe")
		kf.Name = string.format("K%03d", f)
		kf.Time = t
		if markerByF[f] then
			for _, m in markerByF[f] do
				local km = Instance.new("KeyframeMarker")
				km.Name = m.name; km.Value = m.value; km.Parent = kf
			end
		end
		buildPoseTree("HumanoidRootPart", evalFrame(t), maskSet).Parent = kf
		kf.Parent = ks
	end
	return ks
end

local function buildVictimAndKOClips(stance: { [string]: CFrame }, guard: { [string]: CFrame }): { KeyframeSequence }
	local out: { KeyframeSequence } = {}
	local INV_SCALE = 2.0 / 2.1924231 -- compensates Roblox Animator HipHeight/2.0 translation scaling!
	local function ang(rx: number, ry: number, rz: number): CFrame
		return CFrame.fromEulerAnglesXYZ(math.rad(rx), math.rad(ry), math.rad(rz))
	end
	local function deltaFrame(base: { [string]: CFrame }, dp: Vector3, dRot: { [string]: CFrame }): { [string]: CFrame }
		local tr: { [string]: CFrame } = {}
		for _, jn in JOINT_ORDER do
			local b = base[jn] or CFrame.identity
			local dr = dRot[jn]
			if jn == "LowerTorso" then
				local p = b.Position + dp * INV_SCALE
				tr[jn] = CFrame.new(p) * b.Rotation * (dr or CFrame.identity)
			else
				tr[jn] = if dr then b * dr else b
			end
		end
		return tr
	end

	-- 1. Recv_JabHead (0.38s): sharp chin whip + tight defensive flinch
	table.insert(out, makeProceduralClip("Recv_JabHead", 0.38, Enum.AnimationPriority.Action3, false, nil,
		{ { t = 0.050, name = "ImpactPeak", value = "JabHead" }, { t = 0.250, name = "CancelOpen", value = "Recover" } },
		function(t)
			local h = evalEnv({ {0,0},{0.025,0.72},{0.050,1},{0.085,0.92},{0.250,-0.12},{0.38,0} }, t)
			local b = evalEnv({ {0,0},{0.045,0.45},{0.095,1},{0.160,0.65},{0.280,-0.05},{0.38,0} }, t)
			return deltaFrame(stance, Vector3.new(0.02*b, -0.05*b, 0.16*b), {
				LowerTorso = ang(5*b, -4*b, 0), UpperTorso = ang(11*b, -7*b, -3*b), Head = ang(30*h, -12*h, -8*h),
				LeftUpperArm = ang(6*b, 4*b, 10*b), RightUpperArm = ang(8*b, -4*b, -10*b),
				RightUpperLeg = ang(-6*b, 0, 0), RightLowerLeg = ang(-12*b, 0, 0),
			})
		end))

	-- 2. Recv_CrossHeavy (0.60s): violent jaw whip + arched back + rear stagger step
	table.insert(out, makeProceduralClip("Recv_CrossHeavy", 0.60, Enum.AnimationPriority.Action3, false, nil,
		{ { t = 0.067, name = "ImpactPeak", value = "CrossHeavy" }, { t = 0.233, name = "Step", value = "Stagger" }, { t = 0.467, name = "CancelOpen", value = "Recover" } },
		function(t)
			local h = evalEnv({ {0,0},{0.030,0.75},{0.067,1},{0.133,0.92},{0.38,-0.16},{0.50,0.04},{0.60,0} }, t)
			local b = evalEnv({ {0,0},{0.050,0.42},{0.120,1},{0.200,0.85},{0.42,0.10},{0.60,0} }, t)
			local s = evalEnv({ {0,0},{0.100,0.10},{0.180,1},{0.250,0.80},{0.48,0.12},{0.60,0} }, t)
			return deltaFrame(stance, Vector3.new(0.08*b, -0.22*b, 0.48*b), {
				LowerTorso = ang(14*b, 16*b, 5*b), UpperTorso = ang(24*b, 20*b, 8*b), Head = ang(42*h, 26*h, 14*h),
				LeftUpperArm = ang(-8*b, -12*b, -24*b), RightUpperArm = ang(-10*b, 14*b, 26*b),
				LeftLowerArm = ang(-18*b, 0, 0), RightLowerArm = ang(-22*b, 0, 0),
				RightUpperLeg = ang(-24*s, 0, 0), RightLowerLeg = ang(-30*s, 0, 0),
				LeftUpperLeg = ang(14*b, 0, 0), LeftLowerLeg = ang(-20*b, 0, 0),
			})
		end))

	-- 3. Recv_HookLeft (0.58s): >50deg rotational jaw spin LEFT + counter-whip + side stumble
	table.insert(out, makeProceduralClip("Recv_HookLeft", 0.58, Enum.AnimationPriority.Action3, false, nil,
		{ { t = 0.067, name = "ImpactPeak", value = "HookLeft" }, { t = 0.200, name = "Step", value = "SideStumble" }, { t = 0.450, name = "CancelOpen", value = "Recover" } },
		function(t)
			local h = evalEnv({ {0,0},{0.030,0.80},{0.067,1},{0.125,0.90},{0.36,-0.14},{0.48,0.03},{0.58,0} }, t)
			local b = evalEnv({ {0,0},{0.055,0.40},{0.120,1},{0.210,0.80},{0.42,0.08},{0.58,0} }, t)
			return deltaFrame(stance, Vector3.new(-0.42*b, -0.20*b, 0.18*b), {
				LowerTorso = ang(6*b, 24*b, 12*b), UpperTorso = ang(10*b, 36*b, 16*b), Head = ang(16*h, 52*h, 24*h),
				LeftUpperArm = ang(12*b, -20*b, -22*b), RightUpperArm = ang(4*b, 24*b, 18*b),
				LeftUpperLeg = ang(14*b, 10*b, -18*b), LeftLowerLeg = ang(-28*b, 0, 0),
				RightUpperLeg = ang(-8*b, 0, 10*b), RightLowerLeg = ang(-16*b, 0, 0),
			})
		end))

	-- 4. Recv_Uppercut (0.68s): chin skyward launch + brief heel lift + heavy knee-buckle drop
	table.insert(out, makeProceduralClip("Recv_Uppercut", 0.68, Enum.AnimationPriority.Action3, false, nil,
		{ { t = 0.067, name = "ImpactPeak", value = "Uppercut" }, { t = 0.250, name = "Step", value = "Buckle" }, { t = 0.533, name = "CancelOpen", value = "Recover" } },
		function(t)
			local h = evalEnv({ {0,0},{0.030,0.80},{0.067,1},{0.150,0.94},{0.36,0.25},{0.55,-0.06},{0.68,0} }, t)
			local b = evalEnv({ {0,0},{0.050,0.50},{0.117,1},{0.210,0.72},{0.44,0.15},{0.68,0} }, t)
			local k = evalEnv({ {0,0},{0.117,-0.35},{0.200,0.65},{0.260,1},{0.45,0.35},{0.68,0} }, t)
			local lift = evalEnv({ {0,0},{0.080,0},{0.120,0.15},{0.180,0.06},{0.240,0},{0.68,0} }, t)
			local kp = math.max(k, 0)
			return deltaFrame(stance, Vector3.new(0, lift - 0.30*kp, 0.22*b + 0.22*kp), {
				LowerTorso = ang(18*b, -6*b, 0), UpperTorso = ang(32*b, -8*b, 0), Head = ang(54*h, -10*h, -6*h),
				LeftUpperArm = ang(-16*b, -14*b, -32*b), RightUpperArm = ang(-18*b, 14*b, 34*b),
				LeftUpperLeg = ang(26*kp + 10*math.min(k, 0), 0, 0), LeftLowerLeg = ang(-46*kp, 0, 0),
				RightUpperLeg = ang(22*kp + 10*math.min(k, 0), 0, 0), RightLowerLeg = ang(-42*kp, 0, 0),
			})
		end))

	-- 5. Recv_LiverShot (1.10s): iconic delayed vagus-nerve 54-deg gut crunch clutching right floating ribs!
	table.insert(out, makeProceduralClip("Recv_LiverShot", 1.10, Enum.AnimationPriority.Action3, false, nil,
		{ { t = 0.067, name = "ImpactPeak", value = "Liver" }, { t = 0.250, name = "LiverCollapse", value = "Crunch" }, { t = 0.883, name = "CancelOpen", value = "Recover" } },
		function(t)
			local s1 = evalEnv({ {0,0},{0.050,1},{0.130,0.85},{0.240,0},{1.10,0} }, t)
			local c  = evalEnv({ {0,0},{0.110,0.08},{0.240,0.72},{0.420,1},{0.640,0.96},{0.880,0.25},{1.10,0} }, t)
			local ra = evalEnv({ {0,0},{0.120,0.10},{0.250,0.80},{0.440,1},{0.720,0.95},{0.960,0.30},{1.10,0} }, t)
			local sh = if t >= 0.38 and t <= 0.66 then 2.0 * math.sin(t * 26) * c else 0
			return deltaFrame(stance, Vector3.new(0.06*c, -0.68*c, 0.18*c), {
				LowerTorso = ang(-18*c, -10*c, -6*c),
				UpperTorso = ang(-14*s1 - 54*c, -16*c, -10*s1 - 14*c),
				Head = ang(-24*c + sh, -10*c, -8*c),
				RightUpperArm = ang(22*ra, 0, -14*ra), RightLowerArm = ang(86*ra, 0, 0),
				LeftUpperArm = ang(30*c, -26*c, 22*c), LeftLowerArm = ang(74*c, 0, 0),
				LeftUpperLeg = ang(44*c, 0, 0), LeftLowerLeg = ang(-76*c, 0, 0),
				RightUpperLeg = ang(40*c, 0, 0), RightLowerLeg = ang(-72*c, 0, 0),
			})
		end))

	-- 6. Recv_GuardBlock (0.26s, UPPER_BODY): damped RK4 shell impact compression
	table.insert(out, makeProceduralClip("Recv_GuardBlock", 0.26, Enum.AnimationPriority.Action2, false, UPPER_MASK,
		{ { t = 0.033, name = "ImpactPeak", value = "GuardBlock" }, { t = 0.150, name = "CancelOpen", value = "Counter" } },
		function(t)
			local wn, zeta = math.pi * 2 * 7.2, 0.52
			local wd = wn * math.sqrt(1 - zeta * zeta)
			local g = if t < 0.033 then (t / 0.033) * (t / 0.033) * (3 - 2 * (t / 0.033))
				else math.exp(-zeta * wn * (t - 0.033)) * (math.cos(wd * (t - 0.033)) + (zeta * wn / wd) * math.sin(wd * (t - 0.033)))
			if 0.26 - t < 0.045 then
				local u = (0.26 - t) / 0.045
				g *= u * u * (3 - 2 * u)
			end
			return deltaFrame(guard, Vector3.zero, {
				UpperTorso = ang(9*g, 5*g, -3*g), Head = ang(-10*g, 0, 0),
				LeftUpperArm = ang(6*g, 8*g, 6*g), RightUpperArm = ang(6*g, -8*g, -6*g),
			})
		end))

	-- 7. Recv_GuardBreak (0.88s): both arms blasted wide open + chest exposed + dizzy 2-step stumble
	table.insert(out, makeProceduralClip("Recv_GuardBreak", 0.88, Enum.AnimationPriority.Action3, false, nil,
		{ { t = 0.083, name = "ImpactPeak", value = "GuardBreak" }, { t = 0.100, name = "GuardShatter", value = "Open" }, { t = 0.767, name = "CancelOpen", value = "Recover" } },
		function(t)
			local b = evalEnv({ {0,0},{0.050,0.72},{0.110,1},{0.280,0.92},{0.580,0.58},{0.780,0.14},{0.880,0} }, t)
			local a = evalEnv({ {0,0},{0.045,0.80},{0.100,1},{0.300,0.96},{0.550,0.55},{0.760,0.12},{0.880,0} }, t)
			local d = evalEnv({ {0,0},{0.100,1},{0.250,-0.90},{0.440,0.70},{0.620,-0.45},{0.780,0.10},{0.880,0} }, t)
			return deltaFrame(stance, Vector3.new(0.16*d*b, -0.26*b, 0.62*b), {
				LowerTorso = ang(14*b, -10*b, 10*d*b), UpperTorso = ang(24*b, -14*b, 14*d*b),
				Head = ang(32*b, 22*d*b, 18*d*b),
				LeftUpperArm = ang(-12*a, -26*a, -58*a), LeftLowerArm = ang(-52*a, 0, 0),
				RightUpperArm = ang(-14*a, 28*a, 62*a), RightLowerArm = ang(-56*a, 0, 0),
				RightUpperLeg = ang(-20*b, 0, 0), RightLowerLeg = ang(-28*b, 0, 0),
				LeftUpperLeg = ang(16*b, 0, 0), LeftLowerLeg = ang(-26*b, 0, 0),
			})
		end))

	-- 8 & 9. FLOOR-FLUSH SUPINE KNOCKDOWN KO (1.24s) + DOWNED LOOP (1.60s)
	-- Exact Place1 target effective root drop: t_y_eff = -(2.1924231 + 1.0 - 1.0 - 0.5) = -1.6924231 studs!
	-- WAIST_COMP = +2.7 deg lifts Neck pivot +0.08 so Head (Z=1.16) & Torso (Z=1.00) & Feet ALL rest 0.0000 flush on canvas!
	local TY_SUPINE = -1.6924231 * INV_SCALE
	local WC = 2.7
	local SUPINE: { [string]: CFrame } = {
		LowerTorso    = CFrame.new(0, TY_SUPINE, 0.95 * INV_SCALE) * ang(90, 0, 0),
		UpperTorso    = ang(WC, 0, 0),
		Head          = ang(-WC, 16, 0),
		LeftUpperArm  = CFrame.Angles(0, 0, math.rad(-56)) * CFrame.Angles(math.rad(-WC + 4), 0, 0),
		LeftLowerArm  = CFrame.Angles(0, 0, math.rad(-18)) * CFrame.Angles(math.rad(6), 0, 0),
		LeftHand      = CFrame.identity,
		RightUpperArm = CFrame.Angles(0, 0, math.rad(62))  * CFrame.Angles(math.rad(-WC + 3), 0, 0),
		RightLowerArm = CFrame.Angles(0, 0, math.rad(16))  * CFrame.Angles(math.rad(5), 0, 0),
		RightHand     = CFrame.identity,
		LeftUpperLeg  = CFrame.Angles(0, 0, math.rad(-8)),
		LeftLowerLeg  = CFrame.identity,
		LeftFoot      = CFrame.identity,
		RightUpperLeg = CFrame.Angles(0, 0, math.rad(10)) * CFrame.Angles(math.rad(14), 0, 0),
		RightLowerLeg = CFrame.Angles(math.rad(-28), 0, 0),
		RightFoot     = CFrame.Angles(math.rad(14), 0, 0),
	}
	local STUN: { [string]: CFrame } = {}
	for _, jn in JOINT_ORDER do STUN[jn] = stance[jn] or CFrame.identity end
	STUN.LowerTorso = CFrame.new(0, -0.30 * INV_SCALE, 0.25 * INV_SCALE) * (stance.LowerTorso.Rotation * ang(18, -8, 0))
	STUN.UpperTorso = stance.UpperTorso * ang(28, -10, 0)
	STUN.Head       = stance.Head * ang(46, 14, 8)
	STUN.LeftUpperArm  = ang(12, -15, -42); STUN.LeftLowerArm  = ang(22, 0, 0)
	STUN.RightUpperArm = ang(10,  15,  46); STUN.RightLowerArm = ang(24, 0, 0)
	STUN.LeftUpperLeg  = ang(20, 0, -6); STUN.LeftLowerLeg = ang(-38, 0, 0)
	STUN.RightUpperLeg = ang(16, 0,  6); STUN.RightLowerLeg = ang(-34, 0, 0)

	local FALL: { [string]: CFrame } = {}
	for _, jn in JOINT_ORDER do FALL[jn] = SUPINE[jn] end
	FALL.LowerTorso = CFrame.new(0, -1.16 * INV_SCALE, 0.65 * INV_SCALE) * ang(62, 0, 0)
	FALL.UpperTorso = ang(10, 0, 0); FALL.Head = ang(14, 10, 0)
	FALL.LeftUpperArm  = CFrame.Angles(0, 0, math.rad(-48)) * CFrame.Angles(math.rad(28), 0, 0)
	FALL.RightUpperArm = CFrame.Angles(0, 0, math.rad(52))  * CFrame.Angles(math.rad(24), 0, 0)
	FALL.LeftUpperLeg  = CFrame.Angles(math.rad(24), 0, math.rad(-6)); FALL.LeftLowerLeg = ang(-32, 0, 0)
	FALL.RightUpperLeg = CFrame.Angles(math.rad(28), 0, math.rad(8)); FALL.RightLowerLeg = ang(-44, 0, 0)

	local BOUNCE: { [string]: CFrame } = {}
	for _, jn in JOINT_ORDER do BOUNCE[jn] = SUPINE[jn] end
	BOUNCE.LowerTorso = CFrame.new(0, TY_SUPINE + 0.065 * INV_SCALE, 0.92 * INV_SCALE) * ang(86.5, 0, 0)
	BOUNCE.UpperTorso = ang(WC - 3.0, 0, 0); BOUNCE.Head = ang(-WC - 5.0, 12, 0)
	BOUNCE.LeftUpperArm  = CFrame.Angles(0, 0, math.rad(-52)) * CFrame.Angles(math.rad(14), 0, 0)
	BOUNCE.RightUpperArm = CFrame.Angles(0, 0, math.rad(58))  * CFrame.Angles(math.rad(12), 0, 0)

	local koStages = {
		{ t = 0.00, p = stance },
		{ t = 0.16, p = STUN },
		{ t = 0.40, p = FALL },
		{ t = 0.55, p = SUPINE },
		{ t = 0.67, p = BOUNCE },
		{ t = 0.84, p = SUPINE },
		{ t = 1.24, p = SUPINE },
	}
	table.insert(out, makeProceduralClip("KnockdownKO", 1.24, Enum.AnimationPriority.Action4, false, nil,
		{ { t = 0.55, name = "CanvasImpact", value = "Back" }, { t = 0.84, name = "CanvasImpact", value = "Sprawl" } },
		function(t)
			local seg = 1
			while seg < #koStages - 1 and t > koStages[seg + 1].t do seg += 1 end
			local a, b = koStages[seg], koStages[seg + 1]
			local u = math.clamp((t - a.t) / math.max(b.t - a.t, 1e-5), 0, 1)
			local s = if seg == 2 then (u * u) else (u * u * (3 - 2 * u)) -- gravity acceleration during fall!
			local tr: { [string]: CFrame } = {}
			for _, jn in JOINT_ORDER do
				tr[jn] = (a.p[jn] or CFrame.identity):Lerp(b.p[jn] or CFrame.identity, s)
			end
			return tr
		end))

	table.insert(out, makeProceduralClip("KnockdownDowned", 1.60, Enum.AnimationPriority.Action4, true, nil, {},
		function(t)
			local ph = (t / 1.60) * math.pi * 2
			local br, tw = math.sin(ph), math.sin(ph * 2 + 0.6)
			local tr: { [string]: CFrame } = {}
			for _, jn in JOINT_ORDER do tr[jn] = SUPINE[jn] end
			tr.UpperTorso    = SUPINE.UpperTorso * ang(1.8 * br, 0, 0)
			tr.Head          = SUPINE.Head * ang(-1.8 * br, 5.0 * br, 0)
			tr.LeftLowerArm  = SUPINE.LeftLowerArm * ang(3.5 * tw, 0, 0)
			tr.RightLowerArm = SUPINE.RightLowerArm * ang(2.5 * br, 0, 0)
			return tr
		end))

	return out
end

function BoxingClipBuilderV2.BuildAll(dataModules: { { FPS: number, CLIPS: { ClipEntry } } }): { KeyframeSequence }
	local out: { KeyframeSequence } = {}
	local byName: { [string]: KeyframeSequence } = {}
	for _, mod in dataModules do
		for _, entry in mod.CLIPS do
			local ks = BoxingClipBuilderV2.BuildClip(entry, mod.FPS)
			table.insert(out, ks)
			byName[ks.Name] = ks
		end
	end

	-- Extract canonical ACCAD stance & guard poses from decoded Frame 0
	local stanceMap = if byName.BoxingIdle then extractPoseMap(byName.BoxingIdle) else {}
	local guardMap  = if byName.HighGuard  then extractPoseMap(byName.HighGuard)  else stanceMap
	local stanceLT  = stanceMap.LowerTorso or CFrame.identity

	-- Derive all 6 movement-compatible UPPER_BODY strikes (LowerTorso + legs Weight=0, 65% torque boost!)
	for _, sn in { "Jab", "Cross", "LeadHook", "RearUppercut", "LiverHook", "OverhandRight" } do
		if byName[sn] then
			table.insert(out, deriveUpperStrike(byName[sn], stanceLT))
		end
	end

	-- Synthesize all 7 Receiving-Side Victim clips + 2 exact Floor-Flush Supine KO clips!
	for _, vc in buildVictimAndKOClips(stanceMap, guardMap) do
		table.insert(out, vc)
	end

	return out
end

return BoxingClipBuilderV2