---
tags: [research, ai-workflow, llm, video-study]
status: Studied 2026-11-20 (268 frames + full transcript)
---

# Karpathy "How I use LLMs": breakdown

Related: [[2026-11-20 - Claude Code Tip Reels Teardown]]

**Source:** a tweet from @0xoctocat, sold as "70 min, how the top 1% work". It's really the **second half of Andrej Karpathy's YouTube video "How I use LLMs"** (Feb 2025, about 2h11m), cut and reposted. Everything on screen is from early 2025: GPT-4o, Grok 3, Gemini 2.0, Cursor Composer.

**How it was studied:** one frame every 15 seconds (268 frames), plus a timestamped transcript. The transcript is in `transcript_karpathy_how_i_use_llms_part2.txt` in this folder.

## Section by section

| Time | What he shows |
|---|---|
| 0:00–3:45 | **Python tool vs doing math in its head.** ChatGPT runs Python for 423534×3124. Grok 3 does it in its head and gets it wrong. Know which apps have which tools. |
| 3:45–8:00 | **Advanced Data Analysis.** He charts OpenAI's valuation and fits a trend line to 2030. The reply says **$1.7T**, but the actual variable is **$20.27T**. He catches the made-up number: read the code and the actual values. |
| 8:00–12:45 | **Claude Artifacts.** A flashcard app from the Adam Smith Wikipedia page, and a diagram of a book chapter to help him read it. |
| 12:45–20:45 | **Cursor Composer.** A tic-tac-toe React app; asks for confetti, win highlighting and a sound. The agent installs packages and commits to git. |
| 20:45–26:00 | **Voice input** (SuperWhisper, WisprFlow, MacWhisper). About half his prompts are spoken. |
| 26:00–34:30 | **Advanced Voice Mode.** Plan comparison; Grok's voice personalities. |
| 34:30–37:45 | **NotebookLM.** A podcast made from a paper you can interrupt with questions; his Spotify "Histories of Mysteries". |
| 37:45–44:00 | **Images in.** Transcribe the supplement label or blood test first, check it, then analyse. Also LaTeX from a photo, toothpaste ingredients, a meme. |
| 44:00–50:15 | **Images and video out.** DALL-E 3; video into voice mode; a comparison of 8 video models. |
| 50:15–55:15 | **Memory and custom instructions.** "Be direct, no HR tone, teach me." |
| 55:15–62:30 | **Custom GPTs for learning Korean.** Instructions that are mostly `<example>` blocks; Anki-format output; subtitle OCR from screenshots of a TV show. |
| 62:30–67:07 | **Whiteboard recap** of the main AI apps and leaderboards. |

## Rules worth keeping

1. **The model is a lossy, months-old "zip of the internet."** Make it use tools for anything exact or recent.
2. **Check the tool's real output, not the model's summary of it.** The $1.7T vs $20.27T moment.
3. **Transcribe first, then reason.**
4. **New chat for each topic.** The context window is its working memory.
5. **Give examples instead of descriptions** in reusable prompts and skills.
6. **Turn any prompt you repeat into a tool** (we already do this with skills and the vault).
7. **Speak more than you type.**
