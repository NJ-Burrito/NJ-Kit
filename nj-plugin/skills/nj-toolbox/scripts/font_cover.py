#!/usr/bin/env python3
"""Does this font file hold every character these pages use? A missing one is drawn by another font, with no error.

    uv run --with fonttools --with brotli python font_cover.py FONT PAGE [PAGE ...]            # check: PASS or FAIL
    uv run --with fonttools --with brotli python font_cover.py FONT PAGE ... --cut OUT.woff2   # cut a small copy, then check the copy

Why: a copy cut with the letters of one word gave a page whose Arabic was half NJ Sans and half a system font (2026-12-27).
--cut keeps all of basic Latin and Arabic as well as the pages' own characters, so the next edit of the text does not break it.
A page that uses two fonts reports the characters meant for the other one too: judge those by hand.
"""
import argparse
import html
import re
import sys
from pathlib import Path

BASE = [*range(0x20, 0x7F), 0xA0, 0xAB, 0xBB, 0xB7, *range(0x2010, 0x2027), 0x200C, 0x200D, 0x200E, 0x200F,
        *range(0x600, 0x6FF), *range(0x2066, 0x206A)]
INVISIBLE = {*range(0x20), 0x7F, 0xAD, 0x200B, 0x200C, 0x200D, 0x200E, 0x200F, 0xFE0E, 0xFE0F, 0xFEFF, *range(0x202A, 0x202F), *range(0x2066, 0x206A)}
SYMBOL = re.compile("[\u2190-\u2BFF\U0001F000-\U0001FAFF]")


def used(path):
    text = Path(path).read_text(encoding="utf-8")
    if Path(path).suffix.lower() in (".html", ".htm", ".svg", ".tpl"):
        text = re.sub(r"<style.*?</style>|<!--.*?-->|url\([^)]*\)|data:[^\"' )]*", " ", text, flags=re.S)
        text = html.unescape(re.sub(r"<[^>]*>", " ", text))
    return {ord(c) for c in text} - INVISIBLE


def missing(font, chars):
    """(letters the font lacks, symbols and emoji it lacks): only the letters fail."""
    lack = sorted(chars - set(font))
    return [c for c in lack if not SYMBOL.match(chr(c))], [c for c in lack if SYMBOL.match(chr(c))]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("font"); ap.add_argument("pages", nargs="+"); ap.add_argument("--cut", metavar="OUT")
    a = ap.parse_args()
    from fontTools.ttLib import TTFont
    chars = set().union(*map(used, a.pages))
    if a.cut:
        from fontTools import subset
        o = subset.Options(layout_features=["*"], flavor="woff2" if a.cut.endswith("woff2") else None)
        f = subset.load_font(a.font, o); s = subset.Subsetter(o); s.populate(unicodes=[*BASE, *chars]); s.subset(f); subset.save_font(f, a.cut, o)
    path = a.cut or a.font
    letters, symbols = missing(TTFont(path).getBestCmap(), chars)
    if symbols:
        print("INFO symbols drawn by another font:", " ".join(map(chr, symbols)))
    if letters:
        print(f"FAIL {path} lacks {len(letters)} characters these pages use:", " ".join(f"{chr(c)} U+{c:04X}" for c in letters))
        return 1
    print(f"PASS {path} holds all {len(chars) - len(symbols)} characters ({Path(path).stat().st_size // 1000} KB)")
    return 0


def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        p = Path(d, "a.html"); p.write_text("<style>q{}</style><h1 title='Z'>خط&nbsp;Ab \u200f✓</h1>", encoding="utf-8")
        got = used(p)
    assert got == {ord(c) for c in "خطAb✓\u00a0"} | {0x20} - INVISIBLE, got
    word = {ord(c) for c in "العربية"}   # the cut that went wrong
    assert missing(word, {ord(c) for c in "كل"}) == ([ord("ك")], []) and missing(word, word) == ([], [])
    assert missing(word, {ord("✓")}) == ([], [ord("✓")])
    print("PASS selftest")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(selftest() if "--selftest" in sys.argv else main())
