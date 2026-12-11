#!/usr/bin/env python3
"""
The Dialogues episode builder.

Turns a dialogue script (Markdown, or a pasted transcript with speaker labels)
into an episode the web player can perform:

    site/episodes/<slug>/episode.json   text, word timings, sections, concepts
    site/episodes/<slug>/audio/NN.mp3   one clip per turn
    site/episodes/index.json            every built episode, newest first

Voices come from Kokoro (local, offline). Word timings come from running the
cached Whisper model over the generated audio, which doubles as a check that
the voice said what the script says.

    .venv/bin/python tools/build.py dialogues/001-purpose-of-life.md
    .venv/bin/python tools/build.py dialogues/*.md --force
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

import numpy as np
import soundfile as sf
import yaml

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
MODELS = ROOT / "models"
CACHE = ROOT / ".cache"
SR = 24000
BUILD_VERSION = 4  # bump to invalidate every cached turn

DEFAULT_SPEAKERS = {
    "human": {"label": "Human", "voice": "am_michael", "speed": 0.95},
    "ai": {"label": "AI", "voice": "af_heart", "speed": 0.93},
}
# Labels people use when they paste a transcript. Front matter labels are added.
ALIASES = {
    "human": {"human", "user", "you", "me", "q", "question", "h"},
    "ai": {"ai", "assistant", "claude", "chatgpt", "gpt", "gemini", "a", "answer", "model", "bot"},
}

GAP_PARAGRAPH = 0.62  # silence between paragraphs inside one turn
GAP_LIST = 0.38  # between list items
LEAD_IN = 0.12
TAIL = 0.25
SCREEN_CHARS = 150  # how much text the player shows at once
TARGET_RMS_DB = -20.0

STOPWORDS = set(
    """a about above after again against all also am an and any are aren't as at be because been before being
    below between both but by can can't cannot could couldn't did didn't do does doesn't doing don't down during
    each even ever every few for from further get gets got had hadn't has hasn't have haven't having he her here
    hers herself him himself his how however i i'd i'll i'm i've if in into is isn't it it's its itself just know
    let let's like make makes many may maybe me might more most much must my myself no nor not now of off on once
    one only or other our ours ourselves out over own really right said same say says see she should shouldn't so
    some something still such than that that's the their theirs them themselves then there there's these they
    they're thing things think this those though through to too under until up us very was wasn't way we we're
    well were weren't what what's when where which while who whom why will with won't would wouldn't yes yet you
    you'd you'll you're you've your yours yourself yourselves""".split()
)

# Private-use characters mark inline structure while tokenizing.
C_OPEN, C_MID, C_CLOSE = "", "", ""
EM_OPEN, EM_CLOSE = "", ""
ST_OPEN, ST_CLOSE = "", ""
P_OPEN, P_CLOSE = "", ""
MARKERS = re.compile("[-]")


def norm(word: str) -> str:
    return re.sub(r"[^a-z0-9]", "", word.lower().replace("’", "'"))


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


# --------------------------------------------------------------------------
# Parsing
# --------------------------------------------------------------------------

SPEAKER_RE = re.compile(
    r"^\s*(?:#{1,6}\s*)?(?:\*\*|__)?\s*(?P<name>[A-Za-z][A-Za-z0-9 ._'’-]{0,40}?)(?:\s+said)?\s*(?:\*\*|__)?\s*:\s*(?:\*\*|__)?\s*(?P<rest>.*)$"
)
HEADING_RE = re.compile(r"^\s*(#{1,6})\s+(.*?)\s*#*\s*$")
COMMENT_RE = re.compile(r"<!--(.*?)-->", re.S)
LIST_RE = re.compile(r"^\s*(?:([-*+])|(\d+)[.)])\s+(.*)$")


def split_front_matter(text: str) -> tuple[dict, str]:
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            meta = yaml.safe_load(text[3:end]) or {}
            return meta, text[end + 4 :]
    return {}, text


def speaker_role(name: str, labels: dict[str, set[str]]) -> str | None:
    key = name.strip().lower().rstrip(".")
    for role, names in labels.items():
        if key in names:
            return role
    return None


def parse_script(text: str) -> dict:
    meta, body = split_front_matter(text)
    speakers = {r: {**DEFAULT_SPEAKERS[r], **((meta.get("speakers") or {}).get(r) or {})} for r in DEFAULT_SPEAKERS}
    labels = {r: set(ALIASES[r]) | {speakers[r]["label"].lower()} for r in speakers}

    lines = body.splitlines()
    sections: list[dict] = []
    turns: list[dict] = []
    tension = None
    cur: dict | None = None
    in_code = False

    def next_content(i: int) -> str | None:
        for j in range(i + 1, len(lines)):
            s = lines[j].strip()
            if s and not COMMENT_RE.fullmatch(s):
                return s
        return None

    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            if cur is not None:
                cur["lines"].append(line)
            continue
        if in_code:
            if cur is not None:
                cur["lines"].append(line)
            continue

        for c in COMMENT_RE.findall(stripped):
            m = re.match(r"\s*tension\s*[:=]\s*([0-9.]+)", c)
            if m:
                tension = max(0.0, min(1.0, float(m.group(1))))
        line_wo = COMMENT_RE.sub("", line)
        stripped = line_wo.strip()
        if not stripped:
            if cur is not None:
                cur["lines"].append("")
            continue

        h = HEADING_RE.match(stripped)
        if h:
            title = re.sub(r"[*_`]", "", h.group(2)).strip()
            role = speaker_role(title.rstrip(":"), labels)
            if role:  # "### Assistant" style speaker heading
                cur = {"speaker": role, "lines": [], "tension": tension, "section": len(sections) - 1}
                turns.append(cur)
                continue
            nxt = next_content(i)
            is_section = len(h.group(1)) <= 2 and (
                cur is None or (nxt is not None and SPEAKER_RE.match(nxt) and speaker_role(SPEAKER_RE.match(nxt).group("name"), labels))
            )
            if is_section:
                title = re.sub(r"^[IVXLCDM]+\.\s+", "", title)  # numerals are added by the player
                sections.append({"title": title, "auto": False})
                cur = None
                continue

        m = SPEAKER_RE.match(stripped)
        if m and speaker_role(m.group("name"), labels):
            cur = {
                "speaker": speaker_role(m.group("name"), labels),
                "lines": [m.group("rest")] if m.group("rest").strip() else [],
                "tension": tension,
                "section": len(sections) - 1,
            }
            turns.append(cur)
            continue

        if cur is not None:
            cur["lines"].append(line_wo)

    # Merge consecutive turns from the same speaker (common in pasted transcripts).
    merged: list[dict] = []
    for t in turns:
        if merged and merged[-1]["speaker"] == t["speaker"] and merged[-1]["section"] == t["section"]:
            merged[-1]["lines"] += [""] + t["lines"]
        else:
            merged.append(t)
    turns = [t for t in merged if any(l.strip() for l in t["lines"])]
    if not turns:
        raise SystemExit("No turns found. Label each turn like '**Human:** ...' and '**AI:** ...'.")

    for t in turns:
        t["blocks"] = split_blocks(t["lines"])

    if not sections or all(t["section"] < 0 for t in turns):
        sections = auto_sections(turns)
    else:
        # Turns before the first heading join the first section.
        for t in turns:
            t["section"] = max(0, t["section"])
        used = sorted({t["section"] for t in turns})
        remap = {old: new for new, old in enumerate(used)}
        sections = [sections[i] for i in used]
        for t in turns:
            t["section"] = remap[t["section"]]

    fill_tension(turns)
    return {"meta": meta, "speakers": speakers, "sections": sections, "turns": turns}


def split_blocks(lines: list[str]) -> list[dict]:
    """Paragraphs, list items, in-turn headings, quotes and code, in order."""
    blocks: list[dict] = []
    para: list[str] = []
    code: list[str] | None = None
    ordinal = 0

    def flush():
        nonlocal para
        if para:
            text = " ".join(s.strip() for s in para).strip()
            if text:
                kind = "quote" if all(s.lstrip().startswith(">") for s in para) else "p"
                if kind == "quote":
                    text = " ".join(s.lstrip()[1:].strip() for s in para)
                blocks.append({"kind": kind, "md": text})
        para = []

    for line in lines:
        s = line.strip()
        if s.startswith("```"):
            if code is None:
                flush()
                code = []
            else:
                blocks.append({"kind": "code", "md": "\n".join(code)})
                code = None
            continue
        if code is not None:
            code.append(line)
            continue
        if not s:
            flush()
            ordinal = 0
            continue
        h = HEADING_RE.match(s)
        if h:
            flush()
            blocks.append({"kind": "h", "md": h.group(2)})
            continue
        li = LIST_RE.match(s)
        if li:
            flush()
            ordinal += 1
            marker = "•" if li.group(1) else f"{li.group(2)}."
            blocks.append({"kind": "li", "md": li.group(3), "marker": marker})
            continue
        if blocks and blocks[-1]["kind"] == "li" and not para and line.startswith(("  ", "\t")):
            blocks[-1]["md"] += " " + s  # wrapped list item
            continue
        para.append(s)
    flush()
    if code is not None:
        blocks.append({"kind": "code", "md": "\n".join(code)})
    return blocks


def auto_sections(turns: list[dict], size: int = 6) -> list[dict]:
    """No headings in the script: start a new part every few exchanges, at a human turn."""
    sections, count = [], 0
    for i, t in enumerate(turns):
        if i == 0 or (count >= size and t["speaker"] == "human"):
            plain = MARKERS.sub("", inline_markup(t["blocks"][0]["md"])[0]) if t["blocks"] else ""
            first = re.split(r"(?<=[.?!])\s", plain.strip())[0]
            words = first.split()
            title = " ".join(words[:7]) + ("…" if len(words) > 7 else "")
            sections.append({"title": title or f"Part {len(sections) + 1}", "auto": True})
            count = 0
        t["section"] = len(sections) - 1
        count += 1
    return sections


def fill_tension(turns: list[dict]) -> None:
    """Explicit <!-- tension --> values win; otherwise read pushback from the words."""
    for t in turns:
        if t["tension"] is not None:
            continue
        text = " ".join(b["md"] for b in t["blocks"]).lower()
        hits = len(re.findall(r"\b(but|no|not|never|wrong|disagree|really\?|why|crush|nothing|afraid)\b", text))
        qs = text.count("?")
        n = max(1, len(text.split()))
        t["tension"] = round(min(0.85, 0.25 + 4.0 * (hits + qs) / n), 2)


# --------------------------------------------------------------------------
# Inline text: words, emphasis, concepts, pauses
# --------------------------------------------------------------------------

CONCEPT_RE = re.compile(r"\[\[([^\]|]+?)(?:\|([^\]]+?))?\]\]")


def inline_markup(md: str) -> tuple[str, list[str]]:
    """Replace markdown with private-use markers. Returns (marked text, concept ids by mark order)."""
    s = md
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)  # images
    s = re.sub(r"(?<!\[)\[([^\[\]]+)\]\([^)]*\)", r"\1", s)  # links
    s = re.sub(r"`([^`]+)`", r"\1", s)
    ids: list[str] = []

    def concept(m):
        ids.append(m.group(1).strip().lower())
        shown = (m.group(2) or m.group(1)).strip()
        return f"{C_OPEN}{len(ids) - 1}{C_MID}{shown}{C_CLOSE}"

    s = CONCEPT_RE.sub(concept, s)
    s = re.sub(r"\[pause\s*([0-9.]+)\s*s?\]", lambda m: f" {P_OPEN}{m.group(1)}{P_CLOSE} ", s, flags=re.I)
    s = re.sub(r"\*\*(.+?)\*\*", ST_OPEN + r"\1" + ST_CLOSE, s)
    s = re.sub(r"__(.+?)__", ST_OPEN + r"\1" + ST_CLOSE, s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", EM_OPEN + r"\1" + EM_CLOSE, s)
    s = re.sub(r"(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])", EM_OPEN + r"\1" + EM_CLOSE, s)
    s = s.replace("—", "— ").replace("–", "– ")
    return s, ids


def tokenize_block(md: str) -> tuple[list[dict], list[tuple[int, float]], list[tuple[str, int]]]:
    """Words with flags, pauses (after word index, seconds), and concept marks (id, first word index)."""
    s, ids = inline_markup(md)
    words: list[dict] = []
    pauses: list[tuple[int, float]] = []
    marks: list[tuple[str, int]] = []
    em = st = False
    concept: int | None = None
    i = 0
    buf = ""
    w_em = w_st = False
    w_concept: int | None = None

    def push():
        nonlocal buf, w_em, w_st, w_concept
        if buf.strip():
            words.append({"text": buf, "em": w_em, "strong": w_st, "mark": w_concept})
        buf = ""
        w_em = w_st = False
        w_concept = None

    while i < len(s):
        ch = s[i]
        if ch == P_OPEN:
            push()
            j = s.index(P_CLOSE, i)
            pauses.append((len(words) - 1, float(s[i + 1 : j])))
            i = j + 1
            continue
        if ch == C_OPEN:
            j = s.index(C_MID, i)
            concept = int(s[i + 1 : j])
            marks.append((ids[concept], -1))
            i = j + 1
            continue
        if ch == C_CLOSE:
            concept = None
            i += 1
            continue
        if ch in (EM_OPEN, EM_CLOSE, ST_OPEN, ST_CLOSE):
            if ch == EM_OPEN:
                em = True
            elif ch == EM_CLOSE:
                em = False
            elif ch == ST_OPEN:
                st = True
            else:
                st = False
            i += 1
            continue
        if ch.isspace():
            push()
            i += 1
            continue
        buf += ch
        w_em |= em
        w_st |= st
        if concept is not None and w_concept is None:
            w_concept = concept
        i += 1
    push()

    # Resolve each mark to the index of its first word.
    resolved = []
    for idx, (cid, _) in enumerate(marks):
        first = next((k for k, w in enumerate(words) if w["mark"] == idx), None)
        if first is not None:
            resolved.append((cid, first))
    for w in words:
        w["concept"] = ids[w["mark"]] if w["mark"] is not None else None
        del w["mark"]
        w["norm"] = norm(w["text"])
    return words, pauses, resolved


def spoken_segments(words: list[dict], pauses: list[tuple[int, float]], respell: dict, kind: str) -> list[tuple[str, float, int, int]]:
    """Split a block at [pause] marks: (tts text, pause after, first word, end word)."""
    cuts = sorted(pauses)
    segs = []
    start = 0
    for after, secs in cuts + [(len(words) - 1, 0.0)]:
        end = after + 1
        if end > start:
            text = " ".join(w["text"] for w in words[start:end])
            for k, v in respell.items():
                text = re.sub(rf"\b{re.escape(k)}\b", v, text)
            text = text.replace("“", '"').replace("”", '"').replace("’", "'")
            if kind in ("h", "li") and not re.search(r"[.?!:]$", text):
                text += "."
            segs.append((text, secs, start, end))
        elif segs:
            t, p, a, b = segs[-1]
            segs[-1] = (t, p + secs, a, b)
        start = end
    return segs


# --------------------------------------------------------------------------
# Concepts
# --------------------------------------------------------------------------


UNCERTAIN_RE = re.compile(
    r"\b(from memory|not a fresh check|not checked today|can't verify|cannot verify|weak in two places|"
    r"weak point|hold this one loosely|can't settle|cannot settle|less so in the details|"
    r"may be generalizing|without agreement|as far as i can tell|not a proven law|i don't think anyone can settle)\b",
    re.I,
)
PIVOT_RE = re.compile(
    r"^(no\.|yes\.|wait\.|both clearly are\.|where do you think it fails\?|i reject this one\.|here is my own view)",
    re.I,
)
CONTRAST_RE = re.compile(
    r"\b(separate from|reject|false choice|rather than|instead of|departs from|isn't enough|not a coherent|wrong about)\b",
    re.I,
)


def classify_blocks(turns: list[dict]) -> None:
    """Detect rhetorical beats (question, pivot, uncertain) and contiguous list groups."""
    for t in turns:
        # Group contiguous list items within a turn so the player can accumulate them on screen.
        list_id = 0
        i = 0
        blocks = t["blocks"]
        while i < len(blocks):
            if blocks[i]["kind"] == "li":
                j = i
                while j < len(blocks) and blocks[j]["kind"] == "li":
                    j += 1
                total = j - i
                for k in range(i, j):
                    b = blocks[k]
                    strong_words = [w["text"] for w in b["words"] if w.get("strong")]
                    if strong_words:
                        lead = " ".join(strong_words)
                    else:
                        lead = " ".join(w["text"] for w in b["words"][:6])
                    b["listGroup"] = {"id": list_id, "index": k - i, "total": total, "lead": lead.rstrip(".:")}
                list_id += 1
                i = j
            else:
                i += 1

        for b in blocks:
            if b["kind"] == "code" or not b["words"]:
                b["beats"] = []
                continue
            plain = " ".join(w["text"] for w in b["words"]).strip()
            beats: list[str] = []
            if plain.endswith("?"):
                beats.append("question")
            if UNCERTAIN_RE.search(plain):
                beats.append("uncertain")
            wc = len(b["words"])
            if (wc <= 18 and PIVOT_RE.search(plain)) or (t["tension"] >= 0.65 and wc <= 22) or (wc <= 8 and plain.endswith("?")):
                beats.append("pivot")
            b["beats"] = beats


def resolve_notes(turns: list[dict], meta: dict) -> list[dict]:
    """Anchor front-matter scholarly marginalia notes to exact (turn, block, word) positions."""
    raw = meta.get("notes") or []
    resolved = []
    for idx, item in enumerate(raw):
        if not isinstance(item, dict):
            continue
        title = str(item.get("title") or "").strip()
        text = str(item.get("text") or "").strip()
        if not title and not text:
            continue
        match = str(item.get("match") or "").strip()
        ref = str(item.get("ref") or "").strip().lower()
        found = None
        if ref:
            m = re.match(r"^(\d+)([a-z])$", ref)
            if m:
                ti, bi = int(m.group(1)) - 1, ord(m.group(2)) - 97
                if 0 <= ti < len(turns) and 0 <= bi < len(turns[ti]["blocks"]):
                    found = (ti, bi, 0)
        if found is None and match:
            m_tokens = [norm(tok) for tok in match.split() if norm(tok)]
            if m_tokens:
                for ti, t in enumerate(turns):
                    for bi, b in enumerate(t["blocks"]):
                        wn = [w["norm"] for w in b["words"]]
                        for wi in range(len(wn) - len(m_tokens) + 1):
                            if all(wn[wi + k].startswith(m_tokens[k]) for k in range(len(m_tokens))):
                                found = (ti, bi, wi)
                                break
                        if found:
                            break
                    if found:
                        break
        if found is None:
            continue
        ti, bi, wi = found
        resolved.append(
            {
                "id": idx,
                "title": title,
                "text": text,
                "source": str(item.get("source") or "").strip(),
                "ti": ti,
                "bi": bi,
                "wi": wi,
            }
        )
    return resolved


def assign_concepts(turns: list[dict], meta: dict) -> tuple[list[dict], list[list]]:
    order: list[str] = []
    info: dict[str, dict] = {}
    explicit = any(m for t in turns for b in t["blocks"] for m in b.get("marks", []))

    listed = [str(c).lower() for c in (meta.get("concepts") or [])]
    if not explicit and not listed:
        listed = auto_concepts(turns)

    def mention(cid, ti, bi, wi, speaker, section):
        if cid not in info:
            info[cid] = {"id": cid, "label": cid, "mentions": [], "speakers": set(), "firstSection": section}
            order.append(cid)
        info[cid]["mentions"].append([ti, bi, wi])
        info[cid]["speakers"].add(speaker)

    for ti, t in enumerate(turns):
        for bi, b in enumerate(t["blocks"]):
            if b["kind"] == "code":
                continue
            seen = set()
            for cid, wi in b.get("marks", []):
                mention(cid, ti, bi, wi, t["speaker"], t["section"])
                seen.add(cid)
            # Later bare mentions of a single-word concept light it again (once per block).
            for wi, w in enumerate(b["words"]):
                if w["concept"]:
                    continue
                n = w["norm"]
                cands = [n, n[:-1] if n.endswith("s") else None]
                for cid in cands:
                    if not cid or cid in seen or len(cid) < 4:
                        continue
                    known = cid in info
                    if known or cid in listed:
                        w["concept"] = cid
                        mention(cid, ti, bi, wi, t["speaker"], t["section"])
                        seen.add(cid)
                        break

    for cid in order:
        c = info[cid]
        c["count"] = len(c["mentions"])
        c["speakers"] = sorted(c["speakers"])
        c["shared"] = len(c["speakers"]) > 1

    # Edges: speaking order + semantic relation type (seq, contrast, bridge).
    edge_types: dict[tuple[str, str], str] = {}

    def add_edge(a: str, b2: str, rel: str = "seq") -> None:
        if a == b2 or a not in info or b2 not in info:
            return
        pair = tuple(sorted((a, b2)))
        rank = {"seq": 0, "bridge": 1, "contrast": 2}
        if pair not in edge_types or rank.get(rel, 0) > rank.get(edge_types[pair], 0):
            edge_types[pair] = rel

    prev_last = None
    for ti, t in enumerate(turns):
        seq = []
        for b in t["blocks"]:
            block_concepts = []
            for w in b["words"]:
                if w["concept"] and (not block_concepts or block_concepts[-1] != w["concept"]):
                    block_concepts.append(w["concept"])
                if w["concept"] and (not seq or seq[-1] != w["concept"]):
                    seq.append(w["concept"])
            plain = " ".join(w["text"] for w in b["words"])
            if len(block_concepts) >= 2 and CONTRAST_RE.search(plain):
                for a, b2 in zip(block_concepts, block_concepts[1:]):
                    add_edge(a, b2, "contrast")
        if not seq:
            continue
        if prev_last and prev_last != seq[0]:
            add_edge(prev_last, seq[0], "contrast" if t["tension"] >= 0.65 else "seq")
        for a, b2 in zip(seq, seq[1:]):
            add_edge(a, b2, "seq")
        prev_last = seq[-1]

    for entry in meta.get("links") or []:
        if len(entry) >= 2:
            a, b2 = str(entry[0]).lower(), str(entry[1]).lower()
            rel = str(entry[2]).lower() if len(entry) >= 3 else "bridge"
            add_edge(a, b2, rel)

    index = {cid: i for i, cid in enumerate(order)}
    concepts = [info[cid] for cid in order]
    edge_list = sorted([index[a], index[b], rel] for (a, b), rel in edge_types.items())
    return concepts, edge_list


def auto_concepts(turns: list[dict], limit: int = 18) -> list[str]:
    counts: Counter = Counter()
    who: dict[str, set] = {}
    for t in turns:
        for b in t["blocks"]:
            for w in b["words"]:
                n = w["norm"]
                if len(n) < 5 or n in STOPWORDS or n.isdigit():
                    continue
                n = n[:-1] if n.endswith("s") and not n.endswith("ss") else n
                counts[n] += 1
                who.setdefault(n, set()).add(t["speaker"])
    scored = [(c * (1.5 if len(who[n]) > 1 else 1.0) * math.log(len(n)), n) for n, c in counts.items() if c >= 2]
    return [n for _, n in sorted(scored, reverse=True)[:limit]]


# --------------------------------------------------------------------------
# Screens: how the player pages a block of text
# --------------------------------------------------------------------------


def screens_for(words: list[dict]) -> list[list[int]]:
    if not words:
        return []
    sentences, start = [], 0
    for i, w in enumerate(words):
        if re.search(r"[.?!]['\"”’)]*$", w["text"]) or i == len(words) - 1:
            sentences.append((start, i + 1))
            start = i + 1

    def length(a, b):
        return sum(len(w["text"]) + 1 for w in words[a:b])

    def split_long(a, b):
        if length(a, b) <= SCREEN_CHARS + 20:
            return [(a, b)]
        best, best_score = None, 1e9
        total = length(a, b)
        for k in range(a + 2, b - 1):
            if re.search(r"[,;:—–]$", words[k - 1]["text"]):
                score = abs(length(a, k) - total / 2)
                if score < best_score:
                    best, best_score = k, score
        if best is None:
            best = a + (b - a) // 2
        return split_long(a, best) + split_long(best, b)

    parts = [p for s in sentences for p in split_long(*s)]
    out, cur = [], None
    for a, b in parts:
        if cur is None:
            cur = [a, b]
        elif length(cur[0], b) <= SCREEN_CHARS:
            cur[1] = b
        else:
            out.append(cur)
            cur = [a, b]
    if cur:
        out.append(cur)
    return out


# --------------------------------------------------------------------------
# Audio: synthesis, alignment, assembly
# --------------------------------------------------------------------------


class Voice:
    def __init__(self):
        from kokoro_onnx import Kokoro

        self.kokoro = Kokoro(str(MODELS / "kokoro-v1.0.onnx"), str(MODELS / "voices-v1.0.bin"))
        self._whisper = None

    @property
    def whisper(self):
        if self._whisper is None:
            os.environ.setdefault("HF_HUB_OFFLINE", "1")
            from faster_whisper import WhisperModel

            self._whisper = WhisperModel("small.en", device="cpu", compute_type="int8")
        return self._whisper

    def speak(self, text: str, voice: str, speed: float) -> np.ndarray:
        lang = "en-gb" if voice.startswith("b") else "en-us"
        audio, sr = self.kokoro.create(text, voice=voice, speed=speed, lang=lang)
        assert sr == SR
        return audio.astype(np.float32)

    def words(self, audio: np.ndarray) -> list[tuple[str, float, float]]:
        n = int(len(audio) * 16000 / SR)
        x = np.interp(np.linspace(0, len(audio) - 1, n), np.arange(len(audio)), audio).astype(np.float32)
        segs, _ = self.whisper.transcribe(
            x, word_timestamps=True, beam_size=5, language="en", condition_on_previous_text=False, vad_filter=False
        )
        return [(w.word.strip(), float(w.start), float(w.end)) for s in segs for w in (s.words or [])]


def speech_bounds(audio: np.ndarray) -> tuple[float, float]:
    frame = int(0.01 * SR)
    usable = len(audio) // frame * frame
    if usable == 0:
        return 0.0, len(audio) / SR
    rms = np.sqrt((audio[:usable].reshape(-1, frame) ** 2).mean(1))
    loud = np.where(rms > rms.max() * 10 ** (-38 / 20))[0]
    if len(loud) == 0:
        return 0.0, len(audio) / SR
    return loud[0] * 0.01, (loud[-1] + 1) * 0.01


def align(words: list[dict], heard: list[tuple[str, float, float]], bounds: tuple[float, float]) -> tuple[list[list[float]], float]:
    """Give every script word a (start, end) using Whisper's words as anchors."""
    times: list[list[float] | None] = [None] * len(words)
    idx = [i for i, w in enumerate(words) if w["norm"]]
    a = [words[i]["norm"] for i in idx]
    b = [norm(h[0]) for h in heard]
    matched = 0
    sm = SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                times[idx[i1 + k]] = [heard[j1 + k][1], heard[j1 + k][2]]
            matched += i2 - i1
        elif op == "replace":
            if "".join(a[i1:i2]) == "".join(b[j1:j2]):  # "all right" heard as "alright"
                matched += i2 - i1
            if i2 - i1 == j2 - j1:
                for k in range(i2 - i1):
                    times[idx[i1 + k]] = [heard[j1 + k][1], heard[j1 + k][2]]
            else:
                spread(words, times, [idx[k] for k in range(i1, i2)], heard[j1][1], heard[j2 - 1][2])
    # Anything still unplaced sits between its placed neighbours.
    lo, hi = bounds
    i = 0
    while i < len(words):
        if times[i] is not None:
            i += 1
            continue
        j = i
        while j < len(words) and times[j] is None:
            j += 1
        t0 = times[i - 1][1] if i > 0 else lo
        t1 = times[j][0] if j < len(words) else hi
        spread(words, times, list(range(i, j)), t0, max(t0, t1))
        i = j
    # Monotonic, non-overlapping.
    out, last = [], 0.0
    for t in times:
        s = max(t[0], last)
        e = max(t[1], s + 0.04)
        out.append([round(s, 3), round(e, 3)])
        last = s
    return out, matched / max(1, len(a))


def spread(words, times, positions, t0, t1):
    if not positions:
        return
    weights = [len(words[p]["text"]) + 1 for p in positions]
    total = sum(weights)
    t = t0
    for p, wgt in zip(positions, weights):
        d = (t1 - t0) * wgt / total
        times[p] = [t, t + d]
        t += d


def normalize(audio: np.ndarray) -> np.ndarray:
    frame = int(0.02 * SR)
    usable = len(audio) // frame * frame
    rms = np.sqrt((audio[:usable].reshape(-1, frame) ** 2).mean(1))
    voiced = rms[rms > rms.max() * 0.05]
    level = float(np.sqrt((voiced**2).mean())) if len(voiced) else 1e-4
    gain = 10 ** (TARGET_RMS_DB / 20) / max(level, 1e-5)
    out = audio * gain
    peak = np.abs(out).max()
    if peak > 0.95:  # gentle ceiling instead of clipping
        out = np.tanh(out / 0.95 * 1.1) * 0.95 / np.tanh(1.1)
    return out.astype(np.float32)


def encode_mp3(audio: np.ndarray, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        tmp = f.name
    try:
        sf.write(tmp, audio, SR, subtype="PCM_16")
        subprocess.run(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", tmp, "-ac", "1", "-c:a", "libmp3lame", "-b:a", "80k", str(dest)],
            check=True,
        )
    finally:
        os.unlink(tmp)


def block_speed(base_speed: float, b: dict) -> float:
    """Gentle micro-prosody: slow slightly on pivots/questions, lift slightly on research caveats."""
    beats = set(b.get("beats") or [])
    mult = 1.0
    if "pivot" in beats:
        mult *= 0.94
    elif "question" in beats and len(b.get("words") or []) <= 14:
        mult *= 0.96
    elif "uncertain" in beats and len(b.get("words") or []) > 20:
        mult *= 1.02
    return round(max(0.75, min(1.18, base_speed * mult)), 3)


def render_turn(voice: Voice, turn: dict, spk: dict, respell: dict, cache_dir: Path) -> dict:
    """Synthesize and align one turn, reusing the cache when nothing changed."""
    plan = []
    speeds = []
    for b in turn["blocks"]:
        if b["kind"] == "code" or not b["words"]:
            plan.append(None)
            speeds.append(spk["speed"])
            continue
        plan.append(spoken_segments(b["words"], b["pauses"], respell, b["kind"]))
        speeds.append(block_speed(spk["speed"], b))
    key_src = json.dumps(
        {"v": BUILD_VERSION, "voice": spk["voice"], "speeds": speeds, "plan": [[s[:2] for s in p] if p else None for p in plan], "kinds": [b["kind"] for b in turn["blocks"]]},
        sort_keys=True,
    )
    key = hashlib.sha1(key_src.encode()).hexdigest()[:16]
    cached_json, cached_mp3 = cache_dir / f"{key}.json", cache_dir / f"{key}.mp3"
    if cached_json.exists() and cached_mp3.exists():
        data = json.loads(cached_json.read_text())
        data["cached"] = True
        data["key"] = key
        return data

    pieces: list[np.ndarray] = [np.zeros(int(LEAD_IN * SR), np.float32)]
    t = LEAD_IN
    blocks_out = []
    scores = []
    prev_kind = None
    for b, segs, spd in zip(turn["blocks"], plan, speeds):
        if segs is None:
            blocks_out.append({"start": round(t, 3), "end": round(t, 3), "times": []})
            continue
        if prev_kind is not None:
            gap = GAP_LIST if (prev_kind == "li" and b["kind"] == "li") else GAP_PARAGRAPH
            pieces.append(np.zeros(int(gap * SR), np.float32))
            t += gap
        block_start = t
        times: list[list[float]] = [None] * len(b["words"])  # type: ignore
        for text, pause_after, w0, w1 in segs:
            audio = voice.speak(text, spk["voice"], spd)
            heard = voice.words(audio) if len(audio) > 0.5 * SR else []
            seg_words = b["words"][w0:w1]
            seg_times, score = align(seg_words, heard, speech_bounds(audio))
            scores.append((score, len(seg_words), text, " ".join(h[0] for h in heard)))
            for k, (s, e) in enumerate(seg_times):
                times[w0 + k] = [round(t + s, 3), round(t + e, 3)]
            pieces.append(audio)
            t += len(audio) / SR
            if pause_after:
                pieces.append(np.zeros(int(pause_after * SR), np.float32))
                t += pause_after
        blocks_out.append({"start": round(block_start, 3), "end": round(t, 3), "times": times})
        prev_kind = b["kind"]
    pieces.append(np.zeros(int(TAIL * SR), np.float32))
    audio = normalize(np.concatenate(pieces))
    cache_dir.mkdir(parents=True, exist_ok=True)
    encode_mp3(audio, cached_mp3)
    total_words = sum(n for _, n, _, _ in scores) or 1
    data = {
        "duration": round(len(audio) / SR, 3),
        "blocks": blocks_out,
        "match": round(sum(s * n for s, n, _, _ in scores) / total_words, 3),
        "worst": min(scores, default=(1, 0, "", ""), key=lambda x: x[0]),
    }
    cached_json.write_text(json.dumps(data))
    data["cached"] = False
    data["key"] = key
    return data


# --------------------------------------------------------------------------
# Episode
# --------------------------------------------------------------------------


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def build(path: Path, force: bool = False, voice: Voice | None = None) -> dict:
    t_start = time.time()
    script = parse_script(path.read_text(encoding="utf-8"))
    meta, speakers, sections, turns = script["meta"], script["speakers"], script["sections"], script["turns"]
    title = str(meta.get("title") or path.stem.replace("-", " ").title())
    slug = meta.get("slug") or slugify(re.sub(r"^\d+[-_ ]*", "", path.stem)) or slugify(title)
    number = int(meta.get("number") or (re.match(r"^(\d+)", path.stem).group(1) if re.match(r"^(\d+)", path.stem) else 1))
    respell = {str(k): str(v) for k, v in (meta.get("respell") or {}).items()}

    for t in turns:
        for b in t["blocks"]:
            if b["kind"] == "code":
                b["words"], b["pauses"], b["marks"] = [], [], []
                continue
            b["words"], b["pauses"], b["marks"] = tokenize_block(b["md"])

    classify_blocks(turns)
    concepts, edges = assign_concepts(turns, meta)
    notes = resolve_notes(turns, meta)
    cindex = {c["id"]: i for i, c in enumerate(concepts)}

    out_dir = SITE / "episodes" / slug
    audio_dir = out_dir / "audio"
    cache_dir = CACHE / slug
    if force and cache_dir.exists():
        shutil.rmtree(cache_dir)
    if audio_dir.exists():
        shutil.rmtree(audio_dir)
    audio_dir.mkdir(parents=True, exist_ok=True)

    voice = voice or Voice()
    turns_out = []
    total_audio = 0.0
    warnings = []
    for ti, t in enumerate(turns):
        spk = speakers[t["speaker"]]
        r = render_turn(voice, t, spk, respell, cache_dir)
        name = f"{ti + 1:02d}-{r['key'][:8]}.mp3"  # content-addressed, so browsers never pair new text with stale audio
        shutil.copyfile(cache_dir / f"{r['key']}.mp3", audio_dir / name)
        total_audio += r["duration"]
        flag = "" if r.get("cached") else f" match {r['match']:.0%}"
        print(f"  {ti + 1:02d} {t['speaker']:<5} {r['duration']:6.1f}s{' (cached)' if r.get('cached') else flag}")
        if not r.get("cached") and r["match"] < 0.9:
            warnings.append((ti + 1, r["worst"]))

        blocks = []
        letter = 0
        for b, rb in zip(t["blocks"], r["blocks"]):
            ref = f"{ti + 1}{chr(97 + letter)}"
            letter += 1
            words = []
            for w, tm in zip(b["words"], rb["times"]):
                flags = (1 if w["em"] else 0) | (2 if w["strong"] else 0)
                words.append([w["text"], tm[0], tm[1], cindex.get(w["concept"], -1), flags])
            blk = {"ref": ref, "kind": b["kind"], "start": rb["start"], "end": rb["end"], "words": words, "screens": screens_for(b["words"])}
            if b.get("beats"):
                blk["beats"] = b["beats"]
            if b.get("listGroup"):
                blk["listGroup"] = b["listGroup"]
            if b["kind"] == "li":
                blk["marker"] = b.get("marker", "•")
            if b["kind"] == "code":
                blk["code"] = b["md"]
            blocks.append(blk)
        plain_turn = " ".join(w["text"] for b in t["blocks"] for w in b["words"]).strip()
        turn_obj = {"n": ti + 1, "speaker": t["speaker"], "section": t["section"], "tension": t["tension"], "audio": f"audio/{name}", "duration": r["duration"], "blocks": blocks}
        if t["speaker"] == "human" and plain_turn:
            turn_obj["prompt"] = plain_turn[:160] + ("…" if len(plain_turn) > 160 else "")
        turns_out.append(turn_obj)

    sections_out = []
    for si, s in enumerate(sections):
        members = [i for i, t in enumerate(turns_out) if t["section"] == si]
        sections_out.append({"numeral": roman(si + 1), "title": s["title"], "first": members[0], "last": members[-1], "auto": s["auto"]})

    word_count = sum(1 for t in turns_out for b in t["blocks"] for w in b["words"] if norm(w[0]))
    stage = str(meta.get("stage") or "orbit").strip().lower()
    if stage not in ("orbit", "waves", "prism", "fulcrum", "score", "topo", "arch"):
        stage = "orbit"
    episode = {
        "format": 2,
        "slug": slug,
        "number": number,
        "series": meta.get("series") or "The Dialogues",
        "stage": stage,
        "title": title,
        "summary": meta.get("summary") or "",
        "date": str(meta.get("date") or time.strftime("%Y-%m-%d")),
        "speakers": {r: {"label": s["label"], "voice": s["voice"]} for r, s in speakers.items()},
        "audioDuration": round(total_audio, 2),
        "wordCount": word_count,
        "sections": sections_out,
        "turns": turns_out,
        "concepts": [
            {
                "id": c["id"],
                "label": c["label"],
                "count": c["count"],
                "mentions": c["mentions"],
                "speakers": c["speakers"],
                "shared": c["shared"],
                "firstSection": c["firstSection"],
            }
            for c in concepts
        ],
        "edges": edges,
        "notes": notes,
    }
    if meta.get("pairWith"):
        episode["pairWith"] = str(meta["pairWith"])
    (out_dir / "episode.json").write_text(json.dumps(episode, ensure_ascii=False, separators=(",", ":")))
    print(
        f"  → {out_dir.relative_to(ROOT)}  {len(turns_out)} turns, {word_count} words, "
        f"{total_audio / 60:.1f} min audio, {len(concepts)} concepts, {len(edges)} links  ({time.time() - t_start:.0f}s)"
    )
    for n, (score, _, said, heard) in warnings:
        print(f"  ! turn {n}: only {score:.0%} of words recognised. Check pronunciation (add a respell entry?)")
        print(f"      script: {said[:160]}")
        print(f"      heard:  {heard[:160]}")
    return episode


def write_index() -> None:
    eps = []
    for p in sorted((SITE / "episodes").glob("*/episode.json")):
        e = json.loads(p.read_text())
        eps.append(
            {
                "slug": e["slug"],
                "number": e["number"],
                "series": e["series"],
                "stage": e.get("stage") or "orbit",
                "title": e["title"],
                "summary": e["summary"],
                "date": e["date"],
                "audioDuration": e["audioDuration"],
                "turns": len(e["turns"]),
                "sections": len(e["sections"]),
                "wordCount": e["wordCount"],
                "concepts": len(e["concepts"]),
                "ideas": [c["label"] for c in (e.get("concepts") or []) if c.get("label")],
                "tensions": [t["tension"] for t in e["turns"]],
                "speakers": {r: s["label"] for r, s in e["speakers"].items()},
                **({"pairWith": e["pairWith"]} if e.get("pairWith") else {}),
            }
        )
    eps.sort(key=lambda e: (e["number"], e["date"]), reverse=True)
    (SITE / "episodes" / "index.json").write_text(json.dumps({"episodes": eps}, ensure_ascii=False, indent=1))
    from permalinks import write_permalinks
    from seo import write_seo

    write_permalinks()
    write_seo()
    og_script = ROOT / "tools" / "og.mjs"
    if og_script.exists() and shutil.which("node"):
        res = subprocess.run(["node", str(og_script)], cwd=str(ROOT), capture_output=True, text=True)
        if res.returncode == 0 and res.stdout.strip():
            print(f"  {res.stdout.strip()}")
        elif res.returncode != 0:
            print(f"  ! OG image generation skipped ({res.stderr.strip().splitlines()[-1] if res.stderr.strip() else res.returncode})")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scripts", nargs="+", type=Path)
    ap.add_argument("--force", action="store_true", help="ignore cached audio and re-render every turn")
    args = ap.parse_args()
    voice = Voice()
    for p in args.scripts:
        print(f"Building {p}")
        build(p, args.force, voice)
    write_index()


if __name__ == "__main__":
    main()
