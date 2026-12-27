#!/usr/bin/env python3
"""A README's dead ends: jump links to nothing, files that are not there, release notes that bury the page. Offline, stdlib only.

    python readme_check.py README.md        # PASS, or FAIL with one line per finding
    python readme_check.py --selftest

Why: one README had 63 old "What's new" sections (415 of 881 lines) above its skill list, and a rewrite dropped two anchors
that other files linked to (2026-12-27). The words themselves are judged by a reader, not here.
"""
import re
import sys
from pathlib import Path

MAX_NOTES = 3


def slug(h):
    h = re.sub(r"<[^>]*>|[`*]|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", h).strip().lower()
    return re.sub(r"[^\w\- ]", "", h).replace(" ", "-")


def check(text, root):
    prose = re.sub(r"^(```|~~~).*?^\1", "", text, flags=re.S | re.M)
    ids, seen = set(re.findall(r"(?:id|name)=[\"']([^\"']+)", prose)), {}
    for h in re.findall(r"^#{1,6} +(.+?)\s*#*$", prose, re.M):
        s = slug(h); n = seen.get(s, 0); seen[s] = n + 1; ids.add(f"{s}-{n}" if n else s)
    links = re.findall(r"\]\(\s*<?([^)\s>]+)", re.sub(r"`[^`\n]*`", "", prose)) + re.findall(r"(?:href|src|srcset)=[\"']([^\"' ]+)", prose)
    out = [f"dead jump link {x}" for x in sorted({x for x in links if x.startswith("#")}) if x[1:] not in ids]
    files = sorted({x.split("#")[0] for x in links if not re.match(r"#|[a-z][a-z0-9+.-]*:|//", x, re.I)} - {""})
    out += [f"no such file {x}" for x in files if not (Path(root) / x.lstrip("/")).exists()]
    notes = re.findall(r"^#{1,6} .*(?:what.s new|what was new|release notes).*$", prose, re.I | re.M)
    if len(notes) > MAX_NOTES:
        out.append(f"{len(notes)} release-note sections: keep the newest, move the rest to CHANGELOG.md (check each version is there first)")
    return out


def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        Path(d, "a.png").write_bytes(b"x")
        good = "# My tool!\n[a](#my-tool) [b](#x) [c](a.png) [d](https://x.y)\n<a id='x'></a>\n```\n[no](#nowhere)\n```\n"
        assert check(good, d) == [], check(good, d)
        assert check("# A\n[a](#b) <img src='no.gif'>", d) == ["dead jump link #b", "no such file no.gif"]
        assert len(check("## What's new in 1\n" * 4, d)) == 1
    print("PASS selftest")


def main():
    if "--selftest" in sys.argv:
        return selftest()
    p = Path(sys.argv[1] if len(sys.argv) > 1 else "README.md"); bad = check(p.read_text(encoding="utf-8"), p.resolve().parent)
    print("\n".join([f"FAIL {b}" for b in bad] + [f"{'FAIL' if bad else 'PASS'} {p}: {len(bad)} finding(s)"]))
    return int(bool(bad))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
