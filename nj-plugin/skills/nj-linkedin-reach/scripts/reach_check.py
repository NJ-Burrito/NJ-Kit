#!/usr/bin/env python3
"""reach_check.py - deterministic pre-publish checker for a LinkedIn post (Arabic and English).

Usage:
  PYTHONUTF8=1 python -B reach_check.py post.txt [more.txt ...]   (use - for stdin)
  python -B reach_check.py --json post.txt
  python -B reach_check.py --selftest

Exit code: 0 = PASS, 2 = FAIL (a red flag fired), 1 = usage error.

Hygiene, not a forecast. The research behind it (references/rules.md) found small observational
effects only, so there is NO numeric score. The verdict comes only from red flags that are measured
or official:
  G1 bait         a comment, tag, save, repost or like request            [LINKEDIN OFFICIAL]
  (G2, the emoji-plus-label opener, is ADVISORY A2 since 2026-12-21: it fired on 41 of 47 posts of the
   one account studied, its best ones included, so it cannot separate good from weak)
Everything else prints as an ADVISORY line, never as a score and never as a verdict:
  digit in line 1 (R1), countable detail in the body (R2), a closing question or a question followed
  by an options list (R4/A1; keep one only when it completes the thought, the script cannot judge
  that), line 1 past the fold (R9, claimed), link, more than 3 hashtags, no first-hand signal (proxy),
  filler phrases (house list), mixed-script preview reminder.
Not checked: length, line count, paragraph shape (R3/A5: no target), truth of numbers, pods (manual).
"""
import json
import re
import sys

# ----- text helpers (digits: Latin, Arabic-Indic, Persian) -----
DIG = "0-9٠-٩۰-۹"
NUM_RE = re.compile(rf"(?<![\w.])[{DIG}]+(?:[.,،٫][{DIG}]+)*%?(?![\w])")
LISTMARK_RE = re.compile(rf"^\s*(?:[{DIG}]+\s*[.)\-–:]|[-•*▪●◦✅✔☑→➡👉➤▶🔹🔸]+)\s*", re.M)
URL_RE = re.compile(r"https?://\S+|www\.\S+|\b\w+\.(?:com|io|jo|dev|org|net)/\S*")
TAG_RE = re.compile(r"[#@]\S+")
HASHTAG_RE = re.compile(r"#\w+")
QMARKS = ("?", "؟")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B06\u2705\u2764\u2728\u203C\u2049\u231A-\u23FF]")
AR_RE = re.compile(r"[\u0600-\u06FF]")
LAT_RE = re.compile(r"[A-Za-z]")

# G1 bait. Each pattern needs the ask itself (an imperative opening a sentence, or the "to get / if you agree"
# part), so ordinary sentences such as "the link is in the first comment below" or "I had to repost this" pass.
LEAD = r"(?:^|[.!?,:\n]\s*|\bplease\s+|\band\s+|\bthen\s+)"
AR = r"(?:^|[.!?؟،,:\n]\s*|(?<![\u0600-\u06FF])(?:و|ف|ثم\s+))"
BAIT_PATTERNS = [
    LEAD + r"comment\s+[\"“'‘]?[\w\- ]{1,30}[\"”']?\s+(below|to\s+(get|receive|download|win|join)|and\s+i(\s+will|'ll)\s+(send|dm|share))",
    LEAD + r"comment\s+(below|yes\b|[\"“])",
    LEAD + r"drop\s+(a|an|your)\s+[^\n]{0,20}?\s*(in|below)\s+the\s+comments?",
    LEAD + r"tag\s+(a|your|someone|three|3|two|2)\s+(friend|colleague|coworker|teammate|person|people|who)\b",
    LEAD + r"tag\s+someone\b",
    LEAD + r"save\s+this\s+(post|for\s+later)\b",
    LEAD + r"repost\s+(this|if|to)\b",
    LEAD + r"like\s+(this\s+)?(post\s+)?if\s+you\b",
    LEAD + r"follow\s+(me\b|for\s+(more|daily|tips)|to\s+get)",
    LEAD + r"type\s+[\"“']?(yes|1|me)[\"”']?\s+(below|in\s+the\s+comments)",
    AR + r"اكتب\w*\s+[^\n]{0,30}(في|ب|بال)\s*(ال)?تعليقات",
    AR + r"(علّق|علق|كومنت|علقوا|علّقوا)\w*\s+(ب|بـ)\s*(كلمة|ال)",
    AR + r"(علّق|علق)\w*\s+(بـ?\s*)?(نعم|تم|ابعتلي|أريد|اريد)\b",
    AR + r"(?:اعمل\w*\s+)?(منشن|تاغ)\w*\s+(ل|لـ)?(صديق|زميل|حد|شخص|شخصاً|شخصا)",
    AR + r"(احفظ|احفظوا)\w*\s+(هذا\s+|هاد\w*\s+)?(المنشور|البوست)",
    AR + r"(أعد|اعد|شارك|شاركوا)\s+(نشر\s+)?(هذا\s+)?(المنشور|البوست)\s+(مع|لـ?)",
    AR + r"(ضع|حط)\w*\s+لايك\s+(إذا|اذا|لو)",
]
BAIT_RES = [re.compile(p, re.I | re.M) for p in BAIT_PATTERNS]

GENERIC_CLOSERS = (
    "what do you think", "what are your thoughts", "your thoughts", "thoughts?", "do you agree", "agree?",
    "let me know in the comments", "what do u think",
    "شو رأيكم", "شو رايكم", "ما رأيكم", "ما رايكم", "رأيكم", "رايكم", "ما رأيك", "ما رايك", "شو رأيك", "شو رايك",
    "وش رايك", "تتفقون", "تتفق معي",
)
# HOUSE list of generic filler phrases, not evidence; advisory only
BOILERPLATE = (
    "in today's fast-paced", "in today's digital", "game-changer", "game changer", "let's dive in", "let's dive into",
    "unlock the power", "here's the thing", "in conclusion", "it's not just", "delve into", "at the end of the day",
    "في عالم اليوم", "في عصرنا الحالي", "في عصر التكنولوجيا", "لا شك أن", "لا شك ان", "دعونا نغوص",
)
FIRST_PERSON_EN = re.compile(r"\b(i|i'm|i've|i'd|i'll|my|me|mine|we|our|we've|we're)\b", re.I)
FIRST_PERSON_AR = {"أنا", "انا", "عندي", "عندنا", "معي", "لدي", "لدينا", "كنت", "صرت", "حسيت", "حسّيت", "اكتشفت",
                   "قارنت", "جربت", "جرّبت", "لقيت", "وجدت", "قررت", "بشتغل", "اشتغلت", "عملت", "كتبت", "شفت", "رأيت",
                   "غلطت", "نسيت", "خسرت", "تعلمت", "تعلّمت", "بدأت", "بلشت"}
TIME_ANCHOR_AR = ("قبل كم يوم", "أمس", "امس", "اليوم الصبح", "الأسبوع الماضي", "الاسبوع الماضي", "بالأمس")
FOLD_CHARS = 140  # CLAIMED by AuthoredUp (mobile fold, approximate); advisory only


def lines_of(text):
    return [l.rstrip() for l in text.replace("\r", "").split("\n")]


def nonempty(text):
    return [l.strip() for l in lines_of(text) if l.strip()]


def tail_lines(text):
    """non-empty lines with trailing hashtag/URL-only lines removed"""
    ls = nonempty(text)
    while ls and not TAG_RE.sub("", URL_RE.sub("", ls[-1])).strip():
        ls.pop()
    return ls


def numbers_in(text):
    """true digits only: not a list marker, URL, hashtag, year, or part of a word (S3, k8s)"""
    t = LISTMARK_RE.sub("", TAG_RE.sub(" ", URL_RE.sub(" ", text)))
    return [m.group(0) for m in NUM_RE.finditer(t) if not re.fullmatch(r"(19|20)\d\d", m.group(0))]


def ends_with_question(line):
    return any(q in line for q in QMARKS)


def starts_with_emoji(text):
    t = text.strip()
    return bool(t) and bool(EMOJI_RE.match(t[:2]))


def has_first_person(text):
    if FIRST_PERSON_EN.search(text):
        return True
    toks = re.findall(r"[\u0600-\u06FF]+", text)
    # shortcut: a word list, no morphology (a "ني" suffix test matched "يعني"); upgrade only with a real analyser
    if any(w in FIRST_PERSON_AR for w in toks):
        return True
    return any(a in text for a in TIME_ANCHOR_AR)


# ----- red flags (verdict) -----
def gate_bait(text):
    hits = [m.group(0).strip() for r in BAIT_RES for m in [r.search(text)] if m]
    if hits:
        return "FAIL", "bait request found: " + "; ".join(h[:50] for h in hits[:3])
    return "PASS", "no comment, tag, save, repost or like request"


def gate_label_opener(text):
    ls = nonempty(text)
    first = ls[0] if ls else ""
    if starts_with_emoji(text) and (len(first.split()) <= 7 or re.search(r"[:|\-–—]", first)):
        return "FAIL", "line 1 is an emoji plus a short label: open with a sentence that holds a person, a problem or a moment"
    return "PASS", "line 1 is not an emoji plus a label"


# ----- advisories (never change the verdict) -----
def digit_in_line1(text):
    ls = nonempty(text)
    return (True, "line 1 carries a number") if ls and numbers_in(ls[0]) else \
        (False, "no true digit in line 1 (R1; fine if none is natural, never invent one)")


def body_detail(text):
    n = numbers_in("\n".join(nonempty(text)[1:]))
    return (True, f"{len(n)} countable detail(s) in the body") if n else \
        (False, "no number in the body (R2: a count, minutes, a version, a date)")


def question_with_options(text):
    """True when the post ends on a question followed by an options block (a poll-style ask):
    the last paragraph is 2+ short unpunctuated lines and the paragraph before it ends on a question."""
    paras, cur = [], []
    for l in lines_of(text):
        if l.strip():
            cur.append(l.strip())
        elif cur:
            paras.append(cur)
            cur = []
    if cur:
        paras.append(cur)
    while paras and not TAG_RE.sub("", URL_RE.sub("", " ".join(paras[-1]))).strip():
        paras.pop()  # trailing hashtag/URL block
    if len(paras) < 2:
        return False
    last, prev = paras[-1], paras[-2]
    opts = len(last) >= 2 and all(len(x.split()) <= 4 and not x.endswith((".", "!", "؟", "?", "،", ",")) for x in last)
    return opts and ends_with_question(prev[-1])


def ending(text):
    """(plain, reason). A question is the ending when the last line asks, or a question is followed by options."""
    tl = tail_lines(text)
    if not tl:
        return False, "empty post"
    last = tl[-1]
    if ends_with_question(last):
        if any(g in last.lower() for g in GENERIC_CLOSERS):
            return False, "ends on a generic question: drop it"
        return False, "ends on a question: plain is the default (R4/A1); keep it only if it completes the thought"
    if question_with_options(text):
        return False, "ends on a question followed by an options list: same as a closing question (R4/A1)"
    return True, "plain ending"


def advisories(text):
    out = []
    ls = nonempty(text)
    for cid, fn in (("R1", digit_in_line1), ("R2", body_detail)):
        ok, why = fn(text)
        if not ok:
            out.append((cid, why))
    ok, why = ending(text)
    if not ok:
        out.append(("R4", why))
    if not ls:
        return out
    first = ls[0]
    if len(first) > FOLD_CHARS:
        out.append(("R9", f"line 1 is {len(first)} characters: make the opening complete before the fold, about {FOLD_CHARS} [CLAIMED]"))
    if URL_RE.search(text):
        out.append(("R11", "link in the body: sources conflict; first comment or none is the safe default"))
    nt = len(HASHTAG_RE.findall(text))
    if nt > 3:
        out.append(("R12", f"{nt} hashtags: use 0-3, relevant only"))
    low = text.lower()
    bp = [b for b in BOILERPLATE if b in low]
    if bp:
        out.append(("R8", "filler phrase: " + ", ".join(bp[:3]) + " [house list, not evidence]"))
    if not numbers_in(text) and not has_first_person(text):
        out.append(("R8", "no first-hand signal found (no number, no first person, no time anchor); proxy only, confirm the post has something you did or saw"))
    return out


def confirm_lines(text):
    out = ["every number is true and provable (house gate; the script cannot know)",
           "no pod and no bait; reply to genuine comments the same day (LinkedIn states it acts against pods and comment automation: a risk note in rules.md, your call)"]
    if AR_RE.search(text) and LAT_RE.search(text):
        out.append("mixed Arabic/English: check the live preview at 390 px (digits, hashtags and Latin terms can reorder)")
    return out


def analyse(text):
    flags = []
    st, why = gate_bait(text)
    if st == "FAIL":
        flags.append({"id": "G1 bait", "why": why})
    adv = [{"id": i, "why": w} for i, w in advisories(text)]
    # G2 demoted to advisory 2026-12-21: it fired on 41 of 47 own posts, 7 of the top 11 included, so it does not separate good from weak.
    st, why = gate_label_opener(text)
    if st == "FAIL":
        adv.insert(0, {"id": "A2 label opener", "why": why})
    return {"verdict": "FAIL" if flags else "PASS", "red_flags": flags, "advisories": adv, "confirm": confirm_lines(text)}


def render(name, r):
    L = [f"== {name}", f"VERDICT: {r['verdict']}   red flags {len(r['red_flags'])}   advisories {len(r['advisories'])} (no score: hygiene, not a forecast)"]
    for f in r["red_flags"]:
        L.append(f"  [RED FLAG] {f['id']}: {f['why']}")
    for a in r["advisories"]:
        L.append(f"  [ADVISORY] {a['id']}: {a['why']}")
    for c in r["confirm"]:
        L.append(f"  [CONFIRM] {c}")
    return "\n".join(L)


# ----- selftest -----
def selftest():
    # bait: positives
    for t in ["Comment YES below and I'll send it", "comment \"guide\" to get the template", "Tag a friend who needs this",
              "Save this post for later", "Repost this if you agree", "Like this if you agree", "Drop a 🔥 in the comments",
              "اكتب كلمة دليل في التعليقات", "علّق بكلمة نعم", "احفظ المنشور", "اعمل منشن لزميل", "أعد نشر المنشور مع فريقك"]:
        assert gate_bait(t)[0] == "FAIL", t
    # bait: negatives that must NOT block
    for t in ["I wrote a share function for the test runner", "What's the best excuse you've heard?",
              "قرأت التعليقات على المنشور وتعلمت منها", "We follow the same steps every time", "I save time with this",
              "Comment on a PR within a day", "شاركت الملف مع الفريق", "The test reads the comments column",
              "Link is in the first comment below", "I had to repost this after the upload failed",
              "The 3 steps I follow for every flaky test", "It's like if you skip the log", "We tag a person in the commit",
              "I'll save this for later", "أعد نشر البيئة على السيرفر", "ما اكتبه في التعليقات هو رأيي"]:
        assert gate_bait(t)[0] == "PASS", t
    # label opener: positives and negatives
    for t in ["🔒 A bug report can leak data\nbody", "🤖 Planner, Generator, Healer", "🚀 New: faster runs", "🗺️ ابدأ بلغة برمجة واحدة"]:
        assert gate_label_opener(t)[0] == "FAIL", t
    for t in ["I ran the suite 3 times and it passed\nbody", "No emoji here at all", "\"It works on my machine\" is not a test result.\n\n😂",
              "🚀 Yesterday I broke the build while fixing a typo in the README for the third time this month"]:
        assert gate_label_opener(t)[0] == "PASS", t
    # numbers
    assert numbers_in("S3 and k8s,\n1. list item\nin 2024, 30% in ٣ weeks https://x.com/a1") == ["30%", "٣"]
    assert numbers_in("24 times in 5 hours") == ["24", "5"]
    assert numbers_in("no digits here") == []
    assert digit_in_line1("I lost 3 clients in 2024.\nHere is why.")[0]
    assert not digit_in_line1("Lost clients in 2024.\nHere is why 3.")[0]
    assert digit_in_line1("اكتشفت شيئاً في 11 منشور.\nالباقي")[0]
    assert body_detail("Line one.\nIt took 40 minutes.")[0]
    assert not body_detail("Line 1 has 3.\nNothing countable below.")[0]
    # endings, including a question followed by an options list
    assert ending("Plain ending.\n\n#qa #ai")[0]
    assert not ending("Plain.\n\nWhat do you think?")[0] and "generic" in ending("Plain.\n\nWhat do you think?")[1]
    assert "generic" not in ending("Plain.\n\nWhat was the last bug you shipped on a green build?")[1]
    assert not ending("بدون نهاية.\n\nشو آخر خطأ عملته؟")[0]
    assert ending("When the build fails we read the log.\nThen we fix it.")[0]  # no question mark
    opts = "Imagine a bug in production.\n\nWho should look first?\n\nDeveloper\nQA\nProduct\nTeam"
    assert question_with_options(opts) and not ending(opts)[0] and "options" in ending(opts)[1]
    assert question_with_options("تخيّل طلع Bug.\n\nمين يبدأ التحقيق؟\n\nDeveloper\nQA\nProduct\nTeam")
    assert not question_with_options("Why?\n\nWe read the log.\nThen we fix it.")      # last block is prose, not options
    assert not question_with_options("Steps I follow.\n\nRead the log\nFix the test\nRe-run")  # options without a question before
    assert not question_with_options("Who starts?\n\nOne option only")                  # one line is not a list
    assert ending(opts + "\n\n#qa #ai")[0] is False                                       # trailing hashtags do not hide it
    # advisories
    ids = lambda t: {i for i, _ in advisories(t)}
    assert "R9" in ids("x" * 150 + "\nbody")
    assert "R11" in ids("I wrote it up here https://example.com/post\nok")
    assert "R12" in ids("I did it #a #b #c #d") and "R12" not in ids("I did it #a #b")
    assert "R8" in ids("In today's fast-paced world, quality matters.\nWe test.")
    assert "R8" in ids("Generic statement about testing.\nAnother generic one.")
    assert "R8" not in ids("I fixed 3 bugs today.") and "R8" not in ids("أنا اكتشفت غلطة في السكريبت")
    assert "R1" in ids("Plain line.\nIt took 40 minutes.") and "R1" not in ids("I found 3 bugs.\nIt took 40 minutes.")
    # verdict comes only from red flags; advisories never fail a post, and there is no score
    r = analyse("Comment YES below for the checklist\nI found 3 bugs.")
    assert r["verdict"] == "FAIL" and r["red_flags"][0]["id"].startswith("G1")
    r = analyse("🚀 New feature: faster runs\nI found 3 bugs.")
    assert r["verdict"] == "PASS" and r["advisories"][0]["id"].startswith("A2")
    r = analyse("Generic statement.\n\nWhat do you think?")           # many advisories, no red flag
    assert r["verdict"] == "PASS" and len(r["advisories"]) >= 3 and "met" not in r
    r = analyse("I found 3 flaky tests in one suite.\nOne retry hid all of them for 40 days.\nI read the log first now.")
    assert r["verdict"] == "PASS" and r["advisories"] == []
    assert analyse("خسرت ٣ عملاء بسبب إيميل.\nراجعته ٤ مرات.\nصرت أقرأ السجل أول.")["advisories"] == []
    assert analyse("")["verdict"] == "PASS"
    assert any("390" in c for c in confirm_lines("كتبت test جديد"))
    assert not any("390" in c for c in confirm_lines("plain english"))
    print("selftest OK")


def main(argv):
    if "--selftest" in argv:
        selftest()
        return 0
    as_json = "--json" in argv
    paths = [a for a in argv if not a.startswith("--") or a == "-"]
    if not paths:
        print(__doc__)
        return 1
    results = []
    for p in paths:
        text = sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()
        results.append((p, analyse(text)))
    if as_json:
        print(json.dumps({p: r for p, r in results}, ensure_ascii=False, indent=1))
    else:
        for p, r in results:
            print(render(p, r))
        if len(results) > 1:
            print("\nSUMMARY (name | verdict | red flags | advisories)")
            for p, r in results:
                print(f"  {p} | {r['verdict']} | {','.join(f['id'] for f in r['red_flags']) or '-'} | {len(r['advisories'])}")
    return 2 if any(r["verdict"] == "FAIL" for _, r in results) else 0


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
