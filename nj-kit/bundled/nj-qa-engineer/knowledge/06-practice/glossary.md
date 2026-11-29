# Glossary — the testing terms that matter most across the certifications

> **Status:** current — 112 terms. Terms with a `[KB#id]` are confirmed by a verified entry from an official syllabus or vendor document. Terms marked "glossary, not confirmed" are standard ISTQB vocabulary paraphrased by the author and not yet checked against the glossary text inside this knowledge base.
> **Level:** Practice (all levels)   ·   **Last checked:** 2026-10-15

## 1. How to use this glossary

The official reference for every testing term is the ISTQB glossary: https://glossary.istqb.org/ . This page is a study aid, not a replacement. Definitions below are paraphrased in plain words, not copied, and each one says where it matters (a certification or a tool page). When an exam question uses a word, the glossary definition is the one the exam means, so check the glossary for any term you are unsure about.

The last column tells you how far to trust the row.

- **`[KB#id]`**: the statement rests on a verified knowledge-base entry, read from an official syllabus or a vendor's own documentation on 2026-10-15.
- **glossary, not confirmed**: a standard term whose paraphrased meaning is not backed by a verified entry here. This build did not fetch the glossary pages, so the URL above is provided for you to look the term up. Where a related entry exists, it is cited as "see".

Terms are in alphabetical order. Abbreviations are listed under the abbreviation when that is how people say it (for example DDP).

## 2. The terms

| Term | Meaning in plain words | Where it matters | Backing |
|---|---|---|---|
| A/B testing | Comparing two variants of a system on the same inputs, using performance metrics and statistical tests to decide which is better | CT-AI | [KB#800] |
| Acceptance criteria | The conditions a user story must meet to be accepted by stakeholders; they are the basis of acceptance testing and are written as scenarios (Given/When/Then) or as rules | CTFL, CT-AcT, Agile work | [KB#998] |
| Acceptance testing | Testing to decide whether the system is acceptable to users, the customer or a regulator; CT-AcT covers user, contractual, regulatory, alpha and beta acceptance, not operational acceptance | CT-AcT | [KB#743] |
| ATDD (acceptance test-driven development) | A test-first approach: team members with different views write the acceptance tests before the story is built, and automated tests become executable requirements | CTFL, CTAL-AT | [KB#999] |
| API testing | Testing a service through its programming interface; it covers functional, reliability, performance and security testing and gives faster feedback than GUI testing | Postman, Playwright, CT-QDO | [KB#826] |
| Baseline (performance) | A set of metrics recorded earlier, used to compare current measurements and show improvement or confirm acceptance criteria | CT-PT, k6, JMeter | [KB#1050] |
| Black-box testing | Designing tests from the specification or behaviour without looking at the code | CTFL | glossary, not confirmed |
| Boundary value analysis (BVA) | Test design that picks values at the edges of ordered partitions; 2-value BVA uses each boundary and its closest neighbour, 3-value BVA uses both neighbours | CTFL | [KB#977] |
| Branch coverage | The share of decision outcomes exercised by tests; 100 percent branch coverage guarantees 100 percent statement coverage, but not the reverse | CTFL | [KB#980] |
| Business outcome | What a certified person should be able to do after the certification; each syllabus lists them, for example CTFL lists 14 | Every syllabus | [calc] count of the FL-BO list in [KB#24] |
| CALMS | Culture, automation, lean, measurement and sharing: a model of what DevOps involves | CT-QDO | [KB#821] |
| Canary release | Rolling a new version out to a small share of users first (for example 5 percent) so problems show before everyone is affected | CT-QDO, CT-AI | [KB#828] [KB#803] |
| Charter (test charter) | A short statement giving the mission of an exploratory session, with at least objectives and scope | CTAL-AT, CTFL | [KB#1034] |
| Checklist-based testing | Designing and running tests from a checklist built from experience, user needs or knowledge of how software fails | CTFL | [KB#983] |
| CI (continuous integration) | Merging code often into a shared branch where an automated build and tests run on every change | CT-QDO, GitHub Actions | glossary, not confirmed; see [KB#824] |
| Concept drift | A change in the relationship between input data and the correct output of an ML model; data drift is a change in the statistical properties of the input | CT-AI | [KB#799] |
| Confirmation testing | Re-running the failed test or the reproduction steps to check that the original defect is fixed | CTFL | [KB#990] |
| Confusion matrix | A table of true and false positives and negatives from which accuracy, precision, recall and F1-score are calculated | CT-AI | [KB#794] |
| Continuous delivery | Keeping software always in a deployable state, with a person deciding whether to deploy | CT-QDO | |
| Continuous deployment | Automatically deploying every change that passed its automated tests to production, with no human step | CT-QDO | |
| Contract testing | Checking the agreement between an API provider and its consumers (structure, format, status codes) | CT-QDO, Postman | [KB#826] |
| Coverage | The extent to which a defined set of coverage items (partitions, boundaries, columns, transitions, statements, branches) has been exercised by tests | CTFL | [KB#976] |
| DDP (defect detection percentage) | A test effectiveness metric: the share of all known defects that testing found; CTAL-TM names it and leaves detail to the Expert syllabus | CTAL-TM, CTEL | name and role as a metric: [KB#1020]; the definition is glossary, not confirmed |
| Decision table testing | Test design from a table of condition combinations and actions; coverage items are the columns holding feasible combinations | CTFL | [KB#978] |
| Defect (bug, fault) | An imperfection in a work product that means it does not meet its requirements | Everything | glossary, not confirmed |
| Defect density | The number of defects relative to the size of the work product; a typical exit-criterion measure | CTFL, CTAL-TM | listed as an exit-criterion measure: [KB#985]; the definition is glossary, not confirmed |
| Defect report | The record of a defect: identifier, title, date, author, test object and environment, context, reproduction steps, expected and actual results, severity, priority, status, references | CTFL | [KB#994] |
| Definition of Done (DoD) | In Agile, the team's objective measures for a releasable item; the exit criteria | CTFL, CTAL-AT | [KB#986] |
| Definition of Ready (DoR) | In Agile, the entry criteria for a user story to start development or testing | CTFL, CTAL-AT | [KB#986] |
| DORA metrics | Four delivery measures: change lead time and deployment frequency (throughput), change fail percentage and time to restore (stability) | CT-QDO, CT-ATLaS | [KB#820] [KB#866] |
| Dynamic testing | Testing that executes the test object, as opposed to static testing | CTFL | glossary, not confirmed |
| Entry criteria | The preconditions for starting a test activity (for example a stable build and a ready environment) | CTFL, CTAL-TM | [KB#984] |
| Equivalence partitioning (EP) | Splitting data into valid and invalid partitions expected to be processed alike, so one test per partition is enough; coverage counts invalid partitions too | CTFL | [KB#976] |
| Error (mistake) | A human action that produces an incorrect result; it can introduce a defect | CTFL | glossary, not confirmed |
| Error guessing | Anticipating errors, defects and failures from knowledge of past failures, developer error patterns and similar applications | CTFL | [KB#982] |
| Exit criteria | What must be achieved before a test activity is declared complete: coverage measures, unresolved defects, defect density, failed tests, planned tests executed | CTFL | [KB#984] [KB#985] |
| Exploratory testing | Designing, running and evaluating tests at the same time while learning about the test object; session-based form uses a time-boxed session with a charter and a debrief | CTFL, CTAL-AT | [KB#981] |
| F1-score | The harmonic mean of precision and recall | CT-AI | [KB#794] |
| Failure | An event in which a component or system does not perform a required function within specified limits | Everything | glossary, not confirmed |
| Feature toggle | A switch that turns a feature on or off without redeploying; types are release, operational, experiment and permission, and both states must be tested | CT-QDO | [KB#828] |
| Fixture (Playwright) | A reusable setup object made with `test.extend()` and handed to tests | Playwright | [KB#133] |
| Flaky test (unreliable test) | A test that gives different results on repeated runs without a change to the product; move it out of the active suite and find the root cause | CTAL-TAE, Playwright | [KB#1040] |
| gTAA (generic test automation architecture) | The high-level design concept for an automation solution, with layers for generation, definition, execution and adaptation | CTAL-TAE | [KB#56] [KB#1031] |
| Hallucination | Model output that appears factually wrong or irrelevant to the task; verify generated tests against the test basis | CT-GenAI | [KB#715] |
| Hold-out test set | The dataset used, apart from the training and validation datasets, to test an ML model | CT-AI | [KB#1486] |
| IDEAL | The improvement model: Initiating, Diagnosing, Establishing, Acting and Learning | CTAL-TM, CTEL-ITP | [KB#77] [KB#1026] |
| Independence of testing | How separate the testers are from the developers; independent testers find different failures but may be isolated and seen as a bottleneck | CTFL | [KB#1000] [KB#1001] |
| Infrastructure as code (IaC) | Describing environments as code; the CT-QDO syllabus asks you to summarize its concepts | CT-QDO | [KB#1669] |
| JQL (Jira Query Language) | The query language of Jira Cloud; for example `type = Bug` finds bugs, and saved searches are called filters | Jira | [KB#694] [KB#442] |
| K-level | The cognitive level of a learning objective: K1 remember, K2 understand, K3 apply (K4 analyse in higher syllabi) | Every syllabus | [KB#1862] [KB#223] |
| Learning objective | A statement of what you must be able to do after studying; each carries a K-level; CTFL v4.0.1 has 64 | Every syllabus | [calc] count of the FL-x.y.z entries |
| Load profile | The workload for a performance test, built from operational profiles: virtual users performing defined activities over a period | CT-PT, JMeter, k6 | [KB#1048] |
| LLM (large language model) | A model of the kind CT-GenAI teaches as foundation, instruction-tuned or reasoning LLMs | CT-GenAI | [KB#1533] [KB#1534] |
| Locator | The way a test finds an element on a page; in Playwright prefer role, then text, label, placeholder and test id | Playwright, Selenium | [KB#124] |
| Metamorphic testing | Deriving follow-up tests from a passed source test through a metamorphic relation; helps when the expected output is hard to state | CT-AI | [KB#798] |
| Model-based testing (MBT) | A test approach that uses models of the system, its usage or the tests to generate test cases | CT-MBT | [KB#362] |
| Non-functional testing | Testing quality characteristics such as performance, security, usability and accessibility | CTFL | glossary, not confirmed |
| Operational profile | A description of how users really use the system, used to build realistic load | CT-PT | [KB#1048] |
| Page object model | A pattern that keeps a page's locators and actions in one class so a UI change is fixed in one place | Selenium, Playwright | [KB#1035] [KB#408] |
| Percentile | The value below which a stated share of measurements fall, for example the 90th percentile of response time; reported instead of or beside the average | CT-PT, k6 | [KB#1049] |
| Pilot project | A scoped trial of an approach or tool before wider rollout, judged afterwards | CTAL-TAE, CTAL-TM | [KB#1027] [KB#1022] |
| Planning Poker / Wideband Delphi | Group estimation methods in which experts estimate independently, discuss differences and re-estimate | CTFL | [KB#987] |
| Postman CLI | The command-line runner for Postman collections, preferred over the unmaintained Newman | Postman | [KB#145] [KB#143] |
| Precision | Of everything the model flagged, the share that was right: TP / (TP + FP) | CT-AI | [KB#794] |
| Priority (to fix) | The order in which a defect should be fixed; recorded separately from severity | CTFL | [KB#995] |
| Product risk | A risk to the quality of the product, for example wrong calculations or missing functions | CTFL, CTAL-TM | [KB#992] |
| Project risk | A risk to managing and controlling the project: schedule, budget, scope | CTFL, CTAL-TM | [KB#992] |
| Prompt chaining / few-shot prompting | Splitting a task into linked prompts with checks; giving the model a few worked examples (zero-shot has none, one-shot one) | CT-GenAI | [KB#713] |
| Pseudo-oracle | An independent implementation used to compare outputs in back-to-back testing; it must not share components with the system under test | CT-AI | [KB#800] |
| Quality assurance / quality control | Quality assurance is process-oriented prevention; quality control is product-oriented detection, including testing | CTFL | glossary, not confirmed |
| RAG (retrieval-augmented generation) | Giving an LLM relevant chunks of documents, found by semantic search over embeddings, to ground its answers | CT-GenAI, CT-AI | [KB#718] |
| Recall | Of everything that really was positive, the share the model found: TP / (TP + FN) | CT-AI | [KB#794] |
| Red teaming | A systematic, often black-box attack that probes an AI system for harmful behaviour, most effective before deployment | CT-AI | [KB#802] |
| Regression testing | Checking that a change caused no adverse effects in the same or other components | CTFL | [KB#990] |
| Residual risk | The risk that remains after testing and mitigation; reported as a risk metric [KB#993] | CTFL, CTAL-TM | glossary, not confirmed; see [KB#993] |
| Risk level | The combination of likelihood of occurrence and impact upon occurrence; the higher it is, the more treatment it needs | CTFL, CTAL-TM | [KB#991] [KB#1009] |
| Risk register | The list of identified risks with their levels and responses, adjusted as new risks appear | CTAL-TM | [KB#1007] |
| ROI (return on investment) of test automation | Savings divided by investment, in time units: manual run time against automated run time, number of tests and runs, set-up and maintenance effort | CT-TAS | [KB#539] |
| Severity | The degree of impact of a defect on stakeholders' interests or requirements | CTFL | [KB#995] |
| Shadow AI | Staff using unapproved AI tools; reduce it by offering approved tools and a roadmap | CT-GenAI | [KB#710] |
| Shift left | Testing and quality work earlier in the lifecycle, for example reviewing specifications and writing tests before code, while still testing later | CTFL, CTAL-AT | [KB#1003] [KB#1028] |
| SLA / SLO / SLI | A service level agreement is a binding commitment, an objective states the target the system must meet, and an indicator is the measured quantity | CT-QDO | [KB#822] |
| Smoke test | A small set of tests that shows whether a build is stable enough for further testing; in k6 a smoke test checks the script and minimal load | CT-QDO, k6 | glossary, not confirmed; see [KB#358] |
| State transition testing | Test design from states and transitions; coverage can be all states, valid transitions (0-switch) or all transitions | CTFL | [KB#979] |
| Statement coverage | The share of executable statements exercised by tests | CTFL | [KB#980] |
| Static testing | Evaluating work products such as requirements, designs and code without executing them, by reviews or tools; it finds some defects dynamic testing cannot | CTFL | [KB#1004] |
| Stress, soak, spike and breakpoint test | k6 load test types: stress goes beyond expected load, soak runs for a long time, spike adds a sudden burst, breakpoint raises load until capacity is found | k6, CT-PT | [KB#354] [KB#361] [KB#363] [KB#367] [KB#370] |
| TAF / TAS | The test automation framework is the foundation of the test automation solution, which is defined by the functional, non-functional and technical requirements of the system under test | CTAL-TAE | [KB#58] [KB#60] |
| Test analysis | The activity of working out what to test from the test basis, producing test conditions | CTFL | glossary, not confirmed; see [KB#974] |
| Test basis | The documents and knowledge from which test conditions and test cases are derived | CTFL | glossary, not confirmed |
| Test case | A set of preconditions, inputs, actions, expected results and postconditions developed for a test condition | CTFL | glossary, not confirmed |
| Test condition | A testable aspect of a component or system identified as a basis for testing | CTFL | glossary, not confirmed |
| Test data management | Designing, generating, validating, organising, anonymising and refreshing test data, with techniques such as synthetic data, subsetting and masking | CT-QDO | [KB#825] |
| Test environment | The hardware, software and set-up in which tests run | CTFL | glossary, not confirmed |
| Test harness | Drivers, stubs and tools that run a test object in isolation; part of a test automation framework | CTAL-TAE | glossary, not confirmed; see [KB#58] |
| Test level | A group of test activities managed together, such as component, integration, system and acceptance testing | CTFL | glossary, not confirmed |
| Test oracle | The source of expected results; when none is exact, techniques such as metamorphic testing help | CTFL, CT-AI | glossary, not confirmed; see [KB#798] |
| Test plan | The document describing scope, approach, resources and schedule of test activities; in Azure Test Plans a Test Plan groups suites and cases [KB#410] | CTFL, Azure DevOps | glossary, not confirmed; Azure meaning [KB#410] |
| Test process | The activities of planning, monitoring and control, analysis, design, implementation, execution and completion | CTFL | [KB#974] |
| Test pyramid | A model showing many small, fast tests at the bottom and few complex end-to-end tests at the top | CTFL, CTAL-TAE | [KB#989] |
| Test suite | A set of test cases or scripts run together; Azure Test Plans has static, requirement-based and query-based suites [KB#404] | Azure DevOps, Playwright | glossary, not confirmed; Azure meaning [KB#404] |
| Test summary report | The report at the end of testing that summarises results, residual risk and status for stakeholders | CTFL | glossary, not confirmed |
| Think time | The pause a simulated user takes between actions; transaction response time plus think time equals elapsed time | CT-PT, JMeter | [KB#1051] |
| Threshold (k6) | A pass or fail condition on a metric, such as `p(95)<200`; a failing threshold gives a non-zero exit code | k6 | [KB#331] |
| Three-point estimation | An expert estimate from optimistic (a), most likely (m) and pessimistic (b) values: E = (a + 4m + b) / 6, SD = (b - a) / 6 | CTFL, CTAL-TM | [KB#988] |
| Traceability | The links between test basis, test conditions, test cases, results and defects; it supports coverage evaluation, impact analysis and audits | CTFL | [KB#975] |
| Validation / verification | Verification asks whether the product was built to specification; validation asks whether it meets the users' real needs | CTFL | glossary, not confirmed |
| Value stream | The sequence of steps from idea to delivered value, mapped to find waiting time and waste | CT-ATLaS | [KB#860] |
| WCAG / POUR | The Web Content Accessibility Guidelines, a W3C Recommendation (WCAG 2.2, 12 December 2024), built on four principles: perceivable, operable, understandable and robust | Axe, accessibility | [KB#873] [KB#874] |
| Web-first assertion | A Playwright assertion that retries until the expected state appears, such as `await expect(locator).toBeVisible()` | Playwright | [KB#126] |
| White-box testing | Designing tests from the structure of the code, for example to reach statement or branch coverage | CTFL | glossary, not confirmed |
| Xray Test Execution | In Xray Cloud, an issue type that aggregates a chosen collection of tests to run | Jira with Xray | [KB#476] |

## 3. Terms that are easy to confuse

| Pair | The difference |
|---|---|
| Confirmation testing and regression testing | Confirmation checks that the fixed defect is gone [KB#990]; regression checks that nothing else broke [KB#990] |
| Severity and priority | Severity is impact on stakeholders; priority is the order of fixing; both are separate fields [KB#995] |
| Entry criteria and Definition of Ready | The same idea for a story: preconditions to start. Exit criteria and Definition of Done are the matching pair at the end [KB#986] |
| Product risk and project risk | Product risk threatens quality; project risk threatens schedule, budget or scope [KB#992] |
| Continuous delivery and continuous deployment | Delivery needs a human decision to deploy; deployment does not |
| Precision and recall | Precision asks how many flagged items were right; recall asks how many real items were found [KB#794] |
| Statement coverage and branch coverage | Branch coverage is the stronger one [KB#980] |
| Checks and thresholds in k6 | Checks are tracked as a rate and do not fail the test by themselves; a threshold does [KB#338] |

## 4. Sources

1. ISTQB glossary (the authority for all definitions; paraphrased here, not copied; not fetched in this build): https://glossary.istqb.org/
2. ISTQB syllabi and certification pages as cited per entry: https://istqb.org/certifications/ — retrieved 2026-10-15 — KB entries 19, 23, 25, 56 to 60, 77, 223, 358, 743, 800 to 803, 820 to 829, 860, 971 to 1058.
3. Vendor documentation as cited per entry: https://playwright.dev, https://grafana.com/docs/k6/, https://learn.microsoft.com/azure/devops, https://developer.atlassian.com, https://learning.postman.com, https://www.w3.org/TR/WCAG22/ — retrieved 2026-10-15.
