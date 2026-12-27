---
name: nj-site-audit
description: 'Audits a site before shipping: privacy, exposed keys, headers, broken links, SEO and AI-search visibility. Use for compliance, GDPR, indexing, AEO/GEO, client handover. تدقيق الموقع، تحسين الظهور في محركات البحث'
---

# The fine print

A launch checklist for the half of a website nobody tests. Five surfaces (the fifth, Group G, is Search and has its own section below), kept
apart because they fail differently, because they are answered by different
people, and because confusing them costs the report its credibility:

A–C are the legal surface, D site hygiene, E the policy text, F the security surface a rendered page can answer (**not a security review**), and G search. Why they are kept apart is in [references/groups.md](references/groups.md).

**This audit is not a compliance certificate and must never be handed over as
one.** It reports two things — what the page *declares* and what the page *does*
— and the gap between them. Whether that gap is unlawful is a question for
counsel in a named jurisdiction. Say so in the report, every time. A tester who
believes a clean scan means a compliant site is worse off than one who never
scanned, because they have stopped looking.

Where the four source reels came from is in [references/provenance.md](references/provenance.md); open it to verify or trace a claim back to its reel.

## The split, which is the whole method

| Group | Points | What the audit does |
| --- | --- | --- |
| **A — machine-checkable** | 1–9, 17 | Checks it. Produces DECLARED, OBSERVED and a GAP line. |
| **B — accessibility** | 10–14, plus the delegated halves of H3, H11, H12, H13, H20 | **Delegates.** Runs the accessibility audit and cites its result. Never re-implements it. |
| **C — judgement calls** | 15, 16, 18, 19, plus the MANUAL tails of H9, H15, H20 | Files a MANUAL note naming who must decide. **Never a tick.** |
| **D — site hygiene** | H1–H20 | Checks the fourteen that are checkable, delegates the accessibility halves to B, files the rest with C. |
| **E — what the policy says** | L1–L10 | Checks the one that is a presence check and the three that are keyword passes over the policy's own text. Nine of its ten carry a judgement half, and those go to C. |
| **F — security a page can answer** | S1–S20 | Checks the nine a rendered page answers for itself. Four need payloads sent at a live system and are **delegated, not improvised**. Three are not properties of the deployed site at all, which is a fifth outcome and has its own row below. |

## Every item ends as one of four things

Use these four words literally, in the report and in conversation. They are the
skill's whole vocabulary.

| | Meaning |
| --- | --- |
| **DECLARED** | The page says it. A policy page exists at a reachable URL; a banner claims consent is asked. Evidence: URL + status + the sentence quoted. |
| **OBSERVED** | The browser saw it happen. A cookie was set at 0.3 s; nine third-party origins were contacted; the consent box was pre-ticked. Evidence: the request, the cookie, the DOM node. |
| **GAP** | DECLARED and OBSERVED disagree. *The cookie policy names three cookies; the page set eleven.* This is the finding the audit exists to produce. |
| **MANUAL** | Not decidable from the page. Names the question and who must answer it. Never carries a pass. |

A GAP is the product. DECLARED alone is a reading exercise; OBSERVED alone is a
network log. The value is in the subtraction.

Keys in a git history, a database access rule and a cloud billing cap are not properties of the deployed site. They stay MANUAL, and each such row names the tool that answers it. Before writing one, read the distinction in [references/groups.md](references/groups.md).

---

## Group A — machine-checkable

Full A1–A7 item table (what to look for / how / done looks like, and the
full "in a browser / with tool 18" prose): `references/item-catalogue.md`
and `references/checks.md`.

---

## Group B — accessibility: delegate, do not duplicate

Points 10–14 (fix accessibility, alt text, colour contrast, keyboard-friendly
forms, clear button labels) are **already covered, in more depth than the reel
asks for**, by the existing accessibility audit — QA Wrap's "Check accessibility"
tool: vendored axe-core 4.13.0, 105 rules, plus guided manual checks for the half
of WCAG that is not machine-decidable.

**So this skill runs that audit and cites its result. It does not re-implement a
single rule.** Two reasons, and both have cost time before: a second contrast
checker that disagrees with the first produces an argument instead of a fix, and
a duplicated rule set goes stale on the copy nobody remembers to update.

Before writing the Group B rows, read the point-by-point delegation table in [references/groups.md](references/groups.md).

In the fine-print report these five rows carry a pointer — *see the accessibility
report, N violations, M guided checks outstanding* — and nothing else.

---

## Group C — judgement calls: a note, never a tick

Four items (15, 16, 18, 19) plus the truth half of 17. Each produces a **MANUAL**
row naming the question and its owner. None can pass, none can fail, and none
may be silently omitted.

Before writing the Group C rows, take each question, owner and reason from the table in [references/groups.md](references/groups.md).

**The rule for this group, stated once so it is not softened later:** if any of
these five ships as a checkbox that can be ticked, the audit has become a lie
about the five things on it most likely to cost money.

---

## Group D — site hygiene

Twenty points, **H1–H20**, from the second reel. Where Groups A–C ask whether a
site is *lawful*, this group asks whether it is *finished*. That is a question
about the document rather than about the world, so it is much more checkable:
**fourteen of the twenty need no human at all.**

In Group D, DECLARED is the written, objective convention or specification; where the expectation is a matter of taste the item is **MANUAL**. Before raising a Group D GAP, read this adaptation in [references/groups.md](references/groups.md).

### What this group is not

**Nothing in Group D is a legal exposure, and the report must not imply
otherwise.** A stale copyright year is a credibility signal, not an
infringement — copyright subsists without a notice under Berne. A missing meta
description breaks no rule. Only two real standards are touched: **WCAG**, via
the delegated halves, and **HTTP semantics** for H8. Everything else is
convention, and the report says *convention* where it is convention. That
honesty is what keeps Groups A–C worth reading; a report that dresses a missing
favicon as a compliance finding has spent the credibility it needs for the
cookie timing.

Before running Group D, read which points are delegated to Group B and which are filed as MANUAL in [references/groups.md](references/groups.md).

**Read the reel's ✗ correctly.** Three points — H1, H14, H15 — carry a red ✗ in
the source, and it means *remove this*, not *check this*. "Horizontal scroll ✗"
is an instruction to get rid of horizontal scrolling. Inverting one of these
turns a finding into its opposite.

---

Full D1–D8 item table (what to look for / how / done looks like, and the full
"in a browser / with tool 18" prose): `references/item-catalogue.md` and
`references/checks.md`.

---

## Group E — what the privacy policy actually says (L1–L10)

Reel 3 is reel 1's cousin, not reel 2's: ten legal worries, each carrying an
invented dollar figure. **The figures are the creator's own invention and cite
no statute, regulation or settlement.** Do not repeat them in a report and do
not let a client read them as exposure estimates. What the list contributes is
one genuinely new idea and four honest reminders of what a scan cannot do.

Full L1–L10 item table: `references/item-catalogue.md`.

The Group E counts are in [references/groups.md](references/groups.md).

### The one rule this group adds

**Read the policy's text only when the page in front of you is the policy.**
Running these three keyword passes over a home page answers a question nobody
asked, and answers it wrong. The right instruction to a tester is one sentence:
*open the privacy policy and run the check again.* Where the page is not a
policy page, the row says so rather than reporting a GAP it never measured.

---

## Group F — the security surface a page can answer for itself (S1–S20)

Reel 4 is instructional rather than comic, and it is the only one of the four
that reaches past the document into the stack behind it. **This skill is not a
security review and a report must never be handed over as one.** What it can do
is the nine rows a rendered page and a recorded session answer without sending
a single hostile byte at anybody.

Full S1–S20 item table: `references/item-catalogue.md`.

Before writing the Group E and F rows, read the Group F split and the MANUAL rows, each naming its tool or person, in [references/groups.md](references/groups.md).

### The two rules this group adds, and neither is optional

1. **Nothing sends adversarial traffic at anybody.** Six of these twenty (S6 to
   S9, S11, S13) are only provable by sending payloads at a running system.
   Doing that to a third party is a different kind of act from reading what it
   already serves, and it is not this skill's to improvise. If any of them are
   ever run, they run behind an explicit opt-in, scoped to a system the tester
   controls, with written permission, on a scanner built for it. A hand-rolled
   payload list bolted to a QA tool is how a QA engineer becomes a defendant.
2. **Nothing here is a legal exposure and the report must not imply one.** Not
   one of reel 4's twenty maps to a statute. CORS is a browser rule. The
   security headers are OWASP guidance. Say *convention*, or say *OWASP*, and
   never say *required*. The legal surface is Groups A, C and E, and mixing the
   two costs the report its credibility exactly the way mixing in Group D would.

---

## Group G — Search (SEO) G1–G17 and AI answers (AEO/GEO) G18–G43

A fifth surface, kept apart from the legal and hygiene groups: it asks whether
the site can be **found**, and whether AI assistants can quote and cite it, not whether it is lawful or finished. Nothing here is
a legal matter. Everything runs free: standard-library scripts in `scripts/`, no
API key, no paid tool.

**When to run it:** the owner says SEO, keywords, search console, indexing,
sitemap, hreflang, structured data, "audit this site for search", or a site is
about to ship and nobody has looked at how Google sees it.

### Workflow, in this order

1. **Audit** — `python scripts/seo_audit.py <url-or-folder> --family qa-wrap,business-wrap,nj-kit,nj-whip,profile-wrap,nj-flush,nj-sort,story-wrap,nj-wallpaper,portfolio --json out.json --md out.md`
   (exit 0 `PASS`, exit 1 `FAIL (n findings)`; `--base URL` for a folder; `--google-file NAME`; `--pages-repo owner/repo`; `--expect-title "..."`; AEO/GEO checks G18-G35 run by default: `--no-aeo`, `--indexnow-key K`, `--ar-phrases "a,b"`, `--project-name N`).
2. **Lighthouse, locally** — `python scripts/lighthouse_local.py <url> [...]`. Never pay for it: OpenSEO charged about 130 credits per audit.
3. **Keywords, free** — `python scripts/keyword_ideas.py --seed "..." --lang en --country us --depth 1` (Arabic: `--lang ar --country sa` or `jo`).
4. **Fix at the source** — rule 6 below; then commit on the repo's own branch.
5. **Verify live** — after the merge, fetch the live title over HTTP and read the Pages run (`gh run list --workflow pages`); `--expect-title` and `--pages-repo` do both.
6. **Search Console checklist** — the audit prints it; only the owner can do it (no free API for index status).

### Rules learned on the 2026-11-27 run (nine sites)

Before running a Group G audit or writing its part of the report, read [references/search-aeo.md](references/search-aeo.md): the indexing-first, on-page, structured-data, technical-file, family and keyword rules, the evidence-versus-claim basis, more AEO/GEO rules, the limits to state in every report, and the manual list M1-M10 to hand the owner.

6. **Generated pages (G16).** Some pages are written by a script (the portfolio's `ar/index.html` by a sync script; NJ-Kit and Business-Wrap by build scripts). **Find the generator or source and edit that, never the output**; a hand edit is overwritten on the next build.
7. **Deploys fail silently (G17).** GitHub Pages can fail with "No artifacts named github-pages" after a merge. A merged change is not a live change: check the title over HTTP and the run conclusion.
9. **Do not use paid SEO tools by default.** Never spend OpenSEO (or any) credits without the owner's explicit approval; OpenSEO stays optional and off the default path.

Item tables: `references/item-catalogue.md` (Group G); prose: `references/checks.md`; report block: `references/report-template.md` (sections ٣د and ٣هـ). Proof that each check fails on a bad sample: `python scripts/test_seo.py` (offline).

### AEO / GEO: G18-G43 and the manual M1-M10

**What it is for.** Whether ChatGPT, Claude, Perplexity, Copilot and Google's AI features can reach, quote and cite a project, and whether anyone can measure it. Source of every rule and number: `references/research-aeo-geo-2026-12.md` (dated 2026-12-03; read it before changing a severity).

**When to run it:** the owner says AEO, GEO, AI search, AI visibility, "will ChatGPT/Claude suggest my project", llms.txt, or asks how AI assistants describe a project; and once after any new project site ships.

**Workflow, in this order**
1. `seo_audit.py <site>` (G18-G35 run inside it). Hard gates first: G18 (search bot blocked in robots.txt), G19 (bot user-agent refused), G30 (snippet / AI-use directives), G31 (text aimed at AI models).
2. `python scripts/github_meta.py owner/repo --site URL --brand NAME --want-topics ... --queries "q1;q2"` (G36-G43; unauthenticated GitHub API, `gh api` for traffic).
3. Fix at the source (rule 6 above), then re-run; G18/G19 are only proven on the live host.
4. Measure: `python scripts/ai_visibility.py init`, then a wave of `record` calls, then `report` (monthly, never daily).
5. Hand the owner the manual M-list (below) for the parts that need his accounts.

**Severity, exactly.** FAIL only for the evidence-backed hard gates: search/retrieval bots blocked (`OAI-SearchBot, Claude-SearchBot, PerplexityBot, Bingbot, Googlebot`), a bot UA refused or served under half the page, `nosnippet / max-snippet:0 / noarchive / nocache / data-nosnippet` on an indexable page, AI-manipulation text, unparseable JSON-LD (G7). Everything else is WARN or INFO. Training bots (`GPTBot, ClaudeBot, Google-Extended`) are the owner's policy and never fail. **llms.txt absence never fails** (Google ignores it; no study shows a citation lift).

**Rules learned**
2. **Never invent a number, rating or review** to chase GEO. The only controlled study (KDD 2024) found citations, quotations and statistics helped; every figure must be true and linked. A rating in JSON-LD must be visible on the page.
- Claude models only for any call these tools make; `ai_visibility.py` makes no network call at all.

## The report

One Markdown file, bilingual headings in the house SRS shape — Arabic heading,
English beneath it. Save it through the normal filing route as a **Document**.

Full skeleton (summary, machine-checkable tables, site-hygiene tables, policy
text, security, accessibility pointer, MANUAL log, standards references) is in
`references/report-template.md` — open it when writing the report, once the
audit itself is done.

**Empty cells stay empty.** A blank OBSERVED column means nobody looked, and that
is information. Filling it with "n/a" to make the table tidy destroys the only
signal the report has about its own completeness.

---

## The README is a page too

Run `python scripts/readme_check.py README.md` (dead jump links, missing files, buried release notes). Then read the first screen as a
stranger: what it is, who it is for, what to do. Say what the tool does for the reader, not how it checks itself. Delete any claim
nobody measured ("in one minute", "posts people read"), and compare every count in every language with the source.
When a story or a tagline changes, search all its homes: page, README, meta and share text, FAQ data, `llms.txt`, 404, plugin manifest,
repository description, portfolio, profile, mirrors.

## References

The Group G scripts and every reference file, with what each holds and when to open it, are listed in [references/file-map.md](references/file-map.md); read it when you need one that no step above names. Before quoting a statute, directive, WCAG criterion or RFC in a client-facing report, open [references/standards.md](references/standards.md).

## The failures to avoid

Before writing the report, check it against the five failures that have already happened, in [references/groups.md](references/groups.md).

## No AI-slop fallback (standing rule, 2026-11-28)

Binding on every page, site or screen this skill produces or reviews:

1. **Content ships in the raw HTML.** Every route carries its real text, headings and links in the server response (static or prerendered), not only after JavaScript runs. Check: `curl -s <url>` with no JS shows the headline, body copy and nav links; a route that returns an empty shell fails.
2. **Nothing generated ships unaudited.** Generated copy and template visuals pass `nj-de-slop` in detect mode, then a line-by-line read, before publish. Fix every hit (em-dash chains, filler triads, "elevate / seamless / unlock", stock gradients, placeholder icons, lorem, generic hero art).
3. **Never fall back to generic.** When real content, data or an asset is missing, leave a visible TODO and report it; do not fill the gap with plausible boilerplate copy or stock template visuals.
