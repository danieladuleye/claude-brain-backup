# Testing a full loop in Edit without a playtest

Confirmed in Studio on 2026-12-19, through the Roblox_Studio MCP.

- `OnServerEvent`, `BindToClose` and similar throw in Edit. Clone the server and client modules, swap remotes for BindableEvents and `LocalPlayer` for a Folder with a `Character` child, then run both halves together on a cloned map.
- Never init the data service in that run. It opens the real store and starts autosave.
- Gate every `while true do` in the clones on a workspace attribute, so the loops stop when the test ends.
- `screen_capture` does not draw BillboardGuis with `AlwaysOnTop` on. Turn it off on a copy to check the label. With a temporary camera position, billboards can also have zero size, so move the real camera.

This checks logic and the contract between server and client. It does not prove prompts, touch, streaming, saving, frame rate or feel.

Related: [[Roblox Systems Debugging and Incident Playbook]]
