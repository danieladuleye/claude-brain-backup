--!strict
-- Runtime layered VFX manager for Superhero Flight.
local ContentProvider = game:GetService("ContentProvider")
local Debris = game:GetService("Debris")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local FlightConfig = require(script.Parent:WaitForChild("FlightConfig"))
local FlightVFXPresets = require(script.Parent:WaitForChild("FlightVFXPresets"))

local FlightVFXKit = {}

local T = FlightConfig.Textures
local P = FlightConfig.Palette

local preloaded = false
local vfxFolder: Folder? = nil

export type RigVFXHandle = {
	character: Model,
	trails: { Trail },
	auraEmitter: ParticleEmitter?,
	boostEmitter: ParticleEmitter?,
	speedWindEmitter: ParticleEmitter?,
	attachments: { Attachment },
	boostActive: boolean,
	flightActive: boolean,
	afterimageAccum: number,
	destroy: () -> (),
}

local function getVFXFolder(): Folder
	if vfxFolder and vfxFolder.Parent then
		return vfxFolder
	end
	local existing = workspace:FindFirstChild("_FlightVFXRuntime")
	if existing and existing:IsA("Folder") then
		vfxFolder = existing
		return existing
	end
	local f = Instance.new("Folder")
	f.Name = "_FlightVFXRuntime"
	f.Parent = workspace
	vfxFolder = f
	return f
end

function FlightVFXKit.PreloadAll()
	if preloaded then
		return
	end
	preloaded = true
	local ids = {}
	for _, id in FlightConfig.Textures do
		table.insert(ids, id)
	end
	task.spawn(function()
		pcall(function()
			ContentProvider:PreloadAsync(ids)
		end)
	end)
end

local function createEmitterFromLayer(layer: FlightVFXPresets.EmitterLayer, parent: Instance, timeScale: number?): ParticleEmitter
	local em = Instance.new("ParticleEmitter")
	em.Name = layer.name
	em.Enabled = false
	em.Texture = layer.texture
	em.Color = layer.color
	em.Size = layer.size
	em.Transparency = layer.transparency
	em.Lifetime = layer.lifetime
	em.Speed = layer.speed
	em.SpreadAngle = layer.spreadAngle
	em.Drag = layer.drag or 0
	em.Acceleration = layer.acceleration or Vector3.zero
	em.RotSpeed = layer.rotSpeed or NumberRange.new(0, 0)
	em.Rotation = layer.rotation or NumberRange.new(0, 0)
	if layer.squash then
		em.Squash = layer.squash
	end
	em.LightEmission = layer.lightEmission
	em.LightInfluence = layer.lightInfluence
	em.Brightness = layer.brightness or 1
	em.Orientation = layer.orientation or Enum.ParticleOrientation.FacingCamera
	em.EmissionDirection = layer.emissionDirection or Enum.NormalId.Top
	if layer.flipbookLayout then
		em.FlipbookLayout = layer.flipbookLayout
		em.FlipbookMode = layer.flipbookMode or Enum.ParticleFlipbookMode.OneShot
		if layer.flipbookFramerate then
			em.FlipbookFramerate = layer.flipbookFramerate
		end
	end
	em.ZOffset = layer.zOffset or 0
	em.LockedToPart = layer.lockedToPart or false
	em.TimeScale = timeScale or 1
	em.Parent = parent
	return em
end

local function spawnCrater(pos: Vector3, normal: Vector3, radius: number, hitPart: BasePart?, hitMat: Enum.Material, timeScale: number?)
	local ts = timeScale or 1
	local folder = getVFXFolder()
	local craterModel = Instance.new("Folder")
	craterModel.Name = "LandingCrater"
	craterModel.Parent = folder

	local matColor = hitPart and hitPart.Color or Color3.fromRGB(142, 146, 154)
	local up = normal.Unit
	local ref = math.abs(up.Y) < 0.95 and Vector3.yAxis or Vector3.xAxis
	local right = ref:Cross(up).Unit
	local back = right:Cross(up).Unit
	local baseCF = CFrame.fromMatrix(pos, right, up, back)

	local stainPart = Instance.new("Part")
	stainPart.Name = "CraterStain"
	stainPart.Size = Vector3.new(radius * 2.1, 0.08, radius * 2.1)
	stainPart.CFrame = baseCF * CFrame.new(0, 0.04, 0)
	stainPart.Anchored = true
	stainPart.CanCollide = false
	stainPart.CanQuery = false
	stainPart.CanTouch = false
	stainPart.CastShadow = false
	stainPart.Transparency = 1
	stainPart.Parent = craterModel

	local decal = Instance.new("Decal")
	decal.Face = Enum.NormalId.Top
	decal.Texture = T.CraterStain
	decal.Color3 = Color3.fromRGB(38, 36, 34)
	decal.Transparency = 0.18
	decal.Parent = stainPart

	local rockCount = 12
	for i = 1, rockCount do
		local ang = (i / rockCount) * math.pi * 2 + (math.random() - 0.5) * 0.28
		local dist = radius * (0.68 + math.random() * 0.25)
		local rock = Instance.new("Part")
		rock.Name = "CraterSlab_" .. i
		local sx = 1.1 + math.random() * 1.1
		local sy = 0.45 + math.random() * 0.55
		local sz = 0.9 + math.random() * 0.9
		rock.Size = Vector3.new(sx, sy, sz)
		rock.Material = hitMat
		rock.Color = matColor:Lerp(Color3.fromRGB(70, 68, 66), 0.18)
		rock.Anchored = true
		rock.CanCollide = false
		rock.CanQuery = false
		rock.CanTouch = false
		rock.CastShadow = true
		local offset = CFrame.Angles(0, ang, 0) * CFrame.new(0, sy * 0.22, -dist)
		local tilt = CFrame.Angles(math.rad(-26 - math.random() * 20), math.rad((math.random() - 0.5) * 28), math.rad((math.random() - 0.5) * 18))
		rock.CFrame = baseCF * offset * tilt
		rock.Parent = craterModel
	end

	if ts >= 0.9 then
		task.delay(4.5, function()
			if not craterModel.Parent then
				return
			end
			TweenService:Create(decal, TweenInfo.new(1.2, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { Transparency = 1 }):Play()
			for _, child in craterModel:GetChildren() do
				if child:IsA("BasePart") and child ~= stainPart then
					TweenService:Create(child, TweenInfo.new(1.1, Enum.EasingStyle.Quad, Enum.EasingDirection.In), {
						CFrame = child.CFrame * CFrame.new(0, -1.6, 0),
						Transparency = 1,
					}):Play()
				end
			end
			Debris:AddItem(craterModel, 1.3)
		end)
	end
end

local function spawnYutaponDebris(pos: Vector3, normal: Vector3, count: number, hitPart: BasePart?, hitMat: Enum.Material, timeScale: number?)
	local ts = timeScale or 1
	local folder = getVFXFolder()
	local matColor = hitPart and hitPart.Color or Color3.fromRGB(142, 146, 154)
	local up = normal.Unit

	type Chunk = { part: BasePart, vel: Vector3, rotVel: Vector3, age: number, maxAge: number }
	local chunks: { Chunk } = {}

	for i = 1, count do
		local ang = (i / count) * math.pi * 2 + (math.random() - 0.5) * 0.5
		local horizSpeed = 16 + math.random() * 24
		local upSpeed = 24 + math.random() * 26
		local sz = 0.42 + math.random() * 0.72
		local p = Instance.new("Part")
		p.Name = "DebrisChunk"
		p.Size = Vector3.new(sz * (0.8 + math.random() * 0.5), sz * (0.65 + math.random() * 0.5), sz * (0.8 + math.random() * 0.5))
		p.Material = hitMat
		p.Color = matColor:Lerp(Color3.fromRGB(60, 58, 56), math.random() * 0.25)
		p.Anchored = true
		p.CanCollide = false
		p.CanQuery = false
		p.CanTouch = false
		p.CastShadow = false
		p.CFrame = CFrame.new(pos + up * (0.6 + math.random() * 0.8) + Vector3.new(math.cos(ang) * 1.6, 0, math.sin(ang) * 1.6))
			* CFrame.Angles(math.random() * 6, math.random() * 6, math.random() * 6)
		p.Parent = folder

		table.insert(chunks, {
			part = p,
			vel = Vector3.new(math.cos(ang) * horizSpeed, 0, math.sin(ang) * horizSpeed) + up * upSpeed,
			rotVel = Vector3.new((math.random() - 0.5) * 14, (math.random() - 0.5) * 14, (math.random() - 0.5) * 14),
			age = 0,
			maxAge = 1.05 + math.random() * 0.55,
		})
	end

	if not RunService:IsRunning() then
		local simStep = 0.16
		for _, c in chunks do
			c.vel *= (1 - 1.15 * simStep)
			c.vel += Vector3.new(0, -68 * simStep, 0)
			c.part.CFrame = CFrame.new(c.part.Position + c.vel * simStep) * c.part.CFrame.Rotation * CFrame.Angles(c.rotVel.X * simStep, c.rotVel.Y * simStep, c.rotVel.Z * simStep)
		end
		return
	end

	local conn: RBXScriptConnection
	conn = RunService.Heartbeat:Connect(function(dt: number)
		local sDt = math.min(dt, 1 / 20) * ts
		local alive = 0
		for _, c in chunks do
			if c.part.Parent then
				c.age += sDt
				if c.age >= c.maxAge then
					c.part:Destroy()
				else
					alive += 1
					local dragFactor = math.max(0.1, 1 - 1.15 * sDt)
					c.vel = c.vel * dragFactor + Vector3.new(0, -68 * sDt, 0)
					local nextPos = c.part.Position + c.vel * sDt
					if nextPos.Y < pos.Y + c.part.Size.Y * 0.4 then
						nextPos = Vector3.new(nextPos.X, pos.Y + c.part.Size.Y * 0.4, nextPos.Z)
						c.vel = Vector3.new(c.vel.X * 0.55, math.abs(c.vel.Y) * 0.25, c.vel.Z * 0.55)
					end
					c.part.CFrame = CFrame.new(nextPos)
						* c.part.CFrame.Rotation
						* CFrame.Angles(c.rotVel.X * sDt, c.rotVel.Y * sDt, c.rotVel.Z * sDt)
					if c.age > c.maxAge * 0.65 then
						c.part.Transparency = (c.age - c.maxAge * 0.65) / (c.maxAge * 0.35)
					end
				end
			end
		end
		if alive == 0 then
			conn:Disconnect()
		end
	end)
end

function FlightVFXKit.PlayBurst(
	burstName: string,
	position: Vector3,
	direction: Vector3?,
	groundNormal: Vector3?,
	hitPart: BasePart?,
	hitMat: Enum.Material?,
	timeScale: number?
): BasePart?
	local preset = FlightVFXPresets[burstName]
	if not preset then
		return nil
	end
	FlightVFXKit.PreloadAll()

	local ts = timeScale or 1
	local folder = getVFXFolder()

	local dir = (direction and direction.Magnitude > 1e-3) and direction.Unit or Vector3.new(0, 0, -1)
	local normal = (groundNormal and groundNormal.Magnitude > 1e-3) and groundNormal.Unit or Vector3.yAxis

	local anchor = Instance.new("Part")
	anchor.Name = "Burst_" .. burstName
	anchor.Size = Vector3.new(0.4, 0.4, 0.4)
	anchor.Transparency = 1
	anchor.Anchored = true
	anchor.CanCollide = false
	anchor.CanQuery = false
	anchor.CanTouch = false
	anchor.CastShadow = false
	anchor.CFrame = CFrame.new(position)
	anchor.Parent = folder

	local dirAtt = Instance.new("Attachment")
	dirAtt.Name = "VelocityAligned"
	dirAtt.WorldCFrame = CFrame.lookAt(position, position + dir)
	dirAtt.Parent = anchor

	if preset.pointLightColor and preset.pointLightBrightness then
		local light = Instance.new("PointLight")
		light.Color = preset.pointLightColor
		light.Range = preset.pointLightRange or 18
		light.Brightness = preset.pointLightBrightness
		light.Shadows = false
		light.Parent = anchor
		if ts >= 0.9 then
			TweenService:Create(light, TweenInfo.new(preset.pointLightDuration or 0.22, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
				Brightness = 0,
			}):Play()
		end
	end

	for _, layer in preset.layers do
		local parentObj: Instance = anchor
		if layer.alignToVelocity then
			parentObj = dirAtt
		elseif layer.yOffset and layer.yOffset ~= 0 then
			local att = Instance.new("Attachment")
			att.Name = "Att_" .. layer.name
			att.Position = normal * layer.yOffset
			att.Parent = anchor
			parentObj = att
		end
		local emitter = createEmitterFromLayer(layer, parentObj, ts)
		local emitDelay = (layer.delay or 0) / math.max(ts, 0.05)
		if emitDelay > 0 and RunService:IsRunning() then
			task.delay(emitDelay, function()
				if emitter.Parent then
					emitter:Emit(layer.emitCount)
				end
			end)
		else
			emitter:Emit(layer.emitCount)
		end
	end

	if preset.craterRadius then
		spawnCrater(position, normal, preset.craterRadius, hitPart, hitMat or Enum.Material.Concrete, ts)
	end
	if preset.debrisCount then
		spawnYutaponDebris(position, normal, preset.debrisCount, hitPart, hitMat or Enum.Material.Concrete, ts)
	end

	if ts >= 0.9 then
		Debris:AddItem(anchor, preset.lifetime + 0.4)
	end
	return anchor
end

function FlightVFXKit.SpawnAfterimage(character: Model, tint: Color3?)
	local folder = getVFXFolder()
	local ghost = Instance.new("Model")
	ghost.Name = "BoostAfterimage"

	local color = tint or P.EnergyCyan
	for _, child in character:GetChildren() do
		if child:IsA("BasePart") and child.Name ~= "HumanoidRootPart" and child.Transparency < 0.9 then
			local clone = Instance.new("Part")
			clone.Name = child.Name
			clone.Size = child.Size * 0.98
			clone.CFrame = child.CFrame
			clone.Material = Enum.Material.Neon
			clone.Color = color
			clone.Transparency = 0.62
			clone.Anchored = true
			clone.CanCollide = false
			clone.CanQuery = false
			clone.CanTouch = false
			clone.CastShadow = false
			clone.Parent = ghost
		end
	end
	ghost.Parent = folder

	for _, p in ghost:GetChildren() do
		if p:IsA("BasePart") then
			TweenService:Create(p, TweenInfo.new(0.24, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
				Transparency = 1,
				Size = p.Size * 0.85,
			}):Play()
		end
	end
	Debris:AddItem(ghost, 0.28)
end

function FlightVFXKit.AttachToCharacter(character: Model): RigVFXHandle
	FlightVFXKit.PreloadAll()

	local trails: { Trail } = {}
	local attachments: { Attachment } = {}
	local auraEmitter: ParticleEmitter? = nil
	local boostEmitter: ParticleEmitter? = nil
	local speedWindEmitter: ParticleEmitter? = nil

	local function makeTrail(partName: string, halfWidth: number, lifetime: number, colorSeq: ColorSequence)
		local part = character:FindFirstChild(partName)
		if not part or not part:IsA("BasePart") then
			return
		end
		local a0 = Instance.new("Attachment")
		a0.Name = "FlightTrailA0"
		a0.Position = Vector3.new(0, halfWidth, 0)
		a0.Parent = part

		local a1 = Instance.new("Attachment")
		a1.Name = "FlightTrailA1"
		a1.Position = Vector3.new(0, -halfWidth, 0)
		a1.Parent = part

		local tr = Instance.new("Trail")
		tr.Name = "FlightRibbon_" .. partName
		tr.Attachment0 = a0
		tr.Attachment1 = a1
		tr.Texture = T.BeamFlow
		tr.TextureMode = Enum.TextureMode.Stretch
		tr.Color = colorSeq
		tr.Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.22),
			NumberSequenceKeypoint.new(0.65, 0.62),
			NumberSequenceKeypoint.new(1, 1),
		})
		tr.WidthScale = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 1),
			NumberSequenceKeypoint.new(1, 0.05),
		})
		tr.Lifetime = lifetime
		tr.MinLength = 0.08
		tr.FaceCamera = true
		tr.LightEmission = 0.85
		tr.LightInfluence = 0
		tr.Enabled = false
		tr.Parent = part

		table.insert(attachments, a0)
		table.insert(attachments, a1)
		table.insert(trails, tr)
	end

	local handColor = ColorSequence.new({
		ColorSequenceKeypoint.new(0, P.CoreWhite),
		ColorSequenceKeypoint.new(0.35, P.EnergyCyan),
		ColorSequenceKeypoint.new(1, P.EnergyBlue),
	})
	local footColor = ColorSequence.new({
		ColorSequenceKeypoint.new(0, P.EnergyCyan),
		ColorSequenceKeypoint.new(0.5, P.BoostViolet),
		ColorSequenceKeypoint.new(1, P.EnergyBlue),
	})

	makeTrail("RightHand", 0.24, 0.34, handColor)
	makeTrail("LeftHand", 0.24, 0.34, handColor)
	makeTrail("RightFoot", 0.22, 0.30, footColor)
	makeTrail("LeftFoot", 0.22, 0.30, footColor)

	local torso = (character:FindFirstChild("UpperTorso") or character:FindFirstChild("HumanoidRootPart")) :: BasePart?
	if torso then
		local auraAtt = Instance.new("Attachment")
		auraAtt.Name = "FlightAuraAtt"
		auraAtt.Parent = torso
		table.insert(attachments, auraAtt)

		local aura = Instance.new("ParticleEmitter")
		aura.Name = "FlightAuraMotes"
		aura.Enabled = false
		aura.Texture = T.Dot
		aura.Color = ColorSequence.new({
			ColorSequenceKeypoint.new(0, P.CoreWhite),
			ColorSequenceKeypoint.new(0.5, P.EnergyCyan),
			ColorSequenceKeypoint.new(1, P.EnergyBlue),
		})
		aura.Size = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.22),
			NumberSequenceKeypoint.new(0.5, 0.14),
			NumberSequenceKeypoint.new(1, 0),
		})
		aura.Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.2),
			NumberSequenceKeypoint.new(0.7, 0.5),
			NumberSequenceKeypoint.new(1, 1),
		})
		aura.Lifetime = NumberRange.new(0.35, 0.65)
		aura.Rate = 16
		aura.Speed = NumberRange.new(2, 6)
		aura.SpreadAngle = Vector2.new(180, 180)
		aura.LightEmission = 0.85
		aura.LightInfluence = 0
		aura.Parent = auraAtt
		auraEmitter = aura

		local boost = Instance.new("ParticleEmitter")
		boost.Name = "FlightBoostStreaks"
		boost.Enabled = false
		boost.Texture = T.DiamondSpark
		boost.Color = ColorSequence.new({
			ColorSequenceKeypoint.new(0, P.CoreWhite),
			ColorSequenceKeypoint.new(0.35, P.EnergyCyan),
			ColorSequenceKeypoint.new(0.75, P.BoostViolet),
			ColorSequenceKeypoint.new(1, P.BoostGold),
		})
		boost.Size = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.36),
			NumberSequenceKeypoint.new(0.5, 0.22),
			NumberSequenceKeypoint.new(1, 0.04),
		})
		boost.Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0),
			NumberSequenceKeypoint.new(0.7, 0.35),
			NumberSequenceKeypoint.new(1, 1),
		})
		boost.Lifetime = NumberRange.new(0.18, 0.32)
		boost.Rate = 55
		boost.Speed = NumberRange.new(24, 48)
		boost.SpreadAngle = Vector2.new(24, 24)
		boost.EmissionDirection = Enum.NormalId.Back
		boost.Orientation = Enum.ParticleOrientation.VelocityParallel
		boost.Squash = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 2.4),
			NumberSequenceKeypoint.new(1, 0.6),
		})
		boost.LightEmission = 0.92
		boost.LightInfluence = 0
		boost.Brightness = 2.0
		boost.Parent = auraAtt
		boostEmitter = boost

		-- Continuous speed-scaled wind-slipstream streaks that intensify smoothly as velocity rises
		local wind = Instance.new("ParticleEmitter")
		wind.Name = "FlightSpeedWind"
		wind.Enabled = false
		wind.Texture = T.WindSwirl
		wind.Color = ColorSequence.new({
			ColorSequenceKeypoint.new(0, P.CoreWhite),
			ColorSequenceKeypoint.new(0.55, P.EnergyCyan),
			ColorSequenceKeypoint.new(1, P.EnergyBlue),
		})
		wind.Size = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.55),
			NumberSequenceKeypoint.new(0.45, 1.35),
			NumberSequenceKeypoint.new(1, 0.2),
		})
		wind.Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.52),
			NumberSequenceKeypoint.new(0.6, 0.72),
			NumberSequenceKeypoint.new(1, 1),
		})
		wind.Lifetime = NumberRange.new(0.22, 0.42)
		wind.Rate = 0
		wind.Speed = NumberRange.new(10, 22)
		wind.SpreadAngle = Vector2.new(32, 32)
		wind.EmissionDirection = Enum.NormalId.Back
		wind.RotSpeed = NumberRange.new(-160, 160)
		wind.Rotation = NumberRange.new(0, 360)
		wind.LightEmission = 0.25
		wind.LightInfluence = 0.15
		wind.Parent = auraAtt
		speedWindEmitter = wind
	end

	local handle: RigVFXHandle = {
		character = character,
		trails = trails,
		auraEmitter = auraEmitter,
		boostEmitter = boostEmitter,
		speedWindEmitter = speedWindEmitter,
		attachments = attachments,
		boostActive = false,
		flightActive = false,
		afterimageAccum = 0,
		destroy = function()
			for _, tr in trails do
				if tr.Parent then
					tr:Destroy()
				end
			end
			for _, att in attachments do
				if att.Parent then
					att:Destroy()
				end
			end
			table.clear(trails)
			table.clear(attachments)
		end,
	}

	return handle
end

function FlightVFXKit.SetRigState(handle: RigVFXHandle, isFlying: boolean, isBoosting: boolean, isHighSpeed: boolean, currentSpeed: number?)
	local speed = currentSpeed or (isBoosting and FlightConfig.Physics.BoostSpeed or (isHighSpeed and FlightConfig.Physics.CruiseSpeed or 0))
	local speedRatio = math.clamp((speed - 16) / math.max(1, FlightConfig.Physics.BoostSpeed - 16), 0, 1)
	local showTrails = isFlying and (isBoosting or isHighSpeed or speed > 28)

	for _, tr in handle.trails do
		if tr.Parent then
			if showTrails and not tr.Enabled then
				tr:Clear()
				tr.Enabled = true
			elseif not showTrails and tr.Enabled then
				tr.Enabled = false
			end
			tr.Lifetime = 0.16 + speedRatio * 0.34
			tr.Brightness = 1.0 + speedRatio * 1.15
		end
	end

	if handle.auraEmitter and handle.auraEmitter.Parent then
		handle.auraEmitter.Enabled = isFlying
		handle.auraEmitter.Rate = isFlying and (10 + math.floor(speedRatio * 34)) or 0
		handle.auraEmitter.Speed = NumberRange.new(2 + speedRatio * 14, 5 + speedRatio * 24)
	end
	if handle.speedWindEmitter and handle.speedWindEmitter.Parent then
		local windOn = isFlying and speed > 26
		handle.speedWindEmitter.Enabled = windOn
		handle.speedWindEmitter.Rate = windOn and (6 + math.floor(speedRatio * 32)) or 0
		handle.speedWindEmitter.Speed = NumberRange.new(12 + speedRatio * 34, 20 + speedRatio * 52)
	end
	if handle.boostEmitter and handle.boostEmitter.Parent then
		local streaksOn = isFlying and (isBoosting or speedRatio > 0.32)
		handle.boostEmitter.Enabled = streaksOn
		handle.boostEmitter.Rate = streaksOn and (isBoosting and 72 or math.floor(speedRatio * 36)) or 0
		handle.boostEmitter.Speed = NumberRange.new(18 + speedRatio * 42, 32 + speedRatio * 68)
	end

	handle.flightActive = isFlying
	handle.boostActive = isBoosting
end

return FlightVFXKit