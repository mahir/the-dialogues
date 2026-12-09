#!/usr/bin/env python3
"""
Generate static SEO discovery files (site/robots.txt and site/sitemap.xml)
from site/episodes/index.json and site/CNAME.

    python3 tools/seo.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

try:
    from permalinks import RESERVED_SLUGS, SLUG_RE, site_origin
except ImportError:
    from tools.permalinks import RESERVED_SLUGS, SLUG_RE, site_origin

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}")


def render_robots(origin: str) -> str:
    """Render robots.txt allowing full crawl and linking the XML sitemap."""
    return f"User-agent: *\nAllow: /\n\nSitemap: {origin}/sitemap.xml\n"


def _iso_date(value: object) -> str | None:
    s = str(value or "").strip()
    m = ISO_DATE_RE.match(s)
    return m.group(0) if m else None


def render_sitemap(episodes: list[dict], origin: str) -> str:
    """Render sitemap.xml with the homepage and every episode permalink."""
    dates = [d for ep in episodes if (d := _iso_date(ep.get("date")))]
    latest_date = max(dates) if dates else None

    entries: list[tuple[str, str | None, str, str]] = [
        (f"{origin}/", latest_date, "daily", "1.0"),
    ]
    for ep in episodes:
        slug = str(ep.get("slug") or "").strip()
        if not slug or slug in RESERVED_SLUGS or not SLUG_RE.match(slug):
            raise SystemExit(f"Unsafe or invalid episode slug for sitemap: {slug!r}")
        entries.append((f"{origin}/{slug}/", _iso_date(ep.get("date")), "monthly", "0.8"))

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, lastmod, changefreq, priority in entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{escape(loc)}</loc>")
        if lastmod:
            lines.append(f"    <lastmod>{escape(lastmod)}</lastmod>")
        lines.append(f"    <changefreq>{changefreq}</changefreq>")
        lines.append(f"    <priority>{priority}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def write_seo() -> int:
    """Write site/robots.txt and site/sitemap.xml, returning total sitemap URLs."""
    index_path = SITE / "episodes" / "index.json"
    if not index_path.exists():
        raise SystemExit(f"Missing {index_path}")
    data = json.loads(index_path.read_text(encoding="utf-8"))
    episodes = data.get("episodes") or []
    origin = site_origin()

    (SITE / "robots.txt").write_text(render_robots(origin), encoding="utf-8")
    (SITE / "sitemap.xml").write_text(render_sitemap(episodes, origin), encoding="utf-8")
    return len(episodes) + 1


def main() -> None:
    count = write_seo()
    print(f"Generated site/robots.txt and site/sitemap.xml ({count} URL(s))")


if __name__ == "__main__":
    main()
