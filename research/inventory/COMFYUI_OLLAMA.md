# ComfyUI and Ollama (inspected 2026-12-16, files only)

## ComfyUI - D:\ComfyUI

Installed: ComfyUI 0.47.0 (git clone, 2026-12-04). No venv: it runs on the global Python 3.14.3 (`C:\Users\Eriol\AppData\Local\Python\pythoncore-3.14-64\python.exe`), PyTorch 2.14.1+cu130, GPU RTX 5060 Laptop 8 GB VRAM, 16 GB RAM. Last log (`D:\ComfyUI\user\comfyui_8188.log`, 2026-12-04 19:09) shows a clean start on http://127.0.0.1:8188. An earlier run failed on missing `cv2` (fixed by the later run).

Custom nodes: ComfyUI-Manager, ComfyUI_IPAdapter_plus, comfyui_controlnet_aux, websocket_image_save.py.

Models (only these):
- `models\checkpoints\sd_xl_base_1.0.safetensors` (6.9 GB), `sd_xl_refiner_1.0.safetensors` (6.1 GB), `sd_xl_turbo_1.0_fp16.safetensors` (6.9 GB)
- `models\loras\pixel-art-xl.safetensors`, `nerijs-pixel-art-xl.safetensors`, `lcm-lora-sdxl.safetensors`

Workflows: none saved (no `user\default\workflows`); only `default_workflow.json` and `script_examples`. No launch script found; output folder empty, so it has never produced an image that was kept.

How to start (do not leave running): `cd D:\ComfyUI` then `py -3 main.py --listen 127.0.0.1 --port 8188`. API: POST workflow JSON to `/prompt`. The Krita MCP (`ai_backends`, `generate_image`, `upscale_image`, `remove_background`) can drive it once it is up.

Useful for Daniel's pipeline:
- Pixel-art icons and sprites (SDXL + pixel-art LoRA) for the pixel UI style.
- Fast drafts with SDXL Turbo or LCM LoRA (1-4 steps) for concept/thumbnail ideation.
- img2img restyling of reference screenshots into concept art.
- Seamless texture drafts (prompted) for UI backgrounds or Roblox materials.
Not good for: final cartoony icons (vectors/paint-overs in this index are better and on-style), anything needing exact shapes.

Gaps:
- IPAdapter and ControlNet nodes are installed but there are NO clip_vision, ipadapter or controlnet models, so style transfer and pose/line control do not work yet.
- No upscale models (`models\upscale_models` empty). Real-ESRGAN lives separately at `D:\Assets\06 Libraries\Real-ESRGAN` - use that for upscaling.
- No background-removal model in `models\background_removal`.
- No VAE override, no Flux/SD3, no seamless-tiling node.
- Global-Python install can break when other packages update; a venv would be safer.

## Ollama - D:\Ollama

Client 0.40.16 at `C:\Users\Eriol\AppData\Local\Programs\Ollama\ollama.exe`; `OLLAMA_MODELS=D:\Ollama\models`. Starts with Windows (ollama app.exe and ollama.exe were running at inspection). 41 GB on disk.

Models:
- `gemma4-e4b-heretic` (GGUF Q4_K_M, 5.3 GB) - fast uncensored local chat
- `gemma4-12b-heretic` (GGUF Q4_K_M, 7.4 GB) - smarter, slower
- `qwen2.5-coder:14b` - local code model
- `deepseek-coder-v2:16b` - local code model
Source GGUFs and Modelfiles: `D:\Ollama\gguf\` (`ModelfileE4`, `Modelfile12` just `FROM ./<file>.gguf`).

Start/use: `ollama run gemma4-e4b-heretic`; API at http://127.0.0.1:11434 (`/api/generate`, `/api/chat`). Note `ollama list` hangs if the server is not up.

Useful for: offline drafting (game names, item names, flavour text, update logs), bulk tagging/renaming assets, prompt writing for ComfyUI, quick Luau snippets offline with qwen2.5-coder. Not a replacement for Claude on Roblox code.

Gaps: no vision model (cannot caption or sort the icon library; pull `llava` or `qwen2.5vl` for that), no embedding model (pull `nomic-embed-text` to build a semantic search over this asset index and the vaults), 8 GB VRAM means the 12B and 16B models partly run on CPU.
