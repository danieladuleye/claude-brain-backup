---
tags: [roblox, tooling, rojo, workflow, source-control]
aliases: [Roblox Project Toolchain, Rojo or Script Sync]
---

# Roblox Project Source of Truth and Toolchain

Reviewed 2026-10-11 from [Roblox's external tools documentation](https://create.roblox.com/docs/projects/external-tools) and [Script Sync documentation](https://create.roblox.com/docs/scripting/sync). Select a workflow based on which artifacts need durable source control. Do not operate two competing sync systems on the same scripts.

## Choose the smallest toolchain that solves the project

| Workflow | Best fit | What is the source of truth? | Main limitation |
|---|---|---|---|
| Native Studio + Collaboration | Studio-first, visual/place editing, smallest setup | Cloud place and Studio history | Code review and repeatable local project setup are limited compared with a file-first repo |
| Script Sync | Keep scripts in an external editor/Git while retaining Studio place editing and Roblox collaboration | Studio DataModel and synchronized script files share edits; assign clear ownership before editing | Syncs scripts and folders, not arbitrary instances; attributes/tags on scripts are not synced; duplicate or filesystem-incompatible script names cause problems |
| Rojo | Entire file-based project tracked in Git; shared source tree; command-line tooling, testing and CI | Files and project mapping, synchronized into the Studio DataModel | More setup and explicit project mapping; Rojo workflow and Studio plugin must stay in sync |
| Export/snapshot workflow | One-off durable backup or source review for a mostly Studio-managed place | Studio place until export | Exported source can drift; define when and how it is refreshed |

Roblox's own guidance says Script Sync fits external editing/version control of scripts while using Studio for everything else; Rojo is the stronger fit when the entire project or filesystem is the source of truth. Choose once per scope of scripts and keep the boundary obvious.

## Studio-native workflow

1. Use Studio's place and script history, save a backup before broad changes, and inspect the live place.
2. Keep project code organized by service and subsystem with explicit server/client/shared ownership.
3. Review changes through Studio diffs, independent backups, and focused playtests.
4. Export source or assets when a durable offline review or reproducible build is needed. Record what the export contains and when it was captured.

This is a valid production workflow when the place is intentionally the canonical artifact. A local Git repository is not automatically better if it never contains the real source.

## Script Sync constraints

Roblox documents bidirectional script sync between selected folders and a disk directory. It supports Script, LocalScript, ModuleScript, and Folder instances; non-script instances inside the synced folder are ignored. Script attributes and tags are not preserved by this sync. Studio can report name collisions or unsupported filesystem characters. If disk files change while Studio is closed, Studio asks how to resolve the difference on reopen.

Use Script Sync when scripts need external text editing or Git while the rest of the experience stays Studio-managed. Avoid syncing a folder containing meaningful non-script instances, and do not let two collaborators independently overwrite the same files without agreeing on a merge owner.

## Rojo workflow constraints

Rojo maps a project on disk into a Studio DataModel and is suited to projects that want the filesystem as the main source. Pin Rojo and other command-line tools per project with a toolchain manager or lock/config file so another machine does not silently use a different version. Review the project map before syncing; a wrong mapping can replace or create the wrong services/folders.

Recommended team contract:
- One canonical project root and one mapping file.
- A documented owner for place-only content, scripts, and generated assets.
- Per-project pinned versions for Rojo, Wally, and Lune where used.
- A clean backup and a disposable place for first sync or migrations.
- No simultaneous Studio-only and disk-only edits to the same script without an intentional conflict-resolution step.
- A documented export path for Studio-authored models, UI, and geometry that do not live in the source tree.

## Combined Rojo plus Studio MCP

Rojo handles source files and synchronization. Studio MCP handles inspection, exact live instance context, Luau execution, playtests, console, and screenshots. They can complement each other when source belongs in a repo and the task still needs real Studio behavior.

Before editing:
1. Check what the current project actually uses; do not infer Rojo from an existing tool installation.
2. Resolve the real project configuration and current sync status.
3. Pick the authoritative surface for the target script.
4. Avoid editing the same script concurrently through Studio, external files, and another sync plugin.
5. After sync, read the Studio copy back and playtest the actual place.
6. Record whether changes are recoverable from source control or only from Studio history.

## Tool selection

The existing [[Roblox Development Toolkit Catalog]] covers Luau tools, formatters, linters, package managers, and libraries. In brief:
- Add a formatter and linter after deciding the team's source-of-truth path.
- Add types and tests in the source workflow that can run them repeatedly.
- Adopt a library only when its role is clear, its exact release is pinned, and an existing system can migrate safely.
- Do not bring in all libraries simply to make the vault feel larger; each dependency creates updates and runtime contracts.

## Official references

- Third-party tools and Rojo workflow: https://create.roblox.com/docs/projects/external-tools
- Script Sync: https://create.roblox.com/docs/scripting/sync
- Collaboration and Drafts Mode: https://create.roblox.com/docs/projects/collaboration
- Rojo: https://github.com/rojo-rbx/rojo
- Rokit: https://github.com/rojo-rbx/rokit
- Wally: https://github.com/UpliftGames/wally
- [[Production Luau Coding Standards]], [[Release Test Matrix]], [[How We Build and Maintain Agent Skills]]

## Edit-mode module cache

Verified in Studio on 2026-11-13: changing a ModuleScript source through an editor-safe write did not refresh the value already returned by an Edit-mode `require` of that same instance. An authored-UI builder consequently read the previous configuration. For a pure, side-effect-free configuration or pose module used by an Edit-only tool, require a temporary clone and destroy the clone afterwards. Do not apply this technique to boot services or client controllers as a substitute for an authorized playtest. Successful source updates are not proof that an earlier required module is using the new source.
