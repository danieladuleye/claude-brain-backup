--!strict
-- Rock-solid R15 Animation Loader & Track Controller for BoxingSuite.
-- Resolution order per KeyframeSequence:
--   1) Published `AssetId` attribute ("rbxassetid://...") if configured
--   2) AnimationClipProvider:RegisterAnimationClip(ks) (bare session hash ID, works natively in Play Solo & Edit)
--   3) KeyframeSequenceProvider:RegisterKeyframeSequence(ks) fallback
--   4) Automatic 60Hz PreSimulation KeyframeSequence fallback (only if native LoadAnimation fails to decode)
-- Keeps Animation carrier instances pinned at module scope so Roblox's streamer never drops them mid-load.

local AnimationClipProvider = game:GetService("AnimationClipProvider")
local KeyframeSequenceProvider = game:GetService("KeyframeSequenceProvider")
local RunService = game:GetService("RunService")

local BoxingLoader = {}

export type BoxingTrack = {
	Name: string,
	Mode: "Native" | "Fallback",
	Priority: Enum.AnimationPriority,
	Looped: boolean,
	Length: number,
	NativeTrack: AnimationTrack?,
	Play: (self: BoxingTrack, fadeTime: number?, weight: number?, speed: number?) -> (),
	Stop: (self: BoxingTrack, fadeTime: number?) -> (),
	AdjustSpeed: (self: BoxingTrack, speed: number) -> (),
	AdjustWeight: (self: BoxingTrack, weight: number, fadeTime: number?) -> (),
	GetMarkerReachedSignal: (self: BoxingTrack, markerName: string) -> RBXScriptSignal,
	IsPlaying: (self: BoxingTrack) -> boolean,
	GetTimePosition: (self: BoxingTrack) -> number,
	SetTimePosition: (self: BoxingTrack, t: number) -> (),
	ApplyCatchUpHitstop: (self: BoxingTrack, freezeDuration: number, slowScale: number?) -> (),
	Destroy: (self: BoxingTrack) -> (),
}

-- Module-scope caches prevent GC of Animation carriers while Roblox streams local clip hashes.
local carrierBySeq: { [KeyframeSequence]: Animation } = {}
local idBySeq: { [KeyframeSequence]: string } = {}

type FallbackFrame = {
	time: number,
	poses: { [string]: { cf: CFrame, w: number } },
	markers: { { name: string, value: string } },
}

type FallbackClipData = {
	duration: number,
	frames: { FallbackFrame },
}

local parsedCache: { [KeyframeSequence]: FallbackClipData } = {}

local function parseKeyframeSequence(ks: KeyframeSequence): FallbackClipData
	local cached = parsedCache[ks]
	if cached then
		return cached
	end

	local frames: { FallbackFrame } = {}
	local maxTime = 0
	for _, child in ks:GetChildren() do
		if child:IsA("Keyframe") then
			local poses: { [string]: { cf: CFrame, w: number } } = {}
			local markers: { { name: string, value: string } } = {}
			for _, desc in child:GetDescendants() do
				if desc:IsA("Pose") then
					if desc.Name ~= "HumanoidRootPart" then
						poses[desc.Name] = { cf = desc.CFrame, w = desc.Weight }
					end
				elseif desc:IsA("KeyframeMarker") then
					table.insert(markers, { name = desc.Name, value = desc.Value })
				end
			end
			if child.Time > maxTime then
				maxTime = child.Time
			end
			table.insert(frames, {
				time = child.Time,
				poses = poses,
				markers = markers,
			})
		end
	end

	table.sort(frames, function(a, b)
		return a.time < b.time
	end)

	local data: FallbackClipData = {
		duration = math.max(maxTime, 1 / 60),
		frames = frames,
	}
	parsedCache[ks] = data
	return data
end

-- Registers a KeyframeSequence once and returns its cached Animation carrier + resolved AnimationId.
function BoxingLoader.Register(ks: KeyframeSequence): (Animation?, string?)
	local existingAnim = carrierBySeq[ks]
	if existingAnim then
		return existingAnim, idBySeq[ks]
	end

	local resolvedId: string? = nil
	local attrId = ks:GetAttribute("AssetId")
	if typeof(attrId) == "string" and attrId ~= "" and string.find(attrId, "rbxassetid://", 1, true) then
		resolvedId = attrId
	end

	if not resolvedId then
		local ok, id = pcall(function()
			return AnimationClipProvider:RegisterAnimationClip(ks)
		end)
		if ok and typeof(id) == "string" and id ~= "" then
			resolvedId = id
		end
	end

	if not resolvedId then
		local ok, id = pcall(function()
			return KeyframeSequenceProvider:RegisterKeyframeSequence(ks)
		end)
		if ok and typeof(id) == "string" and id ~= "" then
			resolvedId = id
		end
	end

	if not resolvedId then
		return nil, nil
	end

	local anim = Instance.new("Animation")
	anim.Name = ks.Name .. "_Carrier"
	anim.AnimationId = resolvedId
	carrierBySeq[ks] = anim
	idBySeq[ks] = resolvedId
	return anim, resolvedId
end

-- Pre-registers every KeyframeSequence inside a folder upfront.
function BoxingLoader.Prewarm(folder: Instance)
	for _, child in folder:GetChildren() do
		if child:IsA("KeyframeSequence") then
			BoxingLoader.Register(child)
		end
	end
end

-- Fallback PreSimulation mixer per character (only created if native LoadAnimation fails to decode).
type FallbackSlot = {
	clip: FallbackClipData,
	priorityRank: number,
	looped: boolean,
	playing: boolean,
	timePos: number,
	speed: number,
	weight: number,
	targetWeight: number,
	fadeRate: number,
	markerEvents: { [string]: BindableEvent },
}

type FallbackMixer = {
	joints: { [string]: Instance },
	slots: { FallbackSlot },
	conn: RBXScriptConnection,
}

local PRIORITY_RANK: { [Enum.AnimationPriority]: number } = {
	[Enum.AnimationPriority.Core] = 0,
	[Enum.AnimationPriority.Idle] = 1,
	[Enum.AnimationPriority.Movement] = 2,
	[Enum.AnimationPriority.Action] = 3,
	[Enum.AnimationPriority.Action2] = 4,
	[Enum.AnimationPriority.Action3] = 5,
	[Enum.AnimationPriority.Action4] = 6,
}

local mixersByAnimator: { [Animator]: FallbackMixer } = {}

local function collectRigJoints(animator: Animator): { [string]: Instance }
	local joints: { [string]: Instance } = {}
	local hum = animator.Parent
	local char = if hum then hum.Parent else nil
	if not char then
		return joints
	end
	for _, desc in char:GetDescendants() do
		if desc:IsA("Motor6D") and desc.Part1 then
			joints[desc.Part1.Name] = desc
		elseif desc:IsA("AnimationConstraint") and desc.Attachment1 and desc.Attachment1.Parent then
			joints[desc.Attachment1.Parent.Name] = desc
		end
	end
	return joints
end

local function sampleFallbackFrame(clip: FallbackClipData, t: number): { [string]: { cf: CFrame, w: number } }
	local frames = clip.frames
	local n = #frames
	if n == 0 then
		return {}
	elseif n == 1 or t <= frames[1].time then
		return frames[1].poses
	elseif t >= frames[n].time then
		return frames[n].poses
	end

	-- Binary search for surrounding frames
	local lo, hi = 1, n
	while lo + 1 < hi do
		local mid = math.floor((lo + hi) * 0.5)
		if frames[mid].time <= t then
			lo = mid
		else
			hi = mid
		end
	end

	local f0 = frames[lo]
	local f1 = frames[hi]
	local span = math.max(f1.time - f0.time, 1e-5)
	local alpha = math.clamp((t - f0.time) / span, 0, 1)

	local out: { [string]: { cf: CFrame, w: number } } = {}
	for jointName, p0 in f0.poses do
		local p1 = f1.poses[jointName]
		if p1 then
			out[jointName] = {
				cf = p0.cf:Lerp(p1.cf, alpha),
				w = p0.w + (p1.w - p0.w) * alpha,
			}
		else
			out[jointName] = p0
		end
	end
	return out
end

local function fireFallbackMarkers(slot: FallbackSlot, prevT: number, currT: number)
	if currT < prevT then
		return
	end
	for _, frame in slot.clip.frames do
		if frame.time > prevT and frame.time <= currT then
			for _, m in frame.markers do
				local ev = slot.markerEvents[m.name]
				if ev then
					ev:Fire(m.value)
				end
			end
		end
	end
end

local function getOrCreateMixer(animator: Animator): FallbackMixer
	local existing = mixersByAnimator[animator]
	if existing then
		return existing
	end

	local mixer: FallbackMixer = {
		joints = collectRigJoints(animator),
		slots = {},
		conn = nil :: any,
	}

	mixer.conn = RunService.PreSimulation:Connect(function(dt: number)
		if not animator.Parent then
			mixer.conn:Disconnect()
			mixersByAnimator[animator] = nil
			return
		end

		local anyActive = false
		for _, slot in mixer.slots do
			if slot.playing or slot.weight > 0.001 then
				anyActive = true
				local prevT = slot.timePos
				if slot.playing then
					slot.timePos += dt * slot.speed
					if slot.timePos >= slot.clip.duration then
						if slot.looped then
							fireFallbackMarkers(slot, prevT, slot.clip.duration)
							slot.timePos %= slot.clip.duration
							fireFallbackMarkers(slot, -1e-4, slot.timePos)
						else
							fireFallbackMarkers(slot, prevT, slot.clip.duration)
							slot.timePos = slot.clip.duration
							slot.playing = false
							slot.targetWeight = 0
						end
					else
						fireFallbackMarkers(slot, prevT, slot.timePos)
					end
				end
				if slot.weight < slot.targetWeight then
					slot.weight = math.min(slot.targetWeight, slot.weight + dt * slot.fadeRate)
				elseif slot.weight > slot.targetWeight then
					slot.weight = math.max(slot.targetWeight, slot.weight - dt * slot.fadeRate)
				end
			end
		end

		if not anyActive then
			return
		end

		-- Blend active slots in priority order (higher priority overrides lower cleanly per joint weight)
		table.sort(mixer.slots, function(a, b)
			return a.priorityRank < b.priorityRank
		end)

		local blended: { [string]: CFrame } = {}
		for _, slot in mixer.slots do
			if slot.weight > 0.001 then
				local poses = sampleFallbackFrame(slot.clip, slot.timePos)
				for jName, p in poses do
					local w = p.w * slot.weight
					if w > 0.001 then
						local prev = blended[jName]
						if prev then
							blended[jName] = prev:Lerp(p.cf, math.clamp(w, 0, 1))
						else
							blended[jName] = CFrame.identity:Lerp(p.cf, math.clamp(w, 0, 1))
						end
					end
				end
			end
		end

		for jName, cf in blended do
			local joint = mixer.joints[jName]
			if joint then
				if joint:IsA("Motor6D") then
					joint.Transform = cf
				elseif joint:IsA("AnimationConstraint") then
					(joint :: any).Transform = cf
				end
			end
		end
	end)

	mixersByAnimator[animator] = mixer
	return mixer
end

local function wrapNativeTrack(ks: KeyframeSequence, native: AnimationTrack): BoxingTrack
	local hitstopGen = 0
	local baseSpeed = 1

	local wrapper: BoxingTrack = {
		Name = ks.Name,
		Mode = "Native",
		Priority = ks.Priority,
		Looped = ks.Loop,
		Length = native.Length,
		NativeTrack = native,
		Play = function(self, fadeTime, weight, speed)
			hitstopGen += 1
			baseSpeed = speed or 1
			native.Priority = self.Priority
			native.Looped = self.Looped
			native:Play(fadeTime or 0.08, weight or 1, baseSpeed)
		end,
		Stop = function(_, fadeTime)
			hitstopGen += 1
			native:Stop(fadeTime or 0.08)
		end,
		AdjustSpeed = function(_, speed)
			baseSpeed = speed
			native:AdjustSpeed(speed)
		end,
		AdjustWeight = function(_, weight, fadeTime)
			native:AdjustWeight(weight, fadeTime or 0.08)
		end,
		GetMarkerReachedSignal = function(_, markerName)
			return native:GetMarkerReachedSignal(markerName)
		end,
		IsPlaying = function(_)
			return native.IsPlaying
		end,
		GetTimePosition = function(_)
			return native.TimePosition
		end,
		SetTimePosition = function(_, t)
			native.TimePosition = t
		end,
		ApplyCatchUpHitstop = function(_, freezeDuration, slowScaleOpt)
			if not native.IsPlaying then
				return
			end
			hitstopGen += 1
			local myGen = hitstopGen
			local slow = math.clamp(slowScaleOpt or 0.12, 0.02, 0.50)
			local catchUp = 2.0 - slow
			local dur = math.max(freezeDuration, 0.016)
			local savedSpeed = baseSpeed

			native:AdjustSpeed(savedSpeed * slow)
			task.delay(dur, function()
				if hitstopGen ~= myGen or not native.IsPlaying then
					return
				end
				native:AdjustSpeed(savedSpeed * catchUp)
				task.delay(dur, function()
					if hitstopGen ~= myGen or not native.IsPlaying then
						return
					end
					native:AdjustSpeed(savedSpeed)
				end)
			end)
		end,
		Destroy = function(_)
			hitstopGen += 1
			pcall(function()
				native:Stop(0)
				native:Destroy()
			end)
		end,
	}

	return wrapper
end

local function wrapFallbackTrack(animator: Animator, ks: KeyframeSequence): BoxingTrack
	local clip = parseKeyframeSequence(ks)
	local mixer = getOrCreateMixer(animator)
	local hitstopGen = 0
	local baseSpeed = 1

	local slot: FallbackSlot = {
		clip = clip,
		priorityRank = PRIORITY_RANK[ks.Priority] or 3,
		looped = ks.Loop,
		playing = false,
		timePos = 0,
		speed = 1,
		weight = 0,
		targetWeight = 0,
		fadeRate = 12,
		markerEvents = {},
	}
	table.insert(mixer.slots, slot)

	local wrapper: BoxingTrack = {
		Name = ks.Name,
		Mode = "Fallback",
		Priority = ks.Priority,
		Looped = ks.Loop,
		Length = clip.duration,
		NativeTrack = nil,
		Play = function(self, fadeTime, weight, speed)
			hitstopGen += 1
			baseSpeed = speed or 1
			slot.priorityRank = PRIORITY_RANK[self.Priority] or 3
			slot.looped = self.Looped
			slot.playing = true
			slot.timePos = 0
			slot.speed = baseSpeed
			slot.targetWeight = weight or 1
			local ft = fadeTime or 0.08
			slot.fadeRate = if ft > 0.001 then 1 / ft else 1000
			if ft <= 0.001 then
				slot.weight = slot.targetWeight
			end
		end,
		Stop = function(_, fadeTime)
			hitstopGen += 1
			slot.playing = false
			slot.targetWeight = 0
			local ft = fadeTime or 0.08
			slot.fadeRate = if ft > 0.001 then 1 / ft else 1000
			if ft <= 0.001 then
				slot.weight = 0
			end
		end,
		AdjustSpeed = function(_, speed)
			baseSpeed = speed
			slot.speed = speed
		end,
		AdjustWeight = function(_, weight, fadeTime)
			slot.targetWeight = weight
			local ft = fadeTime or 0.08
			slot.fadeRate = if ft > 0.001 then 1 / ft else 1000
		end,
		GetMarkerReachedSignal = function(_, markerName)
			local ev = slot.markerEvents[markerName]
			if not ev then
				ev = Instance.new("BindableEvent")
				slot.markerEvents[markerName] = ev
			end
			return ev.Event
		end,
		IsPlaying = function(_)
			return slot.playing
		end,
		GetTimePosition = function(_)
			return slot.timePos
		end,
		SetTimePosition = function(_, t)
			slot.timePos = math.clamp(t, 0, clip.duration)
		end,
		ApplyCatchUpHitstop = function(_, freezeDuration, slowScaleOpt)
			if not slot.playing then
				return
			end
			hitstopGen += 1
			local myGen = hitstopGen
			local slow = math.clamp(slowScaleOpt or 0.12, 0.02, 0.50)
			local catchUp = 2.0 - slow
			local dur = math.max(freezeDuration, 0.016)
			local savedSpeed = baseSpeed

			slot.speed = savedSpeed * slow
			task.delay(dur, function()
				if hitstopGen ~= myGen or not slot.playing then
					return
				end
				slot.speed = savedSpeed * catchUp
				task.delay(dur, function()
					if hitstopGen ~= myGen or not slot.playing then
						return
					end
					slot.speed = savedSpeed
				end)
			end)
		end,
		Destroy = function(_)
			hitstopGen += 1
			slot.playing = false
			slot.weight = 0
			slot.targetWeight = 0
			for _, ev in slot.markerEvents do
				ev:Destroy()
			end
			table.clear(slot.markerEvents)
			local idx = table.find(mixer.slots, slot)
			if idx then
				table.remove(mixer.slots, idx)
			end
		end,
	}

	return wrapper
end

-- Loads every KeyframeSequence inside `folder` onto `animator` in parallel (fast startup!).
function BoxingLoader.LoadAll(animator: Animator, folder: Instance, decodeTimeoutOpt: number?): { [string]: BoxingTrack }
	local seqs: { KeyframeSequence } = {}
	for _, child in folder:GetChildren() do
		if child:IsA("KeyframeSequence") then
			table.insert(seqs, child)
		end
	end

	-- Step 1: Register and kick off native LoadAnimation for all clips at once so they decode in parallel
	local pendingNative: { [KeyframeSequence]: AnimationTrack? } = {}
	for _, ks in seqs do
		local anim = BoxingLoader.Register(ks)
		if anim then
			local ok, tr = pcall(function()
				return animator:LoadAnimation(anim)
			end)
			if ok and tr then
				tr.Priority = ks.Priority
				tr.Looped = ks.Loop
				pendingNative[ks] = tr
			end
		end
	end

	-- Step 2: Wait once in parallel until all native tracks finish decoding (typically 1-3 frames)
	local deadline = os.clock() + (decodeTimeoutOpt or 2.0)
	while os.clock() < deadline do
		local remaining = 0
		for _, tr in pendingNative do
			if tr and tr.Length <= 0 then
				remaining += 1
			end
		end
		if remaining == 0 then
			break
		end
		task.wait(0.05)
	end

	-- Step 3: Wrap ready native tracks; fall back cleanly to 60Hz PreSimulation only for clips that could not decode
	local tracks: { [string]: BoxingTrack } = {}
	for _, ks in seqs do
		local tr = pendingNative[ks]
		if tr and tr.Length > 0 then
			tracks[ks.Name] = wrapNativeTrack(ks, tr)
		else
			if tr then
				pcall(function()
					tr:Destroy()
				end)
			end
			tracks[ks.Name] = wrapFallbackTrack(animator, ks)
		end
	end

	return tracks
end

return BoxingLoader