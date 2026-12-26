--!strict
-- Playable V3 R15 Boxing Combat Controller (StarterCharacterScripts).
-- Features:
--   - Blender-sculpted 10oz Boxing Gloves + Hand-Drawn 2D Boxing Clothing (auto Female Sports Bra / Male Muscular Torso + Trunks, toggleable via M)
--   - Full 8-clip Boxing Locomotion (4-way Walk, Run, Jump, Fall, Land) with ZERO default Roblox animation fallback
--   - Movement-compatible matched-pair strikes (full-body stationary <-> upper-body moving with 65% torque compensation & zero-pop mid-swing swap)
--   - LinearVelocity (PerAxis, Y=0) punch lunges & sideways slip dashes with raycast anti-wall guard
--   - Exact universal Floor-Flush KO anchor (KnockdownKO -> KnockdownDowned supine loop, zero floating on any avatar)
--   - Full 7-clip Receiving-Side testing (press V to cycle Recv_* on self, OR toggle Spar Test so SparringPartner punches YOU!)

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local localPlayer = Players.LocalPlayer
local character = script.Parent :: Model
local humanoid = character:WaitForChild("Humanoid") :: Humanoid
local hrp = character:WaitForChild("HumanoidRootPart") :: BasePart

if humanoid.RigType ~= Enum.HumanoidRigType.R15 then
	warn("[BoxingController] Character is not R15; boxing suite requires R15.")
	return
end

local animator = humanoid:FindFirstChildOfClass("Animator")
if not animator then
	animator = Instance.new("Animator")
	animator.Parent = humanoid
end

local suiteFolder = ReplicatedStorage:WaitForChild("BoxingSuite")
local animsFolder = ReplicatedStorage:WaitForChild("BoxingAnims")
local BoxingLoader = require(suiteFolder:WaitForChild("BoxingLoader"))
local BoxingGloves = require(suiteFolder:WaitForChild("BoxingGloves"))
local BoxingClothing = require(suiteFolder:WaitForChild("BoxingClothing"))

local function getOrCreateEvent(name: string): BindableEvent
	local existing = localPlayer:FindFirstChild(name)
	if existing and existing:IsA("BindableEvent") then return existing end
	local ev = Instance.new("BindableEvent")
	ev.Name = name
	ev.Parent = localPlayer
	return ev
end

local sparringHitEvent = getOrCreateEvent("BoxingSparringHit")
local playerHitEvent = getOrCreateEvent("BoxingPlayerHit")
local sparModeEvent = getOrCreateEvent("BoxingSparModeToggle")

-- Equip Blender-sculpted Red 10oz Gloves & 2D Hand-Drawn Boxing Attire (auto Male/Female detection!)
BoxingGloves.Attach(character, "Red")
local currentAttire: BoxingClothing.AttireMode = BoxingClothing.Apply(character, "Red", nil, localPlayer)

-- Load all 37 V3 clips in parallel
local tracks = BoxingLoader.LoadAll(animator :: Animator, animsFolder, 3.0)

local boxingNativeSet: { [AnimationTrack]: boolean } = {}
for _, tr in tracks do
	if tr.NativeTrack then boxingNativeSet[tr.NativeTrack] = true end
end

local connections: { RBXScriptConnection } = {}
local function trackConn(c: RBXScriptConnection)
	table.insert(connections, c)
end

-- Physics LinearVelocity actuator for snappy step-in lunges & sideways slips (Y=0 preserves gravity!)
local rootAtt = hrp:FindFirstChild("RootAttachment") :: Attachment?
if not rootAtt then
	rootAtt = Instance.new("Attachment")
	rootAtt.Name = "BoxingMoveAtt"
	rootAtt.Parent = hrp
end
local moveVel = Instance.new("LinearVelocity")
moveVel.Name = "BoxingDashVelocity"
moveVel.Attachment0 = rootAtt
moveVel.RelativeTo = Enum.ActuatorRelativeTo.World
moveVel.VelocityConstraintMode = Enum.VelocityConstraintMode.Vector
moveVel.ForceLimitMode = Enum.ForceLimitMode.PerAxis
moveVel.MaxAxesForce = Vector3.new(42000, 0, 42000)
moveVel.VectorVelocity = Vector3.zero
moveVel.Enabled = false
moveVel.Parent = hrp

-- Universal Root.C0 Floor-Flush KO Compensation (eliminates floating KO on ANY avatar scale/bundle!)
local lowerTorso = character:FindFirstChild("LowerTorso") :: BasePart?
local upperTorso = character:FindFirstChild("UpperTorso") :: BasePart?
local rootMotor = if lowerTorso then lowerTorso:FindFirstChild("Root") :: Motor6D? else nil
local origRootC0 = if rootMotor then rootMotor.C0 else CFrame.identity
local AUTHORED_SUPINE_TY = -1.6924231 * (2.0 / 2.1924231)

local function computeSupineCompY(): number
	if not (rootMotor and upperTorso) then return 0 end
	local isNative = tracks.KnockdownKO ~= nil and tracks.KnockdownKO.Mode == "Native"
	local targetEffectiveTy = -(humanoid.HipHeight + hrp.Size.Y * 0.5 + origRootC0.Position.Y - upperTorso.Size.Z * 0.5)
	local animScale = if isNative then (humanoid.HipHeight / 2.0) else 1.0
	return targetEffectiveTy - (AUTHORED_SUPINE_TY * animScale)
end

-- Combat & Locomotion state
local COMBO_CHAIN = { "Jab", "Cross", "LeadHook", "RearUppercut" }
local UPPER_PAIR_SET: { [string]: boolean } = {
	Jab = true, Cross = true, LeadHook = true, RearUppercut = true, LiverHook = true, OverhandRight = true,
}
local HEAVY_MOVES: { [string]: boolean } = {
	Cross = true, LeadHook = true, RearUppercut = true, LiverHook = true,
	OverhandRight = true, FinisherCross = true, FinisherHook = true, Uppercut = true, Liver = true,
}
local RECV_CYCLE = {
	"Recv_JabHead", "Recv_CrossHeavy", "Recv_HookLeft", "Recv_Uppercut",
	"Recv_LiverShot", "Recv_GuardBlock", "Recv_GuardBreak",
}
local recvCycleIdx = 0

local activeActionTrack: BoxingLoader.BoxingTrack? = nil
local activeActionBaseName: string? = nil
local activeActionIsUpper = false
local activeSwingId = 0
local lastHitSwingId = -1
local activeActionStartTime = 0
local activeActionEndTime = 0
local cancelOpen = true
local comboIndex = 0
local lastComboAt = 0
local bufferedMove: string? = nil
local bufferedAt = 0
local guardHeld = false
local iFrameActive = false
local downedActive = false
local koFallStart = 0
local sparModeOn = false

-- Active dash state
local dashDir = Vector3.zero
local dashSpeed = 0
local dashEndTime = 0
local dashTotalDur = 0.14

-- Smooth locomotion track state
local LOCO_NAMES = { "BoxingWalkFwd", "BoxingWalkBack", "BoxingWalkLeft", "BoxingWalkRight", "BoxingRun" }
local locoWeights: { [string]: number } = {}
for _, n in LOCO_NAMES do locoWeights[n] = 0 end
local idlePlaying = false
local fallPlaying = false
local wasAirborne = false
local isWalkingState = false

-- Subtle damped camera punch trauma
local cameraTrauma = 0
local cameraKickDir = Vector3.zero
local shakePhase = 0

-- Minimalist dark-charcoal bottom bar (ZERO neon slop, DeviceSafeInsets compliant)
local hudGui: ScreenGui? = nil
local statusLabel: TextLabel? = nil
local attireBtn: TextButton? = nil
local sparBtn: TextButton? = nil
local pillButtons: { [string]: TextButton } = {}
local hudVisible = true

local KEYBIND_ITEMS = {
	{ key = "LMB", label = "Combo", move = "COMBO_NEXT" },
	{ key = "RMB", label = "Liver", move = "LiverHook" },
	{ key = "X", label = "Overhand", move = "OverhandRight" },
	{ key = "F", label = "Guard", move = "HOLD_GUARD" },
	{ key = "Q/E", label = "Slip", move = "SlipLeft" },
	{ key = "C", label = "Weave", move = "BobAndWeave" },
	{ key = "R", label = "1-2-3", move = "Combo_1232" },
	{ key = "T", label = "Flurry", move = "Combo_PeekABoo" },
	{ key = "G", label = "Taunt", move = "GloveTapTaunt" },
	{ key = "V", label = "Recv", move = "CYCLE_RECV" },
	{ key = "K", label = "KO", move = "KnockdownKO" },
	{ key = "M", label = "Outfit", move = "TOGGLE_ATTIRE" },
	{ key = "P", label = "Spar", move = "TOGGLE_SPAR" },
}

local COL_BG = Color3.fromRGB(20, 21, 25)
local COL_PILL = Color3.fromRGB(32, 34, 40)
local COL_ACTIVE = Color3.fromRGB(142, 28, 32)
local COL_STROKE = Color3.fromRGB(64, 67, 76)
local COL_TEXT = Color3.fromRGB(236, 233, 226)
local COL_MUTED = Color3.fromRGB(168, 165, 158)

local function highlightActivePill(moveName: string?)
	for id, btn in pillButtons do
		local isHit = (moveName ~= nil and (id == moveName or (id == "COMBO_NEXT" and table.find(COMBO_CHAIN, moveName) ~= nil)))
		if id == "TOGGLE_SPAR" then
			btn.BackgroundColor3 = if sparModeOn then COL_ACTIVE else COL_PILL
		elseif id ~= "TOGGLE_ATTIRE" then
			btn.BackgroundColor3 = if isHit then COL_ACTIVE else COL_PILL
		end
	end
	if statusLabel then
		if downedActive then
			statusLabel.Text = "KNOCKED DOWN (PRESS ANY KEY TO RISE)"
		elseif guardHeld and not activeActionBaseName then
			statusLabel.Text = "HIGH GUARD"
		elseif moveName then
			statusLabel.Text = string.upper(string.gsub(moveName, "_", " "))
		else
			statusLabel.Text = "ORTHODOX STANCE  |  " .. string.upper(currentAttire)
		end
	end
end

local triggerMove: (string) -> ()

local function toggleAttire()
	currentAttire = if currentAttire == "Male" then "Female" else "Male"
	localPlayer:SetAttribute("BoxerAttireOverride", currentAttire)
	BoxingClothing.Apply(character, "Red", currentAttire, localPlayer)
	if attireBtn then
		attireBtn.Text = " M  " .. currentAttire .. " "
	end
	highlightActivePill(activeActionBaseName)
end

local function toggleSparMode()
	sparModeOn = not sparModeOn
	sparModeEvent:Fire(sparModeOn)
	if sparBtn then
		sparBtn.Text = if sparModeOn then " P  Spar:ON " else " P  Spar "
		sparBtn.BackgroundColor3 = if sparModeOn then COL_ACTIVE else COL_PILL
	end
end

local function buildMinimalHud()
	local pg = localPlayer:FindFirstChildOfClass("PlayerGui")
	if not pg then return end
	local old = pg:FindFirstChild("BoxingControlsHUD")
	if old then old:Destroy() end

	local sg = Instance.new("ScreenGui")
	sg.Name = "BoxingControlsHUD"
	sg.ResetOnSpawn = true
	sg.IgnoreGuiInset = false
	sg.ScreenInsets = Enum.ScreenInsets.DeviceSafeInsets
	sg.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
	sg.Parent = pg
	hudGui = sg

	local dock = Instance.new("Frame")
	dock.Name = "Dock"
	dock.AnchorPoint = Vector2.new(0.5, 1)
	dock.Position = UDim2.new(0.5, 0, 1, -12)
	dock.Size = UDim2.fromOffset(880, 54)
	dock.AutomaticSize = Enum.AutomaticSize.X
	dock.BackgroundColor3 = COL_BG
	dock.BackgroundTransparency = 0.14
	dock.BorderSizePixel = 0
	dock.Parent = sg

	local corner = Instance.new("UICorner"); corner.CornerRadius = UDim.new(0, 8); corner.Parent = dock
	local stroke = Instance.new("UIStroke"); stroke.Color = COL_STROKE; stroke.Thickness = 1; stroke.Transparency = 0.4; stroke.Parent = dock
	local pad = Instance.new("UIPadding")
	pad.PaddingLeft = UDim.new(0, 10); pad.PaddingRight = UDim.new(0, 10)
	pad.PaddingTop = UDim.new(0, 6); pad.PaddingBottom = UDim.new(0, 6); pad.Parent = dock

	local rootLayout = Instance.new("UIListLayout")
	rootLayout.FillDirection = Enum.FillDirection.Vertical
	rootLayout.HorizontalAlignment = Enum.HorizontalAlignment.Center
	rootLayout.Padding = UDim.new(0, 4)
	rootLayout.Parent = dock

	local header = Instance.new("Frame")
	header.BackgroundTransparency = 1
	header.Size = UDim2.new(1, 0, 0, 14)
	header.Parent = dock

	local st = Instance.new("TextLabel")
	st.BackgroundTransparency = 1; st.Size = UDim2.new(0.65, 0, 1, 0)
	st.Font = Enum.Font.GothamBold; st.TextSize = 11; st.TextColor3 = COL_TEXT
	st.TextXAlignment = Enum.TextXAlignment.Left
	st.Text = "ORTHODOX STANCE  |  " .. string.upper(currentAttire)
	st.Parent = header
	statusLabel = st

	local hint = Instance.new("TextLabel")
	hint.BackgroundTransparency = 1; hint.Position = UDim2.new(0.65, 0, 0, 0); hint.Size = UDim2.new(0.35, 0, 1, 0)
	hint.Font = Enum.Font.GothamMedium; hint.TextSize = 10; hint.TextColor3 = COL_MUTED
	hint.TextXAlignment = Enum.TextXAlignment.Right
	hint.Text = "H: Hide Bar"
	hint.Parent = header

	local row = Instance.new("Frame")
	row.BackgroundTransparency = 1; row.Size = UDim2.new(0, 0, 0, 24); row.AutomaticSize = Enum.AutomaticSize.X; row.Parent = dock
	local rowLayout = Instance.new("UIListLayout")
	rowLayout.FillDirection = Enum.FillDirection.Horizontal; rowLayout.VerticalAlignment = Enum.VerticalAlignment.Center
	rowLayout.Padding = UDim.new(0, 4); rowLayout.Parent = row

	for _, item in KEYBIND_ITEMS do
		local btn = Instance.new("TextButton")
		btn.Name = item.move; btn.AutoButtonColor = false
		btn.Size = UDim2.fromOffset(0, 23); btn.AutomaticSize = Enum.AutomaticSize.X
		btn.BackgroundColor3 = COL_PILL; btn.BackgroundTransparency = 0.08
		btn.TextColor3 = COL_TEXT; btn.Font = Enum.Font.GothamMedium; btn.TextSize = 11
		local label = if item.move == "TOGGLE_ATTIRE" then currentAttire else item.label
		btn.Text = string.format(" %s  %s ", item.key, label)
		btn.Parent = row
		local c = Instance.new("UICorner"); c.CornerRadius = UDim.new(0, 5); c.Parent = btn
		local s = Instance.new("UIStroke"); s.Color = COL_STROKE; s.Thickness = 1; s.Transparency = 0.55; s.Parent = btn
		pillButtons[item.move] = btn
		if item.move == "TOGGLE_ATTIRE" then attireBtn = btn end
		if item.move == "TOGGLE_SPAR" then sparBtn = btn end

		trackConn(btn.MouseButton1Click:Connect(function()
			if item.move == "HOLD_GUARD" then
				guardHeld = not guardHeld
				if tracks.HighGuard then
					if guardHeld then tracks.HighGuard:Play(0.08, 1, 1) else tracks.HighGuard:Stop(0.10) end
				end
				highlightActivePill(if guardHeld then "HOLD_GUARD" else activeActionBaseName)
			elseif item.move == "TOGGLE_ATTIRE" then
				toggleAttire()
			elseif item.move == "TOGGLE_SPAR" then
				toggleSparMode()
			else
				triggerMove(item.move)
			end
		end))
	end
end

-- Launch decaying horizontal lunge or slip velocity with raycast wall guard
local function launchDash(dir: Vector3, speed: number, duration: number)
	if dir.Magnitude < 0.05 then return end
	local u = Vector3.new(dir.X, 0, dir.Z)
	if u.Magnitude < 0.05 then return end
	u = u.Unit
	local rParams = RaycastParams.new()
	rParams.FilterType = Enum.RaycastFilterType.Exclude
	rParams.FilterDescendantsInstances = { character }
	local hit = workspace:Raycast(hrp.Position, u * 3.2, rParams)
	if hit and hit.Distance < 1.6 then return end
	dashDir = u
	dashSpeed = speed
	dashTotalDur = duration
	dashEndTime = os.clock() + duration
	moveVel.VectorVelocity = u * speed
	moveVel.Enabled = true
end

local function checkSparringHit(hitTag: string)
	if lastHitSwingId == activeSwingId and activeActionBaseName ~= "Combo_1232" and activeActionBaseName ~= "Combo_PeekABoo" then
		return
	end
	lastHitSwingId = activeSwingId

	local arena = workspace:FindFirstChild("BoxingArena")
	if not arena then return end
	local sparring = arena:FindFirstChild("SparringPartner_Local") or arena:FindFirstChild("SparringPartner")
	if not sparring or not sparring:IsA("Model") then return end
	local spRoot = sparring:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not spRoot then return end

	local delta = spRoot.Position - hrp.Position
	local flat = Vector3.new(delta.X, 0, delta.Z)
	if flat.Magnitude > 8.6 then return end
	local facing = if flat.Magnitude > 0.05 then hrp.CFrame.LookVector:Dot(flat.Unit) else 1
	if facing < 0.20 then return end

	local isHeavy = HEAVY_MOVES[hitTag] == true
	if activeActionTrack and activeActionTrack:IsPlaying() then
		activeActionTrack:ApplyCatchUpHitstop(if isHeavy then 0.068 else 0.036, 0.12)
	end
	cameraTrauma = math.min(1, cameraTrauma + (if isHeavy then 0.36 else 0.18))
	cameraKickDir = -hrp.CFrame.LookVector * (if isHeavy then 0.22 else 0.10) + Vector3.new(0, 0.04, 0)
	sparringHitEvent:Fire(hitTag, isHeavy)
end

-- Wire KeyframeMarkers across all tracks once
for clipName, tr in tracks do
	trackConn(tr:GetMarkerReachedSignal("LungeStart"):Connect(function(val: string)
		if activeActionTrack ~= tr or activeActionIsUpper then return end
		local fwd = Vector3.new(hrp.CFrame.LookVector.X, 0, hrp.CFrame.LookVector.Z)
		if val == "Jab" then launchDash(fwd, 13, 0.12)
		elseif val == "Overhand" or val == "FinisherCross" or val == "FinisherHook" then launchDash(fwd, 21, 0.16)
		else launchDash(fwd, 16, 0.14) end
	end))

	trackConn(tr:GetMarkerReachedSignal("SlipStart"):Connect(function(val: string)
		if activeActionTrack ~= tr then return end
		local rv = Vector3.new(hrp.CFrame.RightVector.X, 0, hrp.CFrame.RightVector.Z)
		local fv = Vector3.new(hrp.CFrame.LookVector.X, 0, hrp.CFrame.LookVector.Z)
		if val == "Left" then launchDash(-rv, 21, 0.15)
		elseif val == "Right" then launchDash(rv, 21, 0.15)
		elseif val == "Weave" then launchDash(fv * 0.7 + rv * 0.5, 16, 0.16) end
	end))

	trackConn(tr:GetMarkerReachedSignal("IFrameStart"):Connect(function()
		if activeActionTrack == tr then iFrameActive = true end
	end))
	trackConn(tr:GetMarkerReachedSignal("IFrameEnd"):Connect(function()
		if activeActionTrack == tr then iFrameActive = false end
	end))

	trackConn(tr:GetMarkerReachedSignal("HitStart"):Connect(function(val: string)
		if activeActionTrack == tr then
			checkSparringHit(if val ~= "" then val else clipName)
		end
	end))

	trackConn(tr:GetMarkerReachedSignal("CancelOpen"):Connect(function()
		if activeActionTrack == tr then
			cancelOpen = true
			if bufferedMove and (os.clock() - bufferedAt) <= 0.24 then
				local nextMove = bufferedMove
				bufferedMove = nil
				triggerMove(nextMove)
			end
		end
	end))
end

local function clearDownedState()
	if downedActive then
		downedActive = false
		if tracks.KnockdownDowned and tracks.KnockdownDowned:IsPlaying() then
			tracks.KnockdownDowned:Stop(0.24)
		end
		if tracks.KnockdownKO and tracks.KnockdownKO:IsPlaying() then
			tracks.KnockdownKO:Stop(0.22)
		end
		if rootMotor then rootMotor.C0 = origRootC0 end
	end
end

local function playActionClip(baseName: string, fadeIn: number)
	if baseName ~= "KnockdownKO" then
		clearDownedState()
	end

	local useUpper = UPPER_PAIR_SET[baseName] == true and isWalkingState and tracks[baseName .. "_Upper"] ~= nil
	local resolvedKey = if useUpper then (baseName .. "_Upper") else baseName
	local tr = tracks[resolvedKey]
	if not tr then return end

	if guardHeld and baseName ~= "Recv_GuardBlock" and tracks.HighGuard and tracks.HighGuard:IsPlaying() then
		tracks.HighGuard:Stop(0.06)
	end
	if activeActionTrack and activeActionTrack ~= tr and activeActionTrack:IsPlaying() then
		activeActionTrack:Stop(fadeIn)
	elseif activeActionTrack == tr and tr:IsPlaying() then
		tr:Stop(0.03)
	end

	activeSwingId += 1
	activeActionTrack = tr
	activeActionBaseName = baseName
	activeActionIsUpper = useUpper
	cancelOpen = (baseName == "BoxingLand")
	iFrameActive = false
	activeActionStartTime = os.clock()
	activeActionEndTime = activeActionStartTime + math.max(tr.Length, 0.24)
	if baseName == "KnockdownKO" then
		koFallStart = activeActionStartTime
	end
	tr:Play(fadeIn, 1, 1)
	highlightActivePill(baseName)
end

triggerMove = function(request: string)
	if humanoid.Health <= 0 then return end

	if request == "CYCLE_RECV" then
		recvCycleIdx = (recvCycleIdx % #RECV_CYCLE) + 1
		playActionClip(RECV_CYCLE[recvCycleIdx], 0.05)
		return
	end

	if downedActive and request ~= "KnockdownKO" then
		clearDownedState()
		highlightActivePill(nil)
		return
	end

	local isInterrupt = (string.sub(request, 1, 5) == "Recv_" or request == "KnockdownKO")
	if activeActionTrack and activeActionTrack:IsPlaying() and not cancelOpen and not isInterrupt then
		bufferedMove = request
		bufferedAt = os.clock()
		return
	end

	local resolved = request
	if request == "COMBO_NEXT" then
		local now = os.clock()
		if (now - lastComboAt) > 0.85 or comboIndex >= #COMBO_CHAIN then
			comboIndex = 1
		else
			comboIndex += 1
		end
		lastComboAt = now
		resolved = COMBO_CHAIN[comboIndex]
	else
		comboIndex = 0
	end

	local fade = if activeActionTrack and activeActionTrack:IsPlaying() then 0.055 else 0.07
	playActionClip(resolved, fade)
end

-- Interactive Receive-Side Event: SparringPartner punched the player!
trackConn(playerHitEvent.Event:Connect(function(hitTag: string)
	if humanoid.Health <= 0 or downedActive then return end
	if iFrameActive then
		-- Clean slip/weave dodge!
		if statusLabel then statusLabel.Text = "CLEAN SLIP!" end
		return
	end
	if guardHeld and hitTag ~= "FinisherCross" and hitTag ~= "OverhandRight" then
		playActionClip("Recv_GuardBlock", 0.04)
		cameraTrauma = math.min(1, cameraTrauma + 0.16)
		return
	end
	local recvMap: { [string]: string } = {
		Jab = "Recv_JabHead",
		Cross = "Recv_CrossHeavy",
		LeadHook = "Recv_HookLeft",
		Uppercut = "Recv_Uppercut",
		Liver = "Recv_LiverShot",
		FinisherCross = if guardHeld then "Recv_GuardBreak" else "KnockdownKO",
	}
	local targetRecv = recvMap[hitTag] or "Recv_CrossHeavy"
	playActionClip(targetRecv, 0.04)
	cameraTrauma = math.min(1, cameraTrauma + (if targetRecv == "Recv_JabHead" then 0.22 else 0.45))
	cameraKickDir = -hrp.CFrame.LookVector * 0.24
end))

if tracks.BoxingIdle then
	tracks.BoxingIdle:Play(0.14, 1, 1)
	idlePlaying = true
end

buildMinimalHud()

trackConn(UserInputService.InputBegan:Connect(function(input: InputObject, gameProcessed: boolean)
	if gameProcessed then return end
	if input.UserInputType == Enum.UserInputType.MouseButton1 then
		triggerMove("COMBO_NEXT")
	elseif input.UserInputType == Enum.UserInputType.MouseButton2 then
		triggerMove("LiverHook")
	elseif input.KeyCode == Enum.KeyCode.X then
		triggerMove("OverhandRight")
	elseif input.KeyCode == Enum.KeyCode.F or input.KeyCode == Enum.KeyCode.LeftShift then
		guardHeld = true
		if not (activeActionTrack and activeActionTrack:IsPlaying()) and not downedActive and tracks.HighGuard then
			tracks.HighGuard:Play(0.08, 1, 1)
			highlightActivePill("HOLD_GUARD")
		end
	elseif input.KeyCode == Enum.KeyCode.Q then
		triggerMove("SlipLeft")
	elseif input.KeyCode == Enum.KeyCode.E then
		triggerMove("SlipRight")
	elseif input.KeyCode == Enum.KeyCode.C then
		triggerMove("BobAndWeave")
	elseif input.KeyCode == Enum.KeyCode.R then
		triggerMove("Combo_1232")
	elseif input.KeyCode == Enum.KeyCode.T then
		triggerMove("Combo_PeekABoo")
	elseif input.KeyCode == Enum.KeyCode.G then
		triggerMove("GloveTapTaunt")
	elseif input.KeyCode == Enum.KeyCode.V then
		triggerMove("CYCLE_RECV")
	elseif input.KeyCode == Enum.KeyCode.K then
		triggerMove("KnockdownKO")
	elseif input.KeyCode == Enum.KeyCode.M then
		toggleAttire()
	elseif input.KeyCode == Enum.KeyCode.P then
		toggleSparMode()
	elseif input.KeyCode == Enum.KeyCode.Space and downedActive then
		clearDownedState()
		highlightActivePill(nil)
	elseif input.KeyCode == Enum.KeyCode.H then
		hudVisible = not hudVisible
		if hudGui then hudGui.Enabled = hudVisible end
	end
end))

trackConn(UserInputService.InputEnded:Connect(function(input: InputObject)
	if input.KeyCode == Enum.KeyCode.F or input.KeyCode == Enum.KeyCode.LeftShift then
		guardHeld = false
		if tracks.HighGuard and tracks.HighGuard:IsPlaying() then tracks.HighGuard:Stop(0.10) end
		if not (activeActionTrack and activeActionTrack:IsPlaying()) and not downedActive then
			highlightActivePill(nil)
		end
	end
end))

-- Main Frame Update: Full Boxing Locomotion (Walk/Run/Jump/Fall/Land), Mid-Swing Upper/Full Swap, Dash Decay & Floor-Flush KO!
trackConn(RunService.RenderStepped:Connect(function(dt: number)
	if humanoid.Health <= 0 then return end
	local now = os.clock()

	-- 1. Suppress ALL default Roblox Animate tracks permanently (including Jump & Fall!)
	if animator then
		for _, playingTrack in (animator :: Animator):GetPlayingAnimationTracks() do
			if not boxingNativeSet[playingTrack] and playingTrack.WeightTarget > 0.01 then
				playingTrack:Stop(0.08)
			end
		end
	end

	-- 2. Active LinearVelocity lunge/slip quadratic decay
	if moveVel.Enabled then
		local rem = dashEndTime - now
		if rem <= 0 then
			moveVel.Enabled = false
			moveVel.VectorVelocity = Vector3.zero
		else
			local f = math.clamp(rem / math.max(dashTotalDur, 0.01), 0, 1)
			moveVel.VectorVelocity = dashDir * (dashSpeed * f * f)
		end
	end

	-- 3. Universal Floor-Flush KO compensation + seamless transition into KnockdownDowned loop!
	if rootMotor then
		if activeActionBaseName == "KnockdownKO" or downedActive then
			local compY = computeSupineCompY()
			local alpha = if downedActive then 1 else math.clamp((now - koFallStart - 0.22) / 0.33, 0, 1)
			rootMotor.C0 = origRootC0 * CFrame.new(0, compY * alpha, 0)
		elseif rootMotor.C0 ~= origRootC0 then
			rootMotor.C0 = rootMotor.C0:Lerp(origRootC0, math.clamp(dt * 12, 0, 1))
		end
	end

	-- 4. Detect end of active action clip
	if activeActionTrack and (now - activeActionStartTime) > 0.05 and (not activeActionTrack:IsPlaying() or now >= activeActionEndTime + 0.04) then
		local finishedName = activeActionBaseName
		activeActionTrack = nil
		activeActionBaseName = nil
		activeActionIsUpper = false
		cancelOpen = true
		iFrameActive = false
		if finishedName == "KnockdownKO" and tracks.KnockdownDowned then
			downedActive = true
			tracks.KnockdownDowned:Play(0.06, 1, 1)
			highlightActivePill(nil)
		elseif guardHeld and tracks.HighGuard then
			tracks.HighGuard:Play(0.08, 1, 1)
			highlightActivePill("HOLD_GUARD")
		else
			highlightActivePill(nil)
		end
	end

	-- 5. Full Boxing Locomotion State Machine (Idle + 4-Way Walk + Run + Jump + Fall + Land)
	local state = humanoid:GetState()
	local airborne = (state == Enum.HumanoidStateType.Freefall or state == Enum.HumanoidStateType.Jumping)
	local vel = hrp.AssemblyLinearVelocity
	local flatVel = Vector3.new(vel.X, 0, vel.Z)
	local horizSpeed = flatVel.Magnitude

	-- Hysteresis for movement-compatible upper-body strikes
	if not isWalkingState and horizSpeed > 2.0 and not airborne then
		isWalkingState = true
	elseif isWalkingState and (horizSpeed < 0.8 or airborne) then
		isWalkingState = false
	end

	-- Zero-pop synchronized mid-punch hot-swap if player starts or stops moving mid-swing!
	if activeActionTrack and activeActionBaseName and UPPER_PAIR_SET[activeActionBaseName] then
		if isWalkingState and not activeActionIsUpper and tracks[activeActionBaseName .. "_Upper"] then
			local curT = activeActionTrack:GetTimePosition()
			local upTr = tracks[activeActionBaseName .. "_Upper"]
			upTr:Play(0.08, 1, 1); upTr:SetTimePosition(curT)
			activeActionTrack:Stop(0.08)
			activeActionTrack = upTr; activeActionIsUpper = true
		elseif not isWalkingState and activeActionIsUpper and tracks[activeActionBaseName] then
			local curT = activeActionTrack:GetTimePosition()
			local fullTr = tracks[activeActionBaseName]
			fullTr:Play(0.09, 1, 1); fullTr:SetTimePosition(curT)
			activeActionTrack:Stop(0.09)
			activeActionTrack = fullTr; activeActionIsUpper = false
		end
	end

	-- Jump / Fall / Land transitions (ZERO default Roblox jump/fall!)
	if airborne and not wasAirborne then
		if state == Enum.HumanoidStateType.Jumping and tracks.BoxingJump then
			tracks.BoxingJump:Play(0.05, 1, 1)
		end
	elseif not airborne and wasAirborne and not downedActive then
		if tracks.BoxingJump and tracks.BoxingJump:IsPlaying() then tracks.BoxingJump:Stop(0.06) end
		if fallPlaying and tracks.BoxingFall then tracks.BoxingFall:Stop(0.08); fallPlaying = false end
		if not activeActionTrack and tracks.BoxingLand then
			playActionClip("BoxingLand", 0.04)
		end
	end
	wasAirborne = airborne

	if airborne then
		local jumpDone = not (tracks.BoxingJump and tracks.BoxingJump:IsPlaying())
		if jumpDone and not fallPlaying and tracks.BoxingFall then
			tracks.BoxingFall:Play(0.10, 1, 1)
			fallPlaying = true
		end
	elseif fallPlaying and tracks.BoxingFall then
		tracks.BoxingFall:Stop(0.08)
		fallPlaying = false
	end

	-- Keep BoxingIdle alive beneath Movement & Action tracks
	if tracks.BoxingIdle then
		if (airborne or downedActive) and idlePlaying then
			tracks.BoxingIdle:Stop(0.12); idlePlaying = false
		elseif not airborne and not downedActive and not idlePlaying then
			tracks.BoxingIdle:Play(0.12, 1, 1); idlePlaying = true
		end
	end

	-- 360-deg 4-Way Boxing Walk + BoxingRun blending!
	local targets: { [string]: number } = {
		BoxingWalkFwd = 0, BoxingWalkBack = 0, BoxingWalkLeft = 0, BoxingWalkRight = 0, BoxingRun = 0,
	}
	if not airborne and not downedActive and horizSpeed > 1.1 then
		if horizSpeed > 16.5 and hrp.CFrame.LookVector:Dot(flatVel.Unit) > 0.45 and tracks.BoxingRun then
			targets.BoxingRun = 1
		else
			local dirU = flatVel.Unit
			local fDot = hrp.CFrame.LookVector:Dot(dirU)
			local rDot = hrp.CFrame.RightVector:Dot(dirU)
			local fwdW = math.max(0, fDot); local backW = math.max(0, -fDot)
			local rightW = math.max(0, rDot); local leftW = math.max(0, -rDot)
			local sum = math.max(fwdW + backW + rightW + leftW, 0.001)
			targets.BoxingWalkFwd = fwdW / sum
			targets.BoxingWalkBack = backW / sum
			targets.BoxingWalkRight = rightW / sum
			targets.BoxingWalkLeft = leftW / sum
		end
	end

	local walkRate = math.clamp(horizSpeed / 12.0, 0.72, 1.38)
	local runRate = math.clamp(horizSpeed / 18.0, 0.85, 1.30)
	for _, lname in LOCO_NAMES do
		local tr = tracks[lname]
		if tr then
			local tw = targets[lname]
			local cw = locoWeights[lname]
			local nw = cw + (tw - cw) * math.clamp(dt * 14, 0, 1)
			locoWeights[lname] = nw
			if nw > 0.02 then
				if not tr:IsPlaying() then tr:Play(0.08, nw, 1) else tr:AdjustWeight(nw, 0.05) end
				tr:AdjustSpeed(if lname == "BoxingRun" then runRate else walkRate)
			elseif tr:IsPlaying() then
				tr:Stop(0.10)
			end
		end
	end

	-- 6. Smooth quadratic trauma camera micro-impact decay
	if cameraTrauma > 0.001 then
		cameraTrauma = math.max(0, cameraTrauma - dt * 2.8)
		shakePhase += dt * 42
		local shake = cameraTrauma * cameraTrauma
		local jitter = Vector3.new(math.sin(shakePhase * 1.1) * 0.14 * shake, math.cos(shakePhase * 1.5) * 0.10 * shake, 0)
		cameraKickDir = cameraKickDir:Lerp(Vector3.zero, math.clamp(dt * 14, 0, 1))
		humanoid.CameraOffset = cameraKickDir + jitter
	elseif humanoid.CameraOffset.Magnitude > 0.0005 then
		humanoid.CameraOffset = humanoid.CameraOffset:Lerp(Vector3.zero, math.clamp(dt * 16, 0, 1))
	end
end))

local cleaned = false
local function cleanup()
	if cleaned then return end
	cleaned = true
	if rootMotor then rootMotor.C0 = origRootC0 end
	moveVel:Destroy()
	for _, c in connections do c:Disconnect() end
	table.clear(connections)
	for _, tr in tracks do tr:Destroy() end
	table.clear(tracks)
	BoxingGloves.Detach(character)
	if hudGui then hudGui:Destroy(); hudGui = nil end
end

humanoid.Died:Once(cleanup)
character.Destroying:Once(cleanup)