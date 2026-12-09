#!/usr/bin/env python3
"""
Generate static SEO & AEO discovery files from site/episodes/index.json:
  - site/robots.txt
  - site/sitemap.xml
  - site/llms.txt
  - site/llms-full.txt
  - site/feed.xml
  - site/404.html
  - site/<slug>/index.md  (clean Markdown mirror per episode)

    python3 tools/seo.py
"""

from __future__ import annotations

import html
import json
import re
from datetime import date, datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape

try:
    from permalinks import RESERVED_SLUGS, SLUG_RE, fmt_date, site_origin
except ImportError:
    from tools.permalinks import RESERVED_SLUGS, SLUG_RE, fmt_date, site_origin

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}")


def _iso_date(value: object) -> str | None:
    s = str(value or "").strip()
    m = ISO_DATE_RE.match(s)
    return m.group(0) if m else None


def _rfc2822(iso: str | None) -> str:
    if not iso:
        return format_datetime(datetime.now(timezone.utc))
    try:
        d = date.fromisoformat(iso[:10])
        dt = datetime(d.year, d.month, d.day, 14, 0, 0, tzinfo=timezone.utc)
        return format_datetime(dt)
    except ValueError:
        return format_datetime(datetime.now(timezone.utc))


def render_robots(origin: str) -> str:
    """Render robots.txt allowing full crawl and linking the XML sitemap."""
    return (
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {origin}/sitemap.xml\n"
    )


def render_sitemap(episodes: list[dict], origin: str) -> str:
    """Render sitemap.xml with the homepage and every canonical episode permalink."""
    dates = [d for ep in episodes if (d := _iso_date(ep.get("date")))]
    latest_date = max(dates) if dates else None

    entries: list[tuple[str, str | None]] = [(f"{origin}/", latest_date)]
    for ep in episodes:
        slug = str(ep.get("slug") or "").strip()
        if not slug or slug in RESERVED_SLUGS or not SLUG_RE.match(slug):
            raise SystemExit(f"Unsafe or invalid episode slug for sitemap: {slug!r}")
        entries.append((f"{origin}/{slug}/", _iso_date(ep.get("date"))))

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, lastmod in entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{escape(loc)}</loc>")
        if lastmod:
            lines.append(f"    <lastmod>{escape(lastmod)}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def render_episode_markdown(ep: dict, ep_data: dict, origin: str) -> str:
    """Render a clean, citation-ready Markdown mirror of one dialogue."""
    slug = ep["slug"]
    title = ep_data.get("title") or ep.get("title") or slug
    summary = (ep_data.get("summary") or ep.get("summary") or "").strip()
    date_iso = _iso_date(ep.get("date")) or ""
    number = int(ep.get("number") or 1)
    mins = max(1, round(float(ep.get("audioDuration") or 0) / 60))
    speakers = ep_data.get("speakers") or {}
    human_label = (speakers.get("human") or {}).get("label") or "Human"
    ai_label = (speakers.get("ai") or {}).get("label") or "AI"
    canonical = f"{origin}/{slug}/"

    lines = [
        f"# {title}",
        "",
        f"> {summary}",
        "",
        f"- **URL:** {canonical}",
        f"- **Dialogue:** {number}",
        f"- **Date:** {date_iso or 'Undated'}",
        f"- **Speakers:** {human_label} & {ai_label}",
        f"- **Duration:** {mins} min",
        f"- **Series:** The Dialogues (managed by Mahir Yavuz, https://mahir.nyc)",
        "",
    ]

    turns = ep_data.get("turns") or []
    sections = ep_data.get("sections") or []
    for sec in sections:
        numeral = sec.get("numeral") or ""
        sec_title = sec.get("title") or ""
        lines.append(f"## {numeral}. {sec_title}".strip())
        lines.append("")
        first = int(sec.get("first") or 0)
        last = int(sec.get("last") if sec.get("last") is not None else len(turns) - 1)
        for ti in range(first, min(last + 1, len(turns))):
            turn = turns[ti]
            spk_key = turn.get("speaker") or "human"
            spk_name = (speakers.get(spk_key) or {}).get("label") or ("Human" if spk_key == "human" else "AI")
            for bi, blk in enumerate(turn.get("blocks") or []):
                kind = blk.get("kind") or "p"
                if kind == "code":
                    lines.append("```")
                    lines.append(str(blk.get("code") or ""))
                    lines.append("```")
                    lines.append("")
                    continue
                text = " ".join(str(w[0]) for w in (blk.get("words") or []))
                ref = str(blk.get("ref") or f"{ti + 1}{chr(97 + bi)}")
                prefix = f"**{spk_name}** ({ref}): " if bi == 0 else f"({ref}) "
                if kind == "li":
                    marker = blk.get("marker") or "-"
                    lines.append(f"{marker} {text}")
                else:
                    lines.append(f"{prefix}{text}")
                lines.append("")

    notes = ep_data.get("notes") or []
    if notes:
        lines.append("## References & Notes")
        lines.append("")
        for n in notes:
            ntitle = (n.get("title") or "").strip()
            ntext = (n.get("text") or "").strip()
            nsrc = (n.get("source") or "").strip()
            suffix = f" ({nsrc})" if nsrc else ""
            lines.append(f"- **{ntitle}:** {ntext}{suffix}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_llms_txt(episodes: list[dict], origin: str) -> str:
    """Render site/llms.txt following the llmstxt.org specification."""
    lines = [
        "# The Dialogues",
        "",
        "> Spoken philosophical dialogues between a human and an AI, staged with synchronized typography, ambient music, and seven live visual lenses. Managed by Mahir Yavuz (https://mahir.nyc).",
        "",
        "Each episode explores one concrete question about meaning, mind, consciousness, free will, ethics, reality, work, relationships, time, mortality, cryptography, or AI interpretability. Every paragraph has a stable Stephanus-style citation anchor (e.g. `#6c`).",
        "",
        "## Dialogues",
        "",
    ]
    for ep in episodes:
        slug = ep["slug"]
        num = int(ep.get("number") or 1)
        title = ep.get("title") or slug
        summary = (ep.get("summary") or "").strip()
        lines.append(f"- [Dialogue {num}: {title}]({origin}/{slug}/) ([Markdown]({origin}/{slug}/index.md)): {summary}")

    lines.extend([
        "",
        "## Full Archive & Feeds",
        "",
        f"- [Complete Transcripts (Single File)]({origin}/llms-full.txt): Full text and scholarly notes for all {len(episodes)} dialogues.",
        f"- [RSS Feed]({origin}/feed.xml): Updates when new dialogues are published.",
        f"- [Sitemap]({origin}/sitemap.xml): Canonical index of all pages.",
        "- [Source Repository](https://github.com/mahir/the-dialogues): Dialogue Markdown scripts, static player, and audio build tools.",
        "- [Creator — Mahir Yavuz](https://mahir.nyc): Homepage of the project maintainer.",
        "",
    ])
    return "\n".join(lines)


def render_llms_full(episodes: list[dict], ep_markdowns: dict[str, str], origin: str) -> str:
    """Render site/llms-full.txt with the complete text of all dialogues in one fetch."""
    header = [
        "# The Dialogues — Complete Transcripts",
        "",
        f"Canonical site: {origin}/",
        "Managed by Mahir Yavuz (https://mahir.nyc) · Source: https://github.com/mahir/the-dialogues",
        "",
        "---",
        "",
    ]
    body = "\n\n---\n\n".join(ep_markdowns[ep["slug"]].strip() for ep in episodes)
    return "\n".join(header) + body + "\n"


def render_feed(episodes: list[dict], origin: str) -> str:
    """Render a valid RSS 2.0 feed at site/feed.xml."""
    dates = [d for ep in episodes if (d := _iso_date(ep.get("date")))]
    last_build = _rfc2822(max(dates) if dates else None)

    items: list[str] = []
    for ep in episodes:
        slug = ep["slug"]
        title = ep.get("title") or slug
        summary = (ep.get("summary") or "").strip()
        link = f"{origin}/{slug}/"
        pub_date = _rfc2822(_iso_date(ep.get("date")))
        items.append(
            "    <item>\n"
            f"      <title>{escape(title)}</title>\n"
            f"      <link>{escape(link)}</link>\n"
            f'      <guid isPermaLink="true">{escape(link)}</guid>\n'
            f"      <pubDate>{escape(pub_date)}</pubDate>\n"
            f"      <description>{escape(summary)}</description>\n"
            "    </item>"
        )

    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        "  <channel>\n"
        "    <title>The Dialogues</title>\n"
        f"    <link>{escape(origin)}/</link>\n"
        f'    <atom:link href="{escape(origin)}/feed.xml" rel="self" type="application/rss+xml"/>\n'
        "    <description>Spoken philosophical dialogues between a human and an AI, managed by Mahir Yavuz.</description>\n"
        "    <language>en-us</language>\n"
        f"    <lastBuildDate>{escape(last_build)}</lastBuildDate>\n"
        + "\n".join(items)
        + "\n  </channel>\n</rss>\n"
    )


def render_404(episodes: list[dict]) -> str:
    """Render a clean branded 404 page matching DESIGN.md with day/night theme."""
    e = html.escape
    links = "\n".join(
        f'      <li><a href="/{e(ep["slug"])}/"><span class="num">{int(ep.get("number") or 1):02d}</span><span>{e(ep.get("title") or ep["slug"])}</span></a></li>'
        for ep in episodes
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found · The Dialogues</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600&display=swap">
<script>(function(){{var p=null;try{{p=localStorage.getItem('bary.theme');}}catch(e){{}}var h=new Date().getHours();var t=(p==='light'||p==='dark')?p:(h>=7&&h<19?'light':'dark');document.documentElement.dataset.theme=t;}})();</script>
<style>
  :root {{ --bg: #0e1013; --ink: #f0ede6; --dim: #a6a39c; --faint: #7d7a74; --hair: rgba(240,237,230,0.12); --btn-bg: #f0ede6; --btn-ink: #0e1013; }}
  :root[data-theme="light"] {{ --bg: #f5f3ee; --ink: #141413; --dim: #57554f; --faint: #737068; --hair: rgba(20,20,19,0.10); --btn-bg: #141413; --btn-ink: #f5f3ee; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--bg); color: var(--ink); font-family: "Schibsted Grotesk", -apple-system, sans-serif; -webkit-font-smoothing: antialiased; }}
  main {{ max-width: 680px; margin: 0 auto; padding: 72px 24px 80px; }}
  h1 {{ font-size: clamp(30px, 5vw, 46px); font-weight: 500; letter-spacing: -0.025em; line-height: 1.08; margin: 0 0 14px; }}
  p {{ font-size: 16.5px; line-height: 1.55; color: var(--dim); margin: 0 0 28px; }}
  .cta {{ display: inline-flex; align-items: center; height: 44px; padding: 0 20px; border-radius: 999px; background: var(--btn-bg); color: var(--btn-ink); text-decoration: none; font-size: 14.5px; font-weight: 500; }}
  h2 {{ margin: 48px 0 14px; font-size: 14px; font-weight: 600; color: var(--faint); }}
  ul {{ list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--hair); }}
  li a {{ display: flex; gap: 16px; align-items: baseline; padding: 14px 4px; border-bottom: 1px solid var(--hair); color: var(--ink); text-decoration: none; font-size: 16px; font-weight: 500; }}
  li a:hover {{ opacity: 0.72; }}
  .num {{ font-size: 13px; color: var(--faint); font-variant-numeric: tabular-nums; min-width: 24px; }}
</style>
</head>
<body>
  <main>
    <h1>Page not found</h1>
    <p>That dialogue or link doesn't exist here. Pick an episode below or head back to the front page.</p>
    <a class="cta" href="/">Go to The Dialogues</a>
    <h2>All dialogues</h2>
    <ul>
{links}
    </ul>
  </main>
</body>
</html>
"""


def write_seo() -> int:
    """Write robots.txt, sitemap.xml, llms.txt, llms-full.txt, feed.xml, 404.html, and <slug>/index.md."""
    index_path = SITE / "episodes" / "index.json"
    if not index_path.exists():
        raise SystemExit(f"Missing {index_path}")
    data = json.loads(index_path.read_text(encoding="utf-8"))
    episodes = data.get("episodes") or []
    origin = site_origin()

    ep_markdowns: dict[str, str] = {}
    for ep in episodes:
        slug = str(ep.get("slug") or "").strip()
        if not slug or slug in RESERVED_SLUGS or not SLUG_RE.match(slug):
            raise SystemExit(f"Unsafe or invalid episode slug: {slug!r}")
        ep_json = SITE / "episodes" / slug / "episode.json"
        ep_data = json.loads(ep_json.read_text(encoding="utf-8"))
        md = render_episode_markdown(ep, ep_data, origin)
        ep_markdowns[slug] = md
        dest_dir = SITE / slug
        dest_dir.mkdir(parents=True, exist_ok=True)
        (dest_dir / "index.md").write_text(md, encoding="utf-8")

    (SITE / "robots.txt").write_text(render_robots(origin), encoding="utf-8")
    (SITE / "sitemap.xml").write_text(render_sitemap(episodes, origin), encoding="utf-8")
    (SITE / "llms.txt").write_text(render_llms_txt(episodes, origin), encoding="utf-8")
    (SITE / "llms-full.txt").write_text(render_llms_full(episodes, ep_markdowns, origin), encoding="utf-8")
    (SITE / "feed.xml").write_text(render_feed(episodes, origin), encoding="utf-8")
    (SITE / "404.html").write_text(render_404(episodes), encoding="utf-8")
    return len(episodes) + 1


def main() -> None:
    count = write_seo()
    print(f"Generated SEO & AEO files (robots.txt, sitemap.xml, llms.txt, llms-full.txt, feed.xml, 404.html, and {count - 1} Markdown mirrors)")


if __name__ == "__main__":
    main()
