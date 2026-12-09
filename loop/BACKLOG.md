# The Dialogues — Improvement Backlog

Prioritized queue for the adaptive daily Craft loop (`dialogues-daily-craft`) and groomed every Sunday by `dialogues-weekly-review`.

Priority meanings:
- **P0**: High-impact foundational gap (ship promptly, 1 item per run).
- **P1**: Strong UX, SEO, visual craft, or reliability upgrade (ship steadily).
- **P2**: Nice-to-have polish (only ship when it's clearly worthwhile; okay to skip/throttle).

---

## P0 — Foundational SEO & Shareability

- [ ] **[SEO] Generate static `sitemap.xml`, `robots.txt`, and canonical/Open Graph metadata**
  - Add a build/post-build step (e.g., in `tools/build.py` or a standalone `tools/seo.py`) that writes `site/robots.txt` and `site/sitemap.xml` listing `https://the-dialogues.com/` and every episode URL.
  - Add Open Graph (`og:title`, `og:description`, `og:type`, `og:url`, `og:site_name`) and Twitter Card tags plus `JSON-LD` (`WebSite` / `CreativeWorkSeries`) to `site/index.html`.
- [ ] **[SEO] Pre-rendered per-episode static pages (`/episodes/<slug>/index.html` or `/<slug>/index.html`) for crawlers & social previews**
  - Currently `site/index.html` is a hash-routed SPA (`#slug`), so search engines and social platforms (X, HN, Reddit, Discord) only see the generic homepage `<title>` and no episode text.
  - Generate lightweight static HTML entry pages per episode with unique `<title>`, `<meta name="description">`, OG/Twitter tags, `JSON-LD` (`PodcastEpisode` + full transcript text in semantic `<main>`/`<noscript>`), and clean redirect/handoff into the interactive player (while preserving `#slug` and `#slug-6c` deep links!).
- [ ] **[SEO] Per-episode OG share card images (1200×630 PNG)**
  - Generate crisp, editorial dark-mode OG preview cards per episode (title, episode Roman numeral, summary, tension curve / constellation motif) so sharing any episode link on X, HN, Slack, or iMessage looks unmistakable.
- [ ] **[SEO/Distribution] Generate an RSS / Atom feed (`site/feed.xml`)**
  - Include episode title, date, summary, canonical link, and optional enclosure/transcript excerpt so readers and aggregators can subscribe to new daily dialogues.

## P1 — UX, Visual Lenses, Mobile & Accessibility

- [ ] **[UX/SEO] Support clean path URLs alongside hash URLs in `site/index.html`**
  - Ensure sharing `https://the-dialogues.com/<slug>/` or `#<slug>` both open the exact episode seamlessly and update `document.title` + `history.replaceState` cleanly without breaking GitHub Pages static routing or Claude artifact export.
- [ ] **[UI/Stages] Visual audit of `score`, `topo`, and `arch` lenses in Dark + Paper Light modes**
  - Use `tools/verify.mjs --screenshots` across desktop and mobile viewports to inspect label placement, neatline clipping, contrast, and concept star legibility across all 7 lenses.
- [ ] **[UX/A11y] Keyboard focus, ARIA live regions, and screen-reader semantics**
  - Audit focus states, modal focus traps (Observatory, Transcript, Lens menu), `aria-label` coverage on icon-only controls, and reduced-motion (`prefers-reduced-motion`) behavior.
- [ ] **[UX/Mobile] Mobile Observatory, Transcript drawer, and safe-area polish**
  - Verify touch targets (>= 44px), portrait scroll behavior, pinned human prompt spacing, and audio playback resume on mobile Safari/Chrome viewports.
- [ ] **[Archive] Observatory search, theme/lens filtering, and cross-episode concept links**
  - As the archive grows past 15–30 daily episodes, make the Observatory effortless to browse (instant filter by keyword, visual lens, or shared concept).
- [ ] **[Tooling] Fix `roman(n)` in `tools/build.py` for episodes >= 40**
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
