# Certified Tester Test Automation Strategy (CT-TAS) — v1.0

> **Status:** current as far as the entries show: the syllabus is version 1.0 with the general-release date 2024/05/03, and its revision history lists only version 1.0 [KB#518]; the issuer's certification page offers "ISTQB CT-TAS Syllabus v1.0" for download [KB#519]. A formal "current" statement is not printed in the entries, so any claim beyond that is **not confirmed**. Name check: the name "Test Automation Strategy (CT-TAS)" matches ISTQB's listing "Certified Tester Test Automation Strategy (CT-TAS)"; the syllabus title adds the word "Specialist" ("Certified Tester Test Automation Strategy Specialist (CT-TAS)") and the certification is Specialist level [KB#517].
> **Level:** Specialist [KB#517]   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 40 questions, 49 points, pass mark 32 points, 60 minutes [KB#521] [KB#522] [KB#523] [KB#524]
> - explain the objectives and relevance of test automation, its technical success factors and the investment criteria for choosing projects (K2)
> - compare in-house, vendor and outsourced solutions by cost of ownership, explain licensing models and name the factors, roles and skills of a strategy (K2)
> - differentiate the pyramid, ice cream cone, hourglass and umbrella distributions, choose an approach for an architecture and optimise it for shift left and shift right (K2, K3)
> - fit test automation to legacy, Agile and DevOps lifecycles, and decide which tests suit automation and which do not (K2, K3)
> - plan deployment, release and environment dependencies of a test automation solution and its risks (K2)
> - show the return on investment, classify metrics, weigh organisational and project characteristics and read reports to decide (K2, K3)
> - plan the transition from manual testing to automation and to continuous testing, and evaluate automation assets for improvement (K2, K3)

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name | Certified Tester Test Automation Strategy (CT-TAS); the syllabus title is "Certified Tester Test Automation Strategy Specialist (CT-TAS)" | [KB#517] |
| Syllabus version and date | version 1.0, general release 2024/05/03; the revision history lists only version 1.0 | [KB#518] |
| Level | Specialist | [KB#517] |
| Prerequisite to sit it | Certified Tester Foundation Level v4.0 or previous versions of the Foundation Level certificate, plus sufficient practical experience (criteria set by the Member Board or exam provider) | [KB#520] |
| Exam | 40 questions · 49 points · pass mark 32 points · 60 minutes, plus 25% extra time for non-native-language candidates | [KB#521] [KB#522] [KB#523] [KB#524] |
| Pass rule and points | 32 of 49 points is 65.3% [calc]; a K2 question is allocated 1 point and in general a K3 question 2 points; at least 65% is required to pass | [KB#535] |
| Timing guideline | about 1 minute for K1, 1 to 2 minutes for K2, 3 minutes for K3 and 4 minutes for K4 questions | [KB#536] |
| Minimum training time | 765 minutes, which is 12.75 hours, across six chapters (the sum of the six chapter entries of section 3 [calc]) | [calc] |
| Learning objectives | 33 in total: 27 at K2 and 6 at K3 (counted from the objective entries of section 3 [calc]; the syllabus prints no total) | [calc] |
| Cognitive levels examined | all contents are examinable at K2 and K3, except the introduction and the appendices | [KB#533] |
| Business outcomes | TAS-B01 to TAS-B15 | [KB#526] |
| Official sample exam | "ISTQB CT-TAS Sample Exam Questions v1.2" and "ISTQB CT-TAS Sample Exam Answers_v1.2" are listed on the issuer's page (links in the Sources section) | [KB#534] |

Why 49 points for 40 questions? The extra points come from K3 questions at 2 points each. The chapter table of section 3 gives K2 = 31 and K3 = 9 questions in total, so the points are 31 + 2 x 9 = 49 [calc], which matches the exam entry [KB#522]. Time per question is 1.5 minutes on average [calc]; a K3 question deserves about three minutes [KB#536], so practise pace.

Not confirmed: the exam fees, and the training provider rules beyond the minimum time.

## 2. Who it is for, and how to study this page
CT-TAS is for people who decide *whether, where and how much* to automate across a team or an organisation: testers, test analysts, test automation engineers (TAEs), architects, test managers and developers, and also project and quality managers who want a view of automation without code. It is deliberately not a tool course: it addresses what lies beyond tool implementation and integration and gives a strategic view that makes automation consistent across projects and shows its value [KB#537]. For a fresh QA engineer it is the best answer to the interview question "how would you decide what to automate, and how would you prove it paid off?".

How to study this page:
1. Read At a glance and the Syllabus map once to see the shape.
2. Work through Core concepts one chapter at a time. Each objective has its own heading with its id (the heading drops the prefix CT- of the official id, so the anchor starts with TAS-), and the first line of every objective cites the verified syllabus entry. The text after it is our explanation, not the syllabus wording.
3. Do the Try it and Now alone blocks with a pencil first; the answers are in the answer key of section 9. The return-on-investment objective needs arithmetic, so practise it until it is quick.
4. Sit the practice bank (practice/ct-tas.md) once against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book. The calendar in section 9 says when.

## 3. Syllabus map
Minutes are the minimum accredited-training time per chapter (each chapter entry states them). The syllabus examines two cognitive levels, understand and apply. The exam column is quoted from the Exam Structures and Rules tables, one entry per chapter: questions, the split by K level and the points.

| Ch. | Title | Minutes | Share of 765 [calc] | Exam questions and points |
|---|---|---|---|---|
| 1 | Introduction and Objectives for Test Automation Strategy | 45 [KB#527] | 5.9% [calc] | 5 questions, 5 points [KB#1949] |
| 2 | Test Automation Resources | 60 [KB#528] | 7.8% [calc] | 4 questions, 4 points [KB#1950] |
| 3 | Preparing for Test Automation | 225 [KB#529] | 29.4% [calc] | 9 questions, 11 points [KB#1951] |
| 4 | Organizational Deployment and Release Strategies for Test Automation | 135 [KB#530] | 17.6% [calc] | 10 questions, 10 points [KB#1952] |
| 5 | Test Automation Impact Analysis | 150 [KB#531] | 19.6% [calc] | 7 questions, 12 points [KB#1953] |
| 6 | Implementation and Improvement Strategies for Testing Automation | 150 [KB#532] | 19.6% [calc] | 5 questions, 7 points [KB#1954] |

Shares are rounded to one decimal and add up to 99.9% [calc] because of the rounding. The chapter questions add up to 40 and the points to 49 [calc], matching the exam totals [KB#521] [KB#522]. Across the six chapters the K split sums to K2 = 31 and K3 = 9 [calc]; chapter three, five and six hold all the K3 questions. Chapter three is the heaviest in training time and chapter four the heaviest in K2 questions.

Every learning objective of the syllabus, with its level and its verified entry (the official id has the prefix CT-, the page anchors drop it):

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| CT-TAS-1.1.1 | K2 | Explain the objectives and relevance of test automation | [KB#1273] |
| CT-TAS-1.1.2 | K2 | Identify technical success factors of a test automation project | [KB#1274] |
| CT-TAS-1.1.3 | K2 | Summarize appropriate investment criteria in selecting candidate projects for test automation | [KB#1275] |
| CT-TAS-2.1.1 | K2 | Compare alternative technical solutions with regard to cost of ownership | [KB#1276] |
| CT-TAS-2.1.2 | K2 | Explain licensing model considerations for test automation tools | [KB#1277] |
| CT-TAS-2.1.3 | K2 | Provide examples of factors to be considered when defining a test automation strategy | [KB#1278] |
| CT-TAS-2.2.1 | K2 | Summarize the roles and skills necessary for a successful test automation solution | [KB#1279] |
| CT-TAS-3.1.1 | K2 | Differentiate between test automation distributions | [KB#1280] |
| CT-TAS-3.1.2 | K2 | Select a test automation approach based on the system under test architecture | [KB#1281] |
| CT-TAS-3.1.3 | K3 | Demonstrate ways to optimize test automation distribution to achieve shift left and shift right approaches | [KB#1282] |
| CT-TAS-3.2.1 | K2 | Explain how test automation projects conform with legacy software development lifecycle models | [KB#1283] |
| CT-TAS-3.2.2 | K2 | Explain how test automation projects conform with Agile software development best practices that support test automation | [KB#1284] |
| CT-TAS-3.2.3 | K3 | Prepare for test automation projects to conform with DevOps best practices that support test automation in continuous testing | [KB#1285] |
| CT-TAS-3.3.1 | K2 | Explain criteria for determining the suitability of tests for test automation | [KB#1286] |
| CT-TAS-3.3.2 | K2 | Identify challenges that only test automation can address | [KB#1287] |
| CT-TAS-3.3.3 | K2 | Identify test conditions that are difficult to automate | [KB#1288] |
| CT-TAS-4.1.1 | K2 | Identify ways how test automation supports shorter time to market | [KB#1289] |
| CT-TAS-4.1.2 | K2 | Identify ways in which test automation helps verify reported defects according to requirements | [KB#1290] |
| CT-TAS-4.1.3 | K2 | Define approaches that allow for the development of operationally relevant scenarios for test automation | [KB#1291] |
| CT-TAS-4.2.1 | K2 | Define a test automation deployment strategy | [KB#1292] |
| CT-TAS-4.2.2 | K2 | Identify test automation risks in deployment | [KB#1293] |
| CT-TAS-4.2.3 | K2 | Define approaches to mitigate test deployment risks | [KB#1294] |
| CT-TAS-4.3.1 | K2 | Define test automation components in the test environment | [KB#1295] |
| CT-TAS-4.3.2 | K2 | Identify infrastructure components and dependencies of test automation | [KB#1296] |
| CT-TAS-4.3.3 | K2 | Define test automation data and interface requirements for integration within the system under test | [KB#1297] |
| CT-TAS-5.1.1 | K3 | Show the return on investment of building a test automation solution | [KB#1298] |
| CT-TAS-5.2.1 | K2 | Classify metrics for test automation | [KB#1299] |
| CT-TAS-5.3.1 | K3 | Identify organizational considerations for use of test automation | [KB#1300] |
| CT-TAS-5.3.2 | K3 | Analyze project characteristics that help determine optimal implementation of test automation test objectives | [KB#1301] |
| CT-TAS-5.4.1 | K2 | Analyze test report data to inform decision making | [KB#1302] |
| CT-TAS-6.1.1 | K2 | Describe the factors and planning activities in transitioning from manual testing to test automation | [KB#1303] |
| CT-TAS-6.1.2 | K2 | Describe the factors and planning activities in transitioning from test automation to continuous testing | [KB#1304] |
| CT-TAS-6.2.1 | K3 | Conduct an evaluation of the test automation assets and practices to identify improvement areas | [KB#1305] |

## 4. Core concepts, explained
Each objective has its own heading with its id and level, and its first line cites the verified syllabus entry. Every chapter opens with its length and an often-confused table: the exam swaps these pairs on purpose, so learn each pair side by side. The applied objectives (K3) end with three blocks: a *Worked example*, a *Try it* with the first steps given, and a *Now alone* with new data. All data in those blocks is illustrative.

**Chapter 1: Introduction and Objectives for Test Automation Strategy (45 minutes) [KB#527]; exam: 5 questions, K2 = 5, K3 = 0, K4 = 0 [KB#1949]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Objective of automation / success factor | An objective is what automation is for (speed, coverage, frequency); a success factor is a condition that keeps the project working over time (testability, architecture, maintainability). |
| Cost of introduction / maintenance cost | One-off costs to start (TAEs, hardware, training); recurring cost to keep the solution and the scripts working. |
| Strategy / architecture / framework | The strategy says what and why; the test automation architecture (TAA) says how it is structured; the framework (TAF) is the usable implementation. |
| Pilot / full roll-out | A pilot tests tools and technologies on a slice before the investment is made at scale. |

### CT-TAS-1.1.1 Explain the objectives and relevance of test automation (K2) {#TAS-1.1.1}
Syllabus objective [KB#1273].

A strategy for a test automation project must address the intended purpose, the risks, the scope, the stakeholders, the tools, the test automation architecture and the environments. The objectives of test automation may include improved test efficiency, broader and deeper coverage, better overall quality of the system under test (SUT), lower total cost and shorter time to market, tests that manual testers cannot perform, shorter test execution time and more frequent testing [KB#537]. Its relevance has grown because Agile development shortens deployment cycles and cloud applications are widespread, so developers need earlier and quicker feedback about the quality of the SUT, which automation is well placed to give. A good strategy states which of these objectives it pursues, because each one leads to different choices of tests, tools and metrics.

### CT-TAS-1.1.2 Identify technical success factors of a test automation project (K2) {#TAS-1.1.2}
Syllabus objective [KB#1274].

Technical success factors concern the long-term success of the project. They include the testability of the SUT (automation can reach its interfaces), a defined and up-to-date strategy whose goals are achievable within time and cost, a clear test automation architecture, a usable, well-documented and maintainable framework with a consistent approach, defined test reporting, easy troubleshooting, an appropriate test environment, automated tests that are traceable and documented, easy maintenance, retirement of tests when needed, and effective exception handling. Not all factors are required and rarely are all of them met, so the practical step is to analyse which are present and which are missing before the project starts, with the risks of the chosen approach and the project context in mind. A pilot project helps to determine the tools and the viability of the selected technologies.

### CT-TAS-1.1.3 Summarize appropriate investment criteria in selecting candidate projects for test automation (K2) {#TAS-1.1.3}
Syllabus objective [KB#1275].

Setting up automation is an investment and in most cases a significant cost, so decide whether a project should use it at all. The four investment criteria are the cost of introduction (the work to set up, plus hiring TAEs, buying hardware or training), the current phase of the lifecycle (start as early as possible so automation brings value sooner), the expected duration of the project (in a short project there may be neither resources to start nor time left for value) and the maintenance cost of a solution started from scratch. If the investment is acceptable, preparation can begin: choosing the test approach and the tools. The primary responsibility for this decision lies with a strategic role such as a test architect or test manager.

**Chapter 2: Test Automation Resources (60 minutes) [KB#528]; exam: 4 questions, K2 = 4, K3 = 0, K4 = 0 [KB#1950]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| In-house / vendor-based / outsourced | All cost, risk and governance inside the organisation; shared ownership by contract with a vendor; the outsource company carries the work and the tools, with measurable expectations in the contract. |
| Per-user or per-machine / floating licence | Fixed to named people or machines; shared and counted by concurrent use. |
| Floating / runtime licence | Counts simultaneous users; charges only for the time tests execute, typical of cloud services. |
| Open-source licence / free of cost | No licence fee, but support comes from the community and the organisation must have skills to adapt the tool. |
| TAE / subject-matter expert | The engineer with programming and architecture skills; the person (test lead, architect, analyst) who sets objectives and the roadmap. |

### CT-TAS-2.1.1 Compare alternative technical solutions with regard to cost of ownership (K2) {#TAS-2.1.1}
Syllabus objective [KB#1276].

Three ownership models are compared. A **customised in-house solution** built on open-source or commercial tools keeps all costs, resources, risks and governance inside the organisation and needs no contract with a vendor, but the organisation must have, hire or train the right TAEs. A **vendor-based solution** shares ownership with the vendor according to the contract; it is easy to adopt if a tool has already been piloted and meets all requirements, and testers become productive after vendor training, but additional work such as tool-defect fixes depends on the vendor and on negotiation. **Outsourcing** fits an organisation that does not want to set up a team: the client hires no one and buys no hardware, the outsource company carries the work and the tools, and measurable expectations and metrics must be fixed in the contract to keep progress visible; it is suggested for short timelines or when the organisation does not plan to invest in hiring TAEs. A cost comparison covers licence, people, hardware, training and the cost of change if the arrangement ends.

### CT-TAS-2.1.2 Explain licensing model considerations for test automation tools (K2) {#TAS-2.1.2}
Syllabus objective [KB#1277].

Each licensing model changes the cost of test execution and the difficulty of setting up a development environment [KB#541]. **Open source**: no licence or maintenance fee, community support, and most licences allow modification and republishing. **Per user or per machine**: usual for commercial tools; efficient when the number of TAEs on a long project is known, and more licences often mean a better price. **Floating**: a licence shared by people at different times; the number of licences is counted by concurrent use, not by the number of TAEs or machines. **Runtime**: typical of cloud vendors that host tools, many operating systems and browser versions, or device farms; users are charged only for the time they use to execute tests. The considerations are team size and its stability, how the demand peaks, the effort to set up and the risk that machines left running still cost money.

### CT-TAS-2.1.3 Provide examples of factors to be considered when defining a test automation strategy (K2) {#TAS-2.1.3}
Syllabus objective [KB#1278].

The most crucial factors are time constraints, the expertise needed and the number of TAEs to develop the solution, test hardware, tool licences, adaptability, maintenance, support for different platforms (web, desktop, mobile), support for CI/CD, integration with test management and reporting. The first and most important cost factor is the timeline: with a short deadline, hire a few skilled TAEs; with a longer roadmap the number can be decided with more context, and a growing SUT needs more people and effort. The budget has to include tools, hardware and training, and the integration of the tools with other systems for non-testing functions such as uploading results. How many test environments and agents a team has depends on the context; the larger the SUT and the release schedule, the more resources, and the cloud is a recent way to limit resource costs.

### CT-TAS-2.2.1 Summarize the roles and skills necessary for a successful test automation solution (K2) {#TAS-2.2.1}
Syllabus objective [KB#1279].

A successful solution needs skilled TAEs with strong programming and technical-architecture knowledge, knowledge of different lifecycle models, of the architecture of the SUT and of its development environment, and the ability to cooperate with test analysts and other stakeholders about the objectives. Depending on the size and maturity of the project there should also be at least one strong subject-matter expert (a test lead, architect or business analyst) who understands the business domain and the objectives and helps to create the concept and roadmap. Team management and soft skills are needed to train, motivate and build the team. Because exhaustive testing is not achievable, full automation coverage is not achievable either: TAEs must prioritise the test conditions with the most business impact by contributing to risk assessments.

**Chapter 3: Preparing for Test Automation (225 minutes) [KB#529]; exam: 9 questions, K2 = 7, K3 = 2, K4 = 0 [KB#1951]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Pyramid / ice cream cone | Most tests low and fast, few at the UI; the inverse, with most defects found at the UI level and little component testing. |
| Hourglass / umbrella | Heavy at the top and bottom with the service level mostly missing; everything depends on costly UI tests. |
| Component integration / contract / API testing | Test doubles let UI and API be checked without real services; contracts check the agreement between a provider and a consumer; API tests validate function through real service connections. |
| Shift left / shift right | Tests earlier, lower and with test doubles; tests after release in pre-production or production for performance and user feedback. |
| In-sprint automation / automation one sprint behind | Automation tasks are part of each story's exit criteria; an immature team first achieves in-sprint testing and lets automation lag by a sprint. |
| Possible to automate / worth automating | Technical feasibility is one question; repeatability, frequency, stability and return on the coding effort are others. |

### CT-TAS-3.1.1 Differentiate between test automation distributions (K2) {#TAS-3.1.1}
Syllabus objective [KB#1280].

Mike Cohn's original pyramid has three levels: unit (ISTQB calls it component), service and UI. The service level splits into three test types: **component integration testing** (UI and API checked with test doubles such as mocks and stubs), **contract testing** (the agreement between a provider and a consumer service) and **API testing** (functional validation through real service connections). Draw the current state of testing as a baseline and the target state, counting tests per level and whether each is manual or automated. Four shapes must be told apart [KB#538]. The **pyramid** is a balanced distribution with less testing at the higher levels and more at the lower levels with stable, quick tests; it is often the target state. The **ice cream cone** is the inverted pyramid: the service level is balanced, but most defects are found at the UI level, which is costly to automate, and the lack of component testing means defects are found later in the lifecycle. The **hourglass** is heavy at the highest and lowest levels with the service level mostly missing, which lets integration defects through; if business logic sits in APIs, many UI tests can move down. The **umbrella** depends completely on costly UI tests, which means slow defect turnaround and costly maintenance of tests and the solution.

### CT-TAS-3.1.2 Select a test automation approach based on the system under test architecture (K2) {#TAS-3.1.2}
Syllabus objective [KB#1281].

Which levels a strategy defines depends on the organisation's culture, the maturity of its software engineering, the lifecycle followed and whether the SUT is a mainframe or a microservices system. The pyramid is the ideal, but it is not always achievable or takes long, so choose a realistic target shape, for example moving from an umbrella to an hourglass first and then setting a new target. On a mainframe, access is traditionally through terminal emulation, with batch jobs and databases, so some levels may be impossible to automate and the pyramid may not be reachable. When a legacy system is modernised towards microservices, API testing and contract testing can be introduced for the modernised parts.

### CT-TAS-3.1.3 Demonstrate ways to optimize test automation distribution to achieve shift left and shift right approaches (K3) {#TAS-3.1.3}
Syllabus objective [KB#1282].

Once the current distribution is known and the target chosen, plan a roadmap: it fixes the scope of automation (what to test) and the strategy (how), as a prioritised backlog with entry criteria. For an unbalanced distribution the syllabus recommends a **bottom-up** approach: low code coverage signals missing component tests, so write them first, then review their quality [KB#538]. **Shift left** moves tests earlier and lower: component tests for UI and API that use test doubles remove dependence on real services and data, give early, easy-to-diagnose feedback, and replace expensive, slow, unreliable tests. **Contract testing** finds root causes of defects earlier, because the contract between provider and consumer is validated and teams no longer rely on API or UI tests to detect defects of underlying services. **Shift right** moves tests after release, into pre-production or production, to monitor performance, understand user preferences, support canary releases and dark launches, find defects in production early, widen the use of automation and increase coverage.

*Worked example.* Illustrative counts for a shop: 20 component tests, 10 API tests, 170 UI tests (an umbrella). Target: a pyramid in three steps.
- Step 1 (bottom-up): code coverage is 18%, so write component tests with test doubles for the pricing and cart classes until coverage reaches 60%; add 80 component tests.
- Step 2: add contract tests between the shop and the payment service (6 contracts) and 30 API tests; retire 60 UI tests that only repeat API checks.
- Step 3: keep 50 UI tests as a smoke and journey suite and retire 60 more; new distribution: 100 component, 40 API, 50 UI (an acceptable pyramid).
- Shift right: add synthetic checkout monitoring in production every 5 minutes and a canary release for 5% of users.
- Result: UI and API tests together fall from 180 to 90 (170 + 10 before, 50 + 40 after), so 90 fewer to maintain [calc], and defects are found earlier.

*Try it.* A team has 50 component tests, 5 API tests and 145 UI tests, and production incidents come from the service between the front end and the database. Name the shape, set a realistic first target and write the first three backlog items. First step given: "Many tests at the top and bottom, almost none in the middle: an hourglass."

*Now alone.* A bank keeps its core on a mainframe reached by terminal emulation and is building new payment microservices. For the new services choose a target shape, list three backlog items in order (component, contract, API or UI) and add one shift-right activity with the benefit it brings.

### CT-TAS-3.2.1 Explain how test automation projects conform with legacy software development lifecycle models (K2) {#TAS-3.2.1}
Syllabus objective [KB#1283].

In the **waterfall** model testing comes after analysis, design and implementation, so automation starts late; long cycles between tests mean fewer chances to use automation, and feedback from it arrives late, so the return is low. In the **V-model** all test planning and documentation happen early: the architecture design phase, for example, produces the integration test design, so testing is set up earlier than in waterfall. But the actual implementation of the automation solution still comes late, so the return is better than in waterfall and still lower than in Agile.

### CT-TAS-3.2.2 Explain how test automation projects conform with Agile software development best practices that support test automation (K2) {#TAS-3.2.2}
Syllabus objective [KB#1284].

The Agile ideal is **in-sprint test automation**: the automation activities are part of the exit criteria of each user story, covering test case definitions, implementation of automated tests, updates to the framework and sometimes integration into a CI/CD pipeline. Teams that do not apply Agile correctly give no estimate for test effort and keep it in a separate ticket or do not track it at all. With in-sprint automation the team is ready to deploy the agreed scope within or by the end of each sprint. A team that is not mature should first achieve in-sprint testing, with automation lagging behind by a sprint, and work from there towards in-sprint automation.

### CT-TAS-3.2.3 Prepare for test automation projects to conform with DevOps best practices that support test automation in continuous testing (K3) {#TAS-3.2.3}
Syllabus objective [KB#1285].

Agile is about how work is organised; DevOps is about the end-to-end delivery of software, achieved by automating build, integration, test, deployment and production activities. This allows **continuous testing** through feedback loops that drive continuous improvement. The emphasis is on lower-level automated tests: component, component integration and contract tests; reducing reliance on real data and services makes them run faster. If feasible, test automation runs in the same pipeline that builds the SUT, and different suites are triggered after each phase: local, pull request, merge and deploy. Larger UI and API suites, when the testers can build them, run separately to add value. Manual testing focuses on exploratory testing and end-user feedback as a complement. To prepare, decide which suite runs at which trigger, set a time budget per stage, and keep the quality gates enforceable.

*Worked example.* Illustrative pipeline for a shop with a time budget per stage.
- Local (before push): 200 component tests, 1 minute; fails the push if red.
- Pull request: component plus contract tests, 5 minutes; blocks the merge (a quality gate).
- Merge to main: component integration and API tests with test doubles, 12 minutes; blocks the build artefact.
- Deploy to staging: 15 UI smoke tests, 8 minutes; blocks the release.
- Nightly, separate: full UI and API regression, 90 minutes, report to the team in the morning.
- Check: the gates before staging take 1 + 5 + 12 = 18 minutes, inside a 20-minute budget.

*Try it.* A mobile backend team has 400 component tests (3 minutes), 120 contract tests (4 minutes), 80 API tests (10 minutes) and 30 UI journeys (35 minutes). Their pull-request budget is 8 minutes. Assign the suites to local, pull request, merge, deploy and nightly. First step given: "Pull request: component plus contract tests, 3 + 4 = 7 minutes, inside the budget."

*Now alone.* A team runs all 1,200 tests (60 minutes) on every commit and developers have stopped waiting for the result. The tests split into 700 component (5 minutes), 300 API (15 minutes) and 200 UI (40 minutes). Propose a pipeline with four triggers, give the minutes of each stage and say what moves to a separate run.

### CT-TAS-3.3.1 Explain criteria for determining the suitability of tests for test automation (K2) {#TAS-3.3.1}
Syllabus objective [KB#1286].

A test analyst, or a TAE with domain knowledge, selects and prioritises the test cases to automate by asking: is it technically possible to implement it in an automated fashion; are there technical challenges, and is the team prepared and trained; does the coding effort give an adequate return on investment; is there value in running it often; is it functional or non-functional, and is it part of the smoke, regression or confirmation suite; is it repeatable; is it easy to maintain when the SUT changes; does it cover frequently used business workflows; is there functional overlap that allows reuse of steps and data?

*Worked example.* Author's scoring method (not from the syllabus): score each candidate 0 to 2 against five questions (repeatable, run often, stable, business value, feasible) and automate in score order.
- Login with valid and invalid credentials: 2 + 2 + 2 + 2 + 2 = 10; automate first, also in the smoke suite.
- Place an order with card payment: 2 + 2 + 1 + 2 + 2 = 9; automate at API level.
- Check the page layout on three browsers by eye: 1 + 1 + 1 + 1 + 1 = 5; mostly manual or a visual tool.
- Read a text message on a phone: 1 + 0 + 0 + 1 + 0 = 2; do not automate through the UI.

### CT-TAS-3.3.2 Identify challenges that only test automation can address (K2) {#TAS-3.3.2}
Syllabus objective [KB#1287].

Some tests can only be carried out with automation: manual execution takes longer than is adequate; test case execution needs to be synchronised; results must be available in a pipeline; large log files must be parsed for defects; precise timing is needed; permutations are needed across many configurations (operating systems, browsers, devices); a large volume of executions or data input is needed to maximise coverage; and non-functional tests need automated monitoring and analysis or the input of a huge number of users, such as stress or reliability testing. The word "only" matters in the exam: it points to this list, not to everything that is convenient to automate.

### CT-TAS-3.3.3 Identify test conditions that are difficult to automate (K2) {#TAS-3.3.3}
Syllabus objective [KB#1288].

Four kinds of condition make automation hard or impossible. Validation of design requirements such as the consistency of the UI across platforms, because look and feel is subjective and needs a human review. Test cases with too much human interaction, for example a loan application in finance where agents must double-check cases with missing income or wrong personal data. Technical blocks such as operating-system restrictions: native software that sends text messages cannot be read by UI automation tools because the operating system does not allow it. Lengthy time dependencies, such as logging in and waiting two hours for an automatic logout, which are inefficient and hard to set up compared with manual execution.

**Chapter 4: Organizational Deployment and Release Strategies for Test Automation (135 minutes) [KB#530]; exam: 10 questions, K2 = 10, K3 = 0, K4 = 0 [KB#1952]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Confirmation testing / regression testing | Confirmation repeats the steps of a reported defect to see it is gone; regression checks that nothing else broke. |
| Quality gate / exit criterion | A quality gate is a measure enforced in the pipeline that the software must meet to proceed; an exit criterion says when a test activity may stop. |
| First-time deployment / maintenance deployment | A new automation solution into an environment; an update of an existing solution, which must itself be tested first. |
| Test environment components / infrastructure components | SUT, platform, tests and suites, tools, framework; host machines, network, platform, software dependencies. |
| Product risk / project risk of automation | The wrong product behaviour that technical issues could hide; schedule, staffing and maintenance problems of the automation project. |
| Consumer-driven / producer-driven / bidirectional contract | Who defines the contract: the consumer's expectations, the provider's specification, or both sides together. |

### CT-TAS-4.1.1 Identify ways how test automation supports shorter time to market (K2) {#TAS-4.1.1}
Syllabus objective [KB#1289].

Automation shortens time to market by cutting test cycle time, above all for regression testing before a release. It reduces manual test effort and gives quick feedback to developers for the same scope of testing. It allows testing earlier in the lifecycle when component tests and component integration tests are automated. And it enables **quality gates**: an enforced measure built into the process that the software must meet before it proceeds to the next phase; gates based on test automation accelerate deployment to pre-production or production because the decision is automatic and repeatable.

### CT-TAS-4.1.2 Identify ways in which test automation helps verify reported defects according to requirements (K2) {#TAS-4.1.2}
Syllabus objective [KB#1290].

After a code fix, **confirmation testing** follows the steps that reproduce the reported defect to check that it is gone. Defects have a way of reappearing in later releases, so automated confirmation tests are good candidates for the regression suite, and tracking them reports how many cycles were spent to resolve defects. Automating them also keeps the link between the reported defect, the requirement it violated and the test that proves the fix.

### CT-TAS-4.1.3 Define approaches that allow for the development of operationally relevant scenarios for test automation (K2) {#TAS-4.1.3}
Syllabus objective [KB#1291].

Operational acceptance testing assures that the software is ready for production systems, usually right before a release; a good operational test plan covers reliability, fault tolerance, integrity and maintainability. Automation approaches named by the syllabus: static code analysis (results stored for trends); end-to-end tests of user scenarios across the whole environment; failover tests (what happens when servers, networks or disks go offline); backup and restore tests; performance efficiency tests such as load tests with results trended over time; operational documentation review (compare versions of the documentation to see whether an update is needed); security testing with industry tools, static and dynamic; and monitoring based on the service level agreement, where tests used during development are repurposed to watch production and send alerts, to catch outages before real users do. These are most valuable when they run repeatedly in several environments and their results are compared with earlier runs.

### CT-TAS-4.2.1 Define a test automation deployment strategy (K2) {#TAS-4.2.1}
Syllabus objective [KB#1292].

A deployment strategy covers at least the overall test environment, the tools, access to the SUT, storage of the test scripts and data provisioning [KB#542]. **Test environment**: how the testware reaches the SUT in each environment, so the same script runs everywhere by changing, for example, a URL. **Tools**: a commercial tool may need access to its licence server from the environment. **Software access**: scripts take parameters so that users and credentials can change quickly when the endpoints of the SUT change. **Test script storage**: a central source code repository under configuration management, so that scripts are available to many people and versions. **Data provisioning**: find out whether a script depends on data already present in the environment; good design avoids static, fixed data sets, for example by setup scripts or preloaded data. Planned this way, the strategy gives proper planning and control of the automation activities.

### CT-TAS-4.2.2 Identify test automation risks in deployment (K2) {#TAS-4.2.2}
Syllabus objective [KB#1293].

Technical issues can lead to product risks and project risks. Typical technical issues: too many abstractions, which make it hard to see what the automation code really does (keywords in a keyword-driven approach); test data tables that grow too large to migrate and give inconsistent results; dependence on operating-system libraries or other components that are not available in every test environment [KB#542]. Typical project risks: staffing problems in maintaining the automation, unplanned maintenance after SUT updates, delays in introducing automation or in updating the solution after SUT changes, the solution not capturing non-standard UI objects, and outdated test cases that stay in suites and waste run time. Potential failure points: migration to a different test environment, deployment to production, and forgetting that automation is itself software that must be tested.

### CT-TAS-4.2.3 Define approaches to mitigate test deployment risks (K2) {#TAS-4.2.3}
Syllabus objective [KB#1294].

The automation solution has a lifecycle of its own, whether built in-house or acquired: put it under configuration management, document its features, and keep a documented, easy-to-follow deployment procedure that is itself versioned [KB#542]. Two cases differ. **First-time deployment** risks: the total run time of the suite may exceed the time planned for the test cycle, so plan enough time before the next cycle starts; and installation or configuration problems in the environments, such as database set-up, initial load or service start and stop, which a test fixture (a predefined data set) addresses by creating the preconditions. **Maintenance deployment**: the updated solution must be tested before it goes into production: check the new functionality, that a suite runs on the updated solution, that reports can be sent and that there are no performance or quality defects; in some cases the whole suite must change to fit the new version.

### CT-TAS-4.3.1 Define test automation components in the test environment (K2) {#TAS-4.3.1}
Syllabus objective [KB#1295].

Components typically are tools, virtual machines, automated scripts, containers and configurations, and the environment includes the SUT. The **SUT** may be tested whole or in parts (API, web interface, database). The **platform** is where the components are hosted: cloud, network, virtual machines, containers. **Test cases and suites** are made of steps that direct automated and manual actions, grouped logically so that they run efficiently together. **Tools** cover UI automation, API testing, data generation, monitoring, requirements and defect management, logging and reporting. The **framework** includes driver scripts, common libraries, templates, data loading scripts, documentation and tutorials. Do not overcomplicate the environment: hours lost fixing the framework defeat its purpose, so find the right blend of tools, configuration and process.

### CT-TAS-4.3.2 Identify infrastructure components and dependencies of test automation (K2) {#TAS-4.3.2}
Syllabus objective [KB#1296].

Infrastructure is everything needed to run the solution. **Host machines**: virtual machines, physical servers, laptops, devices; the automation software is installed there and scripts are created and run there. **Network**: gives access to the SUT and can join several hosts for parallel execution; hosts need the same network and correct configuration. **Platform**: cloud or containers, provided they give permissions and access to the operating system so that tools and dependencies can be installed. **Software dependencies**: for example a specific language version required by a tool. **SUT**: after the rest is in place, make sure the SUT can be reached and decide how to interface with it, for example through a browser driver for a web application.

### CT-TAS-4.3.3 Define test automation data and interface requirements for integration within the system under test (K2) {#TAS-4.3.3}
Syllabus objective [KB#1297].

Before writing scripts decide how to interface with the SUT and which data the test cases depend on. **API**: if the SUT has one, test at the endpoint level instead of through the UI; this needs a good understanding of the endpoints and the data exchange that the UI hides. **Database interface**: some tools connect to the database to check data in rows and columns or that stored procedures and rules are configured properly. **Interface compatibility**: contract testing ensures two separate systems, for example two microservices, are compatible and can communicate; contracts can be consumer-driven, producer-driven or bidirectional. Whatever the route, the data dependencies of the test cases must be known and provided.

**Chapter 5: Test Automation Impact Analysis (150 minutes) [KB#531]; exam: 7 questions, K2 = 2, K3 = 5, K4 = 0 [KB#1953]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Savings / investment | Savings come from running the same tests faster and more often; investment is setting up, developing, maintaining and running the scripts. |
| ROI as a ratio / the turning point | The ratio of savings to investment at a given moment; the run or sprint at which the ratio reaches one. |
| Pass-fail ratio / pass rate | Passed divided by failed, not a percentage of all tests. |
| Failures per defect / defects found | How many automated tests fail for one defect; a high ratio signals redundant tests. |
| Organisational consideration / project characteristic | What the organisation already has (policies, projects, experts, environments, tools); what the project is (domain, platform, language, maturity, buy-in, skills, budget, quality). |
| Management report / technical report | Key metrics for decisions and escalation; details for the people who maintain the solution. |

### CT-TAS-5.1.1 Show the return on investment of building a test automation solution (K3) {#TAS-5.1.1}
Syllabus objective [KB#1298].

The model of the syllabus is **ROI = Savings / Investment**, in time units (convert costs to time with a project rate if needed) [KB#539]. Savings come from running the same tests faster and more often; to calculate them you need the time to run a test manually, the time to run it automated, the number of test cases and the number of runs. The investment needs the time to set up automation, the average time to develop a script, the number of scripts, the average maintenance time per script, the time to run the scripts, the share of failing scripts and the number of test cases and runs. The calculation can be repeated at any time in a project, adjusted by multiplying times by the rates of manual testers and TAEs, and for Agile it can be forecast per sprint to see from which sprint automation has returned its investment. Two rules: if the planned project is shorter than the turning point of the ROI, automation is not worth introducing, because executing manually saves time and effort; and because investment depends heavily on automated execution time, applying the test pyramid and writing tests at the right level shortens the run and improves the return.

*Worked example.* Illustrative: a regression pack of 200 test cases.
- Manual: 6 minutes per case, so 200 x 6 = 1,200 minutes saved per automated run.
- One-time investment: set-up 40 hours = 2,400 minutes, plus development 45 minutes per script x 200 = 9,000 minutes; total 11,400 minutes.
- Recurring cost per run: execution 0.5 minute per script + maintenance 0.5 minute per script, 200 scripts = 200 minutes.
- After n runs: savings = 1,200 n; investment = 11,400 + 200 n. After 1 run ROI = 1,200 / 11,600 = 0.10; after 5 runs 6,000 / 12,400 = 0.48; after 10 runs 12,000 / 13,400 = 0.90; after 12 runs 14,400 / 13,800 = 1.04.
- Turning point: 1,200 n = 11,400 + 200 n gives n = 11.4, so the 12th run. A project with only 8 planned runs should not automate this pack.

*Try it.* A pack has 300 cases, 4 minutes each manually. Set-up is 20 hours, development 30 minutes per script, and each run costs 0.4 minute per script (execution plus maintenance). Find the turning point. First step given: "Savings per run: 300 x 4 = 1,200 minutes. One-time investment: 20 x 60 + 300 x 30 = ... minutes."

*Now alone.* A pack has 150 cases at 8 minutes each manually; set-up 30 hours, development 40 minutes per script, execution 0.6 minute and maintenance 0.4 minute per script and run. Compute the turning point, and say whether to automate if 6 runs are planned.

### CT-TAS-5.2.1 Classify metrics for test automation (K2) {#TAS-5.2.1}
Syllabus objective [KB#1299].

Trends from factual data support decisions on the suitability of the solution for the project, on its adaptability to new test conditions (a changed user flow, a changed way of testing) and on its maintainability when defects are found in the solution itself. The cost of measuring must be low, usually by automating the collection and reporting of metrics [KB#540]. The metrics of the syllabus can be grouped (our grouping) by what they tell you. **Result quality**: the **pass-fail ratio** (tests passed divided by tests failed) and the **ratio of failures to defects** (many automated tests can fail for one defect in the SUT, which signals redundant tests; also record the reason: defect in a sub-system or the whole system, test data, or infrastructure). **Speed**: test automation **execution time**, which includes the build time of the solution. **Progress**: the **number of automated test cases**, which shows progress but not coverage. **Coverage**: **functional coverage** and **code coverage**; there is no absolute target for code coverage, more is generally better, and full coverage is rarely attainable. A metric is chosen to answer a decision, not because it is easy to collect.

### CT-TAS-5.3.1 Identify organizational considerations for use of test automation (K3) {#TAS-5.3.1}
Syllabus objective [KB#1300].

Before starting on any project, identify five things inside the organisation. **Policies and practices for software development**: how teams work and what documentation exists, which may be useful for the strategy. **Existing active automation projects and their status**: other teams may already run a solution that fits the new objectives and can be reused or extended. **The organisation's subject-matter experts** for automation: they share rollout stories and lessons, which reveal risks to avoid. **Availability of test environments**: in large organisations find out what exists, how it is used and when it is free, so a new rollout does not disrupt other teams' work. **Test tools and licences**: what the organisation already owns, which reduces cost and time and may already include a cloud testing provider.

*Worked example.* Illustrative: a retail group asks you to start automation for a new loyalty app.
- Policies: the group has a written definition of done that requires a demo; consequence: add automation tasks to the definition of done of each story.
- Existing projects: the web team runs a Playwright suite with 300 tests; consequence: reuse its framework for the web part of the app.
- Experts: two TAEs in the web team; consequence: ask them for a half-day workshop and a risk list.
- Environments: one shared staging server, booked on Tuesdays and Thursdays by the web team; consequence: request a second slot or a containerised environment, so you do not disturb them.
- Tools and licences: a cloud device farm is paid for until December with 20 concurrent sessions; consequence: use it instead of buying devices.

*Try it.* A bank asks you to automate the tests of a new mobile statement feature. Find what to identify first for each of the five considerations. First step given: "Tools and licences: ask procurement which test tools and cloud services the bank already pays for."

*Now alone.* A logistics company has three teams with their own scripts in three tools, no common test environment calendar, one engineer who knows all three tools, and a written policy that every release needs a regression report. List the five considerations with what you would do about each.

### CT-TAS-5.3.2 Analyze project characteristics that help determine optimal implementation of test automation test objectives (K3) {#TAS-5.3.2}
Syllabus objective [KB#1301].

Project characteristics shape the objectives you can reach. **Domain**: each domain differs in regulation and standards (tourism, finance and health are not alike), so check domain restrictions. **Platforms**: the platforms the project covers and where automation pays off; several platforms can need several solutions. **Programming language and technology stack**: prefer the language the developers use, which helps collaboration. **Maturity of the project**: number of test cases, existing CI/CD pipelines, number of testers and TAEs; from these a roadmap can be made. **Stakeholder buy-in**: lack of buy-in (fear of lower velocity, tight deadlines, budget) often prevents automation; a strategic proposal helps. **Team knowledge and experience**: the most important factor; work with the testers and analysts to define objectives they are comfortable with. **Test management support and budget**: define objectives that can be met, and make a concise proposal to management with gaps, future costs, recommendations and the business value. **Quality characteristics** (from the ISO product-quality model as used in the Foundation syllabus): use them to judge the current solution or to choose the metrics it collects.

*Worked example.* Illustrative: three projects, one objective each.
- Project A: online bank in regulated finance, web and mobile, Java developers, a CI pipeline, six manual testers who know no programming, management supportive but budget limited. Objective chosen: automate API regression in Java first (language of the developers), train two testers; defer mobile UI automation; report audit evidence because of regulation.
- Project B: a start-up web shop, no pipeline, one tester, a deadline in two weeks, sponsor sceptical. Objective chosen: a small smoke suite of 10 checks and one dashboard number for the sponsor; no framework yet.
- Project C: embedded device with a vendor SDK in C and no test hooks. Objective chosen: automate at the SDK interface only; UI automation is not feasible.
- Ranking of the factor that decided: A language, B buy-in, C platform.

*Try it.* A health-records web application (regulated), developers in C#, a team of four testers with some scripting skills, a pipeline in place, a sponsor who wants proof before more budget. Choose the first automation objective and state which characteristic decided it. First step given: "Language: C# is the developers' language, so start with API tests in C#."

*Now alone.* A game studio (no regulation) builds for web, Android and iOS in three languages; the testers are experienced manual testers with no programming; the producer supports automation but gives no budget; the release pipeline is nightly. Propose two realistic first objectives and the characteristic behind each.

### CT-TAS-5.4.1 Analyze test report data to inform decision making (K2) {#TAS-5.4.1}
Syllabus objective [KB#1302].

The format and content of an automation report depend on the stakeholders: management, operational or technical. A report can be folded into a broader test report or consolidated and escalated; different stakeholders value different information, so identify the key metrics for the audience and emphasise them. The data collected can help to identify trends and do root cause analysis; shift effort to maintenance; shift effort to improving and further developing the framework; add capabilities to the solution; increase shift left and shift right; extend functional coverage in coming sprints; focus on defect clusters; advise developers about areas of code to improve; advise on the overall lifecycle processes; and change the content and format of future reports. With the stakeholders, the TAEs identify the gaps and improvement points in the existing automation coverage and results.

**Chapter 6: Implementation and Improvement Strategies for Testing Automation (150 minutes) [KB#532]; exam: 5 questions, K2 = 3, K3 = 2, K4 = 0 [KB#1954]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Functional overlap / data sharing | The same steps repeated in several tests (build one reusable component); several tests using the same data record (store it in one source). |
| Test interdependency / precondition | A test needs a result of another test (an order id); a test needs a state to be set before it can run reliably. |
| Manual-to-automation / automation-to-continuous transition | Regression tests first with a period of double cost; then adapting suites, stubs, drivers and infrastructure to the updated solution. |
| Refactoring the solution / refactoring the tests | Improving the framework and infrastructure; modularising and reusing the scripts. |
| Automating tests / automating the manual cases' coverage | Converting the existing cases does not give full coverage of what could be automated. |

### CT-TAS-6.1.1 Describe the factors and planning activities in transitioning from manual testing to test automation (K2) {#TAS-6.1.1}
Syllabus objective [KB#1303].

The easiest start is regression testing, because the suite grows as today's functional and non-functional tests become tomorrow's regression tests [KB#543]. Seven factors need planning. **Transitioning costs**: expect higher cost while manual and automated testing run side by side; effort shifts to new work only when automated tests replace manual execution. **Functional overlap**: the same steps in many tests, such as the login sequence; build a reusable component instead. **Data sharing**: tests that use the same record should read it from a single source. **Test interdependency**: one test may need the result of another, for example an order id created in a step and verified by later tests; capture dynamic values. **Test execution preconditions**: understand and automate the preconditions before writing scripts, especially when the same SUT runs in several environments. **Functional coverage**: find the functional gaps that are candidates for automation; automating all of the manual cases is not the same as automating everything that could be automated, and freed testers can look for new gaps. **Executable tests**: verify that the manual regression test works before converting it, or the automated test starts from a wrong base.

### CT-TAS-6.1.2 Describe the factors and planning activities in transitioning from test automation to continuous testing (K2) {#TAS-6.1.2}
Syllabus objective [KB#1304].

Continuous testing uses test assets far more often than traditional lifecycles: suites run right after code changes reach the test environments, giving immediate feedback and cutting the cost of defects. Adapting the solution for it needs these steps. Change the test suites to run on the updated solution and test them before deployment. Change stubs, drivers and interfaces of the harness to fit it, and test them. Change the infrastructure to accommodate the updated solution, after assessing which components must change. If the updated solution has additional or performance defects, analyse risks against benefits: where defects make the update impossible, do not proceed or wait for a next version; where they are negligible, go on. Publish release notes of known defects and an estimate of when they will be fixed. All this matters most with CI/CD, where the pipeline and the build orchestration tool sit in the right test environment and extend naturally to the solution.

### CT-TAS-6.2.1 Conduct an evaluation of the test automation assets and practices to identify improvement areas (K3) {#TAS-6.2.1}
Syllabus objective [KB#1305].

As in any development, pause to refactor: monitor the initial implementation, the maintenance and the repeatability of the solution. Before a first deployment check that the solution runs in its own environment, is isolated from random changes, and that test cases can be updated and managed; the solution and its infrastructure must be maintained. Evidence for the evaluation: **code coverage** tools show what the component suite exercises and where more component tests are needed; a **requirements traceability matrix** shows functionality that no test covers. Practices to put in place across projects: consistent use of infrastructure, a consistent configuration-management strategy for the suites, common development guidelines based on best practice, and automated preconditions for a more reliable solution. At each incremental update ask: are updated or newer tools better; can features and performance be optimised; can scripts be decomposed and modularised for reuse; do people know the reusable components and use them consistently; what evidence of benefits exists; is there functional overlap to correct; which further manual cases deserve backlog items; and how can test design improve (best practices, test-driven development, technique workshops).

*Worked example.* Illustrative evaluation of a team's suite after a year.
- Evidence: code coverage of the component suite is 41% and traceability shows 12 of 60 requirements with no test; 18 scripts repeat the same login steps; run time grew from 20 to 55 minutes; 30 of 480 scripts fail every week for data reasons.
- Improvement areas, ranked by value per effort: (1) one login component (removes overlap, saves about 9 minutes), (2) fixtures for the data failures (30 failures per week), (3) component tests for the 12 uncovered requirements, (4) retire 25 outdated scripts.
- Evidence to collect next: run time and failure counts after each change, to prove the benefit.
- Practice: add the shared configuration-management rules for suites to the team guideline.

*Try it.* A suite of 300 tests runs in 80 minutes. Traceability shows 20 of 90 requirements uncovered, and 40 tests repeat a long set-up. Write the evaluation: evidence, improvement areas ranked, and the evidence you will collect to prove the benefit. First step given: "Evidence: 20 of 90 requirements are uncovered, which is 22%."

*Now alone.* After a framework upgrade a team sees 25 failing scripts of 400, no one knows which helper functions exist so three copies of the date handling have been written, and execution time has grown by half. Evaluate the assets and practices and list four improvement areas in priority order with the evidence for each.

## 5. How it is done in practice — step by step
A first-month procedure for a team that is asked to "automate the tests", using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer with yes or no. Section 6 runs one story through the same nine steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Write the objectives and the scope | the request, the stakeholders, the risk list | objectives in measurable terms (for example regression time, test frequency) and the scope of systems and levels | every objective has a measure and a date, and the scope names what is left out |
| 2. Check the investment criteria | the objectives, the project plan, the team | a go or no-go note on cost of introduction, lifecycle phase, remaining project duration and maintenance cost | all four criteria are answered in writing |
| 3. Take stock of the organisation | policies, other automation projects, experts, environments, tools and licences | a list of what can be reused and what must be requested | each of the five considerations has an owner and an answer |
| 4. Baseline the distribution and choose the target | the current tests counted per level, manual and automated | the current shape, a realistic target shape and a prioritised backlog | the counts exist, the target is one step away from the current shape, and the first backlog items are bottom-up |
| 5. Choose the ownership and licence model | the factors of the strategy, the team size and the demand peaks | a cost comparison of in-house, vendor and outsourced, and the licence type | the comparison names costs, risks and the owner of defects in the tool |
| 6. Score and prioritise the candidate tests | the manual regression and smoke tests | an ordered automation backlog and a list of tests that stay manual | every candidate has a score against the suitability criteria and a decision |
| 7. Pilot one slice end to end | the top backlog items and the chosen tools | a slice that builds, deploys, runs and reports in the pipeline | the pilot ran on a clean checkout in a second environment |
| 8. Calculate the return and agree the metrics | the timings from the pilot | ROI at each run, the turning point and the metrics per audience | management has signed the turning point and the metrics, and the planned runs exceed it |
| 9. Deploy, run, measure and review | the deployment strategy, the pipeline stages and the quality gates | automated runs with reports, release notes for the solution and a periodic evaluation | the suite runs at its triggers, the metrics are reported, and the next evaluation date is set |

Tools that fit: a repository under configuration management for scripts, a CI/CD pipeline, a test management tool for traceability, and a dashboard for the metrics. Choose them after step 5, not before.

## 6. Illustrative case study
*Illustrative scenario, not a real company.*

**Context.** The mobile team of a bank has a large manual regression pack and a release every second week. Regression takes four testers three days. Management wants "everything automated".

**Problem.** A previous contractor wrote UI tests that fail daily, and most automated tests sit at the UI level (an umbrella). Nobody has a measured objective, and nobody has computed whether automation pays back.

*Worked example.* The case run through the nine steps of section 5 (all data illustrative):
1. **Objectives and scope.** Objective: cut regression elapsed time from 3 days to 4 hours within 3 sprints; scope: balance, transfer and statement features; out of scope: the card-issuing back office. Done when: both lines are in the plan.
2. **Investment criteria.** Cost: 2 TAEs are available, no new hardware; phase: mid-project; duration: 2 more years; maintenance: planned at 10% of sprint capacity. Decision: go. Done when: all four are answered.
3. **Stocktaking.** Policies: a definition of done exists without automation; existing project: the web team's pipeline; expert: one TAE there; environments: one staging slot per day; tools: a cloud device farm is paid until December. Done when: each has an owner.
4. **Distribution.** 20 component, 40 API, 170 UI tests (an umbrella). Target: a pyramid in 3 steps; first items: component tests for balance calculation, contract tests with the account service. Done when: counts and the first 5 backlog items are listed.
5. **Ownership and licence.** In-house with open-source tools, since the web team owns the know-how; the device farm is a runtime licence. Done when: the cost comparison is attached.
6. **Suitability.** Login, balance and transfer score 9 or 10 of 10 and are automated first at API level; the layout check on 3 devices stays manual; the SMS code check stays manual. Done when: every candidate has a decision.
7. **Pilot.** One slice, the transfer flow: 25 API tests and 3 UI journeys run in the pipeline in 11 minutes on two environments. Done when: the second environment ran green.
8. **Return.** Manual 4 minutes per case; automated 0.3 minute per case per run including maintenance; set-up and development 8,000 minutes; savings per run 260 x 4 = 1,040 minutes; turning point 8,000 / (1,040 - 78) = 8.3, so the 9th run; with about 20 runs a year it pays back in the first half of the year. Metrics: pass-fail ratio, failures per defect, execution time.
9. **Run and review.** Pull requests run component and API tests only; a nightly run does the full regression; a quality gate stops the pipeline when the smoke suite fails; evaluation every quarter. Done when: the first nightly report reached the product owner.

**Outcome.** Failures per defect fell, the regression elapsed time shrank from days to hours, and the manual testers moved to exploratory sessions on new features.

**Lesson.** The strategy question was not "which tool" but "which level, which tests, and when does it pay back". The measured turning point replaced the slogan "everything automated".

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Aiming at full automation | Slogan-driven goals | State that full coverage is not achievable and prioritise by risk | Targets expressed as a share of the manual cases |
| Automating through the UI only (umbrella) | The UI is the easiest thing to record | Move checks to component, API and contract level and keep a small UI suite | Slow suites and daily false failures |
| Ignoring the ROI turning point | Enthusiasm | Compute the ROI before starting and do not automate short projects | Nobody can state the run at which automation pays back |
| Many failures from one defect | Redundant tests and shared set-up | Track the ratio of failures to defects and remove overlap | One defect fails dozens of tests |
| Treating the automation as throw-away | Scripts are not seen as software | Version control, tests of the solution, release notes, a deployment procedure | Nobody can deploy the framework to a new environment |
| Hard-coded data and addresses | Speed | Parameterise environment and credentials and use set-up scripts for data | Scripts break in the next environment |
| Converting broken manual tests | Time pressure | Verify the manual test works before converting it | An automated test fails on its first day |
| Counting tests as progress | It is an easy metric | Pair the count with functional and code coverage | The count rises and escaped defects stay flat |

## 8. Mentor notes for a fresh QA engineer
**Learn first:** the test pyramid, test doubles and the difference between component, API and UI tests; then the ROI formula. You do not need to write a framework to benefit from this syllabus, but you must be able to read your team's pipeline.

**Practise this week:** take your regression pack, count the cases per level, estimate the manual minutes per case and compute the turning point with the method of the return-on-investment objective. Bring the number to your lead.

**A mistake juniors make:** automating the test that is easiest to record instead of the test that is repeatable, frequent and valuable. Use the suitability questions of the third chapter as a checklist and score every candidate.

**How to show this at work:** propose one automation backlog item with its expected saving in minutes and the run at which it pays back. Managers remember numbers, and developers respect a suite that is fast enough to run on every pull request.

## 9. Exam preparation
Format: 40 questions, 49 points, pass mark 32 points, 60 minutes [KB#521] [KB#522] [KB#523] [KB#524]. That is 1.5 minutes a question on average [calc]. Candidates not examined in their native language get 25% extra time [KB#524]. The chapter questions, K split and points are in the Syllabus map [KB#1949] [KB#1950] [KB#1951] [KB#1952] [KB#1953] [KB#1954]. A K2 question is worth 1 point and in general a K3 question 2 points [KB#535]; plan about 3 minutes for each K3 question [KB#536].

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are proportional to the training minutes of the chapter entries on a budget of 27 hours of new material: hours = 27 x chapter minutes / 765, rounded to the nearest hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Introduction and objectives | 2 [calc] | objectives, success factors, the four investment criteria |
| 2 Resources | 2 [calc] | in-house, vendor and outsourced; the four licence models; roles |
| 3 Preparing | 8 [calc] | the four distributions, bottom-up, shift left and right, pipeline stages, suitability |
| 4 Deployment and release | 5 [calc] | quality gates, operational scenarios, deployment risks, environment and interfaces |
| 5 Impact analysis | 5 [calc] | the ROI arithmetic, metrics, organisational and project factors |
| 6 Implementation and improvement | 5 [calc] | transition factors, continuous testing, evaluation of assets |

**Spaced calendar, eight weeks** (our suggestion). New material follows the table above, so the study hours add up to 40 [calc] including recall, drills and mocks. Recall cells of 15 minutes are taken from the week's hours: redo the closed-book Recall prompts of a chapter one, three, seven and fourteen days after you first studied it [calc]. The practice bank (practice/ct-tas.md) is one full mock of 40 questions with the official chapter and K split; sit it once in week seven and once more in week eight after re-reading your errors.

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 4 [calc] | chapters 1 and 2 | the chapter 1 prompts on the days named above | none |
| 2 | 5 [calc] | chapter 3, first half: distributions and shift left | chapters 1 and 2 | the Try it block of the distribution objective |
| 3 | 5 [calc] | chapter 3, second half: lifecycles and suitability | chapter 3 first half | the Try it block of the DevOps objective |
| 4 | 6 [calc] | chapter 4 | chapters 1 to 3, mixed | none |
| 5 | 6 [calc] | chapter 5, with the arithmetic done by hand | chapter 4 | the Try it and Now alone blocks of the ROI objective |
| 6 | 6 [calc] | chapter 6 | chapters 1 to 5, mixed | the Now alone blocks |
| 7 | 4 [calc] | none | the prompts of your weakest three chapters | the mock, then review every error |
| 8 | 4 [calc] | none | the objectives in your error log | the mock again, then the official sample exam |

**Error log** (copy it, one row per wrong answer on the mock or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ct-tas-__ | TAS-_.__ | | |

**Ready when:** the mock scores at least 40 of 49 points [calc] (more than 80%, because this bank is easier than the real exam, so we ask for more than the pass mark of 32), and no objective has two open rows in the error log. Then sit the official sample exam under exam conditions. A score on this bank is not a score on the exam: the issuer's own sample exam is the readiness test.

**Traps in the wording.** "Which is NOT...", "BEST describes", "MOST likely". Applied items give numbers: do the arithmetic from your own derivation before you look at the options, and decide whether the item asks for the ROI at a given run or for the turning point. The word "only" in "challenges that only automation can address" points to the fixed list of the syllabus. Pairs that the exam swaps on purpose are in the often-confused tables: the pass-fail ratio is passed divided by failed, not a percentage; the hourglass lacks the service level while the umbrella depends on the UI alone; confirmation testing repeats the defect steps while regression checks the rest; a floating licence counts concurrent use while a runtime licence charges for execution time; first-time and maintenance deployment have different risks.

Practice: the original bank in practice/ct-tas.md holds one mock of 40 items [calc] (the sum of the chapter questions), one objective per item, with the same chapter and K split as the exam table [KB#1949] [KB#1950] [KB#1951] [KB#1952] [KB#1953] [KB#1954]; its key and the reason for every wrong option are apart in practice/ct-tas.key.md. The official sample exam questions and answers are published by ISTQB (links only, we do not copy them): https://istqb.org/?sdm_process_download=1&download_id=3572 and https://istqb.org/?sdm_process_download=1&download_id=3573 [KB#534].

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. A suite has 5 component tests, no service-level tests and 195 UI tests. Which distribution is it? a) Pyramid   b) Ice cream cone   c) Hourglass   d) Umbrella

*Try it.* Taster 2. A manual run of a pack takes 600 minutes. The automated run costs 90 minutes including maintenance. Set-up and development cost 4,200 minutes. At which run does the ROI first reach 1? a) The 7th   b) The 8th   c) The 9th   d) The 10th

*Try it.* Taster 3. In one run 90 tests passed and 30 failed, and the 30 failures trace to 5 defects. What are the pass-fail ratio and the failures per defect? a) 3.0 and 6   b) 0.33 and 6   c) 3.0 and 0.17   d) 75% and 6

*Try it.* Taster 4. Which licence model charges only for the time that tests run on cloud devices? a) Open source   b) Per user   c) Floating   d) Runtime

*Try it.* Taster 5. A test must read a text message that the native phone software receives. Why is this hard to automate? a) The test is not repeatable   b) The operating system does not let UI automation tools interact with the native software   c) A text message has no expected result   d) Mobile apps cannot be automated

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: d. Almost everything depends on UI tests: the umbrella. The ice cream cone still has a balanced service level.
- 2: c. 4,200 / (600 - 90) = 8.2, so the ROI reaches 1 at the 9th run [calc].
- 3: a. 90 / 30 = 3.0 and 30 / 5 = 6 failures per defect; the pass-fail ratio is not a percentage.
- 4: d. A runtime licence is charged for the execution time; floating counts concurrent use.
- 5: b. Operating-system restrictions block UI automation tools from native software.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- TAS-3.1.3: Try it: hourglass; first target: fill the middle (service level) to reach a pyramid; backlog: API tests for the failing service functions, contract tests between consumer and provider, then retire UI tests that repeat those checks. Now alone: target a pyramid, since the services are new; backlog: component tests with test doubles for each service, contract tests between the services, API tests of the payment functions; terminal-emulation and UI tests only for the mainframe journeys; shift right: synthetic payment monitoring in production, which finds outages before users and shows real behaviour.
- TAS-3.2.3: Try it: local, the 400 component tests (3 minutes); pull request, component plus contract (7 minutes, inside the 8-minute budget); merge, the 80 API tests (10 minutes); deploy, a UI smoke subset of the 30 journeys; nightly, all 30 UI journeys (35 minutes) and the full regression. Now alone: local, 700 component tests (5 minutes); pull request, component only (5 minutes); merge, component plus API (5 + 15 = 20 minutes); deploy to staging, a UI smoke subset (about 4 minutes); nightly and separate, the whole UI suite (40 minutes); the long UI suite is the part that moves out of the per-commit run.
- TAS-5.1.1: Try it: investment = 1,200 + 9,000 = 10,200 minutes; recurring cost per run = 300 x 0.4 = 120; net saving per run = 1,200 - 120 = 1,080; turning point = 10,200 / 1,080 = 9.4, so the 10th run. Now alone: savings per run 150 x 8 = 1,200; one-time 1,800 + 6,000 = 7,800; recurring 150 x (0.6 + 0.4) = 150; net 1,050; turning point 7,800 / 1,050 = 7.4, so the 8th run; with 6 runs savings are 7,200 against an investment of 7,800 + 900 = 8,700, an ROI of 0.83, so do not automate this pack.
- TAS-5.3.1: Try it: policies, get the bank's definition of done and development process; existing projects, look for other mobile or API automation in the bank; experts, find the bank's automation engineers; environments, learn which test environments exist and when they are free; tools and licences, ask procurement what is already paid for. Now alone: policies, the regression-report rule defines the reporting need; projects, three teams with three tools: compare and consolidate or reuse one; experts, let the engineer who knows all three lead the comparison; environments, build a shared calendar; tools, inventory the licences before buying a fourth tool.
- TAS-5.3.2: Try it: regulated domain, so keep audit evidence; C# developers, so API tests in C#; a pipeline exists; the sponsor wants proof, so report time saved; objective: automate the API regression of the top journeys in C# in the pipeline within two sprints, decided by language and stakeholder buy-in. Now alone: objective one, automate the shared backend checks in one language for all three clients (platforms and the common backend); objective two, a nightly smoke suite with open-source tools and a visual-check task for the manual testers (no budget and no programming skills decide it).
- TAS-6.2.1: Try it: evidence: 20 of 90 requirements uncovered (22%), 40 tests repeat a long set-up, run time 80 minutes; improvement areas: a shared fixture or set-up component for the 40 tests, tests for the uncovered requirements ranked by risk, moving checks to lower levels to shorten the run; evidence to collect: run time before and after, uncovered requirements, failures per defect. Now alone: triage the 25 failing scripts by cause (evidence: the failure reasons); catalogue the reusable components and merge the three date functions (evidence: duplicate count); shorten the run by removing overlap and running in parallel (evidence: time per stage); add guidelines and release notes for the framework upgrade (evidence: no repeat failures).

## 10. Sources
1. ISTQB, Certified Tester Test Automation Strategy (CT-TAS) certification page — https://istqb.org/certifications/certified-tester-test-automation-strategy-ct-tas/ — retrieved 2026-10-16 — supports [KB#517] [KB#519] [KB#520] [KB#521] [KB#522] [KB#523] [KB#524] [KB#526] [KB#534] [KB#537].
2. ISTQB, CT-TAS Syllabus v1.0 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3571 — retrieved 2026-10-16 — supports [KB#518] [KB#533] [KB#538] [KB#539] [KB#540] [KB#541] [KB#542] [KB#543] and the 33 objective entries [KB#1273] to [KB#1305] of section 3; the descriptive material of section 4 follows its chapters one to six and is our explanation.
3. ISTQB, Exam Structures & Rules Tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1949] [KB#1950] [KB#1951] [KB#1952] [KB#1953] [KB#1954], the chapter questions and points of section 3.
4. ISTQB, Exam Structures and Rules v1.2 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3829 — retrieved 2026-10-16 — supports [KB#535] [KB#536].
5. ISTQB, CT-TAS Sample Exam Questions v1.2 and Sample Exam Answers v1.2 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3572 and https://istqb.org/?sdm_process_download=1&download_id=3573 — retrieved 2026-10-16 — listed on the official page [KB#534].

Worked examples, the case study and the study plan are original illustrative material. No tool command in this page was executed.

## Recall sheet
Closed-book prompts, ten per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Introduction and Objectives** [KB#527]

- a) Name five items a test automation strategy must address.
- b) Name five objectives of test automation.
- c) Why has test automation gained relevance in Agile and cloud projects?
- d) Name six technical success factors.
- e) Does a project need all success factors?
- f) What does a pilot project show?
- g) Name the four investment criteria.
- h) Why does a short project weaken the case for automation?
- i) Who is responsible for the investment decision?
- j) What does TAE stand for?

**Chapter 2: Resources** [KB#528]

- a) Name the three ownership models.
- b) What must an organisation have for an in-house solution?
- c) What is the risk of a vendor-based solution?
- d) When is outsourcing suggested, and what must the contract contain?
- e) Name the four licence models.
- f) How is a floating licence counted?
- g) When is a runtime licence charged?
- h) Name six factors of a strategy.
- i) Which strategy factor is the first and most important cost factor?
- j) Name the two kinds of role needed, and say why full automation is not achievable.

**Chapter 3: Preparing** [KB#529]

- a) Name the three levels of the original pyramid.
- b) Name the three test types of the service level.
- c) Describe the pyramid, the ice cream cone, the hourglass and the umbrella.
- d) What does a bottom-up approach start with?
- e) How do test doubles help shift left?
- f) What is shift right and what does it aim at?
- g) Why is the return low in a waterfall model?
- h) What does in-sprint automation put into the exit criteria?
- i) Which suites run at which triggers in a DevOps pipeline?
- j) Name three challenges only automation can address and three conditions that are hard to automate.

**Chapter 4: Deployment and Release** [KB#530]

- a) Name three ways automation shortens time to market.
- b) What is a quality gate?
- c) Why are confirmation tests good candidates for automation?
- d) Name four automation approaches for operational scenarios.
- e) Name the five parts of a deployment strategy.
- f) Name three technical issues and three project risks of deployment.
- g) Name the three potential failure points.
- h) Which two deployment cases have different risks?
- i) Name the components of a test environment and of the infrastructure.
- j) Name the three kinds of contract testing.

**Chapter 5: Impact Analysis** [KB#531]

- a) State the ROI formula.
- b) Name the metrics needed to calculate savings.
- c) What does the turning point of the ROI tell you?
- d) How does the test pyramid improve the ROI?
- e) State the pass-fail ratio.
- f) What does a high ratio of failures to defects signal?
- g) What does the number of automated cases not show?
- h) Name the five organisational considerations.
- i) Name six project characteristics.
- j) Name four uses of automation report data.

**Chapter 6: Implementation and Improvement** [KB#532]

- a) Which tests are moved first from manual to automated?
- b) What happens to the cost in the transition?
- c) What is functional overlap and what is the remedy?
- d) Why capture dynamic values such as an order id?
- e) Why verify a manual test before converting it?
- f) Name the five adaptations for continuous testing.
- g) What do release notes of known defects serve?
- h) Name the two kinds of evidence for an evaluation.
- i) Name four incremental-update questions of the evaluation.
- j) Name three cross-project practices.

## Recall answers
Check each answer against the explanation under the objective named in the Syllabus map.

**Chapter 1** [KB#527]

- a) Purpose, risks, scope, stakeholders, tools, architecture, environments.
- b) Efficiency, broader and deeper coverage, better quality, lower cost and time to market, tests humans cannot do, shorter execution, more frequent testing.
- c) Faster deployment cycles and cloud applications need earlier and quicker feedback.
- d) Testability, a defined strategy, architecture, a usable framework, reporting, easy troubleshooting, a suitable environment, traceable tests, easy maintenance.
- e) No; not all are required and rarely are all met.
- f) It helps determine the tools and the viability of the technologies.
- g) Cost of introduction, lifecycle phase, project duration, maintenance cost.
- h) Too little time is left for automation to bring value.
- i) A strategic role such as the test architect or test manager.
- j) Test automation engineer.

**Chapter 2** [KB#528]

- a) Customised in-house, vendor-based, outsourced.
- b) The right TAEs, hired or trained.
- c) Extra work such as tool-defect fixes depends on the vendor and on negotiation.
- d) When the organisation does not want to build a team or has short timelines; measurable expectations and metrics.
- e) Open source, per user or machine, floating, runtime.
- f) By concurrent use.
- g) For the time spent executing tests, typical of cloud services.
- h) Time constraints, expertise and number of TAEs, hardware, licences, adaptability, maintenance, platforms, CI/CD support.
- i) The timeline.
- j) TAEs with programming and architecture skills, and subject-matter experts; exhaustive testing is not achievable, so automation cannot be either.

**Chapter 3** [KB#529]

- a) Unit (component), service, UI.
- b) Component integration, contract and API testing.
- c) Pyramid: most tests low; cone: most defects found at the UI; hourglass: the service level missing; umbrella: all UI.
- d) Component tests, starting where code coverage is low.
- e) They remove dependence on real services and data and give early feedback.
- f) Testing after release in pre-production or production to monitor performance and user preferences.
- g) Automation starts late and feedback arrives late.
- h) Test definitions, automated tests, framework updates and sometimes pipeline integration.
- i) Component at local; component and contract at pull request; integration and API at merge; smoke at deploy; larger suites separately.
- j) Synchronised execution, results in a pipeline, many configurations; hard: subjective look and feel, heavy human interaction, operating-system limits, long time dependencies.

**Chapter 4** [KB#530]

- a) Shorter test cycles, less manual effort with quick feedback, earlier testing, quality gates.
- b) An enforced measure that software must meet before it proceeds.
- c) Defects reappear in later releases.
- d) Static analysis, end-to-end, failover, backup and restore, load tests, documentation review, security, monitoring.
- e) Test environment, tools, software access, script storage, data provisioning.
- f) Issues: too many abstractions, oversized data tables, operating-system dependencies; risks: staffing, unplanned maintenance, delays, non-standard UI objects, outdated tests.
- g) Migration, deployment to production, forgetting to test the automation.
- h) First-time deployment and maintenance deployment.
- i) SUT, platform, tests and suites, tools, framework; hosts, network, platform, software dependencies, SUT.
- j) Consumer-driven, producer-driven, bidirectional.

**Chapter 5** [KB#531]

- a) ROI = savings / investment.
- b) Manual run time, automated run time, number of test cases, number of runs.
- c) The point where automation has returned its investment; a project shorter than that should not automate.
- d) Tests at the right level run faster, so the investment falls.
- e) The number of tests that passed divided by the number that failed.
- f) Redundant tests: one defect fails many tests.
- g) Coverage.
- h) Policies and practices, existing projects, experts, environments, tools and licences.
- i) Domain, platforms, language and stack, maturity, stakeholder buy-in, team knowledge, management support and budget, quality characteristics.
- j) Trends and root causes, maintenance effort, framework improvement, more shift left and right, wider coverage, defect clusters.

**Chapter 6** [KB#532]

- a) Regression tests.
- b) It rises while manual and automated testing run together.
- c) The same steps repeated in many tests; build a reusable component.
- d) Later tests depend on them.
- e) Otherwise the automated test starts from a wrong base.
- f) Suites, stubs and drivers, infrastructure, risk-benefit analysis of defects, release notes.
- g) They tell TAEs and stakeholders about known defects and when they will be fixed.
- h) Code coverage and a requirements traceability matrix.
- i) Better tools, optimisation, modularisation, awareness of reusable components, evidence of benefits, overlap, further manual cases, test design.
- j) Consistent infrastructure, configuration management of suites, common development guidelines, automated preconditions.
