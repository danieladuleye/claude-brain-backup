--!strict
local fs = require("@lune/fs")
local serde = require("@lune/serde")
local roblox = require("@lune/roblox")

local Instance = roblox.Instance
local CFrame = roblox.CFrame
local Enum = roblox.Enum

local JOINT_ORDER = {
	"LowerTorso", "UpperTorso", "Head",
	"LeftUpperArm", "LeftLowerArm", "LeftHand",
	"RightUpperArm", "RightLowerArm", "RightHand",
	"LeftUpperLeg", "LeftLowerLeg", "LeftFoot",
	"RightUpperLeg", "RightLowerLeg", "RightFoot",
}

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

local B64_LOOKUP = table.create(256, -1)
do
	local alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
	for i = 1, #alphabet do
		B64_LOOKUP[string.byte(alphabet, i)] = i - 1
	end
end

local function decodeBase64ToBuffer(b64: string): buffer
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
		local b1 = bit32.bor(bit32.lshift(c1, 2), bit32.rshift(c2, 4))
		if o < outLen then buffer.writeu8(buf, o, b1); o += 1 end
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

local function buildPoseTree(partName: string, transforms: { [string]: any }, maskSet: { [string]: boolean }?): any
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

local raw = fs.readFile("boxing_v2_clips.json")
local parsed = serde.decode("json", raw)
local fps = parsed.fps or 60

local folder = Instance.new("Folder")
folder.Name = "BoxingAnimsV2"

local invPos = 1 / 4096
local invQuat = 1 / 32767
local invProt = 1 / 500

for _, entry in parsed.clips do
	local buf = decodeBase64ToBuffer(entry.data)
	local nFrames = buffer.readu16(buf, 0)
	local maskSet: { [string]: boolean }? = if entry.mask == "LOWER"
		then LOWER_MASK
		elseif entry.mask == "UPPER" then UPPER_MASK
		else nil

	local markerByFrame: { [number]: { { name: string, value: string } } } = {}
	for _, m in entry.markers do
		local f = math.clamp(math.floor(m.t * fps + 0.5), 0, nFrames - 1)
		if not markerByFrame[f] then markerByFrame[f] = {} end
		table.insert(markerByFrame[f], { name = m.name, value = m.value })
	end

	local ks = Instance.new("KeyframeSequence")
	ks.Name = entry.name
	ks.Loop = entry.looped
	ks.Priority = (Enum.AnimationPriority :: any)[entry.priority]

	local offset = 2
	local denom = math.max(nFrames - 1, 1)

	for f = 0, nFrames - 1 do
		local px = buffer.readi16(buf, offset) * invPos; offset += 2
		local py = buffer.readi16(buf, offset) * invPos; offset += 2
		local pz = buffer.readi16(buf, offset) * invPos; offset += 2

		local transforms: { [string]: any } = {}
		for _, jName in JOINT_ORDER do
			local qx = buffer.readi16(buf, offset) * invQuat; offset += 2
			local qy = buffer.readi16(buf, offset) * invQuat; offset += 2
			local qz = buffer.readi16(buf, offset) * invQuat; offset += 2
			local qw = buffer.readi16(buf, offset) * invQuat; offset += 2
			local mag = math.sqrt(qx * qx + qy * qy + qz * qz + qw * qw)
			if mag > 1e-5 then
				qx /= mag; qy /= mag; qz /= mag; qw /= mag
			else
				qx, qy, qz, qw = 0, 0, 0, 1
			end
			if jName == "LowerTorso" then
				transforms[jName] = CFrame.new(px, py, pz, qx, qy, qz, qw)
			else
				transforms[jName] = CFrame.new(0, 0, 0, qx, qy, qz, qw)
			end
		end

		local ldy = buffer.readi8(buf, offset) * invProt; offset += 1
		local ldz = buffer.readi8(buf, offset) * invProt; offset += 1
		local rdy = buffer.readi8(buf, offset) * invProt; offset += 1
		local rdz = buffer.readi8(buf, offset) * invProt; offset += 1
		if ldy ~= 0 or ldz ~= 0 then
			transforms.LeftUpperArm = CFrame.new(0, ldy, ldz) * transforms.LeftUpperArm.Rotation
		end
		if rdy ~= 0 or rdz ~= 0 then
			transforms.RightUpperArm = CFrame.new(0, rdy, rdz) * transforms.RightUpperArm.Rotation
		end

		local kf = Instance.new("Keyframe")
		kf.Name = string.format("K%03d", f)
		kf.Time = if f == nFrames - 1 then entry.duration else (f / denom) * entry.duration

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

	ks.Parent = folder
	print(string.format("  Packed %-16s | %3d keys | %.2fs | loop=%-5s | %s",
		ks.Name, nFrames, entry.duration, tostring(entry.looped), entry.priority))
end

local bytes = roblox.serializeModel({ folder })
fs.writeFile("BoxingAnimsV2.rbxm", bytes)
print(string.format("\nWrote BoxingAnimsV2.rbxm (%.1f KB, 21 KeyframeSequences)!", #bytes / 1024))
