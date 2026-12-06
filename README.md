# The Dialogues

Philosophical dialogues between a human and an AI, performed as sound and light.

When two voices examine an idea together, neither sits at the centre. Each dialogue is staged as a living physics—orbiting bodies, interfering waves, refracted light, or a tilting balance—while their voices carry the conversation and the ideas they name gather into a constellation above them.

## What you see and hear

- **Seven visual lenses (`stage` + live switcher).** Each dialogue opens in a signature visual world—and listeners can switch live between all seven via the **Lens** menu (or <kbd>V</kbd>) without interrupting audio: **`score`** (Graphic Score — John Cage / Anni Albers polyphonic staff, woven concept ligatures, diagonal pushback seams), **`topo`** (Topographic Relief — Swiss elevation contour peaks around recurring ideas), **`arch`** (Architecture — Bauhaus upward/downward turn columns & tension spires), **`fulcrum`** (The Balance — counterweight beam & calibration protractor), **`prism`** (Optical Refraction — glass prism splitting spectral rays by tension), **`waves`** (Wave Interference — concentric ripples & standing nodal curves), or **`orbit`** (Celestial Orbit — binary bodies, brass reticle, precession rosette). Soft nebulae run on a low-power WebGL layer while all geometry renders at full native Retina resolution.
- **The spoken line & choreography.** Words appear as they are said, timed to the audio, with micro-prosody pacing. The human's lines are italic and the AI's roman, with the speaker's name hanging in the margin like a printed play. Active human prompts stay pinned quietly overhead during long answers, lists accumulate into a compact argument rail as points build, pivotal short turns take heightened scale, and cited thinkers glide into the right margin as Tufte-style sidenotes.
- **Ideas become typed stars.** Key ideas lift off the word and settle into the sky; ideas named by both speakers become **double-ringed binary stars**. Sequence links are solid hairlines, explicit thematic bridges glow in gold, and contrasts/rebuttals draw dashed opposition arcs. Click any star to inspect its full **idea arc** across every mention and light up its occurrences on the timeline.
- **The orbit follows the argument.** Rolling speaking mass shifts the barycenter toward whoever holds the floor, tension swings the bodies wider and faster, and pivots emit gravitational ripples.
- **A breathing chamber score.** Each movement has its own muted harmonic chord, played live in the browser. Concepts carry 2–3 note **leitmotifs** that echo when ideas return, sympathetic harmonics bloom in conversational pauses, pivotal moments drop into dramatic silence, and voices carry subtle room-presence EQ panned to their bodies.
- **Afterimage, Star Chart & Socratic star.** At the end the whole constellation and orbital rosette remain up. Inspect any star's arc, download a high-DPI **Star Chart poster (PNG)**, or ignite your own personal star in response to the dialogue. Open the **Observatory** (or click the wordmark) to browse dialogues and toggle **Parallax** overlay when multiple dialogues exist.
- **Citable.** Every paragraph has a reference such as `6c` (turn 6, third paragraph), after the way Plato is cited by Stephanus number. Links like `#what-gives-life-meaning-6c` open directly at that paragraph, with one-click copy in the transcript.

Keys: <kbd>Space</kbd> play/pause · <kbd>←</kbd> <kbd>→</kbd> previous/next turn · <kbd>T</kbd> transcript · <kbd>A</kbd> Archive · <kbd>V</kbd> visual lens · <kbd>R</kbd> speed · <kbd>P</kbd> Parallax · <kbd>S</kbd> score on/off · <kbd>M</kbd> mute · <kbd>F</kbd> full screen.

## Add a dialogue

1. **Write or paste it** into `dialogues/NNN-some-slug.md` (see the format below, or copy `dialogues/001-what-gives-life-meaning.md`).
2. **Build it.** This renders each turn with the local voices, times every word, and writes the episode into `site/episodes/`:

   ```bash
   .venv/bin/python tools/build.py dialogues/002-some-slug.md
   ```

   Unchanged turns come from a cache in `.cache/`, so after editing a few lines only those turns are re-recorded. The build prints any paragraph where the voice and the script disagree (usually a name to respell).
3. **Preview it:**

   ```bash
   python3 -m http.server 8742 --directory site
   ```

   Then open <http://localhost:8742/>. With several episodes, `#some-slug` picks one; the newest opens by default.
4. **Share it.** `site/` is a static site and can go on any static host (GitHub Pages, Netlify, S3). For a Claude artifact, run `python3 tools/export_artifact.py` and publish `dist/artifact/`. For places that take video, see below.

## Export a video

`tools/video.mjs` renders a dialogue to MP4, frame by frame, exactly as the player looks and sounds, with a `.srt` captions file beside it:

```bash
node tools/video.mjs
```

That renders the newest dialogue at 1920×1080: five seconds of title, the whole conversation, then the afterimage. Videos go to `videos/`.

| Option | What it does |
| --- | --- |
| `--format portrait` | 1080×1920 for Reels, Shorts and TikTok, using the phone layout. `square` gives 1080×1080. |
| `--from 5 --to 6` | An excerpt. Accepts a turn (`6`), a paragraph (`6c`) or a time (`3:05`). An excerpt that starts at the first turn of a movement opens on its title card. |
| `--fps 30`, `--crf 17` | Frame rate and quality (lower crf is better and bigger). |
| `--intro 5`, `--outro 11` | Seconds of title before and of afterimage (or fade) after. |
| `slug` | Which dialogue, e.g. `node tools/video.mjs what-gives-life-meaning`. |

It needs Chrome (or a Chromium binary in `CHROME_PATH`), ffmpeg, Node 22 or later, and a network connection for the fonts. Rendering runs at roughly 15 to 20 frames a second, so a nine-minute dialogue takes about a quarter of an hour.

How it works: headless Chrome opens the player in a render mode where time is virtual. Each frame is drawn, screenshotted and piped to ffmpeg; CSS fades are held and stepped to the same clock. The soundtrack (voices, panning and the score) is built on an offline audio context as the frames go by and rendered in one pass at the end, so sound and picture line up exactly.

## Script format

A script is Markdown. The only requirement is that each turn starts with a speaker label; everything else is optional and has an automatic fallback.

```markdown
---
title: What Gives Life Meaning
number: 1
summary: One or two sentences for the title screen.
speakers:
  human: { label: Human, voice: am_michael, speed: 0.9 }
  ai:    { label: "Fable 5.2 High", voice: af_heart, speed: 0.88 }
respell:            # spoken-only spellings for names the voice gets wrong
  Baumeister: Bough-meister
---

## The Question
<!-- tension: 0.2 -->

**Human:** What gives life [[meaning]]?

**Fable 5.2 High:** My best answer: nothing gives it to you. [pause 0.5] Meaning comes from ...

- **Lists** become separate lines, each spoken with a short pause.
```

| Element | What it does | If you leave it out |
| --- | --- | --- |
| `**Human:**`, `**AI:**` | Starts a turn. Also accepted: `User:`, `You:`, `Assistant:`, `Claude:`, `ChatGPT:`, `You said:`, `### Assistant`, and the labels set in the front matter. Consecutive turns by the same speaker are merged. | Required. |
| `## Heading` before a turn | Starts a movement, with a title card and its own chord. | A new movement every ~6 exchanges, titled with the human's opening words. |
| `[[idea]]`, `[[idea\|shown words]]` | Marks an idea that becomes a star. Later plain mentions of a one-word idea light it again; to stop a word lighting it in another sense, give the idea a longer name, e.g. `[[being needed\|need]]`. | A `concepts:` list in the front matter, or else the most repeated substantial words. |
| `<!-- tension: 0.6 -->` | Sets tension (0 calm to 1 sharp) from that turn on. | Estimated from pushback words and questions. |
| `[pause 1.2]` | Inserts seconds of silence. | Natural pauses only. |
| `*em*`, `**strong**`, lists, `### sub-headings`, code blocks | Shown in the line and the transcript. Code is shown in the transcript but not read aloud. | n/a |
| `stage:` in front matter | Default visual lens: `orbit`, `waves`, `prism`, `fulcrum`, `score`, `topo`, or `arch`. | `orbit` |
| `links:` in front matter | Extra constellation lines, optionally typed (`bridge` or `contrast`), e.g. `links: [[attention, caring, bridge], [happiness, meaning, contrast]]`. | Lines follow speaking order (with automatic contrast detection). |
| `notes:` in front matter | Scholarly marginalia anchored to spoken phrases (`match`, `title`, `text`, `source`). | None. |
| `pairWith:` in front matter | Companion episode slug for Parallax constellation overlay. | Falls back to another episode in `index.json` if present. |

## Voices

Voices come from [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) running locally, so it is free and offline. Word timings come from running Whisper over the generated audio, which also checks that every word was actually said.

Set `voice` and `speed` per speaker in each script's front matter. Some voices to try: American `af_heart`, `af_bella`, `af_nicole`, `am_michael`, `am_fenrir`, `am_puck`; British `bf_emma`, `bf_isabella`, `bm_george`, `bm_fable`. The full list is printed by:

```bash
.venv/bin/python -c "from kokoro_onnx import Kokoro; print(Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin').get_voices())"
```

## Setup from scratch

Needs `uv`, `ffmpeg`, and the Whisper `small.en` model in the Hugging Face cache (the build loads it offline).

```bash
uv venv .venv --python 3.12
```

```bash
uv pip install --python .venv/bin/python kokoro-onnx faster-whisper soundfile pyyaml
```

```bash
curl -L -o models/kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
```

```bash
curl -L -o models/voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

## Layout

```
dialogues/          scripts (Markdown)
tools/build.py      script → voices, word timings, episode.json
tools/export_artifact.py   site/ → dist/artifact/ for publishing as a Claude artifact
tools/video.mjs     site/ → MP4 + .srt (tools/lib/: headless Chrome driver, static server)
site/index.html     the player: WebGL scene, live score, synced text, transcript
site/episodes/      built episodes (episode.json + one MP3 per turn) and index.json
models/             Kokoro voice model (~350 MB, not needed to view the site)
videos/             rendered videos (not tracked)
.venv/, .cache/     Python environment and per-turn audio cache (safe to delete)
```
