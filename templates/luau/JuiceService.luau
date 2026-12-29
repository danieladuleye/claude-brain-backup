--!strict
-- JuiceService.luau
-- Client-side Game Feel toolkit:
--   1. Quadratic Trauma Camera Shake (Squirrel Eiserloh formula: shake = trauma^2 * PerlinNoise)
--   2. Non-blocking Hitstop (pauses specific animators/movers without freezing UI)
--   3. FOV Kick & Decay
--   4. Damped Squash & Stretch for models/parts

local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local JuiceService = {}

local trauma = 0
local traumaDecay = 1.6 -- trauma units per second
local maxOffset = 0.85 -- studs
local maxAngleDeg = 3.5
local noiseSpeed = 24
local clockAccum = 0

local baseFov = 70
local fovKick = 0
local fovDecayRate = 18

local started = false

function JuiceService.start(defaultFov: number?)
	if started then
		return
	end
	started = true
	if defaultFov then
		baseFov = defaultFov
	end

	-- Bind after default camera update so shake applies cleanly without fighting CameraScript
	RunService:BindToRenderStep("JuiceCameraLayer", Enum.RenderPriority.Camera.Value + 10, function(dt: number)
		local camera = workspace.CurrentCamera
		if not camera then
			return
		end

		clockAccum += dt * noiseSpeed

		if trauma > 0 then
			local intensity = trauma * trauma
			local ox = maxOffset * intensity * math.noise(clockAccum, 1.37, 0)
			local oy = maxOffset * intensity * math.noise(2.91, clockAccum, 0)
			local rz = math.rad(maxAngleDeg * intensity * math.noise(clockAccum, 0, 5.13))

			camera.CFrame = camera.CFrame * CFrame.new(ox, oy, 0) * CFrame.Angles(0, 0, rz)
			trauma = math.max(0, trauma - traumaDecay * dt)
		end

		if math.abs(fovKick) > 0.05 then
			camera.FieldOfView = baseFov + fovKick
			fovKick = fovKick * math.exp(-fovDecayRate * dt)
		elseif camera.FieldOfView ~= baseFov and math.abs(camera.FieldOfView - baseFov) < 0.1 then
			camera.FieldOfView = baseFov
		end
	end)
end

-- Add trauma in [0, 1] range: light hit ~0.25, heavy hit ~0.55, explosion ~1.0
function JuiceService.addTrauma(amount: number)
	trauma = math.clamp(trauma + amount, 0, 1)
end

-- Punch camera FOV briefly (negative = zoom in on charge, positive = zoom out on burst/dash)
function JuiceService.kickFov(deltaDegrees: number)
	fovKick = math.clamp(fovKick + deltaDegrees, -20, 25)
end

-- Freeze an Animator briefly for melee impact weight without locking UI or other players
function JuiceService.hitstopAnimator(animator: Animator?, durationSec: number)
	if not animator or durationSec <= 0 then
		return
	end
	local tracks = animator:GetPlayingAnimationTracks()
	local prevSpeeds: { [AnimationTrack]: number } = {}
	for _, track in ipairs(tracks) do
		prevSpeeds[track] = track.Speed
		track:AdjustSpeed(0)
	end

	task.delay(durationSec, function()
		for track, speed in pairs(prevSpeeds) do
			if track.IsPlaying then
				track:AdjustSpeed(speed)
			end
		end
	end)
end

-- Volume-preserving squash & stretch on a single BasePart (e.g. chest, crate, projectile)
function JuiceService.squashPart(part: BasePart, stretchY: number, durationSec: number?)
	local origSize = part.Size
	local dur = durationSec or 0.18
	local xzScale = 1 / math.sqrt(math.max(0.2, stretchY))
	part.Size = Vector3.new(origSize.X * xzScale, origSize.Y * stretchY, origSize.Z * xzScale)

	local tween = TweenService:Create(
		part,
		TweenInfo.new(dur, Enum.EasingStyle.Back, Enum.EasingDirection.Out),
		{ Size = origSize }
	)
	tween:Play()
end

return JuiceService
