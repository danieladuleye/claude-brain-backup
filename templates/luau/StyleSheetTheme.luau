--!strict
-- StyleSheetTheme.luau
-- Programmatic StyleSheet + StyleRule + StyleQuery setup for responsive Roblox UI.
-- Attach the returned StyleSheet to any ScreenGui via a StyleLink instance.

local ReplicatedStorage = game:GetService("ReplicatedStorage")

local StyleSheetTheme = {}

function StyleSheetTheme.getOrCreate(name: string?): StyleSheet
	local sheetName = name or "MainStyleSheet"
	local existing = ReplicatedStorage:FindFirstChild(sheetName)
	if existing and existing:IsA("StyleSheet") then
		return existing
	end

	local sheet = Instance.new("StyleSheet")
	sheet.Name = sheetName

	local btnRule = Instance.new("StyleRule")
	btnRule.Name = "PrimaryButton"
	btnRule.Selector = "TextButton"
	btnRule:SetProperties({
		BackgroundColor3 = Color3.fromHex("335FFF"),
		TextColor3 = Color3.fromHex("F4F6FB"),
		BorderSizePixel = 0,
		TextSize = 16,
	})
	btnRule.Parent = sheet

	-- Responsive override when player uses Gamepad
	local gamepadRule = Instance.new("StyleRule")
	gamepadRule.Name = "GamepadButton"
	gamepadRule.Selector = "@PreferredInputGamepad >> TextButton"
	gamepadRule:SetProperties({
		TextSize = 18,
	})
	gamepadRule.Parent = sheet

	sheet.Parent = ReplicatedStorage
	return sheet
end

function StyleSheetTheme.linkGui(screenGui: ScreenGui, sheet: StyleSheet)
	local existing = screenGui:FindFirstChildOfClass("StyleLink")
	if existing then
		existing.StyleSheet = sheet
		return
	end
	local link = Instance.new("StyleLink")
	link.StyleSheet = sheet
	link.Parent = screenGui
end

return StyleSheetTheme
