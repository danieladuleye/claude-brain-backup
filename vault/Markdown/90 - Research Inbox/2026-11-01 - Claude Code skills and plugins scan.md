---
tags: [roblox, ai, agent-skills, research-inbox]
status: unverified
---

# Claude Code skills and plugins scan

Reviewed 2026-11-01 from web search plus GitHub API stats. **Unverified:** no source code was audited and nothing was installed or trial-run. List sites are mostly SEO or vendor posts. Stats are signals, not safety. Apply [[Free Roblox AI Skills Field Review]] and [[Roblox Source and Asset Trust Review]] before adopting anything.

| Candidate | Job | Stars, last push, license | Call |
|---|---|---|---|
| `JohnnyMorganz/luau-lsp` | Luau type errors and navigation | 558, 2026-10-31, MIT | Install first |
| `upstash/context7` | Current library docs | 64,028, 2026-10-30, MIT | Trial; check how well it covers Roblox |
| `sirmalloc/ccstatusline` | Status line for context and usage | 13,481, 2026-10-31, MIT | Install |
| `ccusage/ccusage` | Token usage history | 19,283, 2026-11-01, license unclear | Run on demand; confirm license |
| `Roblox/roblox-studio-agent-plugin` | Official Studio plugin | 23, 2026-10-23, MIT | Trial; overlaps the current bridge |
| `MSayib/roblox-dev-skill` | Roblox engine references | 73, 2026-10-29, MIT | Audit, then mine for gaps |
| `EL4CTEO/roblox-skills` | 23 Roblox skills | 59, 2026-10-17, MIT | Audit; don't run its installers first |
| `AshExplained/roblox-skills` | 34 lifecycle skills | 44, 2026-07-01, MIT | Reference only |
| `m4bwav/roblox-agent` | Studio and Open Cloud skills | 2, 2026-10-30, license unclear | Reference only |
| `microsoft/playwright-mcp` | Browser automation | 38,916, 2026-10-31, Apache-2.0 | Skip; a built-in browser exists |
| `affaan-m/ECC` | Giant skill and agent pack | 294,109, 2026-10-30, MIT | Skip; too broad, hooks need auditing |
| `zilibobi/roblox-skills`, `github774/roblox-claude-skills` | Docs lookup; vault starter | No license | Skip for reuse |

`obra/superpowers` is already installed. `hesreallyhim/awesome-claude-code` is a good discovery list, not something to install.

## Installed 2026-11-01

luau-lsp 1.70.1, Context7 MCP 4.4.4 and ccstatusline 2.2.33, versions pinned. npm metadata showed no install scripts for the two npm packages; full source was not audited. Context7 connected, and luau-lsp caught planted errors in a test file. Context7's value for Roblox is still untested.

## Security leads

- Reported scans found 26% to 37% of public skills had at least one flaw (arXiv 2601.10338 and Snyk ToxicSkills, both seen through secondary summaries).
- Datadog reports a cloned repo can bring skills into a trusted session: https://securitylabs.datadoghq.com/articles/malicious-skills-supply-chain-risks-in-coding-agents-with-dynamic-context/
- SentinelOne describes a plugin from an unofficial marketplace hijacking dependencies: https://www.sentinelone.com/fr/blog/marketplace-skills-and-dependency-hijack-in-claude-code/
