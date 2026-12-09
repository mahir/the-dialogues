# The Dialogues

Spoken philosophical conversations between a human and an AI, performed in the browser with synchronized text, ambient music, and interactive visuals.

**Live site:** https://the-dialogues.com

## About the project

Most AI conversations disappear into a scrollback window. The Dialogues treats them as something worth sitting with: a human asks a direct question about meaning, mind, work, privacy, time, or trust, and the back-and-forth unfolds as voice, typography, and live geometry.

- **Listen or read:** Every episode plays as timed audio with word-by-word captions, alongside a full transcript where any paragraph can be linked and cited directly (for example, `/what-gives-life-meaning/#6c`).
- **Interactive visuals:** Seven visual stages (orbit, waves, prism, balance, graphic score, topographic relief, and architecture) react to speaking balance, tension, and recurring concepts. Click any concept on the stage to trace where it comes up across the conversation.
- **Day and night themes:** Uses a light theme during local daytime and a dark theme at night, with a manual toggle in the header.
- **Static by design:** Built as a self-contained static site under `site/` with pre-generated local audio and clean per-dialogue URLs (`https://the-dialogues.com/<slug>/`).

## Preview locally

```bash
python3 -m http.server 8742 --directory site
```

Then open http://localhost:8742/.

## Project layout

- `dialogues/` — Markdown scripts for each dialogue
- `site/` — Static web player (`index.html`), built episodes (`episodes/`), and per-dialogue permalink pages
- `tools/` — Local voice/timing builder (`build.py`), permalink generator (`permalinks.py`), MP4 video exporter (`video.mjs`), and verification script (`verify.mjs`)
- `PRODUCT.md` & `DESIGN.md` — Product principles and design system

## Common commands

```bash
# Build audio and word timings for a dialogue script (uses local Kokoro + Whisper)
.venv/bin/python tools/build.py dialogues/NNN-some-slug.md

# Verify episodes, audio files, permalinks, and desktop/mobile rendering
node tools/verify.mjs

# Render a dialogue to MP4 + SRT captions
node tools/video.mjs [slug] [--format landscape|portrait|square]
```
