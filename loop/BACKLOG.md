# The Dialogues — Improvement Backlog

Prioritized queue for the adaptive daily Craft loop (`dialogues-daily-craft`) and groomed every Sunday by `dialogues-weekly-review`.

Priority meanings:
- **P0**: High-impact foundational gap (ship promptly, 1 item per run).
- **P1**: Strong UX, SEO, visual craft, or reliability upgrade (ship steadily).
- **P2**: Nice-to-have polish (only ship when it's clearly worthwhile; okay to skip/throttle).

---

## P0 — Foundational SEO & Shareability

*(None — all foundational SEO, pre-rendered permalink, OG card, RSS, and `llms.txt` items are complete.)*

## P1 — UX, Visual Lenses, Mobile & Accessibility

*(None — all P1 UX, visual lens, mobile, and accessibility items are complete.)*

## P2 — Performance, Audio & Polish

- [ ] **[Perf] Font loading & static page payload audit in `site/index.html`**
  - `visibilitychange` pausing and adaptive frame pacing (`30fps` active, `12fps` idle, `0fps` behind Observatory/About) are already shipped; audit webfont `CLS`/preloading (`Schibsted Grotesk`, `Source Serif 4`) and inline JS/CSS footprint across `site/index.html` and generated permalinks.
- [ ] **[Audio] Bounded retry backoff & offline recovery notice during playback**
  - Turn `N+1..N+3` preloading and `1500ms` retry on `audio.failed` are already implemented; replace unbounded 1.5s retries with capped exponential backoff, an `online` event retry trigger, and a clear user-facing error/retry state when offline.
- [ ] **[Archive] Add `pairWith:` and explicit `stage: orbit` to Dialogue I (`what-gives-life-meaning`)**
  - Dialogues II–IV already have 4 `notes:` each, `stage:`, and verified `pairWith:` links; only `dialogues/001-what-gives-life-meaning.md` is missing `pairWith:` (and explicit `stage: orbit` in front matter).

---

## Completed

- [x] **[UX/Mobile] Mobile touch targets, compact-viewport spacing, and Safari audio resume** (2026-12-14 — raised mobile & coarse-pointer hit targets to `>= 44px` across header, dock, Observatory, Stage menu, Finale, and Cover navigation; prevented iOS input focus zoom with `16px` mobile input font-size; aligned `.ghost-q`, `#view-menu`, `.toast`, `.speech`, and `world.place()` portrait stage bounds for clean vertical clearance on `390×844` and `375×667`; added `AudioContext` `suspended`/`interrupted` `statechange` recovery and touch/foreground resume)
- [x] **[UX/A11y] Keyboard focus, ARIA live regions, and screen-reader semantics** (2026-12-13 — PR #12: modal focus traps & focus restoration across Observatory, About, Transcript, and Stage menu; Stage menu rebuild detachment fix; `inert` gating; `<main>` landmark, `role="dialog"`, `radiogroup`/`radio` navigation, `aria-current="page"`, `#obs-status` live announcements, `:focus-visible` input rings, and expanded `prefers-reduced-motion`)
- [x] **[UI/Stages] Visual audit of `score`, `topo`, and `arch` lenses in Dark + Paper Light modes** (2026-12-12 — PR #10: fixed `score` barline/speaker & playhead/turn-numeral overlaps, added `topo` cartographic label halos & collision avoidance, fixed `arch` spire/numeral & pill-strip spacing, and raised dark-mode concept label contrast across all 7 lenses)
- [x] **[Tooling] Fix `roman(n)` in `tools/build.py` for episodes >= 40** (2026-12-11 — PR #8: extended `roman()` across `tools/build.py`, `tools/permalinks.py`, `tools/og.mjs`, and `site/index.html` through `M`, updated numeral strip regex to `[IVXLCDM]+`, and refreshed permalinks)
- [x] **[Archive] Observatory search, theme/lens filtering, and cross-episode concept links** (2026-12-10 — PR #6: instant keyword search, lens pills, recurring-idea filters, `"ideas"` in `index.json`, and cross-episode concept links in `#arc-card`)
- [x] **[SEO/AEO/Distribution] Generate RSS feed (`site/feed.xml`), `llms.txt`, `llms-full.txt`, and per-episode Markdown mirrors (`site/<slug>/index.md`)** (2026-12-09 — `tools/seo.py`, linked from `<head>` and About & credits)
- [x] **[SEO] Per-episode OG share card images (1200×630 PNG)** (2026-12-09 — `tools/og.mjs`, `site/og.png`, `site/<slug>/og.png`, `summary_large_image`)
- [x] **[SEO] Pre-rendered per-episode static pages (`/<slug>/index.html`) for crawlers & social previews** (2026-12-09 — zero-redirect SSR pages via `tools/permalinks.py`, `Episode` JSON-LD, static archive links, and `site/404.html`)
- [x] **[SEO] Generate static `sitemap.xml`, `robots.txt`, and canonical/Open Graph metadata** (2026-12-09 — PR #4: `tools/seo.py`, `site/robots.txt`, `site/sitemap.xml`, `WebSite`/`CreativeWorkSeries` JSON-LD)
- [x] **[UX/SEO] Support clean path URLs alongside hash URLs in `site/index.html`** (2026-12-08)
- [x] **[Foundation] Autonomous loop structure (`loop/`), `dialogues/inbox/`, and `tools/verify.mjs`** (2026-12-08 — PR #1)
