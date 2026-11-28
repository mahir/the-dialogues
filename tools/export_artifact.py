#!/usr/bin/env python3
"""
Copy the built site into dist/artifact/ in the shape a Claude artifact expects.

The artifact host wraps the page in its own <!doctype>, <html>, <head> and <body>,
so this keeps only what sits between the artifact markers in site/index.html.
Episodes are copied alongside unchanged.

    python3 tools/export_artifact.py
"""

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "dist" / "artifact"


def main() -> None:
    html = (SITE / "index.html").read_text(encoding="utf-8")
    head = re.search(r"<!-- artifact:start -->(.*?)<!-- artifact:end-head -->", html, re.S)
    body = re.search(r"<!-- artifact:body -->(.*?)<!-- artifact:end -->", html, re.S)
    if not head or not body:
        raise SystemExit("artifact markers missing from site/index.html")
    page = head.group(1).strip() + "\n" + body.group(1).strip() + "\n"
    # The host gives <body> no class, so start in the pre-listening state from script instead.
    page = page.replace("<script>\n(() => {", "<script>\ndocument.body.classList.add('pre');\n(() => {", 1)

    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "episodes").mkdir(parents=True)
    (OUT / "index.html").write_text(page, encoding="utf-8")
    shutil.copy2(SITE / "episodes" / "index.json", OUT / "episodes" / "index.json")
    files = ["index.html", "episodes/index.json"]
    for ep in json.loads((SITE / "episodes" / "index.json").read_text())["episodes"]:
        src = SITE / "episodes" / ep["slug"]
        shutil.copytree(src, OUT / "episodes" / ep["slug"])
        files += [str(p.relative_to(OUT)) for p in sorted((OUT / "episodes" / ep["slug"]).rglob("*")) if p.is_file()]
    size = sum((OUT / f).stat().st_size for f in files)
    print(f"{OUT.relative_to(ROOT)}: {len(files)} files, {size / 1e6:.1f} MB")
    (OUT / "files.json").write_text(json.dumps(files, indent=1))


if __name__ == "__main__":
    main()
