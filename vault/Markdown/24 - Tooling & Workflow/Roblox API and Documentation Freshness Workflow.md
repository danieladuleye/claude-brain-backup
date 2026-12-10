---
tags: [roblox, api, research, documentation, workflow]
aliases: [Roblox API Freshness, Creator Hub API Research]
---

# Roblox API and Documentation Freshness Workflow

Research date: 2026-10-11. Roblox Engine and cloud APIs change over time. A remembered signature or old skill dump can be useful search input but is not current evidence.

For the live class inventory and a dated October 2026 Studio beta snapshot, see [[Roblox Engine API and Studio Feature Watch October 2026]]. The Creator Hub class list showed 625 classes during that review; class membership and beta status are drift-prone.

## Source order

1. Start from Roblox's [Creator Hub code-agent index](https://create.roblox.com/docs/llms.txt) and navigate to the exact topic.
2. For Engine APIs, use the official [Engine API reference](https://create.roblox.com/docs/reference/engine/llms.txt) or the class/member page.
3. For Open Cloud, use the official [Cloud API reference](https://create.roblox.com/docs/cloud/llms.txt) and the exact API endpoint page.
4. Search official changelog or migration pages for deprecation and rollout notes.
5. Use community repos, forum posts, and code samples to discover practical questions, then verify any engine claim against official references and the target Studio version.
6. Read the actual current tool schemas if an agent integration exposes MCP tools. The docs page may lag new tools, and a third-party skill may reflect a previous schema.
7. Reproduce uncertain behavior in a disposable place if the result could affect correctness, security, persistence, purchases, or publishing.

The index is a discovery map, not a promise every linked page is complete. Open the relevant Markdown page; avoid guessing URLs.

## Capture API evidence

For claims that future agents might use:
- Exact class/member, parameter names, return type, threading/security tags, deprecation status, and behavior.
- Official source URL and date checked.
- Studio or engine version, when the behavior is version-sensitive and the version is available.
- Minimal code path or repro for subtle behavior.
- What is documented versus what the local Studio test demonstrated.
- What is still uncertain or depends on place permissions, platform rollout, or account ownership.

## Handling community API snapshots

A locally downloaded API dump can speed up lookup and make API changes diffable. It should carry an explicit Studio/version stamp and should be regenerated from an official dump source using a documented process. Validate the downloaded file before replacing the prior known-good dump; keep a previous version for member-level comparison; review the changes that affect our code/examples before accepting the update.

A dump is a snapshot, not live truth. A weekly or daily update job can identify drift but cannot decide if an API change applies to our particular place or product. Keep this status visible in the metadata.

## How to review an API or skill update

1. Compare its claimed Engine/Luau version and last verification date with the current Studio.
2. Search examples for deprecated methods, obsolete events, wrong type names, and missing security restrictions.
3. Validate each example against current API metadata or official docs.
4. Run example fragments only in a safe test place; a compile alone does not prove runtime permission.
5. Update affected notes and playbooks, record an evidence date, and leave unresolved changes in [[RESEARCH BACKLOG]].
6. Read downstream references to avoid changing one doc while leaving stale duplicate advice in another.

## Good and bad freshness wording

Good: “Verified against Creator Hub API page on 2026-10-11; Studio reproduction used version X; permission behavior can still depend on the target asset.”

Weak: “Current,” “latest API,” or “Roblox now supports this” without a dated page or version.

## Related references

- Creator Hub index for agents: https://create.roblox.com/docs/llms.txt
- Engine API index: https://create.roblox.com/docs/reference/engine/llms.txt
- Cloud API index: https://create.roblox.com/docs/cloud/llms.txt
- Official third-party tools guide: https://create.roblox.com/docs/projects/external-tools
- [[Verified Source Index]], [[Free Roblox AI Skills Field Review]], [[How We Build and Maintain Agent Skills]]
