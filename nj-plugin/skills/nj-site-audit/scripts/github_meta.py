#!/usr/bin/env python3
"""nj-site-audit Group G, off-site AEO/GEO checks G36-G43 for one GitHub project. Standard library only, no keys.

  python github_meta.py NJ-Burrito/NJ-Wallpaper --site https://nj-burrito.github.io/NJ-Wallpaper/ \
      --queries "live wallpaper windows;desktop pet windows" --want-topics live-wallpaper,windows,rust,open-source \
      --author "Jane Doe" --json out.json --md out.md

GitHub REST is called unauthenticated (60 req/h core, 10 req/min search; the script sleeps between search calls and
stops when X-RateLimit-Remaining is low). `gh api` is used only for G43 (repository traffic needs push access) and,
with --gh, for every GitHub call. Hacker News Algolia, Stack Exchange, Wikidata, Wikipedia, crates.io (User-Agent
required), npm, PyPI and the winget-pkgs contents API need no key. Reddit blocks unauthenticated clients: manual (M9).
Severity: WARN (counts) or INFO (never counts). Exit 0 PASS, 1 FAIL (n findings), same as seo_audit.py.
"""
import argparse, base64, datetime, gzip, json, os, re, shutil, subprocess, sys, time
import urllib.error, urllib.parse, urllib.request

UA = "nj-site-audit-github-meta/1.0 (+free local audit)"
AI_REFERRERS = ("chatgpt.com", "perplexity.ai", "claude.ai", "gemini.google.com", "copilot.microsoft.com", "bing.com", "google.com", "duckduckgo.com")
GROUPS = {"G36": "GitHub repo metadata", "G37": "README answer-first", "G38": "GitHub search findability", "G39": "Wikidata / Wikipedia",
          "G40": "Package / registry presence", "G41": "Community mentions", "G42": "Awesome-list inclusion", "G43": "AI referrals to GitHub"}
USE_GH = False
SLEEP = time.sleep
_last = {}


def throttle(key, seconds):
    d = seconds - (time.time() - _last.get(key, 0))
    if d > 0:
        SLEEP(d)
    _last[key] = time.time()


def http(url, headers=None):
    """GET -> (status, parsed JSON or text, response headers). status 0 = network failure."""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json", **(headers or {})})
    try:
        r = urllib.request.urlopen(req, timeout=25)
        st, hd, body = r.status, {k.lower(): v for k, v in r.headers.items()}, r.read()
    except urllib.error.HTTPError as e:
        st, hd, body = e.code, {k.lower(): v for k, v in e.headers.items()}, e.read()
    except Exception as e:
        return 0, str(e), {}
    if body[:2] == b"\x1f\x8b":  # Stack Exchange always gzips
        body = gzip.decompress(body)
    txt = body.decode("utf-8", "replace")
    try:
        return st, json.loads(txt), hd
    except ValueError:
        return st, txt, hd


def gh_cli(path):
    exe = shutil.which("gh")
    if not exe:
        return 0, "gh CLI not found", {}
    p = subprocess.run([exe, "api", path], capture_output=True, text=True, timeout=60)
    try:
        return (200 if p.returncode == 0 else 403), json.loads(p.stdout or p.stderr or "null"), {}
    except ValueError:
        return (200 if p.returncode == 0 else 403), p.stdout or p.stderr, {}


HTTP, GHCLI = http, gh_cli


class Meta:
    def __init__(self, repo, site=None, brand=None, author=None, definition=None, want_topics=None, queries=None,
                 awesome=None, crate=None, npm=None, pypi=None, winget=None, snapshot_dir=None, today=None):
        self.repo, self.site, self.author, self.definition = repo, site, author, definition
        self.owner, self.name = repo.split("/", 1)
        self.brand = brand or self.name
        self.want_topics = want_topics or [re.sub(r"[^a-z0-9]+", "-", self.brand.lower()).strip("-"), "open-source"]
        self.queries, self.awesome = queries or [], awesome or []
        self.crate, self.npm, self.pypi, self.winget = crate, npm, pypi, winget
        self.snapshot_dir, self.today = snapshot_dir, today or datetime.date.today()
        self.findings, self.data, self.stop = [], {}, False

    def add(self, code, sev, msg, basis="claim"):
        self.findings.append({"code": code, "sev": sev, "msg": msg, "basis": basis})

    def gh(self, path, search=False):
        """GitHub REST call with rate-limit respect. Returns (status, data)."""
        if self.stop:
            return 0, "rate limit reached earlier in this run"
        if search:
            throttle("gh-search", 6.5)
        st, d, hd = (GHCLI if USE_GH else HTTP)(path if USE_GH else "https://api.github.com/" + path.lstrip("/"))
        rem = hd.get("x-ratelimit-remaining")
        if st in (403, 429) and rem == "0" or (rem is not None and rem.isdigit() and int(rem) < 3):
            self.stop = True
            self.add("G36", "note", "GitHub rate limit nearly used up: remaining GitHub checks skipped (use --gh for the authenticated limit)")
        return st, d

    def run(self):
        for fn in (self.g36, self.g37, self.g38, self.g39, self.g40, self.g41, self.g42, self.g43):
            try:
                fn()
            except Exception as e:  # a bug here must not look like a PASS
                self.add(fn.__name__.upper(), "warn", f"check crashed (bug in the audit): {type(e).__name__}: {e}", "evidence")
        return self

    # ---- G36
    def g36(self):
        st, r = self.gh(f"repos/{self.repo}")
        if st != 200 or not isinstance(r, dict):
            self.add("G36", "warn", f"repo {self.repo} not readable (HTTP {st})", "evidence")
            self.stop = True
            return
        self.data["repo"] = {k: r.get(k) for k in ("full_name", "description", "homepage", "topics", "license", "archived", "pushed_at", "stargazers_count", "forks_count")}
        d = (r.get("description") or "").strip()
        if not d:
            self.add("G36", "warn", "repo description is empty")
        elif self.definition and not re.sub(r"\W+", " ", d.lower()).startswith(re.sub(r"\W+", " ", self.definition.lower())[:40]):
            self.add("G36", "warn", f"repo description does not open with the project's one-sentence definition: \"{d[:80]}\"")
        elif not self.definition and not re.search(r"\bfree\b|open[- ]source", d, re.I):
            self.add("G36", "warn", f"repo description does not say free or open-source: \"{d[:80]}\"")
        hp = (r.get("homepage") or "").strip()
        if not hp:
            self.add("G36", "warn", "repo homepage URL is empty")
        elif self.site and hp.rstrip("/").lower() != self.site.rstrip("/").lower():
            self.add("G36", "warn", f"repo homepage {hp} is not the project site {self.site}")
        tp = r.get("topics") or []
        if not 8 <= len(tp) <= 20:
            self.add("G36", "warn", f"{len(tp)} topics (want 8-20; GitHub allows 20): {', '.join(tp)}")
        bad = [t for t in tp if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,49}", t)]
        if bad:
            self.add("G36", "warn", f"topic(s) breaking GitHub's rules (lowercase letters, digits, hyphens, 50 chars): {', '.join(bad)}")
        miss = [t for t in self.want_topics if t not in tp]
        if miss:
            self.add("G36", "warn", "topics missing: " + ", ".join(miss))
        if not r.get("license"):
            self.add("G36", "warn", "no licence detected by GitHub")
        if r.get("archived"):
            self.add("G36", "warn", "repo is archived")
        pa = r.get("pushed_at")
        if pa and (self.today - datetime.date.fromisoformat(pa[:10])).days > 183:
            self.add("G36", "warn", f"last push {pa[:10]} is over 6 months ago")
        st, rel = self.gh(f"repos/{self.repo}/releases/latest")
        if st == 404 or (st == 200 and isinstance(rel, dict) and not rel.get("assets")):
            self.add("G36", "warn", "no release with downloadable assets")
        elif st == 200:
            self.data["release"] = {"tag": rel.get("tag_name"), "assets": len(rel.get("assets", []))}

    # ---- G37
    def g37(self):
        if self.stop:
            return
        st, r = self.gh(f"repos/{self.repo}/readme")
        if st != 200 or not isinstance(r, dict):
            self.add("G37", "warn", f"no README readable (HTTP {st})", "evidence")
            return
        md = base64.b64decode(r.get("content", "")).decode("utf-8", "replace")
        body = re.sub(r"<!--.*?-->|```.*?```", " ", md, flags=re.S)
        body = re.sub(r"!\[[^\]]*\]\([^)]*\)|\[!\[.*?\]\([^)]*\)\]\([^)]*\)|<[^>]+>", " ", body)
        first = " ".join(" ".join(l for l in body.splitlines() if l.strip() and not l.lstrip().startswith(("#", "|"))).split())[:300]
        h1 = re.search(r"(?m)^#\s+(.+)$", md) or re.search(r"<h1[^>]*>(.*?)</h1>", md, re.I | re.S)
        gaps = []
        if not re.search(re.escape(self.brand) + r"[^.!?\n]{0,40}?\b(?:is|are)\b", first, re.I) or not re.search(r"\bfree\b|open[- ]source", first, re.I):
            gaps.append(f"first 300 characters do not state \"{self.brand} is a free, open-source ...\"")
        if not re.search(r"(?im)^#{1,4}\s*.*(install|usage|getting started|download|run|quick ?start)", md):
            gaps.append("no install / run section")
        if not (re.search(r"!\[[^\]]+\]\([^)]+\)", md) or re.search(r"<img[^>]+alt=\"[^\"]+\"", md, re.I)):
            gaps.append("no screenshot with alt text")
        if self.site and urllib.parse.urlsplit(self.site).netloc not in md:
            gaps.append("does not link to the project site")
        if not re.search(r"licen[cs]e|\bMIT\b|\bGPL|Apache", md, re.I):
            gaps.append("does not mention the licence")
        if h1:
            h = re.sub(r"<[^>]+>", "", h1.group(1)).strip()
            if re.sub(r"[\W_]+", "", h.lower()) != re.sub(r"[\W_]+", "", self.brand.lower()):
                gaps.append(f"README H1 \"{h[:40]}\" is not the brand string \"{self.brand}\"")
        for g in gaps:
            self.add("G37", "warn", g)

    # ---- G38
    def g38(self):
        res = {}
        qs = [(q, False) for q in self.queries] + [(self.brand, True)]
        for q, is_brand in qs:
            if self.stop:
                break
            st, r = self.gh("search/repositories?" + urllib.parse.urlencode({"q": q, "per_page": 30}), search=True)
            if st != 200 or not isinstance(r, dict):
                self.add("G38", "note", f"search \"{q}\" failed (HTTP {st})", "evidence")
                continue
            names = [i.get("full_name", "").lower() for i in r.get("items", [])]
            pos = names.index(self.repo.lower()) + 1 if self.repo.lower() in names else None
            res[q] = {"position": pos, "total": r.get("total_count")}
            if is_brand and pos is None:
                self.add("G38", "warn", f"the brand name \"{q}\" does not find the repo in GitHub's top 30 ({r.get('total_count')} results)", "evidence")
            else:
                self.add("G38", "note", f"GitHub search \"{q}\": {'position ' + str(pos) if pos else 'absent from the top 30'} of {r.get('total_count')} (trend only)", "evidence")
        self.data["search"] = res

    # ---- G39
    def g39(self):
        for label, q in [("project", self.brand)] + ([("author", self.author)] if self.author else []):
            st, r, _ = HTTP("https://www.wikidata.org/w/api.php?" + urllib.parse.urlencode(
                {"action": "wbsearchentities", "search": q, "language": "en", "format": "json", "limit": 5}))
            n = len(r.get("search", [])) if st == 200 and isinstance(r, dict) else None
            wp = {}
            for lang in ("en", "ar"):
                st2, r2, _ = HTTP(f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
                    {"action": "query", "list": "search", "srsearch": f'"{q}"', "format": "json", "srlimit": 3}))
                wp[lang] = len(r2.get("query", {}).get("search", [])) if st2 == 200 and isinstance(r2, dict) else None
            self.add("G39", "note", f"{label} \"{q}\": Wikidata results {n}, Wikipedia en {wp['en']}, ar {wp['ar']}. Do not create items until independent references exist "
                     "(Wikidata notability); no proven AI benefit", "claim")

    # ---- G40
    def g40(self):
        slug = re.sub(r"[^a-z0-9]+", "-", self.brand.lower()).strip("-")
        checks = []
        for label, name, url in (("crates.io", self.crate, "https://crates.io/api/v1/crates/{}"), ("npm", self.npm, "https://registry.npmjs.org/{}"),
                                 ("PyPI", self.pypi, "https://pypi.org/pypi/{}/json")):
            if name:
                checks.append((label, name, url.format(urllib.parse.quote(name))))
        for label, name, url in checks:
            st, r, _ = HTTP(url, {"User-Agent": UA})
            self.add("G40", "note", f"{label} \"{name}\": {'published' if st == 200 else 'not found' if st == 404 else 'HTTP ' + str(st)}", "claim")
        if self.winget:
            pub, app = self.winget.split("/", 1)
            st, r = self.gh(f"repos/microsoft/winget-pkgs/contents/manifests/{pub[0].lower()}/{pub}/{app}")
            self.add("G40", "note", f"winget-pkgs {self.winget}: {'present' if st == 200 else 'not found' if st == 404 else 'HTTP ' + str(st)}", "claim")
        if not checks and not self.winget:
            self.add("G40", "note", f"no registry names given (try --crate {slug}, --npm, --pypi, --winget Publisher/App); Scoop, Chocolatey and browser stores are manual (M4)", "claim")

    # ---- G41
    def g41(self):
        qs = [self.brand] + ([urllib.parse.urlsplit(self.site).netloc + urllib.parse.urlsplit(self.site).path.rstrip("/")] if self.site else [])
        hn = 0
        for q in qs:
            st, r, _ = HTTP("https://hn.algolia.com/api/v1/search?" + urllib.parse.urlencode({"query": q, "tags": "(story,comment)", "hitsPerPage": 5}))
            if st == 200 and isinstance(r, dict):
                hn += r.get("nbHits", 0)
        so = HTTP("https://api.stackexchange.com/2.3/search/advanced?" + urllib.parse.urlencode({"q": self.brand, "site": "stackoverflow", "pagesize": 5}))
        sob = so[1].get("items", []) if so[0] == 200 and isinstance(so[1], dict) else None
        iss, it = None, []
        if not self.stop:
            st, r = self.gh("search/issues?" + urllib.parse.urlencode({"q": f'"{self.brand}" -user:{self.owner}', "per_page": 5}), search=True)
            iss = r.get("total_count") if st == 200 and isinstance(r, dict) else None
            it = [i.get("html_url", "") for i in (r.get("items", []) if isinstance(r, dict) else [])][:2]
        self.data["mentions"] = {"hn": hn, "stackoverflow": None if sob is None else len(sob), "github_issues_elsewhere": iss}
        self.add("G41", "note", f"community mentions: Hacker News {hn}, Stack Overflow {'?' if sob is None else len(sob)}, GitHub issues/PRs outside the owner's account {iss}{' (' + ', '.join(it) + ')' if it else ''}; Stack Overflow search is fuzzy: open its hits before counting them{' (' + ', '.join(i.get('link', '') for i in (sob or [])[:2]) + ')' if sob else ''}. 0 is the expected baseline; Reddit is manual (M9, the API answers 403)", "claim")

    # ---- G42
    def g42(self):
        if not self.awesome:
            self.add("G42", "note", "no --awesome-lists given (file with owner/repo[:path] per line); inclusion in curated lists has no direct evidence of AI effect (claim)", "claim")
            return
        for item in self.awesome:
            lst, _, path = item.partition(":")
            path = path or "README.md"
            st, r, _ = HTTP(f"https://raw.githubusercontent.com/{lst}/HEAD/{path}", {"Accept": "text/plain"})
            if st != 200 or not isinstance(r, str):
                self.add("G42", "note", f"{lst}: README not readable (HTTP {st})", "claim")
                continue
            hit = re.search(re.escape(self.repo), r, re.I)
            self.add("G42", "note", f"{lst}: {'listed' if hit else 'not listed'}", "claim")

    # ---- G43
    def g43(self):
        out = {}
        for k in ("referrers", "paths"):
            st, r, _ = GHCLI(f"repos/{self.repo}/traffic/popular/{k}")
            if st != 200 or not isinstance(r, list):
                self.add("G43", "note", f"traffic/{k} not readable ({str(r)[:80]}): needs push access and an authenticated `gh`", "evidence")
                return
            out[k] = r
        ai = [x for x in out["referrers"] if any(x.get("referrer", "").lower().endswith(d) for d in AI_REFERRERS)]
        self.data["traffic"] = out
        self.add("G43", "note", "14-day referrers: " + (", ".join(f"{x['referrer']} {x['count']} views/{x['uniques']} unique" for x in out["referrers"]) or "none")
                 + ". AI/search referrers: " + (", ".join(x["referrer"] for x in ai) or "none") + ". GitHub keeps 14 days only: snapshot weekly", "evidence")
        if self.snapshot_dir:
            os.makedirs(self.snapshot_dir, exist_ok=True)
            with open(os.path.join(self.snapshot_dir, "referrers.jsonl"), "a", encoding="utf-8") as fh:
                fh.write(json.dumps({"date": self.today.isoformat(), "repo": self.repo, "referrers": out["referrers"], "paths": out["paths"][:10]}, ensure_ascii=False) + "\n")

    # ---- output
    def counted(self):
        return [f for f in self.findings if f["sev"] in ("warn", "error")]

    def to_json(self):
        n = len(self.counted())
        return {"repo": self.repo, "date": self.today.isoformat(), "findings": self.findings, "data": self.data,
                "result": "PASS" if not n else f"FAIL ({n} findings)"}

    def to_md(self):
        j = self.to_json()
        o = [f"# GitHub and off-site AEO/GEO checks: {self.repo}", "", f"Date: {j['date']}. Result: **{j['result']}**.", "",
             "| Code | Severity | Basis | Finding |", "| --- | --- | --- | --- |"]
        o += [f"| {f['code']} | {f['sev']} | {f['basis']} | {f['msg'].replace('|', '/')} |" for f in self.findings]
        o += ["", "Limits: GitHub unauthenticated API (60 requests/hour); counts are a snapshot; search positions move; Reddit and the "
              "account-only tools (Search Console, Bing Webmaster AI Performance) are manual (M1, M2, M9); an effect on AI answers is a claim, not a measurement."]
        return "\n".join(o) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="G36-G43: GitHub metadata and off-site AEO/GEO signals for one repo.")
    ap.add_argument("repo", help="owner/name")
    ap.add_argument("--site", help="the project's website (G36 homepage, G37 link, G41 domain search)")
    ap.add_argument("--brand", help="exact project name (default: the repo name)")
    ap.add_argument("--author", help="author's name for the Wikidata/Wikipedia lookup (G39)")
    ap.add_argument("--definition", help="the one-sentence definition the repo description must open with (G36)")
    ap.add_argument("--want-topics", help="comma list of topics the repo should carry (default: brand slug, open-source)")
    ap.add_argument("--queries", help="semicolon-separated non-brand GitHub search queries (G38)")
    ap.add_argument("--awesome-lists", help="file with owner/repo[:path] per line (G42)")
    ap.add_argument("--crate"), ap.add_argument("--npm"), ap.add_argument("--pypi")
    ap.add_argument("--winget", help="Publisher/App under manifests/ in microsoft/winget-pkgs")
    ap.add_argument("--snapshot-dir", help="append the G43 referrer snapshot to DIR/referrers.jsonl")
    ap.add_argument("--gh", action="store_true", help="use `gh api` for every GitHub call (authenticated rate limit)")
    ap.add_argument("--json", dest="json_out")
    ap.add_argument("--md", dest="md_out")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    global USE_GH
    USE_GH = a.gh
    lists = []
    if a.awesome_lists:
        lists = [l.split("#")[0].strip() for l in open(a.awesome_lists, encoding="utf-8") if l.split("#")[0].strip()]
    m = Meta(a.repo, a.site, a.brand, a.author, a.definition, [t.strip() for t in (a.want_topics or "").split(",") if t.strip()] or None,
             [q.strip() for q in (a.queries or "").split(";") if q.strip()], lists, a.crate, a.npm, a.pypi, a.winget, a.snapshot_dir).run()
    print(f"GitHub / off-site checks: {a.repo}")
    for f in m.findings:
        print(f"{f['code']:<4} {f['sev']:<5} {f['basis']:<8} {f['msg']}")
    for path, text in ((a.json_out, json.dumps(m.to_json(), indent=2, ensure_ascii=False)), (a.md_out, m.to_md())):
        if path:
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
    print("\n" + m.to_json()["result"])
    return 0 if not m.counted() else 1


if __name__ == "__main__":
    sys.exit(main())
