--!strict
-- BufferNet.luau
-- Lightweight binary packet helper + per-player token-bucket rate limiter.
-- Use for high-frequency combat/movement/FX remotes instead of bloated string-keyed tables.

local Players = game:GetService("Players")

local BufferNet = {}

export type RateBucket = {
	tokens: number,
	lastRefill: number,
}

local buckets: { [Player]: { [string]: RateBucket } } = {}

Players.PlayerRemoving:Connect(function(player: Player)
	buckets[player] = nil
end)

-- Token-bucket rate limiter: returns true if the player has budget, false if throttled.
function BufferNet.allowRequest(player: Player, key: string, maxTokens: number, refillPerSec: number): boolean
	local now = os.clock()
	local playerBuckets = buckets[player]
	if not playerBuckets then
		playerBuckets = {}
		buckets[player] = playerBuckets
	end

	local bucket = playerBuckets[key]
	if not bucket then
		bucket = { tokens = maxTokens - 1, lastRefill = now }
		playerBuckets[key] = bucket
		return true
	end

	local elapsed = math.max(0, now - bucket.lastRefill)
	bucket.tokens = math.min(maxTokens, bucket.tokens + elapsed * refillPerSec)
	bucket.lastRefill = now

	if bucket.tokens < 1 then
		return false
	end

	bucket.tokens -= 1
	return true
end

-- Pack a 1-byte event/action id + compact Vector3 (3x f32 = 12 bytes) -> 13 bytes total.
function BufferNet.packActionVec3(actionId: number, vec: Vector3): buffer
	local buf = buffer.create(13)
	buffer.writeu8(buf, 0, actionId)
	buffer.writef32(buf, 1, vec.X)
	buffer.writef32(buf, 5, vec.Y)
	buffer.writef32(buf, 9, vec.Z)
	return buf
end

-- Unpack safely; returns nil if the buffer is malformed or truncated (exploit guard).
function BufferNet.unpackActionVec3(buf: unknown): (number?, Vector3?)
	if typeof(buf) ~= "buffer" then
		return nil, nil
	end
	if buffer.len(buf) ~= 13 then
		return nil, nil
	end

	local actionId = buffer.readu8(buf, 0)
	local x = buffer.readf32(buf, 1)
	local y = buffer.readf32(buf, 5)
	local z = buffer.readf32(buf, 9)

	-- Reject NaN or Inf values from modified clients
	if x ~= x or y ~= y or z ~= z or math.abs(x) == math.huge or math.abs(y) == math.huge or math.abs(z) == math.huge then
		return nil, nil
	end

	return actionId, Vector3.new(x, y, z)
end

-- Pack a compact hit feedback packet: targetId (u32), damage (u16), isCrit (u8) -> 7 bytes.
function BufferNet.packHitFeedback(targetId: number, damage: number, isCrit: boolean): buffer
	local buf = buffer.create(7)
	buffer.writeu32(buf, 0, math.clamp(math.floor(targetId), 0, 0xFFFFFFFF))
	buffer.writeu16(buf, 4, math.clamp(math.floor(damage), 0, 65535))
	buffer.writeu8(buf, 6, if isCrit then 1 else 0)
	return buf
end

function BufferNet.unpackHitFeedback(buf: unknown): (number?, number?, boolean?)
	if typeof(buf) ~= "buffer" or buffer.len(buf) ~= 7 then
		return nil, nil, nil
	end
	local targetId = buffer.readu32(buf, 0)
	local damage = buffer.readu16(buf, 4)
	local isCrit = buffer.readu8(buf, 6) == 1
	return targetId, damage, isCrit
end

return BufferNet
