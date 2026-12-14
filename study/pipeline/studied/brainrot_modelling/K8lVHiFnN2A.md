STUDIED 2026-12-14
# Free Claude Code backends: local `Ollama`, `Free LLM API` router, and `OpenCode`
12:15 (735s) long, 50 fps. Setup guide separating the Claude Code CLI harness from its model endpoint so you can run it free on local Ollama weights or aggregated free cloud APIs.

## What the frames show
- **0:00–1:21 (Harness vs Brain):** splits Claude Code into `1. The brain (model)` and `2. The app around it (harness)` (`0:54.5`), showing how pointing the API endpoint at `Ollama` keeps the exact CLI workflow (`1:21.8`).
- **1:49–6:21 (Ollama install, RAM table & `ollama launch claude`):** shows RAM-to-model table (`4:05.4`: `8 GB: qwen3:4b`, `8–16 GB: gemma4:12b`, `18–32 GB: qwen3-coder`, `64 GB+: gpt-oss:120b`, noting Mac unified memory uses ~half RAM), connects via Ollama Desktop `Apps` / `ollama launch claude` (`5:00.0–5:54.5`), and one-shots a working calculator app (`6:21.8`).
- **6:49–11:21 (`Free LLM API` Docker proxy & `OpenCode`):** covers Docker-hosted `Free LLM API` unifying Google AI Studio / Groq / Mistral free keys (`6:49.0–9:32.7`, noting `localhost:3001` port adjustment if `:3000` errors), and `OpenCode` (`10:27.3–11:21.8`) as an alternative multi-model agent with built-in free tiers.

## Technique (my words)
1. **Match local model quantization to half of unified RAM (or strict GPU VRAM budget) when running `ollama launch claude`:** spilling into system swap slows agent tool loops to a crawl.
2. **Use local Ollama when privacy/offline execution matters, `Free LLM API` or `OpenCode` when you need frontier cloud speed on free API tiers.**

## What I take / fix
- Connects directly to our local Ollama setup (`gemma4-e4b-heretic` / `gemma4-12b-heretic` used by `study_pipeline.py`) — helpful reference for offline coding/review without cloud quota burn.
