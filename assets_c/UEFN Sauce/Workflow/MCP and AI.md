# MCP and AI
In UEFN, check Edit → Editor Preferences → Agentic Workflows → Model Context Protocol. Codex is configured as unreal-mcp at http://127.0.0.1:8000/mcp. This endpoint answered on November 10, 2026. Version 43 moved configuration to Editor Preferences. After adding a server, restart Codex if the current session hasn't loaded it.

Start with tool discovery. Confirm the open level. Use the Device toolset to place devices and set options using accepted values. Check direct bindings on the receiving device. Use the Verse toolset to read the local digest and compile. Use the Fortnite Session toolset to check game state and read logs. A session launch can keep working after the MCP request times out, so check state before retrying. MCP transforms use engine XYZ (forward, right, up). The editor can display LUF (left, up, forward).

For repeated supported edits, test a single operation before using the Programmatic toolset. Epic also documents Python for cases that need custom editor scripting. Use a recovery point before bulk edits.

Try this prompt:
> Inspect my open practice island and confirm its name. Make one small change using native devices. Show me which Details settings and bindings you used. Save the changed actors and report editor and Fortnite client evidence separately.

Use Epic Developer Assistant for explanations and Codex with MCP for inspecting and editing the live level.

[Epic MCP](https://dev.epicgames.com/documentation/fortnite/uefn-mcp)
[Python workflows](https://dev.epicgames.com/documentation/fortnite/python-scripting-with-uefn-mcp)
[v43 notes](https://dev.epicgames.com/documentation/fortnite/43-00-fortnite-ecosystem-updates-and-release-notes)
