--!strict
-- Superhero Flight Controller (Client)
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local UserInputService = game:GetService("UserInputService")

local localPlayer = Players.LocalPlayer
local flightSystem = ReplicatedStorage:WaitForChild("FlightSystem")
local animFolder = flightSystem:WaitForChild("Animations")
local flightRemote = flightSystem:WaitForChild("FlightRemote") :: RemoteEvent

local FlightConfig = require(flightSystem:WaitForChild("FlightConfig"))
local KeyframePlayer = require(flightSystem:WaitForChild("KeyframePlayer"))
local FlightCameraFX = require(flightSystem:WaitForChild("FlightCameraFX"))
local FlightVFXKit = require(flightSystem:WaitForChild("FlightVFXKit"))

local P = FlightConfig.Physics
local B = FlightConfig.Boost
local L = FlightConfig.Landing
local C = FlightConfig.Camera

type TrackSet = { [string]: any }

local function loadTracksForCharacter(character: Model): TrackSet
	local tracks: TrackSet = {}
	for key, clipName in FlightConfig.Clips do
		local ks = animFolder:FindFirstChild(clipName)
		if ks and ks:IsA("KeyframeSequence") then
			local pubId = FlightConfig.PublishedAnimationIds[clipName]
			tracks[key] = KeyframePlayer.Load(character, ks, pubId)
		end
	end
	return tracks
end

type HUDRefs = {
	gui: ScreenGui,
	stateLabel: TextLabel,
	speedLabel: TextLabel,
	energyFill: Frame,
	energyGlow: UIStroke,
	hintLabel: TextLabel,
	touchContainer: Frame,
	touchFlyBtn: TextButton,
	touchBoostBtn: TextButton,
	touchLandBtn: TextButton,
}

local function buildHUD(): HUDRefs
	local playerGui = localPlayer:WaitForChild("PlayerGui")
	local old = playerGui:FindFirstChild("FlightHUD")
	if old then
		old:Destroy()
	end

	local gui = Instance.new("ScreenGui")
	gui.Name = "FlightHUD"
	gui.ResetOnSpawn = false
	gui.IgnoreGuiInset = true
	gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
	gui.Parent = playerGui

	local panel = Instance.new("Frame")
	panel.Name = "TelemetryPanel"
	panel.AnchorPoint = Vector2.new(0.5, 1)
	panel.Position = UDim2.new(0.5, 0, 1, -24)
	panel.Size = UDim2.fromOffset(316, 74)
	panel.BackgroundColor3 = Color3.fromRGB(12, 16, 26)
	panel.BackgroundTransparency = 0.22
	panel.Parent = gui

	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 14)
	corner.Parent = panel

	local stroke = Instance.new("UIStroke")
	stroke.Color = FlightConfig.Palette.EnergyCyan
	stroke.Thickness = 1.5
	stroke.Transparency = 0.45
	stroke.Parent = panel

	local stateLabel = Instance.new("TextLabel")
	stateLabel.Name = "StateLabel"
	stateLabel.BackgroundTransparency = 1
	stateLabel.Position = UDim2.fromOffset(16, 8)
	stateLabel.Size = UDim2.fromOffset(175, 22)
	stateLabel.Font = Enum.Font.GothamBold
	stateLabel.TextSize = 14
	stateLabel.TextXAlignment = Enum.TextXAlignment.Left
	stateLabel.TextColor3 = Color3.fromRGB(238, 246, 255)
	stateLabel.Text = "GROUNDED"
	stateLabel.Parent = panel

	local speedLabel = Instance.new("TextLabel")
	speedLabel.Name = "SpeedLabel"
	speedLabel.BackgroundTransparency = 1
	speedLabel.Position = UDim2.new(1, -118, 0, 8)
	speedLabel.Size = UDim2.fromOffset(102, 22)
	speedLabel.Font = Enum.Font.RobotoMono
	speedLabel.TextSize = 14
	speedLabel.TextXAlignment = Enum.TextXAlignment.Right
	speedLabel.TextColor3 = FlightConfig.Palette.EnergyCyan
	speedLabel.Text = "0 ST/S"
	speedLabel.Parent = panel

	local barBg = Instance.new("Frame")
	barBg.Name = "EnergyBg"
	barBg.Position = UDim2.fromOffset(16, 35)
	barBg.Size = UDim2.new(1, -32, 0, 10)
	barBg.BackgroundColor3 = Color3.fromRGB(28, 36, 52)
	barBg.BorderSizePixel = 0
	barBg.Parent = panel

	local barCorner = Instance.new("UICorner")
	barCorner.CornerRadius = UDim.new(1, 0)
	barCorner.Parent = barBg

	local energyFill = Instance.new("Frame")
	energyFill.Name = "EnergyFill"
	energyFill.Size = UDim2.fromScale(1, 1)
	energyFill.BackgroundColor3 = FlightConfig.Palette.EnergyCyan
	energyFill.BorderSizePixel = 0
	energyFill.Parent = barBg

	local fillCorner = Instance.new("UICorner")
	fillCorner.CornerRadius = UDim.new(1, 0)
	fillCorner.Parent = energyFill

	local fillGrad = Instance.new("UIGradient")
	fillGrad.Color = ColorSequence.new({
		ColorSequenceKeypoint.new(0, FlightConfig.Palette.EnergyBlue),
		ColorSequenceKeypoint.new(0.65, FlightConfig.Palette.EnergyCyan),
		ColorSequenceKeypoint.new(1, FlightConfig.Palette.CoreWhite),
	})
	fillGrad.Parent = energyFill

	local hintLabel = Instance.new("TextLabel")
	hintLabel.Name = "HintLabel"
	hintLabel.BackgroundTransparency = 1
	hintLabel.Position = UDim2.fromOffset(16, 50)
	hintLabel.Size = UDim2.new(1, -32, 0, 18)
	hintLabel.Font = Enum.Font.GothamMedium
	hintLabel.TextSize = 11
	hintLabel.TextColor3 = Color3.fromRGB(168, 182, 204)
	hintLabel.Text = "[F / 2x Space] Fly   [Shift] Boost   [C] Hero Land"
	hintLabel.Parent = panel

	local touchContainer = Instance.new("Frame")
	touchContainer.Name = "TouchControls"
	touchContainer.BackgroundTransparency = 1
	touchContainer.AnchorPoint = Vector2.new(1, 1)
	touchContainer.Position = UDim2.new(1, -24, 1, -110)
	touchContainer.Size = UDim2.fromOffset(190, 130)
	touchContainer.Visible = (UserInputService.PreferredInput == Enum.PreferredInput.Touch)
	touchContainer.Parent = gui

	local function makeTouchBtn(name: string, text: string, pos: UDim2, accent: Color3): TextButton
		local b = Instance.new("TextButton")
		b.Name = name
		b.Position = pos
		b.Size = UDim2.fromOffset(82, 54)
		b.BackgroundColor3 = Color3.fromRGB(16, 22, 36)
		b.BackgroundTransparency = 0.18
		b.Font = Enum.Font.GothamBold
		b.TextSize = 14
		b.TextColor3 = Color3.fromRGB(245, 250, 255)
		b.Text = text
		b.AutoButtonColor = true
		b.Parent = touchContainer
		local c = Instance.new("UICorner")
		c.CornerRadius = UDim.new(0, 12)
		c.Parent = b
		local st = Instance.new("UIStroke")
		st.Color = accent
		st.Thickness = 2
		st.Parent = b
		return b
	end

	local touchFlyBtn = makeTouchBtn("FlyBtn", "FLY", UDim2.fromOffset(100, 68), FlightConfig.Palette.EnergyCyan)
	local touchBoostBtn = makeTouchBtn("BoostBtn", "BOOST", UDim2.fromOffset(100, 6), FlightConfig.Palette.BoostViolet)
	local touchLandBtn = makeTouchBtn("LandBtn", "LAND", UDim2.fromOffset(6, 68), FlightConfig.Palette.LandingAmber)

	UserInputService:GetPropertyChangedSignal("PreferredInput"):Connect(function()
		touchContainer.Visible = (UserInputService.PreferredInput == Enum.PreferredInput.Touch)
	end)

	return {
		gui = gui,
		stateLabel = stateLabel,
		speedLabel = speedLabel,
		energyFill = energyFill,
		energyGlow = stroke,
		hintLabel = hintLabel,
		touchContainer = touchContainer,
		touchFlyBtn = touchFlyBtn,
		touchBoostBtn = touchBoostBtn,
		touchLandBtn = touchLandBtn,
	}
end

local hud = buildHUD()
FlightVFXKit.PreloadAll()
FlightCameraFX.Start()

type RemoteRigState = {
	character: Model,
	tracks: TrackSet,
	vfx: FlightVFXKit.RigVFXHandle,
	activeLoop: string?,
}

local remoteRigs: { [Player]: RemoteRigState } = {}

local function getRemoteRig(player: Player): RemoteRigState?
	local char = player.Character
	if not char or not char.Parent then
		return nil
	end
	local cur = remoteRigs[player]
	if cur and cur.character == char then
		return cur
	end
	if cur then
		cur.vfx.destroy()
	end
	local state: RemoteRigState = {
		character = char,
		tracks = loadTracksForCharacter(char),
		vfx = FlightVFXKit.AttachToCharacter(char),
		activeLoop = nil,
	}
	remoteRigs[player] = state
	return state
end

local function applyRemoteState(player: Player, stateName: string, boost: boolean, highSpeed: boolean)
	local r = getRemoteRig(player)
	if not r then
		return
	end
	local isFlying = stateName ~= "Ground" and stateName ~= "Landing"
	FlightVFXKit.SetRigState(r.vfx, isFlying, boost, highSpeed)

	local loopMap: { [string]: string? } = {
		Hover = "Hover",
		Cruise = "Forward",
		Boost = "BoostLoop",
		BankLeft = "BankLeft",
		BankRight = "BankRight",
		Dive = "Dive",
	}
	local oneShotMap: { [string]: string? } = {
		Takeoff = "Takeoff",
		BoostCoil = "BoostStart",
		AirBrake = "AirBrake",
		Landing = "Landing",
	}

	if stateName == "Ground" then
		KeyframePlayer.StopAll(r.character, 0.16)
		r.activeLoop = nil
		return
	end

	local oneShotKey = oneShotMap[stateName]
	if oneShotKey and r.tracks[oneShotKey] then
		if stateName == "Landing" then
			KeyframePlayer.StopAll(r.character, 0.06)
			r.activeLoop = nil
		end
		r.tracks[oneShotKey]:Play(0.08, 1, 1)
		return
	end

	local targetLoop = loopMap[stateName]
	if targetLoop and targetLoop ~= r.activeLoop then
		if r.activeLoop and r.tracks[r.activeLoop] then
			r.tracks[r.activeLoop]:Stop(0.18)
		end
		if r.tracks[targetLoop] then
			r.tracks[targetLoop]:Play(0.18, 1, 1)
		end
		r.activeLoop = targetLoop
	end
end

flightRemote.OnClientEvent:Connect(function(kind: string, a: any, b: any, c: any, d: any)
	if kind == "RemoteState" and typeof(a) == "Instance" and a:IsA("Player") then
		applyRemoteState(a, b, c == true, d == true)
	elseif kind == "RemoteBurst" and typeof(a) == "Instance" and a:IsA("Player") then
		FlightVFXKit.PlayBurst(b, c, d, Vector3.yAxis)
	elseif kind == "SyncSnapshot" and typeof(a) == "table" then
		for _, entry in a do
			if typeof(entry[1]) == "Instance" and entry[1]:IsA("Player") then
				applyRemoteState(entry[1], entry[2], entry[3] == true, entry[4] == true)
			end
		end
	end
end)

Players.PlayerRemoving:Connect(function(player: Player)
	local r = remoteRigs[player]
	if r then
		r.vfx.destroy()
		remoteRigs[player] = nil
	end
end)

local scopeGeneration = 0
local activeCleanup: (() -> ())? = nil

local function bindCharacter(character: Model)
	if activeCleanup then
		activeCleanup()
		activeCleanup = nil
	end
	scopeGeneration += 1
	local myGen = scopeGeneration

	local humanoid = character:WaitForChild("Humanoid") :: Humanoid
	local hrp = character:WaitForChild("HumanoidRootPart") :: BasePart
	if myGen ~= scopeGeneration then
		return
	end

	humanoid:SetStateEnabled(Enum.HumanoidStateType.FallingDown, false)
	humanoid:SetStateEnabled(Enum.HumanoidStateType.Ragdoll, false)

	KeyframePlayer.SetImportant(character, true)
	local tracks = loadTracksForCharacter(character)
	local vfxHandle = FlightVFXKit.AttachToCharacter(character)

	local moverAtt = Instance.new("Attachment")
	moverAtt.Name = "FlightMoverAttachment"
	moverAtt.Parent = hrp

	local linVel = Instance.new("LinearVelocity")
	linVel.Name = "FlightLinearVelocity"
	linVel.Attachment0 = moverAtt
	linVel.RelativeTo = Enum.ActuatorRelativeTo.World
	linVel.VelocityConstraintMode = Enum.VelocityConstraintMode.Vector
	linVel.VectorVelocity = Vector3.zero
	linVel.MaxForce = P.MinMaxForce
	linVel.Enabled = false
	linVel.Parent = hrp

	local alignOri = Instance.new("AlignOrientation")
	alignOri.Name = "FlightAlignOrientation"
	alignOri.Attachment0 = moverAtt
	alignOri.Mode = Enum.OrientationAlignmentMode.OneAttachment
	alignOri.MaxTorque = P.MaxTorque
	alignOri.Responsiveness = P.OrientationResponsiveness
	alignOri.RigidityEnabled = false
	alignOri.Enabled = false
	alignOri.Parent = hrp

	local conns: { RBXScriptConnection } = {}

	local flightState = "Ground"
	local lastSentState = "Ground"
	local lastSentBoost = false
	local lastSentHighSpeed = false
	local activeLoopKey: string? = nil

	local isFlying = false
	local isLanding = false
	local isDivingToLand = false
	local boostEnergy = B.MaxEnergy
	local boostCooldownUntil = 0
	local energyRegenAt = 0
	local sonicBoomCooldownUntil = 0
	local landCooldownUntil = 0
	local lastSpaceTapAt = 0

	local currentVel = Vector3.zero
	local smoothedBankDeg = 0
	local smoothedYawVel = 0
	local prevLookYaw = 0
	local boostCoilTimer = 0
	local airBrakeTimer = 0
	local touchBoostHeld = false

	local rayParams = RaycastParams.new()
	rayParams.FilterType = Enum.RaycastFilterType.Exclude
	local function refreshRayFilter()
		local filter: { Instance } = { character }
		local vf = workspace:FindFirstChild("_FlightVFXRuntime")
		if vf then
			table.insert(filter, vf)
		end
		rayParams.FilterDescendantsInstances = filter
	end

	local function sendState(stateName: string, boost: boolean, highSpeed: boolean)
		if stateName == lastSentState and boost == lastSentBoost and highSpeed == lastSentHighSpeed then
			return
		end
		lastSentState = stateName
		lastSentBoost = boost
		lastSentHighSpeed = highSpeed
		flightRemote:FireServer("State", stateName, boost, highSpeed)
	end

	local function triggerBurst(burstName: string, pos: Vector3, dir: Vector3?, normal: Vector3?, hitPart: BasePart?, hitMat: Enum.Material?)
		FlightVFXKit.PlayBurst(burstName, pos, dir, normal, hitPart, hitMat)
		flightRemote:FireServer("Burst", burstName, pos, dir or Vector3.new(0, 0, -1), normal or Vector3.yAxis)
	end

	local function setLoopTrack(loopKey: string?, fadeTime: number?)
		if loopKey == activeLoopKey then
			return
		end
		local fade = fadeTime or 0.18
		if activeLoopKey and tracks[activeLoopKey] then
			tracks[activeLoopKey]:Stop(fade)
		end
		if loopKey and tracks[loopKey] then
			tracks[loopKey]:Play(fade, 1, 1)
		end
		activeLoopKey = loopKey
	end

	if tracks.Takeoff then
		tracks.Takeoff:GetMarkerReachedSignal("TakeoffBurst"):Connect(function()
			if myGen ~= scopeGeneration then
				return
			end
			refreshRayFilter()
			local footRay = workspace:Raycast(hrp.Position, Vector3.new(0, -8, 0), rayParams)
			local burstPos = footRay and footRay.Position or (hrp.Position - Vector3.new(0, 3.1, 0))
			local normal = footRay and footRay.Normal or Vector3.yAxis
			triggerBurst("TakeoffBurst", burstPos, Vector3.yAxis, normal)
			FlightCameraFX.PulseFOV(7.5, 0.34, 0.16)
			FlightCameraFX.AddTrauma(0.35)
		end)
	end

	if tracks.BoostStart then
		tracks.BoostStart:GetMarkerReachedSignal("BoostSnap"):Connect(function()
			if myGen ~= scopeGeneration or not isFlying then
				return
			end
			local cam = workspace.CurrentCamera
			local dir = cam and cam.CFrame.LookVector or hrp.CFrame.LookVector
			triggerBurst("BoostSonicBoom", hrp.Position + dir * 1.4, dir, Vector3.yAxis)
			FlightCameraFX.PulseFOV(13, 0.45, 0.12)
			FlightCameraFX.AddTrauma(0.58)
			FlightCameraFX.TriggerImpactFlash(0.28, 0.05)
		end)
	end

	if tracks.AirBrake then
		tracks.AirBrake:GetMarkerReachedSignal("AirBrake"):Connect(function()
			if myGen ~= scopeGeneration or not isFlying then
				return
			end
			local dir = currentVel.Magnitude > 5 and currentVel.Unit or hrp.CFrame.LookVector
			triggerBurst("AirBrakePulse", hrp.Position + dir * 2.5, dir, Vector3.yAxis)
			FlightCameraFX.PulseFOV(-5, 0.32, 0.18)
			FlightCameraFX.AddTrauma(0.22)
		end)
	end

	local function getFiniteMaxForce(): number
		local mass = math.max(hrp.AssemblyMass, 12)
		return math.max(P.MinMaxForce, mass * workspace.Gravity * P.ForceMultiplier)
	end

	local function exitFlight(resetTracks: boolean)
		isFlying = false
		isDivingToLand = false
		boostCoilTimer = 0
		airBrakeTimer = 0
		linVel.Enabled = false
		alignOri.Enabled = false
		humanoid.PlatformStand = false
		humanoid.AutoRotate = true
		if humanoid:GetState() == Enum.HumanoidStateType.Physics then
			humanoid:ChangeState(Enum.HumanoidStateType.Running)
		end
		FlightVFXKit.SetRigState(vfxHandle, false, false, false)
		FlightCameraFX.SetFlightTargets(0, 0, 0)
		if resetTracks then
			setLoopTrack(nil, 0.16)
			KeyframePlayer.StopAll(character, 0.16)
			flightState = "Ground"
			sendState("Ground", false, false)
		end
	end

	local function executeSuperheroLanding(hit: RaycastResult)
		if isLanding then
			return
		end
		isLanding = true
		isFlying = false
		isDivingToLand = false
		landCooldownUntil = os.clock() + L.Cooldown

		linVel.Enabled = false
		alignOri.Enabled = false
		FlightVFXKit.SetRigState(vfxHandle, false, false, false)
		KeyframePlayer.StopAll(character, 0.05)
		activeLoopKey = nil

		local soleOffset = hrp.Size.Y * 0.5 + humanoid.HipHeight
		local flatLook = Vector3.new(hrp.CFrame.LookVector.X, 0, hrp.CFrame.LookVector.Z)
		if flatLook.Magnitude < 1e-3 then
			flatLook = Vector3.new(0, 0, -1)
		else
			flatLook = flatLook.Unit
		end
		local landingCF = CFrame.lookAt(hit.Position + Vector3.new(0, soleOffset, 0), hit.Position + Vector3.new(0, soleOffset, 0) + flatLook)

		hrp.Anchored = true
		hrp.AssemblyLinearVelocity = Vector3.zero
		hrp.AssemblyAngularVelocity = Vector3.zero
		hrp.CFrame = landingCF
		humanoid.PlatformStand = false
		humanoid.AutoRotate = false

		flightState = "Landing"
		sendState("Landing", false, false)

		if tracks.Landing then
			tracks.Landing:Play(0.04, 1, 1)
		end

		triggerBurst("SuperheroLanding", hit.Position, flatLook, hit.Normal, hit.Instance :: BasePart, hit.Material)
		FlightCameraFX.SetFlightTargets(0, 0, 0)
		FlightCameraFX.PulseFOV(-6.5, 0.28, 0.15)
		FlightCameraFX.AddTrauma(0.92)
		FlightCameraFX.TriggerImpactFlash(0.45, 0.065)

		task.delay(L.LockDuration, function()
			if myGen ~= scopeGeneration then
				return
			end
			if hrp.Parent then
				hrp.Anchored = false
				hrp.AssemblyLinearVelocity = Vector3.zero
			end
			humanoid.AutoRotate = true
			if humanoid.Health > 0 then
				humanoid:ChangeState(Enum.HumanoidStateType.Running)
			end
			isLanding = false
			flightState = "Ground"
			sendState("Ground", false, false)
		end)
	end

	local function enterFlight()
		if isFlying or isLanding or humanoid.Health <= 0 then
			return
		end
		isFlying = true
		isDivingToLand = false
		boostCoilTimer = 0
		airBrakeTimer = 0

		humanoid.AutoRotate = false
		humanoid.PlatformStand = true

		local cam = workspace.CurrentCamera
		local initLook = cam and cam.CFrame.LookVector or hrp.CFrame.LookVector
		local flatLook = Vector3.new(initLook.X, 0, initLook.Z)
		if flatLook.Magnitude < 1e-3 then
			flatLook = Vector3.new(0, 0, -1)
		end
		prevLookYaw = math.atan2(-flatLook.X, -flatLook.Z)

		currentVel = Vector3.new(hrp.AssemblyLinearVelocity.X * 0.5, P.TakeoffUpImpulse, hrp.AssemblyLinearVelocity.Z * 0.5)
		linVel.MaxForce = getFiniteMaxForce()
		linVel.VectorVelocity = currentVel
		linVel.Enabled = true

		alignOri.CFrame = CFrame.lookAt(Vector3.zero, flatLook.Unit)
		alignOri.Enabled = true

		flightState = "Takeoff"
		sendState("Takeoff", false, false)
		setLoopTrack("Hover", 0.22)
		if tracks.Takeoff then
			tracks.Takeoff:Play(0.06, 1, 1)
		end
	end

	local function requestSuperheroLanding()
		if not isFlying or isLanding or os.clock() < landCooldownUntil then
			return
		end
		refreshRayFilter()
		local downHit = workspace:Raycast(hrp.Position, Vector3.new(0, -180, 0), rayParams)
		if not downHit or downHit.Normal.Y < L.MinGroundNormalY then
			return
		end
		if downHit.Distance <= 14 then
			executeSuperheroLanding(downHit)
		else
			isDivingToLand = true
			flightState = "Dive"
			setLoopTrack("Dive", 0.14)
			sendState("Dive", true, true)
			FlightCameraFX.PulseFOV(8, 0.35, 0.2)
		end
	end

	local function toggleFlight()
		if isLanding then
			return
		end
		if isFlying then
			refreshRayFilter()
			if currentVel.Y < -42 then
				local hit = workspace:Raycast(hrp.Position, Vector3.new(0, -24, 0), rayParams)
				if hit and hit.Normal.Y >= L.MinGroundNormalY then
					executeSuperheroLanding(hit)
					return
				end
			end
			exitFlight(true)
		else
			enterFlight()
		end
	end

	KeyframePlayer.SetPostStep(character, function(_dt: number, joints: { [string]: Instance })
		if not isFlying or isLanding then
			return
		end
		local neck = joints.Head
		if not neck then
			return
		end
		local baseCF = (neck :: any).Transform :: CFrame
		local counterRoll = math.rad(math.clamp(smoothedBankDeg * P.HeadCounterRollFactor, -18, 18))
		local turnLookYaw = math.rad(math.clamp(smoothedYawVel * 9.5, -24, 24))
		local neckAny: any = neck
		neckAny.Transform = baseCF * CFrame.fromOrientation(0, turnLookYaw, counterRoll)
	end)

	table.insert(conns, UserInputService.InputBegan:Connect(function(input: InputObject, gameProcessed: boolean)
		if gameProcessed then
			return
		end
		if input.KeyCode == Enum.KeyCode.F then
			toggleFlight()
		elseif input.KeyCode == Enum.KeyCode.C then
			requestSuperheroLanding()
		elseif input.KeyCode == Enum.KeyCode.Space then
			local now = os.clock()
			if not isFlying and not isLanding then
				if now - lastSpaceTapAt <= P.DoubleTapWindow then
					lastSpaceTapAt = 0
					enterFlight()
				else
					lastSpaceTapAt = now
				end
			end
		end
	end))

	table.insert(conns, hud.touchFlyBtn.Activated:Connect(function()
		toggleFlight()
	end))
	table.insert(conns, hud.touchLandBtn.Activated:Connect(function()
		requestSuperheroLanding()
	end))
	table.insert(conns, hud.touchBoostBtn.MouseButton1Down:Connect(function()
		touchBoostHeld = true
	end))
	table.insert(conns, hud.touchBoostBtn.MouseButton1Up:Connect(function()
		touchBoostHeld = false
	end))

	table.insert(conns, humanoid.Died:Connect(function()
		exitFlight(true)
	end))

	table.insert(conns, RunService.Heartbeat:Connect(function(dt: number)
		local safeDt = math.min(dt, 1 / 20)
		local now = os.clock()

		local shiftHeld = UserInputService:IsKeyDown(Enum.KeyCode.LeftShift) or UserInputService:IsKeyDown(Enum.KeyCode.RightShift) or touchBoostHeld

		if not isFlying then
			if now >= energyRegenAt then
				boostEnergy = math.min(B.MaxEnergy, boostEnergy + B.RegenPerSecond * safeDt)
			end
			local speed = math.floor(hrp.AssemblyLinearVelocity.Magnitude + 0.5)
			hud.stateLabel.Text = isLanding and "HERO LANDING!" or "GROUNDED"
			hud.speedLabel.Text = string.format("%d ST/S", speed)
			hud.energyFill.Size = UDim2.fromScale(math.clamp(boostEnergy / B.MaxEnergy, 0, 1), 1)
			hud.energyGlow.Color = isLanding and FlightConfig.Palette.LandingAmber or FlightConfig.Palette.EnergyCyan
			return
		end

		local cam = workspace.CurrentCamera
		if not cam then
			return
		end

		local camCF = cam.CFrame
		local forward = camCF.LookVector
		local right = camCF.RightVector
		local moveInput = Vector3.zero

		if UserInputService:IsKeyDown(Enum.KeyCode.W) then
			moveInput += forward
		end
		if UserInputService:IsKeyDown(Enum.KeyCode.S) then
			moveInput -= forward
		end
		if UserInputService:IsKeyDown(Enum.KeyCode.D) then
			moveInput += right
		end
		if UserInputService:IsKeyDown(Enum.KeyCode.A) then
			moveInput -= right
		end

		local vert = 0
		if UserInputService:IsKeyDown(Enum.KeyCode.Space) or UserInputService:IsKeyDown(Enum.KeyCode.E) then
			vert += 1
		end
		if UserInputService:IsKeyDown(Enum.KeyCode.LeftControl) or UserInputService:IsKeyDown(Enum.KeyCode.Q) then
			vert -= 1
		end
		moveInput += Vector3.new(0, vert, 0)

		if moveInput.Magnitude < 0.05 and humanoid.MoveDirection.Magnitude > 0.05 then
			local flatFwd = Vector3.new(forward.X, 0, forward.Z)
			local flatRight = Vector3.new(right.X, 0, right.Z)
			if flatFwd.Magnitude > 1e-3 and flatRight.Magnitude > 1e-3 then
				local fAmt = humanoid.MoveDirection:Dot(flatFwd.Unit)
				local rAmt = humanoid.MoveDirection:Dot(flatRight.Unit)
				moveInput = forward * fAmt + right * rAmt
			end
		end

		local hasMove = moveInput.Magnitude > 0.05
		local desiredDir = hasMove and moveInput.Unit or Vector3.zero

		local prevSpeed = currentVel.Magnitude
		local reversing = hasMove and prevSpeed > 52 and desiredDir:Dot(currentVel.Unit) < -0.45
		if reversing and airBrakeTimer <= 0 and not isDivingToLand then
			airBrakeTimer = 0.48
			if tracks.AirBrake then
				tracks.AirBrake:Play(0.06, 1, 1)
			end
			sendState("AirBrake", false, false)
		end
		if airBrakeTimer > 0 then
			airBrakeTimer = math.max(0, airBrakeTimer - safeDt)
		end

		local wantsBoost = shiftHeld and hasMove and not isDivingToLand and airBrakeTimer <= 0
		local isBoosting = false
		if wantsBoost and boostEnergy > 0 and now >= boostCooldownUntil then
			if flightState ~= "Boost" and flightState ~= "BoostCoil" then
				if boostEnergy >= B.MinEnergyToStart then
					boostCoilTimer = B.CoilDuration
					flightState = "BoostCoil"
					if tracks.BoostStart and now >= sonicBoomCooldownUntil then
						tracks.BoostStart:Play(0.05, 1, 1)
						sonicBoomCooldownUntil = now + B.SonicBoomCooldown
					end
					FlightCameraFX.PulseFOV(-4.5, B.CoilDuration + 0.04, 0.45)
					sendState("BoostCoil", true, true)
				end
			end
			if boostCoilTimer > 0 then
				boostCoilTimer = math.max(0, boostCoilTimer - safeDt)
				isBoosting = true
			elseif flightState == "Boost" or flightState == "BoostCoil" then
				isBoosting = true
				flightState = "Boost"
			end
			if isBoosting then
				boostEnergy = math.max(0, boostEnergy - B.DrainPerSecond * safeDt)
				energyRegenAt = now + B.RegenDelay
				if boostEnergy <= 0 then
					isBoosting = false
					boostCooldownUntil = now + 0.9
				end
			end
		else
			boostCoilTimer = 0
			if now >= energyRegenAt then
				boostEnergy = math.min(B.MaxEnergy, boostEnergy + B.RegenPerSecond * safeDt)
			end
		end

		if isDivingToLand then
			local diveDir = Vector3.new(forward.X * 0.45, -1, forward.Z * 0.45).Unit
			desiredDir = diveDir
			hasMove = true
		end

		local isNaturalDive = (not isBoosting and hasMove and desiredDir.Y < L.DiveDownwardDot and prevSpeed > 32)
		local targetSpeed = 0
		if isDivingToLand then
			targetSpeed = L.DiveSlamSpeed
		elseif isBoosting then
			targetSpeed = (boostCoilTimer > 0) and (P.CruiseSpeed * 0.72) or P.BoostSpeed
		elseif isNaturalDive then
			targetSpeed = P.DiveSpeed
		elseif hasMove then
			targetSpeed = P.CruiseSpeed
		end

		local targetVel = desiredDir * targetSpeed
		local accel = isBoosting and P.BoostAccel or (airBrakeTimer > 0 and P.AirBrakeDecel or P.CruiseAccel)
		if hasMove or isDivingToLand then
			local diff = targetVel - currentVel
			local maxStep = accel * safeDt
			if diff.Magnitude <= maxStep then
				currentVel = targetVel
			else
				currentVel += diff.Unit * maxStep
			end
		else
			currentVel *= math.exp(-P.HoverDrag * safeDt)
			if currentVel.Magnitude < 0.25 then
				currentVel = Vector3.zero
			end
		end

		linVel.MaxForce = getFiniteMaxForce()
		linVel.VectorVelocity = currentVel

		local flatCamFwd = Vector3.new(forward.X, 0, forward.Z)
		if flatCamFwd.Magnitude < 1e-3 then
			flatCamFwd = Vector3.new(0, 0, -1)
		else
			flatCamFwd = flatCamFwd.Unit
		end
		local curYaw = math.atan2(-flatCamFwd.X, -flatCamFwd.Z)
		local dYaw = ((curYaw - prevLookYaw + math.pi) % (2 * math.pi)) - math.pi
		prevLookYaw = curYaw
		local yawRate = dYaw / math.max(safeDt, 1 / 240)
		smoothedYawVel += (yawRate - smoothedYawVel) * math.min(1, safeDt * 10)

		local strafeSpeed = currentVel:Dot(right)
		local speedNorm = math.clamp(currentVel.Magnitude / P.CruiseSpeed, 0, 1.5)
		local rawBankDeg = math.clamp(
			math.deg(math.atan2(currentVel.Magnitude * smoothedYawVel, 28)) * P.BankTurnGain
				- (strafeSpeed / P.CruiseSpeed) * P.BankStrafeGain,
			-P.MaxBankAngleDeg,
			P.MaxBankAngleDeg
		) * math.min(1, speedNorm)
		smoothedBankDeg += (rawBankDeg - smoothedBankDeg) * math.min(1, safeDt * 9.5)

		local aimHoriz = Vector3.new(currentVel.X, 0, currentVel.Z)
		local lookDir = (aimHoriz.Magnitude > 14 and not isDivingToLand) and aimHoriz.Unit or flatCamFwd
		local targetOri = CFrame.lookAt(Vector3.zero, lookDir) * CFrame.Angles(0, 0, math.rad(smoothedBankDeg))
		alignOri.Responsiveness = isBoosting and P.BoostOrientationResponsiveness or P.OrientationResponsiveness
		alignOri.CFrame = targetOri

		if (isDivingToLand or (isNaturalDive and currentVel.Magnitude >= L.FastDiveSpeedThreshold)) and now >= landCooldownUntil then
			refreshRayFilter()
			local castDir = currentVel.Unit * math.max(L.ImpactRaycastAhead, currentVel.Magnitude * safeDt * 3.2)
			local hit = workspace:Raycast(hrp.Position, castDir, rayParams)
			if not hit then
				hit = workspace:Raycast(hrp.Position, Vector3.new(0, -math.max(6.5, math.abs(currentVel.Y) * safeDt * 2.5), 0), rayParams)
			end
			if hit and hit.Normal.Y >= L.MinGroundNormalY then
				executeSuperheroLanding(hit)
				return
			end
		end

		local speed = currentVel.Magnitude
		local nextLoop = "Hover"
		local nextState = "Hover"
		local fovDelta = 0
		local speedBlur = 0

		if isDivingToLand or isNaturalDive then
			nextLoop = "Dive"
			nextState = "Dive"
			fovDelta = C.DiveFOV - C.BaseFOV
			speedBlur = 2.5
		elseif isBoosting then
			nextLoop = "BoostLoop"
			nextState = (boostCoilTimer > 0) and "BoostCoil" or "Boost"
			fovDelta = (boostCoilTimer > 0) and -3 or (C.BoostFOV - C.BaseFOV)
			speedBlur = (boostCoilTimer > 0) and 0 or 5.5
		elseif airBrakeTimer > 0 then
			nextLoop = "Hover"
			nextState = "AirBrake"
			fovDelta = -3
		elseif speed > 18 then
			if smoothedBankDeg > 13 then
				nextLoop = "BankLeft"
				nextState = "BankLeft"
			elseif smoothedBankDeg < -13 then
				nextLoop = "BankRight"
				nextState = "BankRight"
			else
				nextLoop = "Forward"
				nextState = "Cruise"
			end
			fovDelta = (C.CruiseFOV - C.BaseFOV) * math.clamp(speed / P.CruiseSpeed, 0, 1)
		end

		flightState = nextState
		setLoopTrack(nextLoop, isBoosting and 0.10 or 0.18)

		local highSpeed = speed > 44
		FlightVFXKit.SetRigState(vfxHandle, true, isBoosting and boostCoilTimer <= 0, highSpeed, speed)
		sendState(nextState, isBoosting and boostCoilTimer <= 0, highSpeed)

		if isBoosting and boostCoilTimer <= 0 then
			vfxHandle.afterimageAccum += safeDt
			if vfxHandle.afterimageAccum >= B.AfterimageInterval then
				vfxHandle.afterimageAccum = 0
				FlightVFXKit.SpawnAfterimage(character, FlightConfig.Palette.EnergyCyan)
			end
		else
			vfxHandle.afterimageAccum = 0
		end

		local camRollDeg = -smoothedBankDeg * 0.14
		FlightCameraFX.SetFlightTargets(fovDelta, camRollDeg, speedBlur)
		if isBoosting and boostCoilTimer <= 0 then
			FlightCameraFX.AddTrauma(0.06 * safeDt * 18)
		end

		local stateTextMap: { [string]: string } = {
			Takeoff = "TAKEOFF",
			Hover = "HOVER",
			Cruise = "CRUISE",
			BankLeft = "BANK LEFT",
			BankRight = "BANK RIGHT",
			BoostCoil = "CHARGING BOOST...",
			Boost = "SUPERSONIC BOOST",
			AirBrake = "AIR BRAKE",
			Dive = isDivingToLand and "METEOR SLAM!" or "METEOR DIVE",
		}
		hud.stateLabel.Text = stateTextMap[nextState] or "FLIGHT"
		hud.speedLabel.Text = string.format("%d ST/S", math.floor(speed + 0.5))
		hud.energyFill.Size = UDim2.fromScale(math.clamp(boostEnergy / B.MaxEnergy, 0, 1), 1)
		if isBoosting then
			hud.energyGlow.Color = FlightConfig.Palette.BoostViolet
		elseif nextState == "Dive" then
			hud.energyGlow.Color = FlightConfig.Palette.LandingAmber
		else
			hud.energyGlow.Color = FlightConfig.Palette.EnergyCyan
		end
	end))

	activeCleanup = function()
		for _, c in conns do
			c:Disconnect()
		end
		table.clear(conns)
		KeyframePlayer.SetPostStep(character, nil)
		KeyframePlayer.StopAll(character, 0.05)
		vfxHandle.destroy()
		if linVel.Parent then
			linVel:Destroy()
		end
		if alignOri.Parent then
			alignOri:Destroy()
		end
		if moverAtt.Parent then
			moverAtt:Destroy()
		end
		FlightCameraFX.SetFlightTargets(0, 0, 0)
	end
end

if localPlayer.Character then
	task.spawn(bindCharacter, localPlayer.Character)
end
localPlayer.CharacterAdded:Connect(bindCharacter)
localPlayer.CharacterRemoving:Connect(function()
	if activeCleanup then
		activeCleanup()
		activeCleanup = nil
	end
end)

flightRemote:FireServer("RequestSync")