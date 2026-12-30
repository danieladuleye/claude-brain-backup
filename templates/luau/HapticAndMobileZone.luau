--!strict
-- HapticAndMobileZone.luau
-- Safe HapticService rumble helper + PreferredInput detector for mobile/gamepad/desktop adaptation.

local HapticService = game:GetService("HapticService")
local UserInputService = game:GetService("UserInputService")

local HapticAndMobileZone = {}

function HapticAndMobileZone.pulse(intensity: number?, durationSec: number?)
	local power = math.clamp(intensity or 0.4, 0, 1)
	local dur = math.clamp(durationSec or 0.08, 0.02, 0.4)

	local ok, supported = pcall(function()
		return HapticService:IsVibrationSupported(Enum.UserInputType.Gamepad1)
	end)
	if not ok or not supported then
		return
	end

	pcall(function()
		HapticService:SetMotor(Enum.UserInputType.Gamepad1, Enum.VibrationMotor.Small, power)
	end)
	task.delay(dur, function()
		pcall(function()
			HapticService:SetMotor(Enum.UserInputType.Gamepad1, Enum.VibrationMotor.Small, 0)
		end)
	end)
end

function HapticAndMobileZone.isTouchPrimary(): boolean
	return UserInputService.PreferredInput == Enum.PreferredInput.Touch
end

function HapticAndMobileZone.isGamepadPrimary(): boolean
	local pref = UserInputService.PreferredInput
	return pref == Enum.PreferredInput.Gamepad or pref == Enum.PreferredInput.MicroGamepad
end

return HapticAndMobileZone
