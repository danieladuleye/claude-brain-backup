--!strict
-- Central configuration for the Superhero Flight system, animations, physics, camera FX, and VFX.
local FlightConfig = {}

FlightConfig.Version = "2.0.0"

FlightConfig.Physics = {
	HoverSpeed = 0,
	CruiseSpeed = 76,
	BoostSpeed = 175,
	DiveSpeed = 158,
	VerticalSpeed = 52,
	CruiseAccel = 180,
	BoostAccel = 340,
	AirBrakeDecel = 260,
	HoverDrag = 8.5,
	ForceMultiplier = 4.5,
	MinMaxForce = 8000,
	MaxTorque = 120000,
	OrientationResponsiveness = 26,
	BoostOrientationResponsiveness = 32,
	TakeoffUpImpulse = 58,
	TakeoffHoverDelay = 0.22,
	MaxBankAngleDeg = 34,
	BankTurnGain = 1.65,
	BankStrafeGain = 22,
	HeadCounterRollFactor = -0.45,
	DoubleTapWindow = 0.28,
}

FlightConfig.Boost = {
	MaxEnergy = 100,
	MinEnergyToStart = 12,
	DrainPerSecond = 22,
	RegenPerSecond = 20,
	RegenDelay = 0.65,
	CoilDuration = 0.14,
	SonicBoomCooldown = 0.55,
	AfterimageInterval = 0.065,
}

FlightConfig.Landing = {
	MinTriggerAltitude = 9,
	FastDiveSpeedThreshold = 82,
	DiveDownwardDot = -0.58,
	DiveSlamSpeed = 165,
	ImpactRaycastAhead = 12,
	MinGroundNormalY = 0.55,
	LockDuration = 1.12,
	RecoverWindow = 0.85,
	Cooldown = 0.8,
}

FlightConfig.Camera = {
	BaseFOV = 70,
	CruiseFOV = 80,
	DiveFOV = 89,
	BoostFOV = 98,
	FOVLerpSpeed = 8.5,
	RollLerpSpeed = 9.0,
	MaxCameraRollDeg = 5.5,
	ImpactFlashEnabled = true,
}

FlightConfig.Textures = {
	RadialRing = "rbxassetid://11058965417",
	WispRing = "rbxassetid://18765326355",
	ImpactRing = "rbxassetid://115257157082446",
	ImpactShards = "rbxassetid://16892268625",
	InkSmoke = "rbxassetid://11822996479",
	StylizedSmoke = "rbxassetid://16867354344",
	Streaks = "rbxassetid://16867530947",
	DiamondSpark = "rbxassetid://16879828729",
	ShardSpark = "rbxassetid://16879808635",
	Dot = "rbxassetid://16878181512",
	WindSwirl = "rbxassetid://7216847656",
	BeamFlow = "rbxassetid://12781828706",
	SoftDisc = "rbxassetid://1084982817",
	FlashImpact = "rbxassetid://14379744080",
	StarGlare = "rbxassetid://17062452122",
	ShockSheet = "rbxassetid://16477162837",
	CraterStain = "rbxassetid://17067103637",
}

FlightConfig.Palette = {
	CoreWhite = Color3.fromRGB(255, 255, 255),
	EnergyCyan = Color3.fromRGB(92, 232, 255),
	EnergyBlue = Color3.fromRGB(48, 138, 255),
	BoostViolet = Color3.fromRGB(168, 96, 255),
	BoostGold = Color3.fromRGB(255, 212, 108),
	LandingAmber = Color3.fromRGB(255, 168, 72),
	DustWarm = Color3.fromRGB(214, 206, 194),
	DustShadow = Color3.fromRGB(132, 126, 118),
}

FlightConfig.Clips = {
	Takeoff = "FlyTakeoff",
	Hover = "FlyHover",
	Forward = "FlyForward",
	BoostStart = "FlyBoostStart",
	BoostLoop = "FlyBoostLoop",
	BankLeft = "FlyBankLeft",
	BankRight = "FlyBankRight",
	AirBrake = "FlyAirBrake",
	Dive = "FlyDive",
	Landing = "SuperheroLanding",
}

FlightConfig.PublishedAnimationIds = {
	FlyTakeoff = "",
	FlyHover = "",
	FlyForward = "",
	FlyBoostStart = "",
	FlyBoostLoop = "",
	FlyBankLeft = "",
	FlyBankRight = "",
	FlyAirBrake = "",
	FlyDive = "",
	SuperheroLanding = "",
} :: { [string]: string }

FlightConfig.ValidStates = {
	Ground = true,
	Takeoff = true,
	Hover = true,
	Cruise = true,
	BoostCoil = true,
	Boost = true,
	BankLeft = true,
	BankRight = true,
	AirBrake = true,
	Dive = true,
	Landing = true,
} :: { [string]: boolean }

FlightConfig.ValidBursts = {
	TakeoffBurst = true,
	BoostSonicBoom = true,
	AirBrakePulse = true,
	SuperheroLanding = true,
} :: { [string]: boolean }

return FlightConfig