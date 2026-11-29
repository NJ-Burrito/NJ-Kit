# Pitfalls compendium — the mistakes every certification and tool page warns about

> **Status:** current — built from the "Common pitfalls" section of the 32 certification and tool pages, de-duplicated, with the binding rules in `kb/rules/` that prevent each one.
> **Level:** Practice (all levels)   ·   **Last checked:** 2026-10-15

## 1. How to use this page

A pitfall is a mistake that looks reasonable at the time. Each row below gives four things: **why** people make it, **how to avoid** it, the **early sign** you can spot before the damage, and where it comes from. Read the group for the work you are doing this week and keep the early signs in mind during reviews.

Two kinds of statement appear here, and they are not equal.

- A pitfall with a `[KB#id]` rests on a verified knowledge-base entry from an official syllabus or vendor document. The id lets you open the exact fact.
- A pitfall with no id is a practice judgement taken from the phase-1 page tables. It is useful advice, but it is not an exam fact and is not a verified entry. Treat it as "good practice", and do not quote it in an exam answer.

The last column names the page(s) the pitfall was collected from, and the rule id (for example `R-AUTOMATION-005`) that turns it into a binding or advisory rule. Look a rule up with `python scripts/rules.py get R-AUTOMATION-005`.

The seven groups are: process, design, automation, management, AI, performance and security, and tools. A pitfall that appears on several pages is listed once, with all its pages.

## 2. Process pitfalls (how testing is organised)

| Pitfall | Why it happens | How to avoid | Early warning sign | Comes from · rule |
|---|---|---|---|---|
| Confusing confirmation and regression testing | Both run after a fix | Confirmation re-runs the failed test or reproduction steps; regression checks for adverse effects elsewhere. Do both before closing [KB#990] | A defect is closed after retesting only the fixed screen | ctfl, ct-ste · R-DEFECTS-004 |
| Confusing severity and priority | Both sound like "how bad" | Severity is impact on stakeholders; priority to fix is the order of work. Fill both fields [KB#995] | Every defect is "critical / urgent" | ctfl, ct-ut · R-DEFECTS-002 |
| Testing too late | Usability, performance and security are treated as polish | Review prototypes, run static reviews and early dynamic tests, and put performance tests in early iterations [KB#1053] | No time is left to fix findings | ct-ut, ct-pt, ctfl · R-PERFSEC-006, R-DESIGN-012 |
| Vague or solution-shaped acceptance criteria | Written quickly, often by developers | Make each criterion true or false with a number, ask "what" not "how" [KB#998] | You cannot say what a failing result looks like | ct-act · R-DESIGN-011 |
| Gherkin tied to UI elements | Scenarios are copied from recorded scripts | Write user actions and outcomes, not button names | Scenarios break on every redesign | ct-act, ctal-tae · R-DESIGN-011 |
| Testers and analysts work in silos | Separate teams and timelines | Joint refinement and review of models and criteria | Surprises at the demo | ct-act, ctal-at |
| Ignoring non-functional criteria | Business talks only features | Add a quality-in-use checklist to every refinement | The first complaints are about speed or access | ct-act |
| Reviewing people instead of work products | Reviews feel personal | Objectives concern the work product, never the participants | Authors skip review meetings | ctfl |
| Exploratory testing without a charter or notes | "Unscripted" is mistaken for "undocumented" | Charter, timebox, session sheet, debrief [KB#981] | Nobody can reproduce a defect found "while exploring" | ctal-at, ctfl · R-DESIGN-007 |
| Skipping confirmation and regression for security fixes | Time pressure | Make both part of the mitigation task | A fix is deployed without a retest | ct-ste · R-DEFECTS-004 |
| Unclear purpose of a usability test | "We just want to see if it is usable" | A written plan approved by stakeholders; tasks that need an outcome | Stakeholders argue about findings afterwards | ct-ut |
| Moderator too active in a usability session | Wanting to help the participant | Script the briefing, stay quiet, guide only when stuck, keep 5 to 10 minutes for a post-session interview | The participant keeps looking at you | ct-ut |

## 3. Design pitfalls (how tests and models are designed)

| Pitfall | Why it happens | How to avoid | Early warning sign | Comes from · rule |
|---|---|---|---|---|
| Treating 100 percent statement coverage as "fully tested" | A percentage feels like proof | Branch coverage subsumes statement coverage, and neither shows omitted code [KB#980] | A report quotes only a percentage with no tests behind it | ctfl · R-DESIGN-006 |
| Test cases with no stated coverage item | Test cases feel productive | Name the partition, boundary, column or transition each case covers [KB#976] [KB#978] | Nobody can say what is not covered | ctfl · R-DESIGN-001 |
| Skipping invalid partitions | The specification describes only valid input | Add invalid partitions; coverage counts them [KB#976] | The test list has only successful paths | ctfl · R-DESIGN-002 |
| Boundary analysis on unordered data | The technique is learned as a recipe | Use it on ordered partitions (numbers, dates, lengths) and say 2-value or 3-value [KB#977] | "Boundaries" of a country dropdown | ctfl · R-DESIGN-003 |
| Computing MC/DC by guessing | Truth tables look tedious | Enumerate the combinations and find the independence pairs | The coverage tool shows less than 100 percent | ct-aut |
| Treating one ASIL as a product-wide label | Simplification | Read the integrity level per safety goal and requirement | One test plan for everything | ct-aut |
| Non-atomic requirements | Many authors | Review for "singular" and split | One test covers several statements | ct-aut |
| One giant model of everything | Wanting a single source of truth | Two focused models, for example a state machine to verify and a workflow to validate [KB#346] | Nobody can review the diagram on one page | ct-mbt |
| Reusing the design model unchanged as the test model | Saves time | Write an independent test model; reuse gives verification only [KB#346] | Model-based testing finds nothing the developers did not expect | ct-mbt |
| All-paths criterion on loops | "More coverage is better" | Choose state, transition or transition-pair coverage instead of all paths | The generator runs for hours or emits thousands of tests | ct-mbt |
| Model-based testing with no guidelines or configuration management | Models seen as drawings | Short modelling guidelines; version models, criteria, tests and adapter together [KB#353] | You cannot say which model version produced which tests | ct-mbt |
| Models containing everything | Wanting to be complete | Model only what you test; use sub-processes | Diagrams nobody reviews | ct-act |

## 4. Automation pitfalls

| Pitfall | Why it happens | How to avoid | Early warning sign | Comes from · rule |
|---|---|---|---|---|
| Automating through the UI only | The UI is what testers see | Many small tests at lower levels, a few end-to-end journeys [KB#989] | The suite takes hours and breaks on every redesign | ctal-tae, ct-tas, ctal-at · R-AUTOMATION-001 |
| Aiming at 100 percent automation | Slogan-driven goals | Automation cannot cover all manual tests; prioritise by risk [KB#1047] | Targets are stated as a percentage of manual cases | ct-tas, ctel-itp-atp · R-AUTOMATION-003 |
| Ignoring the payback point | Enthusiasm | Estimate effort and cost-benefit before starting [KB#997] [KB#1023] | Nobody can state the expected payback | ct-tas · R-AUTOMATION-002 |
| Skipping the pilot | Pressure to scale | A scoped pilot with early CI integration, judged afterwards [KB#1027] | Scale-up finds firewall and resource problems late | ctal-tae · R-AUTOMATION-004 |
| Hard-coded waits | "It works with five seconds" | Poll or subscribe, with a timeout [KB#1029]; web-first assertions in Playwright [KB#126] | Random failures that pass on rerun | ctal-tae, playwright, cypress, selenium · R-AUTOMATION-005 |
| Mixing implicit and explicit waits (Selenium) | Both seem helpful | Keep the implicit wait at 0 [KB#380] [KB#382] | Waits longer than the timeout you set | selenium · R-AUTOMATION-006 |
| Locators repeated in every script | Copy and paste is fast | One page object per page; role and test-id locators [KB#1035] [KB#124] | A UI change breaks dozens of scripts | ctal-tae, playwright, selenium · R-AUTOMATION-008 |
| Counting infrastructure failures as product bugs | No "automation failure" status | Classify by cause and check the SUT logs for an outage [KB#1037] [KB#1039] | Mass failure at one timestamp | ctal-tae · R-AUTOMATION-013 |
| Many failures from one defect | Redundant tests and shared fixtures | Track the ratio of failures to defects and remove overlap [KB#540] | One bug fails 30 tests | ct-tas |
| Retries hide flakiness | Teams raise the retry count until red turns green | Set retries on purpose, move unreliable tests out and analyse them [KB#1040] | A rising count of "flaky" in the report | playwright, ctal-tae · R-AUTOMATION-012 |
| Shared login state mutated by tests | One stored session reused for tests that change the account | Per-group storage state or a separate user per project [KB#136]; keep test isolation on [KB#281] | Order-dependent failures | playwright, cypress · R-AUTOMATION-010 |
| Plaintext secrets in scripts or committed auth files | Convenience | Scan automation code statically, read secrets from a vault, ignore auth files [KB#1043] [KB#940] | Passwords in version control | ctal-tae, playwright · R-AUTOMATION-014 |
| Hard-coded URLs and data | Speed | Parameterise environment and credentials [KB#1042] | Scripts break in pre-production | ct-tas, ctal-tae · R-AUTOMATION-015 |
| Automation treated as throw-away scripts | Seen as scripts, not software | Version control, tests, release notes and a deployment procedure for the framework [KB#542] | Nobody can deploy the framework to a new environment | ct-tas |
| Automating unstable features, or converting broken manual tests | Pressure to show automation | Automate stable, repeatable, risky checks first; make sure the manual test works first [KB#543] | The automated test fails on day one; maintenance exceeds authoring | ctal-at, ct-tas |
| Never refactoring the suite | Always another feature to cover | A regular health review with histograms; budget for maintenance [KB#1045] | Maintenance hours exceed authoring hours | ctal-tae |
| Using BDD only as a writing style | Tools make it look easy | Involve business and developers; keep steps simple | Business never reads the feature files | ctal-tae |
| `test.only` committed | A debugging leftover | `forbidOnly` in CI | A green run with one test | playwright |

## 5. Management pitfalls

| Pitfall | Why it happens | How to avoid | Early warning sign | Comes from · rule |
|---|---|---|---|---|
| Risk treated as a one-off list | The risk workshop happens only at kick-off | Make risk analysis iterative and monitor it every report cycle [KB#1006] [KB#1007] | New features appear that nobody risk-assessed | ctal-tm · R-MANAGEMENT-001 |
| Rating risks without shared scales | No agreement on the meaning of "high" | Define the scales with stakeholders; use likelihood and impact [KB#991] | Everything is rated high | ctal-tm · R-MANAGEMENT-002 |
| Reporting only pass rates | Easy to compute | Add progress, product quality, defect, risk and coverage measures [KB#993] [KB#1015] | Stakeholders are surprised at go-live | ctal-tm, ctel-tm-otm · R-MANAGEMENT-008 |
| Estimates without assumptions, or from one method | Pressure for a single number | Document assumptions, state the uncertainty, update when information changes [KB#1011] [KB#1012] [KB#1013] | One number with no range; estimates "fail" and nobody says why | ctal-tm, ctel-tm-otm · R-MANAGEMENT-005 |
| Metrics used as targets | Managers want a number | Treat metrics as feedback and trace each to a goal with GQM [KB#1030] [KB#1032] | The team games the number with many trivial tests | ctal-at, ctel-tm-sm · R-MANAGEMENT-006, R-MANAGEMENT-007 |
| Measuring testers by defect counts | An easy metric | Use goals the tester controls; defect counts are not within a tester's control | Rejected defects rise | ctal-tm, ctel-tm-mtt |
| Vanity metrics (test counts) | Easy to collect | Use delivery metrics such as DORA and quality reports [KB#820] | Counts rise while failures per release stay flat | ct-qdo, ct-tas |
| A defect workflow with too many states | Added step by step over years | Few states, consecutive states with different roles, minimal fields [KB#1016] [KB#1017] [KB#1018] | Defects sit in states nobody owns | ctal-tm · R-DEFECTS-005 |
| Buying a tool without a pilot | The vendor demo is convincing | Pilot, proof of concept and cost-benefit with real numbers [KB#1022] [KB#1023] [KB#1024] | Licences unused after six months | ctal-tm · R-MANAGEMENT-010 |
| Ignoring hygiene factors | Focus on incentives | Fix unstable environments, unclear specifications and workload first [KB#1021] | Good people leave despite praise | ctal-tm, ctel-tm-mtt · R-MANAGEMENT-011 |
| One report or one strategy for everyone | Convenience and standardisation | Tailor the report to its audience and the strategy to the project [KB#1025] | Executives stop reading; teams quietly ignore the strategy | ctel-tm-otm, ctel-tm-sm · R-MANAGEMENT-004 |
| Accepting third-party drops without criteria | Optimism | Measurable entry and exit criteria with authority to reject [KB#984] | A drop is accepted, then 40 blockers are found | ctel-tm-otm, ctel-tm-sm · R-MANAGEMENT-009 |
| Policy with no measurable goals | Prose is easier than choosing targets | Give every objective a metric and a target | Nobody can say whether the last release met the policy | ctel-tm-sm |
| Status adjusted to schedule pressure | Pressure and fear | Objective reporting, facts and options | Reports are "softened" before steering meetings | ctel-tm-mtt |
| Acting as the quality gatekeeper | Habit from traditional test management | Serve and enable teams to own quality [KB#858] | Teams wait for your sign-off | ct-atlas |
| Optimising one team's local metric | No system view | Map the value stream and use flow metrics [KB#850] [KB#866] | One team's cycle time improves, overall lead time does not | ct-atlas |
| "DevOps" as a job title or a tools team | Misreading DevOps as tooling | Culture first; integrate development, operations and QA [KB#821] | A separate DevOps team owns the pipeline alone | ct-qdo |
| Maturity level as the goal | A customer or manager quotes a rating | Tie each objective to a business goal; adopt a level only when someone requires it | Objectives read "reach level X" with no benefit | ctel-itp-atp |
| Improvement treated as a project that ends at go-live | Budget goes to design, not deployment | Plan deployment first; roll out incrementally with a permanent process group | The plan has a detailed design phase and a one-line "roll-out" | ctel-itp-itpi |

## 6. AI pitfalls (testing AI systems and testing with generative AI)

| Pitfall | Why it happens | How to avoid | Early warning sign | Comes from · rule |
|---|---|---|---|---|
| Reporting accuracy only | It is easy to compute | Report precision, recall and F1 from the confusion matrix [KB#794] | Accuracy is high and users complain | ct-ai · R-AITESTING-001 |
| Testing on training or tuning data | Data is scarce | Test on a dataset apart from the training and validation datasets [KB#1486] | The test score equals the training score exactly | ct-ai · R-AITESTING-002 |
| A single pass or fail verdict on a probabilistic system | Deterministic habit | State how many tests and how much confidence the verdict needs; repeat runs | "It passed once" | ct-ai, ct-genai · R-AITESTING-009 |
| Unrepresentative test data and ignored bias | Convenience sampling; not in the requirements | Disparate-impact analysis with counterfactuals of the sensitive attributes [KB#1863]; test for bias [KB#1498] | Different error rates by group; production metrics far below test metrics | ct-ai · R-AITESTING-004 |
| False confidence from metamorphic relations | Weak relations | Validate the relations with experts and combine with other techniques [KB#798] | All relations pass but users see errors | ct-ai · R-AITESTING-003 |
| A pseudo-oracle that shares components | Reusing the same library | Build an independent implementation [KB#800] | Both versions fail identically | ct-ai · R-AITESTING-006 |
| No drift monitoring | The project ends at release | Static and dynamic drift tests in operation [KB#799] | Feedback scores decline slowly | ct-ai · R-AITESTING-005 |
| Releasing without a tested rollback | Optimism | Rollback and canary testing [KB#803] | No documented rollback plan | ct-ai |
| Pasting production data into a public chatbot | Convenience | Data minimisation, masking, approved tools [KB#716] | Screenshots with real customer names in prompts | ct-genai · R-AITESTING-007 |
| Trusting plausible output | Language models predict likely text | Cross-check against the test basis and run the tests [KB#715] | Tests cite rules nobody can find in the specification | ct-genai · R-AITESTING-008 |
| One giant prompt, or no examples | Wanting everything at once; skipping effort | Prompt chaining with checks; two or three curated examples [KB#713] | Output looks complete but has silent gaps; the format drifts between runs | ct-genai |
| Judging by one run, or reporting time saved without review time | Non-determinism ignored; flattering metric | Repeat runs; count generation plus review time [KB#714] | "It worked yesterday"; savings above 90 percent | ct-genai · R-AITESTING-009 |
| Shadow AI | Faster than waiting for approval | Offer approved tools and a roadmap [KB#710] | Team members using personal accounts | ct-genai |

## 7. Performance and security pitfalls

| Pitfall | Why it happens | How to avoid | Early warning sign | Comes from · rule |
|---|---|---|---|---|
| Defining load as "N users" | The tool asks for a user count | Build the load profile from operational profiles and a throughput target [KB#1048] | Nobody can say how often each user acts | ct-pt · R-PERFSEC-001 |
| Reporting only the average | One number and easy to graph | Report percentiles and the tail [KB#1049] [KB#336] | The average looks fine but support calls arrive | ct-pt, k6 · R-PERFSEC-002 |
| No baseline | Nobody ran the system before the change | Record a baseline first [KB#1050] | "Is this slower?" cannot be answered | ct-pt · R-PERFSEC-003 |
| No think time or unrealistic pacing | An easier script | Add think time [KB#1051] | Hits per second far above production | ct-pt, jmeter · R-PERFSEC-004 |
| The load generator is the bottleneck | The generator has its own CPU and network limit | Monitor generators and add more [KB#1052] | Flat throughput and an idle server | ct-pt, jmeter, k6 · R-PERFSEC-005 |
| Tiny test database, or one big test | Production data is hard to copy; time pressure | Use full-size masked data; iterate with one change per run | Queries are suddenly fast in test; you cannot say which change helped | ct-pt |
| Treating k6 checks as the pass or fail line | Checks alone do not fail the test [KB#338] | Add thresholds, including `checks` [KB#342] | A green run with many failed checks | k6 · R-PERFSEC-008 |
| Running a load test in the JMeter GUI | Convenience | CLI mode and no heavy listeners [KB#190] [KB#191] | The GUI freezes and timings are skewed | jmeter · R-PERFSEC-007 |
| Scanning without written permission | Eagerness | Get written authorisation and agree the environment [KB#567] | Nobody can say who approved the scan | ct-ste, owasp-zap, ct-sec · R-PERFSEC-009 |
| A full ZAP scan against production | Baseline and full scan are confused | Baseline only on production [KB#556] [KB#560] | Data is created or changed by the scan | owasp-zap · R-PERFSEC-009 |
| Treating a clean scan as "secure" | Tools give comfort | Say what was tested; no tool covers every risk [KB#1058] [KB#588] | The report says "no vulnerabilities" with no coverage statement | ct-ste, owasp-zap · R-PERFSEC-010 |
| Relying on one technique (DAST alone), ignoring authorisation | It is easy to run | Add static review, dependency checks and manual authorisation tests | Authorisation defects found only by a customer | ct-ste |
| Security reports shared too widely | Wanting visibility | Need-to-know versions in restricted storage [KB#1055] | Vulnerability details in a public ticket | ct-ste, ct-sec · R-DEFECTS-008 |
| Test environment unlike production | Cost or access | A complete, isolated environment with the real controls | A web application firewall exists only in production | ct-sec, ct-ste |
| "No violations" taken as "accessible" | Automated coverage is partial [KB#843] | Add the manual pass and review `incomplete` results [KB#845] | A screen-reader user cannot check out | axe-accessibility · R-PERFSEC-011 |
| Scanning before the page is ready | `analyze()` scans the current state [KB#861] | Wait for the state, then analyse | Flaky or empty results | axe-accessibility |
| Treating WCAG 2.2 criteria as automated | Assumed coverage | Test dragging, help and authentication criteria by hand [KB#876] [KB#877] | Audit failures on those criteria | axe-accessibility · R-PERFSEC-011 |

## 8. Tool pitfalls

| Pitfall | Why it happens | How to avoid | Early warning sign | Comes from · rule |
|---|---|---|---|---|
| Playwright tests pass locally and fail in CI | Different Node and browser versions, slower machine, parallel workers sharing data | The same container image [KB#132]; `workers: 1` while debugging [KB#116]; unique data per test | Failures only on shards or CI, fixed by a re-run | playwright |
| Trusting the Node 20 metadata | The npm `engines` field allows it, the docs do not [KB#97] [KB#104] | Run on a docs-listed Node version | Install warnings or odd runtime errors | playwright |
| Selenium `NoSuchElementException` right after a click | The element is not yet rendered | Explicit wait on the next element [KB#385] | The test passes on a re-run | selenium · R-AUTOMATION-006 |
| Orphan browser processes, driver mismatch | `quit()` missing on failure paths; manual driver downloads | A fixture that always quits; let Selenium Manager choose drivers [KB#356] | A slow CI machine and many browser processes; `SessionNotCreatedException` | selenium |
| Using the Chrome DevTools Protocol in new Selenium code | It looks convenient | Use WebDriver BiDi [KB#400] [KB#402] | It breaks on a browser upgrade | selenium |
| Cypress test needs two sites or tabs | One browser and one superdomain per test [KB#283] [KB#285] | `cy.origin` [KB#288], or choose another tool for the journey | "Cross origin" errors | cypress |
| Cypress `cy.wait(ms)` and UI login in every test | Copying old examples | Alias and wait for the network [KB#271]; `cy.session` [KB#268] | The suite time grows and authentication is rate-limited | cypress · R-AUTOMATION-011 |
| Adopting Newman for a new Postman project | Older tutorials | Use the Postman CLI [KB#143] [KB#144] [KB#145] | Import errors on a current collection | postman · R-AUTOMATION-016 |
| Postman tests that only check status 200 | Fast to write | Assert shape and values [KB#159] | Bugs escape although everything is green | postman |
| JMeter hard-coded tokens, no assertions, out-of-memory | No correlation; only HTTP 200 checked; the default 1 GB heap [KB#171] | Extractors [KB#184] [KB#185]; assertions [KB#180] [KB#181]; raise the heap or distribute | 401 after the first iteration; fast "successful" error pages | jmeter |
| Azure Test Plans coverage report empty | Cases added to a static suite | Use requirement-based suites [KB#407] | A backlog item shows no linked tests | azure-devops |
| Azure pipeline green with failing tests | `failTaskOnFailedTests` defaults to false [KB#425] | Set it to true; match the results pattern to the format [KB#424] | Red tests in the tab with a green run | azure-devops · R-CI-003, R-CI-006 |
| GitHub Actions reports missing when tests fail | The upload step is skipped after a failure | `if: ${{ !cancelled() }}` [KB#945] | The artifact is absent on red runs | github-actions · R-CI-001 |
| Secrets empty on fork pull requests | Secrets are not passed to forks [KB#959] | A separate no-secret job for forks | Authentication failures only on external pull requests | github-actions · R-CI-005 |
| Scheduled run at an unexpected hour | Cron runs in UTC [KB#948] | Convert from local time | Runs at odd hours | github-actions · R-CI-004 |
| Merged with a red check | No branch protection | Required status checks [KB#962] | A broken main branch | github-actions · R-CI-003 |
| Xray token expired, rate limit hit, old search endpoint | The token lasts 24 hours [KB#483]; one API call per test [KB#485]; old scripts [KB#458] | A token per CI job; one JUnit import per run; `/rest/api/3/search/jql` | 401 on night runs, 429 responses, deprecation warnings | jira |
| Jira attachment upload fails | Missing header or wrong field name | Field `file` and `X-Atlassian-Token: no-check` [KB#453] | HTTP 4xx on upload | jira · R-DEFECTS-007 |
| ZAP scan logs itself out or deletes data | No exclusions | Exclude logout and delete paths [KB#570] | The spider finds few pages after login | owasp-zap |

## 9. Defects found in phase-1 pages while building this compendium

None blocking: all pages pass `python scripts/check_pages.py`. Two small observations to the page owners, not edited here: the Postman and Azure DevOps pages mention items "not confirmed here" (variable precedence, Agile and CMMI work item names), and the pitfalls on several pages (for example hygiene factors, metrics as targets) are stated without a KB id although a verified entry now exists in topic `practice-tm` ([KB#1021], [KB#1030]).

## 10. Sources

1. ISTQB certification pages and syllabi, as cited per entry: https://istqb.org/certifications/ — retrieved 2026-10-15 — KB entries 971 to 1058 (practice) and the entries cited inline.
2. Vendor documentation for the tools, as cited per entry (Playwright https://playwright.dev, Selenium https://www.selenium.dev, Cypress https://docs.cypress.io, k6 https://grafana.com/docs/k6/, Apache JMeter https://jmeter.apache.org, ZAP https://www.zaproxy.org, Postman https://learning.postman.com, GitHub Actions https://docs.github.com/actions, Azure DevOps https://learn.microsoft.com/azure/devops, Jira and Xray https://developer.atlassian.com, axe-core https://github.com/dequelabs/axe-core) — retrieved 2026-10-15.
3. The phase-1 pages under `knowledge/01-foundation` to `knowledge/05-tools`, section "Common pitfalls and how to avoid them" — the source of every row without an id.
4. Rule packs `kb/rules/*.md` — the rules named in the last column; `python scripts/rules.py check` exits 0 on 2026-10-15.
