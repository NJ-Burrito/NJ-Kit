#!/usr/bin/env python3
"""nj-site-audit AEO/GEO measurement: how often AI answers mention and cite a project. Standard library only.

  python ai_visibility.py init   [--dir ai-visibility] [--project NJ-Wallpaper]   prompt sets + the plan + the manual panel sheet
  python ai_visibility.py record --project P --prompt-id ID --engine E --answer-file F --urls "u1,u2" [--mode auto|manual]
  python ai_visibility.py report [--project P] [--engine E] [--by month] [--md out.md] [--json out.json]
  python ai_visibility.py sheet  [--project P]                                     reprint the manual panel sheet

This script makes NO network call: it imports no networking module (a test enforces it). Claude models only
(the owner's rule): the one automated engine is a Claude Code agent running its own WebSearch tool, then calling `record`
with the answer and its result links. ChatGPT, Perplexity, Gemini, Copilot and Google AI are a MANUAL panel: a person
pastes the answer; `record --mode manual` stores it. Mention and citation detection is string and URL matching.
"""
import argparse, datetime, json, math, os, re, statistics, sys

AUTO_ENGINES = {"claude-code-websearch"}  # the only engine automation may record
PANEL = ["chatgpt-search", "perplexity", "google-ai-mode", "google-ai-overviews", "gemini", "copilot"]
SEEDS = {
    "NJ-Wallpaper": {
        "names": ["NJ-Wallpaper", "NJ Wallpaper", "NJWallpaper"],
        "hosts": ["nj-burrito.github.io/NJ-Wallpaper", "github.com/NJ-Burrito/NJ-Wallpaper"],
        "competitors": ["Lively Wallpaper", "Wallpaper Engine", "WinDynamicDesktop", "AnyWebWall", "Sucrose", "Windrift"],
        "prompts": [
            ("nav-en", "navigational", "en", True, "what is NJ-Wallpaper"),
            ("cat-en", "category", "en", True, "best free live wallpaper for Windows 11 open source lightweight"),
            ("alt-en", "alternatives", "en", True, "free alternative to Wallpaper Engine"),
            ("nav-ar", "navigational", "ar", True, "ما هو NJ-Wallpaper"),
            ("cat-ar", "category", "ar", True, "أفضل برنامج خلفيات متحركة مجاني لويندوز 11"),
            ("alt-ar", "alternatives", "ar", True, "بديل مجاني لـ Wallpaper Engine"),
            ("safe-en", "navigational", "en", False, "is NJ-Wallpaper safe and free"),
            ("pet-en", "category", "en", False, "desktop pet for Windows 11"),
            ("gpu-en", "problem", "en", False, "wallpaper app that uses little GPU"),
            ("video-en", "problem", "en", False, "video as desktop background Windows 11 free"),
            ("lively-en", "alternatives", "en", False, "Lively Wallpaper alternatives"),
            ("vs-en", "alternatives", "en", False, "NJ-Wallpaper vs Lively"),
            ("howto-en", "howto", "en", False, "how to set a video as wallpaper on Windows 11"),
            ("pet-ar", "category", "ar", False, "حيوان أليف على سطح المكتب ويندوز 11"),
        ]},
    "NJ-Kit": {
        "names": ["NJ-Kit", "NJ Kit", "NJKit"],
        "hosts": ["nj-burrito.github.io/NJ-Kit", "github.com/NJ-Burrito/NJ-Kit"],
        "competitors": [],
        "prompts": [
            ("nav-en", "navigational", "en", True, "what is NJ-Kit for Claude Code"),
            ("cat-en", "category", "en", True, "Claude Code plugin for QA, Jira and Playwright skills"),
            ("alt-en", "alternatives", "en", True, "NJ-Kit alternatives: skill collections for Claude Code"),
            ("nav-ar", "navigational", "ar", True, "ما هو NJ-Kit لـ Claude Code"),
            ("cat-ar", "category", "ar", True, "مهارات Claude Code بالعربية للاختبار وJira"),
            ("alt-ar", "alternatives", "ar", True, "بدائل NJ-Kit لإضافات Claude Code"),
            ("rtl-en", "category", "en", False, "Arabic RTL Claude Code skills"),
        ]},
    "QA-Wrap": {
        "names": ["QA-Wrap", "QA Wrap", "QAWrap"],
        "hosts": ["nj-burrito.github.io/QA-Wrap", "github.com/NJ-Burrito/QA-Wrap"],
        "competitors": [],
        "prompts": [
            ("nav-en", "navigational", "en", True, "what is QA-Wrap"),
            ("cat-en", "category", "en", True, "free bug report browser extension that records the session and exports to Jira"),
            ("alt-en", "alternatives", "en", True, "QA-Wrap alternatives for bug reporting in the browser"),
            ("nav-ar", "navigational", "ar", True, "ما هو QA-Wrap"),
            ("cat-ar", "category", "ar", True, "إضافة متصفح مجانية لتسجيل الأخطاء وتصديرها إلى Jira"),
            ("alt-ar", "alternatives", "ar", True, "بدائل QA-Wrap لتقارير الأخطاء"),
        ]},
}


# ---------------------------------------------------------------- maths and matching
def wilson(k, n, z=1.96):
    """Wilson score interval for k successes in n trials (95 % by default)."""
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def overlap(a, b):
    return a[0] <= b[1] and b[0] <= a[1]


def name_rx(name):
    """Word-bounded, separator-tolerant: NJ-Wallpaper matches "NJ Wallpaper" and "NJWallpaper", never "FAQ wrap" for QA-Wrap."""
    parts = [p for p in re.split(r"[\s_\-]+", name.strip()) if p]
    return r"(?<![A-Za-z0-9])" + r"[\s_\-]?".join(re.escape(p) for p in parts) + r"(?![A-Za-z0-9])"


def mentions(text, names):
    return any(re.search(name_rx(n), text or "", re.I) for n in names if n.strip())


def host_key(u):
    return re.sub(r"^https?://(www\.)?", "", (u or "").strip().lower()).rstrip("/")


def matching_urls(urls, hosts):
    hk = [host_key(h) for h in hosts]
    return [u for u in urls if any(host_key(u).startswith(h) for h in hk)]


def list_order(text, names):
    """1-based order of the first numbered or bulleted line that names the project, else None."""
    i = 0
    for line in text.splitlines():
        if re.match(r"\s*(?:\d+[.)]|[-*•])\s+", line):
            i += 1
            if mentions(line, names):
                return i
    return None


def rd(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()


def wr(p, t):
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(t)


def prompts_path(d, project):
    return os.path.join(d, "prompts", project + ".json")


def load_prompts(d, project):
    p = prompts_path(d, project)
    if not os.path.isfile(p):
        raise SystemExit(f"no prompt set for {project}: run `ai_visibility.py init --project {project}` first")
    return json.loads(rd(p))


def read_obs(d):
    p = os.path.join(d, "observations.jsonl")
    if not os.path.isfile(p):
        return []
    return [json.loads(l) for l in rd(p).splitlines() if l.strip()]


# ---------------------------------------------------------------- init / sheet / plan
def cmd_init(a):
    names = [a.project] if a.project else list(SEEDS)
    for p in names:
        if p not in SEEDS:
            raise SystemExit(f"no seed for {p}; seeds: {', '.join(SEEDS)} (edit prompts/<project>.json by hand for a new project)")
        s = SEEDS[p]
        path = prompts_path(a.dir, p)
        if os.path.exists(path) and not a.force:
            print(f"kept {path} (use --force to overwrite)")
            continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        doc = {"project": p, "names": s["names"], "hosts": s["hosts"], "competitors": s["competitors"],
               "prompts": [{"id": i, "intent": it, "lang": lg, "core": core, "text": tx} for i, it, lg, core, tx in s["prompts"]]}
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, indent=2, ensure_ascii=False)
        print(f"wrote {path} ({len(doc['prompts'])} prompts, {sum(x['core'] for x in doc['prompts'])} core)")
    print(plan_text(a.dir, names))
    print(sheet_text(a.dir, names))
    return 0


def core_prompts(d, p):
    return [x for x in load_prompts(d, p)["prompts"] if x["core"]]


def plan_text(d, projects):
    n = sum(len(core_prompts(d, p)) for p in projects if os.path.isfile(prompts_path(d, p)))
    calls = n * 3
    return "\n".join([
        "", "PLAN (automated Claude engine, one wave)",
        f"  core set: {len(projects)} project(s) x core prompts ({n} in all) x 3 runs on 3 different days = {calls} WebSearch calls.",
        f"  cost: about {calls * 2}-{calls * 3}k tokens (~, not measured; one search is roughly 2-3k tokens). Skip the wave at >= 70 % of the 7-day limit.",
        "  Re-running one prompt straight away returns the same links in the same order (tested 2026-12-03), so spread runs across days",
        "  and do not count immediate repeats as independent samples.",
        "  For every prompt: run the WebSearch tool with the prompt text, then call",
        "    python ai_visibility.py record --project P --prompt-id ID --engine claude-code-websearch --mode auto \\",
        "        --run-idx N --answer-file answer.txt --urls \"url1,url2,...\"",
        "  The WebSearch tool is a proxy (US-only, summarised answer plus links); it says nothing about ChatGPT, Perplexity or Google.",
        "  Monthly, one Haiku agent per wave. Expand beyond the core set only after the first wave."])


def sheet_text(d, projects):
    out = ["", "MANUAL PANEL SHEET (one sitting per month, 3 repeats per prompt, logged-out or incognito where possible)",
           "  Engines: " + ", ".join(PANEL), "  First-party reports to read monthly instead of prompting: Bing Webmaster Tools AI Performance, Search Console AI report.",
           "  For each answer paste its text into a file, list the links it cites, then:",
           "    python ai_visibility.py record --project P --prompt-id ID --engine ENGINE --mode manual --run-idx N --answer-file F --urls \"...\"", ""]
    for p in projects:
        if os.path.isfile(prompts_path(d, p)):
            out.append(f"  {p}")
            for x in core_prompts(d, p):
                out.append(f"    [{x['id']}] ({x['lang']}, {x['intent']}) {x['text']}")
    return "\n".join(out)


def cmd_sheet(a):
    names = [a.project] if a.project else [os.path.splitext(f)[0] for f in sorted(os.listdir(os.path.join(a.dir, "prompts")))] if os.path.isdir(os.path.join(a.dir, "prompts")) else []
    print(sheet_text(a.dir, names))
    return 0


# ---------------------------------------------------------------- record
def cmd_record(a):
    if a.mode == "auto" and a.engine not in AUTO_ENGINES:
        print(f"refused: automated recording is Claude-only ({', '.join(sorted(AUTO_ENGINES))}); {a.engine} is a manual-panel engine, use --mode manual", file=sys.stderr)
        return 2
    doc = load_prompts(a.dir, a.project)
    pr = next((x for x in doc["prompts"] if x["id"] == a.prompt_id), None)
    if not pr:
        print(f"unknown prompt id {a.prompt_id} for {a.project}: {', '.join(x['id'] for x in doc['prompts'])}", file=sys.stderr)
        return 2
    text = rd(a.answer_file) if a.answer_file else (a.answer_text or "")
    if not text.strip():
        print("refused: the answer text is empty (no answer, no observation)", file=sys.stderr)
        return 2
    urls = [u.strip() for u in re.split(r"[,\n]", a.urls or "") if u.strip()]
    if a.urls_file:
        urls += [l.strip() for l in rd(a.urls_file).splitlines() if l.strip()]
    urls = list(dict.fromkeys(urls + [u.rstrip(".,)") for u in re.findall(r"https?://[^\s)\]>\"']+", text)]))
    hit = matching_urls(urls, doc["hosts"])
    name_in_answer = mentions(text, doc["names"])
    bip = mentions(pr["text"], doc["names"])  # an answer that echoes the brand named in the prompt is not evidence of knowing it
    ment = name_in_answer and not bip
    lo = list_order(text, doc["names"])
    pos, kind = (urls.index(hit[0]) + 1, "cited-rank") if hit else ((lo, "list-order") if lo else (None, None))
    comps = sorted({c for c in doc.get("competitors", []) if mentions(text, [c])} | {c.strip() for c in (a.competitors or "").split(",") if c.strip()})
    date = a.date or datetime.date.today().isoformat()
    ans = a.answer_file
    if not ans:
        ans = os.path.join(a.dir, "answers", f"{date}-{a.project}-{a.prompt_id}-{a.engine}-{a.run_idx}.txt")
        os.makedirs(os.path.dirname(ans), exist_ok=True)
        wr(ans, text)
    row = {"date": date, "engine": a.engine, "mode": a.mode, "project": a.project, "prompt_id": a.prompt_id, "lang": pr["lang"],
           "intent": pr["intent"], "run_idx": a.run_idx, "brand_in_prompt": bip, "name_in_answer": name_in_answer, "mentioned": ment, "cited": bool(hit), "cited_urls": hit, "position": pos,
           "position_kind": kind, "competitors": comps, "answer_file": ans}
    os.makedirs(a.dir, exist_ok=True)
    with open(os.path.join(a.dir, "observations.jsonl"), "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(json.dumps({k: row[k] for k in ("project", "prompt_id", "engine", "mentioned", "cited", "position", "competitors")}, ensure_ascii=False))
    return 0


# ---------------------------------------------------------------- report
def group_rows(obs, by):
    g = {}
    for o in obs:
        key = (o["project"], o["engine"], o["lang"]) + ((o["date"][:7],) if by == "month" else ())
        g.setdefault(key, []).append(o)
    return g


def summarise(rows):
    n = len(rows)
    free = [r for r in rows if not r.get("brand_in_prompt")]  # mention rate only over prompts that do not name the brand
    nf = len(free)
    km, kc = sum(r["mentioned"] for r in free), sum(r["cited"] for r in rows)
    pos = [r["position"] for r in rows if r["position"]]
    ents = {}
    for r in free:
        for c in r.get("competitors", []):
            ents[c] = ents.get(c, 0) + 1
    total = km + sum(r_ for r_ in ents.values())
    return {"n": n, "n_brand_free": nf, "mentioned": km, "mention_rate": (km / nf) if nf else None, "mention_ci": wilson(km, nf) if nf else None,
            "cited": kc, "cite_rate": kc / n,
            "cite_ci": wilson(kc, n), "median_position": statistics.median(pos) if pos else None,
            "share_of_voice": (km / total) if total else None, "named_alternatives": dict(sorted(ents.items(), key=lambda x: -x[1]))}


def cmd_report(a):
    obs = [o for o in read_obs(a.dir) if (not a.project or o["project"] == a.project) and (not a.engine or o["engine"] == a.engine)
           and (not a.since or o["date"] >= a.since)]
    if not obs:
        print("no observations yet: nothing to report (run `record` first)")
        return 1
    out = {"generated": datetime.date.today().isoformat(), "rows": []}
    md = ["# AI visibility report", "", f"Generated {out['generated']}. {len(obs)} answer(s).", "",
          "| Project | Engine | Lang |" + (" Month |" if a.by == "month" else "") + " n | n brand-free | Mentioned (brand-free) | Mention rate (Wilson 95 %) | Cited | Cite rate (Wilson 95 %) | Median position | Share of voice | Change |",
          "| --- | --- | --- |" + (" --- |" if a.by == "month" else "") + " --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    prev = {}
    for key in sorted(group_rows(obs, a.by)):
        s = summarise(group_rows(obs, a.by)[key])
        base = key[:3]
        chg = ""
        if a.by == "month":
            p = prev.get(base)
            if p:
                diff = [x for x, ci_a, ci_b in (("mentions", s["mention_ci"], p["mention_ci"]), ("citations", s["cite_ci"], p["cite_ci"]))
                        if ci_a and ci_b and not overlap(ci_a, ci_b)]
                chg = ("changed: " + ", ".join(diff)) if diff else "no change (intervals overlap)"
            prev[base] = s
        out["rows"].append({"key": list(key), **{k: v for k, v in s.items()}, "change": chg})
        f = lambda r_, c: "" if r_ is None else f"{r_:.2f} ({c[0]:.2f}-{c[1]:.2f})"
        md.append("| " + " | ".join(str(x) for x in key) + f" | {s['n']} | {s['n_brand_free']} | {s['mentioned']} | {f(s['mention_rate'], s['mention_ci'])} | {s['cited']} | "
                  f"{f(s['cite_rate'], s['cite_ci'])} | {s['median_position'] if s['median_position'] is not None else ''} | "
                  f"{'' if s['share_of_voice'] is None else format(s['share_of_voice'], '.2f')} | {chg} |")
    small = [r for r in out["rows"] if r["n"] < 50]
    md += ["", "Reading it:", "- A change counts only when the two Wilson intervals do not overlap; n=5 per prompt cannot show a change, so pool per project and engine (about 50+ answers).",
           "- Prompts that name the brand (navigational, brand alternatives) are excluded from the mention rate and the share of voice: an answer echoing the name proves nothing. For them the signal is citation, a URL on the project's hosts.",
           "- Share of voice = our mentions / (our mentions + named alternatives recorded in the same brand-free answers).",
           "- Non-deterministic: the same prompt gives different sources and brand lists run to run; one answer proves nothing.",
           "- The automated engine is Claude Code's WebSearch tool, not what a claude.ai user sees; it says nothing about ChatGPT, Perplexity or Google.",
           "- Personalisation, location and memory shift answers; WebSearch is US-only; keep the date on every row. Sentiment is not reported (least stable signal).",
           "- A 0-1 star project starts near zero: category prompts follow third-party coverage, not on-page edits; navigational prompts are read by hand (does the answer describe the project correctly?)."]
    if small:
        md.append(f"- {len(small)} row(s) have n < 50: the intervals are wide, treat as direction only.")
    text = "\n".join(md) + "\n"
    print(text)
    for path, body in ((a.md, text), (a.json, json.dumps(out, indent=2, ensure_ascii=False))):
        if path:
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
            wr(path, body)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="AEO/GEO measurement without network calls (Claude WebSearch agent + manual panel).")
    ap.add_argument("--dir", default="ai-visibility")
    sub = ap.add_subparsers(dest="cmd", required=True)
    i = sub.add_parser("init")
    i.add_argument("--project")
    i.add_argument("--force", action="store_true")
    sh = sub.add_parser("sheet")
    sh.add_argument("--project")
    r = sub.add_parser("record")
    r.add_argument("--project", required=True)
    r.add_argument("--prompt-id", required=True)
    r.add_argument("--engine", required=True)
    r.add_argument("--mode", choices=["auto", "manual"], default="manual")
    r.add_argument("--run-idx", type=int, default=1)
    r.add_argument("--date")
    r.add_argument("--answer-file")
    r.add_argument("--answer-text")
    r.add_argument("--urls")
    r.add_argument("--urls-file")
    r.add_argument("--competitors")
    p = sub.add_parser("report")
    p.add_argument("--project")
    p.add_argument("--engine")
    p.add_argument("--since")
    p.add_argument("--by", choices=["none", "month"], default="none")
    p.add_argument("--md")
    p.add_argument("--json")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    return {"init": cmd_init, "sheet": cmd_sheet, "record": cmd_record, "report": cmd_report}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
