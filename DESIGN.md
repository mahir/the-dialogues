---
name: The Dialogues
description: Contemporary listening exhibition and printed-play typography for spoken human-AI dialogues.
colors:
  void-dark: "#0e1013"
  panel-dark: "#15181d"
  panel-elev-dark: "#1b1f26"
  ink-dark: "#f0ede6"
  ink-dim-dark: "#a6a39c"
  ink-faint-dark: "#7d7a74"
  void-light: "#f5f3ee"
  panel-light: "#ffffff"
  ink-light: "#141413"
  ink-dim-light: "#57554f"
  ink-faint-light: "#737068"
  human-dark: "#e8a264"
  ai-dark: "#8db9e6"
  shared-dark: "#dcc79c"
  human-light: "#b84e22"
  ai-light: "#205482"
  shared-light: "#88672e"
typography:
  display:
    fontFamily: "\"Schibsted Grotesk\", -apple-system, BlinkMacSystemFont, \"Segoe UI\", sans-serif"
    fontSize: "clamp(32px, 4.4vw, 56px)"
    fontWeight: 500
    lineHeight: 1.07
    letterSpacing: "-0.028em"
  ui:
    fontFamily: "\"Schibsted Grotesk\", -apple-system, BlinkMacSystemFont, \"Segoe UI\", sans-serif"
    fontSize: "14px"
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: "0em"
  reading:
    fontFamily: "\"Source Serif 4\", Georgia, \"Times New Roman\", serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.66
    letterSpacing: "0em"
  mono:
    fontFamily: "ui-monospace, \"SF Mono\", Menlo, Consolas, monospace"
    fontSize: "12px"
    fontWeight: 400
    lineHeight: 1.3
    letterSpacing: "0em"
rounded:
  sm: "6px"
  md: "10px"
  lg: "12px"
  pill: "999px"
spacing:
  xs: "8px"
  sm: "14px"
  md: "24px"
  lg: "40px"
components:
  button-primary:
    backgroundColor: "{colors.ink-dark}"
    textColor: "{colors.void-dark}"
    rounded: "{rounded.pill}"
    height: "48px"
    padding: "0 22px"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink-dark}"
    rounded: "{rounded.pill}"
    height: "48px"
    padding: "0 20px"
---

## Overview

The Dialogues uses a contemporary listening-room and exhibition-catalogue aesthetic: a live kinetic stage in the upper half of the viewport paired with unhurried humanist-grotesk interface typography (`Schibsted Grotesk`) and an optical literary serif (`Source Serif 4`) reserved exclusively for spoken dialogue and transcript prose.

## Colors

- **Automatic day/night theme:** Defaults to `Auto`—**Light** during daytime (`07:00–18:59` local time) and **Dark** at night (`19:00–06:59`)—with one-click manual override in the header and an `Auto / Light / Dark` switch in the Stage menu. Headless video export (`tools/video.mjs`) stays in Dark mode.
- **Dark Studio (night):** Warm obsidian-slate ground (`#0e1013`), solid elevated surfaces (`#15181d`), bone-white ink (`#f0ede6`), muted warm neutrals (`#a6a39c`, `#7d7a74`), and hairline borders (`rgba(240, 237, 230, 0.11)`).
- **Light Gallery Stone (day):** Crisp neutral stone ground (`#f5f3ee`), pure white elevated panels (`#ffffff`), carbon ink (`#141413`), and muted stone neutrals (`#57554f`, `#737068`).
- **Speaker voices:** Warm ochre/vermilion for Human (`#e8a264` dark / `#b84e22` light), steel cerulean/cobalt for AI (`#8db9e6` dark / `#205482` light), muted sand/brass for shared ideas (`#dcc79c` dark / `#88672e` light). Stage lenses shift the canvas ground slightly while keeping UI tokens steady.

## Typography

- **Interface, Navigation & Display (`Schibsted Grotesk`):** Sentence case everywhere. Tight display tracking (`-0.028em`) for headlines and titles; clean `14px` medium weight for navigation and controls. Never condensed, never widely tracked uppercase.
- **Spoken Lines & Transcript (`Source Serif 4`):** Optical reading serif used strictly for the dialogue itself—italic for the human voice, roman for the AI voice—at a comfortable 60–70ch reading measure.
- **Data & Citations (`ui-monospace`):** Reserved strictly for timecodes (`02:14 / 07:22`), Stephanus paragraph references (`4b`), and transcript code blocks. Never used as decorative chrome or navigation labels.

## Layout

- **Header:** Single calm bar with `The Dialogues` wordmark on the left (plus current title during playback only) and primary actions on the right (`Dialogues <count>`, `Transcript`, `Stage`, direct theme toggle, and copy-link icon).
- **Cover:** Stage breathes in the upper half; lower column (`max-width: 680px`) holds exactly four elements—Title, one-sentence premise, primary `Listen` + `Read transcript` buttons, and a single quiet colophon row with `Older` / `Newer` switching.
- **All Dialogues Index:** Full-surface editorial list (`max-width: 860px`) separated by `1px` rules—aligned tabular numbers, generous title and one-sentence blurb, subtle stage glyph, duration, and hover-revealed copy link. Never a multi-column card grid.
- **Transcript Drawer:** Solid `560px` reading sheet on the right with clear speaker dots, tabular Stephanus refs, and full-bordered inline scholarly notes.

## Elevation & Depth

- All overlays, popovers, drawers, and tooltips use solid architectural surfaces (`var(--panel)`) with `1px` hairline borders and real soft offset shadows (`--shadow-lg`). No frosted-glass `backdrop-filter` blur decoration.

## Shapes

- Pill buttons (`999px`) for primary/secondary actions and navigation controls; crisp `10px–12px` radii for popovers, cards, and notes; full-width ruled rows for the dialogues catalogue.

## Components

- **Primary Play CTA:** High-contrast inverted pill (`#f0ede6` on `#0e1013` in Dark; `#141413` on `#f5f3ee` in Light) combining play icon, `Listen`, and a subtle hairline-separated duration (`7 min`).
- **Stage Popover:** Solid menu for Dark/Light appearance, live switching across the 7 visual lenses with SVG previews, and ambient score / companion overlay / fullscreen / copy-link options.
- **Transport Dock:** Solid Play/Pause circle, Prev/Next turn buttons, SVG tension-and-speaker timeline scrubber, mute, speed toggle (`1×`), and tabular timecode.

## Do's and Don'ts

- **Do** keep every surface calm, legible, and sentence-cased with generous negative space.
- **Do** preserve dual-theme parity and zero horizontal overflow on desktop and mobile.
- **Don't** add eyebrow kickers above headings (`Archive`, `DIALOGUE XII · DATE · MODEL`).
- **Don't** replace the dialogues index with rounded card grids or repeat metadata across header, cover, and colophon.
- **Don't** use monospace fonts for UI chrome, frosted-glass blur for panels, or one-sided accent borders on boxes.
