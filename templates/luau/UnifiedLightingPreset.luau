--!strict
-- UnifiedLightingPreset.luau
-- Applies clean Roblox Unified Lighting presets (`Soft` vs `Realistic`) with Atmosphere + ACES ColorGrading.
-- Avoids legacy Technology hacks and over-bright Bloom washout.

local Lighting = game:GetService("Lighting")

local UnifiedLightingPreset = {}

export type PresetName = "StylizedSoft" | "GroundedRealistic" | "MoodyNight"

local function ensureChild<T>(parent: Instance, className: string, name: string): T
	local existing = parent:FindFirstChild(name)
	if existing and existing:IsA(className) then
		return existing :: any
	end
	local inst = Instance.new(className)
	inst.Name = name
	inst.Parent = parent
	return inst :: any
end

function UnifiedLightingPreset.apply(preset: PresetName)
	local atmosphere: Atmosphere = ensureChild(Lighting, "Atmosphere", "MainAtmosphere")
	local colorGrading: ColorGradingEffect = ensureChild(Lighting, "ColorGradingEffect", "MainColorGrading")
	local bloom: BloomEffect = ensureChild(Lighting, "BloomEffect", "MainBloom")
	local sunRays: SunRaysEffect = ensureChild(Lighting, "SunRaysEffect", "MainSunRays")

	colorGrading.TonemapperPreset = Enum.TonemapperPreset.Retro -- swap to Default for pure ACES if preferred
	colorGrading.Enabled = true

	if preset == "StylizedSoft" then
		Lighting.LightingStyle = Enum.LightingStyle.Soft
		Lighting.ClockTime = 14.5
		Lighting.Brightness = 2.1
		Lighting.GlobalShadows = true
		Lighting.Ambient = Color3.fromRGB(70, 78, 92)
		Lighting.OutdoorAmbient = Color3.fromRGB(115, 125, 145)
		Lighting.EnvironmentDiffuseScale = 0.65
		Lighting.EnvironmentSpecularScale = 0.45

		atmosphere.Density = 0.24
		atmosphere.Offset = 0.1
		atmosphere.Color = Color3.fromRGB(200, 220, 245)
		atmosphere.Decay = Color3.fromRGB(120, 140, 175)
		atmosphere.Glare = 0.15
		atmosphere.Haze = 1.2

		colorGrading.TonemapperPreset = Enum.TonemapperPreset.Default
		bloom.Intensity = 0.25
		bloom.Size = 18
		bloom.Threshold = 1.4
		sunRays.Intensity = 0.06
		sunRays.Spread = 0.55
	elseif preset == "GroundedRealistic" then
		Lighting.LightingStyle = Enum.LightingStyle.Realistic
		Lighting.ClockTime = 16.2
		Lighting.Brightness = 2.6
		Lighting.GlobalShadows = true
		Lighting.Ambient = Color3.fromRGB(40, 44, 52)
		Lighting.OutdoorAmbient = Color3.fromRGB(90, 96, 110)
		Lighting.EnvironmentDiffuseScale = 1
		Lighting.EnvironmentSpecularScale = 1

		atmosphere.Density = 0.30
		atmosphere.Offset = 0.18
		atmosphere.Color = Color3.fromRGB(215, 222, 232)
		atmosphere.Decay = Color3.fromRGB(110, 100, 92)
		atmosphere.Glare = 0.25
		atmosphere.Haze = 1.8

		colorGrading.TonemapperPreset = Enum.TonemapperPreset.Default
		bloom.Intensity = 0.18
		bloom.Size = 16
		bloom.Threshold = 1.6
		sunRays.Intensity = 0.08
		sunRays.Spread = 0.65
	elseif preset == "MoodyNight" then
		Lighting.LightingStyle = Enum.LightingStyle.Realistic
		Lighting.ClockTime = 22.5
		Lighting.Brightness = 1.2
		Lighting.GlobalShadows = true
		Lighting.Ambient = Color3.fromRGB(22, 28, 42)
		Lighting.OutdoorAmbient = Color3.fromRGB(38, 48, 70)
		Lighting.EnvironmentDiffuseScale = 0.7
		Lighting.EnvironmentSpecularScale = 0.8

		atmosphere.Density = 0.36
		atmosphere.Offset = 0.05
		atmosphere.Color = Color3.fromRGB(45, 62, 95)
		atmosphere.Decay = Color3.fromRGB(20, 26, 44)
		atmosphere.Glare = 0.1
		atmosphere.Haze = 2.2

		colorGrading.TonemapperPreset = Enum.TonemapperPreset.Default
		bloom.Intensity = 0.32
		bloom.Size = 20
		bloom.Threshold = 1.35
		sunRays.Intensity = 0.02
		sunRays.Spread = 0.4
	end
end

return UnifiedLightingPreset
