---
name: tweet-study-and-bridges
description: "tweet-study skill built 2026-11-25 (fxtwitter, no login: tweet, replies and media); what bridges to ChatGPT and Discord exist; never take Daniel's passwords."
metadata:
  type: reference
---

**tweet-study skill** (`~/.claude/skills/tweet-study`), built 2026-11-25 because Daniel wants Roblox-dev and AI Twitter studied, replies included:
- `scripts/tweet.py URL --out DIR --replies 200 --study`, using `api.fxtwitter.com/2/conversation/<id>` (paged with `?cursor=`)
- it gives stats, the reach ratio, bookmarks per like, photos, and the top replies; videos go to reel-study
- x.com search needs Daniel signed in himself in the browser pane

**Bridges:**
- **ChatGPT text:** `codex exec --skip-git-repo-check "<prompt>"` works. Codex CLI 0.171 is logged in with his ChatGPT account (tested 2026-11-25, replied as GPT-6). It also needs the `/codex:rescue` plugin flow for coding handoffs.
- **ChatGPT image generation and his chat history:** use the built-in browser pane at chatgpt.com after he signs in himself.
- **Discord:** the `discord` channel plugin is installed but not configured (fails to connect). He makes a bot in the Discord Developer Portal, enters the token himself via `/discord:configure`, and invites it to his own server. That lets him talk to Claude from Discord and pass files.
- **Never self-bot his user account.** It breaks Discord's ToS and risks a ban.
- Downloads from other people's servers go through the browser pane with him signed in, with an OK for each file.

**Never accept or type his passwords** (he offered on 2026-11-25). Main accounts: GPT "eriol" (erioluwaaduleye@gmail.com), Discord "dadul".
