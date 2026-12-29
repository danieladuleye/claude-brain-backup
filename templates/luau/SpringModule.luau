--!strict
-- SpringModule.luau
-- Damped harmonic spring solver for UI bounce, camera recoil, pet follow, and weapon sway.
-- Supports number and Vector3 targets cleanly.

local SpringModule = {}
SpringModule.__index = SpringModule

export type Spring = {
	target: Vector3,
	position: Vector3,
	velocity: Vector3,
	stiffness: number,
	damping: number,
	impulse: (self: Spring, force: Vector3) -> (),
	step: (self: Spring, dt: number) -> Vector3,
}

function SpringModule.new(initial: Vector3?, stiffness: number?, damping: number?): Spring
	local pos = initial or Vector3.zero
	local self = setmetatable({
		target = pos,
		position = pos,
		velocity = Vector3.zero,
		stiffness = stiffness or 180, -- higher = snappier
		damping = damping or 18, -- ~2*sqrt(stiffness) is critically damped
	}, SpringModule)
	return (self :: any) :: Spring
end

function SpringModule:impulse(force: Vector3)
	self.velocity += force
end

function SpringModule:step(dt: number): Vector3
	-- Sub-step large frame hitches so the spring never explodes at low FPS
	local clampedDt = math.min(dt, 0.05)
	local displacement = self.position - self.target
	local springForce = -self.stiffness * displacement
	local dampingForce = -self.damping * self.velocity
	local accel = springForce + dampingForce

	self.velocity += accel * clampedDt
	self.position += self.velocity * clampedDt
	return self.position
end

return SpringModule
