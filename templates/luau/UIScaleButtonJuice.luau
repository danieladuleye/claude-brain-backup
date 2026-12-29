--!strict
-- UIScaleButtonJuice.luau
-- Crisp vector hover/press juice using UIScale (avoids CanvasGroup mobile blur)
-- and honors GuiService.ReducedMotionEnabled.

local GuiService = game:GetService("GuiService")
local TweenService = game:GetService("TweenService")

local UIScaleButtonJuice = {}

function UIScaleButtonJuice.attach(button: GuiButton, hoverScale: number?, pressScale: number?)
	local uiScale = button:FindFirstChildOfClass("UIScale")
	if not uiScale then
		uiScale = Instance.new("UIScale")
		uiScale.Scale = 1
		uiScale.Parent = button
	end

	local hScale = hoverScale or 1.06
	local pScale = pressScale or 0.94
	local activeTween: Tween? = nil

	local function tweenTo(target: number, dur: number, style: Enum.EasingStyle)
		if activeTween then
			activeTween:Cancel()
		end
		if GuiService.ReducedMotionEnabled then
			(uiScale :: UIScale).Scale = 1
			return
		end
		local t = TweenService:Create(
			uiScale :: UIScale,
			TweenInfo.new(dur, style, Enum.EasingDirection.Out),
			{ Scale = target }
		)
		activeTween = t
		t:Play()
	end

	local conns = {
		button.MouseEnter:Connect(function()
			tweenTo(hScale, 0.12, Enum.EasingStyle.Quad)
		end),
		button.MouseLeave:Connect(function()
			tweenTo(1, 0.14, Enum.EasingStyle.Quad)
		end),
		button.MouseButton1Down:Connect(function()
			tweenTo(pScale, 0.08, Enum.EasingStyle.Quad)
		end),
		button.MouseButton1Up:Connect(function()
			tweenTo(hScale, 0.16, Enum.EasingStyle.Back)
		end),
	}

	return function()
		if activeTween then
			activeTween:Cancel()
		end
		for _, c in ipairs(conns) do
			c:Disconnect()
		end
	end
end

return UIScaleButtonJuice
