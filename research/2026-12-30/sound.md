# Sound design notes (2026-12-30)

## Rules of thumb (Audio API)
- Graph: AudioPlayer -> (effects) -> AudioEmitter (3D) or AudioDeviceOutput (2D/UI), connected with Wire (SourceInstance -> TargetInstance). Listener: AudioListener on the camera/character -> Wire -> AudioDeviceOutput.
- Mix with buses: wire many players into one AudioFader per category (Music, SFX, UI, Ambience) then to output; settings menu sliders drive those faders.
- Effects chain between source and output: AudioEqualizer, AudioReverb, AudioCompressor, AudioChannelMixer/Splitter for routing.
- SFX layering: build a hit from transient (click) + body + tail; randomize pitch +/-5-10% and pick from 3-5 variants to avoid repetition.
- Music: loop points on bar boundaries, crossfade 1-2 s between states (explore/combat), duck music 3-6 dB under important SFX/dialog via a compressor sidechain or a fader tween.
- Levels: UI clicks short and quiet; reward sounds brighter/louder; keep peaks below clipping and leave headroom; test on phone speakers.

## Links
- https://create.roblox.com/docs/audio/objects
- https://create.roblox.com/docs/reference/engine/classes/AudioEmitter
- https://create.roblox.com/docs/reference/engine/classes/AudioChannelMixer
- https://devforum.roblox.com/t/a-simple-guide-to-the-audio-api/3132049
- https://devforum.roblox.com/t/robloxs-new-audio-api-a-somewhat-deep-dive/3156011
- https://devforum.roblox.com/t/how-do-i-mix-with-the-new-audio-api/3313516
