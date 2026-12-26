--!strict
-- V3 Client-Side Showcase & Interactive Two-Way Sparring Partner Driver (StarterPlayerScripts).
-- Features:
--   - Equips Blender-sculpted 10oz Boxing Gloves & 2D Hand-Drawn Boxing Clothing (Male Muscular + Trunks on Showcase/Sparring, Female Sports Bra + Trunks on StudioPreviewRig!)
--   - ShowcaseBoxer cycles all V3 readable boxing combos & defense
--   - SparringPartner reacts with exact strike-specific Receiving animations (Recv_JabHead, Recv_CrossHeavy, Recv_HookLeft,
--     Recv_Uppercut, Recv_LiverShot, Recv_GuardBlock, Recv_GuardBreak, Floor-Flush KnockdownKO -> KnockdownDowned) + Sakurai hitshake
--   - Toggleable Spar Test mode (P key or HUD button): SparringPartner throws real telegraphed punches AT the player to test receiving anims!

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local localPlayer = Players.LocalPlayer
local suiteFolder = ReplicatedStorage:WaitForChild("BoxingSuite")
local animsFolder = ReplicatedStorage:WaitForChild("BoxingAnims")
local BoxingLoader = require(suiteFolder:WaitForChild("BoxingLoader"))
local BoxingGloves = require(suiteFolder:WaitForChild("BoxingGloves"))
local BoxingClothing = require(suiteFolder:WaitForChild("BoxingClothing"))

local arena = workspace:WaitForChild("BoxingArena", 15)
if not arena then return end

BoxingLoader.Prewarm(animsFolder)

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

local function takeClientOwnership(templateName: string, defaultGlove: string, theme: BoxingClothing.CornerTheme, attire: BoxingClothing.AttireMode): (Model?, Animator?)
	local template = arena:WaitForChild(templateName, 10)
	if not template or not template:IsA("Model") then return nil, nil end

	local gloveStyle = template:GetAttribute("GloveStyle")
	local resolvedStyle = if typeof(gloveStyle) == "string" then gloveStyle else defaultGlove

	local localRig = template:Clone()
	localRig.Name = templateName .. "_Local"
	template:Destroy()

	local hum = localRig:FindFirstChildOfClass("Humanoid")
	local hrp = localRig:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not hum or not hrp then localRig:Destroy(); return nil, nil end

	for _, d in localRig:GetDescendants() do
		if d:IsA("BasePart") then
			d.Anchored = (d == hrp)
			d.CanCollide = (d == hrp)
		end
	end

	local animator = hum:FindFirstChildOfClass("Animator")
	if not animator then
		animator = Instance.new("Animator")
		animator.Parent = hum
	end

	BoxingClothing.Apply(localRig, theme, attire, nil)
	BoxingGloves.Attach(localRig, resolvedStyle)
	localRig.Parent = arena
	return localRig, animator
end

-- Dress StudioPreviewRig live in Female Sports Bra + Red Trunks + Black Blender gloves so both 2D outfits are visible immediately!
task.spawn(function()
	local prev = arena:FindFirstChild("StudioPreviewRig")
	if prev and prev:IsA("Model") then
		BoxingClothing.Apply(prev, "Red", "Female", nil)
		BoxingGloves.Attach(prev, "Black")
	end
end)

-- 1. Showcase Boxer (Red Corner, Male Muscular + Red Satin Trunks): V3 Readable Repertoire
task.spawn(function()
	local rig, animator = takeClientOwnership("ShowcaseBoxer", "Red", "Red", "Male")
	if not rig or not animator then return end

	local tracks = BoxingLoader.LoadAll(animator, animsFolder, 3.0)
	if tracks.BoxingIdle then tracks.BoxingIdle:Play(0.15, 1, 1) end

	local routine: { { clip: string, hold: number?, pause: number } } = {
		{ clip = "GloveTapTaunt", pause = 0.65 },
		{ clip = "Jab", pause = 0.16 },
		{ clip = "Cross", pause = 0.45 },
		{ clip = "SlipLeft", pause = 0.10 },
		{ clip = "LeadHook", pause = 0.50 },
		{ clip = "BobAndWeave", pause = 0.12 },
		{ clip = "RearUppercut", pause = 0.60 },
		{ clip = "OverhandRight", pause = 0.70 },
		{ clip = "Combo_1232", pause = 0.85 },
		{ clip = "HighGuard", hold = 1.15, pause = 0.35 },
		{ clip = "SlipRight", pause = 0.10 },
		{ clip = "Combo_PeekABoo", pause = 0.85 },
		{ clip = "LiverHook", pause = 0.75 },
	}

	while rig.Parent do
		for _, step in routine do
			if not rig.Parent then break end
			local tr = tracks[step.clip]
			if tr then
				tr:Play(0.08, 1, 1)
				if step.hold then
					task.wait(step.hold)
					tr:Stop(0.12)
				else
					task.wait(math.max(tr.Length - 0.05, 0.25))
				end
			end
			task.wait(step.pause)
		end
	end
	for _, tr in tracks do tr:Destroy() end
end)

-- 2. Sparring Partner (Blue Corner): Strike-Specific Victim Reactions + Hitshake + Attack-Back Receive Test Mode!
task.spawn(function()
	local rig, animator = takeClientOwnership("SparringPartner", "Blue", "Blue", "Male")
	if not rig or not animator then return end

	local hrp = rig:FindFirstChild("HumanoidRootPart") :: BasePart?
	if not hrp then return end

	local basePos = hrp.Position
	local tracks = BoxingLoader.LoadAll(animator, animsFolder, 3.0)
	if tracks.BoxingIdle then tracks.BoxingIdle:Play(0.15, 1, 1) end

	local hitCount = 0
	local koLocked = false
	local reactGen = 0
	local hitshakeEnd = 0
	local sparAttackActive = false
	local attackBusy = false

	-- Map each landed player punch to its exact Receiving-Side victim clip!
	local RECV_BY_HIT: { [string]: string } = {
		Jab = "Recv_JabHead",
		Cross = "Recv_CrossHeavy",
		LeadHook = "Recv_HookLeft",
		Uppercut = "Recv_Uppercut",
		Liver = "Recv_LiverShot",
		FinisherCross = "Recv_GuardBreak",
		FinisherHook = "Recv_HookLeft",
	}

	local function stopActiveReactions()
		for _, rn in { "HighGuard", "Recv_GuardBlock", "Recv_JabHead", "Recv_CrossHeavy", "Recv_HookLeft", "Recv_Uppercut", "Recv_LiverShot", "Recv_GuardBreak" } do
			if tracks[rn] and tracks[rn]:IsPlaying() then tracks[rn]:Stop(0.04) end
		end
	end

	local hitConn = sparringHitEvent.Event:Connect(function(hitTag: string, isHeavy: boolean)
		if koLocked or not rig.Parent then return end
		reactGen += 1
		local myGen = reactGen
		hitCount += 1

		-- Sakurai high-frequency 0.06-stud hitshake during hitstop!
		hitshakeEnd = os.clock() + (if isHeavy then 0.075 else 0.045)

		local isFinisher = (hitTag == "FinisherCross" or hitTag == "FinisherHook")
		if (isFinisher and hitCount >= 2) or hitCount >= 5 then
			-- Floor-Flush Supine KnockdownKO -> seamless KnockdownDowned loop -> athletic recovery!
			hitCount = 0
			koLocked = true
			stopActiveReactions()
			if tracks.KnockdownKO then
				tracks.KnockdownKO:Play(0.05, 1, 1)
				tracks.KnockdownKO:ApplyCatchUpHitstop(0.060, 0.12)
				local koLen = math.max(tracks.KnockdownKO.Length, 1.20)
				task.delay(koLen - 0.06, function()
					if rig.Parent and koLocked and tracks.KnockdownDowned then
						tracks.KnockdownDowned:Play(0.06, 1, 1)
					end
				end)
				task.delay(koLen + 1.80, function()
					if not rig.Parent then return end
					if tracks.KnockdownDowned then tracks.KnockdownDowned:Stop(0.28) end
					tracks.KnockdownKO:Stop(0.28)
					koLocked = false
				end)
			else
				koLocked = false
			end
		elseif hitCount == 2 and not isHeavy and tracks.HighGuard and tracks.Recv_GuardBlock then
			-- Shell block + RK4 Recv_GuardBlock recoil!
			tracks.HighGuard:Play(0.04, 1, 1)
			tracks.Recv_GuardBlock:Play(0.03, 1, 1)
			task.delay(0.45, function()
				if reactGen == myGen and tracks.HighGuard and tracks.HighGuard:IsPlaying() then
					tracks.HighGuard:Stop(0.12)
				end
			end)
		else
			stopActiveReactions()
			local clipName = RECV_BY_HIT[hitTag] or "Recv_CrossHeavy"
			local tr = tracks[clipName] or tracks.Recv_CrossHeavy
			if tr then
				tr:Play(0.04, 1, 1)
				tr:ApplyCatchUpHitstop(if isHeavy then 0.064 else 0.036, 0.12)
			end
		end
	end)

	-- Wire attack HitStart signals so SparringPartner punches the player when Spar Test Mode is ON!
	local atkConns: { RBXScriptConnection } = {}
	for _, atkName in { "Jab", "Cross", "LeadHook", "LiverHook", "RearUppercut", "OverhandRight" } do
		local tr = tracks[atkName]
		if tr then
			table.insert(atkConns, tr:GetMarkerReachedSignal("HitStart"):Connect(function(val: string)
				if not sparAttackActive or koLocked then return end
				local char = localPlayer.Character
				local pRoot = if char then char:FindFirstChild("HumanoidRootPart") :: BasePart? else nil
				if pRoot and (pRoot.Position - hrp.Position).Magnitude <= 9.2 then
					playerHitEvent:Fire(if val ~= "" then val else atkName)
				end
			end))
		end
	end

	local sparConn = sparModeEvent.Event:Connect(function(enabled: boolean)
		sparAttackActive = enabled
	end)

	-- Sparring attack loop when Spar Test Mode is toggled ON (P key / HUD button)
	task.spawn(function()
		local sparMoves = { "Jab", "Cross", "LeadHook", "LiverHook", "RearUppercut", "OverhandRight" }
		local idx = 0
		while rig.Parent do
			if sparAttackActive and not koLocked and not attackBusy then
				local char = localPlayer.Character
				local pRoot = if char then char:FindFirstChild("HumanoidRootPart") :: BasePart? else nil
				if pRoot and (pRoot.Position - hrp.Position).Magnitude <= 10.5 then
					attackBusy = true
					idx = (idx % #sparMoves) + 1
					local tr = tracks[sparMoves[idx]]
					if tr then
						tr:Play(0.07, 1, 1)
						task.wait(math.max(tr.Length, 0.45) + 0.85)
					end
					attackBusy = false
				end
			end
			task.wait(0.25)
		end
	end)

	-- Track player orientation cleanly + apply visual 0.06-stud Hitshake strictly around basePos
	local turnConn = RunService.Heartbeat:Connect(function(dt: number)
		if not rig.Parent or koLocked then return end
		local char = localPlayer.Character
		local pRoot = if char then char:FindFirstChild("HumanoidRootPart") :: BasePart? else nil
		local targetCF = hrp.CFrame
		if pRoot then
			local flat = Vector3.new(pRoot.Position.X - basePos.X, 0, pRoot.Position.Z - basePos.Z)
			if flat.Magnitude > 1.2 and flat.Magnitude < 24 then
				targetCF = CFrame.lookAt(basePos, basePos + flat)
				targetCF = CFrame.new(basePos) * hrp.CFrame.Rotation:Lerp(targetCF.Rotation, math.clamp(dt * 6.5, 0, 1))
			else
				targetCF = CFrame.new(basePos) * hrp.CFrame.Rotation
			end
		end
		if os.clock() < hitshakeEnd then
			local j = Vector3.new((math.random() - 0.5) * 0.12, (math.random() - 0.5) * 0.06, (math.random() - 0.5) * 0.12)
			hrp.CFrame = targetCF * CFrame.new(j)
		else
			hrp.CFrame = targetCF
		end
	end)

	rig.Destroying:Once(function()
		hitConn:Disconnect(); sparConn:Disconnect(); turnConn:Disconnect()
		for _, c in atkConns do c:Disconnect() end
		for _, tr in tracks do tr:Destroy() end
	end)
end)