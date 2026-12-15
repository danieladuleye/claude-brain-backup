-- ServerStorage.SK_Sync :: pulls studio/SkitKit/*.luau and studio/films/*.luau from the local server
-- (python tools/sync.py --serve) into ReplicatedStorage.SkitKit, then makes a fresh clone at
-- ServerStorage.SK_Tmp so the next require() sees the new code.
--   local res = require(game.ServerStorage.SK_Sync:Clone())()
--   local K = require(game.ServerStorage.SK_Tmp.Kit)
-- HttpEnabled is switched on only for the pull and put back to what it was.
return function()
	local HS = game:GetService("HttpService")
	local base = "http://127.0.0.1:8792/studio/"
	local was = HS.HttpEnabled
	HS.HttpEnabled = true
	local done = {}
	local ok, e = pcall(function()
		local manifest = HS:JSONDecode(HS:GetAsync(base .. "manifest.json", true))
		local root = game.ReplicatedStorage:FindFirstChild("SkitKit")
		if not root then
			root = Instance.new("Folder")
			root.Name = "SkitKit"
			root.Parent = game.ReplicatedStorage
		end
		for _, f in manifest.files do
			local parent = root
			if f.folder then
				parent = root:FindFirstChild(f.folder)
				if not parent then
					parent = Instance.new("Folder")
					parent.Name = f.folder
					parent.Parent = root
				end
			end
			local ms = parent:FindFirstChild(f.name)
			if not ms then
				ms = Instance.new("ModuleScript")
				ms.Name = f.name
				ms.Parent = parent
			end
			ms.Source = HS:GetAsync(base .. f.path, true)
			table.insert(done, (f.folder and (f.folder .. "/") or "") .. f.name)
		end
	end)
	HS.HttpEnabled = was
	for _, c in game.ServerStorage:GetChildren() do
		if c.Name == "SK_Tmp" then
			c:Destroy()
		end
	end
	if not ok then
		return "SYNC FAILED: " .. tostring(e)
	end
	local tmp = game.ReplicatedStorage.SkitKit:Clone()
	tmp.Name = "SK_Tmp"
	tmp.Parent = game.ServerStorage
	return "synced " .. #done .. " (" .. table.concat(done, ", ") .. ")"
end
