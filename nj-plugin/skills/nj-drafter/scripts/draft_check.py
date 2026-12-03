"""Checks a draft against nj-drafter's rules. PASS, or one FAIL line per broken rule.

    PYTHONUTF8=1 python draft_check.py email|result|bug|task|comment|mattermost|html FILE   (- reads stdin)
    PYTHONUTF8=1 python draft_check.py --selftest
"""
import re
import sys

RLI, PDI = "⁧", "⁩"
PRIORITY = ["Critical", "High", "Medium", "Low"]
BUG_BLOCKS = ["المشكلة", "الخطوات", "المتوقع", "الفعلي", "الدليل", "المرجع"]
FIELDS = r"(priority|severity|labels?|assignee|related|environment|build|verdict|source|الأولوية|الخطورة|الوسم|المكلف|البيئة|الإصدار|الحكم)"


def common(t):
    if re.search(r"(?i)\b(password|passwd|token|api[_ ]?key)\s*[:=]\s*\S{6,}", t) or re.search(r"كلمة (المرور|السر)\s*[:=]\s*\S+", t):
        yield "a password or token is in the text"
    for m in re.finditer(r"<(?!/?[a-z!])[^<>\n]{1,60}>|<(name|date|service|step|label|fact|build|criterion|screenshot)>", t):
        yield f"a placeholder is still there: {m.group(0)}"


def email(t):
    lines = [x.strip() for x in t.strip().splitlines() if x.strip()]
    if not lines or not re.match(r"(?i)(subject|الموضوع)\s*:\s*\S", lines[0]):
        yield "the first line must be «Subject: …»"
    if len(lines) < 2 or not re.match(r"(Dear |Hello|Good (morning|afternoon)|مرحباً|السادة|السيد)", lines[1]):
        yield "no greeting after the subject"
    if not re.search(r"(?m)^\s*(Thank you|Best regards|Kind regards|شكراً|مع التحية|وتفضلوا)", t):
        yield "no closing line (Thank you, / Best regards,)"
    for x in lines:
        if len(x.split()) > 70:
            yield f"a paragraph of {len(x.split())} words; split it: {x[:50]}…"


def result(t):
    labels = re.findall(r"(?m)^- \*\*(.+?):\*\*", t)
    if labels != ["الخدمة", "مُسنَد من", "النتيجة", "الوسم", "التذاكر"]:
        yield f"exactly five items, in order: الخدمة · مُسنَد من · النتيجة · الوسم · التذاكر (found {' · '.join(labels) or 'none'})"
    rows = re.findall(r"(?m)^\s+- ([A-Z][A-Z0-9]*-\d+)(.*)$", t)
    if not rows:
        yield "no ticket lines"
    seen = []
    for key, rest in rows:
        m = re.fullmatch(r" · (\w+) \| \w+\s*", rest)
        if not m or m.group(1) not in PRIORITY:
            yield f"{key}: write it as «KEY · Priority | Severity»"
        else:
            seen.append(PRIORITY.index(m.group(1)))
    if seen != sorted(seen):
        yield "sort the tickets Critical, High, Medium, Low"


def fields(t):
    for m in re.finditer(r"(?im)^[*\s{}a-z0-9.|]*?\*?" + FIELDS + r"\*?\s*:", re.sub(r"(?s)\{quote\}.*?\{quote\}", "", t)):
        yield f"«{m.group(1)}» is a Jira field, not a line in the text"


def blocks(t):
    parts = re.split(r"(?m)^h3\.\s*(.+)$", t)
    return [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]


def bug(t):
    bs = blocks(t)
    names = [next((b for b in BUG_BLOCKS if b in h), h) for h, _ in bs]
    if names != BUG_BLOCKS:
        yield f"blocks must be {' · '.join(BUG_BLOCKS)} (found {' · '.join(names) or 'none'})"
    for n, (_, body) in zip(names, bs):
        if n in ("المشكلة", "المتوقع", "الفعلي") and len(re.findall(r"(?m)^\* ", body)) > 3:
            yield f"«{n}» has more than 3 bullets"
        if n == "الخطوات" and not re.search(r"(?m)^# ", body):
            yield "the steps are not numbered (# …)"
        if n == "الدليل" and not re.search(r"!.+?!|\{\{.+?\}\}", body):
            yield "no screenshot under «الدليل»"
    yield from fields(t)


def task(t):
    bs = blocks(t)
    if not 1 <= len(bs) <= 3:
        yield f"1 to 3 blocks (found {len(bs)})"
    yield from fields(t)


def comment(t):
    bs = blocks(t)
    if not bs or not re.match(r"(✅|❌|⛔|🔁|🔎|📌)", bs[0][0]) or not t.lstrip().startswith("h3."):
        yield "the first line must be the verdict heading (✅ ❌ ⛔ 🔁 🔎 📌)"
    elif not bs[0][0].startswith(("🔎", "📌")) and not re.search(r"!.+?!", t):
        yield "no screenshot: a tested ticket's comment carries its evidence"


def mattermost(t):
    if "|" in t:
        yield "no tables and no «|»"
    if re.search(r"[←→⇐⇒]|->|=>", t):
        yield "no arrows"
    for x in t.splitlines():
        if not x.startswith("- "):
            continue
        m = re.fullmatch(r"- \[[^\]]+\]\(https?://[^)]+\) :[\w+-]+: " + RLI + "(.+)" + PDI, x.rstrip())
        if not m:
            yield f"line must be: link, emoji, then the status between RLI and PDI: {x[:60]}"
        elif not 2 <= len(m.group(1).split()) <= 5:
            yield f"status is 2 to 5 words: {m.group(1)}"


def html(t):
    if not re.search(r"<html[^>]*dir=[\"']?rtl", t):
        yield "the page is not right to left (<html dir=\"rtl\">)"
    if not re.search(r"color-scheme:\s*dark", t):
        yield "the page is not dark (color-scheme: dark)"
    small = sorted({float(x) for x in re.findall(r"font(?:-size)?:[^;}]*?(\d+(?:\.\d+)?)px", t) if float(x) < 16})
    if small:
        yield f"text under 16 px: {small}"
    for m in re.finditer(r"<(?:img|script|video|source)[^>]+src=[\"'](?!data:|#)([^\"']+)|<link[^>]+href=[\"'](?!data:)([^\"']+)", t):
        yield f"not self-contained: {(m.group(1) or m.group(2))[:60]}"


KINDS = {f.__name__: f for f in (email, result, bug, task, comment, mattermost, html)}


def check(kind, t):
    t = t.replace("\r\n", "\n")
    return [*(common(t) if kind != "html" else ()), *KINDS[kind](t)]


def selftest():
    b = "h3. ❌ المشكلة\n* س\nh3. 🔁 الخطوات\n# أ\nh3. ✅ المتوقع\n* س\nh3. ❌ الفعلي\n* س\nh3. 🖼️ الدليل\n!a.png|width=900!\nh3. 📄 المرجع\n* *الوثيقة:* س\n"
    r = "- **الخدمة:** «س»\n- **مُسنَد من:** س\n- **النتيجة:** 2 بنداً\n- **الوسم:** x\n- **التذاكر:**\n  - AB-1 · High | Major\n  - AB-2 · Low | Minor\n"
    m = f"- [AB-1](https://j/AB-1) :ok: {RLI}تم الإصلاح اليوم{PDI}"
    e = "Subject: Proposal: footer (3 versions)\n\nDear Sam,\n\nIn one line: a proposal.\n\nThank you,\nN"
    c = "h3. ✅ نتيجة إعادة الاختبار: تم الإصلاح\n* *البيئة:* staging\n!a.png|thumbnail!"
    h = '<html dir="rtl"><style>:root{color-scheme:dark}p{font-size:18px}</style><img src="data:x">'
    good = [("bug", b), ("result", r), ("mattermost", m), ("email", e), ("comment", c), ("html", h), ("task", "h3. س\n* AB-1: تم الإصلاح")]
    bad = [("bug", b + "* *الأولوية:* عالية"), ("bug", b.replace("# أ", "* أ")), ("bug", b.split("h3. 📄")[0]), ("bug", b.replace("* س", "* <name>", 1)),
           ("result", r.replace("High", "Low", 1).replace("Low | Minor", "High | Minor")), ("result", r + "- **ملاحظات:** س\n"),
           ("mattermost", m.replace(RLI, "")), ("mattermost", "| a | b |"), ("email", e.replace("Dear Sam,\n", "")), ("email", e + "\npassword: hunter22"),
           ("comment", c.replace("!a.png|thumbnail!", "")), ("comment", "مرحباً\n" + c), ("html", h.replace("18px", "12px")), ("html", h.replace("data:x", "a.png")), ("task", "بلا أقسام")]
    for k, t in good:
        assert not check(k, t), (k, check(k, t))
    for k, t in bad:
        assert check(k, t), (k, "should fail", t)
    print(f"selftest PASS: {len(good)} good drafts accepted, {len(bad)} bad ones refused")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif len(sys.argv) != 3 or sys.argv[1] not in KINDS:
        sys.exit(__doc__)
    else:
        text = sys.stdin.read() if sys.argv[2] == "-" else open(sys.argv[2], encoding="utf-8-sig").read()
        problems = check(sys.argv[1], text)
        print("\n".join(f"FAIL {p}" for p in problems) or "PASS")
        sys.exit(1 if problems else 0)
