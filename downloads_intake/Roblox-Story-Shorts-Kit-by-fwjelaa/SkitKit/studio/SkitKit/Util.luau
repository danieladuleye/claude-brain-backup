--!nocheck
-- SkitKit.Util :: easing, keyed tracks, seeded randomness. Everything is a pure function of its inputs.

local U = {}

function U.clamp01(x)
	return math.clamp(x, 0, 1)
end

function U.seg(t, a, b) -- 0..1 progress of t through [a, b]
	if b <= a then
		return t >= a and 1 or 0
	end
	return math.clamp((t - a) / (b - a), 0, 1)
end

local EASE = {
	linear = function(x)
		return x
	end,
	smooth = function(x) -- smoothstep, the default for camera moves
		return x * x * (3 - 2 * x)
	end,
	out = function(x)
		return 1 - (1 - x) ^ 2
	end,
	snap = function(x) -- fast start, soft landing: the reaction-pose ease
		return 1 - (1 - x) ^ 4
	end,
	inq = function(x)
		return x * x
	end,
	inout = function(x)
		return x < 0.5 and 4 * x ^ 3 or 1 - (-2 * x + 2) ^ 3 / 2
	end,
	back = function(x) -- overshoot then settle: pops, bubbles, stars
		local c1, c3 = 1.70158, 2.70158
		return 1 + c3 * (x - 1) ^ 3 + c1 * (x - 1) ^ 2
	end,
	hold = function(x) -- step at the end (stays on the previous value)
		return x >= 1 and 1 or 0
	end,
}
U.EASE = EASE

function U.ease(name, x)
	x = math.clamp(x, 0, 1)
	return (EASE[name or "smooth"] or EASE.smooth)(x)
end

function U.lerp(a, b, x)
	if typeof(a) == "CFrame" then
		return a:Lerp(b, x)
	elseif typeof(a) == "Color3" then
		return a:Lerp(b, x)
	end
	return a + (b - a) * x
end

-- keys = { {t, value, ease = "smooth"}, ... } sorted by t. The ease belongs to the segment that ends at that key.
function U.track(keys, t)
	if not keys or #keys == 0 then
		return nil
	end
	if t <= keys[1][1] then
		return keys[1][2]
	end
	for i = 1, #keys - 1 do
		local a, b = keys[i], keys[i + 1]
		if t < b[1] then
			return U.lerp(a[2], b[2], U.ease(b.ease, U.seg(t, a[1], b[1])))
		end
	end
	return keys[#keys][2]
end

-- deterministic pseudo-random in [0, 1) from any number of integer-ish inputs
function U.hash(...)
	local h = 2166136261
	for _, v in { ... } do
		h = bit32.bxor(h, math.floor(v * 1000) % 4294967296)
		h = (h * 16777619) % 4294967296
	end
	return (h % 1000003) / 1000003
end

function U.noise(t, seed)
	return math.noise(t, (seed or 0) * 1.618 + 0.5, 3.7)
end

function U.rad3(v) -- degrees Vector3 -> rotation CFrame (yaw Y, then pitch X, then roll Z)
	return CFrame.Angles(0, math.rad(v.Y), 0) * CFrame.Angles(math.rad(v.X), 0, 0) * CFrame.Angles(0, 0, math.rad(v.Z))
end

function U.yaw(deg)
	return CFrame.Angles(0, math.rad(deg or 0), 0)
end

return U
