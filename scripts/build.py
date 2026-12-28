#!/usr/bin/env python3
"""Build the standalone offline index.html from src/template.html.

Only injects the default canvas size and the Unicode->GBK lookup table used by
the DXF (GBK/ANSI_936) exporter. No external dependencies, no network access.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TPL = ROOT / "src" / "template.html"
GBK = ROOT / "scripts" / "gbk_table.b64"
OUT = ROOT / "index.html"

DEFAULT_W = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
DEFAULT_H = int(sys.argv[2]) if len(sys.argv) > 2 else 3000


def main():
    html = TPL.read_text(encoding="utf-8")
    table = GBK.read_text(encoding="ascii").strip()
    for key, val in (
        ("__IMG_W__", str(DEFAULT_W)),
        ("__IMG_H__", str(DEFAULT_H)),
        ("__GBK_B64__", table),
    ):
        if key not in html:
            raise SystemExit(f"Missing placeholder: {key}")
        html = html.replace(key, val)
    OUT.write_text(html, encoding="utf-8")
    print(f"Built {OUT} ({OUT.stat().st_size:,} bytes, canvas {DEFAULT_W}x{DEFAULT_H})")


if __name__ == "__main__":
    main()
