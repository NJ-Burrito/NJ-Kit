# Mentor path — from a fresh QA engineer to automation lead or test team leader

> **Status:** current — certification facts are verified entries checked 2026-10-15; the weekly practice is a mentor's recommendation, not an ISTQB requirement.
> **Level:** Practice (all levels)   ·   **Last checked:** 2026-10-15

## 1. How this path works

This is a path written for one reader: Nader, a fresh QA engineer, with the Lead acting as his mentor. It has four stages. Each stage lists the skills to build, the certification to take and in what order, a weekly practice with exercises on the tool pages of this knowledge base, **the artefact that proves you are ready to move on**, and how the stage points toward the two senior roles: automation lead and test team leader.

**Time.** Plan 6 hours per week at every stage: 4 hours of practice, a 15-minute Recall cell, a 15-minute quiz and the 90-minute mentor review. From week 3 of every weekly table, the Recall cell is part of the week: redo the output of the week before (week minus 1) and of three weeks before (week minus 3) closed-book, then compare with the original. From the first technique block (Stage 0, week 3), the weekly quiz mixes at least two earlier topics, never only the topic of the week. In the last two weeks before an exam, the work is mock exams from the practice bank, with every error logged by objective.

Three principles run through it.

1. **Work first, certificate second.** A certificate proves you know the vocabulary and the techniques. Only an artefact (a test plan, a Playwright suite, a bug report that a developer fixed in one pass) proves you can do the job. Every stage ends with an artefact the mentor reviews.
2. **Take the certificate when the work has already shown you the topic.** The CTFL syllabus is mostly vocabulary you have already met after six weeks of real testing, so the exam is easier and the knowledge sticks.
3. **Stage gates are evidence, not dates.** The month ranges below are a guide. Move on when the "ready for the next stage" checklist is true, not when the calendar says so.

**The two tracks.** Everyone follows stages 0 and 1. From stage 2 you can lean toward *automation* (framework design, CI, performance, security, DevOps) or toward *management* (risk, estimation, metrics, people). A good senior engineer keeps a foot in both, and the certification order below lets you switch.

## 2. The certification map and the order to take it in

Every ISTQB specialist, advanced and expert certification builds on the Foundation Level. The Foundation certificate is recognised as the prerequisite wherever it is required [KB#5]. After it, the order depends on your track. The table gives the prerequisite and the exam size of each certification named in this path; all figures were read from the official ISTQB pages and are verified entries.

| Certification | Prerequisite | Exam (questions · points · pass mark · minutes) | Best taken |
|---|---|---|---|
| CTFL v4.0 | none | 40 · 40 · 26 · 60 [KB#6] [KB#1859] [KB#8] [KB#10] | Stage 0, month 2 to 3 |
| CTAL-AT v2.0 (Agile Tester) | CTFL v4.0 or earlier [KB#72] | 40 · 52 · 34 · 90 [KB#74] [KB#78] [KB#76] [KB#80] | Stage 1, if your team is agile |
| CT-AcT (Acceptance Testing) | CTFL [KB#726] | 40 · 40 · 26 · 60 [KB#727] [KB#728] [KB#729] [KB#730] | Stage 1, optional, if you work with business analysts |
| CTAL-TAE v2.0 (Test Automation Engineering) | CTFL plus sufficient practical experience [KB#30] | 40 · 66 · 43 · 90 [KB#31] [KB#33] [KB#32] [KB#34] | Stage 2, automation track |
| CT-PT (Performance Testing) | CTFL [KB#229] | 40 · 40 · 26 · 90 [KB#230] [KB#231] [KB#232] [KB#233] | Stage 2 |
| CT-STE (Security Test Engineer) | CTFL [KB#262]; a course is not required [KB#263] | 40 · 43 · 28 · 75 [KB#265] [KB#267] [KB#269] [KB#270] | Stage 2 |
| CT-QDO (Quality in DevOps) | CTFL v4.0 or earlier [KB#807] | 40 · 45 · 30 · 60 [KB#808] [KB#809] [KB#810] [KB#811] | Stage 2 |
| CT-AI v2.0 / CT-GenAI v1.1 | CTFL [KB#774] [KB#699] | CT-AI 40 · 44 · 29 · 60 [KB#775] [KB#776] [KB#777] [KB#778]; CT-GenAI 40 · 46 · 30 · 60 [KB#700] [KB#701] [KB#702] [KB#703] | Stage 2 or 3, when your product uses AI |
| CTAL-TM v3.0 (Test Management) | CTFL v4.0 or earlier plus sufficient practical experience [KB#53] | 50 · 88 · 58 · 120 [KB#55] [KB#57] [KB#59] | Stage 3, management track |
| CT-TAS (Test Automation Strategy) | CTFL v4.0 or earlier plus practical experience [KB#520] | 40 · 49 · 32 · 60 [KB#521] [KB#522] [KB#523] [KB#524] | Stage 3, automation-lead track |
| CT-ATLaS v2.0 (Agile Test Leadership at Scale) | CTFL v4.0, or an older Foundation plus the Agile Tester certificate, plus practical experience [KB#833] | 40 · 71 · 47 · 120 [KB#834] [KB#835] [KB#836] [KB#838] | Stage 3 |
| CTEL (Expert level) | CTFL, CTAL-TM, 5 years of testing and 2 years in the topic [KB#452] | Part exams, not covered here | Year 6 or later; valid 7 years [KB#450] |

Four notes that save you money and confusion.

- **Pass marks are points, not a generic percentage.** The general ISTQB rule is at least 65 percent [KB#9], but each exam prints its own pass mark. Plan to the printed one (rule `R-CROSS-002`).
- **Check the status before you book.** CTAL-ATT (the older Agile Technical Tester) sunsets: exams and training run until 6 May 2027 for English and 6 November 2027 for other languages [KB#107] [KB#109], and the page points candidates to CTAL-AT v2.0 [KB#110]. CT-AI v1.0 is listed as retiring and replaced by v2.0 [KB#773] (rule `R-CROSS-001`).
- **Extra time.** Candidates whose first language is not the exam language get 25 percent more time; for CTFL that is 75 minutes [calc] [KB#1861].
- **Experience is part of some prerequisites.** CT-SEC, an older advanced security certification, asks for three years of experience [KB#300]. "Sufficient practical experience" in TAE, TM and TAS is set by the member board or exam provider, so check yours before booking.

## 3. Stage 0: months 0 to 3 — learn to think like a tester

**Goal.** Become useful on a real feature: find defects, report them so a developer fixes them without a call, and speak the common vocabulary.

**Skills to build.**

- The seven testing principles and the test process: planning, monitoring and control, analysis, design, implementation, execution, completion [KB#971] [KB#974].
- Black-box test design: equivalence partitioning, boundary value analysis, decision tables, state transition [KB#976] [KB#977] [KB#978] [KB#979].
- Experience-based testing: exploratory sessions with a charter, error guessing, checklists [KB#981] [KB#982] [KB#983].
- Defect reporting (see section 7) and communicating results constructively [KB#1002].
- Tool basics: Jira or Azure DevOps (work items, workflow, queries), Git, and running one Playwright test.

**Certification: CTFL v4.0, taken in months 2 to 3.** Accredited training requires at least 1135 minutes (18 hours 55 minutes) [KB#12], so plan for about 40 hours of your own study across eight weeks. The syllabus gives these minutes per chapter: fundamentals 180, lifecycle 130, static testing 80, test analysis and design 390, managing the test activities 335, tools 20 [KB#13] [KB#14] [KB#15] [KB#16] [KB#17] [KB#18]. Chapter 4 is the longest, so give it the most time. Read the study plan in `knowledge/01-foundation/ctfl.md`.

**Weekly practice (12 weeks).** Each week has a 90-minute mentor review. The Lead reads the output, not the effort.

| Week | Learn | Practise on the tool pages | Output the mentor reviews | Minutes |
|---|---|---|---|---|
| 1 | Testing principles, test process | `05-tools/jira.md`: create a project, a Bug and a Task, move them through a workflow; write JQL such as `type = Bug` [KB#694] | Ten work items in a practice project | 360 min |
| 2 | Static testing, requirement review | Review a one-page requirement; list ambiguities as questions [KB#1004] | A list of ten questions on one requirement | 360 min |
| 3 | Equivalence partitioning | Design tests for one input field with valid and invalid partitions [KB#976] | A table: partition, example value, expected result | 360 min |
| 4 | Boundary value analysis | Add 2-value and 3-value boundary tests to the same field [KB#977] | The table with boundary rows and the variant stated | 360 min |
| 5 | Decision tables and state transition | A discount rule as a decision table; an order status as a state diagram [KB#978] [KB#979] | One table and one diagram, each with its coverage level | 360 min |
| 6 | Experience-based testing | A 60-minute exploratory session with a written charter [KB#981] | A session sheet and three defects | 360 min |
| 7 | Defect reports | Write five reports on a practice site; use the checklist in section 7 | Five reports a developer could reproduce without asking | 360 min |
| 8 | Test management basics: risk, estimates, entry and exit criteria | Rate five product risks by likelihood and impact [KB#991] | A one-page risk list | 360 min |
| 9 | Git | `05-tools/github-actions.md` Git sections: clone, branch, add, commit, push [KB#928] [KB#929] [KB#930] [KB#931] | A repository with your test notes and a `.gitignore` [KB#940] | 360 min |
| 10 | First automation | `05-tools/playwright.md`: install, one test, run it, open the HTML report [KB#99] [KB#129] | One passing test and its report | 360 min |
| 11 | Exam practice | Original practice questions from the CTFL page; the official sample exam (link only) [KB#26] | Two timed practice runs; target at least 30 of 40 [bank: ctfl] | 360 min |
| 12 | Exam week | Rest, review weak chapters | CTFL passed | 360 min |

**The artefact that proves Stage 0: a one-page test plan and ten good bug reports.** The test plan covers scope, risks, test approach (techniques chosen and why), entry and exit criteria [KB#984] [KB#985], and the environment. The ten bug reports follow the format of section 7. A developer fixes at least eight of them without asking you a question.

**Ready for Stage 1 when:** you passed CTFL (artefact: the certificate); your reports are reproduced first time [needs: mentor] (fallback: re-run the ten reports by hand on a clean machine and note any step you had to guess); you can say which coverage item each of your test cases covers (rule `R-DESIGN-001`).

## 4. Stage 1: months 3 to 12 — own a feature, write your first automation

**Goal.** Move from executing someone else's tests to owning the testing of a feature from requirement to release, and automate the stable part.

**Skills to build.**

- Test analysis from user stories and acceptance criteria (Given/When/Then, rule-oriented) [KB#998] [KB#999].
- Risk-based prioritisation: assess risk, then choose depth [KB#1006] [KB#1038].
- API testing with Postman and the Postman CLI [KB#146] [KB#155].
- A first real Playwright suite with web-first assertions, locators by role, and storage state [KB#124] [KB#126] [KB#135].
- Running tests in CI on GitHub Actions or Azure Pipelines [KB#131] [KB#941].
- Estimating testing (section 8) and reporting progress with more than the pass rate [KB#993].

**Certifications in this stage.** If your team works in sprints, take **CTAL-AT v2.0** after you have six months of agile practice [KB#72]; it covers shift left, agile risk, metrics as feedback and exploratory testing [KB#1028] [KB#1030] [KB#1034]. If you work closely with business analysts and users, **CT-AcT** is a light 40-question exam [KB#727] [KB#730]. Do not rush an Advanced exam: the ISTQB prerequisite is the Foundation certificate plus sufficient practical experience [KB#30] [KB#53].

**Weekly practice (a repeating four-week cycle, repeated about eight times).**

| Week of the cycle | Practice | Tool page |
|---|---|---|
| 1 | Analyse one user story: acceptance criteria, risks, test conditions; design tests with named coverage items | `01-foundation/ctfl.md` §4; rules `R-DESIGN-001`, `R-DESIGN-011` |
| 2 | Automate three stable checks in Playwright: one UI journey, two API calls using the `request` fixture [KB#134] | `05-tools/playwright.md` §3 and §4 |
| 3 | Run them in CI: install, run, upload the HTML report even when tests fail [KB#945] | `05-tools/github-actions.md` §6; rule `R-CI-001` |
| 4 | Exploratory session on the next feature; write up risks and a short progress report | `02-advanced/ctal-at.md`; rule `R-DESIGN-007` |

Add one extra topic each cycle: accessibility with axe on a key page [KB#859], an API collection with assertions on shape and value [KB#159], a trace-viewer debugging session [KB#122], or a k6 smoke test [KB#320] [KB#321].

**The artefact that proves Stage 1: a small Playwright suite in CI, and a risk-based test plan.**

- *The suite.* Ten to twenty tests, locators by role, no fixed sleeps (rule `R-AUTOMATION-005`), authentication once through a setup project (rule `R-AUTOMATION-011`), traces on the first retry [KB#113], an HTML report as a CI artifact, and a README saying how to run it on Windows and in CI.
- *The plan.* Names the product risks with likelihood and impact [KB#991], maps each to test levels and techniques [KB#1038], and gives an estimate with its assumptions (section 8).

**Ready for Stage 2 when:** the suite has run in CI for a month; the flaky-test list is reviewed weekly (rule `R-AUTOMATION-012`); a colleague has added a test to your suite without your help [needs: peer] (fallback: add a test from the README alone on a fresh clone); and you can defend your estimate's assumptions in a meeting.

## 5. Stage 2: years 1 to 3 — senior engineer, framework builder

**Goal.** Design the test solution, not only the tests: architecture, data, environments, reporting, and the first specialist depth (performance, security, accessibility, DevOps).

**Skills to build.**

- Framework design in layers: definition separate from adaptation, one place for SUT-dependent code, page objects [KB#1031] [KB#1033] [KB#1035].
- Failure analysis: classify failures by cause, move unreliable tests out and analyse them, read trends across runs [KB#1037] [KB#1040] [KB#1041].
- Test data and secrets: parameterised environments, no plaintext passwords in code [KB#1042] [KB#1043].
- Performance: a load profile, a baseline, percentiles, thresholds in k6 [KB#1048] [KB#1050] [KB#1049] [KB#331].
- Security: a ZAP baseline scan in CI after written permission [KB#556] [KB#567]; knowing what a clean scan does not prove [KB#1058].
- DevOps quality: pipeline stages, quality gates, test data management, release strategies [KB#824] [KB#825] [KB#828].
- Coaching a junior: review their reports and tests with the checklists in this knowledge base.

**Certifications, automation track.** **CTAL-TAE v2.0** is the central one: 40 questions, 66 points, pass at 43, 90 minutes [KB#31] [KB#33] [KB#32] [KB#34], with at least 21 hours of accredited training [KB#36]. Then add depth that your work needs: **CT-PT** (90 minutes, 26 of 40) [KB#233] [KB#232], **CT-STE** (28 of 43 in 75 minutes) [KB#269] [KB#270], or **CT-QDO** (30 of 45 in 60 minutes) [KB#810] [KB#811]. Pick one a year; do not collect them.

**Weekly practice (a monthly theme, each month ends with an output).**

| Month | Theme | Practice | Output |
|---|---|---|---|
| 1 | Framework architecture | Refactor your Stage 1 suite into layers; add a page object for the two busiest pages [KB#1035] | An architecture note of one page with a diagram |
| 2 | Reliability | Quarantine and root-cause every test that failed intermittently; compare Playwright retries with the cause [KB#114] [KB#1040] | A flaky-test report with causes and fixes |
| 3 | Data and environments | Parameterise URLs and credentials; run the same suite on a second environment [KB#1042] | One command that runs the suite on two environments |
| 4 | Performance | A k6 script with an arrival-rate scenario and thresholds on p(95) and failed requests [KB#2073] [KB#331] | A baseline report with percentiles |
| 5 | Security and accessibility | A ZAP baseline in CI [KB#556]; an axe scan of three templates plus the manual pass [KB#859] [KB#843] | Two reports with findings rated by impact |
| 6 | Pipeline | Quality gates, parallel jobs, required checks [KB#962] [KB#947] | A pipeline that blocks a merge on a red test |
| 7 to 12 | The same, on the next product; one month of mentoring a junior | Review their first suite | A review checklist that you wrote |

**The artefact that proves Stage 2: a maintained framework and a recorded decision.** A framework used by at least two people for six months, with a one-page ROI note (effort in, runs saved, maintenance cost; rule `R-AUTOMATION-002`), a flaky-test dashboard or weekly list, and a short decision record explaining why you automated what you did and what you left manual (rule `R-AUTOMATION-003`).

**Ready for Stage 3 when:** the framework runs without you; you can explain its cost and payback to a manager in two minutes; a junior has shipped a good suite because of your reviews [needs: team] (fallback: a suite of your own that passes every item of the review checklist).

## 6. Stage 3: year 3 and beyond — lead

Two roles open here. Both need the same base, and both are judged by what the team delivers rather than what you personally write.

**Automation lead.** You own the automation strategy for a product or an organisation: what to automate and at which level, tool and licence choices, the pilot and rollout plan, the metrics, and the cost.

- *Skills.* Strategy and distributions (pyramid, ice-cream cone) [KB#538], ROI and payback [KB#539], deployment considerations such as environments, licences and data provisioning [KB#542], transition from manual to automated testing starting with regression [KB#543], metrics that pair test counts with coverage [KB#540].
- *Certifications.* **CT-TAS** (40 questions, 49 points, pass at 32, 60 minutes) [KB#521] [KB#522] [KB#523] [KB#524]; then **CT-QDO** and the **CTAL-TAE** depth you already hold.
- *Artefact.* An automation strategy for a product line: objectives, distribution, tool decision with cost of ownership, a pilot plan with success criteria [KB#1027], and a quarterly report with trends [KB#1041].
- *How to grow into it.* Run one pilot from proposal to result; present its ROI; write the strategy page; ask to review other teams' frameworks.

**Test team leader / test manager.** You own the team's results: planning, risk, estimates, reporting, hiring, motivation and the relationship with developers, product and management.

- *Skills.* Risk-based testing as a cycle [KB#1006] [KB#1007], estimation with assumptions [KB#1011] [KB#1012] [KB#1013], metrics tied to objectives and used as feedback [KB#1014] [KB#1030], defect management and its analysis [KB#1016] [KB#1019], tailoring the strategy [KB#1025], tool selection with pilot and cost-benefit [KB#1022] [KB#1023], motivation and hygiene factors [KB#1021], and independence of testing [KB#1000] [KB#1001].
- *Certifications.* **CTAL-TM v3.0**: 50 questions, 88 points, pass at 58, 120 minutes [KB#55] [KB#57] [KB#59], with at least 22.75 hours of training [KB#62]; then **CT-ATLaS** if your organisation runs several agile teams (40 questions, 71 points, pass at 47, 120 minutes) [KB#835] [KB#836] [KB#838].
- *Artefact.* A release test plan with a risk register, an estimate with its assumptions and uncertainty (rule `R-MANAGEMENT-005`), the definition of ready and done agreed with the team [KB#986], and a report for executives that goes beyond the pass rate (rule `R-MANAGEMENT-008`).
- *How to grow into it.* Lead one release test plan with a mentor reviewing; run the retrospective with data and named owners; ask to sit in on hiring and interviews.

**Expert level.** The CTEL certificates need the Foundation and Test Manager certificates, five years of practical testing experience and two years of industry experience in the topic [KB#452]. A certificate is valid for seven years [KB#450]. Plan toward it only from year six, and only if you want a career in test management or process improvement (rule `R-CROSS-004`).

## 7. How to write a great bug report

A great bug report lets a developer reproduce the failure, judge its impact and start fixing without a conversation. The ISTQB Foundation syllabus lists what a typical defect report for dynamic testing contains: a unique identifier, a title, the date, the issuing organisation and author with role, the test object and environment, the context, a failure description that lets someone reproduce it, expected and actual results, severity, priority to fix, status, and references [KB#994]. Severity is the degree of impact on stakeholders' interests or requirements; the syllabus lists it and priority to fix as separate items [KB#995].

**Seven habits that make the difference.**

1. **One defect per report.** Two problems in one report cannot be closed independently.
2. **A title that names the failure, not the feature.** "Order total shows 0.00 after removing the last coupon" beats "Cart bug".
3. **Numbered steps from a clean start.** Start from a known state, give the exact data, and write the steps another person can follow without asking.
4. **Expected versus actual, each in one sentence,** with the requirement or acceptance criterion that sets the expectation.
5. **Evidence.** A screenshot or recording, the console or server log excerpt, the build or version, the environment and the time. In Azure DevOps use Test Runner's Create bug so the steps, comments and diagnostic data attach automatically [KB#414]; through the Jira API attach files with the `file` form field and the `X-Atlassian-Token: no-check` header [KB#453] (rule `R-DEFECTS-007`).
6. **Severity and priority filled in separately.** Severity is yours to propose; priority belongs to whoever plans the work. Do not mark every defect critical and urgent (rule `R-DEFECTS-002`).
7. **A constructive tone.** A result can be heard as criticism of its author, and confirmation bias can make people reject findings, so describe the product's behaviour, not the person's work [KB#1002] (rule `R-DEFECTS-003`).

*Illustrative example, not a real company.* A weak report: "Checkout broken, please fix urgently." A strong one:

```text
Title:    Order total shows 0.00 after removing the last coupon (web, Chrome 130)
Build:    shop-web 2.14.1 on staging, 2026-10-12 14:20
Steps:    1. Log in as test user qa-buyer-03 (cart empty).
          2. Add product SKU-4417 (price 24.00) to the cart.
          3. Apply coupon SPRING10, then remove it with the "x" button.
Expected: Total returns to 24.00 (acceptance criterion AC-3: removing a coupon restores the price).
Actual:   Total shows 0.00 and the Pay button stays enabled.
Evidence: screenshot-total-0.png; console error "TypeError: discount is undefined" at cart.js:212.
Severity: High (a customer can place a 0.00 order).  Priority: proposed Urgent, for triage to confirm.
Links:    Story SHOP-381; Test case TC-1207.
```

**Before closing the report.** After the developer fixes it, run the original failing steps (confirmation) and a regression set around the changed area; the syllabus separates the two for good reason [KB#990] (rule `R-DEFECTS-004`). Record the phase in which the defect was introduced and found; it feeds process improvement later [KB#1019] (rule `R-DEFECTS-006`).

## 8. How to estimate testing

An estimate is a prediction made with limited information, so it is only useful if it states what it assumed and how uncertain it is. CTAL-TM says assumptions made during estimation should always be documented as part of the estimate, that estimates should be updated when new information arrives, and that some techniques give a standard deviation measuring the uncertainty [KB#1011] [KB#1012] [KB#1013] (rule `R-MANAGEMENT-005`).

**Four techniques you can use.** The Foundation syllabus describes ratio-based estimation from historical projects, extrapolation from measurements taken early in the current project, Wideband Delphi (Planning Poker is a variant) and three-point estimation [KB#987]. Test estimation techniques fall into metric-based and expert-based families [KB#82].

**A worked example (three-point estimation).** Three-point estimation asks the expert for an optimistic (a), most likely (m) and pessimistic (b) figure and computes E = (a + 4m + b) / 6 and SD = (b - a) / 6 [KB#988].

| Task | a (hours) | m (hours) | b (hours) | E = (a + 4m + b) / 6 | SD = (b - a) / 6 |
|---|---|---|---|---|---|
| Design tests for the checkout story | 4 | 7 | 16 | (4 + 28 + 16) / 6 = 8.0 | (16 - 4) / 6 = 2.0 |
| Automate the checkout journey | 6 | 10 | 20 | (6 + 40 + 20) / 6 = 11.0 | (20 - 6) / 6 = 2.3 |
| Execute, report and retest | 5 | 8 | 17 | (5 + 32 + 17) / 6 = 9.0 | (17 - 5) / 6 = 2.0 |
| **Total (sum of E)** | | | | **28.0 hours** | about 3.7 (square root of 4 + 5.4 + 4) |

The total is 28 hours, give or take about 4: write it as "28 hours, probably between 24 and 32". The statistics add the variances (SD squared) of independent tasks, which is why the total SD is the square root of the sum. This summing step is general statistics, not a syllabus statement, so treat the "about 3.7" as a helpful approximation, not an ISTQB rule.

**A five-step routine.**

1. **Break the work into items** you can recognise: stories, risks, test types.
2. **List what is inside and outside the estimate:** environments, data, defect fix cycles, retests, regression, report writing, reviews, meetings. Retest and regression after fixes are the part people forget [KB#990].
3. **Estimate each item with at least two views,** for example your own three-point figure and a ratio from the last release. When they disagree by a lot, find out why before choosing one.
4. **Write the assumptions beside the number** ("the environment is available from day 1", "no more than 10 defects per story") and name the risks that would change it [KB#1011].
5. **Re-estimate at each progress report** when the information changes, and tell stakeholders what changed [KB#1012].

Never give a single number without its range, and never let an estimate quietly shrink to match a deadline: say what is dropped or what risk is accepted instead.

## 9. How the Lead mentors you

The Lead's job is to review, not to do the work. Every week there is one 90-minute review of the week's output (the table rows above). Every quarter there is a stage check against the "ready for the next stage" list. The rules for review are simple: the Lead reads artefacts, comments on facts, asks for the evidence behind a claim, and never rewrites your work for you. Use the rule packs in `kb/rules/` as the review checklist: `python scripts/rules.py for --task "reviewing a Playwright test"` returns the rules that apply.

## 10. Sources

1. ISTQB Certified Tester Foundation Level v4.0 certification page and syllabus v4.0.1: https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/ — retrieved 2026-10-15 — KB entries 5 to 18, 971 to 1005.
2. ISTQB Advanced Level pages (CTAL-AT, CTAL-TAE, CTAL-TM): https://istqb.org/certifications/ — retrieved 2026-10-15 — KB entries 30 to 110, 1006 to 1047.
3. ISTQB specialist pages (CT-AcT, CT-PT, CT-STE, CT-QDO, CT-AI, CT-GenAI, CT-TAS, CT-ATLaS, CT-SEC): https://istqb.org/certifications/ — retrieved 2026-10-15 — KB entries 229 to 311, 517 to 543, 699 to 828, 833 to 866.
4. ISTQB Expert Level page and extension policy: https://istqb.org/certifications/ — retrieved 2026-10-15 — KB entries 450 and 452.
5. Tool documentation as cited per entry: https://playwright.dev, https://docs.github.com/actions, https://learn.microsoft.com/azure/devops, https://developer.atlassian.com, https://grafana.com/docs/k6/ — retrieved 2026-10-15.
6. ISTQB glossary (term definitions used in this path): https://glossary.istqb.org/
