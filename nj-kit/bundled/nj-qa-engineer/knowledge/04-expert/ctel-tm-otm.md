# Certified Tester Expert Level Test Management — Operational Test Management (CTEL-TM-OTM), syllabus 2011

> **Status:** the ISTQB page lists the CTEL-TM Syllabus v1.0 2011 under Download Materials [KB#650]; the syllabus is Version 2011, dated 1st November 2011 [KB#615]. A scripted text search of the fetched page and documents for retired, withdrawn, sunset, deprecated, replaced and superseded found nothing (a search, not a verified entry), so “current” is **not confirmed** beyond that. This is the second of three parts of the Expert Level Test Management certification (CTEL-TM); the other two parts are CTEL-TM-SM and CTEL-TM-MTT, and all three must be achieved for full CTEL-TM certification [KB#605].
> **Level:** Expert   ·   **Last checked:** 2026-10-16
> **Name check:** the name Nader gave matches the ISTQB product title “Certified Tester Expert Level Test Management Operational Test Management (CTEL-TM-OTM)” [KB#603]; no code or version mismatch was found.

> **By the end you can**
> - state the exam facts: 14 multiple-choice questions in 45 minutes (35 points), then two of three essays; pass at 88 of 135 points [KB#625] [KB#627] [KB#629] [KB#630]
> - define the testing side of a third-party contract: responsibilities, SLAs, the level of testing, and entrance and exit criteria (K3, K4, K6)
> - estimate test effort with two methods, model defects from history, and control the effort against the plan (K6, K5)
> - evaluate the effect of project-wide changes and decide trade-offs between quality, schedule, budget and features (K5, K6)
> - conduct a risk workshop and choose metrics that control a test level (K4)
> - create internal report sets and audience-appropriate dashboards, and read a dashboard correctly (K6, K4)
> - analyse the release context and run a project retrospective that ends in an improvement plan (K4, K6)

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name / code / version / date | CTEL-TM-OTM; syllabus “Certified Tester Expert Level Syllabus - Test Management (Managing Testing, Testers, and Test Stakeholders)”, 2011, Version 2011, dated 1st November 2011 (beta 14.4.2011) | [KB#613] [KB#615] [KB#617] |
| Prerequisite | the Foundation Level (CTFL) and Advanced Level Test Manager (CTAL-TM) certificates and a pass in the Expert Level exam; at least 5 years of practical testing experience and at least 2 years of industry experience in the specific Expert Level topic | [KB#609] [KB#611] |
| Exam: multiple choice | 14 questions, 45 minutes, exactly 35 points | [KB#625] |
| Exam: essays | 2 out of 3 essays, 90 minutes, exactly 100 points (50 points per essay) | [KB#627] |
| Exam: total and pass mark | 135 minutes and exactly 135 points; 88 points to pass; 65 percent or above overall is the general Expert Level rule | [KB#629] [KB#630] |
| Extra time | 25 percent for non-native speakers, listed as 34 minutes | [KB#631] |
| Training time | chapter 4 330 minutes, chapter 6 615 minutes, chapter 7 510 minutes, chapter 8 270 minutes, chapter 9 195 minutes; the whole syllabus table totals 4170 minutes | [KB#621] [KB#623] |
| Learning objectives examined | 22 in total: 4 at K2, 1 at K3, 7 at K4, 2 at K5 and 8 at K6 (counted from the objective entries in section 3) [calc] | [calc] |
| Business outcomes | the exam document names TM 1, TM 4, TM 5, TM 7 and TM 10 for the Part 2 essays; the ISTQB page lists ten outcomes unnumbered, and how the codes map to them is not confirmed | [KB#634] [KB#643] |
| Certificate validity | 7 years; extension after the first 5 years for another 7 years by re-taking the exam or by at least 200 Certification Extension Credits in at least two activity categories; apply up to 4 months before expiry | [KB#607] [KB#646] [KB#647] [KB#648] |

Part 2 draws on chapters 4, 6, 7, 8 and 9 of the syllabus, together 1920 minutes of whole-chapter time [calc]. Two numbers to hold: **14 questions** and **10 essay-only objectives** [KB#625] [KB#635].

## 2. Who it is for, and how to study this page
Where the strategy part sets the organization’s policy, this part runs the testing *project*: estimating it, scheduling and budgeting it, tracking and controlling it, managing risks and trade-offs, working with vendors, and reporting to the people who decide whether to ship. It is the part with the most numbers, charts and decisions under pressure. For a fresh QA engineer it is a field guide to what your test lead is thinking: why they ask for estimates with assumptions, why dashboards have drill-down, and why “everything passed” is not a report.

How to study this page:

1. Read the At a glance box and the Syllabus map once. Note which objectives are examined only in essays: the K5 and K6 ones.
2. Work through the Core concepts chapter by chapter. Every objective has its own heading with its id, so a bank item can point at it, and its first line cites the verified syllabus entry. The text after it is our explanation, not the syllabus wording.
3. For each applied objective (K3 and above) do the three blocks in order: read the Worked example, finish the Try it, then do the Now alone with the answer covered. The answers are in the Answer key of the Exam preparation section. Redo the arithmetic yourself: the estimation, defect model and control objectives are marked with numbers.
4. Sit the multiple-choice items of the practice bank (practice/ctel-tm-otm.md) against the clock, then write the three essays under time. The key and the rubrics are apart in practice/ctel-tm-otm.key.md.
5. Finish with the Recall sheet at the end of this page, closed-book. The study calendar in section 9 says when.

## 3. Syllabus map
The objective ids carry a part prefix (MTT-, OTM- or SM-) that is this book’s, not ISTQB’s; the syllabus numbers and K-levels after it are the syllabus’s. The syllabus is one document shared by the three TM parts. Part 2 draws its learning objectives (LOs) from chapters 4, 6, 7, 8 and 9. Every objective of this part, with its level and the verified entry that states it (the other objectives of those chapters are examined in Part 1):

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| OTM-4.2.1 | K3 | Define the third-party relationship regarding testing responsibilities | [KB#1153] |
| OTM-4.3.1 | K4 | Define suitable SLAs for a project with an external vendor | [KB#1154] |
| OTM-4.4.1 | K2 | Discuss communication strategies for a third-party engagement | [KB#1155] |
| OTM-4.5.1 | K4 | Determine the level of testing required when a third party delivers part of the product | [KB#1156] |
| OTM-4.7.1 | K6 | Create entrance and exit criteria for a third-party project scenario | [KB#1157] |
| OTM-6.2.1 | K6 | Estimate test effort using at least two prescribed methods | [KB#1158] |
| OTM-6.2.2 | K6 | Model defects from historical data | [KB#1159] |
| OTM-6.2.3 | K5 | Evaluate and adjust the test effort during test control | [KB#1160] |
| OTM-6.2.4 | K5 | Evaluate the impact of project-wide changes on the test estimate | [KB#1161] |
| OTM-6.2.5 | K6 | Determine trade-offs between quality, schedule, budget and features | [KB#1162] |
| OTM-6.2.6 | K2 | Define the Test Manager’s role in change management | [KB#1163] |
| OTM-6.3.1 | K4 | Conduct a risk assessment workshop for test-related project risks | [KB#1164] |
| OTM-7.2.1 | K4 | Determine the most effective metrics to control a test level | [KB#1165] |
| OTM-7.3.1 | K6 | Create an effective test results report set for internal use | [KB#1166] |
| OTM-7.4.1 | K6 | Create an accurate, audience-appropriate test status dashboard | [KB#1167] |
| OTM-7.4.2 | K4 | Determine the level and media for weekly test reports | [KB#1168] |
| OTM-7.5.1 | K6 | Design test results reporting processes and dashboards | [KB#1169] |
| OTM-7.5.2 | K4 | Analyze a test situation from a dashboard | [KB#1170] |
| OTM-7.6.1 | K2 | Explain why a Test Manager needs basic quality control techniques | [KB#1171] |
| OTM-8.4.1 | K4 | Analyze the business context of deployment and release and its influence on testing | [KB#1172] |
| OTM-9.2.1 | K2 | Explain the purpose of tracking effectiveness, efficiency and satisfaction metrics | [KB#1173] |
| OTM-9.4.1 | K6 | Manage a project retrospective and formulate improvement plans | [KB#1174] |

| Chapter | Minutes | Source |
|---|---|---|
| 4 Managing External Relationships | 330 | [KB#621] |
| 6 Project Management Essentials | 615 | [KB#621] |
| 7 Test Project Evaluation and Reporting | 510 | [KB#623] |
| 8 Testing Considerations for Domain and Project Factors (only one objective is examined here) | 270 | [KB#623] |
| 9 Evaluating Effectiveness and Efficiency | 195 | [KB#623] |

The five chapters together are 1920 minutes [calc]. Minutes are whole-chapter allocations; the syllabus gives no per-part total.

Where each objective is examined. Multiple choice may test only K2, K3 and K4 objectives; K5 and K6 objectives can be examined only in the essay component [KB#632]. The multiple-choice half has 14 questions [KB#625]: 12 mandatory ones with the counts below, plus two chosen from three selectable objectives [KB#637]. The essay half draws on the objectives marked below [KB#635].

| Objective | Multiple choice | Essay | Source |
|---|---|---|---|
| OTM-4.2.1 | mandatory, 1 question | no | [KB#637] |
| OTM-4.3.1 | mandatory, 1 question | no | [KB#637] |
| OTM-4.4.1 | selectable, two of three | no | [KB#637] |
| OTM-4.5.1 | mandatory, 2 questions | no | [KB#637] |
| OTM-4.7.1 | not examined (K6) | yes | [KB#635] |
| OTM-6.2.1 | not examined (K6) | yes | [KB#635] |
| OTM-6.2.2 | not examined (K6) | yes | [KB#635] |
| OTM-6.2.3 | not examined (K5) | yes, high priority | [KB#635] [KB#636] |
| OTM-6.2.4 | not examined (K5) | yes, high priority | [KB#635] [KB#636] |
| OTM-6.2.5 | not examined (K6) | yes | [KB#635] |
| OTM-6.2.6 | selectable, two of three | no | [KB#637] |
| OTM-6.3.1 | mandatory, 1 question | no | [KB#637] |
| OTM-7.2.1 | mandatory, 2 questions | no | [KB#637] |
| OTM-7.3.1 | not examined (K6) | yes, high priority | [KB#635] [KB#636] |
| OTM-7.4.1 | not examined (K6) | yes | [KB#635] |
| OTM-7.4.2 | mandatory, 1 question | no | [KB#637] |
| OTM-7.5.1 | not examined (K6) | yes | [KB#635] |
| OTM-7.5.2 | mandatory, 2 questions | no | [KB#637] |
| OTM-7.6.1 | mandatory, 1 question | no | [KB#637] |
| OTM-8.4.1 | mandatory, 1 question | no | [KB#637] |
| OTM-9.2.1 | selectable, two of three | no | [KB#637] |
| OTM-9.4.1 | not examined (K6) | yes | [KB#635] |

The selectable objectives are 4.4.1, 6.2.6 and 9.2.1: two of the three are examined, the examiner chooses, so be ready for all three [KB#637]. The three essays are scenario-based, each covers at least 2 business outcomes, two are answered, and no credit is given for a third [KB#633]. The business outcomes TM 1, TM 4, TM 5, TM 7 and TM 10 must be covered across the set of three essays [KB#634]; the objectives 6.2.3, 6.2.4 and 7.3.1 are recommended in the essays as high priority [KB#636]. How the TM codes map to the unnumbered list of ten outcomes on the ISTQB page is **not confirmed**.

## 4. Core concepts, explained
Each objective has its own heading with its id and level, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording. Each chapter opens with an often-confused table: the exam swaps these pairs on purpose, so learn each pair side by side. The applied objectives (K3 and above) carry a Worked example, a Try it and a Now alone block, in that order; their answers are in the Answer key of section 9. All figures in the blocks are illustrative data.

**Chapter 4: Managing External Relationships (330 minutes) [KB#621]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Turn-key product / third party does all testing | In a turn-key delivery the vendor hands over a developed and tested product; in the second case the internal product is tested by the vendor under your strategy. |
| Service level / quality level | A service level states turnaround and availability (defect fixes, questions, support); a quality level states what the delivered product must achieve (coverage, static analysis, residual defects). |
| Entrance criteria / exit criteria | Entrance criteria decide whether work may start on a delivery; exit criteria decide whether it may leave a stage. |
| Quality gate / schedule milestone | A gate is passed only when measurable criteria are met; a milestone is a date and may pass with the criteria unmet. |
| Tested by the vendor / tested by you | What the vendor claims was tested does not remove your own test level; the more is unknown, the more you test. |

### OTM-4.2.1 Define the third-party relationship regarding testing responsibilities (K3) {#OTM-4.2.1}
Syllabus objective [KB#1153].

A third party may be a paid vendor or another group in the same organization. The usual relationships are: it delivers a finished product; it develops the product but testing is the recipient’s job; it develops a portion that you integrate; it is responsible for all testing of a product you built; or it shares the testing with your team. For a given contract, state in writing who tests what, at which level, with which entrance and exit criteria and who may accept or reject.

*Worked example.* Contract: a vendor builds a mobile booking module and unit-tests it; the insurer’s team does integration, system and acceptance testing.
- Relationship: the third party develops a portion of the product that the recipient integrates
- Vendor: development, unit testing at 85 percent statement coverage, static analysis, release notes naming untested areas
- Recipient: integration, system and acceptance testing, defect triage and the right to reject a drop
- Touch points: weekly drop, shared tracker, one named contact on each side.

*Try it.* The contract says the vendor delivers a finished, tested payment widget, and your team will only run acceptance tests. Which relationship is this and what must the contract still state?

*Now alone.* A supplier writes 30 percent of the code of your product and the contract is silent about testing. List the testing responsibilities you would add.

### OTM-4.3.1 Define suitable SLAs for a project with an external vendor (K4) {#OTM-4.3.1}
Syllabus objective [KB#1154].

A contract item that affects testing is the service level: turnaround of defect fixes by severity, turnaround on questions, support availability and contact method. Alongside sit deliverables (documentation, build schedule, known defects, release notes including areas not ready, sanitized test data) and a quality level (code review, unit coverage, static analysis, acceptable residual defects). If you cannot influence selection, collect metrics that help judge the vendor and improve the next contract.

*Worked example.* External vendor builds a mobile booking module.
- Severity 1 defect: acknowledged in 2 working hours, fix or workaround in 1 working day
- Severity 2: fix in 3 working days; severity 3 and 4: next scheduled build
- Questions: answered in 1 working day; support 08:00 to 18:00 in the overlap of both time zones, with a named contact and a deputy
- Deliverables: a build every Tuesday with release notes naming untested areas, a known-defect list, sanitized test data refreshed monthly
- Quality level: statement coverage of at least 85 percent and static analysis with no open errors before each build; at acceptance 0 severity 1 and at most 2 severity 2 defects with a workaround.

*Try it.* The vendor is 8 time zones away and answers questions in 3 days. Propose an SLA for questions and for support availability.

*Now alone.* Define SLAs for a vendor that hosts your payment test environment: three service items with numbers and one quality level.

### OTM-4.4.1 Discuss communication strategies for a third-party engagement (K2) {#OTM-4.4.1}
Syllabus objective [KB#1155].

Communication depends on product, party, locations, cultures, criticality and past relationship. For an offshore team consider weekly detailed status reports, daily defect reports, regular calls and an agreed written language; use standard defect and test-management tools with published severity and priority schemes; set meeting times across time zones and holidays; include end users and regulators through risk workshops; in agile use daily stand-ups and sprint hand-offs.

### OTM-4.5.1 Determine the level of testing required when a third party delivers part of the product (K4) {#OTM-4.5.1}
Syllabus objective [KB#1156].

Your level of testing depends on what you receive and on what is known about it. A developed and tested product needs acceptance against pre-defined criteria. A developed and unit-tested product needs a review of the coverage metrics before acceptance into integration. A developed but untested product must be treated as not unit-tested, so integration and system testing proceed in full and you track the cost of bypassing unit tests. If the third party does all testing of your product, agree the strategy and manage the effort closely.

*Worked example.* Vendor delivers a developed component with no unit-test evidence.
- Assume no unit testing was done
- Plan full integration and system testing, plus acceptance if needed
- Add hand-off checkpoints; track test escapes and defect trends as cost-of-quality metrics
- Record that 40 blockers were found in the first drop, to support future contracts that give you authority to accept or reject.

*Try it.* The vendor reports 92 percent unit statement coverage but gives no report. What do you do before accepting the drop into integration?

*Now alone.* A vendor’s team does all testing of a module you designed in-house. Determine your internal level of testing and the controls.

### OTM-4.7.1 Create entrance and exit criteria for a third-party project scenario (K6) {#OTM-4.7.1}
Syllabus objective [KB#1157].

Criteria must be measurable, agreed at the start and enforceable, which means the Test Manager needs authority to accept or reject a drop before the criteria are published. Typical examples are exit unit test at a statement coverage level, enter integration after static analysis with no open errors, enter system test with no blocking defects, and exit acceptance with sign-off. Milestones should be demonstrable and tied to criteria, so they act as quality gates.

*Worked example.* A vendor delivers a payment-gateway integration in 3 drops; you own system and acceptance testing and may reject drops.
- Drop acceptance, entry: release notes list untested areas, static analysis shows 0 errors, unit coverage at least 85 percent; exit: smoke suite of 40 tests passes 100 percent and interface contract tests pass
- System test, entry: no open severity 1 or 2 blockers; exit: all high-risk tests executed, at most 2 open severity 2 defects with a workaround, 0 severity 1, 95th percentile response at most 1.5 seconds at 200 users
- Acceptance, entry: system exit signed and test data sanitized; exit: business sign-off by a named acceptor
- Rule: the vendor’s clock stops when a gate fails; escalate after 3 failed drops.

*Try it.* Write one entrance and one exit criterion for integration testing of a vendor drop, each checkable with yes or no.

*Now alone.* Create the criteria set for a 2-drop vendor project: entrance and exit for drop acceptance and for system test, with who may reject.

**Chapter 6: Project Management Essentials (615 minutes) [KB#621]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Estimate / plan | An estimate predicts effort from size, risk and history; a plan places that effort in time with owners and dependencies. |
| Defect estimate / test effort estimate | Defects are estimated separately so that the effort can flex when incoming quality differs from the model. |
| Variance / forecast | Variance is the gap between plan and actual so far; the forecast projects when the work will really finish at the current rate. |
| Change request / impact analysis | A request asks for a change; the impact analysis states what it does to the test estimate and quality. |
| Trade-off / compromise | A trade-off compares options with their effect on quality, schedule, budget and features; the stakeholders decide. |
| Risk likelihood / risk impact | Likelihood is how probable the event is; impact is how much it costs the testing effort; the score is their product. |
| Trigger date / due date | A trigger date is when a contingency must start to reduce the impact; a due date is when the work is expected. |

### OTM-6.2.1 Estimate test effort using at least two prescribed methods (K6) {#OTM-6.2.1}
Syllabus objective [KB#1158].

Use two techniques and compare them, for example risk-based case counts with iterations against a historical ratio of test hours to developer hours. Include time for documentation, test data, set-up of test systems, execution, review, retest and regression, reporting, meetings and training, and list the available hours. Estimate the number of defects separately, from your own history. Commit to a range and write the assumptions.

*Worked example.* Loyalty-programme release: 240 planned test cases (60 high risk, 100 medium, 80 low), about 120 function points, developers plan 2400 hours.
- Method A, design: 240 cases x 1.0 h = 240 h
- Execution: runs = 60 x 3 + 100 x 2 + 80 x 1.3 = 484; 484 x 0.5 h = 242 h
- Defect handling: 120 FP x 1.5 defects per FP = 180 defects x 1.5 h = 270 h; environment and data set-up 60 h
- Subtotal 812 h; overhead about 10 percent = 81 h; total about 893 h
- Method B: test hours were 35 percent of developer hours on 3 similar releases: 2400 x 0.35 = 840 h
- The methods differ by about 6 percent; commit to 870 h, communicate the range 840 to 893 and list assumptions (180 defects, test environment ready on day 5).

*Try it.* 150 cases (30 high, 70 medium, 50 low) with 3, 2 and 1.2 runs each; design 0.8 h per case; execution 0.4 h per run; 60 defects at 1.5 h each; developers plan 1800 h and test hours were 20 percent of developer hours before. Compute both methods.

*Now alone.* 80 cases (20 high, 40 medium, 20 low) with 3, 2 and 1 runs; design 1.0 h; execution 0.5 h per run; 50 defects at 1.0 h; developers plan 700 h and the historical ratio is 30 percent. Compute both and comment.

### OTM-6.2.2 Model defects from historical data (K6) {#OTM-6.2.2}
Syllabus objective [KB#1159].

Use data from similar projects to estimate the number of defects found, resolved and delivered. Take the defect density from past projects, divide by the Defect Detection Percentage to estimate the total, and apply the historical resolution rate. Track actual against the model weekly; large deviations deserve a root-cause analysis (a different team, new technology, a changed process), and the model is updated after each project.

*Worked example.* Three similar past projects found 8.1, 7.4 and 9.0 defects per KLOC in test (mean 8.17) and had a DDP of about 85 percent. New project: 45 KLOC.
- Expected found in test: 8.17 x 45 = 368
- Implied total: 368 / 0.85 = 433; expected escaping: 433 - 368 = 65
- Resolved before release at the historical 90 percent: 368 x 0.9 = 331, about 37 left open.

*Try it.* Past projects found 5.0, 6.0 and 7.0 defects per KLOC with a DDP of 80 percent. The new project is 30 KLOC. Compute found, total and escaping defects.

*Now alone.* Four past projects: 4.0, 6.0, 5.0 and 5.0 defects per KLOC, DDP 90 percent, 80 percent resolved before release. New project 60 KLOC. Compute found, total, escaping, resolved and open defects.

### OTM-6.2.3 Evaluate and adjust the test effort during test control (K5) {#OTM-6.2.3}
Syllabus objective [KB#1160].

Make an estimate, then track adherence: variances show where to look. If testing runs long, ask whether more executions than expected were needed, whether defects arrived above forecast, or whether test-system problems blocked work. If the cause is not testing’s to fix (poor incoming quality), review the hand-offs and propose a process improvement. Evaluation ends with measures: what changes, who decides, what the impact is in risk terms.

*Worked example.* Week 6 of a 10-week execution phase.
- Plan: 60 percent of 240 cases executed (144) and 110 defects found; actual: 42 percent (101 cases), 140 defects, 18 h environment downtime, 12 blocked cases
- Execution variance: 101 - 144 = -43 cases (-30 percent); defects +30 (+27 percent); hours planned 520, actual 430 (-90 h)
- Forecast at the current rate of about 17 cases a week: 139 cases left need about 8 more weeks, so about week 14 instead of week 10
- Measures: an environment support window agreed with operations, a fix-turnaround SLA for severity 1 and 2, drop 15 low-risk cases covered by regression automation, move the 2 highest-risk areas forward, and re-baseline the forecast with the sponsor, offering: extend 2 weeks, add 2 testers, or reduce scope.

*Try it.* Week 4 of 8: plan 50 percent of 200 cases executed (100) and 60 defects; actual 70 cases and 45 defects; 10 h environment downtime. Evaluate and propose measures.

*Now alone.* Week 9 of 12: plan 75 percent of 160 cases (120) and 90 defects; actual 118 cases, 150 defects, no downtime. Evaluate and propose measures.

### OTM-6.2.4 Evaluate the impact of project-wide changes on the test estimate (K5) {#OTM-6.2.4}
Syllabus objective [KB#1161].

Scope, budget, goals or schedule changes all affect testing. Apply the same estimating model to the change: new cases to design and run, defects expected from the new function points, and regression of existing cases that the change touches. Then state the options (cut elsewhere by risk, add resources, move the date). Insist on an impact analysis for every change; if none is done, drive one.

*Worked example.* Week 5: a new gift-card payment type adds 12 function points, with no schedule change. The plan is 870 h, the model gives 2 cases per FP, 0.5 h per run, 2 iterations.
- Design: 12 x 2 = 24 cases x 1.0 h = 24 h; execution 24 x 0.5 x 2 = 24 h
- Defects: 12 x 1.5 x 1.5 h = 27 h; regression of 20 affected cases twice: 20 x 0.5 x 2 = 20 h
- Total 24 + 24 + 27 + 20 = 95 h, about 11 percent of the plan
- Options with the same team and date: cut elsewhere by risk, add resources, or move the date.

*Try it.* A change adds 8 function points at 2 cases per FP; design 1.0 h; execution 0.5 h with 2 iterations; 1.5 defects per FP at 1.5 h; 10 existing cases re-run twice at 0.5 h. Compute the added hours.

*Now alone.* The release date is moved 2 weeks earlier with 4 testers at 40 h a week. Evaluate the impact and give options.

### OTM-6.2.5 Determine trade-offs between quality, schedule, budget and features (K6) {#OTM-6.2.5}
Syllabus objective [KB#1162].

Quality, schedule, budget and features are interdependent. The Test Manager defends quality but must analyse objectively what a change means for it and show stakeholders the impact in plain terms (for example, “cutting testing by one third means these areas get less or no testing”). Use historical data, compare options side by side, recommend one and leave the decision to the stakeholders.

*Worked example.* A date that cannot move.
- A, keep scope and date: system test compressed by 33 percent, reports module untested, high risk there
- B, de-scope the reports module: 90 percent of features, risk contained, all remaining areas tested
- C, move the date by 2 weeks: 100 percent of features, extra cost 18000, risk as planned
- D, add 2 contractors: date fixed, extra cost 26000, ramp-up cost and some risk
- History: the last 2 releases with compressed testing produced 9 and 6 escaped severity 1 defects; recommend B with C as fallback; the stakeholders decide.

*Try it.* Compare keeping scope and date with moving the date by 1 week, if a week costs 9000 and compressing testing has led to 6 escaped severity 1 defects before. What would you recommend and what do you show?

*Now alone.* Determine a trade-off for a mandatory legal feature that arrives 3 weeks late, with a fixed release date: list options with their effect on quality, schedule, budget and features.

### OTM-6.2.6 Define the Test Manager’s role in change management (K2) {#OTM-6.2.6}
Syllabus objective [KB#1163].

The Test Manager tracks all changes that affect estimates and schedules, not only feature changes (a server not delivered for compatibility testing counts), is included in the impact analysis, and reports the effect on testing and quality. In agile projects the mechanisms are lightweight and adaptable, but the questions are the same.

### OTM-6.3.1 Conduct a risk assessment workshop for test-related project risks (K4) {#OTM-6.3.1}
Syllabus objective [KB#1164].

Identify project risks that could affect testing, analyse likelihood and impact, assign an owner, a mitigation and a trigger date (the date by which a contingency must start), and agree controls and reporting. Risks arise across the life cycle: requirements, design, implementation and integration. It is neither possible nor necessary to eliminate all of them.

*Worked example.* Participants: project manager, development lead, operations, product owner, vendor representative, test manager as facilitator. Score likelihood and impact from 1 to 5 and rank by the product.
- Test environment not ready by day 5: L 4, I 5, score 20; mitigation: pre-book and a fallback cloud environment; trigger date day 3; daily environment report
- Vendor drop 2 delayed 1 week: L 3, I 4, score 12; mitigation: SLA and contract tests on a mock; trigger day 12; weekly milestone chart
- Key tester leaves: L 2, I 4, score 8; mitigation: cross-training and a contractor on call.

*Try it.* Score and rank: (a) test data not sanitized in time (L 3, I 4); (b) new build tool unstable (L 2, I 5); (c) requirements change late (L 4, I 3). Which gets the first mitigation owner?

*Now alone.* Conduct a workshop for a 3-week test phase: name participants, 3 risks with scores, a mitigation and a trigger date for the top risk.

**Chapter 7: Test Project Evaluation and Reporting (510 minutes) [KB#623]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Raw data / report | Raw numbers are not a report: a report compares actual to expected, explains the variance and states what to do. |
| Internal report / external dashboard | Internal reports serve the test team and developers in detail; external dashboards serve executives with trends and drill-down. |
| Level of detail / medium | The level of detail follows the audience’s decisions; the medium (dashboard, meeting, e-mail) follows how much interpretation is needed. |
| Pass rate / confidence | A high pass rate may mean weak or easy tests; confidence needs risk coverage and trends. |
| Convergence / progress | Convergence compares opened and closed defects over time; progress compares executed and planned tests. |
| Cause-and-effect diagram / control chart | An Ishikawa diagram looks for causes of a problem; a Shewhart chart shows whether a process is in control. |

### OTM-7.2.1 Determine the most effective metrics to control a test level (K4) {#OTM-7.2.1}
Syllabus objective [KB#1165].

Tracking must be objective, informative, understandable and aimed at the audience’s questions. For a given level choose metrics that answer the control questions of that level: progress against plan, defect discovery and closure trend, coverage of risks, blocked cases. Keep detailed data and clean it; a snapshot hides trends, and wrong completion reports make summaries wrong. Unit coverage is a unit-level metric, not a system-level one.

*Worked example.* System test of a retail release.
- Execution progress against plan (cases executed per week): answers “are we on schedule?”
- Defect discovery and closure trend (convergence): answers “is quality stabilising?”
- Risk coverage (share of risk items with executed tests): answers “is the important part tested?”
- Blocked cases and downtime hours: answers “what stops us?”
- Not chosen: unit statement coverage; it is a unit-level metric.

*Try it.* Choose 3 control metrics for integration testing of a vendor’s drops and justify each in one phrase.

*Now alone.* Choose metrics for an acceptance test run by business users in 2 weeks, with one metric you would not use.

### OTM-7.3.1 Create an effective test results report set for internal use (K6) {#OTM-7.3.1}
Syllabus objective [KB#1166].

Evaluate before you report: compare actual with expected and investigate variances (fifty defects a week instead of a hundred may mean better quality, sick testers or a down environment). Reporting raw data is dangerous. A set contains daily test design and execution status, daily defect status, weekly defect trending, a daily environment report and resource availability. Management metrics may stay in the test team; detailed defect metrics go to development and are summarised for project managers.

*Worked example.* Report set for a 10-week system test.
- Daily one-page status: cases by status, blocked cases and why, environment up-time, top 5 open critical defects; audience: test team and development lead; owner: test lead; source: the test tool
- Weekly defect trend with a convergence line: opened and closed per week; target: closed at least equal to opened by week 8; owner: test analyst
- Weekly planned and actual hours by activity; a risk-to-test coverage matrix; a data-quality log of incorrect result updates.

*Try it.* Design a 4-report set for a 6-week test of a vendor’s drops: name each report, audience, frequency and owner.

*Now alone.* Create the internal report set for a 3-week acceptance test with 5 business testers.

### OTM-7.4.1 Create an accurate, audience-appropriate test status dashboard (K6) {#OTM-7.4.1}
Syllabus objective [KB#1167].

Tailor the dashboard to the audience: executives need trends and visuals, developers need detail. If published, provide drill-down; if presented in a meeting, a presenter can supply detail. Useful elements are current test and defect status, resource and budget reports, a risk-mitigation chart, coverage, defect trends, milestones, project health indicators (red, yellow, green) and a go or no-go recommendation. Reconcile with other reporting managers so the audience is not confused.

*Worked example.* One page for a steering committee.
- Health: overall amber with the reason line “environment downtime and +27 percent defects”
- Progress: executed against planned cases by week (42 percent against 60 percent)
- Risk coverage: the 12 top risks with the percentage of tests executed per risk, red where below 50 percent
- Defect trend: opened and closed per week, open critical count
- Milestones: 3 upcoming dates with forecasts; Decision needed: “choose option B or C by Friday”; each panel links to detail.

*Try it.* List the panels for a one-page dashboard for a release manager who decides go or no-go next week.

*Now alone.* Create the dashboard layout for the development team of a vendor, who need detail rather than summary.

### OTM-7.4.2 Determine the level and media for weekly test reports (K4) {#OTM-7.4.2}
Syllabus objective [KB#1168].

Match the report to the project and the team. A sponsor who reads only a summary needs an executive dashboard, perhaps with a short weekly meeting; developers need the detailed defect report; a vendor may use the shared tracker view. Choose interactive media when interpretation is needed and posted media for routine status.

*Worked example.* Project with 30 people and a sponsor who reads only a summary.
- Sponsor: executive dashboard on the intranet plus a 15-minute weekly meeting
- Developers: the detailed defect report
- Vendor: the shared tracker view.

*Try it.* A project of 8 people sits in one room. What level and medium would you use for the weekly report?

*Now alone.* Determine level and media for a team spread over 3 time zones, with an executive sponsor and a regulator who asks for monthly evidence.

### OTM-7.5.1 Design test results reporting processes and dashboards (K6) {#OTM-7.5.1}
Syllabus objective [KB#1169].

Design the reporting from the life cycle, project and product: who needs what, how sophisticated they are, how often, and from which metrics. Plan the metrics from the start and do not introduce new ones at exit. Each process names owners, data sources, validation, cadence and how decisions are recorded. Interpret results by the phase of the test process: planning, analysis and design, implementation and execution, exit and closure.

*Worked example.* Agile product with a regulated customer.
- Daily: team board and defect list (team)
- Per sprint: a one-page sprint dashboard (product owner, management)
- Monthly: a traceability and risk-coverage report (regulator)
- Metrics planned at the start: risk coverage, escaped defects, automation percentage, cycle time; validation by the test lead before each report; decisions recorded in the tracker.

*Try it.* Design the reporting for a 12-week waterfall project with an executive sponsor, a vendor and a development lead: three outputs with cadence.

*Now alone.* Design the process and dashboards for a safety-related product released every 6 months.

### OTM-7.5.2 Analyze a test situation from a dashboard (K4) {#OTM-7.5.2}
Syllabus objective [KB#1170].

Read a dashboard qualitatively. Do not read percentages alone: if the missing environments serve the highest risks, the order is wrong; a pass rate above expectation may mean weak tests; a collapse in defect discovery with tests unexecuted may mean an environment problem or tests aimed at low-risk areas; heavy maintenance time means changed requirements or code. Check which risks are covered before you report green.

*Worked example.* Dashboard at week 7 of 10.
- 78 percent of tests executed against 70 percent planned; pass rate 96 percent against 85 percent expected
- 0 open critical defects; discovery down to 4 a week from 40; automation 30 percent of executions
- Hasty reading: ahead of schedule and excellent quality
- Better reading: the pass rate above expectation may mean easy tests; discovery collapsed while 22 percent of tests are unexecuted; check whether those are the high-risk tests
- Recommendation: report amber (“quality looks good, confidence is limited by test selection”) and add a 2-day exploratory burst on the unexecuted high-risk areas.

*Try it.* Week 5 of 8: 50 percent executed against 60 planned, pass rate 99 percent, defects found 3 against 30 expected, environment down twice. Give two possible readings and a recommendation.

*Now alone.* Week 8 of 12: 70 percent executed against 66 planned, pass rate 80 percent against 85 expected, 6 open critical defects, discovery rising. Analyze and recommend.

### OTM-7.6.1 Explain why a Test Manager needs basic quality control techniques (K2) {#OTM-7.6.1}
Syllabus objective [KB#1171].

The Test Manager is in a quality control role, so basic statistical tools help. A cause-and-effect (Ishikawa) diagram finds the causes of a problem such as unreliable automated tests. A Shewhart chart shows whether a process stays within its control limits, so a point beyond the limits triggers an investigation instead of blaming people. These techniques turn opinions about the process into data.

**Chapter 8: Testing Considerations for Domain and Project Factors (270 minutes, one objective examined here) [KB#623]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Market demand / ease of maintenance | Market demand argues for an early release; the ease of delivering fixes decides how risky an early release is. |
| Ease of installation / ease of maintenance | Installation is the customer’s effort to adopt the product; maintenance is how easily fixes reach the field. |
| Release decision / release consequence | Business, marketing and product managers decide; the Test Manager must know and report the consequences. |

### OTM-8.4.1 Analyze the business context of deployment and release and its influence on testing (K4) {#OTM-8.4.1}
Syllabus objective [KB#1172].

The Test Manager may or may not have a voice in release decisions but must know the consequences. Market demand can justify releasing before the product is feature-complete, which may require adjusting exit criteria with the project team’s approval. How easily fixes are delivered (automatic download, media, customer download) changes how acceptable an early release is. Installation effort (data conversion, retraining, downtime, selectable fixes that depend on each other) drives the upgrade-path and deployment tests.

*Worked example.* A competitor launched mobile payments last week; product wants to release in 3 weeks with 80 percent of the planned scope.
- Market demand supports a partial release; app-store updates make fixes quick to ship but users adopt them over weeks, so several versions will be in the field
- The payments module needs the full exit criteria because defects affect money
- Influence on testing: relax exit criteria only for non-payment modules (documented and approved), add upgrade-path tests for versions n-1 and n-2, prepare a rollback plan, and report residual risk and known issues before the decision.

*Try it.* A firmware update is installed by customers on site and cannot be pulled back once installed. How does this change the test plan for an early release?

*Now alone.* A SaaS product ships to all users daily with feature flags. Analyze the context and its influence on testing.

**Chapter 9: Evaluating Effectiveness and Efficiency (195 minutes) [KB#623]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Effectiveness / efficiency / satisfaction | Effectiveness asks how well testing was done, efficiency how well value was delivered, satisfaction how it was perceived. |
| Retrospective / blame session | A retrospective brings data and improvement ideas and criticises no person. |
| Cause / symptom | A symptom is the overrun; a cause is the environment outage or the late requirement behind it. |

### OTM-9.2.1 Explain the purpose of tracking effectiveness, efficiency and satisfaction metrics (K2) {#OTM-9.2.1}
Syllabus objective [KB#1173].

Effectiveness metrics ask how well testing was done, efficiency metrics how well value was delivered, and satisfaction metrics how it was perceived. Track them to find improvement opportunities and to monitor ongoing efforts. Beware of behaviour distortion, because people adapt to what is measured, and of upstream influence, because requirements and development quality move test metrics.

### OTM-9.4.1 Manage a project retrospective and formulate improvement plans (K6) {#OTM-9.4.1}
Syllabus objective [KB#1174].

A retrospective assesses how effectively and efficiently the team achieved its objectives and how it felt about it. Rules: open exchange but no personal criticism; bring data, not opinions; bring improvement ideas as well as complaints; bring what went well. A usual structure is set the stage, gather the data, generate insights, decide what to do, close. Success needs a library of data and minutes, a root-cause analysis session and management commitment to act.

*Worked example.* Two-hour session after the loyalty release.
- Set the stage 10 min; gather the data 30 min (estimate 893 h, actual 1010 h, a 13 percent overrun; environment downtime 46 h); generate insights 40 min; decide what to do 30 min; close 10 min; total 120 min
- Insights: lost hours were environment 46 h, requirement rework 38 h and defect retest churn 22 h, together 106 of the 117 extra hours
- Actions with owners and dates: an environment support window (operations, 2 weeks), a requirement review checklist (BA lead, next release), a defect report template (test lead, 1 week); one indicator for each
- Output: an improvement plan stored in the retrospective library, with management commitment confirmed.

*Try it.* A cycle took 220 h against 180 h planned. Lost hours: environment 18, flaky automation 14, late requirement changes 8. Which is the largest cause, what share of the overrun is it, and what action do you propose?

*Now alone.* Plan a 90-minute retrospective for a test-only team after a delayed release: five steps with minutes adding to 90, the data to bring and the expected output.

## 5. How it is done in practice — step by step
| Step | Input | Output | Done when |
|---|---|---|---|
| One. Gather inputs | scope, product risks, history of similar projects, people, environment status | an input sheet with sources | every figure has a source and the gaps are listed |
| Two. Estimate | the input sheet | two estimates and a defect model with assumptions | the methods are compared and the range with assumptions is recorded |
| Three. Build schedule and budget | the estimates | a baseline with measurable milestones and entry criteria for dependencies | the sponsor has approved the baseline |
| Four. Run a risk workshop | the baseline | a risk register with owners, mitigations and trigger dates | every high risk has an owner and a trigger date |
| Five. Agree third-party terms | the contract draft | SLAs, deliverables, quality levels and entrance and exit criteria | the vendor and you both signed the annex |
| Six. Define reporting | stakeholders and their needs | a reporting plan with report set, dashboard, cadence, owners and sources | each audience has a report and metrics are fixed before execution |
| Seven. Execute and control | the baseline and weekly actuals | a weekly control note with variances, causes and measures | every variance has a cause hypothesis and an owner |
| Eight. Handle changes | change requests | an impact analysis and updated estimate per change, with options | the change log shows the hours added and the decision |
| Nine. Report exit status | all results and metrics planned at the start | a summary report and a go or no-go recommendation | no new metric was introduced at the end |
| Ten. Close and learn | the archive and project data | a closure report, reusable cases marked, a retrospective plan | the actions have owners and indicators |

Tools that fit: Jira or Azure DevOps for tests, defects and dashboards, a spreadsheet for estimates and defect models, a scheduling tool for milestones, a wiki for SLAs and criteria, and CI reports as evidence for entrance criteria.

## 6. Illustrative case study
*Worked example.* Illustrative scenario, not a real company. “Riverbank Retail” is rebuilding its checkout with an external vendor. The vendor unit-tests; Riverbank tests integration, system and acceptance. The release date is fixed to a sales season 14 weeks away. The last project overran test execution by 35 percent and the steering committee saw a green dashboard until two weeks before release. The ten steps of section 5 are applied.
- Step one: the input sheet collects 120 function points, history of 3 releases and the vendor’s drop plan
- Step two: two methods agree within 7 percent and a defect model predicts about 300 defects
- Step three: the baseline has entry criteria for each vendor drop
- Step four: a risk workshop scores 14 risks; the vendor-delay risk gets a trigger on week 6 to start contract tests against mocks
- Step five: SLAs for defect turnaround, drop acceptance criteria (unit coverage of at least 85 percent, clean static analysis, a smoke suite of 40 tests) and a joint tracker
- Step six: a daily internal status and a weekly steering dashboard with colour, risk coverage and convergence, with drill-down
- Step seven: in week 7 execution is 12 percent behind and defects 20 percent above the model
- Step eight: a late gift-card change adds about 90 hours; the Test Manager presents four options and the committee de-scopes the reports module
- Step nine: a partial rollout of non-payment features with upgrade-path tests
- Step ten: a retrospective produces an environment support window and a requirement review checklist
- Outcome (illustrative figures): execution finished 4 percent over the estimate (previous project 35 percent over), no severity 1 defect escaped in the first month, and committee decisions came in week 7 instead of week 12
- Lesson: every report compared plan with actual, every variance had a cause hypothesis and every deviation came with options.

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid it | Early warning sign |
|---|---|---|---|
| Single-method estimates | Time pressure | Use at least two methods, compare, list assumptions | One number with no range |
| Defect handling buried in the estimate | It is hard to forecast | Estimate defects separately and track actual against the model | The plan breaks as soon as quality differs from expectation |
| Reporting raw data | The data is available | Evaluate, validate and explain variances before publishing | A figure is later found to be flawed |
| One report for every audience | Convenience | Tailor level, media and visuals; provide drill-down | Executives stop reading the report |
| Accepting third-party drops without criteria | Optimism | Measurable, enforceable entrance and exit criteria and authority to reject | A drop is accepted and then many blockers appear |
| Ignoring project-wide changes | A change request looks small | An impact analysis for each change; drive it if none exists | The estimate is unchanged after a scope increase |
| Reading percentages without context | Dashboards look precise | Look at which risks are covered and why numbers moved | “Everything is green” shortly before release |
| New metrics at exit | Pressure to show more | Plan the metrics at the start | Metrics at the end that nobody tracked |
| A retrospective without data or follow-up | It is easy to skip | Bring data, assign owners, get management commitment | The same issues return in the next retrospective |

## 8. Mentor notes for a fresh QA engineer
- **Learn first.** The phase view of metrics (what a number means in planning, design, execution and exit) and the habit of asking “what could cause this variance?” before reporting a number.
- **Practise this week.** Take your last sprint: compute planned against actual test hours and defects found against expected, and write three possible causes for each gap in a spreadsheet.
- **A junior mistake.** Reporting “nearly all passed” with no mention of which tests failed, which risks are untested or how many cases were blocked.
- **Show it at work.** Offer your lead a one-page weekly view: progress, risk coverage, trend and one decision needed. Keep it consistent for a month.
- **Career fit.** The Expert Level assumes the Foundation and Advanced Test Manager certificates and years of experience; use these tools now and certify later [KB#609] [KB#611].

## 9. Exam preparation
Format: 14 multiple-choice questions in 45 minutes (35 points) plus 2 of 3 scenario essays in 90 minutes (100 points); pass at 88 of 135 points [KB#625] [KB#627] [KB#629] [KB#630]. The 12 mandatory multiple-choice questions follow the counts in section 3 [KB#637]; K5 and K6 objectives appear only in the essays [KB#632] [KB#635].

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are proportional to the allotted minutes of the five chapters: hours = 50 x chapter minutes / 1920 [calc] [KB#621] [KB#623]; chapter 4 gets 9 hours [calc], chapter 6 16 hours [calc], chapter 7 13 hours [calc], chapter 8 7 hours [calc] and chapter 9 5 hours [calc].

**Spaced calendar, eight weeks** (our suggestion). Recall cells are 15 minutes each and are taken from the week’s hours: redo the closed-book prompts of a chapter one, three, seven and fourteen days after you first studied it. The study hours add up to 56 [calc] with the mock and essay week.

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 9 [calc] | chapter 4: third-party relationships, SLAs, levels of testing, criteria | none yet | the Try it blocks |
| 2 | 8 [calc] | chapter 6: estimating and the defect model | week 1 prompts | the Try it blocks |
| 3 | 8 [calc] | chapter 6: control, change, trade-offs, risk workshop | weeks 1 and 2 prompts | the Now alone blocks |
| 4 | 7 [calc] | chapter 7: metrics, internal reports | chapters 4 and 6 mixed | the Try it blocks |
| 5 | 6 [calc] | chapter 7: dashboards, media, reporting design, reading a dashboard | chapters 4, 6, 7 mixed | the Now alone blocks |
| 6 | 7 [calc] | chapter 8 and the release context | all prompts, weakest first | the Now alone blocks |
| 7 | 5 [calc] | chapter 9 and retrospectives | all prompts, weakest first | multiple-choice items of the bank, timed |
| 8 | 6 [calc] | none | the objectives in your error log | three essays under time, then the official sample exam |

**Error log** (copy it, one row per wrong answer or missed rubric line):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ctel-tm-otm-__ | OTM-_.__ | | |

**Ready when:** a fresh run of the 14 multiple-choice items scores at least 11 of 14 [calc] (about 80 percent, above the pass mark because the bank is original) and each essay hits every core rubric line of the key; then sit the official sample exam. A score on this bank is not a score on the exam.

**Traps in the wording.** “Create” and “design” (K6) need artefacts: a table, a dashboard layout, a criteria set. “Evaluate” (K5) needs a judgement with evidence and a recommended measure. “Determine” and “analyze” (K4) need reasoning from the data given. Show the arithmetic.

**Official sample exam.** ISTQB publishes the “CTEL-TM Sample Exam” (Test Management, version 1.0.1): questions (https://istqb.org/?sdm_process_download=1&download_id=3718) and answers (https://istqb.org/?sdm_process_download=1&download_id=3720) [KB#644] [KB#645]. It is one Test Management paper linked from all three TM pages; whether it is specific to the second part is **not confirmed**. Use it as a timed rehearsal; we link it and never copy it.

**Practice.** The original bank in practice/ctel-tm-otm.md has the 14 multiple-choice items of Part 2 [KB#625] with the objective split of the exam table [KB#637], and 3 scenario essays with rubrics in practice/ctel-tm-otm.key.md.

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. A vendor delivers a developed component with no unit-test report. What should the internal team assume? a) It was unit-tested   b) It was not unit-tested   c) Integration testing can be skipped   d) Acceptance testing can be skipped

*Try it.* Taster 2. Three past projects found 6, 8 and 10 defects per KLOC. A new project has 20 KLOC. How many defects do you expect to find in test? a) 120   b) 160   c) 200   d) 240

*Try it.* Taster 3. Which pair of opened and closed defect curves shows that quality is stabilising? a) Opened rising, closed flat   b) Closed above opened for several weeks   c) Both flat at zero from week one   d) Opened above closed with a widening gap

*Try it.* Taster 4. A 90-minute retrospective has set the stage 10 minutes, gather data 25, generate insights 25 and close 10. How many minutes remain to decide what to do? a) 10   b) 20   c) 30   d) 40

*Try it.* Taster 5. Which entrance criterion for a vendor drop can be checked with yes or no? a) The drop looks stable   b) Static analysis shows no open errors   c) The vendor feels ready   d) Testers are available

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- taster 1: b. Treat a developed but untested product as not unit-tested and test fully.
- taster 2: b. Mean (6 + 8 + 10) / 3 = 8 per KLOC; 8 x 20 = 160 [calc].
- taster 3: b. Closed above opened means the backlog is shrinking and quality is converging.
- taster 4: b. 90 - (10 + 25 + 25 + 10) = 20 [calc].
- taster 5: b. A criterion must be measurable; the other options are judgements.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- OTM-4.2.1: Try it: A turn-key delivery; it must state the acceptance criteria, who may reject, the defect turnaround and what the vendor’s own testing covers. Now alone: Unit and component testing and coverage reporting by the supplier; integration and system testing by you; shared defect tool and severity scheme; entrance criteria for each drop; authority to reject; a named contact on both sides.
- OTM-4.3.1: Try it: Questions answered within 1 working day with a named deputy; support window covering at least 3 shared hours a day and an emergency contact for severity 1. Now alone: Environment available 98 percent of the agreed window; outage restored in 4 hours (severity 1); change requests answered in 2 working days; quality level: refreshed with sanitized data every month and a release note per change.
- OTM-4.5.1: Try it: Ask for the coverage report and review the metrics; accept into integration only if it supports the claim, otherwise treat the drop as untested. Now alone: Agree the test strategy and approach, review their test documents, tools and automation, require regular metrics, sample their results with your own system and acceptance tests, and manage the effort more closely.
- OTM-4.7.1: Try it: Entrance: static analysis report with 0 errors attached to the drop. Exit: all interface contract tests pass and no open severity 1 defect. Now alone: A full set has numeric, checkable criteria at both gates (coverage, defects open by severity, tests executed or passed), evidence for each, the named authority who may reject a drop, and the consequence for the schedule.
- OTM-6.2.1: Try it: Method A: design 150 x 0.8 = 120; runs 30 x 3 + 70 x 2 + 50 x 1.2 = 290, execution 290 x 0.4 = 116; defects 60 x 1.5 = 90; total 326 h. Method B: 1800 x 0.20 = 360 h. They differ by about 9 percent; commit to a range of 326 to 360 and list assumptions. Now alone: Method A: design 80; runs 60 + 80 + 20 = 160, execution 80; defects 50; total 210 h. Method B: 700 x 0.30 = 210 h. The two agree, which increases confidence; still record the assumptions and a contingency.
- OTM-6.2.2: Try it: Mean 6.0 per KLOC; found 6.0 x 30 = 180; total 180 / 0.80 = 225; escaping 225 - 180 = 45. Now alone: Mean 5.0; found 300; total 300 / 0.9 = 333; escaping 33; resolved 300 x 0.8 = 240; open 60.
- OTM-6.2.3: Try it: Execution is 30 cases (30 percent) behind; defects per executed case are 0.64 against 0.6 planned (about as expected), so the lower defect count comes from fewer runs, not better quality. Fix the environment window, run high-risk cases first, re-forecast and tell the sponsor. Now alone: Progress is on plan (2 cases behind); defects are 60 above plan (+67 percent), so incoming quality is poor or detection is good (check by severity); the retest and regression load will grow, threatening the exit date. Ask for a fix-turnaround SLA, raise the retest estimate, report the quality risk and offer options.
- OTM-6.2.4: Try it: Cases 16: design 16 h, execution 16 h; defects 8 x 1.5 x 1.5 = 18 h; regression 10 x 0.5 x 2 = 10 h; total 60 h. Now alone: Lost capacity 2 x 4 x 40 = 320 h; the options are to reduce scope by risk (what is not tested and the risk), add testers or automation (ramp-up cost), or accept higher residual risk with an explicit sign-off; present the quality impact for each.
- OTM-6.2.5: Try it: Show both options in risk terms: compression risks repeated escapes (6 before), a week costs 9000; recommend the week if the cost is below the expected cost of escapes, stating the data and leaving the decision to the stakeholders. Now alone: Options: de-scope a low-risk feature (features down, quality kept); compress system test (quality risk); add testers or automation (budget); move the date (schedule). Recommend by risk and history, and let the sponsor choose.
- OTM-6.3.1: Try it: (a) 12, (b) 10, (c) 12; (a) and (c) tie at 12, so choose by trigger date and impact: assign (a) first, then (c), then (b). Now alone: Participants from project management, development, operations and the business with the test manager facilitating; three risks scored by likelihood and impact (for example environment readiness 4 x 5 = 20), an owner, a mitigation and a trigger date, and a place in the weekly report.
- OTM-7.2.1: Try it: Drops accepted against rejected (gate discipline); interface defects opened and closed per week (convergence); percentage of interface cases executed (progress). Now alone: Scenarios executed against planned, defects by severity and status, open critical defects, and sign-off status; not used: automation percentage, which does not answer the control questions of a short manual acceptance.
- OTM-7.3.1: Try it: Daily drop status (test team, daily, test lead); weekly defect trend (developers and vendor, weekly, analyst); gate result sheet per drop (project manager, per drop, test lead); weekly hours and risk coverage (test manager, weekly, test manager). Now alone: A daily one-page scenario status, a daily list of open critical defects, a weekly summary for the sponsor and an end-of-test summary, each with audience, frequency, owner and data source, and a check that the numbers are validated before they are sent.
- OTM-7.4.1: Try it: Overall health with a reason; risk coverage; open critical defects and trend; exit-criteria checklist; milestone forecast; the recommendation and the decision needed. Now alone: Open defects by component and severity with age, failing tests by build, environment status, blocked cases with reasons and the next drop’s acceptance gate; every figure drills down to the test or defect id.
- OTM-7.4.2: Try it: A short stand-up or board review with the test dashboard on the wall; a one-page summary for the manager; detail stays in the tool. Now alone: Sponsor: dashboard with a weekly short call; team: posted detailed report and a call in the overlap; regulator: a monthly formal report from the tool with traceability, archived.
- OTM-7.5.1: Try it: Executive dashboard weekly; vendor drop report per drop; development lead detailed defect report daily, with metrics fixed at the start and validated before sending. Now alone: A full design names stakeholders and needs, metrics set from the start (risk coverage, traceability, escapes), cadence, owners and validation, a formal gate report for release decisions, and a dashboard for the sponsor, with the cost of producing it.
- OTM-7.5.2: Try it: Readings: tests are too easy or aimed at stable areas, or the downtime blocked the risky tests; recommend amber, check risk coverage, add exploratory sessions and a fix for the environment. Now alone: Progress is slightly ahead and the lower pass rate with rising discovery says incoming quality is poor, not that testing is weak; the 6 critical defects threaten exit; recommend red or amber for quality, ask for a fix-turnaround SLA, and plan the retest load.
- OTM-8.4.1: Try it: The cost of a defect is high and fixes are slow, so keep full exit criteria, test installation and upgrade paths thoroughly and avoid releasing before final approval. Now alone: Fixes reach users within hours, so an early release is cheaper to correct; invest in automated regression, monitoring and rollback, test flag combinations, and keep strict criteria only for high-risk areas such as payments or data loss.
- OTM-9.4.1: Try it: The overrun is 40 h; the environment is 18 h, 45 percent of it [calc]; action: an environment support window with an owner and a date, and an indicator such as downtime hours per week. Now alone: Set the stage 10, gather data 25, generate insights 25, decide actions 20, close 10 (total 90); bring the plan against actual, the defect timeline and downtime; output: 3 actions with owners, dates and indicators, and management commitment.

## 10. Sources
1. ISTQB, Certified Tester Expert Level Test Management Operational Test Management (CTEL-TM-OTM) certification page — https://istqb.org/certifications/certified-tester-expert-level-test-management-operational-test-management-ctel-tm-otm/ — retrieved 2026-10-15 — supports [KB#603] [KB#605] [KB#607] [KB#609] [KB#611] [KB#643] [KB#650].
2. ISTQB, Certified Tester Expert Level Syllabus - Test Management, 2011 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3709 — retrieved 2026-10-15 — supports [KB#613] [KB#615] [KB#617] and the objective entries of section 3. The explanations are ours; the worked examples are original.
3. ISTQB, Expert Level Exam Structure and Rules v2.32 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3834 — retrieved 2026-10-15 — supports [KB#625] [KB#627] [KB#629] [KB#630] [KB#631] [KB#632] [KB#633] [KB#634] [KB#635] [KB#636] [KB#637].
4. ISTQB, CTEL-TM Sample Exam, questions — https://istqb.org/?sdm_process_download=1&download_id=3718 and answers — https://istqb.org/?sdm_process_download=1&download_id=3720 — retrieved 2026-10-16 (link only) — supports [KB#644] [KB#645].
5. ISTQB, Expert Level Certification Extension Policy v1.1 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3730 — retrieved 2026-10-15 — supports [KB#646] [KB#647] [KB#648] [KB#649].

## Recall sheet
Closed-book prompts, about a dozen per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 4: Managing External Relationships** [KB#621]

- a) Name three kinds of third-party relationship.
- b) Name three items of a service level agreement.
- c) What is the difference between a service level and a quality level?
- d) Name two communication choices for an offshore vendor. [obj: OTM-4.4.1] [KB#1155]
- e) What do you assume about a developed but untested component?
- f) What authority must the Test Manager have before publishing criteria?
- g) Give one entrance criterion for system test.

**Chapter 6: Project Management Essentials** [KB#621]

- a) Why compare two estimation methods?
- b) Why estimate defects separately?
- c) How do you estimate total defects from found defects and DDP?
- d) Name two causes when testing runs long.
- e) What do you do first in an impact analysis of a change?
- f) Who decides among trade-off options?
- g) Name the role of the Test Manager in change management. [obj: OTM-6.2.6] [KB#1163]
- h) What is a trigger date?

**Chapter 7: Test Project Evaluation and Reporting** [KB#623]

- a) Why not report raw data?
- b) Name three reports of an internal report set.
- c) What do executives need on a dashboard?
- d) When is a meeting better than a posted report?
- e) What can a pass rate above expectation mean?
- f) Which tool finds causes of unreliable automation? [obj: OTM-7.6.1] [KB#1171]
- g) Which chart shows a process out of control? [obj: OTM-7.6.1] [KB#1171]
- h) When must metrics be planned?

**Chapters 8 and 9** [KB#623]

- a) Name two release factors that influence testing.
- b) What do effectiveness metrics ask? [obj: OTM-9.2.1] [KB#1173]
- c) What do efficiency metrics ask? [obj: OTM-9.2.1] [KB#1173]
- d) Name the five steps of a retrospective.
- e) What must a retrospective produce?

## Recall answers
Cover this part until you have answered.

**Chapter 4: Managing External Relationships** [KB#621]

a) turn-key product; vendor develops, you test; vendor develops a portion you integrate; vendor does all testing; shared testing; b) defect fix turnaround by severity; turnaround on questions; support availability; contact method; c) service level is turnaround and availability; quality level is what the delivered product must achieve; d) weekly status reports; daily defect reports; regular calls; agreed language; shared tools; e) that no unit testing was done; f) the authority to accept or reject a delivery; g) no blocking defects and all known defects documented

**Chapter 6: Project Management Essentials** [KB#621]

a) to check each against the other and give a range; b) so that the estimate flexes when quality differs from the model; c) found divided by DDP; d) more executions; more defects than expected; blocked by environment problems; e) apply the estimating model to the change: new cases, expected defects and affected regression; f) the stakeholders; the Test Manager shows the impact; g) track all changes affecting estimates and schedules and be part of the impact analysis; h) the date by which a contingency must start

**Chapter 7: Test Project Evaluation and Reporting** [KB#623]

a) it must be evaluated against expectations and variances explained first; b) daily test status; daily defect status; weekly defect trend; environment report; resource availability; c) trends and visuals with drill-down; d) when interpretation is needed; e) tests are too easy or aimed at stable areas; f) a cause-and-effect (Ishikawa) diagram; g) a Shewhart control chart; h) at the start, never introduced at exit

**Chapters 8 and 9** [KB#623]

a) market demand; ease of maintenance; ease of installation; b) how well testing was done; c) how well value was delivered; d) set the stage; gather data; generate insights; decide what to do; close; e) an improvement plan with owners, dates and indicators
