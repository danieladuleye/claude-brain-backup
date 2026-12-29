--!strict
--!native
--!optimize 2
-- ParallelActorWorker.luau
-- Pattern for CPU-heavy spatial queries, chunk math, or bulk NPC scoring inside an Actor.
-- Rules:
--   1. Require modules in serial phase before going parallel.
--   2. Never mutate DataModel properties while desynchronized.
--   3. Call task.synchronize() before writing attributes/instances.

local actor = script:GetActor()
if not actor then
	return
end

-- Example: score candidate positions in parallel, then commit best index serially
actor:BindToMessageParallel("ScoreCandidates", function(positions: { Vector3 }, threatPos: Vector3, resultTarget: Instance)
	local bestIdx = 1
	local bestDistSq = -1

	for i, pos in ipairs(positions) do
		local delta = pos - threatPos
		local distSq = delta.X * delta.X + delta.Y * delta.Y + delta.Z * delta.Z
		if distSq > bestDistSq then
			bestDistSq = distSq
			bestIdx = i
		end
	end

	task.synchronize()
	if resultTarget and resultTarget.Parent then
		resultTarget:SetAttribute("BestCandidateIndex", bestIdx)
	end
end)
