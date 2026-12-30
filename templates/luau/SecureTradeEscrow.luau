--!strict
-- SecureTradeEscrow.luau
-- Server-authoritative 2-phase trade escrow with anti-scam edit cooldown & dupe protection.
-- Never mutate inventories until both players confirm AFTER the post-edit lock window.

local SecureTradeEscrow = {}

export type TradeSession = {
	playerA: Player,
	playerB: Player,
	offerA: { [string]: number },
	offerB: { [string]: number },
	readyA: boolean,
	readyB: boolean,
	confirmedA: boolean,
	confirmedB: boolean,
	lockedUntil: number,
	completed: boolean,
}

local EDIT_COOLDOWN_SEC = 3.0

function SecureTradeEscrow.newSession(a: Player, b: Player): TradeSession
	return {
		playerA = a,
		playerB = b,
		offerA = {},
		offerB = {},
		readyA = false,
		readyB = false,
		confirmedA = false,
		confirmedB = false,
		lockedUntil = 0,
		completed = false,
	}
end

-- Any offer change resets both ready/confirm flags and starts a 3s anti-bait-and-switch cooldown.
function SecureTradeEscrow.setItemOffer(session: TradeSession, player: Player, itemId: string, qty: number, ownedQty: number): boolean
	if session.completed or qty < 0 or qty ~= math.floor(qty) or qty > ownedQty then
		return false
	end
	local offer = if player == session.playerA then session.offerA elseif player == session.playerB then session.offerB else nil
	if not offer then
		return false
	end

	offer[itemId] = if qty > 0 then qty else nil
	session.readyA = false
	session.readyB = false
	session.confirmedA = false
	session.confirmedB = false
	session.lockedUntil = os.clock() + EDIT_COOLDOWN_SEC
	return true
end

function SecureTradeEscrow.setReady(session: TradeSession, player: Player, ready: boolean): boolean
	if session.completed or os.clock() < session.lockedUntil then
		return false
	end
	if player == session.playerA then
		session.readyA = ready
		if not ready then
			session.confirmedA = false
		end
		return true
	elseif player == session.playerB then
		session.readyB = ready
		if not ready then
			session.confirmedB = false
		end
		return true
	end
	return false
end

-- Executes atomic swap via caller-supplied `commitSwap` only when both are ready, confirmed, and loaded.
function SecureTradeEscrow.confirm(
	session: TradeSession,
	player: Player,
	commitSwap: (TradeSession) -> boolean
): boolean
	if session.completed or not (session.readyA and session.readyB) or os.clock() < session.lockedUntil then
		return false
	end
	if player:GetAttribute("DataLoaded") ~= true then
		return false
	end
	if player == session.playerA then
		session.confirmedA = true
	elseif player == session.playerB then
		session.confirmedB = true
	else
		return false
	end

	if session.confirmedA and session.confirmedB then
		-- Mark completed BEFORE yielding/committing to prevent double-execution
		session.completed = true
		local ok = commitSwap(session)
		if not ok then
			session.completed = false
		end
		return ok
	end
	return true
end

return SecureTradeEscrow
