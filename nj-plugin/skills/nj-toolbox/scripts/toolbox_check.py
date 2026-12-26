#!/usr/bin/env python3
"""Is the toolbox record complete and true? Compares the table in SKILL.md with the public repositories on GitHub.

    python toolbox_check.py              # needs the network; PASS or FAIL
    python toolbox_check.py --selftest   # the comparison itself, offline
"""
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

OWNER = "NJ-Burrito"
NOT_TOOLS = {"NJ-Burrito", "NJ-Burrito.github.io", "playwright-ts-showcase", "Shalwa-Automation-Project-SAP-"}


def listed(text: str) -> list[str]:
    """Repository names linked from the rows of the record."""
    return re.findall(rf"^\|.*\]\(https://github\.com/{OWNER}/([\w.-]+)\) \|$", text, re.M)


def problems(names: list[str], public: set[str], released: set[str]) -> list[str]:
    out = [f"{n} is listed twice" for n in sorted({n for n in names if names.count(n) > 1})]
    out += [f"{n} is in the table but has no public repository" for n in names if n not in public]
    out += [f"{n} has no release to install" for n in names if n in public and n not in released]
    return out + [f"{n} is public and missing from the table" for n in sorted(public - NOT_TOOLS - set(names))]


def get(path: str):
    req = urllib.request.Request(f"https://api.github.com/{path}", headers={"User-Agent": "toolbox-check"})
    return json.load(urllib.request.urlopen(req, timeout=30))


def has_release(name: str) -> bool:
    try:
        return bool(get(f"repos/{OWNER}/{name}/releases/latest").get("tag_name"))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return False
        raise


def main() -> int:
    if "--selftest" in sys.argv:
        row = f"| A | x | y | z | [A](https://github.com/{OWNER}/A) |"
        ok = listed(row) == ["A"] and problems(["A"], {"A"}, {"A"}) == [] and len(
            problems(["A", "A", "B", "C"], {"A", "C", "D"}, {"A"})) == 4
        print("PASS" if ok else "FAIL", "selftest")
        return 0 if ok else 1
    names = listed((Path(__file__).resolve().parent.parent / "SKILL.md").read_text(encoding="utf-8"))
    try:
        public = {r["name"] for r in get(f"users/{OWNER}/repos?per_page=100") if not r["fork"] and not r["archived"]}
        bad = problems(names, public, {n for n in names if n in public and has_release(n)})
    except (urllib.error.URLError, TimeoutError) as e:
        print(f"FAIL could not read GitHub: {e}")
        return 1
    for b in bad or [f"{len(names)} tools listed, all public with a release, none missing"]:
        print(b)
    print("FAIL" if bad or not names else "PASS")
    return 1 if bad or not names else 0


if __name__ == "__main__":
    sys.exit(main())
