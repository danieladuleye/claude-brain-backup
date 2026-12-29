--!strict
-- StateMachine.luau
-- Clean typed Finite State Machine for player combat states (Idle, Windup, Active, Recovery, Stunned)
-- or enemy/boss AI behaviors with deterministic enter/step/exit lifecycle.

local StateMachine = {}
StateMachine.__index = StateMachine

export type StateCallbacks<TContext> = {
	enter: ((ctx: TContext, prevState: string?) -> ())?,
	step: ((ctx: TContext, dt: number) -> string?)?,
	exit: ((ctx: TContext, nextState: string) -> ())?,
}

export type Machine<TContext> = {
	current: string?,
	context: TContext,
	states: { [string]: StateCallbacks<TContext> },
	transition: (self: Machine<TContext>, nextState: string) -> (),
	step: (self: Machine<TContext>, dt: number) -> (),
}

function StateMachine.new<TContext>(
	context: TContext,
	states: { [string]: StateCallbacks<TContext> },
	initialState: string?
): Machine<TContext>
	local self = setmetatable({
		current = nil :: string?,
		context = context,
		states = states,
	}, StateMachine)

	if initialState then
		(self :: any):transition(initialState)
	end
	return (self :: any) :: Machine<TContext>
end

function StateMachine:transition(nextState: string)
	if self.current == nextState then
		return
	end
	local prev = self.current
	if prev and self.states[prev] and self.states[prev].exit then
		self.states[prev].exit(self.context, nextState)
	end
	self.current = nextState
	local nextCb = self.states[nextState]
	if nextCb and nextCb.enter then
		nextCb.enter(self.context, prev)
	end
end

function StateMachine:step(dt: number)
	local cur = self.current
	if not cur then
		return
	end
	local cb = self.states[cur]
	if cb and cb.step then
		local requestedNext = cb.step(self.context, dt)
		if requestedNext and requestedNext ~= cur then
			self:transition(requestedNext)
		end
	end
end

return StateMachine
