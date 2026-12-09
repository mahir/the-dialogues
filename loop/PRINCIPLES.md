# The Dialogues — Autonomous Improvement Principles

This file is the source of truth for every automated run operating on `the-dialogues.com`. Read it before drafting a dialogue or editing a single line of code.

---

## 1. Editorial Voice & Dialogue Craft

- **Grounded in live AI discourse:** Every new dialogue should grow out of a real, active question people are debating right now around AI (e.g., AI & cryptography, interpretability, agents & agency, synthetic data, alignment, open weights, copyright/creativity, AI in law/medicine/education, energy/infrastructure, human relationships). Check `dialogues/inbox/` first for user-supplied notes/transcripts; otherwise research live discussions across the web (HN, X, Reddit, essays, research) and cite real thinkers/papers in `notes:`.
- **Natural human prompts, direct AI answers:** Write every `Human` turn the way a real person actually types in a chat window (benchmark: `dialogues/001-what-gives-life-meaning.md` and `dialogues/004-what-is-the-mind.md`):
  - Keep human prompts short (1–2 plain sentences), direct, and everyday.
  - **Ban in `Human` turns:** throat-clearing openers (`"Be straight with me"`, `"Be honest with me"`, `"Let me ask you this straight"`, `"Let's test something uncomfortable"`, `"Step back for a second"`, `"Hold on. Listen to what you just said"`), news-anchor recaps of reports/weeks, academic name-dropping, em-dash speechifying, and fake-profound closing recaps.
  - Put scholarly thinkers, papers, and `notes:` `match:` anchors in the AI's responses—not in the human's mouth.
  - Write `summary:` blurbs as 1–2 crisp, plain sentences (no `"A human asks/presses an AI..."` formula, no em-dashes, no trailing `-ing` clauses).
  - The AI answers directly without corporate disclaimers, filler transitions, or sycophancy (`"Great question!"`, `"That's a really nuanced point"`).
- **Timeless framing over news recap:** Start from a current debate, then pull it down to the durable human/philosophical question underneath so the episode still reads cleanly a year from now.
- **No duplicate topics:** Always read `site/episodes/index.json` and `loop/LOG.md` before picking a topic. Never rehash an angle already covered unless taking a genuinely distinct lens.
- **Complete script craft:**
  - Sequential numbering (`NNN-slug.md` with matching `number: N`, `date: YYYY-MM-DD`, `series: The Dialogues`).
  - Rotate `stage:` across the 7 lenses (`orbit`, `waves`, `prism`, `fulcrum`, `score`, `topo`, `arch`) and pick a natural `pairWith:` slug from existing episodes.
  - Rotate Kokoro voices naturally across episodes; keep speeds ~0.88–0.93.
  - Aim for ~12–18 turns, ~900–1,400 words, 4 movements (`## Heading`), an intentional tension curve (`<!-- tension: 0.2 -->` rising to ~0.75–0.82 at the crux, settling to ~0.18–0.25), 10–15 `[[concepts]]`, typed `links:` (`bridge` / `contrast`), and 2–4 concise `notes:` marginalia anchored to exact spoken phrases.
  - Fix every meaningful Whisper mismatch using `respell:` in front matter and rebuild before shipping.

---

## 2. Visual, UX & Engineering Invariants

- **Exhibition listening-room aesthetic (`DESIGN.md` & `PRODUCT.md`):** Follow `DESIGN.md` strictly—`Schibsted Grotesk` sentence-case UI and display typography, `Source Serif 4` reserved for spoken lines and transcript prose, solid architectural surfaces (no frosted glass blur), ruled list for the dialogues index (no rounded card grids), and zero eyebrow kickers above headings.
- **Auto day/night & responsive parity:** Preserve automatic Light (daytime `07:00–18:59`) / Dark (nighttime `19:00–06:59`) theming with manual `Auto / Light / Dark` override, and verify both themes across desktop (`1440x900`) and mobile (`390x844`).
- **Protect existing pipelines:**
  - Never break headless video rendering (`tools/video.mjs`) or its virtual-clock render mode.
  - Keep `<!-- artifact:start -->` / Claude artifact export (`tools/export_artifact.py`) working.
  - Keep `site/CNAME` (`the-dialogues.com`) and `.github/workflows/deploy-pages.yml` intact.
- **Scoped, reversible edits:** One clear goal per Craft PR. Never refactor unrelated sections of `site/index.html` while fixing something else.
- **Know when to do nothing (Adaptive Pacing):** If the site is healthy, zero P0/P1 backlog items remain, and there is no genuinely high-leverage improvement to make, do **not** invent busywork or churn UI. Log a clean health check in `loop/LOG.md` and exit cleanly.

---

## 3. Verification & Auto-Merge Policy

Because pushes to `main` immediately deploy to `the-dialogues.com`:

1. Always work on a dedicated branch (`daily/dialogue-NNN-slug`, `craft/YYYY-MM-DD-short-slug`, etc.) off fresh `origin/main`.
2. Before pushing, run:
   - `node tools/verify.mjs` (validates `index.json`, every `episode.json`, MP3 files, headless Chrome smoke check across desktop/mobile + dark/light themes, zero console/page/network errors).
   - For new dialogues: `.venv/bin/python tools/build.py dialogues/NNN-slug.md` with clean Whisper check (zero unaddressed pronunciation errors).
   - For UI/HTML changes: `python3 tools/export_artifact.py` smoke check (exit code 0).
3. Open a GitHub PR with `gh pr create` including a crisp summary, source links (for episodes), and verification output.
4. **Auto-merge (`gh pr merge --squash --delete-branch`) when ALL of the following hold:**
   - `node tools/verify.mjs` exits `0` with zero errors.
   - The diff is clean, focused, and adheres to every invariant above.
   - No unresolved Whisper mismatches (for episodes) and no visual overlap/clipping in rendered checks (for UI).
5. **Hold PR open (do NOT auto-merge; explain why in the PR body & `loop/LOG.md`)** if:
   - Any verification check fails or shows visual artifacts.
   - The change alters core audio synthesis, deployment workflows, or makes a controversial architectural rewrite.
6. After merging (or holding), append a concise entry to `loop/LOG.md` (and update `loop/BACKLOG.md` status if completing a backlog item) in the same PR so `main` always reflects the latest state.
