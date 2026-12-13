#!/usr/bin/env python3
"""
Generate zero-redirect static per-dialogue pages at site/<slug>/index.html
and pre-render crawlable episode links into site/index.html.

Each episode page serves HTTP 200 directly at /<slug>/ with zero JS redirect,
complete semantic transcript + scholarly notes + related dialogues in the initial
HTML for search engines and AI crawlers, and boots the full interactive player
in place for human visitors.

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
RESERVED_SLUGS = {"episodes", "assets", "static", "videos", "tools", "dist", "og"}
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def roman(n: int) -> str:
    vals = [
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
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


def fmt_date(iso: str, short: bool = False) -> str:
    if not iso:
        return ""
    try:
        d = date.fromisoformat(iso[:10])
        mo = d.strftime("%b") if short else d.strftime("%B")
        return f"{mo} {d.day}, {d.year}"
    except ValueError:
        return iso


def site_origin() -> str:
    cname = SITE / "CNAME"
    if cname.exists():
        domain = cname.read_text(encoding="utf-8").strip()
        if domain:
            return f"https://{domain}"
    return "https://the-dialogues.com"


def _replace_marker(doc: str, name: str, replacement: str) -> str:
    pattern = re.compile(rf"<!-- {re.escape(name)} -->.*?<!-- /{re.escape(name)} -->", re.S)
    new_doc, count = pattern.subn(lambda _: f"<!-- {name} -->{replacement}<!-- /{name} -->", doc, count=1)
    if count != 1:
        raise SystemExit(f"Missing marker <!-- {name} --> in site/index.html")
    return new_doc


def _replace_block(doc: str, start: str, end: str, replacement: str) -> str:
    pattern = re.compile(rf"{re.escape(start)}.*?{re.escape(end)}", re.S)
    new_doc, count = pattern.subn(lambda _: f"{start}\n{replacement}\n{end}", doc, count=1)
    if count != 1:
        raise SystemExit(f"Missing marker {start}..{end} in site/index.html")
    return new_doc


def render_archive_html(episodes: list[dict], current_slug: str | None = None) -> str:
    """Render static crawlable archive rows with real <a href='/<slug>/'> links."""
    e = html.escape
    rows: list[str] = []
    for ep in episodes:
        slug = ep["slug"]
        mins = max(1, round(float(ep.get("audioDuration") or 0) / 60))
        num = f"{int(ep.get('number') or 1):02d}"
        is_cur = slug == current_slug
        dot = '<span class="or-dot" aria-hidden="true"></span>' if is_cur else ""
        cur_attr = ' aria-current="page"' if is_cur else ""
        rows.append(
            f'<article class="obs-row{" cur" if is_cur else ""}" data-slug="{e(slug)}">'
            f'<div class="or-num">{dot}<span>{num}</span></div>'
            f'<div class="or-main">'
            f'<h3 class="or-title"><a class="oc-link" href="/{e(slug)}/" data-slug="{e(slug)}"{cur_attr}>{e(ep.get("title") or slug)}</a></h3>'
            f'<p class="or-sum">{e((ep.get("summary") or "").strip())}</p>'
            f"</div>"
            f'<div class="or-aside"><span class="or-dur">{mins} min</span></div>'
            f"</article>"
        )
    return "\n".join(rows)


def _related_episodes(ep: dict, ep_data: dict, episodes: list[dict], all_concepts: dict[str, set[str]]) -> list[dict]:
    """Pick up to 3 related episodes using pairWith first, then shared concept overlap."""
    slug = ep["slug"]
    by_slug = {x["slug"]: x for x in episodes}
    picked: list[dict] = []
    seen = {slug}

    pair = ep.get("pairWith") or ep_data.get("pairWith")
    if pair and pair in by_slug and pair not in seen:
        picked.append(by_slug[pair])
        seen.add(pair)

    mine = all_concepts.get(slug, set())
    scored: list[tuple[int, int, dict]] = []
    for other in episodes:
        oslug = other["slug"]
        if oslug in seen:
            continue
        overlap = len(mine & all_concepts.get(oslug, set()))
        scored.append((overlap, int(other.get("number") or 0), other))
    scored.sort(key=lambda t: (t[0], t[1]), reverse=True)
    for _, _, other in scored:
        if len(picked) >= 3:
            break
        picked.append(other)
    return picked


def render_transcript_html(ep: dict, ep_data: dict, related: list[dict]) -> str:
    """Render complete semantic HTML transcript, scholarly footnotes, and related links."""
    e = html.escape
    slug = ep["slug"]
    title = ep_data.get("title") or ep.get("title") or slug
    date_short = fmt_date(str(ep_data.get("date") or ep.get("date") or ""), short=True)
    speakers = ep_data.get("speakers") or {}
    human_label = (speakers.get("human") or {}).get("label") or "Human"
    ai_label = (speakers.get("ai") or {}).get("label") or "AI"
    notes = ep_data.get("notes") or []

    parts: list[str] = [
        f'<h2 class="t-title">{e(title)}</h2>',
        f'<p class="t-meta">Dialogue {int(ep.get("number") or 1)}'
        + (f" · {e(date_short)}" if date_short else "")
        + f" · {e(human_label)} &amp; {e(ai_label)}</p>",
    ]

    sections = ep_data.get("sections") or []
    turns = ep_data.get("turns") or []

    for sec in sections:
        numeral = sec.get("numeral") or ""
        sec_title = sec.get("title") or ""
        parts.append(f'<section class="tsec"><h3><span class="num">{e(numeral)}</span>{e(sec_title)}</h3>')
        first = int(sec.get("first") or 0)
        last = int(sec.get("last") if sec.get("last") is not None else len(turns) - 1)
        for ti in range(first, min(last + 1, len(turns))):
            turn = turns[ti]
            spk_key = turn.get("speaker") or "human"
            spk_name = (speakers.get(spk_key) or {}).get("label") or ("Human" if spk_key == "human" else "AI")
            parts.append(f'<article class="tturn {e(spk_key)}" data-turn="{ti}"><div class="tspk">{e(spk_name)}</div>')
            for bi, blk in enumerate(turn.get("blocks") or []):
                kind = blk.get("kind") or "p"
                if kind == "code":
                    parts.append(f'<pre class="tcode"><code>{e(blk.get("code") or "")}</code></pre>')
                    continue
                words_html: list[str] = []
                for w in blk.get("words") or []:
                    s = e(str(w[0]))
                    flags = int(w[4]) if len(w) > 4 else 0
                    concept_idx = int(w[3]) if len(w) > 3 else -1
                    if flags & 1:
                        s = f"<em>{s}</em>"
                    if flags & 2:
                        s = f"<strong>{s}</strong>"
                    if concept_idx >= 0:
                        s = f'<span class="cw">{s}</span>'
                    words_html.append(s)
                body = " ".join(words_html)
                tag = "h4" if kind == "h" else "p"
                ref = str(blk.get("ref") or f"{ti + 1}{chr(97 + bi)}")
                marker = f'<span class="mk">{e(blk.get("marker") or "•")}</span> ' if kind == "li" else ""
                parts.append(
                    f'<div class="tblk {e(kind)}" id="ref-{e(ref)}">'
                    f'<span class="ref-col"><span class="ref">{e(ref)}</span></span>'
                    f"<{tag}>{marker}{body}</{tag}></div>"
                )
                for n in notes:
                    if n.get("ti") == ti and n.get("bi") == bi:
                        src = f'<p class="tn-s">{e(n["source"])}</p>' if n.get("source") else ""
                        parts.append(
                            f'<aside class="tnote"><div class="tn-k">{e(n.get("title") or "")}</div>'
                            f'<p class="tn-b">{e(n.get("text") or "")}</p>{src}</aside>'
                        )
            parts.append("</article>")
        parts.append("</section>")

    if related:
        rel_items = "\n".join(
            f'<li><a href="/{e(r["slug"])}/">{e(r.get("title") or r["slug"])}</a></li>' for r in related
        )
        parts.append(
            f'<nav class="t-related" aria-label="Related dialogues">'
            f"<h3>Related dialogues</h3>"
            f"<ul>{rel_items}</ul>"
            f'<p class="t-note"><a href="/{e(slug)}/index.md">Plain Markdown transcript</a> · <a href="/">All dialogues</a></p>'
            f"</nav>"
        )

    return "\n".join(parts)


def render_episode_head(ep: dict, ep_data: dict, origin: str) -> str:
    """Build rich per-episode SEO, Open Graph, Twitter, alternate links, and JSON-LD."""
    e = html.escape
    slug = ep["slug"]
    series = ep.get("series") or "The Dialogues"
    title = ep.get("title") or slug
    summary = (ep.get("summary") or f"A philosophical dialogue from {series}.").strip()
    number = int(ep.get("number") or 1)
    date_iso = str(ep.get("date") or "")
    mins = max(1, round(float(ep.get("audioDuration") or 0) / 60))

    canonical = f"{origin}/{slug}/"
    og_image = f"{origin}/{slug}/og.png"
    og_alt = f"{title} — {series}"
    page_title = f"{title} · {series}"

    concepts = [str(c.get("label") or "").strip() for c in (ep_data.get("concepts") or []) if c.get("label")]
    citations = [
        {
            "@type": "CreativeWork",
            "name": n.get("title") or "",
            **({"publisher": n["source"]} if n.get("source") else {}),
            **({"description": n["text"]} if n.get("text") else {}),
        }
        for n in (ep_data.get("notes") or [])
        if n.get("title")
    ]

    ld: dict = {
        "@context": "https://schema.org",
        "@type": "Episode",
        "@id": f"{canonical}#episode",
        "name": title,
        "headline": title,
        "description": summary,
        "episodeNumber": number,
        "url": canonical,
        "image": og_image,
        "inLanguage": "en",
        "timeRequired": f"PT{mins}M",
        "creator": {
            "@type": "Person",
            "name": "Mahir Yavuz",
            "url": "https://mahir.nyc",
            "sameAs": ["https://github.com/mahir"],
        },
        "isPartOf": {
            "@type": "CreativeWorkSeries",
            "name": series,
            "url": f"{origin}/",
        },
    }
    if date_iso:
        ld["datePublished"] = date_iso
    if concepts:
        ld["keywords"] = ", ".join(concepts)
    if citations:
        ld["citation"] = citations

    ld_json = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")

    return "\n".join([
        MARKER,
        f'<link rel="canonical" id="canonical-link" href="{e(canonical)}">',
        f'<link rel="alternate" type="text/markdown" title="Markdown transcript" href="/{e(slug)}/index.md">',
        '<link rel="alternate" type="application/rss+xml" title="The Dialogues RSS Feed" href="/feed.xml">',
        '<link rel="alternate" type="text/plain" title="LLMs Context" href="/llms.txt">',
        '<meta property="og:type" content="article">',
        f'<meta property="og:site_name" content="{e(series)}">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(summary)}">',
        f'<meta property="og:url" content="{e(canonical)}">',
        f'<meta property="og:image" content="{e(og_image)}">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{e(og_alt)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(page_title)}">',
        f'<meta name="twitter:description" content="{e(summary)}">',
        f'<meta name="twitter:image" content="{e(og_image)}">',
        f'<meta name="twitter:image:alt" content="{e(og_alt)}">',
        f'<script type="application/ld+json">{ld_json}</script>',
        "<script>window.__ROOT='../';</script>",
    ])


def render_page(
    template: str,
    ep: dict,
    ep_data: dict,
    episodes: list[dict],
    related: list[dict],
    origin: str,
) -> str:
    e = html.escape
    slug = ep["slug"]
    series = ep.get("series") or "The Dialogues"
    title = ep.get("title") or slug
    summary = (ep.get("summary") or f"A philosophical dialogue from {series}.").strip()
    number = int(ep.get("number") or 1)
    short_date = fmt_date(str(ep.get("date") or ""), short=True)
    speakers = ep.get("speakers") or {}
    human_label = speakers.get("human") or "Human"
    ai_label = speakers.get("ai") or "AI"
    meta_line = f"Dialogue {number}" + (f" · {short_date}" if short_date else "") + f" · {human_label} &amp; {ai_label}"

    doc = _replace_block(template, "<!-- seo:head-start -->", "<!-- seo:head-end -->", render_episode_head(ep, ep_data, origin))
    doc = _replace_marker(doc, "seo:title", f"<title>{e(f'{title} · {series}')}</title>")
    doc = _replace_marker(doc, "seo:desc", f'<meta name="description" content="{e(summary)}">')
    doc = _replace_marker(doc, "ssr:title", e(title))
    doc = _replace_marker(doc, "ssr:summary", e(summary))
    doc = _replace_marker(doc, "ssr:meta", meta_line)
    doc = _replace_marker(doc, "ssr:archive", render_archive_html(episodes, current_slug=slug))
    doc = _replace_marker(doc, "ssr:transcript", render_transcript_html(ep, ep_data, related))
    return doc


def write_permalinks() -> list[str]:
    index_path = SITE / "episodes" / "index.json"
    if not index_path.exists():
        raise SystemExit(f"Missing {index_path}")
    index_html_path = SITE / "index.html"
    if not index_html_path.exists():
        raise SystemExit(f"Missing {index_html_path}")

    data = json.loads(index_path.read_text(encoding="utf-8"))
    episodes = data.get("episodes") or []
    origin = site_origin()
    template = index_html_path.read_text(encoding="utf-8")

    # Pre-load episode data and concept sets for related-dialogue linking.
    ep_datas: dict[str, dict] = {}
    all_concepts: dict[str, set[str]] = {}
    for ep in episodes:
        slug = str(ep.get("slug") or "").strip()
        ep_json = SITE / "episodes" / slug / "episode.json"
        if not ep_json.exists():
            raise SystemExit(f"Missing {ep_json}")
        ep_data = json.loads(ep_json.read_text(encoding="utf-8"))
        ep_datas[slug] = ep_data
        all_concepts[slug] = {str(c.get("label") or "").lower() for c in (ep_data.get("concepts") or []) if c.get("label")}

    # Inject static latest-episode cover & all-dialogues links into site/index.html (zero 'Loading…' and full link discovery).
    if episodes:
        latest = episodes[0]
        e = html.escape
        l_date = fmt_date(str(latest.get("date") or ""), short=True)
        l_spk = latest.get("speakers") or {}
        l_meta = (
            f"Dialogue {int(latest.get('number') or 1)}"
            + (f" · {l_date}" if l_date else "")
            + f" · {l_spk.get('human') or 'Human'} &amp; {l_spk.get('ai') or 'AI'}"
        )
        home = _replace_marker(template, "ssr:title", e(latest.get("title") or "The Dialogues"))
        home = _replace_marker(home, "ssr:summary", e((latest.get("summary") or "").strip()))
        home = _replace_marker(home, "ssr:meta", l_meta)
        home = _replace_marker(home, "ssr:archive", render_archive_html(episodes, current_slug=latest["slug"]))
        home = _replace_marker(home, "ssr:transcript", "")
        index_html_path.write_text(home, encoding="utf-8")
        template = home

    valid_slugs: set[str] = set()
    written: list[str] = []

    for ep in episodes:
        slug = str(ep.get("slug") or "").strip()
        if not slug or slug in RESERVED_SLUGS or not SLUG_RE.match(slug):
            raise SystemExit(f"Unsafe or invalid episode slug for permalink: {slug!r}")
        valid_slugs.add(slug)
        dest_dir = SITE / slug
        dest_dir.mkdir(parents=True, exist_ok=True)
        related = _related_episodes(ep, ep_datas[slug], episodes, all_concepts)
        page_html = render_page(template, ep, ep_datas[slug], episodes, related, origin)
        (dest_dir / "index.html").write_text(page_html, encoding="utf-8")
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
    print(f"Generated {len(slugs)} zero-redirect permalink page(s) in site/<slug>/index.html")


if __name__ == "__main__":
    main()
