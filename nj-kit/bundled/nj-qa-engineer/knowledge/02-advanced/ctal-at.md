# Certified Tester Advanced Level Agile Tester (CTAL-AT) v2.0

> **Status:** current. ISTQB lists exams and certification for this syllabus as available from exam providers [KB#70]. The syllabus states that it was formally released by the General Assembly of the ISTQB on 17 April 2026 [KB#67]. Its revision history marks the 2014 version "CT-AT v1.0 (2014)" as "First version (superseded)" and gives the new version the remark "Revamp & repositioning" [KB#69].
> **Name check (important):** the name you gave exists exactly as written [KB#65]. Do not confuse it with **CTAL-ATT**, titled "Certified Tester Advanced Level Agile Technical Tester (CTAL-ATT)" [KB#105], a separate product. ISTQB has put a sunset notice on it: exams and training are available until 6 May 2027 for English [KB#107] and until 6 November 2027 for non-English [KB#109], and candidates seeking Agile testing knowledge are pointed to the Agile Tester syllabus of this page [KB#110]. If a job advert or a course says "Agile Technical Tester", it is the sunsetting product.
> **Level:** Advanced   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 40 questions, pass mark 34 points, 90 minutes [KB#74] [KB#76] [KB#80]
> - compare the test types done during and after an iteration, decide when to run end-to-end tests, and differentiate the regression approaches (K2)
> - compare generalization with specialization, motivate business representatives to test, and explain the whole team approach and tissue testers (K2)
> - outline a project test strategy with the testing quadrants, and select improvement measures from metrics (K4)
> - explain storyboarding, testboarding and example mapping, and apply user story slicing to get testable stories (K2, K3)
> - analyze user stories and epics to create test charters (K4), and apply exploratory testing (K3)
> - explain test heuristics, mnemonics, tours, mob testing, pair testing and vibe testing (K2)
> - use test smells to evaluate the quality of test cases (K3)

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name / code / version | ISTQB Certified Tester Advanced Level Agile Tester (CTAL-AT), Version 2.0 | [KB#65] |
| Release date | 17 April 2026 | [KB#67] |
| Prerequisite | CTFL v4.0 or previous versions is required | [KB#72] |
| Exam | 40 questions · 52 points · pass mark 34 points · 90 minutes, +25% for non-native language | [KB#74] [KB#78] [KB#76] [KB#80] |
| Pass rule | the ISTQB exam rules require at least 65% [KB#81]; 34 / 52 = 65.4% is our arithmetic, the page prints points only [calc] | [KB#81] |
| Question weight | the exam has 40 questions [KB#74] for 52 points [KB#78], so some questions carry more than one point; how many points a harder question carries on this exam is not confirmed | [KB#74] [KB#78] |
| Minimum accredited training | 13 hours of instruction divided over at least two days [KB#83]; the six chapter times add up to 780 minutes, which is 13 hours [calc] | [KB#83] |
| Learning objectives | 31 in total: no K1, 25 K2, 3 K3, 3 K4 (counted from this page's section 3 [calc]; the syllabus states that no K1 objective is present [KB#98]) | [KB#98] |
| Business outcomes | 8, coded CTAL-AT-BO1 to CTAL-AT-BO8 | [KB#100] |
| Official sample exam | 'ISTQB CTAL-AT Sample Exam Questions v2.0', listed for download (link only) | [KB#103] |

Two numbers to hold from the start: the exam has **40 questions for 52 points**, and **only 6 of the 31 objectives are above K2** [calc]. They are K3 in story slicing, exploratory testing and test smells, and K4 in strategy with the quadrants, improvement measures and charter creation. That is where the extra points are.

## 2. Who it is for, and how to study this page
The syllabus is written for testers and developers who work on Agile projects, and for product owners, Scrum Masters, business analysts and quality managers who want to understand Agile testing. If you work in sprints, you already live in what this certificate describes. For a fresh QA engineer it is the bridge between "I execute test cases" and "I help a team build the right thing without a test phase".

The syllabus pushes four themes: quality is a team responsibility, testing starts before code (shift left), exploratory and collaborative techniques sit next to automation, and the strategy is chosen from the testing quadrants instead of copied from a template. It also names two current realities: AI-assisted requirements analysis and "vibe testing" of AI-generated code. Be honest about the prerequisite: this is an Advanced exam with K4 (analyze) items, so do CTFL first and have at least one real sprint behind you.

How to study this page:
1. Read the At a glance and Syllabus map sections once to see the shape: six chapters, one table of objectives.
2. Work through the Core concepts section chapter by chapter. Each objective has its own heading with its id, and its first line cites the verified entry. The text after it is our explanation, not the syllabus wording.
3. Do every Try it and Now alone block with a pencil, then check yourself against the answer key in section 9 only afterwards.
4. Sit the practice bank (practice/ctal-at.md) against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book. The calendar in section 9 says when.

## 3. Syllabus map
Minutes are the minimum accredited-training time per chapter; they also show where the exam weight sits. The last column is the number of exam questions for the chapter, with the K-level split, from the Exam Structures & Rules tables. The syllabus has no K1 objective [KB#98].

| Ch. | Title | Minutes | Share of 780 [calc] | Exam questions and K split |
|---|---|---|---|---|
| 1 | Test Strategy and Test Approach Challenges | 60 [KB#85] | 7.7% [calc] | 5 [KB#1864]: K2 = 5, K3 = 0, K4 = 0 |
| 2 | People and Teams | 60 [KB#86] | 7.7% [calc] | 5 [KB#1865]: K2 = 5, K3 = 0, K4 = 0 |
| 3 | Test Management and Test Process Improvement | 210 [KB#87] | 26.9% [calc] | 7 [KB#1866]: K2 = 5, K3 = 0, K4 = 2 |
| 4 | Shift Left | 135 [KB#88] | 17.3% [calc] | 9 [KB#1867]: K2 = 7, K3 = 2, K4 = 0 |
| 5 | Agile Approaches and Test Techniques | 285 [KB#89] | 36.5% [calc] | 12 [KB#1868]: K2 = 7, K3 = 4, K4 = 1 |
| 6 | Test Automation and Test Tools | 30 [KB#90] | 3.8% [calc] | 2 [KB#1869]: K2 = 2, K3 = 0, K4 = 0 |

Shares are rounded to one decimal, so they add up to 100.0% [calc]. The six chapter question counts add up to 40, the exam size [calc]. Chapters 3 and 5 are 63.5% of the training minutes and contain all three K4 objectives and two of the three K3 objectives [calc]. The keywords listed under each chapter heading in the syllabus are examinable at K2 even where no objective names them.

The business outcomes are coded CTAL-AT-BO1 to CTAL-AT-BO8 [KB#100]; the one our sources quote in full is "work with - and share information with - other team members using effective communication styles and channels" [KB#102]. The other seven are not quoted in the verified entries, so this page does not paraphrase them.

Every learning objective of the syllabus, with its level and its verified entry (the syllabus prints the id as AT-x.y.z in the exam tables, and as CTAL-AT-x.y.z in its chapter lists):

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| AT-1.1.1 | K2 | Compare test types to be performed during and after an iteration | [KB#1676] |
| AT-1.2.1 | K2 | Explain when end-to-end testing should be performed | [KB#1677] |
| AT-1.3.1 | K2 | Compare the benefits and drawbacks of formal testing and holistic testing | [KB#1678] |
| AT-1.4.1 | K2 | Differentiate among regression test approaches | [KB#1679] |
| AT-2.1.1 | K2 | Compare generalization and specialization within a team | [KB#1680] |
| AT-2.1.2 | K2 | Give examples of how to motivate business representatives to perform test activities | [KB#1681] |
| AT-2.1.3 | K2 | Summarize how the whole team approach can assist the development team | [KB#1682] |
| AT-2.2.1 | K2 | Explain how and when to use tissue testers | [KB#1683] |
| AT-3.1.1 | K2 | Summarize how to perform test planning in Agile software development | [KB#1684] |
| AT-3.1.2 | K4 | Outline a project test strategy using testing quadrants | [KB#1685] |
| AT-3.2.1 | K2 | Explain how to perform test monitoring and test control in Agile software development | [KB#1686] |
| AT-3.3.1 | K2 | Compare the different types of coverage that can be used for test reporting in Agile software development | [KB#1687] |
| AT-3.4.1 | K4 | Select appropriate test process improvement measures based on metrics in Agile software development | [KB#1851] |
| AT-3.4.2 | K2 | Explain how to perform test process improvement in Agile software development | [KB#1852] |
| AT-4.1.1 | K2 | Give examples of how testware can be used as a form of requirements | [KB#1688] |
| AT-4.1.2 | K2 | Explain how storyboarding and testboarding can be used to increase the quality of the test basis | [KB#1849] |
| AT-4.1.3 | K2 | Explain how example mapping can be used to increase the quality of the test basis | [KB#1850] |
| AT-4.1.4 | K2 | Give examples of how biases can negatively affect the product quality | [KB#1689] |
| AT-4.1.5 | K3 | Apply user story slicing to achieve testable user stories | [KB#1690] |
| AT-4.2.1 | K2 | Explain how requirements engineering supports shift left | [KB#1691] |
| AT-5.1.1 | K2 | Explain test heuristics | [KB#1692] |
| AT-5.1.2 | K2 | Give examples of test mnemonics related to testing in Agile software development | [KB#1693] |
| AT-5.1.3 | K2 | Explain test tours | [KB#1694] |
| AT-5.1.4 | K4 | Analyze user stories and epics to create test charters | [KB#1695] |
| AT-5.1.5 | K3 | Apply exploratory testing to support testing in Agile software development | [KB#1696] |
| AT-5.2.1 | K2 | Explain mob testing | [KB#1697] |
| AT-5.2.2 | K2 | Explain pair testing | [KB#1698] |
| AT-5.2.3 | K2 | Explain vibe testing | [KB#1699] |
| AT-5.3.1 | K3 | Use test smells to evaluate the quality of test cases | [KB#1700] |
| AT-6.1.1 | K2 | Distinguish between different test automation approaches applicable to Agile software development | [KB#1701] |
| AT-6.2.1 | K2 | Give examples of test tools helpful in Agile testing | [KB#1702] |


## 4. Core concepts, explained
Each objective has its own heading with its id and level, so a bank item can refer to it, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording. The syllabus builds on the Agile Manifesto and on the Agile Testing Manifesto: *testing throughout* over testing at the end, *preventing* defects over finding defects, *testing understanding* over checking functionality, *building the best system* over breaking the system, and *team responsibility* for quality over tester responsibility. Anyone on the team can perform testing; it is a role, not a job title.

**Chapter 1: Test Strategy and Test Approach Challenges (60 minutes) [KB#85]; exam: 5 questions, K2 = 5, K3 = 0, K4 = 0 [KB#1864]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Testing during the iteration / after the iteration | During: tests of the new stories against their criteria. After: integration across teams, full non-functional testing, system-level regression and end-to-end tests. |
| End-to-end tests / consumer-driven contract tests | End-to-end tests need the whole environment; contract tests check each side of an interface against the agreed expectations and need no full environment. |
| Formal testing / holistic testing | Formal derives cases from defined requirements (traceable, repeatable); holistic is a continuous, whole-system view with several perspectives. They complement each other. |
| Incremental / risk-based regression | Incremental runs an automated subset on every change; risk-based decides in workshops where regression effort goes at all. |
| Exploratory / collaborative regression | Exploratory: testers explore feature interactions continuously. Collaborative: the whole team walks through critical flows, for example in a bug bash. |

### AT-1.1.1 Compare test types to be performed during and after an iteration (K2) {#AT-1.1.1}
Syllabus objective [KB#1676].

During the iteration the team does functional testing against the acceptance criteria, limited non-functional checks of the new features (basic performance, usability or security), white-box testing in test-driven development, black-box testing against the story criteria (ATDD), and time-boxed exploratory sessions. After the iteration the testing widens: functional testing across integrated features and teams, full non-functional testing on a staging environment, broader exploratory and usability testing, and system-level regression and end-to-end tests. The split is a decision, and it is written into the Definition of Done and the test approach, so that "done" in the iteration does not silently mean "tested" at system level.

### AT-1.2.1 Explain when end-to-end testing should be performed (K2) {#AT-1.2.1}
Syllabus objective [KB#1677].

End-to-end tests are costly to maintain, slow, and give poor diagnostic feedback, so they are used where they add value: critical user journeys, distributed systems, third-party dependencies, and mostly near a release. Three decision factors apply: the *risk* (impact and likelihood of a system-level failure), the *feedback time*, and the *maturity of the CI/CD pipeline*; with good monitoring, feature toggles and A/B testing, part of the confidence can move to production. The test pyramid stays valid. In a microservice landscape the cheaper alternative is **consumer-driven contract testing**: consumers define their expectations, providers verify them, no full environment is required. It complements a small set of end-to-end tests and does not replace them.

*Worked example.* A checkout touches the shop, a payment provider and a stock service.
- Risk: high, because money moves. Feedback: one end-to-end run takes 25 minutes. Pipeline: mature, with canary releases.
- Decision: contract tests between the shop and the stock service in every build; two end-to-end journeys (pay by card, pay on delivery) before each release; canary release and production monitoring for the rest.
- Not twenty end-to-end tests: 20 runs of 25 minutes would be about 8 hours of feedback time for one release.

### AT-1.3.1 Compare the benefits and drawbacks of formal testing and holistic testing (K2) {#AT-1.3.1}
Syllabus objective [KB#1678].

**Formal testing** derives test cases from defined requirements. Benefits: traceability, alignment with coverage metrics, repeatability, easy automation, conformance. Drawbacks: rigidity, dependence on a flawed test basis, missing the unexpected, late feedback, low cognitive engagement. **Holistic testing** (Gregory) is a system-wide, continuous view with customer, team and organisational perspectives. Benefits: several perspectives at once, "first time right" quality, continuous testing (verification plus validation). Drawbacks: loss of focus, hard to measure, needs a culture change, blurred accountability, weak for regulated contexts, harder to automate. The syllabus answer is "complementary": formal testing for critical components and regulatory requirements (and automate it), holistic testing for general quality control, early feedback and complex scenarios.

### AT-1.4.1 Differentiate among regression test approaches (K2) {#AT-1.4.1}
Syllabus objective [KB#1679].

The exam asks you to tell five approaches apart:

| Approach | Core idea | Typical trigger |
|---|---|---|
| Incremental | An automated subset runs on every commit, chosen by the impact, likelihood, location and dependencies of the change | each commit or integration |
| Risk-based | Frequent risk workshops decide where regression effort goes, and where automation is not worth it | planning and refinement |
| DevOps-oriented | Regression woven into the pipeline: smoke tests as quality gates, high-priority tests after deployment, feature toggles, canary releases, observability | each deployment |
| Exploratory | Testers explore feature interactions continuously to find unexpected regressions | regular intervals |
| Collaborative | Bug bashes and whole-team walkthroughs of critical flows; time-boxed, good while automation is immature | before a release |

Lightweight traceability (tagging tests to stories in the backlog tool) tells you which tests to rerun after a change. The mnemonic **RCRCRC** (Recent, Core, Risky, Configuration, Repaired, Chronic) helps choose regression conditions.

**Chapter 2: People and Teams (60 minutes) [KB#86]; exam: 5 questions, K2 = 5, K3 = 0, K4 = 0 [KB#1865]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Generalist / specialist | A generalist has broad skills and removes bottlenecks; a specialist has depth (exploratory testing, automation, usability) and stays needed. Agile testers are usually T-shaped: both. |
| Tissue tester / team tester | A tissue tester is a temporary outsider giving fast, informal fresh-eyes feedback, used once; a team tester knows the design. |
| Whole team approach / tester responsibility | Quality belongs to the whole team; the tester supports and coaches rather than owns the checking. |
| Business-facing tests / technology-facing tests | The first are written in the language of the business (ATDD, BDD, examples); the second check the technical behaviour of components. |

### AT-2.1.1 Compare generalization and specialization within a team (K2) {#AT-2.1.1}
Syllabus objective [KB#1680].

Agile testers are typically T-shaped: deep testing expertise plus broad knowledge of coding, business analysis and DevOps. Generalization reduces bottlenecks and raises resilience; specialists remain for exploratory testing, test automation and usability. Mob programming and mob testing blur the roles. Context decides: regulated domains lean toward specialists, lean start-ups toward generalists.

### AT-2.1.2 Give examples of how to motivate business representatives to perform test activities (K2) {#AT-2.1.2}
Syllabus objective [KB#1681].

Involve them early in acceptance criteria and business-facing tests; use ATDD, BDD and specification by example; make testability part of refinement; show dashboards of coverage, defect trends and risk, plus business metrics such as customer satisfaction, support cost and feature adoption; have them define "done"; invite them to bug bashes and usability sessions; recognise their contribution in retrospectives and demos.

### AT-2.1.3 Summarize how the whole team approach can assist the development team (K2) {#AT-2.1.3}
Syllabus objective [KB#1682].

Early feedback lowers the cost of a defect. Testers help clarify criteria by example, coach developers in component and component-integration testing, contribute to code reviews from a risk view, and involve operations and security early. The point is shared ownership: developers test, testers coach, and neither waits for the other at the end of the sprint.

### AT-2.2.1 Explain how and when to use tissue testers (K2) {#AT-2.2.1}
Syllabus objective [KB#1683].

Tissue testers (fresh-eyes testers) are temporary testers from outside the team who give fast, informal feedback. They are most useful early in design and typical in volatile fields such as games. The rules: do not explain too much, never reuse the same person once they have seen the design, expect feedback to vary by person, and treat the practice as something that precedes or complements structured testing, never replaces it.

**Chapter 3: Test Management and Test Process Improvement (210 minutes) [KB#87]; exam: 7 questions, K2 = 5, K3 = 0, K4 = 2 [KB#1866]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Iteration planning / release planning | Iteration planning refines criteria and picks test types for the stories at hand; release planning assesses quality risks across the scope and sets release-level objectives and the regression plan. |
| Quadrant 1 / quadrant 2 | Both support development; quadrant 1 is technology-facing (component tests), quadrant 2 is business-facing (functional tests, examples, prototypes). |
| Quadrant 3 / quadrant 4 | Both critique the product; quadrant 3 is business-facing (exploratory, usability, acceptance), quadrant 4 is technology-facing (performance, security, compatibility, reliability). |
| Requirements coverage / code coverage | The first links acceptance tests to stories; the second measures executed code and never proves quality alone. |
| Metric as feedback / metric as target | Feedback is discussed and traced to a goal (GQM); a target is gamed. Only genuine KPIs are targets. |

### AT-3.1.1 Summarize how to perform test planning in Agile software development (K2) {#AT-3.1.1}
Syllabus objective [KB#1684].

Planning happens at two levels. In *iteration planning* testers run risk-storming sessions, define high-level test conditions, refine acceptance criteria, pick test types, levels and techniques, make sure environments and data are stable from day one, and confirm the Definition of Done. In *release planning* they assess quality risks across the scope, set release-level test objectives, spot dependencies and environment constraints, estimate the effort (metrics-based and expert-based), outline a strategy covering at least functional and non-functional testing and the regression plan, and agree a release-level Definition of Done.

### AT-3.1.2 Outline a project test strategy using testing quadrants (K4) {#AT-3.1.2}
Syllabus objective [KB#1685].

The quadrants group tests by two criteria: does the test face the business or the technology, and does it support the team's development or critique the product? Quadrant 1 is technology-facing and supports development (component tests). Quadrant 2 is business-facing and supports development (functional tests, examples, simulations, prototypes). Quadrant 3 is business-facing and critiques the product (exploratory, usability, user acceptance). Quadrant 4 is technology-facing and critiques the product (performance, security, compatibility, reliability). To outline a strategy at K4 you name the context factors and say what each pushes you towards:

| Context factor | Pushes the strategy towards |
|---|---|
| Legal or safety domain (finance, health, aviation) | quadrants 2 and 4: traceable, structured, auditable |
| Short release cycles, continuous delivery | heavy automation in quadrants 1 and 4 (component, API, smoke) |
| Longer milestone releases | more manual quadrant 3: exploratory, usability, acceptance |
| Low observability | more quadrant 2 simulations and prototypes |
| Early-stage, fast-changing product | quadrant 3 exploratory first, not exhaustive coverage |
| Mature product, rising regression risk | more quadrant 1 and 2 automation, coverage-based and data-driven tests |
| No modern CI/CD, no test doubles | limited to manual quadrant 3; compensate with exploratory coverage and feature toggles |
| Risk-averse culture | process-heavy quadrant 2: boundary values, state transition, decision tables, documented coverage |
| Customer feedback and production telemetry | extends quadrants 3 and 4 into production: A/B tests, telemetry |

*Worked example.* A healthcare appointment app releases weekly, has CI in place, must give the regulator evidence, and has a team of 5 with one tester; support tickets are rising.
- Factors: legal domain, short cycles, mature CI, rising tickets.
- Quadrant 1: automated component and API tests in every build, because weekly releases demand it.
- Quadrant 2: acceptance criteria as executable BDD scenarios, with boundary values and decision tables for the regulated booking rules (auditable traceability).
- Quadrant 3: 2 time-boxed exploratory sessions per sprint with charters from the riskiest stories, plus user acceptance with clinic staff before release.
- Quadrant 4: smoke tests as pipeline gates and a nightly security and performance scan. Revisit in each retrospective.

*Try it.* A start-up ships a new mobile game update every day; the product changes fast, there is no regulator, and the team has CI and test doubles for the server.
- Factors so far: fast-changing early-stage product (quadrant 3 first), short cycles (automation in quadrants 1 and 4).
- Finish: say what you put in quadrant 2, and what you would leave out for now.

*Now alone.* A bank's loan system has releases every 3 months, a strict auditor, no CI pipeline yet, and low observability in production. Outline the strategy for each of the four quadrants in one line each, and name the quadrant that will be hardest to fill and why.

### AT-3.2.1 Explain how to perform test monitoring and test control in Agile software development (K2) {#AT-3.2.1}
Syllabus objective [KB#1686].

Monitoring uses lightweight, visible metrics (burn-down charts, cumulative flow diagrams, dashboards) that show trends in defect discovery, automation coverage, exploratory findings and production data. Control is exercised by the whole team in stand-ups, reviews and retrospectives, mostly at story level, not by a manager reading a report at the end.

### AT-3.3.1 Compare the different types of coverage that can be used for test reporting in Agile software development (K2) {#AT-3.3.1}
Syllabus objective [KB#1687].

*Requirements coverage*: acceptance tests linked to stories, natural with ATDD and BDD. *Code coverage*: use selectively, never as a proxy for quality, and combine it with fault seeding or assertion-quality reviews. *Exploratory coverage*: charters completed, session-based test management, which personas and scenarios were explored. *Infrastructure and environment coverage*: platforms, configurations, APIs. *Operational coverage*: what monitoring shows in production. Metrics are talked through, not just consumed: resist the illusion of completeness.

### AT-3.4.1 Select appropriate test process improvement measures based on metrics in Agile software development (K4) {#AT-3.4.1}
Syllabus objective [KB#1851].

Metrics are feedback, not targets, except genuine KPIs. The syllabus gives symptom-to-action pairs that you must be able to select from:

| Metric signal | Likely cause | Candidate improvement |
|---|---|---|
| Defect detection percentage falls | weak exploratory testing or too little automation | better charters, session-based test management, observability tooling |
| Tests fail from unstable environments | environment management | service virtualisation, containers |
| Long defect cycle time | silos, weak collaboration | whole-team triage, testers in refinement |
| Low coverage on critical paths | weak component and integration tests | strengthen quadrant 1, rebalance the pyramid, but check the tests give real insight |
| High failure rate, low defect yield | fragile or redundant tests | refactor with page objects or test data builders |
| High mean time to repair or many production escapes | missing alerts, unexplored operations | canary releases, feature toggles, dark launches, chaos testing |

Use **GQM (Goal-Question-Metric)** so every metric traces to an objective.

*Worked example.* Defect detection percentage is the defects found before release divided by all defects found, before and after release.
- Sprint 8: 41 defects found in testing, 9 escaped. DDP = 41 / 50 = 82%.
- Sprint 10: 36 found in testing, 14 escaped. DDP = 36 / 50 = 72%. Falling for two sprints, with automation share unchanged.
- Row to use: DDP falls, so the likely cause is weak exploratory testing or too little automation. Select: better charters and session-based test management first, because the automation share did not change.

*Try it.* The nightly suite fails on 14 of 60 runs, and 11 of those 14 failures are timeouts when the test database is not ready.
- Signal: tests fail from unstable environments (not from product defects).
- Finish: name the row of the table, the likely cause, and one candidate improvement from the row.

*Now alone.* A dashboard shows: defect cycle time grew from 3 days to 9 days over 4 sprints; coverage on payment code is 90%; the fail rate of the suite is 2%. Select the one signal that needs an improvement measure, justify it with the table, and pick the measure.

### AT-3.4.2 Explain how to perform test process improvement in Agile software development (K2) {#AT-3.4.2}
Syllabus objective [KB#1852].

Use test-specific retrospectives, a baseline assessment, joint risk workshops and strong CI/CD feedback. Treat each improvement as a hypothesis and run small experiments with careful, visible metrics; never rank teams against each other. Tools such as value stream mapping, PDCA and causal loop diagrams help, and resistance to change is addressed openly.

**Chapter 4: Shift Left (135 minutes) [KB#88]; exam: 9 questions, K2 = 7, K3 = 2, K4 = 0 [KB#1867]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Storyboard / testboard | A storyboard shows a user journey as scenes; a testboard shows, per feature, the acceptance criteria and the main and alternative scenarios. |
| Yellow / blue / green / red card | Yellow is the story, blue a business rule, green an example of a rule, red an open question. |
| Slicing by workflow / by interface | Workflow slices follow task steps; interface slices separate an API story from a UI story. |
| Confirmation bias / anchoring / conformity | Seeking only confirming tests; fixing on the first interpretation; deferring to dominant voices. |
| Elicitation / analysis / specification / validation | Gathering needs; finding ambiguity and conflict; writing stories and models; checking them with reviews and prototypes. |

### AT-4.1.1 Give examples of how testware can be used as a form of requirements (K2) {#AT-4.1.1}
Syllabus objective [KB#1688].

User stories with criteria, BDD scenarios, examples, charters, contracts and automated tests can be living requirements. Executable specifications double as enduring regression tests. In DevOps, monitoring logs and customer analytics can become testable hypotheses.

### AT-4.1.2 Explain how storyboarding and testboarding can be used to increase the quality of the test basis (K2) {#AT-4.1.2}
Syllabus objective [KB#1849].

A storyboard shows a user journey as scenes; it reveals assumptions and missing flows. A testboard visualises, for each feature, the acceptance criteria plus the main and alternative scenarios, so that testers, developers and the business share terminology and priorities before any code exists.

### AT-4.1.3 Explain how example mapping can be used to increase the quality of the test basis (K2) {#AT-4.1.3}
Syllabus objective [KB#1850].

Example mapping (Wynne) uses four card colours: yellow is the story, blue the business rules, green the examples that illustrate rules, red the questions. Too many red cards means the team does not know enough yet. Many blue cards, or one rule with many green cards, means the story is big, so slice it. Expiry of the time box is itself a signal.

*Worked example.* Story (yellow): "As a member I can redeem loyalty points at checkout."
- Rules (blue): points are worth 0.01 each; at most half of the basket can be paid with points; points expire after 12 months.
- Examples (green) under rule 2: basket 80, member has 10000 points (value 100) pays 40 with points and 40 by card; basket 80, member has 2000 points (value 20) pays 20 with points and 60 by card. Under rule 3: points earned 13 months ago are not usable.
- Questions (red): can points be used on discounted items? Are shipping costs part of the basket? Are points returned when an order is cancelled?
- Each green card is a ready acceptance test and a boundary hint (exactly half, exactly 12 months); the red cards go back to the product owner before sprint planning.

### AT-4.1.4 Give examples of how biases can negatively affect the product quality (K2) {#AT-4.1.4}
Syllabus objective [KB#1689].

*Confirmation bias*: only tests that confirm the expected behaviour are written. *Anchoring*: early happy-path stories fix the team on one interpretation. *Conformity bias*: the team defers to dominant voices. Mitigations: diversity of thought, exploratory sessions, psychological safety, debriefs, pair testing, tissue testers and root cause analysis.

### AT-4.1.5 Apply user story slicing to achieve testable user stories (K3) {#AT-4.1.5}
Syllabus objective [KB#1690].

Slice along six dimensions: *workflow* (by task step), *data complexity* (simplest data first), *interface* (an API story before the UI story), *scenario* (most common first), *vertical* (a thin slice across all layers; revert to scenario or workflow slicing if it grows) and *constraints* (assume the happy condition first and split off the failure, for example "user is logged in" first, authentication failure later). The rule that is examined: rewrite the acceptance criteria per slice and never copy-paste them, and the criteria of all slices together must cover the original story. Testability is the primary criterion: can the slice be validated independently, are its criteria clear, can business-facing tests be made from it?

*Worked example.* Epic: "As a customer I can pay for my order." It is too large for one iteration.
- Slice 1, scenario and data (simplest first): pay the full amount by card with valid data. Criteria: valid card gives order confirmed and receipt e-mailed.
- Slice 2, constraint: card declined. Criteria: clear message, order stays unpaid, no duplicate charge.
- Slice 3, workflow variant: pay on delivery. Criteria: order confirmed, payment status "due on delivery".
- Slice 4, interface: the payment API contract, a backend story with API tests before any UI.
- Check: each slice has 2 to 4 narrow criteria that can be tested in the iteration, and no criterion is copied between slices.

*Try it.* Epic: "As a student I can upload my assignment." First slice given: upload one PDF under 5 MB (scenario slicing, simplest first).
- Finish: give a second slice by constraint (what goes wrong), a third slice by data complexity, and two criteria for the second slice that are not in the first.

*Now alone.* Epic: "As a traveller I can search flights and filter the results." Produce 4 slices, name the dimension of each, write two new criteria for each slice, and check that the union covers the epic.

### AT-4.2.1 Explain how requirements engineering supports shift left (K2) {#AT-4.2.1}
Syllabus objective [KB#1691].

Four activities support shift left: *elicitation* (interviews, workshops, prototyping, continuous in refinement), *analysis* (ambiguities, conflicts, dependencies), *specification* (stories and epics; use cases, BPMN or state diagrams when more structure is needed; glossaries) and *validation* (reviews, prototypes, models). AI and LLM tools can help find ambiguities and propose scenarios; evaluate them critically and use them to augment, not replace, human collaborative analysis.

**Chapter 5: Agile Approaches and Test Techniques (285 minutes) [KB#89]; exam: 12 questions, K2 = 7, K3 = 4, K4 = 1 [KB#1868]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Heuristic / mnemonic | A heuristic is a rule of thumb that may fail; a mnemonic is a memory aid that packages a heuristic (SFDIPOT, FEW HICCUPPS). |
| Test charter / test case | A charter gives a mission and scope to explore; a test case prescribes steps and an expected result. |
| Mob testing / pair testing | Mob: a whole group at one screen with a moderator, navigator and driver. Pair: two people at one workstation. |
| Navigator / driver | The navigator decides what to do next; the driver types the mob's instructions. |
| Vibe testing / exploratory testing | Vibe testing validates intent against AI-generated code; exploratory testing is simultaneous learning, design and execution of any product. |
| Test smell / defect | A smell is a weakness in the test case itself (ambiguous steps, bulk steps) that makes it costly or unreliable; a defect is in the product. |

### AT-5.1.1 Explain test heuristics (K2) {#AT-5.1.1}
Syllabus objective [KB#1692].

Test heuristics are rules of thumb: guidelines, generic checklists (Nielsen's usability heuristics, the OWASP Top Ten, the defect taxonomies of Beizer and of the IEEE), rules of thumb such as "if it broke before, it will break again", mnemonics and analogies. They help find defects fast; they offer no guarantee and can fail.

### AT-5.1.2 Give examples of test mnemonics related to testing in Agile software development (K2) {#AT-5.1.2}
Syllabus objective [KB#1693].

Know these by heart: **SFDIPOT** (Structure, Function, Data, Interfaces, Platform, Operations, Time: general analysis), **RCRCRC** (regression), **I SLICED UP FUN** (mobile), **FEW HICCUPPS** (test oracles: Familiarity, Explainability, World, History, Image, Comparable products, Claims, Users' desires, Product, Purpose, Statutes) and **TERMS** (Tools and technology, Execution, Requirements and risks, Maintenance, Security: automation success factors).

### AT-5.1.3 Explain test tours (K2) {#AT-5.1.3}
Syllabus objective [KB#1694].

Whittaker's city districts give a tour per area of the product: the *business district* (core features), the *historical district* (legacy code and defect history), the *tourist district* (features novices use), the *entertainment district* (supporting features), the *hotel district* (secondary features) and the *seedy districts* (negative testing, error guessing, fault attacks).

### AT-5.1.4 Analyze user stories and epics to create test charters (K4) {#AT-5.1.4}
Syllabus objective [KB#1695].

A charter has at least a mission (objective) and a scope; optional parts are actor, purpose, setup, priority, reference, data, activities, oracle notes, variations, limitations, constraints and risks. Derive it by extracting the actor and purpose from the story, asking the journalist's questions (what, who, when, where, why, how it integrates), and turning acceptance criteria into positive and negative conditions. Vague criteria are an invitation to explore.

*Worked example.* From the loyalty-points story of the example mapping above:
- Mission: explore redemption of loyalty points at checkout to discover rule violations in the 50% cap and in expiry handling.
- Actor: logged-in member. Setup: staging with members holding 10000, 2000 and expired points. Scope: cart totals, rounding, cancelled orders; out of scope: earning points.
- Activities: try exactly 50%, 50% plus 1 cent, an empty cart, a cart with discounted items; cancel after redemption; two browser tabs redeeming the same points.
- Oracles: story criteria and FEW HICCUPPS (Claims, History, Comparable products). Priority: high (money). Time box: 90 minutes.

*Try it.* Story: "As a librarian I can extend a loan by 14 days, once, unless another member has reserved the book."
- Actor and purpose extracted: librarian, extend a loan. Mission so far: explore loan extension to discover rule violations.
- Finish: write the scope (in and out), 3 activities that come from the criteria (positive and negative), and 1 oracle.

*Now alone.* Epic: "As a customer I can reset my password by e-mail." Create one charter: mission, actor, setup, scope, 4 activities with at least 2 negative ones, oracles, priority and a time box. Say which of the 5W1H questions exposed a missing criterion.

### AT-5.1.5 Apply exploratory testing to support testing in Agile software development (K3) {#AT-5.1.5}
Syllabus objective [KB#1696].

Use exploratory testing during the iteration, in demos, after major changes, and when criteria are vague. A **session** is a time-boxed, uninterrupted block, usually an hour or two. It has three parts: pre-session setup (charter, environment, time box), execution (learn, explore, adapt, take notes, screenshots or recordings, record coverage, evaluation notes, anomalies) and post-session review (charter against reality, defects found, questions, next steps). Oracles come from the criteria, user expectations, similar features or earlier versions, and standards. Session-based test management makes the work visible: a charter, a time box and a session sheet per session.

*Worked example.* A 90-minute session on the charter above.
- Time box: 10 minutes setup, 60 minutes execution, 20 minutes review.
- Notes taken: 6 test ideas tried; 2 anomalies (a 50% cap applied to the basket after discount instead of before; points returned twice on one cancellation); 1 question (rounding mode for odd cents).
- Review: charter covered about 70% (expiry and two tabs not reached); 2 defects reported, 1 question to the product owner; next session: expiry and concurrency.

*Try it.* A 60-minute session on a charter for the e-mail password reset. Time box so far: 5 minutes setup.
- Finish: allocate the remaining minutes between execution and review (review at least 10 minutes), list 3 note types you will record, and give one oracle.

*Now alone.* You have a 45-minute time box, a story with vague criteria ("the search should be fast and relevant") and no charter. Write the charter, plan the three parts of the session with minutes, and say how you decide, after the session, whether a second session is needed.

### AT-5.2.1 Explain mob testing (K2) {#AT-5.2.1}
Syllabus objective [KB#1697].

Mob (ensemble) testing: typically five to eight people at one shared screen. Roles are moderator, navigator (the primary tester, decides what to do), driver (types the mob's instructions) and the rest of the mob. The roles rotate often (usually every few minutes), a session typically lasts about two hours, and a retrospective follows.

### AT-5.2.2 Explain pair testing (K2) {#AT-5.2.2}
Syllabus objective [KB#1698].

Two people, one workstation; a driver and a navigator who switch regularly. It is good for exploratory testing, complex or new features, cross-functional UI and API testing, and mentoring. Costs: the effort of two people and personality friction. Use it strategically on complex or high-risk items and set a goal first.

### AT-5.2.3 Explain vibe testing (K2) {#AT-5.2.3}
Syllabus objective [KB#1699].

Vibe testing is emerging and not standardised: intent-first validation of AI-generated ("vibe-coded") applications. You test what the application *should* do, not what the model produced. Example: the developer's prompt said "login page with email and password, redirect to dashboard". Nothing specified validation or role-based dashboards, so the tester tries an invalid e-mail format, and an administrator against a regular user. It guards against hidden defects, security holes and hallucinated behaviour.

### AT-5.3.1 Use test smells to evaluate the quality of test cases (K3) {#AT-5.3.1}
Syllabus objective [KB#1700].

You are asked to evaluate a manual test case with the smell catalogue. Groups: dependency and complexity (Interdependent Tests, Hidden Dependencies, Call on Me, ORacle), expected results (No Clear Expected Results, One More Step), test steps (Ambiguous Steps, Hotstepper, Bulk Steps), level of detail (Overly Long or Detailed, God Test Case, Hardcoded Test Data), lack (Environment Assumptions, No Cleanup or Teardown), excess (Invalidation Heaven, Copy-Paste Duplication), format and language (Unstructured Formatting, Typos, Click-Push-Press).

*Worked example.* A test case as written: "TC-17 Login. Step 1: open the site, log in as the user from TC-16, click around and check the dashboard looks fine, then log out and try a wrong password or an empty password. Expected: it works, or an error appears."
- Interdependent Tests and Call on Me: it relies on TC-16. Hidden Dependencies: which user, which data?
- Bulk Steps: many actions in step 1. Ambiguous Steps: "click around", "looks fine".
- No Clear Expected Results: "it works". ORacle: "or an error appears", "a wrong password or an empty password". No Cleanup: is the session ended?
- Fix: split into TC-17a (valid login) and TC-17b (invalid password) with explicit preconditions and data, one action per step and an expected result per step; avoid Invalidation Heaven by parameterising the invalid inputs in one test.

*Try it.* Test case: "TC-30 Order. Add items, pay, check the receipt is OK. Use card 4111 1111 1111 1111 and the address from the previous test. Expected: all fine."
- Smells found so far: Hardcoded Test Data (the card number), Hidden Dependencies (the address from the previous test).
- Finish: name 3 more smells with the phrase that shows each one.

*Now alone.* Test case: "TC-52 Search. 1. Start the server if it is not running, then search for anything, or search twice, then look at the page. 2. Delete all products. Expected: sensible results, or an empty page." List at least 5 smells with the phrase for each, and say which smell you fix first and why.

**Chapter 6: Test Automation and Test Tools (30 minutes) [KB#90]; exam: 2 questions, K2 = 2, K3 = 0, K4 = 0 [KB#1869]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Test-first automation / regression automation | Test-first automation is written before or while coding (TDD, ATDD, BDD); regression automation follows once the functionality is stable. |
| Pyramid layers | Many fast unit and component tests, fewer service and API tests, a minimal set of end-to-end UI tests. |
| Automate / keep manual | Repetitive, deterministic, high-risk-reduction checks are automated; exploratory, one-off and usually usability testing stay manual. |

### AT-6.1.1 Distinguish between different test automation approaches applicable to Agile software development (K2) {#AT-6.1.1}
Syllabus objective [KB#1701].

Automate what is repetitive, deterministic and high in risk reduction; a test that never fails adds little, and tests whose behaviour changes often cost more in maintenance than they return. Decide at iteration planning or refinement which stories to automate, because that makes the estimate of "done" realistic. Follow the pyramid (Cohn): many fast unit and component tests, a smaller layer of service and API tests, a minimal set of end-to-end UI tests. Exploratory testing, one-off tests and usually usability testing stay manual. Test-first automation happens before or while coding; regression automation typically follows once the functionality stabilises.

### AT-6.2.1 Give examples of test tools helpful in Agile testing (K2) {#AT-6.2.1}
Syllabus objective [KB#1702].

Tool categories: task management and tracking; communication and information sharing; test design, implementation and execution (unit, API and GUI frameworks, ATDD and BDD tools); continuous integration; configuration management; exploratory testing support (session sheets, charters, screenshots); monitoring and analytics, including "monitoring as testing". Select tools by strategy and feedback goals, not by trend.

## 5. How it is done in practice — step by step
A procedure for one user story in a sprint, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one story through the same nine steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Refine the story with example mapping | the story card and its criteria | yellow, blue, green and red cards; a verdict: ready, or too big | every red card has an owner and a date, and the verdict is written down |
| 2. Slice a big story | a story with many blue cards or one rule with many green cards | slices along the six dimensions, each with its own rewritten criteria | the criteria of all slices together cover the original story, and no criterion is copied between slices |
| 3. Plan the iteration's testing | the slices and a risk-storming session | a risk list with levels; test types, levels and techniques per slice from the quadrants; lines for the Definition of Done | every risk has a level and a chosen test type, and the environment and data are ready |
| 4. Write the checks before the code | the green cards and the risk list | acceptance scenarios (ATDD or BDD) and one charter per risky slice | every blue card has a scenario, and every charter has a mission and a scope |
| 5. Build the automated part with the developer | the scenarios | component and API checks in the pipeline; tests fail before the code and succeed after | the checks run on every commit and the regression approach for them is named |
| 6. Explore | a charter and a time box | a session sheet with notes, anomalies, defects and queries | the session was debriefed and the charter is marked covered, partly covered or not covered |
| 7. Review the manual test cases for smells | the manual cases | revised cases: one action per step, an expected result per step, explicit data | no case depends on another and none has an either-or expected result |
| 8. Choose how the stable tests are re-run | the green checks | a regression set (incremental in CI, risk-based, collaborative) and a bug bash booked before the release | each set has a trigger and an owner |
| 9. Report and improve | coverage by type, defect detection percentage, cycle time | one improvement experiment traced to a goal with GQM | the experiment has a measurable target and a date to read it |

Tools that fit (examples, not syllabus requirements): Jira or Azure DevOps for stories, criteria and charters; a BDD framework for executable specifications; a CI server for gates; a screen recorder and a session-notes template for exploratory work.

## 6. Illustrative case study
*Illustrative scenario, not a real company.*

**Context.** A six-person team ships a mobile banking-lite app every two weeks. Testing happens in "the last two days" and releases slip. The tester and the developers rarely talk before code is written.

**Problem.** Three production incidents in a quarter: wrong rounding in a currency conversion, an expired promotion that still applied, and a failed login for users with special characters in their password. The manual regression pack is large and slow (figures in the first bullet below).

*Worked example.* The story "As a customer I can convert my balance to another currency" run through the nine steps of section 5 (all data is illustrative):
- 0. Starting point: a regression pack of 240 manual cases takes 3 days; 3 production incidents in the last quarter.
- 1. Refine: the example mapping session produces 3 blue cards (rate source, rounding mode, daily limit) and 4 red cards (which time zone ends the daily rate? is the fee rounded before or after conversion? and two more). Verdict: not ready until the red cards are answered.
- 2. Slice: the story is cut into 5 slices: convert a fixed pair at the daily rate (scenario), rounding rules (constraint), daily limit (constraint), the rate API (interface), and a second currency pair (data complexity). Each slice gets 2 to 4 new criteria.
- 3. Plan: risk-storm: wrong amount (likelihood 3, impact 5, level 15), limit bypass (likelihood 2, impact 4, level 8). Quadrants: component tests in the build (quadrant 1), BDD scenarios for the money rules (quadrant 2), 2 exploratory sessions per sprint (quadrant 3), a nightly performance smoke check (quadrant 4).
- 4. Write the checks: 9 scenarios from the green cards, and 2 charters using SFDIPOT (Data and Time districts).
- 5. Build: the developer and the tester pair on the rounding component tests; 14 checks run on every commit.
- 6. Explore: session 1 finds that a 0.005 amount rounds up on the preview and down on the receipt: a defect found before release.
- 7. Smells: 11 of the 240 manual cases are God Test Cases or depend on each other; they are split and parameterised.
- 8. Regression: incremental regression in CI for the 14 checks, a half-day bug bash before release, end-to-end shrinks to 3 payment journeys plus consumer-driven contract tests between the app and the bank gateway.
- 9. Improve: the dashboard shows requirements coverage and charter completion; the retrospective picks one experiment, "defects found in refinement" as a goal, read after 3 sprints.
- Outcome after 3 sprints: manual regression time fell from 3 days to half a day, incremental regression ran in 11 minutes per commit, and production incidents in the next quarter were 1 instead of 3.

**Outcome (illustrative numbers in the last bullet).** The manual regression time fell, incremental regression ran on every commit, and fewer incidents reached production. The defect detection percentage in the test phase rose because more defects were found in refinement.

**Lesson.** The biggest saving came from the questions asked at example mapping, before any code. Automation made the saving repeatable; the exploratory sessions caught what no scripted case anticipated.

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Treating CTAL-AT as the older Agile Technical Tester certificate | The names are similar and ISTQB keeps both pages for now | Check the code: CTAL-AT is the current product; the other one is on a sunset notice until 2027 [KB#107] | A course outline lists topics that are not in this syllabus |
| Running too many end-to-end tests | They feel closest to the user | Filter by risk, feedback time and pipeline maturity; add contract tests | The end-to-end suite takes longer than a coffee break |
| Using metrics as targets | Managers want a number | Treat them as feedback; trace each metric to a goal with GQM | The team games the number, for example by adding trivial tests |
| Copy-pasting acceptance criteria into every slice | Slicing is done in a hurry | Rewrite criteria per slice; check that the union covers the story | Two slices have identical criteria |
| Exploratory testing without a charter or notes | "Unscripted" is mistaken for "undocumented" | Charter, time box, session sheet, debrief | Nobody can reproduce a defect found "while exploring" |
| Reusing the same tissue tester | Convenience | Fresh eyes once only | The feedback becomes polite and short |
| Automating unstable features | Pressure to show automation | Automate stable, repetitive, risky checks first | Maintenance takes more time than writing |
| Using the quadrants as a filing system | The model looks like a form to fill | Use it to ask which quadrant is empty and what that costs | Every test is labelled, but the strategy never changes |

## 8. Mentor notes for a fresh QA engineer
**Learn first:** the strategy and techniques chapters, which carry all three K4 and two of the three K3 objectives [calc], then the shift left chapter, because that is where a junior can add value in the first week: ask questions in refinement.

**Practise this week:** pick one story from your current sprint, run an example mapping time-boxed to half an hour with the developer, and count the red cards. Then write one exploratory charter and run an hour-long session with notes. Bring both to the retrospective.

**A mistake juniors make:** treating the quadrants as a filing system for tests instead of a conversation tool. The model is useful when you can say which quadrant is empty in your project and what that costs.

**How to show this at work:** a testboard in the team space, a one-page strategy with the quadrants, and a monthly "metrics to improvement" note using the symptom-to-action table. Those artefacts read as leadership, which is the real point of an Advanced certificate.

## 9. Exam preparation
Format: 40 questions, 52 points, pass mark 34 points, 90 minutes, +25% for candidates not examined in their native language [KB#74] [KB#78] [KB#76] [KB#80]. That is a little over 2 minutes a question [calc]. Because 52 points are spread over 40 questions, some questions are worth more than one point; the way points follow the K-level on this exam is not confirmed.

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are proportional to the training minutes: hours = 40 x chapter minutes / 780, rounded to the nearest hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Strategy and approach | 3 [calc] | the five regression approaches, end-to-end decision factors |
| 2 People and teams | 3 [calc] | T-shape, tissue tester rules, the whole team approach |
| 3 Management and improvement | 11 [calc] | the quadrants and context factors, symptom-to-action, GQM, coverage types |
| 4 Shift left | 7 [calc] | example mapping, slicing exercises (do ten) |
| 5 Techniques | 15 [calc] | charters from stories (do ten), smells, mnemonics by heart, mob and pair |
| 6 Automation and tools | 2 [calc] | what to automate and what not |

**Spaced calendar, eight weeks** (our suggestion). New material follows the table above, so the study hours add up to 41 [calc]. The recall cells (15 minutes) are taken from the week's hours: redo the closed-book Recall prompts of a chapter from a week before and from three weeks before.

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 6 [calc] | chapters 1 and 2 | none yet | none |
| 2 | 6 [calc] | chapter 3, part A: planning, the quadrants strategy | chapter 1 and 2 prompts | the AT-3.1.2 blocks |
| 3 | 5 [calc] | chapter 3, part B: monitoring, coverage, improvement | chapter 1 (three weeks later), chapter 3 part A | the AT-3.4.1 blocks |
| 4 | 7 [calc] | chapter 4 | chapters 2 and 3, mixed | the AT-4.1.5 blocks |
| 5 | 8 [calc] | chapter 5, part A: heuristics, mnemonics, tours, charters | chapters 3 and 4, mixed | the AT-5.1.4 blocks |
| 6 | 9 [calc] | chapter 5, part B: exploratory, mob, pair, vibe, smells; chapter 6 | chapters 1 to 5, mixed | the AT-5.1.5 and AT-5.3.1 blocks |
| 7 | 4 [calc] | none | the prompts of your weakest three chapters | the practice bank, one full sitting |
| 8 | 3 [calc] | none | the objectives in your error log | the official sample exam, then review every error |

**Error log** (copy it, one row per wrong answer on the bank or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ctal-at-__ | AT-_.___ | | |

**Ready when:** a fresh sitting of the practice bank scores at least 32 of 40 [calc] (80%, higher than the pass rule because the bank is easier than the real exam), twice, a week apart, and no objective has two open rows in the error log.

**Traps in the wording.** "Best", "most likely", "first". Compare, differentiate and distinguish items need the tables in your head (regression approaches; formal and holistic testing; the quadrants). For K4 items name the context factor first, then the quadrant. Pairs that are swapped in the options: navigator and driver; quadrants 1 and 4; Q2 and Q3; confirmation bias and anchoring.

Practice: the original practice bank has 40 items [KB#74] with the same chapter and K-level split as the exam table [KB#1864] [KB#1865] [KB#1866] [KB#1867] [KB#1868] [KB#1869], in practice/ctal-at.md; the key and the reasons are in practice/ctal-at.key.md. The official sample exam, 'ISTQB CTAL-AT Sample Exam Questions v2.0', is listed on the certification page [KB#103]; get it from the link in the Sources section (we do not reproduce it).

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. A team has weekly releases, a mature CI pipeline and a payment provider with a sandbox. Which choice fits the syllabus best for end-to-end testing? a) Automate every user journey end to end   b) Use a small set of end-to-end tests for critical journeys, supported by contract tests and monitoring   c) Rely on manual end-to-end tests only   d) Drop end-to-end tests because the pipeline is mature

*Try it.* Taster 2. In a mob testing session, who decides the next action and who types it? a) The moderator decides, the mob types   b) The driver decides and types   c) The navigator decides, the driver types   d) The mob decides, the moderator types

*Try it.* Taster 3. A story is split into two slices that both keep the six original criteria unchanged. What is wrong? a) Nothing   b) The criteria were copied instead of rewritten per slice   c) The slices should be vertical   d) The story should not be sliced

*Try it.* Taster 4. A team's defect detection percentage fell for two sprints, while the automation share did not change. Which action fits the symptom-to-action pairing best? a) Buy a faster build server   b) Review exploratory charters and session-based test management   c) Reduce the number of retrospectives   d) Raise the code coverage target

*Try it.* Taster 5. A test case says: "Enter an invalid value or leave the field empty. Expected: an error is shown or the field is highlighted." Which smell is it? a) Hotstepper   b) Typos   c) ORacle   d) Hardcoded Test Data

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. Risk, feedback time and pipeline maturity argue for few end-to-end tests plus contract tests; end-to-end testing is complemented, not abandoned.
- 2: c. The navigator is the primary tester who decides; the driver types the mob's instructions.
- 3: b. Criteria must be rewritten for the narrower scope; the criteria of all slices together should cover the original story.
- 4: b. The syllabus pairs a falling detection percentage with weak exploratory testing or too little automation; the automation share did not change.
- 5: c. ORacle: decision logic and alternative expected results in a test case; the fix is to split it into deterministic cases.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- AT-3.1.2: Try it: quadrant 2 holds executable examples for the in-game purchase and level rules; leave out for now a long documented coverage plan and a manual acceptance cycle that a daily release cannot afford. Now alone: quadrant 1 component tests of the interest and repayment code run in a nightly build; quadrant 2 holds documented decision-table and boundary tests traced to the regulatory requirements; quadrant 3 holds exploratory sessions and user acceptance with loan officers per release; quadrant 4 holds scheduled performance and security tests before each release. Hardest: quadrant 4, because it needs environments and monitoring that the missing pipeline and the low observability do not give.
- AT-3.4.1: Try it: row "tests fail from unstable environments"; the cause is environment management; one improvement is service virtualisation or containers so that the test database is always ready; 11 of the 14 failures is 11 / 14 = 79%. Now alone: only the cycle time growing from 3 to 9 days is a signal (silos, weak collaboration); the measure is whole-team triage and testers in refinement; high coverage and a low fail rate are not symptoms.
- AT-4.1.5: Try it: constraint slice: a file over the size limit or of a wrong type is refused with a clear message and nothing is stored; data complexity slice: several files, or a very large file; two new criteria for the second slice: a 6 MB PDF is refused with a message, and an executable file is refused. Now alone: for example (1) one-way search for one date between two airports (scenario), (2) flexible dates and multi-city (data complexity), (3) the search API returning the result list before any UI (interface), (4) filters by price and stops (workflow); each with two new criteria, and the union covers search and filter.
- AT-5.1.4: Try it: scope in: requesting an extension and the once-only and reservation rules; out: the reservation flow and fines; activities: extend an unreserved loan once (positive, due date moves by 14 days), extend it a second time (negative), extend a reserved book (negative); oracle: the story criteria. Now alone: mission: explore the e-mail password reset to discover security and usability defects; actor: a registered user who forgot the password; setup: staging with a test mailbox and accounts that are active, locked and unverified; scope: request, link, new password, link expiry; activities: an unknown e-mail (the answer must not reveal that), the link used twice, an expired link (negative), a weak new password (negative), two requests in a row; oracles: the criteria and FEW HICCUPPS (Claims, Statutes); priority high; time box 60 minutes; the question "when does the link expire?" exposed a missing criterion.
- AT-5.1.5: Try it: 40 minutes of execution and 15 of review (review at least 10); notes: test ideas tried, anomalies and defects, questions; oracle: the story criteria. Now alone: mission: explore the search to learn how speed and relevance behave and to find slow or irrelevant results; plan: 5 minutes setup, 30 execution, 10 review; a second session is needed when the review shows an uncovered part of the charter, clustered anomalies or open questions.
- AT-5.3.1: Try it: Bulk Steps (add, pay and check in one step), Ambiguous Steps ("check the receipt is OK"), No Clear Expected Results ("all fine"). Now alone: Environment Assumptions ("start the server if it is not running"), ORacle ("or search twice", "or an empty page"), Ambiguous Steps ("search for anything", "look at the page"), No Clear Expected Results ("sensible results"), Bulk Steps and No Cleanup (step 2 deletes all products and breaks other tests); fix the either-or expected result first, because a test that cannot fail tells nothing.

## 10. Sources
1. ISTQB, Certified Tester Advanced Level Agile Tester (CTAL-AT) certification page — https://istqb.org/certifications/certified-tester-advanced-level-agile-tester-ctal-at/ — retrieved 2026-10-15 — supports [KB#65] [KB#70] [KB#72] [KB#74] [KB#76] [KB#78] [KB#80] [KB#102] [KB#103].
2. ISTQB, CTAL-AT Syllabus (PDF) — https://istqb.org/?sdm_process_download=1&download_id=9324 — retrieved 2026-10-15 — supports [KB#67] [KB#69] [KB#83] [KB#98] [KB#100] and the 31 objective entries of section 3; also the source of the teaching content in section 4.
3. ISTQB, Certified Tester Advanced Level Agile Technical Tester (CTAL-ATT) page with its sunset notice — https://istqb.org/certifications/certified-tester-advanced-level-agile-technical-tester-ctal-att/ — retrieved 2026-10-15 — supports [KB#105] [KB#107] [KB#109] [KB#110].
4. ISTQB, Exam Structures and Rules v1.2 (PDF), section 5.3.1 — https://istqb.org/?sdm_process_download=1&download_id=3829 — retrieved 2026-10-15 — supports [KB#81].
5. ISTQB, Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1864] [KB#1865] [KB#1866] [KB#1867] [KB#1868] [KB#1869].
6. ISTQB, CTAL-AT Sample Exam Questions v2.0 (PDF, link only) — https://istqb.org/?sdm_process_download=1&download_id=9327 — retrieved 2026-10-16 — listed on the certification page [KB#103].

## Recall sheet
Closed-book prompts, ten per chapter (eleven for the fifth chapter). Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Test Strategy and Test Approach Challenges** [KB#85]

- a) Name three kinds of testing done during the iteration.
- b) Name three kinds of testing that widen after the iteration.
- c) Where is the during-or-after decision written down?
- d) Name the three factors that decide whether to run end-to-end tests.
- e) What is the cheaper alternative to a large end-to-end suite in a microservice setting?
- f) Give two benefits and two drawbacks of formal testing.
- g) What does the syllabus conclude about formal and holistic testing?
- h) Name the five regression approaches.
- i) What does the mnemonic RCRCRC stand for?
- j) How does lightweight traceability help regression testing?

**Chapter 2: People and Teams** [KB#86]

- a) What does a T-shaped tester mean?
- b) Which kind of context leans toward specialists, and which toward generalists?
- c) Give three ways to motivate business representatives to test.
- d) Which business metrics can you show them?
- e) Name two ways testers help developers.
- f) What is a tissue tester?
- g) Name two rules for using tissue testers.
- h) In which kind of field are tissue testers typical?
- i) Who is responsible for quality in the Agile Testing Manifesto?
- j) Does a tissue tester replace structured testing?

**Chapter 3: Test Management and Test Process Improvement** [KB#87]

- a) Name the two levels of test planning in Agile.
- b) Name three things testers do in iteration planning.
- c) Name the four quadrants and what each one holds.
- d) Which quadrant holds exploratory and usability testing?
- e) Which quadrants does a legal or safety domain push toward?
- f) Name three lightweight monitoring tools.
- g) Name the five types of coverage for reporting.
- h) Why is code coverage not a proxy for quality?
- i) What does GQM stand for, and why use it?
- j) A falling defect detection percentage points to which causes and which actions?

**Chapter 4: Shift Left** [KB#88]

- a) Name four forms of testware that can act as requirements.
- b) What is the difference between a storyboard and a testboard?
- c) Name the four colours of example mapping and what each means.
- d) What does a pile of red cards tell you?
- e) Name three biases that damage quality.
- f) Name the six slicing dimensions.
- g) What is the rule for acceptance criteria when you slice?
- h) What is the primary criterion for a good slice?
- i) Name the four requirements engineering activities.
- j) What is the role of AI tools in requirements analysis?

**Chapter 5: Agile Approaches and Test Techniques** [KB#89]

- a) What is a test heuristic?
- b) Expand SFDIPOT.
- c) What is FEW HICCUPPS used for?
- d) Name the six districts of the test tours.
- e) What are the minimum parts of a test charter?
- f) Name the journalist's questions used to derive a charter.
- g) Name the three parts of an exploratory test session.
- h) Name the roles in mob testing and who decides.
- i) What does pair testing cost?
- j) What does vibe testing validate?
- k) Name three groups of test smells with an example each.

**Chapter 6: Test Automation and Test Tools** [KB#90]

- a) What kind of tests should be automated first?
- b) Name the layers of the test pyramid.
- c) What stays manual?
- d) When do you decide which stories to automate?
- e) What is the difference between test-first and regression automation?
- f) Name three categories of tools helpful in Agile testing.
- g) What is monitoring as testing?
- h) How do you select tools?
- i) Why does a test that never fails add little?
- j) Why are tests that change often a poor automation target?

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#85]

a) functional testing against acceptance criteria; limited non-functional checks; white-box testing in TDD; black-box testing in ATDD; time-boxed exploratory sessions; b) functional testing across integrated features and teams; full non-functional testing on staging; broader exploratory and usability testing; system-level regression; end-to-end tests; c) the Definition of Done and the test approach; d) risk, feedback time, maturity of the CI/CD pipeline; e) consumer-driven contract testing; f) benefits: traceability, repeatability, easy automation, conformance; drawbacks: rigidity, flawed test basis, missing the unexpected, late feedback; g) they are complementary: formal for critical components and regulation, holistic for general quality control and early feedback; h) incremental, risk-based, DevOps-oriented, exploratory, collaborative; i) Recent, Core, Risky, Configuration, Repaired, Chronic; j) tests tagged to stories show which tests to rerun after a change.

**Chapter 2** [KB#86]

a) deep testing expertise plus broad knowledge of coding, business analysis and DevOps; b) regulated domains lean toward specialists, lean start-ups toward generalists; c) involve them early in acceptance criteria; use ATDD, BDD and specification by example; have them define done; invite them to bug bashes; d) coverage, defect trends and risk dashboards, customer satisfaction, support cost, feature adoption; e) clarify criteria by example; coach component testing; contribute to code reviews from a risk view; involve operations and security early; f) a temporary outside tester who gives fast, informal fresh-eyes feedback; g) do not explain too much; never reuse the same person once they have seen the design; h) volatile fields such as games; i) the whole team; j) no, it precedes or complements it.

**Chapter 3** [KB#87]

a) iteration planning and release planning; b) risk-storming, defining test conditions, refining acceptance criteria, picking test types, levels and techniques, confirming environments, data and the Definition of Done; c) technology-facing supporting development (component tests); business-facing supporting development (functional tests, examples, prototypes); business-facing critiquing the product (exploratory, usability, acceptance); technology-facing critiquing the product (performance, security, compatibility, reliability); d) the business-facing quadrant that critiques the product; e) the business-facing quadrant that supports development and the technology-facing quadrant that critiques the product; f) burn-down charts, cumulative flow diagrams, dashboards; g) requirements, code, exploratory, infrastructure and environment, operational; h) it measures executed code, not the quality of the checks; i) Goal-Question-Metric; every metric traces to an objective; j) weak exploratory testing or too little automation; better charters, session-based test management, observability.

**Chapter 4** [KB#88]

a) user stories with criteria, BDD scenarios, examples, charters, contracts, automated tests; b) a storyboard shows a journey as scenes, a testboard shows criteria and scenarios per feature; c) yellow story, blue rule, green example, red question; d) the team does not know enough yet; e) confirmation bias, anchoring, conformity bias; f) workflow, data complexity, interface, scenario, vertical, constraints; g) rewrite them per slice; never copy them; together they must cover the original story; h) testability; i) elicitation, analysis, specification, validation; j) they help find ambiguity and propose scenarios; they augment human analysis and are evaluated critically.

**Chapter 5** [KB#89]

a) a rule of thumb that helps find defects but gives no guarantee; b) Structure, Function, Data, Interfaces, Platform, Operations, Time; c) test oracles; d) business, historical, tourist, entertainment, hotel, seedy; e) a mission and a scope; f) what, who, when, where, why, how it integrates; g) pre-session setup, execution, post-session review; h) moderator, navigator, driver, the mob; the navigator decides; i) the effort of two people and personality friction; j) intent-first validation of AI-generated applications; k) dependency and complexity (Interdependent Tests), expected results (No Clear Expected Results), test steps (Bulk Steps).

**Chapter 6** [KB#90]

a) repetitive, deterministic, high risk reduction; b) many unit and component tests, fewer service and API tests, a minimal set of end-to-end UI tests; c) exploratory testing, one-off tests, usually usability testing; d) at iteration planning or refinement; e) test-first automation is written before or while coding, regression automation follows once the functionality is stable; f) task management, communication, test design and execution, continuous integration, configuration management, exploratory support, monitoring; g) using production monitoring and analytics as a form of testing; h) by strategy and feedback goals, not by trend; i) it gives little information about risk; j) they cost more in maintenance than they return.
