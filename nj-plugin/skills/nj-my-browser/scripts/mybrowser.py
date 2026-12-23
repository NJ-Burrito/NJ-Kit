#!/usr/bin/env python3
"""mybrowser.py - read and use the owner's own open browser, signed in as the owner. Windows, Chrome or Edge.

It sees the page through Windows accessibility, the way a screen reader does: no debugging port, no test browser,
no injected script, no copied cookies. The tab must be the front tab of its window. The window may be
covered; one that was never on screen is brought to the front for a moment, which does not always help:
then the owner clicks it once. The screen is given back. Before the keyboard or the screen is taken, a card
asks the owner (nj-takeover); it starts when they agree or do not answer, and stops the moment they move the mouse. --again asks once more, only after they stopped it and then said go on in the chat.

  mybrowser.py windows                              open browser windows and their front tab
  mybrowser.py read  <title> [--links] [--max 200]  the page as text (links with --links)
  mybrowser.py find  <title> <words>                controls whose name contains the words
  mybrowser.py press <title> <exact name> [--nth N] [--write]
  mybrowser.py type  <title> <field name> <text> [--keys]   fills the field, sends nothing; --keys types with real
                                                    keys, for an editor that ignores the first way
  mybrowser.py scroll <title> [pages]               down, or up with a negative number
  mybrowser.py --selftest

<title> is part of the tab's title. `press` opens links and tabs and moves around (more, next, close, search). Any
other control needs --write: give it only after the owner approved that exact action. Follow, connect and invite are
refused even then. Instagram, Facebook and Threads are read-only whatever is given.
Every command stops with exit 3 when the page shows a security check. Only the owner answers those.
"""
import os
import random
import re
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "nj-takeover", "scripts"))
import takeover  # the card that asks for the mouse and keyboard; no taking them without it

# What `press` may do without --write: move around the page. Everything else waits for the owner's yes.
SAFE = re.compile(r"^(show|see|view|load|read) (more|less|all|older|newer|previous|next|results?)\b|^…? ?(more|see more)$|"
                  r"^(next|previous|back|close|search|expand|collapse|open menu|menu|filters?|all filters|sort by.*)$|^page \d+$|"
                  r"^(المزيد|عرض المزيد|عرض الكل|التالي|السابق|رجوع|إغلاق|اغلاق|بحث|القائمة)$", re.I)
WRITES = re.compile(
    r"\b(post|publish|send|submit|share|repost|comment|reply|like|react|follow|unfollow|connect|invite|accept|ignore|"
    r"endorse|subscribe|unsubscribe|join|apply|buy|pay|order|checkout|delete|remove|block|report|clear|sign out|log ?out|"
    r"withdraw|save|confirm|message|vote|attend|add|download|install)\b|"
    r"(نشر|إرسال|ارسال|مشاركة|تعليق|رد|إعجاب|أعجبني|متابعة|حذف|شراء|دفع|اشتراك|تأكيد|حفظ|قبول|دعوة|مراسلة|رسالة|تواصل|إضافة|خروج)", re.I)
# Adding people is the owner's own click, always: --write does not open these.
NEVER = re.compile(r"\b(follow|connect|invite|add (as )?(a )?(friend|contact|connection)|send (connection )?(request|invitation))\b|"
                   r"(إضافة صديق|طلب صداقة|دعوة للتواصل)", re.I)
CHECKS = re.compile(
    r"captcha|i'?m not a robot|verify (you are|you'?re) (a )?human|security (check|verification)|unusual activity|"
    r"suspicious (activity|login)|confirm (it'?s|that it'?s) you|temporarily restricted|try again later|"
    r"لست (برنامج )?روبوت|نشاط غير (معتاد|اعتيادي)|تحقق أمني", re.I)


def read_only(url):
    """Meta restricts accounts quickly, so there the owner's account only reads. An unknown address counts too."""
    host = re.sub(r"^\w+://", "", url.strip().lower()).split("/")[0].split(":")[0]
    return not url.strip() or bool(re.search(r"(^|\.)(instagram|facebook|threads|messenger)\.(com|net)$", host))


def may_press(kind, name, write):
    """None when the press is allowed, else the reason it is not."""
    if NEVER.search(name):
        return "adding or following people is the owner's own click; give the owner the list"
    if write or SAFE.search(name.strip()) or (kind in ("HyperlinkControl", "TabItemControl") and not WRITES.search(name)):
        return None
    return "this may act for the owner. Show the owner what it will do, then repeat with --write"


def security_check(names):
    """The first short label that looks like a checkpoint. Long text (an article about captchas) is not one."""
    return next((n for n in names if len(n) < 120 and CHECKS.search(n)), None)


def page_lines(items, links=False):
    """(kind, name, value) rows to text; a child that repeats its parent's name is dropped."""
    out, last = [], None
    for kind, name, value in items:
        name = re.sub(r"\s+", " ", name).strip()
        if not name or (kind == "TextControl" and name == last):
            continue
        last = name
        if kind == "HeadingControl":
            name = "# " + name
        elif kind == "ButtonControl":
            name = f"[{name}]"
        elif kind == "EditControl":
            name = f"<{name}: {value}>"
        elif kind == "HyperlinkControl" and links and value:
            name = f"{name} -> {value}"
        out.append(name)
    return out


class Browser:
    def __init__(self):
        import comtypes
        import uiautomation
        self.a, self.COMError = uiautomation, comtypes.COMError

    def windows(self):
        return [w for w in self.a.GetRootControl().GetChildren()
                if w.ClassName == "Chrome_WidgetWin_1" and re.search(r" - (Google Chrome|.*Microsoft.* Edge)\W*$", w.Name)]

    def window(self, title):
        every = self.windows()
        hits = [w for w in every if title.lower() in w.Name.lower()]
        if len(hits) != 1:
            sys.exit(f"{len(hits)} windows have a front tab titled like {title!r}. Open: " + " | ".join(w.Name for w in every))
        return hits[0]

    def page(self, w):
        """The page only, never the browser's own toolbar: the biggest document on screen that has content."""
        front, docs = None, []
        for i in range(40):  # ready as soon as there is content, about 12 s at most
            try:
                docs = [c for c, _d in self.a.WalkControl(w, maxDepth=14)
                        if c.ControlTypeName == "DocumentControl" and c.BoundingRectangle.width() > 0 and c.Name]
                docs = [d for d in docs if d.GetFirstChildControl()]
                if docs:
                    return max(docs, key=lambda d: d.BoundingRectangle.width() * d.BoundingRectangle.height())
                if i == 3:  # a window that was covered since it opened has drawn nothing yet: show it once
                    takeover.ask("Bring one browser window to the front to read it", "Browser", 2)
                    front = self.a.GetForegroundControl()
                    w.SetActive()
            except self.COMError:
                pass
            finally:
                if front and i > 3 and docs:
                    front.SetActive()  # give the screen back
            time.sleep(.3)
        if front:
            front.SetActive()
        sys.exit("the page gave no accessible content. Ask the owner to click that tab once (a window that was never on screen has drawn nothing), then try again")

    def nodes(self, w, limit=6000):
        for _ in range(6):
            try:
                out = []
                for c, _d in self.a.WalkControl(self.page(w), includeTop=True, maxDepth=80):
                    out.append((c.ControlTypeName, c.Name or "", c))
                    if len(out) >= limit:
                        break
            except self.COMError:  # the page redrew while we read it
                time.sleep(.4)
                continue
            found = security_check([n for _k, n, _c in out])
            if found:
                print("STOP, the page shows a security check; the owner must answer it: " + found)
                sys.exit(3)
            return out
        sys.exit("the page keeps changing; try again")

    def url(self, w):
        p = self.page(w).GetPattern(self.a.PatternId.ValuePattern)
        return p.Value if p else ""

    def value(self, c, kind):
        if kind not in ("HyperlinkControl", "EditControl"):
            return ""
        p = c.GetPattern(self.a.PatternId.ValuePattern)
        return p.Value if p else ""

    def named(self, w, name, kinds=None):
        return [(k, n, c) for k, n, c in self.nodes(w)
                if n.strip().lower() == name.strip().lower() and (kinds is None or k in kinds)]


def pause(lo, hi):
    time.sleep(random.uniform(lo, hi))


def press(b, w, name, nth, write):
    hits = [h for h in b.named(w, name) if h[0] != "TextControl"]
    if not hits or nth > len(hits) or (len(hits) > 1 and not nth):
        sys.exit(f"{len(hits)} controls are named {name!r}; " + ("choose one with --nth" if len(hits) > 1 else "look with `find`"))
    kind, name, c = hits[(nth or 1) - 1]
    why = may_press(kind, name, write)
    if not why and write and may_press(kind, name, False) and read_only(b.url(w)):
        why = "this site is read-only for the owner's account"
    if why:
        print(f"REFUSED {name!r}: {why}.")
        sys.exit(2)
    s = c.GetPattern(b.a.PatternId.ScrollItemPattern)
    if s:
        s.ScrollIntoView()
    pause(.6, 1.8)
    r = c.BoundingRectangle
    takeover.mark((r.left + r.right) // 2, (r.top + r.bottom) // 2)  # shown only while a takeover is on
    for pattern, act in (("InvokePattern", "Invoke"), ("TogglePattern", "Toggle"),
                         ("SelectionItemPattern", "Select"), ("ExpandCollapsePattern", "Expand")):
        p = c.GetPattern(getattr(b.a.PatternId, pattern))
        if p:
            getattr(p, act)()
            print(f"pressed {kind[:-7]} {name!r}; read the page again to see what changed")
            return
    sys.exit(f"{name!r} cannot be pressed")


def type_text(b, w, field, text, keys, again=False):
    if read_only(b.url(w)) and not re.search(r"^(search|بحث)", field.strip(), re.I):
        print("REFUSED: this site is read-only for the owner's account; only its search box may be filled.")
        sys.exit(2)
    hits = b.named(w, field, ("EditControl", "ComboBoxControl", "DocumentControl", "GroupControl"))
    if len(hits) != 1:
        sys.exit(f"{len(hits)} fields are named {field!r}; look with `find`")
    c = hits[0][2]
    p = c.GetPattern(b.a.PatternId.ValuePattern)
    if p and not p.IsReadOnly and not keys:
        p.SetValue(text)
        takeover.typing()  # shown only while a takeover is on
        pause(.5, 1)
        if p.Value.replace("\r\n", "\n").strip() != text.strip():
            sys.exit(f"the field now holds {p.Value[:80]!r}, not the text; try --keys")
        print(f"filled {field!r} with {len(text)} characters; nothing was sent")
        return
    takeover.ask(f"Type {len(text)} characters into {field}. Nothing is sent.", re.sub(r" - (Google Chrome|.*Edge)\W*$", "", w.Name)[:60], 5, again)
    front = b.a.GetForegroundControl()
    w.SetActive()
    c.SetFocus()
    pause(.4, .9)
    for i, ch in enumerate(text):
        takeover.check()
        # checked before every key: the owner may click somewhere else at any moment
        now = b.a.GetForegroundControl()
        if not now or now.NativeWindowHandle != w.NativeWindowHandle or not c.HasKeyboardFocus:
            sys.exit(f"STOPPED after {i} characters: the field lost the keyboard")
        if ch == "\n":
            b.a.SendKeys("{Shift}({Enter})", interval=0, waitTime=0)  # a new line, never a send
        else:
            b.a.SendUnicodeChar(ch)
        pause(.04, .16)
    if front:
        front.SetActive()
    takeover.end(f"Typed {len(text)} characters into {field}. Nothing was sent.")
    print(f"typed {len(text)} characters into {field!r}; nothing was sent")


def scroll(b, w, pages):
    best = None
    for _k, _n, c in b.nodes(w):
        p = c.GetPattern(b.a.PatternId.ScrollPattern)
        if p and p.VerticallyScrollable:
            area = c.BoundingRectangle.width() * c.BoundingRectangle.height()
            if not best or area > best[0]:
                best = (area, p)
    if not best:
        sys.exit("nothing scrolls on this page")
    p, step = best[1], 1 if pages > 0 else -1
    for _ in range(abs(pages)):
        p.SetScrollPercent(-1, min(100, max(0, p.VerticalScrollPercent + step * p.VerticalViewSize * random.uniform(.7, .9))))
        pause(1.2, 3.5)
    print(f"at {p.VerticalScrollPercent:.0f}%")


def selftest():
    for n in ["Post", "Send now", "Like", "Celebrate", "Vote", "Attend", "Add", "Done", "OK", "أعجبني", "إرسال", "Save"]:
        assert may_press("ButtonControl", n, False) and not may_press("ButtonControl", n, True), n
    for n in ["Next", "Show more results", "Search", "Page 3", "المزيد", "Close"]:
        assert not may_press("ButtonControl", n, False), n
    for n in ["Follow Jane Doe", "Connect", "Invite Sam to connect", "Add friend", "إضافة صديق"]:
        assert may_press("ButtonControl", n, True) and may_press("HyperlinkControl", n, True), n
    assert not may_press("HyperlinkControl", "Home", False) and not may_press("TabItemControl", "People", False)
    assert may_press("HyperlinkControl", "Log out", False) and may_press("HyperlinkControl", "Delete post", False)
    assert security_check(["Home", "Verify you are human"]) and security_check(["Confirm it's you"])
    assert not security_check(["Home", "How a captcha works: " + "x" * 200])
    assert read_only("https://www.instagram.com/reel/x/") and read_only("facebook.com/a") and read_only("")
    assert not read_only("https://www.linkedin.com/feed/?u=instagram.com") and not read_only("file:///C:/x.html")
    rows = [("TextControl", "Hi", ""), ("TextControl", "Hi", ""), ("HyperlinkControl", "Docs", "https://x.y"),
            ("TextControl", "Docs", ""), ("ButtonControl", "Go", ""), ("EditControl", "Name", "Al"), ("TextControl", " ", "")]
    assert page_lines(rows, True) == ["Hi", "Docs -> https://x.y", "[Go]", "<Name: Al>"], page_lines(rows, True)
    print("selftest PASS")


def main(v):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if v == ["--selftest"]:
        return selftest()
    opt = {"--max": 200, "--nth": 0}
    for f in opt:
        if f in v:
            i = v.index(f)
            opt[f] = int(v[i + 1])
            del v[i:i + 2]
    links, write, keys, again = "--links" in v, "--write" in v, "--keys" in v, "--again" in v
    v = [x for x in v if x not in ("--links", "--write", "--keys", "--again")]
    need = {"windows": 1, "read": 2, "find": 3, "press": 3, "type": 4, "scroll": 2}
    if not v or len(v) < need.get(v[0], 99):
        sys.exit(__doc__)
    b = Browser()
    if v[0] == "windows":
        return print(*[w.Name for w in b.windows()], sep="\n")
    w = b.window(v[1])
    if v[0] == "read":
        rows = page_lines([(k, n, b.value(c, k) if links or k == "EditControl" else "") for k, n, c in b.nodes(w)], links)
        print(*rows[:opt["--max"]], sep="\n")
        if len(rows) > opt["--max"]:
            print(f"… {len(rows) - opt['--max']} more lines; use --max")
    elif v[0] == "find":
        hits = [(k, n) for k, n, _c in b.nodes(w) if v[2].lower() in n.lower()]
        print(*[f"{k[:-7]}: {n[:160]}" for k, n in dict.fromkeys(hits)] or ["nothing"], sep="\n")
    elif v[0] == "press":
        press(b, w, v[2], opt["--nth"], write)
    elif v[0] == "type":
        type_text(b, w, v[2], v[3], keys, again)
    else:
        scroll(b, w, int(v[2]) if len(v) > 2 else 1)


if __name__ == "__main__":
    main(sys.argv[1:])
