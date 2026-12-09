#!/usr/bin/env python3
"""
Generate static per-dialogue permalink entry pages at site/<slug>/index.html.

Each page provides HTTP 200 canonical, Open Graph, Twitter Card, and JSON-LD
metadata for crawlers and social link previews, then hands interactive browsers
straight into the player at the exact dialogue (preserving paragraph citations
such as /<slug>/#6c).

    python3 tools/permalinks.py
"""

from __future__ import annotations

import html
import json
import re
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
MARKER = "<!-- generated:permalinks -->"
RESERVED_SLUGS = {"episodes", "assets", "static", "videos", "tools", "dist"}
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def roman(n: int) -> str:
    vals = [
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I"),
    ]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


def fmt_date(iso: str) -> str:
    if not iso:
        return ""
    try:
        d = date.fromisoformat(iso[:10])
        return f"{d.strftime('%B')} {d.day}, {d.year}"
    except ValueError:
        return iso


def site_origin() -> str:
    cname = SITE / "CNAME"
    if cname.exists():
        domain = cname.read_text(encoding="utf-8").strip()
        if domain:
            return f"https://{domain}"
    return "https://the-dialogues.com"


def render_page(ep: dict, origin: str) -> str:
    slug = ep["slug"]
    series = ep.get("series") or "The Dialogues"
    title = ep.get("title") or slug
    summary = (ep.get("summary") or f"A philosophical dialogue from {series}.").strip()
    number = int(ep.get("number") or 1)
    date_iso = str(ep.get("date") or "")
    date_human = fmt_date(date_iso)
    speakers = ep.get("speakers") or {}
    human_label = speakers.get("human") or "Human"
    ai_label = speakers.get("ai") or "AI"

    canonical = f"{origin}/{slug}/"
    og_image = f"{origin}/{slug}/og.png"
    og_alt = f"{title} — {series}"
    page_title = f"{title} · {series}"
    meta_line_parts = [f"Dialogue {roman(number)}"]
    if date_human:
        meta_line_parts.append(date_human)
    meta_line_parts.append(f"{human_label} & {ai_label}")
    meta_line = " · ".join(meta_line_parts)

    ld = {
        "@context": "https://schema.org",
        "@type": "Episode",
        "name": title,
        "description": summary,
        "episodeNumber": number,
        "url": canonical,
        "image": og_image,
        "isPartOf": {
            "@type": "CreativeWorkSeries",
            "name": series,
            "url": f"{origin}/",
        },
    }
    if date_iso:
        ld["datePublished"] = date_iso
    ld_json = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")

    e = html.escape
    slug_js = json.dumps(slug)

    return f"""<!doctype html>
<html lang="en">
<head>
{MARKER}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(page_title)}</title>
<meta name="description" content="{e(summary)}">
<link rel="canonical" href="{e(canonical)}">
<link rel="icon" type="image/svg+xml" href="../favicon.svg">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{e(series)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(summary)}">
<meta property="og:url" content="{e(canonical)}">
<meta property="og:image" content="{e(og_image)}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(page_title)}">
<meta name="twitter:description" content="{e(summary)}">
<meta name="twitter:image" content="{e(og_image)}">
<meta name="twitter:image:alt" content="{e(og_alt)}">
<script type="application/ld+json">{ld_json}</script>
<style>
  html, body {{ margin: 0; min-height: 100%; background: #0e1013; color: #f0ede6; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; -webkit-font-smoothing: antialiased; }}
  html[data-theme="light"], html[data-theme="light"] body {{ background: #f5f3ee; color: #141413; }}
  main {{ max-width: 40rem; margin: 0 auto; padding: 4.5rem 1.5rem; line-height: 1.6; }}
  .js main {{ display: none; }}
  h1 {{ font-weight: 500; font-size: clamp(2rem, 5vw, 3.25rem); line-height: 1.08; letter-spacing: -0.025em; margin: 0 0 1rem; }}
  .summary {{ font-size: 1.125rem; opacity: 0.72; margin: 0 0 1.5rem; }}
  .meta {{ font-size: 0.875rem; opacity: 0.56; margin: 0 0 1.75rem; }}
  a {{ color: inherit; text-underline-offset: 0.25em; }}
</style>
<script>
(function () {{
  try {{
    var p = localStorage.getItem('bary.theme');
    var h = new Date().getHours();
    var t = (p === 'light' || p === 'dark') ? p : (h >= 7 && h < 19 ? 'light' : 'dark');
    if (t === 'light') document.documentElement.dataset.theme = 'light';
  }} catch (e) {{}}
  document.documentElement.className = 'js';
  var slug = {slug_js};
  var rawHash = (location.hash || '').replace(/^#/, '');
  var target = slug;
  if (rawHash) {{
    if (/^\\d+[a-z]?$/i.test(rawHash)) target = slug + '-' + rawHash.toLowerCase();
    else if (rawHash.toLowerCase().indexOf(slug + '-') === 0) target = rawHash;
  }}
  var base = location.pathname.endsWith('/') ? '../' : './';
  location.replace(base + '#' + encodeURIComponent(target));
}})();
</script>
</head>
<body>
<main>
  <h1>{e(title)}</h1>
  <p class="summary">{e(summary)}</p>
  <p class="meta">{e(series)} · {e(meta_line)}</p>
  <p><a href="../#{e(slug)}">Listen to this dialogue</a></p>
</main>
</body>
</html>
"""


def write_permalinks() -> list[str]:
    index_path = SITE / "episodes" / "index.json"
    if not index_path.exists():
        raise SystemExit(f"Missing {index_path}")
    data = json.loads(index_path.read_text(encoding="utf-8"))
    episodes = data.get("episodes") or []
    origin = site_origin()
    valid_slugs: set[str] = set()
    written: list[str] = []

    for ep in episodes:
        slug = str(ep.get("slug") or "").strip()
        if not slug or slug in RESERVED_SLUGS or not SLUG_RE.match(slug):
            raise SystemExit(f"Unsafe or invalid episode slug for permalink: {slug!r}")
        valid_slugs.add(slug)
        dest_dir = SITE / slug
        dest_dir.mkdir(parents=True, exist_ok=True)
        (dest_dir / "index.html").write_text(render_page(ep, origin), encoding="utf-8")
        written.append(slug)

    # Remove stale generated permalink directories if an episode was removed or renamed.
    for child in SITE.iterdir():
        if not child.is_dir() or child.name in valid_slugs or child.name in RESERVED_SLUGS:
            continue
        idx_file = child / "index.html"
        if idx_file.exists() and MARKER in idx_file.read_text(encoding="utf-8", errors="ignore"):
            shutil.rmtree(child)

    return written


def main() -> None:
    slugs = write_permalinks()
    print(f"Generated {len(slugs)} permalink page(s) in site/<slug>/index.html")


if __name__ == "__main__":
    main()
