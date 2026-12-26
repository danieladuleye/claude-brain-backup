--!strict
local roblox = require("@lune/roblox")
local _G_any: any = _G
_G_any.Instance = roblox.Instance
_G_any.CFrame = roblox.CFrame
_G_any.Vector3 = roblox.Vector3
_G_any.Enum = roblox.Enum

local BoxingClipDataA = require("./BoxingClipDataA")
local BoxingClipDataB = require("./BoxingClipDataB")
local BoxingClipBuilder = require("./BoxingClipBuilder")

local seqs = BoxingClipBuilder.BuildAll({ BoxingClipDataA, BoxingClipDataB })
print(string.format("Lune buffer decode check: built %d KeyframeSequences cleanly!", #seqs))
assert(#seqs == 21, "Expected 21 clips!")
for _, ks in seqs do
	local kfs = ks:GetChildren()
	assert(#kfs >= 15, ks.Name .. " too few keyframes!")
	local firstKF = kfs[1]
	local lastKF = kfs[#kfs]
	print(string.format("  %-16s | keys=%3d | dur=%.2fs | loop=%-5s | prio=%s",
		ks.Name, #kfs, lastKF.Time, tostring(ks.Loop), tostring(ks.Priority.Name)))
end
print("ALL 21 V2 CLIPS DECODED WITH ZERO ERRORS!")
