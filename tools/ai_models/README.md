# AI Models kit (C:/Users/Eriol/AI Models)

Every trained model Claude uses lives here: one venv, one weights folder, one launcher. Set up 2026-12-15/16. Code is backed up in `claude-brain-backup/tools/ai_models/`. Weights are NOT in git; to re-download, run `tools/install.ps1` then `tools/get_weights.py`.

```
venv/            Python 3.14 venv (--system-site-packages, reuses torch 2.14 cu130)
weights/hf/      Hugging Face models, one folder each (manifest.json = repo, purpose, licence, size)
weights/dreamsim weights/torch weights/u2net weights/hf_cache   models that download themselves on first use
repos/TripoSR    TripoSR code (MIT); torchmcubes is swapped for skimage marching cubes inside kit.py
tools/kit.py     the launcher        tools/smoke.py   tests every command on tests/   logs/   install and run logs
```
Run: `& "C:/Users/Eriol/AI Models/venv/Scripts/python.exe" "C:/Users/Eriol/AI Models/tools/kit.py" <command>`

## Making (these change what we can build, not just how we judge it)
| Command | Model | Use it for |
|---|---|---|
| `refprep IMG` | rembg isnet | Cut the subject out of a reference photo: mask, tight crop, aspect. This is step 1 of modelling from photos. |
| `depth IMG` | Depth Anything V2 small | Which parts stick out or sink in; profiles for organic shapes; relief for texture ideas. |
| `segment IMG --box ...` | SAM ViT-B | Measure one part of a photo (wheel, window, door, eye) so proportions come from data, not guesses. |
| `blockout IMG` | TripoSR | Single photo to a rough mesh. Use it only as a proportion guide behind our own clean model; never ship it. |
| `normals IMG` | Marigold normals (fp16) | Normal map from a photo or painting, for texturing and relief detail. |
| `pose VIDEO` | RT-DETR + ViTPose | Body keypoints per frame from reference footage: timing, spacing and key poses for animation. |
| `stems AUDIO` | Demucs | Split a sound or track into layers to study how it was built. |

## Judging (ranks versions; a 1-2% gap is a tie; Daniel's verdict always wins)
| Command | Model | Notes |
|---|---|---|
| `sim A B` | DINOv2 + DreamSim + LPIPS | Our render vs the reference. Also inside `render_score.py --deep`. |
| `rank IMGS --prompt` | PickScore | Which version best fits a brief. Biased toward oversaturation. |
| `aesthetic IMGS` | Aesthetic Predictor v2.5 (AGPL, local use only) | 2D art and thumbnails, not 3D renders (r = 0.15 on 3D). |
| `audio_aes FILES` | Audiobox Aesthetics | Production quality, enjoyment, complexity, usefulness. Weakest on SFX. |
| `sound_match FILE --pos --neg` | CLAP | Always give a paired opposite prompt (PAM finding). |

## Modelling from photos (no tutorial needed)
1. Find a side, front, top and rear view of the subject (blueprints are best; long-lens photos next).
2. Run `kit.py refprep` on each one, then use its `crop.png`.
3. Set up the board: `blender -b scene.blend --python claude-brain-backup/tools/modelling/refboard.py -- setup --side .. --front .. --top .. --back .. --length <real metres> --save`. You need one real measurement. Views that disagree on width by more than 5% mean a bad crop or strong perspective.
4. Use `segment` to measure parts and `depth` to understand the shapes. Optionally use `blockout` as a rough proportion guide.
5. Model it yourself. Then run `refboard.py -- check --coll <collection> --board refboard.json --out DIR` after each pass, aiming for every view's IoU ≥ 0.92. Read the red and blue diff sheet and fix the biggest error first.
6. Run `render_score --deep` and `art_judge --learned` to rank versions, then get Daniel's verdict and add it to the bank.

## Licences
- Everything is Apache-2.0 or MIT except Aesthetic v2.5 (AGPL-3.0: fine as a local scorer, don't ship it).
- MotionCritic and HumanML3D/AMASS were left out (non-commercial, SMPL-only).
- AudioGen and MusicGen were left out (CC-BY-NC).
