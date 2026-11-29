# ZAP (formerly OWASP ZAP) — 2.17.0

> **Status:** current — the latest non-prerelease ZAP release is 2.17.0, published 2025-12-15 [KB#547][KB#548]. **Name mismatch to know:** the tool you may call "OWASP ZAP" is now "ZAP by Checkmarx": an independent Open Source project controlled by the ZAP Core Team and supported by Checkmarx [KB#544]. ZAP was taken out of OWASP in September 2023 to obtain enough funding to keep maintaining the software; the team says it still supports OWASP [KB#545]. Use "ZAP" in new documents. Licence Apache-2.0 [KB#595][KB#597].
> **Level:** Tool (dynamic application security testing, DAST)   ·   **Last checked:** 2026-10-16 against zaproxy.org (entries re-verified with quotes the same day; the scans on this page were run in Docker on 2026-10-16)

## 1. What it is and when to use it

ZAP is a free web security scanner. It sits between you and a web application as a proxy (or is pointed at a URL or API definition), discovers pages, and looks for vulnerabilities by examining traffic (passive scanning) and by sending crafted requests (active scanning). It finds classes of issue such as missing security headers, cookie flaws, injection and cross-site scripting.

**Use ZAP when** you want a security baseline check in your pipeline on every deployment, or a QA engineer's first pass at security testing before a penetration tester is engaged. The baseline scan is documented as intended for CI/CD, even against production sites, because it performs no active attacks [KB#556].

**Know its limits.** The ZAP guide "ZAPping the OWASP Top 10 (2021)" maps each Top Ten 2021 category to ZAP components and to scan rules tagged `OWASP_2021_A01` onwards, and states that no fully automated tool can test all Top Ten risks [KB#588]. ZAP finds many things; it does not replace manual security review or a penetration test.

**Legal point.** Only scan systems you are authorised to test. The Automation Framework's own comment for the active scan says it actively attacks the target and should only be used with permission [KB#567]. A standalone legal statement was not found on the docs pages checked (not confirmed), so get written permission from the system owner first. Never run the full or active scan against production without agreement.

| Need | Tool |
|---|---|
| Security baseline in CI, no attacks | ZAP baseline scan [KB#556] |
| Deep scan of a staging web app | ZAP full scan [KB#560] |
| Scan an API from its OpenAPI file | ZAP API scan [KB#561] |
| Functional/UI testing | Playwright, Selenium, Cypress (other pages) |
| Accessibility | axe-core, Lighthouse (axe page) |

## 2. Setup

**Version checked:** ZAP 2.17.0 [KB#548].

**Windows desktop.** The Windows and Linux versions require Java 17 or higher to run; the macOS version bundles Java 17 [KB#549]. Run the downloaded installer, accept the licence agreement, choose "Standard" or "Custom" installation, then click "Finish" [KB#551]. The Windows 64-bit installer is about 244 MB, and the download page states that ZAP releases are currently unsigned, so Windows shows an "isn't commonly downloaded" warning [KB#550] (check the file hash from the release page before accepting a warning).

**Docker (preferred for CI).** The stable image is `ghcr.io/zaproxy/zaproxy:stable` or `zaproxy/zap-stable`; the bare image `zaproxy/zap-bare` is described as minimal, ideal for CI [KB#552]. The images are on Docker Hub and GitHub Container Registry and are interchangeable; the weekly image is typically updated every Monday with the latest core and add-on changes [KB#553]. The exact names and registries of the weekly and nightly tags were not confirmed for this page (read the Docker about page before you pin one). Use `stable` for repeatable CI.

```powershell
docker pull ghcr.io/zaproxy/zaproxy:stable
```

**CI.** Docker plus a target URL is all a pipeline needs; or use the GitHub Action (section 6).

## 3. Step-by-step guide

**Goal:** run a baseline scan against a demo site, read the result, tune the rules, and make it a pipeline gate. The target is `https://demo.playwright.dev/todomvc/`, the public TodoMVC demo that Playwright publishes for testing; for your own systems, scan only sites you are authorised to scan.

**Step 1. Run the baseline scan.** The documented command, with the target changed [KB#556]:

```bash
docker run -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://demo.playwright.dev/todomvc/
```

The baseline scan runs the spider against the target for 1 minute by default, then waits for passive scanning to complete, and performs no active attacks [KB#556].

**Step 2. Save reports.** Mount a folder and pass the report flags: `-r` HTML, `-w` Markdown, `-x` XML, `-J` JSON; `-m` sets spider minutes (default 1) and `-T` sets the maximum minutes to wait for ZAP to start and the passive scan [KB#559]. Docs form (Linux/macOS; on Windows the mount syntax is on the ZAP Docker page):

```bash
docker run -v $(pwd):/zap/wrk/:rw -t ghcr.io/zaproxy/zaproxy:stable \
  zap-baseline.py -t https://demo.playwright.dev/todomvc/ -r baseline.html -J baseline.json -m 3
```

**Step 3. Read the console summary.** The sample run on the demo site ended with a line of the form `FAIL-NEW: 0  FAIL-INPROG: 0  WARN-NEW: 7  WARN-INPROG: 0  INFO: 0  IGNORE: 0  PASS: 59`; the WARN and PASS counts changed between runs because the spider reached different URLs, so judge the FAIL count and the rule names, not the totals. The WARN rules named there were missing anti-clickjacking, `X-Content-Type-Options` and Content Security Policy headers. By default the baseline script reports every alert as WARN [KB#557].

**Step 4. Triage.** For each WARN, decide: real issue (file a bug), accepted risk (IGNORE with a written reason), or must-fix (FAIL). Open `baseline.html`; each alert shows a risk of Informational, Low, Medium or High [KB#580] (for example Directory Browsing is Medium, Private IP Disclosure is Low), a type (Active or Passive) and CWE/WASC identifiers [KB#583].

**Step 5. Tune with a config file.** Generate a default config with `-g gen.conf`, then edit it; a file given with `-c` (or `-u` for a URL) can change rules to INFO, IGNORE or FAIL [KB#557]. In the generated file a line holds the rule id, the action and the rule name separated by tabs, for example `10021`, `WARN`, `(X-Content-Type-Options Header Missing)`; change `WARN` to `FAIL` for a rule you will not tolerate, or `IGNORE` for a documented false positive. In the sample run, setting rule 10021 to `FAIL` made the summary start with `FAIL-NEW: 1` and the exit code 1.

**Step 6. Use the exit code.** `zap-baseline.py` exits 0 on success, 1 when at least one FAIL, 2 when at least one WARN and no FAILs, and 3 for any other failure [KB#558]. In CI, treat 1 as failing the build and decide whether 2 should fail it (many teams start by tolerating 2, then tighten).

**Step 7. File bugs.** Raise one bug per distinct issue, with the URL, the alert name, the evidence ZAP captured, the risk, and a reference to the relevant OWASP Top 10 category (see 4.6).

## 4. Core features with examples

### 4.1 Scan types
| Script | What it does | Source |
|---|---|---|
| `zap-baseline.py` | Spider (default 1 minute), then passive scan; no active attacks [KB#556] | |
| `zap-full-scan.py` | Spider (no time limit by default), optional modern spider, then a full active scan; performs real attacks and can run for a long time [KB#560] | |
| `zap-api-scan.py -t <target> -f openapi\|soap\|graphql` | Imports an API definition and runs an active scan tuned for APIs; the docs state it does not look for things like XSS [KB#561] | |

The API scan's `-S` safe mode skips the active scan and performs a baseline scan instead; its exit codes match baseline [KB#562]. This example imports the public Swagger Petstore definition, which exists for testing, in safe mode:

```bash
docker run -v $(pwd):/zap/wrk/:rw -t ghcr.io/zaproxy/zaproxy:stable \
  zap-api-scan.py -t https://petstore.swagger.io/v2/swagger.json -f openapi -S -r api.html
```

(The `-f openapi` and `-t` option forms are from the API scan docs [KB#561]; the `-r` report flag is the same as the baseline [KB#559]. The sample run ended with exit code 2, that is WARN and no FAIL.)

### 4.2 Spiders
The traditional spider starts from seed URLs, fetches each resource, identifies hyperlinks and recursively adds new resources to visit [KB#563]. The AJAX Spider add-on integrates the Crawljax crawler; the docs say it is no longer the recommended option for modern web apps and recommend the Client Spider instead [KB#564]. For a single-page app, a traditional spider finds little: use the client/modern spider options.

### 4.3 Passive and active scanning
By default ZAP passively scans all messages (HTTP, WebSocket) sent to the application; passive scanning does not change the messages and is safe [KB#565]. Active scan rules send attack strings to the target and examine the responses; for example the Code Injection rule submits PHP and ASP attack strings as values for URL parameters [KB#566]. That is why the active scan needs permission and a disposable test environment.

### 4.4 Contexts and authentication
A context is a set of regular expressions applied to all URLs in the Sites Tree; the regexes must match the whole URL, and the docs recommend one context per web application under test [KB#568]. Authentication methods available for a context in the Automation Framework are manual, http, form, json, script, autodetect, browser and client [KB#569]. Use a dedicated test user, never an administrator account, and exclude logout and delete URLs through `excludePaths` so the scan does not log itself out or delete data.

### 4.5 Automation Framework (YAML plans)
The plan's top-level `env` element is mandatory and holds a mandatory list of one or more contexts, each with a `name` and a list of `urls` [KB#570]; `includePaths` and `excludePaths` are optional context fields. The `exitStatus` job sets exit codes from the results: `errorLevel` and `warnLevel` take Informational, Low, Medium or High; defaults are `okExitValue` 0, `errorExitValue` 1 and `warnExitValue` 2 [KB#575]. The `requestor` job sends a list of requests (url, name, method defaulting to GET, httpVersion defaulting to HTTP/1.1), for example for authenticated requests [KB#577].

```yaml
env:
  contexts:
    - name: todomvc
      urls:
        - https://demo.playwright.dev/todomvc/
jobs:
  - type: spider
  - type: passiveScan-wait
  # - type: activeScan        # attacks the target: own staging, written permission only [KB#567]
  - type: exitStatus
    parameters:
      errorLevel: High
      warnLevel: Medium
```

The `spider` and `passiveScan-wait` jobs' parameters were not confirmed from the fetched pages (the plan above uses their defaults), so check the job pages before relying on them. The sample run found 97 URLs, ended with the warning "An alert has been raised with a risk of at least: Medium" and the exit code 2. Save it as `zap.yaml` and run a plan in Docker with [KB#573]:

```bash
docker run -v $(pwd):/zap/wrk/:rw -t zaproxy/zap-stable zap.sh -cmd -autorun /zap/wrk/zap.yaml
```

### 4.6 Relation to the OWASP Top 10
ZAP rules carry tags that map to Top Ten categories (`OWASP_2021_A01` onwards) [KB#588]. When you report, quote the category so developers and auditors recognise it. Do not claim "ZAP clean" means "Top Ten safe": the guide itself says no fully automated tool can test all Top Ten risks [KB#588].

### 4.7 The HUD
The HUD brings ZAP's information and functions into the browser; it is disabled by default in daemon mode because many people use daemon mode for automated testing, and works in both desktop and daemon modes [KB#585]. It is a good way to explore a site manually while ZAP records passively.

### 4.8 Reports
Baseline/full/API reports: `-r`, `-w`, `-x`, `-J` [KB#559]. The ZAP reports include a "Risk and Confidence HTML" report and an "Alert Counts by Risk and Confidence" section [KB#593]. The definitions of the High/Medium/Low confidence levels were not found in the fetched text (not confirmed): do not explain confidence beyond "ZAP's own certainty that the alert is real".

## 5. Best practices

1. **Get written authorisation** and scan a test environment [KB#567].
2. **Baseline on every build, full scan nightly or per release** on staging [KB#556][KB#560].
3. **Use one context per application and a dedicated test user** [KB#568].
4. **Exclude destructive URLs** (logout, delete, payment).
5. **Tune, do not silence.** Move rules to IGNORE only with a written reason [KB#557].
6. **Fail on risk, not on noise:** set FAIL for chosen rules and use exit codes [KB#558].
7. **Pin the image** (`stable` tag at a known date or a version tag) so results are comparable [KB#552].
8. **Store reports as build artefacts** [KB#559].
9. **Pair with manual review;** record which Top Ten categories are covered by the scan and which need a human [KB#588].

## 6. Integration

**GitHub Action.** The `zaproxy/action-baseline` action runs the baseline scan against a target and maintains an issue in the GitHub repository; its inputs include `target`, `docker_name`, `cmd_options`, `allow_issue_writing` and `fail_action` [KB#590]. Its licence is Apache-2.0 [KB#600].

```yaml
name: zap-baseline
on:
  workflow_dispatch:
  schedule:
    - cron: '0 3 * * *'
jobs:
  zap:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - name: ZAP baseline
        uses: zaproxy/action-baseline@v0.15.0
        with:
          target: 'https://demo.playwright.dev/todomvc/'
          docker_name: 'ghcr.io/zaproxy/zaproxy:stable'
          cmd_options: '-a'
```

Point `target` at your own staging site once you have permission. The pin `v0.15.0` is the version in the action's README example and was not checked against the latest tag: confirm before use. Alternatively run the Docker command from Step 1 in a plain `run:` step and upload the report with `actions/upload-artifact` (GitHub Actions page [KB#955]).

**Azure Pipelines.** Run the Docker baseline in a `script:` step; publish `baseline.html` as a pipeline artifact (Azure DevOps page).

**Jira.** File each confirmed finding as a Bug with the ZAP alert name, URL, risk and Top Ten tag; link to the story under test.

**Reporting.** HTML for people, JSON/XML for tools [KB#559].

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Scanning without permission | Eagerness | Written authorisation [KB#567] | A security incident ticket |
| Full scan against production | Confusing baseline and full scan | Baseline only on production [KB#556][KB#560] | Data created or changed by the scan |
| Scan logs itself out or deletes data | No exclusions | Exclude logout/delete paths [KB#570] | Spider finds few pages after login |
| "Green" because the spider found nothing | SPA not crawled | Client/modern spider [KB#564] | Very few URLs in the report |
| Reading WARN as FAIL (or the reverse) | Defaults [KB#557] | Know exit codes [KB#558] | Pipeline always red or never red |
| Ignoring everything to get green | Noise fatigue | IGNORE with reasons; review monthly | Growing ignore list |
| Claiming Top Ten coverage | Marketing wording | Say what was tested [KB#588] | Audit questions |
| Unsigned installer warning ignored | Habit [KB#550] | Verify the checksum on the release page [KB#548] | Installer from a mirror |
| Outdated name in documents | Old habit | "ZAP (by Checkmarx)" [KB#544][KB#545] | Mismatched search results |

## 8. Mentor notes

**Learn first:** the difference between passive and active testing, why permission matters, and what the baseline scan does and does not do [KB#556][KB#565][KB#566].

**Practise this week:** Day 1 install ZAP or pull the Docker image [KB#552]. Day 2 run the baseline on a practice site you are allowed to scan, such as the TodoMVC demo of section 3. Day 3 read every WARN and classify it. Day 4 make a config that fails on one rule [KB#557][KB#558]. Day 5 run it in CI and attach the HTML report.

**A mistake juniors make:** running a full active scan on a shared test environment during working hours and flooding it with junk data. Agree a window and a clean-up.

**How to show the skill at work:** show the team a security-headers finding fixed in one afternoon because the baseline caught it, with the report attached to the pull request. Be careful with wording: "ZAP baseline found no issues" is a statement about the baseline only.

## 9. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A public-facing booking portal is deployed weekly. Security testing happens once a year by an external firm.

**Problem.** Between yearly tests, missing headers and cookie flags reach production repeatedly.

**What was applied.** The QA engineer added a ZAP baseline scan on the staging deployment after every release [KB#556], with a config that set FAIL for missing cookie flags and security headers [KB#557], used exit codes as the gate [KB#558], and stored the HTML report [KB#559]. A full scan ran monthly on a copy of staging, with permission [KB#560][KB#567]. Findings were tagged with Top Ten categories [KB#588].

**Measurable outcome (scenario figures).** Header and cookie findings reaching production dropped from nine in a quarter to one; the yearly external test report had fewer repeated findings.

**Lesson.** A cheap, repeatable baseline moves the easy security defects to the build, where they cost minutes, not weeks.

## 10. Do it yourself

Three tasks against public demo targets built for testing: `https://demo.playwright.dev/todomvc/` and the Swagger Petstore definition `https://petstore.swagger.io/v2/swagger.json`. They use Docker (section 2) and only passive checks; never point these commands at a site you may not scan. Work in an empty folder. Each task has one done-test: run the command; it must print what is expected. No steps are given.

### Task 1: A baseline scan with a JSON report

Run the baseline scan against the TodoMVC demo and write a JSON report named `task1.json` into your folder.

Done when:

```powershell
docker run --rm -v "${PWD}:/zap/wrk/:rw" -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://demo.playwright.dev/todomvc/ -J task1.json
"exit $LASTEXITCODE"
```

Expected: the summary line starts with `FAIL-NEW: 0`, the file `task1.json` exists, and the exit code printed is 2, because the scan reports WARN alerts and no FAIL [KB#558].

### Task 2: Turn one rule into a failure

Make the baseline scan fail on one rule: generate a rule file with `-g`, change the action of rule 10021 (X-Content-Type-Options Header Missing) from `WARN` to `FAIL`, and call it `task2.conf`. Run the same scan with that file.

Done when:

```powershell
docker run --rm -v "${PWD}:/zap/wrk/:rw" -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t https://demo.playwright.dev/todomvc/ -c task2.conf
"exit $LASTEXITCODE"
```

Expected: the output has the line `FAIL-NEW: X-Content-Type-Options Header Missing [10021]`, the summary starts with `FAIL-NEW: 1`, and the exit code printed is 1 [KB#558].

### Task 3: An API scan in safe mode

Scan the Petstore OpenAPI definition with the API scan in safe mode, which runs a baseline instead of an active attack, and save the HTML report as `task3.html`.

Done when:

```powershell
docker run --rm -v "${PWD}:/zap/wrk/:rw" -t ghcr.io/zaproxy/zaproxy:stable zap-api-scan.py -t https://petstore.swagger.io/v2/swagger.json -f openapi -S -r task3.html
"exit $LASTEXITCODE"
```

Expected: the summary starts with `FAIL-NEW: 0`, the file `task3.html` exists, and the exit code printed is 2 [KB#562].

## 11. Check yourself

Three questions in `practice/owasp-zap.md` test the tasks: Q-owasp-zap-01 (objective TASK-1), Q-owasp-zap-02 (objective TASK-2) and Q-owasp-zap-03 (objective TASK-3). Seven more questions in the same bank cover sections 2 to 6. Answer them closed-book; the key and the reasons are in `practice/owasp-zap.key.md`.

## 12. Sources

1. zaproxy docs: ZAP ownership — https://www.zaproxy.org/docs/zap-ownership/ — retrieved 2026-10-15 — [KB#544][KB#545]
2. zaproxy GitHub: latest release API — https://api.github.com/repos/zaproxy/zaproxy/releases/latest — retrieved 2026-10-15 — [KB#547]
3. zaproxy docs: download page — https://www.zaproxy.org/download/ — retrieved 2026-10-15 — [KB#548][KB#549][KB#550][KB#551][KB#552]
4. zaproxy docs: Docker about — https://www.zaproxy.org/docs/docker/about/ — retrieved 2026-10-15 — [KB#553][KB#573]
5. zaproxy docs: Docker baseline scan — https://www.zaproxy.org/docs/docker/baseline-scan/ — retrieved 2026-10-15 — [KB#556][KB#557][KB#558][KB#559]
6. zaproxy docs: Docker full scan — https://www.zaproxy.org/docs/docker/full-scan/ — retrieved 2026-10-15 — [KB#560]
7. zaproxy docs: Docker API scan — https://www.zaproxy.org/docs/docker/api-scan/ — retrieved 2026-10-15 — [KB#561][KB#562]
8. zaproxy docs: Spider add-on — https://www.zaproxy.org/docs/desktop/addons/spider/ — retrieved 2026-10-15 — [KB#563]
9. zaproxy docs: AJAX Spider add-on — https://www.zaproxy.org/docs/desktop/addons/ajax-spider/ — retrieved 2026-10-15 — [KB#564]
10. zaproxy docs: Passive Scanner add-on — https://www.zaproxy.org/docs/desktop/addons/passive-scanner/ — retrieved 2026-10-15 — [KB#565]
11. zaproxy docs: Active Scan Rules add-on — https://www.zaproxy.org/docs/desktop/addons/active-scan-rules/ — retrieved 2026-10-15 — [KB#566]
12. zaproxy docs: Automation Framework activeScan job — https://www.zaproxy.org/docs/desktop/addons/automation-framework/job-ascan/ — retrieved 2026-10-15 — [KB#567]
13. zaproxy docs: Contexts — https://www.zaproxy.org/docs/desktop/start/features/contexts/ — retrieved 2026-10-15 — [KB#568]
14. zaproxy docs: Automation Framework environment — https://www.zaproxy.org/docs/desktop/addons/automation-framework/environment/ — retrieved 2026-10-15 — [KB#569][KB#570]
15. zaproxy docs: Automation Framework exitStatus job — https://www.zaproxy.org/docs/desktop/addons/automation-framework/job-exitstatus/ — retrieved 2026-10-15 — [KB#575]
16. zaproxy docs: Automation Framework requestor job — https://www.zaproxy.org/docs/desktop/addons/automation-framework/job-requestor/ — retrieved 2026-10-15 — [KB#577]
17. zaproxy docs: Alert details (risk levels) — https://www.zaproxy.org/docs/alerts/ — retrieved 2026-10-15 — [KB#580][KB#583]
18. zaproxy docs: HUD add-on — https://www.zaproxy.org/docs/desktop/addons/hud/ — retrieved 2026-10-15 — [KB#585]
19. zaproxy docs: ZAPping the Top 10 2021 — https://www.zaproxy.org/docs/guides/zapping-the-top-10-2021 — retrieved 2026-10-15 — [KB#588]
20. zaproxy GitHub: action-baseline README — https://api.github.com/repos/zaproxy/action-baseline/contents/README.md — retrieved 2026-10-15 — [KB#590]
21. zaproxy docs: Report risk and confidence — https://www.zaproxy.org/docs/desktop/addons/report-generation/report-risk-confidence/ — retrieved 2026-10-15 — [KB#593]
22. zaproxy GitHub: repo metadata (license) — https://api.github.com/repos/zaproxy/zaproxy — retrieved 2026-10-15 — [KB#595]
23. zaproxy GitHub: LICENSE — https://github.com/zaproxy/zaproxy/blob/main/LICENSE — retrieved 2026-10-15 — [KB#597]
24. zaproxy/action-baseline GitHub: repo metadata (license) — https://api.github.com/repos/zaproxy/action-baseline — retrieved 2026-10-15 — [KB#600]
25. actions/upload-artifact README — https://github.com/actions/upload-artifact — retrieved 2026-10-15 — [KB#955]

Not confirmed: confidence-level definitions; a standalone authorised-testing/legal statement; the Automation Framework spider, passive-scan-wait and report job parameters; the latest tag of `zaproxy/action-baseline`. Research checkpoint: `research/owasp-zap.md`.
