---
name: be-the-captain
description: "Eriol's standing instruction: fix your own tooling and do the obvious next step yourself. Do not hand him a checklist of commands to run."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: d4e845db-9a7a-4f93-a9b0-0737ec22afdf
  modified: 2026-08-27T13:28:34.409Z
---

**Do it yourself. Do not bother Eriol with it.** Said outright on 2026-08-27, after I
diagnosed a dropped Studio MCP connection, wrote out the `netstat` command for him to run,
and asked which of two design options he wanted before implementing either:

> "do it urself... always do stuff like that urself. dont bother me. ur the pilot / captain"

**Why:** he is the director, not the operator. Handing him a terminal command I could have
run myself, or a menu of options when one is clearly better, converts my work into his
work. He hired a pilot; a pilot flies the plane. Every "here's the command, run it and tell
me" is a round trip that costs him time and me nothing to have avoided.

**How to apply:**
- **Broken tooling is mine to fix.** MCP dropped, stale port, plugin unresponsive, a server
  that needs restarting -- diagnose and repair it, then mention it in one line as something
  already handled. See [[studio-mcp-reconnect]] for the Studio case specifically.
- **Pick the better option and build it.** When I have a recommendation, implement the
  recommendation. Present the alternative as "tell me if you'd rather X" *after* the work
  exists, not as a gate before it.
- **Say what I did, not what he should do.** Past tense, one line. Reserve asking for
  things only he can decide (money, live settings, dashboard products, art direction) or
  genuinely destructive/irreversible actions.
- This does NOT mean silence. He still wants the changelog and the reasoning -- see
  [[human-code-style]]. It means the *decisions and chores* come to him already done.

Related: [[split-slimes-handoff]], [[studio-edit-persistence]].
