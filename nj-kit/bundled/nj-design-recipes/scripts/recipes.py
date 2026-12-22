#!/usr/bin/env python3
"""Import and check the frozen recipes. Text and small code only: no images, fonts, demos or videos.

  python recipes.py check                  # every link resolves, indexes complete, nothing unwanted: PASS / FAIL
  python recipes.py import <clone> <sha>   # rebuild recipes/ and index/ from a MengTo/Skills clone at <sha>
"""
import os
import re
import shutil
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
RECIPES, INDEX = ROOT / "recipes", ROOT / "index"
CATS = ("ui", "web-design", "3d", "illustration")
KEEP = {".md", ".js", ".mjs", ".ts", ".tsx", ".css", ".glsl", ".py", ".sh", ".json"}
# These two only work with a paid image model, which the house rules forbid.
SKIP = {"image-to-code", "generate-ledger-logo-register"}
MAX = 60_000  # bytes; larger files are vendored libraries
URL = "https://github.com/MengTo/Skills/blob/{sha}/agent-skills/{path}"
LINK = re.compile(r"(\]\()([^)\s]+)(\))")
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|#|/|<)", re.I)


def wanted(rel: Path, size: int) -> bool:
    return (rel.suffix.lower() in KEEP and size <= MAX and not {"demo", "agents"} & set(rel.parts)
            and ".min." not in rel.name)


def renamed(rel: PurePosixPath) -> PurePosixPath:
    return rel.with_name("RECIPE.md") if rel.name == "SKILL.md" else rel


def field(text: str, key: str) -> str:
    front = text.split("\n---", 1)[0]
    m = re.search(rf"^{key}:[ \t]*([\s\S]*?)(?=\n[A-Za-z_-]+:|\Z)", front, re.M)
    return " ".join(re.sub(r"^[>|][+-]?\s", "", m[1]).split()).strip("\"'") if m else ""


def do_import(clone: Path, sha: str) -> int:
    src = clone / "agent-skills"
    if any(d.exists() for d in (RECIPES, INDEX)):
        print("recipes/ or index/ exists: move them to the recycle bin first (nj-safe-delete)")
        return 1
    files = [p.relative_to(src) for c in CATS for p in (src / c).rglob("*") if p.is_file()]
    kept = {f.as_posix() for f in files if len(f.parts) > 2 and f.parts[1] not in SKIP and wanted(f, (src / f).stat().st_size)}
    INDEX.mkdir(parents=True)
    for rel in sorted(kept):
        dest = RECIPES / renamed(PurePosixPath(rel))
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not rel.endswith(".md"):
            shutil.copyfile(src / rel, dest)
            continue

        def fix(m: re.Match) -> str:
            if EXTERNAL.match(m[2]):
                return m[0]
            path, _, anchor = m[2].partition("#")
            target = os.path.normpath(PurePosixPath(rel).parent / path).replace("\\", "/")
            tail = f"#{anchor}" if anchor else ""
            if target in kept:
                return m[1] + str(PurePosixPath(path).with_name("RECIPE.md") if path.endswith("SKILL.md") else path) + tail + m[3]
            return m[1] + URL.format(sha=sha, path=target) + tail + m[3]

        dest.write_text(LINK.sub(fix, (src / rel).read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
    for cat in CATS:
        rows = []
        for md in sorted((RECIPES / cat).glob("*/RECIPE.md")):
            d = field(md.read_text(encoding="utf-8"), "description")
            d = d if len(d) <= 170 else d[:170].rsplit(" ", 1)[0] + " …"
            rows.append(f"- [{md.parent.name}](../recipes/{cat}/{md.parent.name}/RECIPE.md): {d}")
        (INDEX / f"{cat}.md").write_text(f"# {cat}: {len(rows)} recipes\n\n" + "\n".join(rows) + "\n",
                                         encoding="utf-8", newline="\n")
    return check()


def check() -> int:
    bad, count = [], 0
    for f in sorted(RECIPES.rglob("*")):
        if f.is_file() and "__pycache__" not in f.parts and not wanted(f.relative_to(RECIPES), f.stat().st_size):
            bad.append(f"unwanted file {f.relative_to(ROOT)}")
        if f.name == "SKILL.md":
            bad.append(f"nested SKILL.md {f.relative_to(ROOT)}")
    for md in [ROOT / "SKILL.md", *INDEX.glob("*.md"), *RECIPES.rglob("*.md")]:
        for m in LINK.finditer(md.read_text(encoding="utf-8")):
            if not EXTERNAL.match(m[2]) and not (md.parent / m[2].partition("#")[0]).exists():
                bad.append(f"broken link {md.relative_to(ROOT)} -> {m[2]}")
    for cat in CATS:
        index = (INDEX / f"{cat}.md").read_text(encoding="utf-8") if (INDEX / f"{cat}.md").exists() else ""
        for d in (RECIPES / cat).iterdir() if (RECIPES / cat).exists() else []:
            count += 1
            if not (d / "RECIPE.md").exists() or f"/{d.name}/RECIPE.md)" not in index:
                bad.append(f"not indexed {cat}/{d.name}")
    if not count:
        bad.append("no recipes found")
    print("\n".join(bad))
    print(f"{'FAIL' if bad else 'PASS'}: {count} recipes, {len(bad)} problem(s)")
    return int(bool(bad))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["check"]:
        sys.exit(check())
    if len(sys.argv) == 4 and sys.argv[1] == "import":
        sys.exit(do_import(Path(sys.argv[2]), sys.argv[3]))
    sys.exit(__doc__)
