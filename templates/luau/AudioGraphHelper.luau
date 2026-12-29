--!strict
-- AudioGraphHelper.luau
-- Helper for Roblox's modern Audio API (AudioPlayer -> AudioFader -> AudioEmitter + Wire)
-- Includes pitch randomization (+/- 8-15%) to prevent ear fatigue on repeated hits/footsteps
-- and AcousticSimulation support for wall occlusion & room reverb.

local SoundService = game:GetService("SoundService")

local AudioGraphHelper = {}
local rng = Random.new()

function AudioGraphHelper.enableAcoustics()
	SoundService.AcousticSimulationEnabled = true
end

export type EmitterRig = {
	player: AudioPlayer,
	fader: AudioFader,
	emitter: AudioEmitter,
	wireIn: Wire,
	wireOut: Wire,
}

-- Creates a reusable 3D audio rig inside `parentPart` (or Attachment).
function AudioGraphHelper.create3DRig(parent: Instance, assetId: string, volume: number?, useAcoustics: boolean?): EmitterRig
	local audioPlayer = Instance.new("AudioPlayer")
	audioPlayer.AssetId = assetId
	audioPlayer.Parent = parent

	local fader = Instance.new("AudioFader")
	fader.Volume = volume or 1
	fader.Parent = parent

	local emitter = Instance.new("AudioEmitter")
	emitter.AcousticSimulationEnabled = if useAcoustics ~= nil then useAcoustics else true
	emitter.Parent = parent

	local wireIn = Instance.new("Wire")
	wireIn.SourceInstance = audioPlayer
	wireIn.TargetInstance = fader
	wireIn.Parent = fader

	local wireOut = Instance.new("Wire")
	wireOut.SourceInstance = fader
	wireOut.TargetInstance = emitter
	wireOut.Parent = emitter

	return {
		player = audioPlayer,
		fader = fader,
		emitter = emitter,
		wireIn = wireIn,
		wireOut = wireOut,
	}
end

-- Plays a one-shot variation with natural pitch jitter (e.g. 0.92..1.08) so SFX never sound robotic.
function AudioGraphHelper.playVaried(rig: EmitterRig, minPitch: number?, maxPitch: number?)
	local lo = minPitch or 0.92
	local hi = maxPitch or 1.08
	rig.player.PlaybackSpeed = rng:NextNumber(lo, hi)
	rig.player.TimePosition = 0
	rig.player:Play()
end

return AudioGraphHelper
