# The Dialogues — Improvement Backlog

Prioritized queue for the adaptive daily Craft loop (`dialogues-daily-craft`) and groomed every Sunday by `dialogues-weekly-review`.

Priority meanings:
- **P0**: High-impact foundational gap (ship promptly, 1 item per run).
- **P1**: Strong UX, SEO, visual craft, or reliability upgrade (ship steadily).
- **P2**: Nice-to-have polish (only ship when it's clearly worthwhile; okay to skip/throttle).

---

## P0 — Foundational SEO & Shareability

- [x] **[SEO] Generate static `sitemap.xml`, `robots.txt`, and canonical/Open Graph metadata** (2026-12-09 — `tools/seo.py`, `site/robots.txt`, `site/sitemap.xml`, `WebSite`/`CreativeWorkSeries` JSON-LD in `site/index.html`)
  - Add a build/post-build step (e.g., in `tools/build.py` or a standalone `tools/seo.py`) that writes `site/robots.txt` and `site/sitemap.xml` listing `https://the-dialogues.com/` and every episode URL.
  - Add Open Graph (`og:title`, `og:description`, `og:type`, `og:url`, `og:site_name`) and Twitter Card tags plus `JSON-LD` (`WebSite` / `CreativeWorkSeries`) to `site/index.html`.
- [x] **[SEO] Pre-rendered per-episode static pages (`/<slug>/index.html`) for crawlers & social previews** (2026-12-09 — zero-redirect full-transcript SSR pages via `tools/permalinks.py`, `html:not(.js)` static view, scholarly footnotes, related dialogues, `Episode` JSON-LD, static homepage archive links, and `site/404.html`)
- [x] **[SEO] Per-episode OG share card images (1200×630 PNG)** (2026-12-09 — `tools/og.mjs`, `site/og.png`, `site/<slug>/og.png`, `summary_large_image`)
- [x] **[SEO/AEO/Distribution] Generate RSS feed (`site/feed.xml`), `llms.txt`, `llms-full.txt`, and per-episode Markdown mirrors (`site/<slug>/index.md`)** (2026-12-09 — `tools/seo.py`, linked from `<head>` and About & credits)

## P1 — UX, Visual Lenses, Mobile & Accessibility

- [x] **[UX/SEO] Support clean path URLs alongside hash URLs in `site/index.html`** (2026-12-08)
- [x] **[UI/Stages] Visual audit of `score`, `topo`, and `arch` lenses in Dark + Paper Light modes** (2026-12-12 — fixed `score` barline/speaker & playhead/turn-numeral overlaps, added `topo` cartographic label halos, marker-aware label collision avoidance, and mobile vertical spread, fixed `arch` spire/numeral collision and pill-strip spacing, and raised dark-mode concept star label contrast across all 7 lenses)
  - Use `tools/verify.mjs --screenshots` across desktop and mobile viewports to inspect label placement, neatline clipping, contrast, and concept star legibility across all 7 lenses.
- [x] **[UX/A11y] Keyboard focus, ARIA live regions, and screen-reader semantics** (2026-12-13 — added modal focus traps & focus restoration across Observatory, About, Transcript, and Stage menu; fixed Stage menu rebuild outside-click detachment bug; added `inert` gating on hidden dock/ghost-question/sidenote/overlays; added `<main>` landmark, `role="dialog"` / `aria-modal`, `radiogroup`/`radio` semantics, `aria-current="page"`, input/button `aria-label`s, live filter status `#obs-status`, `:focus-visible` outlines on inputs, and expanded `prefers-reduced-motion` support across CSS + WebGL/starfield)
  - Audit focus states, modal focus traps (Observatory, Transcript, Lens menu), `aria-label` coverage on icon-only controls, and reduced-motion (`prefers-reduced-motion`) behavior.
- [ ] **[UX/Mobile] Mobile Observatory, Transcript drawer, and safe-area polish**
  - Verify touch targets (>= 44px), portrait scroll behavior, pinned human prompt spacing, and audio playback resume on mobile Safari/Chrome viewports.
- [x] **[Archive] Observatory search, theme/lens filtering, and cross-episode concept links** (2026-12-10 — instant keyword search, lens pills, recurring-idea filters in Observatory, `"ideas"` in `index.json`, and cross-episode concept links in `#arc-card`)
  - As the archive grows past 15–30 daily episodes, make the Observatory effortless to browse (instant filter by keyword, visual lens, or shared concept).
- [x] **[Tooling] Fix `roman(n)` in `tools/build.py` for episodes >= 40** (2026-12-11 — extended `roman()` across `tools/build.py`, `tools/permalinks.py`, `tools/og.mjs`, and `site/index.html` through `M`/`CM`/`D`/`CD`/`C`/`XC`/`L`/`XL`, updated section numeral regex to `[IVXLCDM]+`, and refreshed permalinks)
  - Add `100: C`, `90: XC`, `50: L`, `40: XL` to `roman()` in `tools/build.py` so Roman numerals stay valid as the daily archive grows past XL.

## P2 — Performance, Audio & Polish

- [ ] **[Perf] Audit `site/index.html` load time, font preloading, and WebGL idle GPU usage**
  - Ensure animations pause cleanly when tab is hidden (`visibilitychange`) and font loading causes zero jarring layout shift.
- [ ] **[Audio] Smooth audio preloading for next turn & graceful offline/network-retry handling**
  - Preload turn `N+1` while turn `N` is playing to eliminate micro-gaps between turns on slower connections.
- [ ] **[Archive] Enrich older episodes (Dialogues I–IV) with `notes:` marginalia & verified `pairWith:` links**
  - Bring earlier episodes up to the same marginalia/constellation richness as Dialogues V–X.

---

## Completed

- [x] **[Foundation] Autonomous loop structure (`loop/`), `dialogues/inbox/`, and `tools/verify.mjs`** (2026-12-08)
