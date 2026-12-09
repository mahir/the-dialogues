# The Dialogues

Spoken philosophical dialogues between a human and an AI, staged with synchronized typography, live chamber music, and seven interactive visual lenses.

## Audience & Use Scene

Curious readers and listeners visiting `the-dialogues.com` on desktop or mobile to hear sharp, concrete conversations about AI, mind, ethics, and human meaning—or to read and cite specific paragraphs like a printed play.

## Core Experience

- **Immediate entry:** Opens directly on the latest dialogue (or a deep-linked `/slug/` permalink) with its live visual stage above a minimal cover block (`Title`, one-sentence premise, primary `Listen` button with duration, `Read transcript`, and quiet colophon with `Older` / `Newer` switching).
- **Effortless browsing:** One click on `Dialogues` opens a clean, scannable exhibition index of all episodes—zero card clutter—with tabular numbering, crisp one-sentence premises, stage glyphs, durations, and copy-link icons.
- **Interactive stage & lenses:** Seven distinct real-time visual lenses (`score`, `topo`, `arch`, `fulcrum`, `prism`, `waves`, `orbit`), clickable concept stars/nodes with mention arcs, Stephanus-style citable transcript drawer, and PNG chart export.

## Editorial & Copy Standards

- Plain, concrete, human-edited prose. No repetitive "A human asks an AI..." summary boilerplate, no decorative em-dashes, no poetic UI jargon ("Ignite star", "Nocturne"), and no eyebrow kickers above headings.
- Spoken dialogue audio and transcript bodies are authored separately and never altered during UI passes.

## Engineering Invariants

- Static single-page player in `site/index.html` with zero runtime build step.
- Dual-theme parity (Dark Studio default + Light Gallery Stone) across desktop (`1440×900`) and mobile (`390×844`).
- Preserve headless video export (`tools/video.mjs`), static permalink generation (`tools/permalinks.py`), Claude artifact export (`tools/export_artifact.py`), and `node tools/verify.mjs`.
