# Certified Tester Advanced Level Test Automation Engineering (CTAL-TAE) v2.0

> **Status:** version 2.0 is the version on the official page [KB#27]. The page shows no sunset, retirement or replacement banner, but no verified entry confirms that either way, so the current status beyond "listed" is **not confirmed**. The syllabus revision history lists an earlier GA release dated 2016/10/21 [KB#29], and the syllabus is Version 2.0, formally released by the ISTQB General Assembly on May 3, 2024 [KB#28]. The name you gave matches the official product exactly [KB#27].
> **Level:** Advanced   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 40 questions, pass mark 43 points, 90 minutes [KB#31] [KB#32] [KB#34]
> - explain the advantages and disadvantages of test automation, and how it fits different lifecycle models (K2)
> - analyze a system under test (SUT) to choose a test automation solution, and illustrate the findings of a tool evaluation (K4)
> - explain the generic test automation architecture (gTAA), and apply layering, automation approaches, design principles and patterns (K2, K3)
> - apply pilot and deployment guidelines, and analyze deployment risks with mitigations (K3, K4)
> - apply test automation at different levels in pipelines, and explain configuration management and API dependencies (K2, K3)
> - apply data collection and analyze results, and explain how a test progress report is built (K2, K3, K4)
> - plan to verify the automation solution, and restructure testware after SUT updates (K3), and recommend improvements to a deployed solution (K4)

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name / code / version | Certified Tester Advanced Level Test Automation Engineering (CTAL-TAE) v2.0 | [KB#27] |
| Release date | Version 2.0 formally released by the ISTQB General Assembly on May 3, 2024 (2024/05/03) | [KB#28] |
| Earlier release | the revision history lists an earlier GA release dated 2016/10/21 | [KB#29] |
| Prerequisite | the Certified Tester Foundation Level v4.0 or previous versions, plus sufficient practical experience | [KB#30] |
| Exam | 40 questions · 66 total points · passing score 43 points · 90 minutes | [KB#31] [KB#33] [KB#32] [KB#34] |
| Pass rule | the ISTQB exam rules require at least 65% [KB#35]; 43 / 66 = 65.2% is our arithmetic, the page prints points only [calc] | [KB#35] |
| Extra time for non-native speakers | not confirmed for this exam on its page | not confirmed |
| Question weight | the exam has 40 questions [KB#31] for 66 points [KB#33], so some questions carry more than one point; how many points a harder question carries on this exam is not confirmed | not confirmed |
| Minimum accredited training | the syllabus requires a minimum of 21 hours of instruction [KB#36]; its eight chapter times add up to 1170 minutes, which is 19.5 hours (section 3) [calc] | [KB#36] |
| Learning objectives | 29 in total: no K1, 15 K2, 9 K3, 5 K4 (counted from the objective entries of section 3 [calc]; the syllabus prints no total) | [calc] |
| Business outcomes | 12, coded TAE-B01 to TAE-B12 | [KB#51] |
| Sample exam | 'ISTQB CTAL-TAE Sample Exam Questions v2.4', listed for download (link only) | [KB#54] |

Two numbers to hold from the start: the exam has **40 questions for 66 points** [KB#31] [KB#33], so the weight sits in the harder items, and **14 of the 29 objectives are K3 or K4** [calc]. They are in the chapters on architecture, pilot and deployment, pipelines, reporting, verification and improvement.

## 2. Who it is for, and how to study this page
CTAL-TAE is for the person who builds and maintains the automation, not only the person who writes a script. The audience on the official page is wide (testers, test analysts, automation engineers, consultants, test architects, managers, developers), but the syllabus is aimed at the test engineer who wants to implement or improve automation as a sustainable solution. It says plainly that it does not teach software engineering: you are expected to have programming skills already.

For a fresh QA engineer this is a career-direction certificate. If you enjoy code, it is the map for the next years: how to decide what to automate and with which tool, how to design a framework in layers so that a UI change costs one edit, how to run tests in a pipeline, how to read failures, and how to keep the suite healthy. If you do not yet write code, take CTFL first and learn one language; the K3 and K4 items assume you can read a class diagram and a test script.

How to study this page:
1. Read the At a glance and Syllabus map sections once to see the shape: eight chapters, one table of objectives.
2. Work through the Core concepts section chapter by chapter. Each objective has its own heading with its id, and its first line cites the verified entry. The text after it is our explanation, not the syllabus wording.
3. Do every Try it and Now alone block with a pencil, then check yourself against the answer key in the Exam preparation section only afterwards.
4. Sit the practice bank (practice/ctal-tae.md) against the clock, log every error by objective in the error log, and finish with the Recall sheet at the end of this page, closed-book. The calendar in the Exam preparation section says when.

## 3. Syllabus map
Minutes are the minimum accredited-training time per chapter; they also show where the exam weight sits. The last column is the number of exam questions for the chapter from the Exam Structures & Rules tables, with the K-level split where the table prints a consistent one. For two chapters the printed K split does not add up to the printed total, so this page uses only their totals. The syllabus has no K1 objective [calc].

| Ch. | Title | Minutes | Share of 1170 [calc] | Exam questions and K split |
|---|---|---|---|---|
| 1 | Introduction and Objectives for Test Automation | 45 [KB#37] | 3.8% [calc] | 3 [KB#1870]: K2 = 3, K3 = 0, K4 = 0 |
| 2 | Preparing for Test Automation | 180 [KB#38] | 15.4% [calc] | 5 [KB#1871]: K2 = 3, K3 = 0, K4 = 2 |
| 3 | Test Automation Architecture | 210 [KB#39] | 17.9% [calc] | 6 [KB#1903] (K split not used) |
| 4 | Implementing Test Automation | 150 [KB#40] | 12.8% [calc] | 4 [KB#1873]: K2 = 2, K3 = 1, K4 = 1 |
| 5 | Implementation and Deployment Strategies for Test Automation | 90 [KB#41] | 7.7% [calc] | 6 [KB#1904] (K split not used) |
| 6 | Test Automation Reporting and Metrics | 150 [KB#42] | 12.8% [calc] | 4 [KB#1875]: K2 = 1, K3 = 2, K4 = 1 |
| 7 | Verifying the Test Automation Solution | 135 [KB#43] | 11.5% [calc] | 6 [KB#1876]: K2 = 4, K3 = 2, K4 = 0 |
| 8 | Continuous Improvement | 210 [KB#44] | 17.9% [calc] | 6 [KB#1877]: K2 = 1, K3 = 3, K4 = 2 |

Shares are rounded to one decimal, so they add up to 99.8% [calc]. The eight chapter question counts add up to 40, the exam size [calc]. The chapter times add up to 1170 minutes, which is 19.5 hours [calc], while the syllabus text says a minimum of 21 hours [KB#36]; ISTQB does not explain the gap here, so trust the chapter times for weighting and ask your training provider which figure they use. Chapters 3, 8 and 2 are 51.3% of the time [calc]. The keywords listed under each chapter heading in the syllabus are examinable even where no objective names them.

The business outcomes are coded TAE-B01 to TAE-B12 [KB#51]; the first is "Describe the purpose of test automation" and the last is "Define continuous improvement opportunities for test automation" [KB#52]. The other ten are not quoted in the verified entries, so this page does not paraphrase them.

Every learning objective of the syllabus, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| TAE-1.1.1 | K2 | Explain the advantages and disadvantages of test automation | [KB#1703] |
| TAE-1.2.1 | K2 | Explain how test automation is applied across different software development lifecycle models | [KB#1704] |
| TAE-1.2.2 | K2 | Select suitable test automation tools for a given system under test | [KB#1705] |
| TAE-2.1.1 | K2 | Describe the configuration needs of an infrastructure that enable implementation of test automation | [KB#1706] |
| TAE-2.1.2 | K2 | Explain how test automation is leveraged within different environments | [KB#1707] |
| TAE-2.2.1 | K4 | Analyze a system under test to determine the appropriate test automation solution | [KB#1708] |
| TAE-2.2.2 | K4 | Illustrate the technical findings of a tool evaluation | [KB#1709] |
| TAE-3.1.1 | K2 | Explain the major capabilities in a test automation architecture | [KB#1710] |
| TAE-3.1.2 | K2 | Explain how to design a test automation solution | [KB#1711] |
| TAE-3.1.3 | K3 | Apply layering of test automation frameworks | [KB#1712] |
| TAE-3.1.4 | K3 | Apply different approaches for automating test cases | [KB#1713] |
| TAE-3.1.5 | K3 | Apply design principles and design patterns in test automation | [KB#1714] |
| TAE-4.1.1 | K3 | Apply guidelines that support effective test automation pilot and deployment activities | [KB#1715] |
| TAE-4.2.1 | K4 | Analyze deployment risks and plan mitigation strategies for test automation | [KB#1716] |
| TAE-4.3.1 | K2 | Explain which factors support and affect test automation solution maintainability | [KB#1717] |
| TAE-5.1.1 | K3 | Apply test automation at different test levels within pipelines | [KB#1718] |
| TAE-5.1.2 | K2 | Explain configuration management for testware | [KB#1719] |
| TAE-5.1.3 | K2 | Explain test automation dependencies for an API infrastructure | [KB#1720] |
| TAE-6.1.1 | K3 | Apply data collection methods from the test automation solution and the system under test | [KB#1721] |
| TAE-6.1.2 | K4 | Analyze data from the test automation solution and the system under test to better understand results | [KB#1722] |
| TAE-6.1.3 | K2 | Explain how a test progress report is constructed and published | [KB#1723] |
| TAE-7.1.1 | K3 | Plan to verify the test automation environment including test tool setup | [KB#1724] |
| TAE-7.1.2 | K2 | Explain the correct behavior for a given automated test script and/or test suite | [KB#1725] |
| TAE-7.1.3 | K2 | Identify where test automation produces unexpected results | [KB#1726] |
| TAE-7.1.4 | K2 | Explain how static analysis can aid test automation code quality | [KB#1727] |
| TAE-8.1.1 | K3 | Discover opportunities for improving test cases through data collection and analysis | [KB#1728] |
| TAE-8.1.2 | K4 | Analyze the technical aspects of a deployed test automation solution and provide recommendations for improvement | [KB#1729] |
| TAE-8.1.3 | K3 | Restructure the automated testware to align with SUT updates | [KB#1730] |
| TAE-8.1.4 | K2 | Summarize opportunities for use of test automation tools | [KB#1731] |


## 4. Core concepts, explained
Each objective has its own heading with its id and level, so a bank item can refer to it, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording. Three abbreviations are defined in the syllabus, and the exam relies on telling them apart: the **gTAA**, the generic test automation architecture, a high-level design concept [KB#56]; the **TAS**, the test automation solution, defined by an understanding of the functional, non-functional and technical requirements of the SUT [KB#60]; and the **TAF**, the test automation framework, the foundation of a TAS that often includes a test harness, test libraries, test scripts and test suites [KB#58]. The test automation architecture (TAA) is the technical design of a TAS.

**Chapter 1: Introduction and Objectives for Test Automation (45 minutes) [KB#37]; exam: 3 questions, K2 = 3, K3 = 0, K4 = 0 [KB#1870]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Advantage / limit of automation | An advantage is repeatability, speed and coverage of tests that are impossible by hand; a limit is that only what was programmed gets checked and only machine-interpretable results can be verified. |
| Waterfall / V-model / Agile automation | Waterfall automates in parallel with or after implementation; the V-model can have a TAF per test level; Agile allows in-sprint automation across all levels. |
| Low-code or no-code tool / code framework | Low-code and no-code suit testers with little programming; a code framework in the SUT's language lets developers help and people cross-train. |

### TAE-1.1.1 Explain the advantages and disadvantages of test automation (K2) {#TAE-1.1.1}
Syllabus objective [KB#1703].

Test automation is any of: using purpose-built tools to control and set up test suites, executing tests automatically, and comparing actual with expected results. **Advantages:** more tests per build, tests impossible by hand (real-time response, parallel and remote execution), faster and more consistent execution, less human error, quicker feedback, better use of test resources. **Disadvantages:** extra cost (a test automation engineer, hardware, training), an up-front investment, time to develop and maintain, the need for clear objectives, rigid tests that adapt poorly to SUT change, and defects introduced by the automation itself. **Limits:** not every manual test can be automated; automation checks only what it was programmed to check; only machine-interpretable results can be verified, so some quality characteristics stay manual; it needs an automated test oracle.

*Worked example.* An illustrative break-even (our simple model, not a syllabus formula). A regression check takes 4 hours by hand per cycle. Automating it costs 40 hours once, then 1 hour per cycle for maintenance and failure analysis.
- Automation pays back when 4n > 40 + n, so n > 13.3: from the 14th cycle onward.
- If the SUT changes so that maintenance rises to 3 hours per cycle, then 4n > 40 + 3n gives n > 40, and the case is weak.
- This is why the syllabus insists on clear objectives and a maintainable design.

### TAE-1.2.1 Explain how test automation is applied across different software development lifecycle models (K2) {#TAE-1.2.1}
Syllabus objective [KB#1704].

In a waterfall model automation is implemented in parallel with or after implementation, and runs happen in the verification phase. In the V-model a TAF per test level is possible and recommended. In Agile the test automation engineers and the business representatives agree the roadmap, and removing silos allows *in-sprint automation* that covers all test levels with suitable depth.

### TAE-1.2.2 Select suitable test automation tools for a given system under test (K2) {#TAE-1.2.2}
Syllabus objective [KB#1705].

Analyse the SUT first, take the project requirements as the baseline, count the cost and look at the team. Low-code or no-code tools may suit testers with little programming. For technical testers choose a tool whose language matches the SUT, so that developers can help to debug and people can cross-train.

**Chapter 2: Preparing for Test Automation (180 minutes) [KB#38]; exam: 5 questions, K2 = 3, K3 = 0, K4 = 2 [KB#1871]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Observability / controllability / architecture transparency | Observability: interfaces that show what the SUT does. Controllability: interfaces to act on the SUT. Architecture transparency: documentation of components and interfaces. |
| Build environment / integration environment | The build (CI agent) runs component, component-integration tests and static analysis with no deployment; integration runs the full automated UI or API suite, black-box only. |
| Pre-production / production | Pre-production is closest to production and runs non-functional tests and acceptance; production runs checks while users interact (canary, blue/green, A/B). |
| SUT analysis / tool evaluation | Analysis finds the requirements for the approach and architecture; evaluation compares tools against those requirements in a table. |

### TAE-2.1.1 Describe the configuration needs of an infrastructure that enable implementation of test automation (K2) {#TAE-2.1.1}
Syllabus objective [KB#1706].

Testability is a non-functional requirement, usually designed by the software architect with the test automation engineer pointing out gaps. It has three aspects: **observability** (interfaces that show what the SUT does), **controllability** (interfaces to act on the SUT: UI elements, function calls, protocols, signals) and **architecture transparency** (documentation of components and interfaces). Practical enablers are accessibility identifiers on UI elements, and system or deployment variables that switch behaviour for testing.

### TAE-2.1.2 Explain how test automation is leveraged within different environments (K2) {#TAE-2.1.2}
Syllabus objective [KB#1707].

| Environment | Typical automated tests | Note |
|---|---|---|
| Local development | component, GUI and API tests; white-box checks in the IDE | earliest feedback |
| Build (CI agent) | component and component-integration tests, static analysis, no deployment | quality gates |
| Integration | full automated UI or API suite, black-box only | first place where monitoring should exist |
| Pre-production | non-functional (performance), acceptance, the existing suite if needed | closest to production, monitored |
| Production | functional and non-functional checks while users interact | canary release, blue/green deployment, A/B testing |

### TAE-2.2.1 Analyze a system under test to determine the appropriate test automation solution (K4) {#TAE-2.2.1}
Syllabus objective [KB#1708].

The analysis produces the requirements for the approach and the architecture: which test process activities to automate (management, design, generation, execution), which test levels and types, which roles and skills, which products and what lifetime, which kinds of SUT the solution must support, the quality of the test data, and how to emulate the parts that cannot be reached, such as third-party systems. Do it together with manual testers, business analysts and business stakeholders.

*Worked example.* A logistics company has a web portal and an order API; 8 manual testers run 300 regression cases per release.
- Findings: the API covers 70% of the business rules and is stable; the portal UI changes often; test data comes from a shared database refreshed weekly; the payment gateway cannot be reached from test environments.
- Requirements: automate execution of API tests first (levels: component integration and system); data per test created through the API; emulate the payment gateway with a stub; a few UI journeys later.
- Skills: two testers who can code, one developer pairing; lifetime of the product: 5 years, so maintainability is a requirement.

*Try it.* A mobile app has a backend API, a GUI, and a push-notification service run by a third party; the manual regression pack has 120 cases and a release every 2 weeks.
- Findings so far: the API is stable; the GUI is redesigned every quarter.
- Finish: say which activities and levels you would automate first, what you must emulate, and which skill the team needs.

*Now alone.* An insurance back-office system has a thick-client UI, a nightly batch job and a SOAP interface; test data is anonymised copies of production, refreshed monthly; 6 testers, none of whom writes code. List the requirements for the approach (activities, levels, emulation, data, skills) and name the main risk of the analysis.

### TAE-2.2.2 Illustrate the technical findings of a tool evaluation (K4) {#TAE-2.2.2}
Syllabus objective [KB#1709].

Capture the findings in a **comparison table**: tools in columns, requirements in rows, cells holding properties and priorities. Typical rows: language and IDE; configuration for different environments; test data management; support for different test types; reporting; integration with CI/CD, task tracking and test management; scalability, maintainability, modifiability, compatibility, reliability. The syllabus asks for the table and for demonstrating the proposal to stakeholders; it does not prescribe a scoring formula. A weighted score is a common way to read it.

*Worked example.* Weights from 1 to 5: language fit 5, CI/CD integration 5, reporting 3, test data handling 2, licence cost 4, learning curve 3. Total weight 22, so the maximum score is 22 x 5 = 110.
- Tool A (open-source code framework): scores 5, 5, 3, 3, 5, 3. Weighted: 25 + 25 + 9 + 6 + 20 + 9 = 94, which is 85% of 110.
- Tool B (commercial low-code): scores 3, 4, 5, 4, 2, 5. Weighted: 15 + 20 + 15 + 8 + 8 + 15 = 81, which is 74%.
- Tool C (capture/playback): scores 2, 3, 4, 2, 2, 5. Weighted: 10 + 15 + 12 + 4 + 8 + 15 = 64, which is 58%.
- Recommendation: A, confirmed by a pilot. If the team had no programmers, the learning-curve and language weights would change and B might win. The findings, not the arithmetic, are what the stakeholders review.

*Try it.* Weights: reporting 4, CI/CD integration 5, test data handling 3. Tool X scores 4, 5, 2; tool Y scores 5, 3, 5.
- Total weight 12, maximum 60. Tool X so far: 4 x 4 = 16 for reporting.
- Finish both weighted scores, their percentages of the maximum, and say which tool you propose and what you would still check.

*Now alone.* Six requirements with weights 5, 5, 4, 3, 2, 1 and three tools scoring (4,5,3,2,4,5), (5,3,4,4,3,3), (3,4,5,5,5,3). Compute the weighted scores and the percentages, rank the tools, and name one finding that would change your recommendation even if the best score stays the same.

**Chapter 3: Test Automation Architecture (210 minutes) [KB#39]; exam: 6 questions, the K split is not used [KB#1903]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| gTAA / TAA | The gTAA is the generic, abstract design concept; the TAA is the technical design of one TAS, with its tools, libraries and connectivity. |
| TAF / TAS | The TAF is the foundation (harness, libraries, scripts, suites); the TAS is the whole solution including SUT-specific adaptors and the tools. |
| Test script layer / business logic layer / core libraries | Scripts hold test cases and call the business layer; the business layer holds SUT-dependent libraries; core libraries are independent of any SUT. |
| Data-driven / keyword-driven | Data-driven: same script, many data rows. Keyword-driven: steps built from keywords plus data, usually on top of data-driven. |
| Facade / page object / flow model | A facade exposes only what test cases need; a page object keeps one page's locators in one class; a flow model is a facade over page objects holding user actions. |

### TAE-3.1.1 Explain the major capabilities in a test automation architecture (K2) {#TAE-3.1.1}
Syllabus objective [KB#1710].

The gTAA is an abstract view of how test automation communicates with the SUT, project management, test management and configuration management. It has four interfaces: the SUT interface (TAF to SUT), the project management interface (automation development progress), the test management interface (mapping of test case definitions to automated tests) and the configuration management interface (CI/CD pipelines, environments, testware). It has four core capabilities: **test generation** (optional, from a test model), **test definition**, **test execution** (with logging and reporting) and **test adaptation** (adaptors that reach the SUT through APIs, protocols and services).

### TAE-3.1.2 Explain how to design a test automation solution (K2) {#TAE-3.1.2}
Syllabus objective [KB#1711].

A TAS is defined by the functional, non-functional and technical requirements of the SUT plus the tools needed, with extra SUT-specific adaptors if required. The TAA is its technical design: tools and libraries, plugins, connectivity (firewalls, databases, URLs, mocks and stubs, queues, protocols), links to test and defect management, and version control. Design starts from the requirements found in the SUT analysis, keeps layers few, and leaves the adaptation layer replaceable.

### TAE-3.1.3 Apply layering of test automation frameworks (K3) {#TAE-3.1.3}
Syllabus objective [KB#1712].

Keep layers few. The syllabus uses three. *Test scripts*: the test case repository and suite annotations; they call the business logic layer and **must not call core libraries directly**. *Business logic*: all SUT-dependent libraries; it extends core classes or uses their facades, and sets up the TAF against the SUT. *Core libraries*: everything independent of any SUT, reusable across projects with the same technology stack (several TAFs on one core).

*Worked example.* Six artefacts of a web TAF: LoginTest.py, CheckoutTest.py, LoginPage.py, CartPage.py, wait_until.py, http_client.py.
- Test scripts layer: LoginTest.py and CheckoutTest.py (they call LoginPage and CartPage, never wait_until directly).
- Business logic layer: LoginPage.py and CartPage.py (SUT-dependent locators and actions).
- Core libraries: wait_until.py and http_client.py (no SUT knowledge).
- Violation found: CheckoutTest.py imports http_client directly: 1 call from the script layer to the core layer. Fix: add a method in CartPage that wraps the call.

*Try it.* Artefacts: ApiTests.py, OrderApi.py (endpoint paths of the SUT), json_utils.py, retry.py, InvoiceTests.py.
- Layer so far: ApiTests.py and InvoiceTests.py are test scripts.
- Finish: place the other 3 artefacts, and say what is wrong if InvoiceTests.py calls retry.py directly.

*Now alone.* A TAF has these files: SmokeSuite.py, LoginSteps.py, Locators.py (CSS selectors of the SUT), logging_setup.py, date_utils.py, PaymentSteps.py. Assign each to a layer, find any rule that is broken if SmokeSuite.py contains `import date_utils`, and name how many TAFs can share the core libraries in a company with three SUTs on one technology stack.

### TAE-3.1.4 Apply different approaches for automating test cases (K3) {#TAE-3.1.4}
Syllabus objective [KB#1713].

| Approach | Idea | Main pros | Main cons |
|---|---|---|---|
| Capture/playback | record manual actions (no-code if the code is hidden, low-code if exposed) | quick start | hard to maintain and scale; the SUT must exist while recording; tied to the SUT version |
| Linear scripting | scripts without custom libraries, possibly edited recordings | easy start, easier to edit than raw recordings | still hard to maintain and scale; some programming needed |
| Structured scripting | reusable test libraries, steps and user journeys | easy to maintain, scale and port; business logic separate from scripts | needs programming; large initial investment |
| TDD | test first: red, green, refactor | better code quality and testability, easier coverage, fewer defects reach upper levels | learning time; false confidence if done badly |
| Data-driven (DDT) | same script, many data rows (csv, xlsx, DB) | cheap to add tests; analysts can specify tests | needs test data management |
| Keyword-driven (KDT) | steps built from keywords plus data, usually on top of DDT | business and test analysts take part; usable for manual tests | keywords are costly to implement; overkill for small systems |
| BDD | Given / When / Then in feature files executed by a tool | shared language, scenarios double as tests, usable on several pyramid levels | negative and edge cases still need adding; risk of treating it as only a writing style; complex steps hamper debugging |

*Worked example.* Situations and choices.
- S1: 200 login checks with different user and password pairs, same steps: data-driven (add a row, not a script).
- S2: analysts who cannot code want to assemble tests from business words such as "add item", "pay": keyword-driven.
- S3: a demo for a stakeholder next week on a screen that will be replaced: capture/playback is acceptable, for a short life.
- S4: a product owner wants each criterion written as Given / When / Then and checked on every build: BDD.

*Try it.* Choose an approach and give one con for each.
- S1: 15 user journeys that share the same 12 steps (log in, search, add item, pay), to be maintained for years. Choice so far: structured scripting.
- S2: a function library under construction, written so that each unit test is written before the code.
- Finish: name the approach for S2, and the con you accept in S1.

*Now alone.* Pick one approach for each and justify it with one pro and one con. (a) 500 price rules held in a spreadsheet by a business analyst. (b) a team of 3 testers with no programming skills who need a first suite in 2 weeks. (c) acceptance criteria agreed with the business that must stay readable by them. (d) a long-lived suite for a core banking API.

### TAE-3.1.5 Apply design principles and design patterns in test automation (K3) {#TAE-3.1.5}
Syllabus objective [KB#1714].

The object-oriented principles are encapsulation, abstraction, inheritance and polymorphism. The SOLID principles are single responsibility, open-closed, Liskov substitution, interface segregation and dependency inversion (the syllabus text writes "interface substitution" for the fourth letter). The patterns: **facade** (expose only what test cases need), **singleton** (one driver talking to the SUT), **page object model** (locators in one class, so a UI change is a one-place edit) and **flow model** (a facade over page objects holding user actions, a "double facade", so steps are reused across scripts).

*Worked example: layered TAF in Python.* The layers below were run with a small fake driver (Python 3, standard library only; the output was "demo passed"). The `Driver` protocol is the adaptation layer; in real life a Selenium or Playwright wrapper implements it, and a fake driver stood in for the browser.
```python
import logging, time
from typing import Callable, Protocol

#---------- core libraries: independent of any SUT ----------
log = logging.getLogger("taf")

def wait_until(condition: Callable[[], bool], timeout: float = 5.0, poll: float = 0.1) -> None:
    """Dynamic wait by polling with a timeout: never wait forever."""
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        if condition():
            return
        time.sleep(poll)
    raise TimeoutError(f"condition not met within {timeout}s")

class Driver(Protocol):  # test adaptation layer
    def fill(self, locator: str, text: str) -> None: ...
    def click(self, locator: str) -> None: ...
    def text_of(self, locator: str) -> str: ...

#---------- business logic layer: SUT dependent (page object) ----------
class LoginPage:
    USER, PASSWORD, SUBMIT, MESSAGE = "#user", "#password", "#login", "#message"  # locators in ONE place
    def __init__(self, driver: Driver) -> None:
        self.d = driver
    def login(self, user: str, password: str) -> "LoginPage":
        log.info("login as %s", user)
        self.d.fill(self.USER, user); self.d.fill(self.PASSWORD, password); self.d.click(self.SUBMIT)
        return self
    def message(self) -> str:
        wait_until(lambda: self.d.text_of(self.MESSAGE) != "")
        return self.d.text_of(self.MESSAGE)

#---------- test script layer: data-driven, no direct driver calls ----------
CASES = [("ana", "s3cret", "Welcome ana"),
         ("ana", "wrong", "Invalid credentials"),
         ("", "", "Invalid credentials")]

def test_login_data_driven(driver_factory):   # driver_factory supplied by a fixture
    for user, pw, expected in CASES:
        assert LoginPage(driver_factory()).login(user, pw).message() == expected
```
- What it shows: the test script never touches the driver or a core library directly; a login-screen redesign changes four locator strings in one class; new data rows add tests without code (data-driven); the wait is a poll with a timeout, not a fixed sleep.
- Numbers: 240 scripts that each repeat the login locators need 240 edits for a redesign; with the page object they need 1 edit.

*Try it.* Four scripts each contain the locator "#cart-total" and the steps "open cart, read total".
- Pattern so far: the locator moves to a CartPage class (page object model).
- Finish: name the pattern that gives scripts one call such as `checkout_with(items)`, and say how many edits a change of the locator needs before and after.

*Now alone.* A suite creates a new browser session in every test class and passes it around as a global. Name the pattern that fixes this, the SOLID letter violated if a single class both clicks buttons and writes the report file, and the pattern that lets a script call `buy_item("book")` without knowing the pages.

**Chapter 4: Implementing Test Automation (150 minutes) [KB#40]; exam: 4 questions, K2 = 2, K3 = 1, K4 = 1 [KB#1873]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Pilot / full deployment | A pilot is short and steers the project (scope, tools, prototypes, CI integration); deployment follows the decision of test engineers and managers. |
| Packaging / test structuring | Packaging is version control of testware like the SUT; test structuring is harness and fixtures that give repeatable, atomic tests. |
| Log levels | From most to least severe: Fatal, Error, Warn, Info, Debug, Trace. |
| Maintainability factor / risk | Factors support maintainability (clean code, patterns); risks (firewall, resources, updates) threaten deployment. |

### TAE-4.1.1 Apply guidelines that support effective test automation pilot and deployment activities (K3) {#TAE-4.1.1}
Syllabus objective [KB#1715].

A pilot is short but steers the project. Define its validation scope; evaluate programming language(s), tools, test levels, test case selection and the development approach; build several prototypes if needed; set timelines and check progress periodically; integrate with CI/CD during the pilot to expose problems early; judge non-technical aspects too (team knowledge, structure, licensing and organisation rules). Test engineers and test managers then decide success or failure.

*Worked example.* A pilot for the order API suite.
- Scope: 30 stable, high-value test cases of 300; 2 prototypes (a code framework and a low-code tool); time box 4 weeks, progress checked weekly.
- CI integration: the build agent runs the 30 cases from week 1; this exposed a missing firewall opening in week 1 instead of week 10.
- Non-technical: 2 of 8 testers can code; the licence of the low-code tool needs approval.
- Decision: the code framework wins on maintainability; success criteria (28 of 30 cases stable over 10 runs) met, so scale up.

*Try it.* A team plans a pilot of 20 cases over 3 weeks.
- Given: scope 20 stable cases; 1 prototype so far.
- Finish: add the CI step, a weekly checkpoint, one non-technical aspect to judge, and who decides at the end.

*Now alone.* You must run a pilot for a mobile app suite on real devices with a 5-week time box and a team of 4. Write the pilot plan: scope, what to evaluate, CI/CD integration, checkpoints, non-technical aspects, and the success criteria with numbers.

### TAE-4.2.1 Analyze deployment risks and plan mitigation strategies for test automation (K4) {#TAE-4.2.1}
Syllabus objective [KB#1716].

From the pilot you may see firewall openings and resource use (CPU, RAM); also network reliability and, for real mobile devices, power, battery and network. The technical risks: **packaging** (version control of the testware like the SUT), **logging**, **test structuring** (a harness and fixtures give repeatable, atomic tests) and **updating** (automatic updates of agents and devices). The log levels, from most to least severe, are Fatal, Error, Warn, Info, Debug and Trace.

*Worked example.* Pilot findings and plan.
- Risk: the build agent cannot reach the test environment (firewall). Mitigation: request the opening before the pilot, record it in the deployment checklist.
- Risk: 8 parallel browsers use 6 GB of a 8 GB agent and tests time out. Mitigation: cap parallelism at 4, monitor memory, size the agent.
- Risk: an automatic device update broke 12 of 40 mobile tests overnight. Mitigation: pin device and agent versions, schedule updates after a smoke run.
- Risk: a failure cannot be traced because logging is at Info only. Mitigation: set Debug for failing tests, keep Fatal and Error for gates.

*Try it.* A pilot shows: tests need a test database that is rebuilt manually; test code lives on one laptop; two tests change shared data and fail when run in a different order.
- Risk 1 so far: test code on one laptop (packaging). Mitigation: version control with tags per SUT release.
- Finish: name the risks of the other two findings and a mitigation for each.

*Now alone.* A deployment has 25 real devices on a lab network, 3 build agents with automatic OS updates, and tests that log only "FAILED". List four risks, name for each the category (packaging, logging, test structuring, updating or an infrastructure risk), and give a mitigation and the log level you would set.

### TAE-4.3.1 Explain which factors support and affect test automation solution maintainability (K2) {#TAE-4.3.1}
Syllabus objective [KB#1717].

Follow clean-code ideas: meaningful names (`loginButton`), a logical project structure, no hardcoding (use data-driven input and constants), few parameters, short methods, logging, design patterns where they help, and testability. Use static analysers and formatters, and an agreed branching strategy in version control.

**Chapter 5: Implementation and Deployment Strategies for Test Automation (90 minutes) [KB#41]; exam: 6 questions, the K split is not used [KB#1904]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Component tests / system tests in a pipeline | Component tests are a build-step quality gate; system tests run in the continuous deployment pipeline as the last gate of the delivered SUT. |
| Tests in the deployment phase / in a separate pipeline | In the deployment phase a failure can roll the deployment back but a rerun needs a redeploy; a separate pipeline is flexible but not a gate. |
| Consumer-driven / provider-driven contract | Consumer-driven: the consumer states what it expects. Provider-driven: the provider publishes how it behaves. |
| Feature-toggle configuration / testware release tags | Two ways to match testware to a SUT release: toggles per release or environment, or releasing testware with the SUT version by tags or branches. |

### TAE-5.1.1 Apply test automation at different test levels within pipelines (K3) {#TAE-5.1.1}
Syllabus objective [KB#1718].

| Test | Pipeline position | Role |
|---|---|---|
| Configuration tests for the TAF itself | during the build | check file paths exist; a kind of component test |
| Component tests | build step | quality gate, central to CI |
| Component integration tests | CI, run with component tests when low-level | quality gate |
| System tests | continuous deployment pipeline | last gate of the delivered SUT |
| System integration tests | continuous delivery pipeline | gate between separately developed components |

For system integration, system and acceptance tests the syllabus gives two ways: (1) run them as part of the deployment phase, so failing tests can roll the deployment back, but a rerun needs a redeploy; (2) run them as a separate pipeline triggered by a successful deployment, which is flexible per deployment but not a gate, so a rollback needs a manual step. Simple deployment checks can confirm that the SUT is up. Pipelines also run nightly regression and periodic non-functional tests.

*Worked example.* Place 5 suites in a pipeline with stages build, deploy-to-test, nightly.
- 400 unit tests (3 minutes): build stage, gate on every commit.
- 60 API component-integration tests (6 minutes): build stage after unit tests, gate.
- 12 smoke checks after deployment (2 minutes): deployment phase, so a failure rolls the deployment back.
- 90 UI regression tests (40 minutes): a separate pipeline triggered by deployment, and a nightly full run; not a gate.
- Result: a commit gets its verdict in 9 minutes; the 40-minute suite does not delay it.

*Try it.* Suites: 250 unit tests (2 minutes), 30 contract tests between two services (4 minutes), 8 end-to-end journeys (25 minutes).
- Placement so far: unit tests in the build stage.
- Finish: place the other two, say which are gates, and give the time to the first verdict if the gates run in sequence.

*Now alone.* A team has 1200 unit tests (5 minutes), 150 component-integration tests (10 minutes), 20 system integration checks against a partner sandbox (15 minutes), 300 UI tests (60 minutes), and a performance test (45 minutes). Place each in a pipeline with the reasoning, and compute the time to the first verdict.

### TAE-5.1.2 Explain configuration management for testware (K2) {#TAE-5.1.2}
Syllabus objective [KB#1719].

Three things are configured: the environment configuration (URLs, credentials), the test data, and the suites and cases. Match the testware to the SUT release either with feature-toggle configurations per release or environment, or by releasing the testware with the same version as the SUT using tags or branches.

### TAE-5.1.3 Explain test automation dependencies for an API infrastructure (K2) {#TAE-5.1.3}
Syllabus objective [KB#1720].

Know the API connections and their documentation (parameters, headers, request-response types). **Contract testing** verifies that services can communicate and that the shared data matches agreed rules; it goes beyond schema validation and records interactions in a contract used to verify both parties. *Consumer-driven*: the consumer states what it expects. *Provider-driven*: the provider publishes how it behaves. The benefit is that defects in the underlying services are found early and are easier to trace.

**Chapter 6: Test Automation Reporting and Metrics (150 minutes) [KB#42]; exam: 4 questions, K2 = 1, K3 = 2, K4 = 1 [KB#1875]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Failed / TAS failure | Failed: the SUT does not meet the expectation. TAS failure: the defect is in the automation or its environment, not the SUT. |
| TAS data / SUT data | TAS data is primary, SUT data is secondary when you analyse a failure. |
| Assertion / ignored difference | An assertion compares actual with expected; expected differences such as dates and times are ignored. |
| Test progress report for management / for technical stakeholders | Management reads trends such as pass-fail ratio and reliability; technical stakeholders need the detail. |

### TAE-6.1.1 Apply data collection methods from the test automation solution and the system under test (K3) {#TAE-6.1.1}
Syllabus objective [KB#1721].

Sources: SUT logs (UI, API, application, web server, database), TAF logs as an audit trail, build and deployment logs, production monitoring, performance test logs, screenshots and recordings. Compare actual and expected with **assertions** and make the pass/fail status reliable; ignore expected differences such as dates and times. The TAS log should hold: the current test case with start and end time; the status (passed, failed, or **TAS failure**, where the defect is not in the SUT); low-level step details with timing; a counter in long reliability or stress runs; the random values used; enough action detail to replay the run; screenshots; crash dumps and stack traces; and logs that may be overwritten. For SUT logging, log configuration and versions at start-up, and make test and SUT logs correlatable by time stamp. Use a **correlation ID or trace ID** to follow one request across systems.

*Worked example.* A nightly UI test of "place order" failed with "element not found" at step 4.
- Collect: the TAF log (step 4 at 02:14:07, 8.2 seconds after step 3), a screenshot (an error banner), the API log (HTTP 503 from the stock service at 02:14:06), the trace ID 7f3a that ties the UI call to the stock service log.
- Status: failed (the SUT returned an error), not a TAS failure.
- Evidence for the defect report: the 4 items above, each with its time stamp.

*Try it.* A test "export report" failed at 11:30:12 with a timeout. Available: the TAF log, a screenshot (blank page), the web server log, a recording, the database log.
- Pick so far: the TAF log (step and time) and the screenshot.
- Finish: choose 2 more sources, say what each would show, and what ties them together.

*Now alone.* A suite of 80 API tests ran on a new build; 12 failed at 03:02. You have the test log, the application log, the database log, the pipeline log and production monitoring. State which sources you collect for the first analysis, what the TAS log must contain for a failed test, and how a trace ID helps.

### TAE-6.1.2 Analyze data from the test automation solution and the system under test to better understand results (K4) {#TAE-6.1.2}
Syllabus objective [KB#1722].

The syllabus routine for analysing a failure has five steps. First, has the same failure happened before (a known defect in the SUT or the TAS)? Second, if not, identify the test case and what it tests. Third, find the test step where it failed. Fourth, compare the SUT state with the expectation using screenshots, API and network logs. Fifth, if the SUT is wrong, log a defect with the evidence. Special cases: if actual and expected match yet the test failed, suspect a defect in the TAS or an invisible mismatch; if the environment was down, many tests fail at once with seemingly real failures, so check the SUT logs for outages. TAS data is primary, SUT data secondary.

*Worked example.* Last night 17 of 200 tests failed.
- Step 1: 5 of the 17 match a known defect in the tracker (a TAS defect in a locator): excluded.
- Step 2 and 3: the other 12 are payment tests that fail at step 5, "confirm payment".
- Step 4: all 12 failures carry the trace prefix from the payment service, and its log shows a 500 error from 01:58.
- Step 5: log one defect against the SUT with the trace IDs. Root cause sits in the SUT, not in 12 scripts.
- Trend: the pass rate over the last four nights was 196, 191, 187 and 183 of 200, that is 98.0%, 95.5%, 93.5% and 91.5%, a fall of about 2.2 points a night.

*Try it.* A run shows 40 of 300 tests failing between 04:10 and 04:25; the failing tests belong to 6 different features; each log shows "connection refused".
- Step 1 so far: no known defect matches.
- Finish: say what the pattern suggests (special case), what you check next, and whether you log 40 defects.

*Now alone.* A test "apply coupon" fails although the logged actual result equals the expected result "10.00". Analyse it with the five steps and the special cases, and say where the defect most likely sits and which data you trust first.

### TAE-6.1.3 Explain how a test progress report is constructed and published (K2) {#TAE-6.1.3}
Syllabus objective [KB#1723].

A report holds the results, the SUT information and the environment documentation; the failures with their reasons; the execution history and the owner. Publish it to all stakeholders (web, cloud, mailing list, test management tool, chat bot). Management wants trends such as the pass-fail ratio and reliability, operational stakeholders want product-use metrics, technical stakeholders want the detail. Dashboards aggregate data from pipelines, project tools and repositories, and machine-learning analysis can group failures and spot broken locators.

**Chapter 7: Verifying the Test Automation Solution (135 minutes) [KB#43]; exam: 6 questions, K2 = 4, K3 = 2, K4 = 0 [KB#1876]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Verifying the TAS / testing the SUT | The automation is software and needs verification itself: install, setup, connectivity and TAF component tests. |
| Repeatability / intrusiveness | Repeatability: non-deterministic tests (for example race conditions) leave the active suite. Intrusiveness: a tightly coupled TAS can show failures that never occur in production. |
| Failing unexpectedly / passing unexpectedly | Both need root-cause analysis: logs, performance data, setup and teardown, isolated runs and the existence of assertions. |
| Static analysis of the SUT / of the automation code | Both are scanned; a plaintext password in a test script is the syllabus example of what the scan catches. |

### TAE-7.1.1 Plan to verify the test automation environment including test tool setup (K3) {#TAE-7.1.1}
Syllabus objective [KB#1724].

Plan for: tool installation, setup and configuration (prefer automated installation from a repository so that every run uses the same TAS version); repeatable setup and teardown of environments; connectivity checks for internal and external systems and permissions for logs; and component tests of the TAF itself, including non-functional ones (performance degradation, memory leaks, interoperability).

*Worked example.* A verification plan for 3 new build agents.
- Installation: the agent image installs the TAS from the package repository, version 4.2.0; check the version string on each agent (3 of 3).
- Setup and teardown: a script creates and removes the test database; run it 5 times, expected 5 clean states.
- Connectivity: ping the test environment, the partner sandbox and the log share; 3 agents x 3 targets = 9 checks.
- TAF component tests: 20 library tests plus a soak test of 2 hours to detect memory growth (limit 10% above the start).

*Try it.* A new TAS release goes onto 2 agents.
- Plan so far: install from the repository, check the version.
- Finish: add the setup and teardown check, 2 connectivity checks, a permission check for logs, and one non-functional TAF check.

*Now alone.* Plan the verification of an automation environment of 5 mobile devices, a device farm service, and a CI server, before the first nightly run. List the checks by area (tool setup, environment setup and teardown, connectivity and permissions, TAF component tests) with an expected result for each.

### TAE-7.1.2 Explain the correct behavior for a given automated test script and/or test suite (K2) {#TAE-7.1.2}
Syllabus objective [KB#1725].

Check the suite composition: every case has expected results and data, and the versions are correct. Watch the first use of a new TAF feature closely. Consider repeatability: move non-deterministic tests (for example race conditions) out of the active suite and analyse them separately. Consider intrusiveness: a tightly coupled TAS can show failures that never occur in production.

### TAE-7.1.3 Identify where test automation produces unexpected results (K2) {#TAE-7.1.3}
Syllabus objective [KB#1726].

Run root-cause analysis on tests that fail or pass unexpectedly: logs, performance data, setup and teardown; run isolated tests; check that assertions exist (missing assertions give inconclusive results). The defect may be in the test, the SUT, the TAF, the hardware or the network.

### TAE-7.1.4 Explain how static analysis can aid test automation code quality (K2) {#TAE-7.1.4}
Syllabus objective [KB#1727].

Scan the SUT and the automation code; static analysis is proactive defect detection and part of DevSecOps. A plaintext password in a test script is the syllabus example of what the scan catches.

**Chapter 8: Continuous Improvement (210 minutes) [KB#44]; exam: 6 questions, K2 = 1, K3 = 3, K4 = 2 [KB#1877]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Hard-coded wait / polling / event subscription | Hard-coded waits are a root cause of many defects; polling with a timeout is better; subscribing to SUT events, also with a timeout, is better still. |
| Test histogram / schema validation | A histogram shows result trends and finds fragile cases; schema validation checks that API responses match the specification in one assertion. |
| Self-healing locator / manual locator fix | AI-based tools detect a changed locator and apply a self-healing algorithm, and report what changed; the report must still be reviewed. |
| Restructure / bolt on | Restructure the TAA properly after a SUT update; do not bolt on new code beside the old structure. |

### TAE-8.1.1 Discover opportunities for improving test cases through data collection and analysis (K3) {#TAE-8.1.1}
Syllabus objective [KB#1728].

A *test histogram* shows result trends and identifies fragile cases to refactor. AI-based tools can detect a changed locator and apply a self-healing algorithm, and report what changed. *Schema validation* checks that API responses match the specification: if an API has six mandatory string elements, one schema check replaces six individual assertions and keeps the test code short.

*Worked example.* Results of 10 nightly runs for 4 tests: T1 passes 10, T2 passes 9 and fails 1, T3 passes 6 and fails 4 (never twice in a row), T4 passes 10 but takes 3 seconds more each run.
- Histogram reading: T3 is fragile (40% failures, intermittent): refactor, look for a hard-coded wait or shared data.
- T4 is a performance trend: report it, it is not a test defect.
- T2 failed once: watch, no change yet.
- Schema check: an order API response has 6 mandatory fields; 1 schema assertion replaces 6, and also catches a missing field in the 7th place.

*Try it.* Results over 8 runs: A passes 8; B passes 5 and fails 3 at different steps; C fails 8 at the same step since a UI release.
- Reading so far: A is stable.
- Finish: say what B and C suggest, and what you do with each.

*Now alone.* A histogram of 20 runs shows: test P passes 20; test Q passes 14 and fails 6 on the same assertion on 6 consecutive nights; test R passes 17 and fails 3, all on Mondays. Interpret each, name an improvement for each, and say where a schema validation could shorten a test of an API with 9 mandatory fields.

### TAE-8.1.2 Analyze the technical aspects of a deployed test automation solution and provide recommendations for improvement (K4) {#TAE-8.1.2}
Syllabus objective [KB#1729].

Recommendations cover: scripting (move toward keyword-driven; consolidate overlapping steps into library functions; parameterise); recovery after failure; **waits**; test execution (parallel environments, split suites, remove duplicates, schedule batch jobs); verification methods (one standard set); the TAA (add testability early, because late is expensive); the TAF (pilot and impact analysis before a core-library upgrade); setup and teardown (move repeated actions into methods, use web service calls for preconditions); documentation; TAS features (only features that will be used); tool upgrades (test with representative sample tests first). On waits: hard-coded waits are a root cause of many defects; dynamic polling with a timeout is better; subscribing to SUT events is better still, also with a timeout.

*Worked example.* Audit of a deployed suite: 600 UI tests, 3 hours serial, 14% flaky.
- Finding 1: 410 tests call sleep(5) before a status check: replace with polling with a timeout, or an event subscription; expected saving 410 x 5 s = 34 minutes.
- Finding 2: 150 tests log in through the UI as a precondition (4 s each): use a web service call; saving 150 x 4 s = 10 minutes.
- Finding 3: the suite runs serially: split into 4 parallel environments, 3 hours becomes about 45 minutes plus the savings.
- Finding 4: the TAF core library will be upgraded: run a pilot of 20 representative tests and an impact analysis first.

*Try it.* Audit: 300 tests, duplicated login steps in 8 files, locators hard-coded in 120 scripts, recovery after a failure is a manual restart.
- Recommendation so far: move the duplicated login steps into one library function.
- Finish: recommend for the locators and for the recovery, and give one expected benefit with a number.

*Now alone.* Audit: a nightly suite of 450 tests takes 6 hours, 60 tests use fixed 10-second waits, setup of the data takes 20 seconds per test through the UI, no documentation of the TAA exists, and the vendor announces a major tool upgrade. Give five recommendations, each with the finding, the action and a benefit with numbers.

### TAE-8.1.3 Restructure the automated testware to align with SUT updates (K3) {#TAE-8.1.3}
Syllabus objective [KB#1730].

Even a trivial SUT change can hurt reliability. Change incrementally with a minimum-viable-product mindset, measure with a limited run, and finish with a full regression run. Consolidate functions that act on the same control type, refactor the TAA properly (no bolt-ons), keep naming conventions, and decide which scripts to revise, split or eliminate.

*Worked example.* The SUT replaces its drop-down for country with a search box. 45 scripts use the old drop-down function.
- Step 1: change one library function `selectCountry` to the new control; run the 3 scripts of one feature (limited run): pass.
- Step 2: extend to the other 42 scripts through the same function, no per-script edits; run the 45 scripts (full regression of that area): 44 pass, 1 fails.
- Step 3: that 1 script depended on the old list order: revise it. Consolidate two overlapping functions `chooseCountry` and `selectCountry` into one; keep the naming convention.
- Result: 1 library edit and 1 script edit instead of 45 script edits.

*Try it.* The login screen adds a mandatory second factor. 60 scripts log in with `loginAs(user)`; 5 scripts test the login screen itself.
- Step 1 so far: change `loginAs` in the business logic layer, and run 3 scripts.
- Finish: say what you do with the 5 login-screen scripts, the full run, and how many edits you expect.

*Now alone.* A redesign renames all button identifiers, moves the checkout to a single page, and removes the "save for later" feature. 120 scripts exist; 30 use "save for later". Describe the incremental restructuring plan (limited run, library changes, scripts to revise, split or eliminate, final run).

### TAE-8.1.4 Summarize opportunities for use of test automation tools (K2) {#TAE-8.1.4}
Syllabus objective [KB#1731].

Automation tools help beyond test execution: environment setup and control (create users through web services, clean up), data aging (keep date fields current), and screenshot and video generation for release documentation.

## 5. How it is done in practice — step by step
A procedure for bringing test automation to one product, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one product through the same nine steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Analyse the SUT | the SUT, its manual tests, the testers and the test data situation | a one-page requirements list: activities and levels to automate, emulation, data, roles and skills, expected lifetime | every requirement has an owner, and the parts that cannot be reached are named |
| 2. Estimate the break-even | the manual cost per cycle, the cost to automate, the expected maintenance per cycle | the number of cycles after which automation pays back, as a range | the objective of the automation is written next to the number |
| 3. Evaluate tools | the requirements list | a comparison table, a weighted score and a stakeholder demonstration | the proposal and the findings are accepted or rejected in writing |
| 4. Design the architecture | the requirements and the chosen tool | the TAA: three layers, adaptors, patterns (page object, flow model), connectivity | a test script calls only the business logic layer |
| 5. Run a pilot with CI | a pilot scope and success criteria | a pilot report with results, risks (firewall, resources, updates) and a decision | the decision to scale up, adjust or stop is recorded by the test engineers and the test manager |
| 6. Verify the TAS | the pilot suite and the environment | repeatable runs, a static analysis result, connectivity and setup checks | no non-deterministic test remains in the active suite and no secret is in the code |
| 7. Place the tests in pipelines | the suites with their duration | stages, triggers and gates per suite | each suite has a stage, a trigger and a yes-or-no gate decision |
| 8. Report | the TAS and SUT logs | a progress report with a TAS failure status and a dashboard per audience | each stakeholder gets a view, and TAS failures are not counted as product defects |
| 9. Improve | histograms, an audit of the deployed TAS, SUT updates | ranked recommendations and incremental restructuring of the testware | the next review has a date and each recommendation has a measurable target |

Tools that fit (examples, not syllabus requirements): Selenium or Playwright for UI, an HTTP client library for API tests, pytest or JUnit as the harness, a CI service, an Allure-style report, a contract-testing tool.

## 6. Illustrative case study
*Illustrative scenario, not a real company.*

**Context.** A logistics company has a web portal and an order API. Its manual testers run the regression cases every release, and a past attempt used capture/playback and was abandoned after a redesign broke most of the recorded scripts.

**Problem.** Slow releases, a flaky UI suite nobody trusts, and no agreement on what "good automation" means.

*Worked example.* The product run through the nine steps of section 5 (all data is illustrative):
- 0. Starting point: 8 manual testers run 300 regression cases per release, about 6 working days; the abandoned recording lost 80% of its scripts to one redesign.
- 1. Analyse: the API covers 70% of the business rules and is stable; the UI changes often; the payment gateway is out of reach in test environments and must be stubbed.
- 2. Break-even: a regression cycle costs 48 person-hours by hand; the API suite costs 200 hours to build and 4 hours per cycle to maintain, so 48n > 200 + 4n gives n > 4.5: from the 5th release on.
- 3. Tools: the weighted comparison puts an open-source code framework in the language of the SUT first (94 of 110, 85%); the demo to stakeholders is accepted.
- 4. Architecture: three layers with page objects and a flow model; data-driven API tests; the adaptation layer is replaceable.
- 5. Pilot: 30 cases over 4 weeks with CI from week 1; risks logged: a firewall opening for the build agent, memory use of parallel browsers; decision: scale up.
- 6. Verify: a repeatability check of 10 runs removes 9 racy tests; static analysis finds 2 plaintext passwords in scripts.
- 7. Pipelines: API and component tests as build gates (12 minutes per build); the UI regression nightly; contract tests between the portal and the pricing service.
- 8. Report: a dashboard with a TAS failure status, so infrastructure problems stop being counted as product bugs.
- 9. Improve: hard-coded waits replaced by polling with timeouts; outcome: regression time fell from 6 days to 1.5 days, the flaky share from 18% to 3%, and a later UI redesign needed edits in 4 page-object files instead of 240 scripts.

**Lesson.** The earlier failure was not "automation does not work" but an architecture that put locators in every script. Layering plus a pilot turned maintenance from a per-test cost into a per-page cost.

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Automating through the UI only | The UI is what testers see | Use the pyramid: component and API first, a few UI journeys | The suite takes hours and breaks on every redesign |
| Locators repeated in every script | It is fast to copy-paste | Page objects, one place per page | A UI change breaks dozens of scripts |
| Hard-coded waits | "It works with a fixed pause" | Poll with a timeout, or subscribe to events | Random failures that pass on a rerun |
| Counting infrastructure failures as product bugs | There is no TAS failure status | Report passed, failed and TAS failure; check the SUT logs for outages | Many failures at one time stamp |
| Skipping the pilot | Pressure to scale | A short pilot with CI integration and a risk review | Scale-up discovers firewall and resource issues late |
| Plaintext secrets in scripts | Convenience | Static analysis on the automation code; secrets from a vault | Passwords in version control |
| Using BDD only as a writing style | The tools make it look easy | Involve the business and developers; keep steps simple | The business never reads the feature files |
| Never refactoring | There is always another feature to cover | A regular health review with a histogram; budget for maintenance | Maintenance hours exceed authoring hours |

## 8. Mentor notes for a fresh QA engineer
**Learn first:** one programming language well enough to read and write classes, then the architecture chapter of this syllabus. Everything else hangs from the three layers and the patterns.

**Practise this week:** take the login page of any app you test. Write one test in a plain script. Then refactor it: locators into a page class, data into a table, the wait into a polling helper. Compare the two versions after you change one locator.

**A mistake juniors make:** starting with a tool tutorial and ending with two hundred recorded scripts. Start with the question "what is worth automating, and how long will it live?"

**How to show this at work:** present the break-even estimate and the comparison table before you write code. Managers fund numbers, and they trust an engineer who can say "this pays back after a known number of runs, and this other test never will".

## 9. Exam preparation
Format: 40 questions, 66 points, pass mark 43 points, 90 minutes [KB#31] [KB#33] [KB#32] [KB#34]. That is a little over 2 minutes a question [calc]. Because 66 points are spread over 40 questions, some questions are worth more than one point; the way points follow the K-level on this exam is not confirmed. Whether extra time applies to this exam is not confirmed on its page.

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are proportional to the training minutes: hours = 40 x chapter minutes / 1170, rounded to the nearest hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Introduction | 2 [calc] | advantages and disadvantages lists, lifecycle models |
| 2 Preparing | 6 [calc] | observability and controllability, environments table, comparison table |
| 3 Architecture | 7 [calc] | gTAA interfaces and capabilities, three layers, the approaches table, patterns |
| 4 Implementing | 5 [calc] | pilot checklist, deployment risks, log levels |
| 5 Pipelines | 3 [calc] | test-to-pipeline mapping, two deployment approaches, contract testing |
| 6 Reporting | 5 [calc] | log content, the five-step failure analysis, report audiences |
| 7 Verifying | 5 [calc] | the verification list, repeatability, intrusiveness |
| 8 Improvement | 7 [calc] | waits, schema validation, restructuring steps |

**Spaced calendar, eight weeks** (our suggestion). New material follows the table above, so the study hours add up to 40 [calc]. The recall cells (15 minutes) are taken from the week's hours: redo the closed-book Recall prompts of a chapter from a week before and from three weeks before.

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 8 [calc] | chapters 1 and 2 | none yet | the TAE-2.2.1 and TAE-2.2.2 blocks |
| 2 | 7 [calc] | chapter 3 | chapters 1 and 2 prompts | the TAE-3.1.3 to TAE-3.1.5 blocks |
| 3 | 8 [calc] | chapters 4 and 5 | chapter 1 (three weeks later), chapter 3 | the TAE-4.1.1, TAE-4.2.1 and TAE-5.1.1 blocks |
| 4 | 5 [calc] | chapter 6 | chapters 2 and 3, mixed | the TAE-6.1.1 and TAE-6.1.2 blocks |
| 5 | 5 [calc] | chapter 7 | chapters 3, 4 and 5, mixed | the TAE-7.1.1 blocks |
| 6 | 7 [calc] | chapter 8 | chapters 4 to 6, mixed | the TAE-8.1.1 to TAE-8.1.3 blocks |
| 7 | 4 [calc] | none | the prompts of your weakest three chapters | the practice bank, one full sitting |
| 8 | 3 [calc] | none | the objectives in your error log | the official sample exam, then review every error |

**Error log** (copy it, one row per wrong answer on the bank or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ctal-tae-__ | TAE-_.___ | | |

**Ready when:** a fresh sitting of the practice bank scores at least 32 of 40 [calc] (80%, higher than the pass rule because the bank is easier than the real exam), twice, a week apart, and no objective has two open rows in the error log.

**Traps in the wording.** Layer items: scripts call the business logic layer, never the core libraries. "Select" and "analyse" items at K4 want a justification from context. Tell apart TAA, TAF, TAS and gTAA. Remember the three wait mechanisms in order of reliability: hard-coded, polling with a timeout, event subscription.

Practice: the original practice bank has 40 items [KB#31] with the same chapter counts as the exam table [KB#1870] [KB#1871] [KB#1903] [KB#1873] [KB#1904] [KB#1875] [KB#1876] [KB#1877], in practice/ctal-tae.md; the key and the reasons are in practice/ctal-tae.key.md. The official sample exam, 'ISTQB CTAL-TAE Sample Exam Questions v2.4', is listed on the certification page [KB#54]; get it from the link in the Sources section (we do not reproduce it).

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. In a three-layer TAF a test script calls a core-library function directly. What is wrong? a) Nothing, core libraries are public   b) Test scripts must call the business logic layer, not the core libraries   c) Core libraries must call the test scripts   d) The business logic layer should not exist

*Try it.* Taster 2. A suite fails at random; the failing tests contain a three-second fixed pause before reading a status field. Which improvement fits the syllabus best? a) Increase the pause to ten seconds   b) Poll for the expected state with a timeout, or subscribe to an event if the SUT offers one   c) Remove the assertion   d) Run the suite twice

*Try it.* Taster 3. A test failed, but the logged actual result equals the expected result. What is the most likely cause? a) A defect in the SUT   b) A defect in the TAS or an invisible mismatch   c) A network outage that affects all tests   d) A missing requirement

*Try it.* Taster 4. Where do component tests normally run in a CI/CD pipeline? a) After production deployment   b) In the build step, as quality gates   c) Only nightly   d) Only in pre-production

*Try it.* Taster 5. Tool X scores 4, 3 and 5 on three requirements with weights 5, 3 and 2. What are its weighted score and its percentage of the maximum? a) 12; 80%   b) 39; 78%   c) 36; 72%   d) 39; 65%

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. Scripts call the business logic layer; the core libraries are reached through it.
- 2: b. Hard-coded waits are a cause of many defects; polling is more flexible, and event subscription is more reliable still; both need a timeout.
- 3: b. When actual and expected match yet the test failed, suspect a defect in the TAS or an invisible mismatch.
- 4: b. Component tests are a build-step quality gate, central to CI.
- 5: b. 4 x 5 + 3 x 3 + 5 x 2 = 20 + 9 + 10 = 39; the maximum is (5 + 3 + 2) x 5 = 50; 39 / 50 = 78%.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- TAE-2.2.1: Try it: automate API execution first at the component-integration and system levels; emulate the third-party push-notification service with a stub; the team needs someone who can write API tests in code; keep GUI journeys few because the GUI is redesigned every quarter. Now alone: activities: execution first, with data selection per test; levels: system level for the SOAP interface and the batch job, acceptance for the UI; emulate the external systems behind the SOAP interface; data: anonymised copies refreshed monthly, so tests must find or create their own data; skills: none of the 6 can code, so train, pair with a developer or pick a low-code tool; main risk of the analysis: choosing a tool the team cannot maintain.
- TAE-2.2.2: Try it: X = 16 + 25 + 6 = 47, which is 78.3% of 60; Y = 20 + 15 + 15 = 50, which is 83.3%; propose Y, and check its weaker CI/CD integration (score 3 on weight 5) in a pilot. Now alone: weights sum to 20, maximum 100; tool 1 = 20 + 25 + 12 + 6 + 8 + 5 = 76; tool 2 = 25 + 15 + 16 + 12 + 6 + 3 = 77; tool 3 = 15 + 20 + 20 + 15 + 10 + 3 = 83; ranking: tool 3 (83%), tool 2 (77%), tool 1 (76%); a finding that changes the recommendation: tool 3 failing the CI/CD integration in a demonstration, or a licence cost cap that excludes it.
- TAE-3.1.3: Try it: OrderApi.py is business logic (endpoint paths of the SUT); json_utils.py and retry.py are core libraries; if InvoiceTests.py calls retry.py directly, a script calls a core library, which the layering forbids; route it through the business logic layer. Now alone: SmokeSuite.py is the script layer; LoginSteps.py, PaymentSteps.py and Locators.py are business logic; logging_setup.py and date_utils.py are core libraries; `import date_utils` in SmokeSuite.py breaks the rule that scripts must not call core libraries directly; up to three TAFs (one per SUT) can share the core libraries.
- TAE-3.1.4: Try it: S2 is TDD; the con accepted in S1: it needs programming and a large initial investment. Now alone: (a) data-driven: cheap to add rules, but needs test data management; (b) capture/playback or low-code: quick start, but hard to maintain and tied to the SUT version; (c) BDD: a shared language the business can read, but negative and edge cases still need adding; (d) structured scripting with data-driven input: easy to maintain and scale, but needs programming and an investment.
- TAE-3.1.5: Try it: the flow model (a facade over page objects) gives `checkout_with(items)`; the locator needs 4 edits before the page object and 1 after. Now alone: a singleton for the one driver session; the single responsibility principle is violated by a class that both clicks buttons and writes the report; a flow model or facade for `buy_item("book")`.
- TAE-4.1.1: Try it: add a CI step that runs the 20 cases from week 1; checkpoints weekly (3 in total); judge team knowledge or licensing; the test engineers and the test manager decide. Now alone: scope 25 stable cases on the 5 real devices, 2 prototype tools; evaluate language, tool, test levels, test selection; CI/CD with the device farm from week 1; weekly checkpoints (5); non-technical: team skills and device-farm licence; success: 22 of 25 cases stable over 10 runs on all 5 devices; decision by the engineers and the manager.
- TAE-4.2.1: Try it: the manually rebuilt database is a test structuring risk (automate the rebuild in a fixture); the order-dependent tests that change shared data are also test structuring (make tests atomic, each creating its own data). Now alone: network reliability of the lab (infrastructure; monitor it and keep spare capacity); automatic OS updates on the agents (updating; pin versions and schedule updates after a smoke run); logging only "FAILED" (logging; Debug for failing tests, Error and Fatal for gates); test code not versioned with the SUT (packaging; tag the testware per SUT release).
- TAE-5.1.1: Try it: the 30 contract tests belong in the build or CI stage as a gate; the 8 end-to-end journeys run in a separate pipeline triggered by deployment and are not a gate; the first verdict comes after 2 + 4 = 6 minutes. Now alone: 1200 unit tests (5 minutes) in the build as a gate; 150 component-integration tests (10 minutes) in CI as a gate; 20 system integration checks against the partner sandbox (15 minutes) in the continuous delivery pipeline as the gate between components; the 300 UI tests (60 minutes) in a separate pipeline after deployment and nightly; the performance test (45 minutes) nightly or periodic; first verdict after 5 + 10 = 15 minutes.
- TAE-6.1.1: Try it: add the web server log (request status and time) and the database log (timeouts), tied together by the time stamp and a correlation ID. Now alone: collect the test log, the application log, the database log, the pipeline log and the production monitoring around 03:02; the TAS log of a failed test holds the test case with start and end time, the status, step details with timing, screenshots and stack traces; a trace ID follows one request across systems.
- TAE-6.1.2: Try it: many unrelated features failing together with "connection refused" in a 15-minute window suggests the environment was down; check the SUT and infrastructure logs for an outage, and log one environment incident, not 40 defects. Now alone: step 1 check for a known TAS defect; steps 2 and 3 identify the test and the failing step (the compare step); a failure with equal actual and expected points to a defect in the TAS or an invisible mismatch (a type, whitespace or format difference); TAS data is primary, so trust the TAS log first.
- TAE-7.1.1: Try it: run the environment setup and teardown script twice and expect a clean state each time; connectivity from the agent to the test environment and to the log share; write permission on the log location; a soak run of the TAF to detect memory growth. Now alone: tool setup (automated install on the CI server and the farm client, version string identical); environment setup and teardown (devices reset to a known state, apps installed and removed); connectivity and permissions (CI to farm, farm to each of the 5 devices, SUT URLs, log upload); TAF component tests (library tests, plus a parallel run on 5 devices for resource use).
- TAE-8.1.1: Try it: B is fragile (3 failures of 8 at different steps): refactor it and look for waits or shared data; C fails every run at the same step since a UI release: not flaky, the test needs updating (or it found a defect). Now alone: P is stable; Q fails on the same assertion on 6 consecutive nights, so a SUT change or a real defect, investigate; R fails only on Mondays, so a time or data dependency (data aging); schema validation replaces 9 assertions by 1.
- TAE-8.1.2: Try it: put the 120 hard-coded locators into page objects (one edit instead of up to 120) and add automatic recovery (restart to a clean state) instead of the manual restart. Now alone: replace 60 fixed 10-second waits by polling (saves up to 600 seconds = 10 minutes); set up data through a web service instead of the UI (saves up to 450 x 20 s = 150 minutes); run in 4 parallel environments (6 hours become about 1.5 hours); document the TAA; pilot the tool upgrade with representative sample tests and an impact analysis first.
- TAE-8.1.3: Try it: revise the 5 login-screen scripts for the new second factor; run the full regression of 65 scripts at the end; expect 1 library edit and 5 script edits. Now alone: change the identifiers in one place (the locator layer), run one feature as a limited run; revise the checkout flow function and the scripts that walk the old multi-page flow; eliminate the 30 "save for later" scripts after confirming the feature is gone; split scripts that mix it with other checks; finish with a full run of the remaining 90 scripts.

## 10. Sources
1. ISTQB, Certified Tester Advanced Level Test Automation Engineering (CTAL-TAE) v2.0 page — https://istqb.org/certifications/certified-tester-advanced-level-test-automation-engineering-ctal-tae-v2-0/ — retrieved 2026-10-15 — supports [KB#27] [KB#30] [KB#31] [KB#32] [KB#33] [KB#34] [KB#54].
2. ISTQB, CTAL-TAE v2.0 Syllabus (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3435 — retrieved 2026-10-15 — supports [KB#28] [KB#29] [KB#36] to [KB#51] [KB#52] [KB#56] [KB#58] [KB#60] and the 29 objective entries of section 3; also the source of the teaching content in section 4.
3. ISTQB, Exam Structures and Rules v1.2 (PDF), section 5.3.1 — https://istqb.org/?sdm_process_download=1&download_id=3829 — retrieved 2026-10-15 — supports [KB#35].
4. ISTQB, Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1870] [KB#1871] [KB#1903] [KB#1873] [KB#1904] [KB#1875] [KB#1876] [KB#1877].
5. ISTQB, CTAL-TAE Sample Exam Questions v2.4 (PDF, link only) — https://istqb.org/?sdm_process_download=1&download_id=3437 — retrieved 2026-10-16 — listed on the certification page [KB#54].

## Recall sheet
Closed-book prompts, ten per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Introduction and Objectives for Test Automation** [KB#37]

- a) Name three advantages of test automation.
- b) Name three disadvantages or costs of test automation.
- c) Name two limits of what automation can check.
- d) Why does the break-even depend on maintenance effort per cycle?
- e) How does automation fit a waterfall model?
- f) How does it fit the V-model?
- g) What is in-sprint automation?
- h) What do you analyse first when you select a tool for a SUT?
- i) When does a low-code or no-code tool fit?
- j) Why choose a tool whose language matches the SUT?

**Chapter 2: Preparing for Test Automation** [KB#38]

- a) Name the three aspects of testability.
- b) Give two practical enablers of testability.
- c) What runs in the build environment?
- d) What runs in the integration environment?
- e) What runs in pre-production?
- f) What runs in production, and which release techniques make it safe?
- g) Name four things a SUT analysis decides.
- h) Why emulate third-party systems?
- i) What does a tool comparison table hold in its columns and rows?
- j) Does the syllabus prescribe a scoring formula for the table?

**Chapter 3: Test Automation Architecture** [KB#39]

- a) Name the four interfaces of the gTAA.
- b) Name its four core capabilities.
- c) What is the difference between the gTAA and the TAA?
- d) What is the difference between the TAF and the TAS?
- e) Name the three layers and what each holds.
- f) Which layer may a test script not call directly?
- g) Name the seven approaches for automating test cases.
- h) What does data-driven testing add to a script?
- i) Name the four patterns of the syllabus.
- j) Which SOLID letter does the syllabus text word differently?

**Chapter 4: Implementing Test Automation** [KB#40]

- a) What does a pilot define and evaluate?
- b) Why integrate with CI/CD during the pilot?
- c) Who decides whether the pilot succeeded?
- d) Name two infrastructure risks seen in a pilot.
- e) Name the four technical risks of deployment.
- f) What do a harness and fixtures give?
- g) Name the log levels from most to least severe.
- h) Name three clean-code ideas that support maintainability.
- i) What do static analysers and formatters add?
- j) Why agree a branching strategy?

**Chapter 5: Implementation and Deployment Strategies for Test Automation** [KB#41]

- a) Where do component tests run in a pipeline?
- b) Where do system tests run?
- c) Where do system integration tests run?
- d) What are configuration tests for the TAF?
- e) Name the two ways to run system, integration and acceptance tests in a deployment.
- f) What is the downside of running them in a separate pipeline?
- g) Name the three things configured in testware configuration management.
- h) Name the two ways to match testware to a SUT release.
- i) What does contract testing verify beyond schema validation?
- j) Which side states the expectations in consumer-driven contracts?

**Chapter 6: Test Automation Reporting and Metrics** [KB#42]

- a) Name five data sources for analysis.
- b) What do assertions do?
- c) What is a TAS failure?
- d) Name six things a TAS log should contain.
- e) What does a correlation or trace ID do?
- f) State the five steps of failure analysis.
- g) What do you suspect if actual and expected match but the test failed?
- h) What does a mass failure at one time stamp suggest?
- i) Which data is primary, TAS or SUT?
- j) What do management and technical stakeholders each want in a report?

**Chapter 7: Verifying the Test Automation Solution** [KB#43]

- a) Why does the automation itself need verification?
- b) Why install the TAS automatically from a repository?
- c) Name four areas of a verification plan.
- d) Name two non-functional checks of the TAF.
- e) What do you do with a non-deterministic test?
- f) What is intrusiveness?
- g) Name five places a defect may sit when a test fails unexpectedly.
- h) Why do missing assertions matter?
- i) What does static analysis of the automation code catch?
- j) How does static analysis relate to DevSecOps?

**Chapter 8: Continuous Improvement** [KB#44]

- a) What does a test histogram show?
- b) What does a self-healing algorithm do?
- c) How does schema validation shorten a test?
- d) Name the three wait mechanisms from worst to best.
- e) Name three ways to improve test execution time.
- f) Why add testability early?
- g) What do you do before a core-library upgrade?
- h) How do you restructure testware after a SUT update?
- i) What should you not do with the TAA when restructuring?
- j) Name two uses of automation tools beyond execution.

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#37]

a) more tests per build; tests impossible by hand; faster and more consistent; less human error; quicker feedback; b) extra cost of an engineer, hardware and training; up-front investment; development and maintenance time; need for clear objectives; rigid tests that adapt poorly to SUT change; defects in the automation itself; c) not every manual test can be automated; only what was programmed is checked; only machine-interpretable results can be verified; d) maintenance eats the saving each cycle, so a high maintenance cost delays or removes the payback; e) in parallel with or after implementation, runs in the verification phase; f) a TAF per test level is possible and recommended; g) automation inside the sprint, covering all test levels with suitable depth; h) the SUT, with the project requirements as the baseline; i) for testers with little programming; j) developers can help to debug and people can cross-train.

**Chapter 2** [KB#38]

a) observability, controllability, architecture transparency; b) accessibility identifiers on UI elements; variables that switch behaviour for testing; c) component and component-integration tests, static analysis, no deployment; d) the full automated UI or API suite, black-box only; e) non-functional tests such as performance, and acceptance; f) functional and non-functional checks while users interact; canary release, blue/green deployment, A/B testing; g) which activities, which levels and types, which roles and skills, which products and lifetime, which kinds of SUT, test data quality, emulation of unreachable parts; h) they cannot be reached or are not controllable in test environments; i) tools in the columns, requirements in the rows, with properties and priorities in the cells; j) no.

**Chapter 3** [KB#39]

a) SUT interface, project management interface, test management interface, configuration management interface; b) test generation, test definition, test execution, test adaptation; c) the gTAA is the generic design concept, the TAA is the technical design of one TAS; d) the TAF is the foundation, the TAS is the whole solution with the tools and adaptors; e) test scripts (test cases and suites), business logic (SUT-dependent libraries), core libraries (independent of any SUT); f) the core libraries; g) capture/playback, linear scripting, structured scripting, TDD, data-driven, keyword-driven, BDD; h) many data rows run through the same script; i) facade, singleton, page object model, flow model; j) the fourth letter, written "interface substitution" in the syllabus text.

**Chapter 4** [KB#40]

a) the validation scope, the languages, tools, test levels, test case selection and development approach; b) to expose problems early; c) the test engineers and the test managers; d) firewall openings and resource use (CPU, RAM); network reliability or device power; e) packaging, logging, test structuring, updating; f) repeatable, atomic tests; g) Fatal, Error, Warn, Info, Debug, Trace; h) meaningful names; no hardcoding; short methods; i) automatic checking and uniform style; j) so that changes to the testware are controlled.

**Chapter 5** [KB#41]

a) in the build step, as a quality gate; b) in the continuous deployment pipeline, as the last gate of the delivered SUT; c) in the continuous delivery pipeline, as a gate between separately developed components; d) a kind of component test that checks, for example, that file paths exist; e) as part of the deployment phase, or as a separate pipeline triggered by a successful deployment; f) it is not a gate, so a rollback needs a manual step; g) environment configuration, test data, suites and cases; h) feature-toggle configurations per release or environment; releasing testware with the SUT version by tags or branches; i) it verifies that services can communicate and that shared data matches agreed rules, and records interactions in a contract; j) the consumer.

**Chapter 6** [KB#42]

a) SUT logs, TAF logs, build and deployment logs, production monitoring, performance test logs, screenshots and recordings; b) compare actual with expected and make pass/fail reliable; c) a failure whose defect is in the automation or its environment, not in the SUT; d) the current test case with start and end time; the status; step details with timing; the random values used; screenshots; crash dumps and stack traces; e) it follows one request across systems; f) known failure? identify the test; find the step; compare the SUT state with the expectation; log a defect with evidence if the SUT is wrong; g) a defect in the TAS or an invisible mismatch; h) an environment outage; i) TAS data is primary, SUT data secondary; j) management wants trends such as the pass-fail ratio and reliability, technical stakeholders want the detail.

**Chapter 7** [KB#43]

a) the automation is software and can contain defects; b) so that every run uses the same TAS version; c) tool installation and setup, environment setup and teardown, connectivity and permissions, TAF component tests; d) performance degradation, memory leaks, interoperability; e) move it out of the active suite and analyse it separately; f) a tightly coupled TAS can show failures that never occur in production; g) in the test, the SUT, the TAF, the hardware or the network; h) a test without assertions gives inconclusive results; i) for example a plaintext password in a script; j) it is proactive defect detection and part of DevSecOps.

**Chapter 8** [KB#44]

a) result trends, and which cases are fragile; b) it detects a changed locator, applies a fix and reports what changed; c) one schema check replaces many individual assertions; d) hard-coded wait, polling with a timeout, event subscription with a timeout; e) parallel environments, split suites, remove duplicates, schedule batch jobs; f) adding it late is expensive; g) a pilot with representative tests and an impact analysis; h) change incrementally, measure with a limited run, finish with a full regression run; i) bolt on new code beside the old structure; j) environment setup and control, data aging, screenshot and video generation for release documentation.
