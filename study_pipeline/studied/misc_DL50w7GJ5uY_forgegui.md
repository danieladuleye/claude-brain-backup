# Video Study: `DL50w7GJ5uY` — Nafay 3D: "How I Make Viral Roblox Games With Antigravity and Earn Money (No Coding) (ForgeGUI)" (`13:45`)

- **Method:** Studied via downloaded video frames (`sheet_01.png`, `sheet_02.png` — YouTube timedtext hit HTTP 429).

## Workflow Breakdown Extracted From Frames
1. **Dual-MCP Setup (ForgeGUI + Roblox Studio):**
   - Connect Roblox account inside ForgeGUI (`ForgeMCP Setup`), run `agy mcp add forge-mcp ...` to wire ForgeGUI into Antigravity, and enable Roblox Studio's MCP / Assistant permissions in Studio Settings.
2. **Plan & Generate Assets Before Building the Map:**
   - Prompt: *"I wanna make a doors style horror game in roblox. i want to use forge for characters, assets, music, sfx etc make a plan for this"*
   - Antigravity generates a unified style guide + 3D horror entities + ambient music/SFX via ForgeGUI first, then builds the procedural room generator + lobby (`Reception Lobby` + `Entity Showcase`) in Studio via MCP.
3. **Iterative "Graphics Overhaul" Pass (What Made It Look Real):**
   - Prompt: *"lets improve the graphics, make it look more realistic"*
   - Antigravity upgrades flat parts into:
     - **5 seamless PBR textures** (`Aged Victorian Damask Wallpaper`, `Weathered Dark Mahogany Wood`, `Ornate Royal Crimson Carpet`, `Carved Mahogany Wainscoting`, `Stamped Antique Bronze & Plaster Coffered Ceiling`)
     - **Architectural depth:** crown molding, paneled wainscoting, baseboards, recessed door trims, framed paintings
     - **Atmosphere & `Future` lighting:** `DepthOfField`, `Bloom`, `ColorCorrection`, `Atmosphere`, warm chandelier/sconce `PointLight`s + flickering candle glow particles.
4. **Publish:** Export/publish straight from Studio with ForgeGUI-generated game icon & thumbnail.
