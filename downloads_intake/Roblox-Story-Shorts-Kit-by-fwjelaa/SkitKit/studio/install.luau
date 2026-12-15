-- One-time install in a place: creates ServerStorage.SK_Sync from the local server and runs it.
-- Needs `python tools/sync.py --serve` running. Paste into the MCP execute_luau tool (Edit mode).
local HS = game:GetService("HttpService")
local was = HS.HttpEnabled
HS.HttpEnabled = true
local ok, src = pcall(function()
	return HS:GetAsync("http://127.0.0.1:8792/studio/SK_Sync.luau", true)
end)
HS.HttpEnabled = was
if not ok then
	return "INSTALL FAILED (is tools/sync.py --serve running?): " .. tostring(src)
end
local m = game.ServerStorage:FindFirstChild("SK_Sync") or Instance.new("ModuleScript")
m.Name = "SK_Sync"
m.Source = src
m.Parent = game.ServerStorage
return require(m:Clone())()
