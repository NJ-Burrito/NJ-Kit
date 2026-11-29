# CTAL-TAE practice bank

A 40-item mock exam for CTAL-TAE, the size of the official exam (40 questions, KB entry 31). Its chapters follow the exam table (3 / 5 / 6 / 4 / 6 / 4 / 6 / 6 questions for chapters 1 to 8, KB entries 1870, 1871, 1903, 1873, 1904, 1875, 1876 and 1877). The K-level split follows the table for chapters 1, 2, 4, 6, 7 and 8; for chapters 3 and 5 the table's printed K counts do not add up to its totals, so those two chapters follow the K-levels of their objectives instead (chapter 3: 2 K2 and 4 K3; chapter 5: 4 K2 and 2 K3). Overall: K2 20, K3 14, K4 6. Each item tests one objective, and all 29 objectives are covered. The formats are mixed as in the official sample exams: single choice, select two, roman-numeral statements, matching and NOT-stems. All items are original; they are not taken from any ISTQB paper, and the official sample exam (link only, see the page) remains the readiness test. A score on this bank is not a score on the exam; the exam also weights questions by points, which this bank does not. The key and the reasons are in practice/ctal-tae.key.md.

## Mock 1

### Q-ctal-tae-01
type: mcq
objective: TAE-1.1.1 · chapter: 1 · level: K2
stem: A manager says that automating the regression tests will make the testing cost vanish. Which point from the syllabus answers that claim?

- a) Automated tests give fast, repeated feedback on the regression after every change
- b) Automated tests reduce the repetitive manual effort of running the same checks
- c) Automated tests need up-front investment and continuing maintenance of the scripts
- d) Automated tests can run at times when no tester is available
basis: concept: §TAE-1.1.1

### Q-ctal-tae-02
type: mcq
objective: TAE-1.2.1 · chapter: 1 · level: K2
stem: A team works in sprints and wants its tests automated inside the same sprint as the feature, at all test levels, with a roadmap agreed with the business. Which description matches the syllabus?

- a) In-sprint automation at all test levels, with a roadmap agreed with the business
- b) Continuous deployment, with each passing commit released to production
- c) Test-first development, with the unit tests written before the code
- d) Session-based exploratory testing, with time-boxed sessions run from charters
basis: concept: §TAE-1.2.1

### Q-ctal-tae-03
type: mcq
objective: TAE-1.2.2 · chapter: 1 · level: K2
stem: A team of testers with little programming experience needs automation for a web application written in Java. Developers are willing to help. Which factors should drive the tool selection here?

- a) The licence cost of the tool and the quality of its built-in reports
- b) The number of browsers the tool supports and the speed of its test runs
- c) The size of the vendor's user community and the length of its support contract
- d) The programming skills of the testers and the language of the SUT, with the help of developers
basis: concept: §TAE-1.2.2

### Q-ctal-tae-04
type: mcq
objective: TAE-2.1.1 · chapter: 2 · level: K2
stem: A team can see what the SUT does through its logs and interfaces, but it has no interface to set the SUT into a given state for a test. Which testability aspect is missing?

- a) Observability
- b) Controllability
- c) Architecture transparency
- d) Maintainability
basis: concept: §TAE-2.1.1

### Q-ctal-tae-05
type: matching
objective: TAE-2.1.2 · chapter: 2 · level: K2
stem: Match each environment (1 to 4) with the automated tests typically run there (A to D).
1. Build (CI agent)
2. Integration
3. Pre-production
4. Production
A. Performance tests and acceptance tests, close to production and monitored.
B. Component and component-integration tests and static analysis, with no deployment.
C. The full automated UI or API suite, black-box only.
D. Checks while users interact, with canary releases or A/B testing.

- a) 1-B, 2-C, 3-A, 4-D
- b) 1-C, 2-B, 3-A, 4-D
- c) 1-B, 2-A, 3-C, 4-D
- d) 1-B, 2-C, 3-D, 4-A
basis: concept: §TAE-2.1.2

### Q-ctal-tae-06
type: mcq
objective: TAE-2.1.2 · chapter: 2 · level: K2
stem: A team wants automated checks that run while real users use the product, with only a small share of users exposed to a new version. Which environment and technique does this describe?

- a) Pre-production, with a smoke test after each deployment
- b) Production, with a canary release or A/B testing
- c) The build environment, with static analysis on the CI agent
- d) A local environment, with unit tests run by the developer before the commit
basis: concept: §TAE-2.1.2

### Q-ctal-tae-07
type: mcq
objective: TAE-2.2.1 · chapter: 2 · level: K4
stem: Analysis of a SUT shows a stable API that covers most business rules, a UI that is redesigned every quarter, and a payment gateway that test environments cannot reach. The team has two people who can code. Which conclusion about the appropriate test automation solution is best supported?

- a) UI automation through page objects first, with the real gateway in a staging environment
- b) Component-level automation first, with mocks for the API consumers and no UI automation
- c) API-level execution first, a stub for the payment gateway, and a few UI journeys
- d) Contract tests for the gateway first, with a full UI regression on every commit
basis: concept: §TAE-2.2.1

### Q-ctal-tae-08
type: mcq
objective: TAE-2.2.2 · chapter: 2 · level: K4
stem: A tool evaluation uses three requirements with weights 4 (reporting), 5 (CI/CD integration) and 3 (test data handling); the maximum score is 60. Tool Q scores 4, 5 and 2. What are its weighted score and its share of the maximum, and what should the written findings add?

- a) 11, which is 18%; the comparison table plus the list prices of the three tools
- b) 47, which is 78%; the comparison table plus the list prices of the three tools
- c) 47, which is 78%; the comparison table plus a demonstration of the proposal to stakeholders
- d) 11, which is 18%; the comparison table plus a demonstration of the proposal to stakeholders
basis: concept: §TAE-2.2.2

### Q-ctal-tae-09
type: mcq
objective: TAE-3.1.1 · chapter: 3 · level: K2
stem: In the generic test automation architecture, which capability reaches the SUT through APIs, protocols and services?

- a) Test generation
- b) Test definition
- c) Test execution
- d) Test adaptation
basis: concept: §TAE-3.1.1

### Q-ctal-tae-10
type: not-stem
objective: TAE-3.1.2 · chapter: 3 · level: K2
stem: Which of the following is NOT part of the technical design (the TAA) of a test automation solution?

- a) Tools and libraries, and the plugins they use
- b) Connectivity such as firewalls, databases, URLs, mocks and stubs
- c) The pricing of the SUT's product plans for customers
- d) Links to test and defect management, and version control
basis: concept: §TAE-3.1.2

### Q-ctal-tae-11
type: mcq
objective: TAE-3.1.3 · chapter: 3 · level: K3
stem: A TAF has the files CheckoutTests.py (test cases), CartPage.py (locators and actions of the SUT), and retry.py (a retry helper with no SUT knowledge). CheckoutTests.py imports retry.py directly. What is the problem, and what is the fix?

- a) A script calls a core library directly; route the call through the business logic layer
- b) CartPage.py sits in the wrong layer; move it next to retry.py in the core libraries
- c) Nothing is wrong, because core libraries are public and any layer may use them directly in its code
- d) retry.py must call CheckoutTests.py to start the tests
basis: concept: §TAE-3.1.3

### Q-ctal-tae-12
type: roman
objective: TAE-3.1.4 · chapter: 3 · level: K3
stem: A team has a long-lived suite for a core API and wants it easy to maintain, scale and port, with the business logic apart from the scripts. Consider these statements about the approaches.
i. Structured scripting uses reusable libraries, steps and user journeys.
ii. Capture/playback is the best fit, because recordings are easy to maintain at scale.
iii. Structured scripting needs programming skills and a large initial investment.
iv. Linear scripting keeps the business logic apart from the scripts.
Which statements are correct?

- a) i and iii only
- b) i and ii only
- c) ii and iv only
- d) iii and iv only
basis: concept: §TAE-3.1.4

### Q-ctal-tae-13
type: mcq
objective: TAE-3.1.4 · chapter: 3 · level: K3
stem: Two hundred login checks use the same steps with different user and password pairs held in a spreadsheet by a business analyst. Which approach fits best, and what is its main drawback?

- a) Data-driven testing; the test data must be managed and kept in sync
- b) Keyword-driven testing; the keywords must be designed and maintained
- c) Capture/playback; the recordings break easily when the UI changes
- d) Test-driven development; it needs programming skills at component level
basis: concept: §TAE-3.1.4

### Q-ctal-tae-14
type: mcq
objective: TAE-3.1.5 · chapter: 3 · level: K3
stem: A UI redesign changes the locator of the cart total, which is repeated in 180 scripts. Which pattern limits the next such change to a one-place edit?

- a) The singleton pattern, so that one driver object talks to the SUT
- b) The facade pattern, so that one class hides several service calls behind one method
- c) The flow model pattern, so that tests chain page actions in a fixed sequence
- d) The page object model, with the locators of a page kept in one class
basis: concept: §TAE-3.1.5

### Q-ctal-tae-15
type: mcq
objective: TAE-4.3.1 · chapter: 4 · level: K2
stem: Which practice supports the maintainability of a test automation solution?

- a) Meaningful names, short methods and no hardcoded values
- b) Parallel execution on several agents, so that the suite finishes sooner
- c) Detailed logging of every step, so that failures can be analysed
- d) A run from a CI server, so that the suite starts on each commit
basis: concept: §TAE-4.3.1

### Q-ctal-tae-16
type: multi(select 2)
objective: TAE-4.3.1 · chapter: 4 · level: K2
stem: Which TWO of the following support or affect test automation solution maintainability?

- a) Using a different branching strategy in every project
- b) Static analysers and formatters applied to the testware
- c) Replacing the logs with a screenshot per test
- d) Design patterns applied where they help
- e) Hardcoding the test data in the scripts
basis: concept: §TAE-4.3.1

### Q-ctal-tae-17
type: mcq
objective: TAE-4.1.1 · chapter: 4 · level: K3
stem: A team plans the pilot of an automation framework. Which plan follows the pilot guidelines of the syllabus?

- a) A phased rollout to one team at a time, with training and support after each phase
- b) A review of the licence terms and of the vendor's support commitments before purchase
- c) A library of reusable functions and templates, to speed up later projects
- d) A defined scope, a time box with progress checks, and CI/CD integration from the start
basis: concept: §TAE-4.1.1

### Q-ctal-tae-18
type: mcq
objective: TAE-4.2.1 · chapter: 4 · level: K4
stem: The pilot shows that an automatic update of the device firmware broke many tests overnight, and that failing tests log only "FAILED". Which pair of risks and mitigations is best supported?

- a) Updating: snapshot the device images before each update; logging: send the logs to a central server
- b) Updating: pin the device and agent versions; logging: send the logs to a central server
- c) Updating: snapshot the device images before each update; logging: raise the level for failing tests
- d) Updating: pin the device and agent versions; logging: raise the level for failing tests
basis: concept: §TAE-4.2.1

### Q-ctal-tae-19
type: mcq
objective: TAE-5.1.1 · chapter: 5 · level: K3
stem: A pipeline has a build stage, a deployment stage and a nightly run. Where does the syllabus place component tests and component integration tests?

- a) In the build or CI stage, as quality gates
- b) In the deployment stage, after the system tests, as release gates
- c) In the nightly run, together with the slow system tests
- d) In production after the canary release, as monitoring checks
basis: concept: §TAE-5.1.1

### Q-ctal-tae-20
type: roman
objective: TAE-5.1.1 · chapter: 5 · level: K3
stem: Consider these statements about running system, integration and acceptance tests in a pipeline.
i. Running them as part of the deployment phase lets failing tests roll the deployment back.
ii. Running them in the deployment phase means a rerun needs no new deployment.
iii. A separate pipeline triggered by a successful deployment is flexible but is not a gate.
iv. In a separate pipeline a rollback needs no manual step.
Which statements are correct?

- a) i and iii only
- b) i and ii only
- c) ii and iv only
- d) iii and iv only
basis: concept: §TAE-5.1.1

### Q-ctal-tae-21
type: mcq
objective: TAE-5.1.2 · chapter: 5 · level: K2
stem: A team releases its testware together with each SUT version and tags both in version control. Which purpose of configuration management for testware does this serve?

- a) Switching tests on and off per environment with feature toggles
- b) Storing the test data in the production database
- c) Matching the testware to the SUT release
- d) Reducing the number of environments to one
basis: concept: §TAE-5.1.2

### Q-ctal-tae-22
type: not-stem
objective: TAE-5.1.2 · chapter: 5 · level: K2
stem: Which of the following is NOT one of the items configured in configuration management of testware?

- a) The source code of the SUT's production release
- b) The environment configuration, such as URLs and credentials
- c) The test data used by the tests
- d) The test suites and test cases
basis: concept: §TAE-5.1.2

### Q-ctal-tae-23
type: mcq
objective: TAE-5.1.3 · chapter: 5 · level: K2
stem: A consumer service states which requests it will send and which responses it expects, and the provider must verify them. Which approach is this?

- a) Provider-driven contract testing
- b) Consumer-driven contract testing
- c) Schema validation of the provider's responses
- d) Component testing of the consumer with a stubbed provider
basis: concept: §TAE-5.1.3

### Q-ctal-tae-24
type: mcq
objective: TAE-5.1.3 · chapter: 5 · level: K2
stem: Which statement describes the benefit of contract testing for an API infrastructure?

- a) Service contracts can be changed without notifying the consumers
- b) Each service must be deployed with all of its consumers for every test
- c) Defects in the underlying services are found early and are easier to trace
- d) The API documentation is generated from the production traffic
basis: concept: §TAE-5.1.3

### Q-ctal-tae-25
type: mcq
objective: TAE-6.1.1 · chapter: 6 · level: K3
stem: A UI test failed at step 4. The team wants to show that the SUT, not the automation, was wrong, and to follow one request from the UI to a backend service. Which data should be collected?

- a) The TAF log with time stamps, a screenshot, the API log of the failing call, and a trace ID that links the services
- b) The TAF log with time stamps, a screenshot, and the console output of the browser
- c) The API log of the failing call, the request payload, and the response code
- d) A screenshot, a video of the run, and the version of the browser used
basis: concept: §TAE-6.1.1

### Q-ctal-tae-26
type: mcq
objective: TAE-6.1.1 · chapter: 6 · level: K3
stem: Which content should the log of a test automation solution hold for each test?

- a) The test environment with its build number, and the list of agents that ran the suite
- b) The test data set used, with the seed of the random generator and the user roles
- c) The coverage reached, with the trend of the pass rate over the last ten runs
- d) The current test case with start and end time, the status including TAS failure, and step details with timing
basis: concept: §TAE-6.1.1

### Q-ctal-tae-27
type: mcq
objective: TAE-6.1.2 · chapter: 6 · level: K4
stem: In a nightly run, forty tests from six unrelated features fail within fifteen minutes, all with "connection refused". Which analysis is best supported by the syllabus?

- a) Suspect a deployment fault, roll back the SUT, and report the regression to the developers
- b) Suspect an environment outage, check the SUT logs for it, and report one environment incident
- c) Suspect a data fault, reset the test database, and rerun the forty tests
- d) Suspect a timing fault, lengthen the waits, and rerun the forty tests
basis: concept: §TAE-6.1.2

### Q-ctal-tae-28
type: mcq
objective: TAE-6.1.3 · chapter: 6 · level: K2
stem: Which audience-oriented description of a test progress report matches the syllabus?

- a) Management wants the failure list, technical stakeholders want trends, and access is limited to testers
- b) Management wants the raw logs, technical stakeholders want summaries, and each gets a copy by e-mail
- c) Management wants trends such as pass-fail ratio, technical stakeholders want detail, and all need access
- d) Management wants one figure per release, technical stakeholders want the same figure, and access is on request
basis: concept: §TAE-6.1.3

### Q-ctal-tae-29
type: mcq
objective: TAE-7.1.1 · chapter: 7 · level: K3
stem: A new TAS version is rolled out to several build agents. Which plan best verifies the automation environment, including the tool setup?

- a) Automated installation from a repository, a version check, repeatable setup and teardown, and connectivity checks
- b) Automated installation from a repository, a nightly full regression run, and a weekly review of the logs
- c) Manual installation with a checklist, a version check on the SUT, and a connectivity check at the first run
- d) Installation by a script from a shared drive, a smoke test of the SUT, and a review after the first failure
basis: concept: §TAE-7.1.1

### Q-ctal-tae-30
type: mcq
objective: TAE-7.1.1 · chapter: 7 · level: K3
stem: Before the first nightly run, a team wants to verify the automation framework itself, including non-functional aspects. Which check belongs to the plan?

- a) Component tests of the SUT, with a soak run to detect memory leaks in the product
- b) Reviews of the test scripts, with a check of the naming rules and the comments
- c) A demonstration of the dashboard to the stakeholders, with a review of the reports
- d) Component tests of the TAF, with a soak run to detect memory leaks and performance degradation
basis: concept: §TAE-7.1.1

### Q-ctal-tae-31
type: mcq
objective: TAE-7.1.2 · chapter: 7 · level: K2
stem: A test fails now and then because two actions race for the same resource, and it passes when it is rerun. What does the syllabus advise for the suite?

- a) Keep the test in the suite, mark it as known, and review the marks every quarter
- b) Move the non-deterministic test out of the active suite and analyse it separately
- c) Keep the test in the suite, and rerun it up to three times before reporting its result
- d) Keep the test in the suite, and run it in a separate job after the others
basis: concept: §TAE-7.1.2

### Q-ctal-tae-32
type: mcq
objective: TAE-7.1.2 · chapter: 7 · level: K2
stem: A test automation solution is tightly coupled to the SUT and shows failures that never occur in production. Which concern from the syllabus does this describe?

- a) Intrusiveness
- b) Repeatability
- c) Testability
- d) Traceability
basis: concept: §TAE-7.1.2

### Q-ctal-tae-33
type: mcq
objective: TAE-7.1.3 · chapter: 7 · level: K2
stem: A test passes although the SUT is broken. Which finding is the most likely when you investigate it?

- a) The SUT broke in a later stage of the pipeline, after the test had already run
- b) The test compares against an expected value that is itself wrong
- c) The test has no assertion on the broken behaviour, so its result is inconclusive
- d) The test ran against an older build of the SUT
basis: concept: §TAE-7.1.3

### Q-ctal-tae-34
type: mcq
objective: TAE-7.1.4 · chapter: 7 · level: K2
stem: A scan of the automation code reports a plaintext password in a test script. Which statement fits the syllabus?

- a) Static analysis of the automation code detects such defects proactively and is part of DevSecOps
- b) Static analysis of the SUT finds such defects, and the automation code is out of scope
- c) Dynamic analysis of the running script finds such defects, and it is part of DevSecOps
- d) A security test of the environment finds such defects, and it is part of the release gate
basis: concept: §TAE-7.1.4

### Q-ctal-tae-35
type: mcq
objective: TAE-8.1.1 · chapter: 8 · level: K3
stem: In ten nightly runs, test T1 passed ten times, and test T2 passed six times and failed four times, never twice in a row. What does a test histogram let the TAE do with T2?

- a) Conclude that T2 is stable, because it passed more often than it failed
- b) Conclude that T2 is a performance trend to report, not a test defect
- c) Conclude that T2 exposes a defect in the SUT
- d) Identify T2 as a fragile test case and refactor it
basis: concept: §TAE-8.1.1

### Q-ctal-tae-36
type: mcq
objective: TAE-8.1.1 · chapter: 8 · level: K3
stem: Over ten nightly runs a test passed six times. What is its failure rate, and which improvement opportunity does the histogram suggest if the failures are scattered?

- a) 60%; the test is stable, so no change is needed
- b) 60%; refactor the fragile test and look for waits or shared data
- c) 40%; the test is stable enough, so no change is needed
- d) 40%; refactor the fragile test and look for waits or shared data
basis: concept: §TAE-8.1.1

### Q-ctal-tae-37
type: mcq
objective: TAE-8.1.2 · chapter: 8 · level: K4
stem: A deployed suite has hundreds of fixed pauses before status checks, logs in through the UI as a precondition in every test, and runs serially for hours. Which recommendation set is best supported?

- a) Poll with a timeout, log in through the UI as a precondition, and keep the serial run
- b) Poll with a timeout, set up preconditions by web service calls, and run in parallel
- c) Lengthen every fixed pause, set up preconditions by web service calls, and keep the serial run
- d) Lengthen every fixed pause, log in through the UI as a precondition, and run in parallel
basis: concept: §TAE-8.1.2

### Q-ctal-tae-38
type: mcq
objective: TAE-8.1.2 · chapter: 8 · level: K4
stem: The vendor of the framework announces a major upgrade of a core library used by all test scripts. Which recommendation follows the syllabus?

- a) Test the upgrade with the vendor's examples and publish the release notes to all teams
- b) Upgrade one production team first and roll it out to the others after a month
- c) Test the upgrade with representative sample tests and run an impact analysis before rolling it out
- d) Run the full regression suite of every team on the new version before any team upgrades
basis: concept: §TAE-8.1.2

### Q-ctal-tae-39
type: mcq
objective: TAE-8.1.3 · chapter: 8 · level: K3
stem: The SUT replaces a drop-down used by 45 scripts with a search box. The scripts select values through one library function. How should the testware be restructured?

- a) Change the library function, run a limited set of scripts, then the full regression, and revise only the failing scripts
- b) Change the library function, run the full regression at once, and revise every script that calls it
- c) Add a second function for the search box, and move the scripts to it one at a time
- d) Change the library function, run a limited set of scripts, and retire the scripts that fail
basis: concept: §TAE-8.1.3

### Q-ctal-tae-40
type: mcq
objective: TAE-8.1.4 · chapter: 8 · level: K2
stem: Which is an opportunity to use test automation tools beyond running tests?

- a) Writing the requirements of the SUT on behalf of the business and approving them for the product owner in the tool
- b) Creating users through web services to set up an environment, and generating screenshots for release documents
- c) Replacing the decisions of the test manager on the release and on the risks accepted by the business owners
- d) Removing the need to review defect reports, because the tools judge their quality alone
basis: concept: §TAE-8.1.4
