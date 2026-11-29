# Start here — how to use the QA Engineer knowledge base

> **Status:** current — reading guide for the whole knowledge base; every exam figure on the pages it points to is a verified entry.
> **Level:** Practice (all levels)   ·   **Last checked:** 2026-10-15

## 1. What this knowledge base is, and why you can trust it

This knowledge base is for one person: Nader, a fresh QA engineer who wants to be exam-ready for the ISTQB certifications and job-ready with the tools used in daily work. It has 32 pages for certifications and tools, five practice pages (this one and four more), a fact database and a set of rules of work.

You can trust the facts because of a process, not a promise.

1. **Every exam fact is a database entry first.** A version, release date, question count, pass mark, duration, chapter time or status comes from the official ISTQB page or syllabus PDF and is stored as an entry in `kb/qa.db` with its source and retrieval date.
2. **One agent writes, another verifies.** An entry becomes `verified` only when a different agent checks it against the source (`kb.py verify`). The database refuses self-verification.
3. **A page may state an exam fact only if the entry is verified,** and it cites the entry as `[KB#id]`. The gate `python scripts/check_pages.py` fails a page that cites a missing or unverified entry.
4. **Anything unconfirmed is written "not confirmed",** never guessed. If you see those words, the page is telling you the fact was not established.
5. **Case studies are labelled** "Illustrative scenario, not a real company". ISTQB sample-exam questions are linked, never copied; practice questions in the pages are original.

An example of the process at work: the CTFL v4.0 exam has 40 questions, 40 points, a passing score of 26 and lasts 60 minutes [KB#6] [KB#1859] [KB#8] [KB#10]. Candidates who are not native speakers of the exam language get 25 percent extra time [KB#1861]. Each of those numbers is its own verified entry, so a change on the ISTQB site can be traced to one row.

## 2. The folder layout

| Path | What it holds |
|---|---|
| `knowledge/01-foundation/` | The Foundation Level page (CTFL) |
| `knowledge/02-advanced/` | Advanced Level pages: Agile Tester, Test Automation Engineering, Test Management |
| `knowledge/03-specialist/` | Twelve specialist certifications |
| `knowledge/04-expert/` | Five Expert Level parts (Test Management and Improving the Test Process) |
| `knowledge/05-tools/` | Eleven tool pages |
| `knowledge/06-practice/` | This section: start here, pitfalls, mentor path, workflow, glossary |
| `kb/qa.db` | The fact database, queried with `scripts/kb.py` |
| `kb/rules/` | Rules of work, queried with `scripts/rules.py` |
| `research/` | The raw research notes and downloaded source text behind each page |

## 3. Reading order by level

Read in this order. The weeks are a suggestion; the "done when" test is what counts.

| Step | Read | Done when |
|---|---|---|
| 0. Orientation (day 1) | This page, then `glossary.md` skimmed once | You can find a term and a rule |
| 1. Foundation (weeks 1 to 8) | `01-foundation/ctfl.md`, then `pitfalls-compendium.md` sections 2 and 3, then `qa-workflow.md` | You can design tests with named coverage items and file a bug a developer can reproduce; ready to sit CTFL |
| 2. First tools (weeks 4 to 12, in parallel) | `05-tools/jira.md` (or `azure-devops.md`), `05-tools/github-actions.md` (Git sections), `05-tools/playwright.md`, `05-tools/postman.md` | One Playwright test and one API collection run from the command line |
| 3. Daily practice (months 3 to 12) | `mentor-path.md` stages 0 and 1; `02-advanced/ctal-at.md` if your team is agile; `03-specialist/ct-act.md` if you work with business analysts | A small suite in CI and a risk-based test plan |
| 4. Automation depth (years 1 to 3) | `02-advanced/ctal-tae.md`, `05-tools/selenium.md` and `cypress.md` for comparison, `03-specialist/ct-pt.md` with `k6.md` and `jmeter.md`, `ct-ste.md` with `owasp-zap.md`, `axe-accessibility.md`, `ct-qdo.md`, `ct-ai.md` and `ct-genai.md` as your product needs | A framework used by two people; one specialist certification |
| 5. Leadership (year 3 on) | `02-advanced/ctal-tm.md`, `03-specialist/ct-tas.md`, `ct-atlas.md`, then the Expert pages in `04-expert/` | A test strategy, an automation roadmap, or a release plan you led |

If you are preparing for one exam only, read that certification's page, the tool page it names, and `pitfalls-compendium.md` for the group that matches it.

## 4. The map of all pages

### 4.1 Certification pages

| Page | Certification | One-line purpose |
|---|---|---|
| `01-foundation/ctfl.md` | CTFL v4.0 | The entry point: vocabulary, the test process, test design techniques, test management |
| `02-advanced/ctal-at.md` | CTAL-AT v2.0 | Testing in agile teams: shift left, agile risk, metrics, exploratory testing |
| `02-advanced/ctal-tae.md` | CTAL-TAE v2.0 | Designing and running test automation: architecture, reporting, continuous improvement |
| `02-advanced/ctal-tm.md` | CTAL-TM v3.0 | Managing testing: risk, estimation, reporting, defects, teams, tools |
| `03-specialist/ct-act.md` | CT-AcT | Acceptance testing with business analysts and users |
| `03-specialist/ct-ai.md` | CT-AI v2.0 | Testing AI-based systems and machine-learning models |
| `03-specialist/ct-atlas.md` | CT-ATLaS v2.0 | Leading quality and testing in agile organisations at scale |
| `03-specialist/ct-aut.md` | CT-AuT v2.1.1 | Automotive software testing: standards and virtual environments |
| `03-specialist/ct-genai.md` | CT-GenAI v1.1 | Using generative AI in testing, safely |
| `03-specialist/ct-mbt.md` | CT-MBT v1.1 | Model-based testing |
| `03-specialist/ct-pt.md` | CT-PT 2018 | Performance testing |
| `03-specialist/ct-qdo.md` | CT-QDO v1.0 | Quality and testing in DevOps and CI/CD |
| `03-specialist/ct-sec.md` | CT-SEC 2016 | Advanced security testing (older syllabus) |
| `03-specialist/ct-ste.md` | CT-STE v1.0.1 | Security test engineering |
| `03-specialist/ct-tas.md` | CT-TAS v1.0 | Test automation strategy |
| `03-specialist/ct-ut.md` | CT-UT 2018 | Usability testing |
| `04-expert/ctel-tm-sm.md` | CTEL-TM-SM | Expert part 1: strategic test management |
| `04-expert/ctel-tm-otm.md` | CTEL-TM-OTM | Expert part 2: operational test management |
| `04-expert/ctel-tm-mtt.md` | CTEL-TM-MTT | Expert part 3: managing the test team |
| `04-expert/ctel-itp-atp.md` | CTEL-ITP-ATP | Expert part 1: assessing test processes |
| `04-expert/ctel-itp-itpi.md` | CTEL-ITP-ITPI | Expert part 2: implementing test process improvement |

Every certification page has the same ten sections: at a glance, who it is for, syllabus map, core concepts, step by step, case study, pitfalls, mentor notes, exam preparation and sources. The "at a glance" table gives the exam size and cites each figure.

### 4.2 Tool pages

| Page | Tool | Use it for |
|---|---|---|
| `05-tools/playwright.md` | Playwright | Modern web end-to-end and API tests |
| `05-tools/selenium.md` | Selenium WebDriver | Existing Selenium and Grid estates; multi-language teams |
| `05-tools/cypress.md` | Cypress | Front-end teams who want a runner inside the browser |
| `05-tools/postman.md` | Postman and Postman CLI | API testing and collection runs |
| `05-tools/k6.md` | Grafana k6 | Load tests written in JavaScript |
| `05-tools/jmeter.md` | Apache JMeter | Load tests with a GUI to build and a CLI to run |
| `05-tools/owasp-zap.md` | ZAP | Security scanning, baseline scans in CI |
| `05-tools/axe-accessibility.md` | axe-core and Lighthouse | Automated accessibility checks |
| `05-tools/github-actions.md` | Git and GitHub Actions | Source control and CI for tests |
| `05-tools/jira.md` | Jira, Xray, Zephyr Scale | Work items, test management and reporting |
| `05-tools/azure-devops.md` | Azure DevOps | Boards, Test Plans, Pipelines |

Every tool page records the version it was checked against and has the same sections: what it is, setup, step-by-step guide, core features, best practices, integration, pitfalls, mentor notes and a case study.

### 4.3 Practice pages (this section)

| Page | What it gives you |
|---|---|
| `00-start-here.md` | This guide |
| `pitfalls-compendium.md` | About 100 pitfalls from every page, grouped, with how to avoid each and the rule that prevents it |
| `mentor-path.md` | A learning path from fresh engineer to automation lead or test team leader, with certification order, weekly exercises, a bug-report guide and an estimation guide |
| `qa-workflow.md` | The QA workflow in eight stages with diagrams, tool mapping, and Definition of Ready and Done for testing |
| `glossary.md` | 112 terms across the certifications |

## 5. The rules of work

The rules in `kb/rules/` turn verified facts into instructions. There are 80 rules in eight packs: `design`, `automation`, `defects`, `management`, `aitesting`, `perfsec`, `ci` and `cross`. Each rule has a one-sentence instruction, the situation it applies to (When), the verified entries it rests on (Because), a strength (binding or advisory), a decay (evergreen, or volatile with a recheck date) and tags.

```text
python scripts/rules.py list --pack automation          # all automation rules
python scripts/rules.py get R-AUTOMATION-005            # one rule in full
python scripts/rules.py for --task "write a Playwright login test"   # rules that fit a task
python scripts/rules.py check                           # confirms every Because entry is verified
```

**Binding** means follow it unless you can name the reason. **Advisory** means a good default. **Volatile** rules depend on a tool or a certification status that changes; each carries a date after which it must be rechecked, and `rules.py check` fails once that date has passed, so stale advice cannot sit unnoticed.

## 6. How to look something up

- **A fact about an exam:** open the certification page and read its "at a glance" table, or query the database: `python scripts/kb.py query --sector specialist --topic ct-genai --status verified`.
- **Where a number came from:** find the `[KB#id]` on the page, then `python scripts/kb.py query --full` filtered to that sector, or read the page's Sources section.
- **What to do in a situation:** use `python scripts/rules.py for --task "..."` first, then read the pitfalls row for the same topic.
- **A word you do not know:** `glossary.md`; the authority is the ISTQB glossary at https://glossary.istqb.org/.
- **Is a certification still current?** Read the Status box at the top of its page; it states current, retired or renamed with the source. Always confirm on the official ISTQB page before you book an exam, because statuses change (rule `R-CROSS-001`).

## 7. What this knowledge base does not claim

- It does not replace the official syllabus. Study the syllabus PDF for the certification you take; the pages tell you what is in it and how to practise it.
- It does not contain ISTQB sample-exam questions. Each certification page links the official sample exams; use them as your timed practice [KB#26].
- It does not promise that a tool page stays current. Each tool page names the version and date it was checked against; check the vendor's page again before you rely on a command (rule `R-CROSS-006`).
- Facts marked "not confirmed" are open questions, not errors. If you resolve one, add it to the database through `kb.py` so the next reader benefits.

## 8. Sources

1. ISTQB certification pages: https://istqb.org/certifications/ — retrieved 2026-10-15 — KB entries 1 to 26 and the entries cited on each certification page.
2. ISTQB glossary: https://glossary.istqb.org/
3. The scripts `scripts/kb.py`, `scripts/check_pages.py` and `scripts/rules.py` of this repository, and `CLAUDE.md` (the accuracy gate).
4. The knowledge pages and rule packs listed in section 4.
