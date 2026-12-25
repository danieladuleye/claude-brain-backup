--!strict
-- Non-compounding Camera FX controller for flight:
-- Finite FOV/offset/roll envelopes, trauma^2 Perlin noise shake, and WCAG-safe impact frames.
-- Undoes last frame's offset at Camera - 1 and applies fresh offset at Camera + 1 so Roblox's
-- built-in CameraModule never drifts or fights our effects.
local GuiService = game:GetService("GuiService")
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")

local FlightConfig = require(script.Parent:WaitForChild("FlightConfig"))

local FlightCameraFX = {}

type Pulse = {
	elapsed: number,
	duration: number,
	fovPeak: number,
	attackRatio: number,
}

local started = false
local targetBaseFOV = FlightConfig.Camera.BaseFOV
local currentDynamicFOV = 0
local targetDynamicFOV = 0
local currentBankRollDeg = 0
local targetBankRollDeg = 0

local trauma = 0
local noiseClock = 0
local pulses: { Pulse } = {}

-- Exact applied values from previous frame so we can cleanly undo before Roblox CameraModule updates
local appliedOffsetCF = CFrame.identity
local appliedFOVDelta = 0

-- Reusable post-processing instances for impact flash & boost speed blur
local colorCorrection: ColorCorrectionEffect? = nil
local blurEffect: BlurEffect? = nil
local flashTimer = 0
local flashDuration = 0
local flashStrength = 0
local blurStrength = 0

local function reducedMotion(): boolean
	return GuiService.ReducedMotionEnabled
end

local function ensurePostFX()
	if not colorCorrection or not colorCorrection.Parent then
		local cc = Lighting:FindFirstChild("FlightImpactCC") :: ColorCorrectionEffect?
		if not cc then
			cc = Instance.new("ColorCorrectionEffect")
			cc.Name = "FlightImpactCC"
			cc.Enabled = false
			cc.Parent = Lighting
		end
		colorCorrection = cc
	end
	if not blurEffect or not blurEffect.Parent then
		local b = Lighting:FindFirstChild("FlightSpeedBlur") :: BlurEffect?
		if not b then
			b = Instance.new("BlurEffect")
			b.Name = "FlightSpeedBlur"
			b.Size = 0
			b.Enabled = false
			b.Parent = Lighting
		end
		blurEffect = b
	end
end

function FlightCameraFX.SetFlightTargets(fovDelta: number, rollDeg: number, speedBlur: number?)
	targetDynamicFOV = fovDelta
	targetBankRollDeg = math.clamp(rollDeg, -FlightConfig.Camera.MaxCameraRollDeg, FlightConfig.Camera.MaxCameraRollDeg)
	blurStrength = math.clamp(speedBlur or 0, 0, 10)
end

-- Finite FOV pulse (attack to peak, smooth cubic decay back to exact 0)
function FlightCameraFX.PulseFOV(fovPeak: number, duration: number, attackRatio: number?)
	table.insert(pulses, {
		elapsed = 0,
		duration = math.max(0.04, duration),
		fovPeak = fovPeak,
		attackRatio = math.clamp(attackRatio or 0.2, 0.05, 0.8),
	})
end

function FlightCameraFX.AddTrauma(amount: number)
	local scale = reducedMotion() and 0.25 or 1.0
	trauma = math.clamp(trauma + amount * scale, 0, 1)
end

-- Brief 1-2 frame impact accent (respects ReducedMotionEnabled)
function FlightCameraFX.TriggerImpactFlash(strength: number, duration: number?)
	if reducedMotion() or not FlightConfig.Camera.ImpactFlashEnabled then
		return
	end
	ensurePostFX()
	flashStrength = math.clamp(strength, 0, 0.65)
	flashDuration = math.clamp(duration or 0.055, 0.03, 0.09)
	flashTimer = flashDuration
end

function FlightCameraFX.Reset()
	targetDynamicFOV = 0
	targetBankRollDeg = 0
	blurStrength = 0
	trauma = 0
	table.clear(pulses)
	flashTimer = 0
end

local function onPreCamera()
	local cam = workspace.CurrentCamera
	if not cam then
		return
	end
	-- Undo exact delta written at end of previous frame before CameraModule computes new CFrame
	if appliedOffsetCF ~= CFrame.identity then
		cam.CFrame = cam.CFrame * appliedOffsetCF:Inverse()
		appliedOffsetCF = CFrame.identity
	end
	if appliedFOVDelta ~= 0 then
		cam.FieldOfView = math.clamp(cam.FieldOfView - appliedFOVDelta, 40, 115)
		appliedFOVDelta = 0
	end
	targetBaseFOV = cam.FieldOfView
end

local function onPostCamera(dt: number)
	local cam = workspace.CurrentCamera
	if not cam then
		return
	end
	local safeDt = math.min(dt, 1 / 20)
	noiseClock += safeDt

	-- Smoothly track speed FOV & banking roll
	local fovAlpha = 1 - math.exp(-FlightConfig.Camera.FOVLerpSpeed * safeDt)
	currentDynamicFOV += (targetDynamicFOV - currentDynamicFOV) * fovAlpha

	local rollAlpha = 1 - math.exp(-FlightConfig.Camera.RollLerpSpeed * safeDt)
	currentBankRollDeg += (targetBankRollDeg - currentBankRollDeg) * rollAlpha

	-- Evaluate finite FOV pulses
	local pulseSum = 0
	local idx = 1
	while idx <= #pulses do
		local p = pulses[idx]
		p.elapsed += safeDt
		if p.elapsed >= p.duration then
			table.remove(pulses, idx)
		else
			local u = p.elapsed / p.duration
			local env: number
			if u < p.attackRatio then
				local a = u / p.attackRatio
				env = 1 - (1 - a) ^ 3
			else
				local d = (u - p.attackRatio) / (1 - p.attackRatio)
				env = (1 - d) ^ 2
			end
			pulseSum += p.fovPeak * env
			idx += 1
		end
	end

	-- Trauma^2 Perlin noise shake
	local shakeCF = CFrame.identity
	if trauma > 1e-4 then
		local sq = trauma * trauma
		local maxPos = 0.65 * sq
		local maxAng = math.rad(3.2 * sq)
		local freq = 24
		local ox = math.noise(1.17, noiseClock * freq, 0) * maxPos
		local oy = math.noise(7.43, noiseClock * freq, 0) * maxPos
		local rx = math.noise(13.91, noiseClock * freq, 0) * maxAng
		local ry = math.noise(21.37, noiseClock * freq, 0) * maxAng
		local rz = math.noise(31.63, noiseClock * freq, 0) * maxAng * 1.4
		shakeCF = CFrame.new(ox, oy, 0) * CFrame.Angles(rx, ry, rz)
		trauma = math.max(0, trauma - 2.2 * safeDt)
	end

	local rollRad = reducedMotion() and 0 or math.rad(currentBankRollDeg)
	local totalOffsetCF = CFrame.Angles(0, 0, rollRad) * shakeCF
	local totalFOVDelta = currentDynamicFOV + pulseSum

	-- Apply finite camera-space offset and FOV delta cleanly
	if totalOffsetCF ~= CFrame.identity then
		cam.CFrame = cam.CFrame * totalOffsetCF
		appliedOffsetCF = totalOffsetCF
	end
	if math.abs(totalFOVDelta) > 1e-3 then
		local desired = math.clamp(targetBaseFOV + totalFOVDelta, 45, 112)
		appliedFOVDelta = desired - cam.FieldOfView
		cam.FieldOfView = desired
	end

	-- Post-processing impact flash & subtle supersonic blur
	if flashTimer > 0 and colorCorrection then
		flashTimer = math.max(0, flashTimer - safeDt)
		local u = flashTimer / math.max(0.01, flashDuration)
		colorCorrection.Enabled = u > 0
		colorCorrection.Brightness = flashStrength * u
		colorCorrection.Contrast = flashStrength * 0.85 * u
		colorCorrection.Saturation = -0.35 * u
	elseif colorCorrection and colorCorrection.Enabled then
		colorCorrection.Enabled = false
		colorCorrection.Brightness = 0
		colorCorrection.Contrast = 0
		colorCorrection.Saturation = 0
	end

	if blurEffect then
		local desiredBlur = reducedMotion() and 0 or blurStrength
		if desiredBlur > 0.15 then
			blurEffect.Enabled = true
			blurEffect.Size += (desiredBlur - blurEffect.Size) * math.min(1, safeDt * 12)
		elseif blurEffect.Enabled then
			blurEffect.Size *= math.max(0, 1 - safeDt * 14)
			if blurEffect.Size < 0.1 then
				blurEffect.Size = 0
				blurEffect.Enabled = false
			end
		end
	end
end

function FlightCameraFX.Start()
	if started then
		return
	end
	started = true
	ensurePostFX()
	local camPri = Enum.RenderPriority.Camera.Value
	RunService:BindToRenderStep("FlightCameraFX_Undo", camPri - 1, onPreCamera)
	RunService:BindToRenderStep("FlightCameraFX_Apply", camPri + 1, onPostCamera)
end

function FlightCameraFX.Stop()
	if not started then
		return
	end
	started = false
	RunService:UnbindFromRenderStep("FlightCameraFX_Undo")
	RunService:UnbindFromRenderStep("FlightCameraFX_Apply")
	onPreCamera()
	FlightCameraFX.Reset()
	if colorCorrection then
		colorCorrection.Enabled = false
	end
	if blurEffect then
		blurEffect.Enabled = false
	end
end

return FlightCameraFX
