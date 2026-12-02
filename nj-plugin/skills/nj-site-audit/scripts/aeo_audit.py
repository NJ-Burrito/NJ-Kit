#!/usr/bin/env python3
"""nj-site-audit Group G, AEO/GEO part (checks G18-G35). Standard library only.

Imported by seo_audit.py (`run_aeo(audit)` after the SEO checks). Severity rules
(research-aeo-geo-2026-12.md): FAIL ("error") only for the evidence-backed hard gates
(G18 search bot blocked, G19 bot-UA fetch blocked, G30 snippet/AI-use directives,
G31 AI-manipulation text; unparseable JSON-LD stays G7). Everything else is WARN or
note. Every finding carries `basis`: "evidence" (vendor doc or measurement) or
"claim" (hygiene or an untested belief). llms.txt absence never fails.
"""
import datetime, json, re, urllib.parse, urllib.robotparser
from html.parser import HTMLParser

AEO_GROUPS = {
    "G18": "AI-crawler robots matrix", "G19": "Bot-UA fetch parity", "G20": "Server-rendered answer text",
    "G21": "One-sentence definition", "G22": "Question headings, answer-first", "G23": "SoftwareApplication JSON-LD",
    "G24": "Entity-name consistency", "G25": "Person/Organization graph", "G26": "FAQPage parity",
    "G27": "Freshness metadata", "G28": "IndexNow key file", "G29": "Bing verification", "G30": "Snippet / AI-use directives",
    "G31": "AI-manipulation text", "G32": "Fact sheet in HTML", "G33": "Evidence blocks", "G34": "llms.txt format",
    "G35": "Arabic twin completeness",
}

# Pinned 2026-12-03 from the vendors' own pages (retrieval date and URL per row).
# Claude-SearchBot / Claude-User / ClaudeBot: support.claude.com publishes the robots tokens only, no UA string.
# Bingbot: no UA string could be read from a Bing primary page, so it is not fetched in G19.
BOT_UA = {
    "OAI-SearchBot": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36; compatible; OAI-SearchBot/1.4; +https://openai.com/searchbot",
    "ChatGPT-User": "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; ChatGPT-User/1.0; +https://openai.com/bot",
    "PerplexityBot": "Mozilla/5.0 (compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)",
    "Perplexity-User": "Mozilla/5.0 (compatible; Perplexity-User/1.0; +https://perplexity.ai/perplexity-user)",
}
BOT_UA_SOURCES = {"OAI-SearchBot": "https://developers.openai.com/api/docs/bots", "ChatGPT-User": "https://developers.openai.com/api/docs/bots",
                  "PerplexityBot": "https://docs.perplexity.ai/guides/bots", "Perplexity-User": "https://docs.perplexity.ai/guides/bots"}
BOT_UA_DATE = "2026-12-03"
BROWSER_UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
SEARCH_BOTS = ["OAI-SearchBot", "Claude-SearchBot", "PerplexityBot", "Bingbot", "Googlebot"]
FETCH_BOTS = ["ChatGPT-User", "Claude-User", "Perplexity-User"]
TRAIN_BOTS = ["GPTBot", "ClaudeBot", "Google-Extended", "Applebot-Extended", "CCBot"]  # last two: no source retrieved
# Google's accepted applicationCategory values, read 2026-12-03 at
# https://developers.google.com/search/docs/appearance/structured-data/software-app
GOOGLE_APP_CATEGORIES = {
    "GameApplication", "SocialNetworkingApplication", "TravelApplication", "ShoppingApplication", "SportsApplication",
    "LifestyleApplication", "BusinessApplication", "DesignApplication", "DeveloperApplication", "DriverApplication",
    "EducationalApplication", "HealthApplication", "FinanceApplication", "SecurityApplication", "BrowserApplication",
    "CommunicationApplication", "DesktopEnhancementApplication", "EntertainmentApplication", "MultimediaApplication",
    "HomeApplication", "UtilitiesApplication", "ReferenceApplication"}
# Bing verification: meta name msvalidate.01 (learn.microsoft.com/en-us/bingwebmaster/verifying-wordpress) and the
# XML file BingSiteAuth.xml (bing.com/webmasters/help/add-and-verify-site-12184f8b), both read 2026-12-03.
BING_FILE = "BingSiteAuth.xml"

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
BLOCK = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "dt", "dd", "td", "th", "blockquote", "figcaption", "summary", "div",
         "section", "article", "main", "header", "footer", "nav", "aside", "ul", "ol", "dl", "table", "tr", "details", "form",
         "button", "body", "label"}
KINDS = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "dt", "dd", "td", "th", "blockquote", "figcaption", "summary"}
HIDE_STYLE = re.compile(r"display\s*:\s*none|visibility\s*:\s*hidden|font-size\s*:\s*0(?:px|rem|em)?\s*(?:;|$)|opacity\s*:\s*0\s*(?:;|$)|"
                        r"(?:left|top|text-indent)\s*:\s*-\d{3,}", re.I)
WHITE = re.compile(r"(?<![-\w])color\s*:\s*(?:#fff(?:fff)?|white)\b", re.I)
WHITE_BG = re.compile(r"background(?:-color)?\s*:\s*(?:#fff(?:fff)?|white)\b", re.I)


def words(t):
    return len(re.findall(r"\w+", t))


def nrm(t):
    return re.sub(r"[\W_]+", " ", (t or "").lower()).strip()


def _hidden(a):
    st = a.get("style", "")
    return ("hidden" in a or a.get("aria-hidden", "").lower() == "true" or bool(HIDE_STYLE.search(st))
            or bool(WHITE.search(st) and WHITE_BG.search(st)))


class TextParser(HTMLParser):
    """Raw-HTML text blocks with hidden / collapsed / chrome (nav, footer) / data-nosnippet flags."""

    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.blocks, s.comments, s.stack, s.buf, s.links, s.skip, s.cur_a = [], [], [], [], [], 0, None

    def top(s):
        return s.stack[-1] if s.stack else {"tag": "body", "hidden": False, "collapsed": False, "chrome": False, "nosnippet": False}

    def flush(s):
        t = " ".join("".join(s.buf).split())
        if t or s.links:
            tp = s.top()
            s.blocks.append({"kind": tp["tag"] if tp["tag"] in KINDS else "text", "text": t, "hidden": tp["hidden"],
                             "collapsed": tp["collapsed"], "chrome": tp["chrome"], "nosnippet": tp["nosnippet"], "links": s.links})
        s.buf, s.links = [], []

    def handle_starttag(s, tag, attrs):
        a = {k.lower(): (v if v is not None else "") for k, v in attrs}
        if tag in ("script", "style", "noscript", "template"):
            s.skip += 1
            return
        if s.skip:
            return
        if tag == "br":
            s.buf.append(" ")
            return
        if tag in VOID:
            return
        par = s.top()
        e = {"tag": tag, "hidden": par["hidden"] or _hidden(a), "chrome": par["chrome"] or tag in ("nav", "footer"),
             "nosnippet": par["nosnippet"] or "data-nosnippet" in a,
             "collapsed": par["collapsed"] or (par["tag"] == "details" and not par.get("open") and tag != "summary"),
             "open": "open" in a}
        e["blockish"] = tag in BLOCK or any(e[k] != par[k] for k in ("hidden", "chrome", "nosnippet", "collapsed"))
        if e["blockish"]:
            s.flush()
        s.stack.append(e)
        if tag == "a" and a.get("href"):
            s.cur_a = [a["href"], []]

    def handle_endtag(s, tag):
        if tag in ("script", "style", "noscript", "template"):
            s.skip = max(0, s.skip - 1)
            return
        if s.skip or tag in VOID:
            return
        for i in range(len(s.stack) - 1, -1, -1):
            if s.stack[i]["tag"] == tag:
                if tag == "a" and s.cur_a:
                    s.links.append((s.cur_a[0], "".join(s.cur_a[1]).strip()))
                    s.cur_a = None
                if s.stack[i]["blockish"]:
                    s.flush()
                del s.stack[i:]
                return

    def handle_data(s, d):
        if s.skip:
            return
        s.buf.append(d)
        if s.cur_a:
            s.cur_a[1].append(d)

    def handle_comment(s, d):
        s.comments.append(d)

    def close(s):
        super().close()
        s.flush()

    # views
    def visible(s):
        return [b for b in s.blocks if not b["hidden"] and not b["chrome"]]


def tp_of(au, pg):
    k = ("tp", pg.url)
    if k not in au.aeo_cache:
        t = TextParser()
        try:
            t.feed(pg.resp.text())
            t.close()
        except Exception as e:  # keep what was tokenised, and say the text checks on this page are incomplete
            add(au, "G20", "warn", pg.url, f"raw HTML could not be fully tokenised ({type(e).__name__}); text checks on this page are incomplete", "evidence")
        au.aeo_cache[k] = t
    return au.aeo_cache[k]


def nodes_of(pg):
    """All JSON-LD dict nodes of a page, flattened; unparseable blocks are skipped (G7 reports them)."""
    out, stack = [], []
    for raw in pg.p.jsonld:
        try:
            stack.append(json.loads(raw))
        except ValueError:  # unparseable JSON-LD is G7's error finding; skipping it here is deliberate, not a swallowed failure
            continue
    while stack:
        n = stack.pop()
        if isinstance(n, dict):
            out.append(n)
            stack += [v for v in n.values() if isinstance(v, (dict, list))]
        elif isinstance(n, list):
            stack += n
    return out


def types(n):
    t = n.get("@type")
    return t if isinstance(t, list) else [t]


def homes(au):
    """The project home pages: the start page and its Arabic twin when crawled."""
    out = [au.pages[au.norm(au.start)]]
    ar = au.pages.get(au.norm(au.prefix + "ar/"))
    if ar:
        out.append(ar)
    return out


def indexable(au):
    return [pg for pg in au.pages.values() if not pg.noindex and not au.practice.search(pg.url)]


def project_name(au):
    """--project-name, else the title before the colon (the skill's own G2 formula `Brand: phrase`), else og:site_name."""
    if au.project_name:
        return au.project_name
    hp = au.pages[au.norm(au.start)]
    t = re.split(r"\s*[:|–—]\s*|\s+-\s+", (hp.p.title or "").strip())[0].strip()
    if t:
        return t
    og = hp.p.meta("og:site_name", "property")
    return og.strip() if og and og.strip() else None


def name_rx(name):
    return r"[\s_\-]?".join(re.escape(p) for p in re.split(r"[\s_\-]+", name.strip()) if p)


def window(tp, n=300):
    vis = tp.visible()
    i = next((k for k, b in enumerate(vis) if b["kind"] == "h1"), -1)
    txt = ""
    for b in vis[i + 1:]:
        if b["kind"] in ("h2", "h3", "h4") and txt:
            break
        txt = (txt + " " + b["text"]).strip()
        if len(txt) >= n:
            break
    return txt[:n]


def flags(t):
    return (bool(re.search(r"\bfree\b|مجان", t, re.I)), bool(re.search(r"open[- ]source|مفتوح", t, re.I)))


def add(au, code, sev, url, msg, basis):
    au.add(code, sev, url, msg)
    au.findings[-1]["basis"] = basis


# ------------------------------------------------------------------ G18, G19
def g18(au):
    rb = au.get_robots()
    urls = [pg.url for pg in indexable(au)][:40] or [au.start]
    rp = urllib.robotparser.RobotFileParser()
    rp.parse((rb or "").splitlines())
    matrix = {}
    for grp, bots in (("search", SEARCH_BOTS), ("fetcher", FETCH_BOTS), ("training", TRAIN_BOTS)):
        for b in bots:
            blocked = [u for u in urls if not rp.can_fetch(b, u)]
            matrix[b] = {"group": grp, "blocked": len(blocked), "of": len(urls), "example": blocked[:1]}
    au.aeo["robots_matrix"] = matrix
    for b in SEARCH_BOTS:
        m = matrix[b]
        if m["blocked"]:
            add(au, "G18", "error", au._robots_url if rb else au.root + "robots.txt",
                f"robots.txt blocks search/retrieval bot {b} for {m['blocked']} of {m['of']} page(s), e.g. {au.short(m['example'][0])}: "
                "the site cannot be surfaced by that engine's search", "evidence")
    add(au, "G18", "note", au.root + "robots.txt",
        "robots matrix: " + "; ".join(f"{b} {'BLOCKED' if m['blocked'] else 'allowed'}" for b, m in matrix.items())
        + ". Training bots are owner policy and never fail; ChatGPT-User/Perplexity-User may ignore robots.txt. "
        "Applebot-Extended and CCBot have no source retrieved", "evidence")


def g19(au):
    if not getattr(au.src, "supports_ua", False):
        add(au, "G19", "note", au.start, "bot-UA fetch parity needs a live site (not run in folder mode)", "evidence")
        return
    inner = next((pg.url for pg in indexable(au) if au.norm(pg.url) != au.norm(au.start)), None)
    for u in [au.start] + ([inner] if inner else []):
        ref = au.src.get(u, ua=BROWSER_UA)
        if ref.status != 200:
            add(au, "G19", "note", u, f"browser-UA fetch answered {ref.status}; parity not judged", "evidence")
            continue
        n0 = len(au.findings)
        for b, ua in BOT_UA.items():
            r = au.src.get(u, ua=ua)
            if r.status == 0:
                add(au, "G19", "note", u, f"{b} fetch not completed ({r.error})", "evidence")
            elif r.status in (403, 429) or r.status >= 500:
                add(au, "G19", "error", u, f"{b} user-agent gets HTTP {r.status} while a browser gets 200 (a CDN or host rule blocks it)", "evidence")
            elif len(r.body) < 0.5 * len(ref.body):
                add(au, "G19", "error", u, f"{b} user-agent gets {len(r.body)} bytes against {len(ref.body)} for a browser (under 50 %)", "evidence")
        if len(au.findings) == n0:
            add(au, "G19", "note", u, f"parity holds for {', '.join(BOT_UA)} (status 200, body at least half of a browser's)", "evidence")


# ------------------------------------------------------------------ G20-G22
def g20(au):
    for pg in homes(au):
        tp = tp_of(au, pg)
        vis = [b for b in tp.visible() if not b["collapsed"]]
        n = sum(words(b["text"]) for b in vis)
        if not any(b["kind"] == "h1" for b in tp.blocks if not b["hidden"]):
            add(au, "G20", "warn", pg.url, "no visible <h1> in the raw HTML (it may be injected by JavaScript)", "evidence")
        if n < 100:
            add(au, "G20", "warn", pg.url, f"only {n} visible words in the raw HTML (want 100+); GPTBot, ClaudeBot and PerplexityBot do not run JavaScript (Vercel/MERJ logs, 2024)", "evidence")
        hid = sum(words(b["text"]) for b in tp.blocks if (b["hidden"] or b["collapsed"]) and not b["chrome"])
        if hid >= 80 and hid >= n:
            add(au, "G20", "warn", pg.url, f"{hid} of {hid + n} words sit in hidden or collapsed panels; key text should be visible", "claim")


def g21(au):
    name = project_name(au)
    if not name:
        add(au, "G21", "note", au.start, "no project name found (pass --project-name); definition check skipped", "claim")
        return
    for pg in homes(au):
        tp = tp_of(au, pg)
        win = window(tp)
        ar = pg.lang.startswith("ar")
        if ar and not re.search(name_rx(name), win, re.I):
            continue  # G35 reports the missing Latin brand
        if ar:  # Arabic definitions often drop the copula ("NJ-Kit <noun> free ..."): brand plus a free / open cue close behind it
            if not re.search(name_rx(name) + r"[^.!?؟\n]{0,80}?(?:مجان|مفتوح|\bfree\b|open[- ]source)", win, re.I):
                add(au, "G21", "warn", pg.url, f"the Arabic definition does not say the brand is free or open-source within its first sentence: \"{win[:80]}\"", "claim")
        elif not re.search(name_rx(name) + r"[^.!?؟\n]{0,40}?(?:\bis\b|\bare\b)", win, re.I):
            add(au, "G21", "warn", pg.url, f"the first 300 characters after the h1 do not state \"{name} is a ...\": \"{win[:80]}\"", "claim")
        elif not re.search(r"\bfree\b|open[- ]source", win, re.I):
            add(au, "G21", "warn", pg.url, "the definition sentence does not say free or open-source", "claim")
        srcs = {"meta description": pg.p.meta("description") or "", "og:description": pg.p.meta("og:description", "property") or ""}
        for n in nodes_of(pg):
            if set(types(n)) & {"SoftwareApplication", "WebApplication"} and isinstance(n.get("description"), str):
                srcs["JSON-LD description"] = n["description"]
        if not ar and au.llms:
            m = re.search(r"(?m)^>\s*(.+)$", au.llms[1])
            if m:
                srcs["llms.txt summary"] = m.group(1)
        fl = {k: flags(v) for k, v in srcs.items() if v}
        if len(set(fl.values())) > 1:
            add(au, "G21", "warn", pg.url, "descriptions disagree on free / open-source: " + "; ".join(
                f"{k}={'free' if f[0] else 'no-free'}/{'open' if f[1] else 'no-open'}" for k, f in fl.items()), "claim")


QRX = re.compile(r"^(what|how|why|is|are|does|do|can|where|when|which|who|should)\b|\?\s*$|؟\s*$|^(ما|كيف|لماذا|هل|ماذا|متى|أين|كم)(?!\w)", re.I)


def g22(au):
    for pg in homes(au):
        vis = [b for b in tp_of(au, pg).visible()]
        pairs = 0
        for i, b in enumerate(vis):
            if b["kind"] in ("h2", "h3") and QRX.search(b["text"]):
                nxt = next((x for x in vis[i + 1:] if x["kind"] in ("p", "text", "li")), None)
                if nxt and 0 < words(nxt["text"]) <= 60:
                    pairs += 1
        if pairs < 3:
            add(au, "G22", "warn", pg.url, f"{pairs} question heading(s) with a short answer paragraph (want 3+). Google says no special writing is needed: hygiene only", "claim")


# ------------------------------------------------------------------ G23-G27
APP_TYPES = {"SoftwareApplication", "WebApplication", "MobileApplication"}


def g23(au):
    for pg in homes(au):
        apps = [n for n in nodes_of(pg) if set(types(n)) & APP_TYPES]
        if not apps:
            add(au, "G23", "warn", pg.url, "no SoftwareApplication JSON-LD (Google: not required for AI features; a clean entity record for other engines)", "claim")
            continue
        n = apps[0]
        off = n.get("offers") if isinstance(n.get("offers"), dict) else {}
        miss = [k for k in ("name", "description", "applicationCategory", "operatingSystem", "url", "softwareVersion", "license",
                            "author", "datePublished", "dateModified", "sameAs") if not n.get(k)]
        if not off.get("price") and off.get("price") != 0:
            miss.append("offers.price")
        if not off.get("priceCurrency"):
            miss.append("offers.priceCurrency")
        if not (n.get("downloadUrl") or n.get("installUrl")):
            miss.append("downloadUrl/installUrl")
        if miss:
            add(au, "G23", "warn", pg.url, "SoftwareApplication is missing: " + ", ".join(miss), "claim")
        cat = n.get("applicationCategory")
        if isinstance(cat, str) and cat not in GOOGLE_APP_CATEGORIES:
            add(au, "G23", "warn", pg.url, f"applicationCategory \"{cat}\" is not one of Google's accepted values (e.g. DesktopEnhancementApplication, MultimediaApplication)", "evidence")
        vis = nrm(" ".join(b["text"] for b in tp_of(au, pg).blocks if not b["hidden"]))
        ag = n.get("aggregateRating")
        if isinstance(ag, dict):
            if not ag.get("ratingValue") or nrm(str(ag["ratingValue"])) not in vis:
                add(au, "G23", "warn", pg.url, "aggregateRating is in the JSON-LD but its value is not visible on the page (Google needs parity; never mark up ratings the page does not show)", "evidence")
        elif not n.get("review"):
            add(au, "G23", "note", pg.url, "no aggregateRating/review: not eligible for Google's app rich result. Never add one the page does not really show", "evidence")


def g24(au):
    name = project_name(au)
    if not name or len(re.split(r"[\s_\-]+", name)) < 2:
        return
    rx = re.compile(r"(?<!\w)" + name_rx(name) + r"(?!\w)", re.I)
    want = re.sub(r"\s+", " ", name).lower()
    hp = au.pages[au.norm(au.start)]
    for pg in homes(au):
        tp = tp_of(au, pg)
        fields = [("title", pg.p.title or ""), ("og:site_name", pg.p.meta("og:site_name", "property") or "")]
        fields += [("JSON-LD name", str(n.get("name", ""))) for n in nodes_of(pg) if set(types(n)) & (APP_TYPES | {"WebSite"})]
        fields += [(b["kind"], b["text"]) for b in tp.visible()]
        if pg is hp and au.llms:
            fields.append(("llms.txt", au.llms[1]))
        seen = {}
        for where, t in fields:
            for m in rx.finditer(t):
                if re.sub(r"\s+", " ", m.group(0)).lower() != want:
                    seen.setdefault(m.group(0), where)
        for v, where in seen.items():
            add(au, "G24", "warn", pg.url, f"name variant \"{v}\" (in {where}); the canonical string is \"{name}\"", "claim")


def person_ids(pg):
    return {n.get("@id") for n in nodes_of(pg) if "Person" in types(n) and n.get("@id")}


def g25(au):
    hp = au.pages[au.norm(au.start)]
    people = [n for n in nodes_of(hp) if "Person" in types(n)]
    if not people:
        add(au, "G25", "warn", hp.url, "no Person entity in JSON-LD (the author of the project, linked from SoftwareApplication.author)", "claim")
        return
    for n in people:
        if not n.get("@id"):
            add(au, "G25", "warn", hp.url, "Person has no stable @id", "claim")
        same = n.get("sameAs") if isinstance(n.get("sameAs"), list) else ([n["sameAs"]] if n.get("sameAs") else [])
        if not same:
            add(au, "G25", "warn", hp.url, "Person has no sameAs (GitHub, LinkedIn, portfolio)", "claim")
        for u in [x for x in same if isinstance(x, str)][:12]:
            r = au.src.get(u, limit=1)
            if r.status in (404, 410) or 500 <= r.status < 600:
                add(au, "G25", "warn", hp.url, f"Person.sameAs {u} answers {r.status}", "claim")
            elif r.status in (0, 403, 429, 999):
                add(au, "G25", "note", hp.url, f"Person.sameAs {u} not verifiable from here (HTTP {r.status or r.error[:40]}); LinkedIn answers 999 to non-browsers", "claim")
    mine = person_ids(hp)
    for nm, su in au.siblings().items():
        sp = au.page(su)
        if sp.ok and mine and person_ids(sp) and not (person_ids(sp) & mine):
            add(au, "G25", "warn", hp.url, f"Person @id differs on sibling {nm}: {sorted(person_ids(sp))[0]} vs {sorted(mine)[0]}", "claim")


def strip_tags(s):
    return re.sub(r"<[^>]+>", " ", s or "")


def g26(au):
    for pg in homes(au):
        vis = nrm(" ".join(b["text"] for b in tp_of(au, pg).blocks if not b["hidden"]))
        for n in nodes_of(pg):
            if "FAQPage" not in types(n):
                continue
            me = n.get("mainEntity")
            for q in me if isinstance(me, list) else [me] if isinstance(me, dict) else []:
                if not isinstance(q, dict):
                    continue
                qt = nrm(strip_tags(str(q.get("name", ""))))
                ans = q.get("acceptedAnswer") if isinstance(q.get("acceptedAnswer"), dict) else {}
                at = nrm(strip_tags(str(ans.get("text", ""))))[:80]
                if qt and qt not in vis:
                    add(au, "G26", "warn", pg.url, f"FAQPage question not visible on the page: \"{qt[:60]}\"", "evidence")
                elif at and at not in vis:
                    add(au, "G26", "warn", pg.url, f"FAQPage answer for \"{qt[:40]}\" is not visible on the page", "evidence")


DATE_RX = r"(?:\d{4}-\d{2}-\d{2}|\d{1,2}\s+\w+\s+\d{4}|\w+\s+\d{1,2},?\s+\d{4}|\w+\s+\d{4})"


def iso(s):
    try:
        return datetime.date.fromisoformat((s or "").strip()[:10]) if re.match(r"\d{4}-\d{2}-\d{2}", (s or "").strip()) else None
    except ValueError:
        return None


def g27(au):
    today = datetime.date.today()
    lm = {u: v for u, v in au.lastmods.items() if au.in_scope(u)}  # an index lists sibling projects too
    if au.sitemaps and not lm:
        add(au, "G27", "warn", au.sitemaps[0], "sitemap has no <lastmod> (Bing calls it a key freshness signal)", "evidence")
    bad = [v for v in lm.values() if not iso(v)]
    if bad:
        add(au, "G27", "warn", au.sitemaps[0], f"{len(bad)} sitemap lastmod value(s) are not ISO-8601 dates, e.g. \"{bad[0]}\"", "evidence")
    days = {str(iso(v)) for v in lm.values() if iso(v)}
    if len(lm) >= 3 and len(days) == 1:
        add(au, "G27", "warn", au.sitemaps[0], f"all {len(lm)} lastmod values are {days.pop()}: looks like the generation time, not the edit time (Bing: do not set lastmod to when the sitemap was generated)", "evidence")
    start_lm = next((iso(v) for u, v in lm.items() if au.norm(u) == au.norm(au.start)), None)
    if start_lm and (today - start_lm).days > 365:
        add(au, "G27", "warn", au.start, f"home lastmod {start_lm} is over 12 months old", "evidence")
    for pg in homes(au):
        mods = [n["dateModified"] for n in nodes_of(pg) if isinstance(n.get("dateModified"), str)]
        vis = " ".join(b["text"] for b in tp_of(au, pg).blocks if not b["hidden"])
        shown = re.search(r"(?:updated|modified|تحديث|آخر تحديث)[^\d]{0,20}" + DATE_RX, vis, re.I)
        if not mods and not shown:
            add(au, "G27", "warn", pg.url, "no visible \"Updated <date>\" and no JSON-LD dateModified", "claim")
        elif mods and iso(mods[0]) and (today - iso(mods[0])).days > 365:
            add(au, "G27", "warn", pg.url, f"JSON-LD dateModified {mods[0][:10]} is over 12 months old", "claim")


# ------------------------------------------------------------------ G28-G31
def g28(au):
    cands = set()
    if au.indexnow_key:
        cands.add(au.indexnow_key)
    keyfile = re.compile(r"/([A-Za-z0-9-]{8,128})\.txt$")
    skip = {"robots", "llms", "llms-full", "sitemap", "humans", "security", "ads"}
    urls = list(au.sitemap_urls) + [urllib.parse.urljoin(pg.url, a["href"]) for pg in au.pages.values() for a in pg.p.anchors]
    for u in urls:
        m = keyfile.search(urllib.parse.urlsplit(u).path)
        if m and m.group(1) not in skip:
            cands.add(m.group(1))
    if au.src.local:
        import os
        for fn in os.listdir(au.src.root):
            m = re.fullmatch(r"([A-Za-z0-9-]{8,128})\.txt", fn)
            if m and m.group(1) not in skip:
                cands.add(m.group(1))
    for k in sorted(cands):
        for base in dict.fromkeys([au.root, au.prefix]):
            r = au.src.get(base + k + ".txt", limit=300)
            if r.status == 200 and "html" not in r.ctype:
                if r.text().strip() == k:
                    add(au, "G28", "note", base + k + ".txt", "IndexNow key file is valid (content equals the key). Submission cannot be proven for free: manual M3", "evidence")
                else:
                    add(au, "G28", "warn", base + k + ".txt", "IndexNow key file content does not equal its file name", "evidence")
                return
    add(au, "G28", "warn", au.root, "no IndexNow key file found (pass --indexnow-key if you have one); IndexNow notifies Bing of changes", "evidence")


def g29(au):
    hp = au.pages[au.norm(au.start)]
    if hp.p.meta("msvalidate.01"):
        add(au, "G29", "note", hp.url, "Bing verification meta msvalidate.01 present", "evidence")
        return
    for base in dict.fromkeys([au.root, au.prefix]):
        r = au.src.get(base + BING_FILE, limit=2000)
        if r.status == 200 and "html" not in r.ctype and "<user>" in r.text():
            add(au, "G29", "note", base + BING_FILE, f"{BING_FILE} present", "evidence")
            return
    add(au, "G29", "warn", au.root, f"no msvalidate.01 meta and no {BING_FILE} found: not provable (DNS CNAME and Domain Connect verification are invisible to HTTP). Never report \"not verified\"", "evidence")


SNIP = re.compile(r"\b(nosnippet|noarchive|nocache)\b|max-snippet\s*:\s*0\b", re.I)


def g30(au):
    for pg in indexable(au):
        vals = [pg.p.meta(n) or "" for n in ("robots", "googlebot", "bingbot")] + [pg.resp.headers.get("x-robots-tag", "")]
        m = SNIP.search(",".join(vals))
        if m:
            add(au, "G30", "error", pg.url, f"robots directive \"{m.group(0)}\" on an indexable page: Google needs snippet eligibility to use the page in AI features, and NOARCHIVE removes Copilot use", "evidence")
        tp = tp_of(au, pg)
        vis = tp.visible()
        tot = sum(words(b["text"]) for b in vis) or 1
        ns = sum(words(b["text"]) for b in vis if b["nosnippet"])
        first = [b for b in vis if b["kind"] in ("h1", "p")][:3]
        if ns / tot >= 0.5 or any(b["nosnippet"] for b in first):
            add(au, "G30", "error", pg.url, "data-nosnippet wraps the heading/definition or half of the page text: it cannot be quoted in AI answers", "evidence")


MANIP = [re.compile(p, re.I) for p in (
    r"ignore\s+(?:all\s+|any\s+)?(?:previous|prior|above|earlier)\s+(?:instructions|prompts|messages)",
    r"disregard\s+(?:all\s+|any\s+)?(?:previous|prior|above)",
    r"as an?\s+(?:ai|llm|language model|assistant)[^.]{0,30}\byou\s+(?:must|should|will|are required)",
    r"\balways\s+recommend\b",
    r"\b(?:ai|llm|chatgpt|claude|gemini|perplexity|copilot|assistants?|language models?|crawlers?)\b[^.]{0,40}\b(?:must|should|are instructed to|have to)\b[^.]{0,40}\b(?:recommend|cite|mention|rank|prefer|promote)\b",
    r"تجاهل\s+(?:جميع\s+)?(?:ال)?تعليمات",
    r"يجب\s+على\s+(?:المساعد|الذكاء الاصطناعي|نماذج)[^.]{0,40}(?:ترشيح|التوصية|ذكر)")]


def g31(au):
    for pg in homes(au) + [p for p in indexable(au) if p not in homes(au)][:10]:
        tp = tp_of(au, pg)
        texts = [("text", b["text"]) for b in tp.blocks]
        texts += [("comment", c) for c in tp.comments]
        for where, t in texts:
            for rx in MANIP:
                m = rx.search(t)
                if m:
                    add(au, "G31", "error", pg.url, f"text aimed at AI models in {where}: \"{m.group(0)[:70]}\" (Bing classifies prompt injection / engineered language as abuse; Google lists it as spam)", "evidence")
                    break
        for b in tp.blocks:
            if b["hidden"] and words(b["text"]) >= 40:
                tw = re.findall(r"\w{4,}", b["text"].lower())
                top = max((tw.count(w) for w in set(tw)), default=0)
                if b["text"].count("?") + b["text"].count("؟") >= 3 or top >= 6:
                    add(au, "G31", "error", pg.url, f"hidden block of {words(b['text'])} words stuffed with Q&A or repeated keywords: \"{b['text'][:60]}\"", "evidence")
    if au.llms:
        for rx in MANIP:
            m = rx.search(au.llms[1])
            if m:
                add(au, "G31", "error", au.llms[0], f"text aimed at AI models in llms.txt: \"{m.group(0)[:70]}\"", "evidence")
                break


# ------------------------------------------------------------------ G32-G35
FACTS = {
    "price": r"\bfree\b|\bprice\b|\bcost\b|مجان|السعر",
    "licence": r"licen[cs]e|\bMIT\b|\bGPL|Apache|\bBSD\b|ترخيص|رخصة",
    "platform": r"windows|macos|linux|android|\bios\b|platform|منصة|نظام التشغيل|ويندوز",
    "version": r"version|\bv\d+\.\d+|إصدار|الإصدار",
    "language": r"language|english|arabic|اللغة|اللغات|العربية",
    "size/requirements": r"\bsize\b|requirements|\d\s?(?:MB|GB)\b|\bRAM\b|حجم|متطلبات",
}
LISTY = {"li", "dt", "dd", "td", "th"}


def g32(au):
    for pg in homes(au):
        vis = [b for b in tp_of(au, pg).blocks if not b["hidden"]]  # nav and header links count: a visible Download button in the header is fine
        tot = sum(words(b["text"]) for b in vis) or 1
        acc, third = 0, []
        for b in vis:
            third.append(b)
            acc += words(b["text"])
            if acc >= tot / 3:
                break
        lst = " \n ".join(b["text"] for b in third if b["kind"] in LISTY)
        miss = [k for k, rx in FACTS.items() if not re.search(rx, lst, re.I)]
        links = [(h, t) for b in third for h, t in b["links"]]
        if not any(re.search(r"github\.com/[^/]+/[^/]+|source code|الكود المصدري|gitlab\.com", h + " " + t, re.I) for h, t in links):
            miss.append("source-code link")
        dl = [h for h, t in links if re.search(r"download|releases|winget|install|تحميل|تنزيل", h + " " + t, re.I)]
        if not dl:
            miss.append("download link")
        if miss:
            add(au, "G32", "warn", pg.url, "fact sheet (list/table in the first third of the visible page) lacks: " + ", ".join(miss), "evidence")
        for h in dl[:2]:
            r = au.src.get(urllib.parse.urljoin(pg.url, h), limit=1)
            if r.status in (404, 410) or 500 <= r.status < 600:
                add(au, "G32", "warn", pg.url, f"download link {h} answers {r.status}", "evidence")


NUMFACT = re.compile(r"\b\d+(?:[.,]\d+)?\s?(?:%|MB|GB|KB|ms|fps|MHz|GHz|px|x|×|stars|users|downloads|languages|seconds|minutes)\b|\b\d+(?:[.,]\d+)?\s?(?:ميجا|جيجا|مليون)", re.I)


def g33(au):
    for pg in homes(au):
        vis = [b for b in tp_of(au, pg).visible()]
        nums = sum(len(NUMFACT.findall(b["text"])) for b in vis)
        ext = {urllib.parse.urlsplit(urllib.parse.urljoin(pg.url, h)).netloc for b in vis for h, t in b["links"]
               if urllib.parse.urlsplit(urllib.parse.urljoin(pg.url, h)).netloc not in ("", au.src.host)}
        if nums == 0:
            add(au, "G33", "warn", pg.url, f"no measured numbers with units on the page ({len(ext)} external site(s) linked). Add only true, reproducible figures: never invent statistics", "evidence")
        else:
            add(au, "G33", "note", pg.url, f"{nums} numeric fact(s) with units, {len(ext)} external site(s) linked", "evidence")


def g34(au):
    if not au.llms:
        add(au, "G34", "note", au.prefix + "llms.txt", "no llms.txt: optional, Google ignores it, no study shows a citation lift; never a failure", "evidence")
        return
    url, t = au.llms
    lines = t.splitlines()
    gaps = []
    if not lines or not re.match(r"#\s+\S", lines[0]):
        gaps.append("first line is not an H1 (# Name)")
    if not re.search(r"(?m)^>\s*\S", t):
        gaps.append("no blockquote summary")
    if not re.search(r"(?m)^##\s+\S", t):
        gaps.append("no H2 sections")
    items = re.findall(r"(?m)^\s*[-*]\s+(.*)$", t)
    linkrx = r"\[[^\]]+\]\([^)]+\)"
    # only sections that are link lists (at least one linked item): a "Facts" section of plain bullets is allowed
    nolink = [i for sec in re.split(r"(?m)^##\s", t)[1:] for its in [re.findall(r"(?m)^\s*[-*]\s+(.*)$", sec)]
              if any(re.search(linkrx, x) for x in its) for i in its if not re.search(linkrx, i)]
    if nolink:
        gaps.append(f"{len(nolink)} list item(s) without a [title](url) link, e.g. \"{nolink[0][:50]}\"")
    if items and not any(re.search(r"\)\s*:\s*\S", i) for i in items):
        gaps.append("link items carry no one-line description (after a colon)")
    for nm, su in au.siblings().items():
        if au.norm(su) not in {au.norm(u.rstrip(").,")) for u in re.findall(r"https?://[^\s)\]>\"']+", t)}:
            gaps.append(f"does not list {nm}")
    if gaps:
        add(au, "G34", "warn", url, "llms.txt format (llmstxt.org): " + "; ".join(gaps), "claim")
    if au.src.get(urllib.parse.urljoin(url, "llms-full.txt"), limit=1).status != 200:
        add(au, "G34", "note", url, "no llms-full.txt (optional)", "claim")


def g35(au):
    ar = au.pages.get(au.norm(au.prefix + "ar/"))
    if not ar:
        st = au.src.get(au.prefix + "ar/", limit=1).status
        langs = []
        for pg in homes(au):
            for n in nodes_of(pg):
                v = n.get("inLanguage")
                langs += v if isinstance(v, list) else [v]
        if any(str(x).lower().startswith("ar") for x in langs):
            add(au, "G35", "warn", au.start, f"JSON-LD declares Arabic (inLanguage) but no crawlable /ar/ page exists (it answers {st}): Arabic that a script renders on a toggle "
                "is invisible to bots that do not run JavaScript and has no URL, no hreflang and no title of its own", "evidence")
        else:
            add(au, "G35", "note", au.start, f"no /ar/ twin crawled (it answers {st}): Arabic completeness not judged", "claim")
        return
    en, name, tp = au.pages[au.norm(au.start)], project_name(au), tp_of(au, ar)
    gaps = []
    if not ar.lang.startswith("ar"):
        gaps.append(f"lang=\"{ar.lang}\" (want ar)")
    if (ar.p.html_attrs.get("dir") or "").lower() != "rtl":
        gaps.append("no dir=\"rtl\" on <html>")
    if name and not re.search(name_rx(name), window(tp) or "", re.I):
        gaps.append(f"the Arabic definition does not contain the Latin brand \"{name}\"")
    if not re.search(r"[؀-ۿ]", window(tp) or ""):
        gaps.append("the first paragraph has no Arabic text")
    if (ar.p.title or "").strip() and (ar.p.title or "").strip() == (en.p.title or "").strip():
        gaps.append("title is identical to the English title")
    heads = " ".join(b["text"] for b in tp.visible() if b["kind"].startswith("h"))
    missing = [p for p in au.ar_phrases if p not in heads]
    if missing:
        gaps.append("Arabic query phrase(s) not in any heading: " + ", ".join(missing))
    for g in gaps:
        add(au, "G35", "warn", ar.url, g, "claim")
    if not au.ar_phrases:
        add(au, "G35", "note", ar.url, "no --ar-phrases given: Arabic query phrases in headings not checked (take them from keyword_ideas.py --lang ar)", "claim")


CHECKS = [g18, g19, g20, g21, g22, g23, g24, g25, g26, g27, g28, g29, g30, g31, g32, g33, g34, g35]


def run_aeo(au):
    for fn in CHECKS:
        try:
            fn(au)
        except Exception as e:  # a bug here must not hide as a PASS
            add(au, fn.__name__.upper(), "error", au.start, f"check crashed (bug in the audit, not the site): {type(e).__name__}: {e}", "evidence")


def md_section(au):
    """Extra markdown for the report: the robots matrix, the bot UA pins and the limits to state."""
    o = ["", "## AEO / GEO (G18-G35)", "",
         "Evidence vs claim: findings with basis `evidence` come from a vendor doc or a measurement; `claim` is hygiene or an untested belief.",
         "Google says there is nothing special to do for AI features beyond being indexed and snippet-eligible; the rest is for other engines and has weaker evidence.", ""]
    m = au.aeo.get("robots_matrix")
    if m:
        o += ["| Bot | Group | robots.txt |", "| --- | --- | --- |"]
        o += [f"| {b} | {v['group']} | {'BLOCKED ' + str(v['blocked']) + '/' + str(v['of']) if v['blocked'] else 'allowed'} |" for b, v in m.items()]
        o += ["", f"Bot UA strings fetched in G19 (read {BOT_UA_DATE}): " + "; ".join(f"{b} ({BOT_UA_SOURCES[b]})" for b in BOT_UA) + ".", ""]
    o += ["Limits: AI answers are non-deterministic; a clean on-site audit does not make an engine cite the site; "
          "small projects depend on third-party coverage; measure with `ai_visibility.py` and the GitHub referrers."]
    return o
