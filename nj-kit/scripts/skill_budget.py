"""Token budget of every installed skill: exit 1 when a SKILL.md or a description is over its limit.
  python skill_budget.py [skills_dir ...]"""
import re, sys
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]
ROOTS = [Path.home() / ".claude/skills", KIT / "bundled", KIT.parent / "nj-plugin/skills"]
BODY, DESC = 4600, 340


def tokens(s):
    ar = len(re.findall(r"[\u0600-\u06ff]", s))
    return round((len(s) - ar) / 4 + ar / 2)


def description(text):
    fm = text.split("\n---", 1)[0]
    m = re.search(r"^description:[ \t]*([\s\S]*?)(?=\n[A-Za-z_-]+:|\Z)", fm, re.M)
    return re.sub(r"\s+", " ", re.sub(r"^[>|][+-]?\s", "", m[1])).strip().strip("\"'") if m else ""


def main():
    bad = total = chars = 0
    for root in [Path(a) for a in sys.argv[1:]] or ROOTS:
        for f in sorted(root.glob("*/SKILL.md")):
            t = f.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
            b, d = tokens(t), len(description(t))
            total, chars = total + b, chars + d
            if b > BODY or d > DESC or not d:
                bad += 1
                print(f"OVER {f.parent.name}: SKILL.md {b} tokens, description {d} characters")
    print(f"{'FAIL' if bad else 'PASS'}: {bad} over; all SKILL.md {total} tokens, all descriptions {chars} characters")
    return int(bool(bad))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
