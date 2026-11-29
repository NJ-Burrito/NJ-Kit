# CT-TAS practice bank

One mock exam of 40 items, Q-ct-tas-01 to Q-ct-tas-40. It follows the official exam table of the CT-TAS syllabus (Exam Structures and Rules tables v1.19, entries KB#1949 to KB#1954): 5 / 4 / 9 / 10 / 7 / 5 questions for chapters 1 to 6, and K2 31, K3 9 (the K totals are the sum of the chapter entries; K3 questions carry 2 points, so the mock is worth 49 points like the exam). Each item tests one objective; every objective has at least one item, and the objectives that the chapter table gives more questions than objectives (chapters 1, 4, 5 and 6) have two. The formats are mixed as in the official sample exams: single choice, select two, roman-numeral statements, matching and NOT-stems. All items are original; they are not taken from any ISTQB paper, and the official sample exam (link only, see the page) remains the readiness test. A score on this bank is not a score on the exam. The key and the reason for every wrong option are in practice/ct-tas.key.md.


### Q-ct-tas-01
type: mcq
objective: TAS-1.1.1 · chapter: 1 · level: K2
stem: A cloud shop now deploys several times a week, and developers wait two days for the regression result. Which objectives of test automation address this problem most directly?

- a) Shorter execution time and more frequent testing, for earlier and quicker feedback to the developers
- b) Wider coverage, with more tests than a manual team could run in the time between two deployments
- c) Lower cost of execution, with a machine run that is cheaper than a manual run of the same tests
- d) Higher accuracy, with scripts that repeat each step without the slips of a human tester
basis: concept: §TAS-1.1.1

### Q-ct-tas-02
type: roman
objective: TAS-1.1.2 · chapter: 1 · level: K2
stem: Which statements describe technical success factors of a test automation project?

i. The system under test offers interfaces that the automation can reach.
ii. A test automation strategy is defined and kept up to date.
iii. Automated tests run on the production system so that the results are realistic.
iv. Failed automated tests are easy to troubleshoot.
v. Automated tests are traceable and documented.

- a) i, ii, iii and iv only
- b) ii, iii, iv and v only
- c) i, ii, iv and v only
- d) i, iii, iv and v only
basis: concept: §TAS-1.1.2

### Q-ct-tas-03
type: mcq
objective: TAS-1.1.3 · chapter: 1 · level: K2
stem: A company plans a project of six weeks and wants to start automation in week five. Which investment criteria argue against automation here?

- a) The maintenance cost: a solution started from scratch needs updates that the remaining two weeks cannot absorb
- b) The phase and the duration: automation would start late and the project would end before it brings value
- c) The cost of introduction: the tools and the training would use up most of the remaining two weeks
- d) The tool licence price: commercial licences are sold per year, which two remaining weeks cannot justify
basis: concept: §TAS-1.1.3

### Q-ct-tas-04
type: mcq
objective: TAS-1.1.2 · chapter: 1 · level: K2
stem: A team has the tools but has not checked whether the conditions for a successful automation project exist. What is the recommended step before it starts?

- a) Hire the TAEs first, since their experience decides which success factors the project needs
- b) Define the test automation strategy, which then shows what the project needs from the team
- c) Select the tools and buy the licences, which then show which success factors are still missing
- d) Analyse which success factors are in place and which are missing, ideally with a pilot of the tools
basis: concept: §TAS-1.1.2

### Q-ct-tas-05
type: not-stem
objective: TAS-1.1.3 · chapter: 1 · level: K2
stem: Which of the following is NOT one of the investment criteria to consider before introducing test automation?

- a) The expected duration of the project
- b) The cost of introduction, including hiring and training
- c) The licence model of the tool chosen for the project
- d) The maintenance cost of a solution started from scratch
basis: concept: §TAS-1.1.3

### Q-ct-tas-06
type: mcq
objective: TAS-2.1.1 · chapter: 2 · level: K2
stem: A company with short project timelines does not want to hire TAEs or buy hardware. Which ownership model fits, and what must be fixed in the contract?

- a) Outsourcing; the contract must fix measurable expectations and metrics so that progress is visible
- b) Outsourcing; the contract must fix the hourly rate of the TAEs and the number of licences per month
- c) A vendor-based solution; the contract must fix the licence price per user and the support hours
- d) An in-house solution; the contract with the vendor must fix the date by which the TAEs are trained
basis: concept: §TAS-2.1.1

### Q-ct-tas-07
type: matching
objective: TAS-2.1.2 · chapter: 2 · level: K2
stem: Match the licensing situations (1-4) with the licence models (A-D).

1. Charged only for the minutes in which tests run on a cloud device farm
2. The number of licences is counted by concurrent use across many TAEs
3. A fixed price per named engineer, with a discount for more licences
4. No licence fee, and support comes from a community

A. Floating licence
B. Runtime licence
C. Per-user licence
D. Open-source licence

- a) 1-C, 2-B, 3-D, 4-A
- b) 1-D, 2-C, 3-A, 4-B
- c) 1-B, 2-A, 3-C, 4-D
- d) 1-A, 2-D, 3-B, 4-C
basis: concept: §TAS-2.1.2

### Q-ct-tas-08
type: multi(select 2)
objective: TAS-2.1.3 · chapter: 2 · level: K2
stem: Which TWO are among the most crucial factors when a test automation strategy is defined?

- a) The time constraints of the work
- b) The colour scheme of the test reports
- c) Support for CI/CD
- d) The number of customers of the SUT
- e) The make of the testers' laptops
basis: concept: §TAS-2.1.3

### Q-ct-tas-09
type: mcq
objective: TAS-2.2.1 · chapter: 2 · level: K2
stem: Which combination of people does a successful test automation solution need?

- a) Skilled TAEs for code and architecture, working with testers and a manager but without a subject-matter expert
- b) Skilled developers for the code, with a subject-matter expert for the objectives, and no TAEs of their own
- c) Vendor consultants for the tool and the roadmap, with the company's testers kept out of the solution
- d) Skilled TAEs for code and architecture plus at least one subject-matter expert for objectives and roadmap
basis: concept: §TAS-2.2.1

### Q-ct-tas-10
type: mcq
objective: TAS-3.1.1 · chapter: 3 · level: K2
stem: A team has many component tests and many UI tests but almost nothing at API level, and integration defects slip through. Which distribution is this?

- a) Pyramid, because most tests are at the lowest level and only a few are at the UI level
- b) Hourglass: heavy at the highest and lowest levels with the service level mostly missing
- c) Umbrella, because it depends completely on costly UI tests and has hardly any other levels
- d) Ice cream cone, because the service level is balanced and most defects are found at the UI level
basis: concept: §TAS-3.1.1

### Q-ct-tas-11
type: mcq
objective: TAS-3.1.2 · chapter: 3 · level: K2
stem: A bank runs its core on a mainframe reached by terminal emulation and is modernising some parts into microservices. Which approach to the distribution is the most reasonable?

- a) Move at once to a pyramid for the whole system, with most tests at component level, as in a new project
- b) Accept a realistic target shape, plus API and contract tests for the modernised microservice parts
- c) Use an ice cream cone for the whole system, with most tests at UI level since the mainframe is reached through screens
- d) Delay the automation of the modernised parts until the mainframe is retired, so that one shape fits the new system
basis: concept: §TAS-3.1.2

### Q-ct-tas-12
type: mcq
objective: TAS-3.1.3 · chapter: 3 · level: K3
stem: Code coverage of a team's component tests is low, and 170 of its 200 automated tests are UI tests. According to the recommended approach, what should the team do first?

- a) Write component tests with test doubles where coverage is low, then review their quality
- b) Add API tests for the services behind the UI tests, then retire the UI tests that they make redundant
- c) Add more UI tests for the low-coverage areas, since the UI is where users see the defects
- d) Replace the UI tests with manual exploratory sessions until the component coverage has risen
basis: concept: §TAS-3.1.3

### Q-ct-tas-13
type: not-stem
objective: TAS-3.2.1 · chapter: 3 · level: K2
stem: Which statement about test automation in legacy lifecycle models is NOT correct?

- a) In the waterfall model automation starts late, so feedback from it arrives late
- b) In the V-model test planning and design happen early, for example integration test design from the architecture
- c) In the V-model the automation solution is built early, so its return is higher than in Agile
- d) In the waterfall model long cycles between tests offer fewer chances to use automation
basis: concept: §TAS-3.2.1

### Q-ct-tas-14
type: mcq
objective: TAS-3.2.2 · chapter: 3 · level: K2
stem: A team is not mature in Agile practices and cannot yet finish test automation inside the sprint of each story. What should its first goal be?

- a) Drop the stories that need automation from the sprint until the team has gained more experience
- b) Hand all automation to a separate team that works outside the sprints of the product team
- c) Keep in-sprint testing and let the automation follow one sprint later, towards in-sprint automation
- d) Run the regression suite automation as a final sprint before release, in a single block of work
basis: concept: §TAS-3.2.2

### Q-ct-tas-15
type: roman
objective: TAS-3.2.3 · chapter: 3 · level: K3
stem: A team prepares its test automation for DevOps and continuous testing. Which statements fit its plan?

i. The emphasis is on component, component integration and contract tests.
ii. Different suites are triggered at local, pull request, merge and deploy stages.
iii. The emphasis moves to end-to-end UI tests, since they are the closest to the user.
iv. Manual testing focuses on exploratory testing and end-user feedback.
v. Less reliance on real data and services makes the tests faster.

- a) i, ii, iii and v only
- b) i, ii, iv and v only
- c) ii, iii, iv and v only
- d) i, iii, iv and v only
basis: concept: §TAS-3.2.3

### Q-ct-tas-16
type: mcq
objective: TAS-3.3.1 · chapter: 3 · level: K2
stem: A TAE has time for one candidate only. Which test should be automated first?

- a) The login test with valid and invalid credentials, which is repeatable, stable and frequent
- b) The year-end report test, which is stable and valuable but runs only once a year
- c) The test of the newest feature, which is valuable and frequent but changes with every sprint
- d) The loan approval test, which is frequent and valuable but needs a loan officer's judgement
basis: concept: §TAS-3.3.1

### Q-ct-tas-17
type: multi(select 2)
objective: TAS-3.3.2 · chapter: 3 · level: K2
stem: Which TWO are challenges that only test automation can address?

- a) Checking the subjective look and feel of the user interface
- b) Parsing large log files for defects
- c) Making a loan officer's judgement part of the test
- d) Synchronising the execution of test cases
- e) Reading a text message in the native software of a phone
basis: concept: §TAS-3.3.2

### Q-ct-tas-18
type: mcq
objective: TAS-3.3.3 · chapter: 3 · level: K2
stem: Which of the following test conditions is difficult to automate?

- a) Checking a price calculation against several thousand input combinations in one single run of the suite
- b) Running the same check on ten browser versions on every release
- c) Parsing a very large log file for error patterns after a load test
- d) Waiting two hours after login for an automatic logout when the timeout cannot be changed
basis: concept: §TAS-3.3.3

### Q-ct-tas-19
type: mcq
objective: TAS-4.1.1 · chapter: 4 · level: K2
stem: Which description fits a quality gate?

- a) A report of the pass rate that the pipeline sends to the stakeholders after every phase of delivery
- b) A review meeting in which the stakeholders accept the results at the end of a release
- c) A pipeline step that runs the full regression suite at the end of every phase of the delivery
- d) A threshold of the pipeline, such as a minimum pass rate, that blocks the next phase when it is missed
basis: concept: §TAS-4.1.1

### Q-ct-tas-20
type: mcq
objective: TAS-4.1.2 · chapter: 4 · level: K2
stem: Why are confirmation tests of reported defects good candidates for automation?

- a) Because defects tend to reappear in later releases, so repeat checks pay off
- b) Because the developer who fixed the defect writes the automated test, which saves test design
- c) Because a confirmation test replaces the regression tests of the area once the fix is confirmed
- d) Because the defect tracking tool runs the confirmation test itself once the status is Fixed
basis: concept: §TAS-4.1.2

### Q-ct-tas-21
type: matching
objective: TAS-4.1.3 · chapter: 4 · level: K2
stem: Match the automated operational approaches (1-4) with their purpose (A-D).

1. Failover testing
2. Backup and restore testing
3. Monitoring based on the service level agreement
4. Operational documentation review

A. Compare versions of the documentation to signal that an update is needed
B. Repurpose development tests to send alerts when production fails
C. Make a backup and roll back to an earlier version of the software
D. Take hardware offline and observe how the application recovers

- a) 1-B, 2-A, 3-D, 4-C
- b) 1-D, 2-C, 3-B, 4-A
- c) 1-C, 2-B, 3-A, 4-D
- d) 1-A, 2-D, 3-C, 4-B
basis: concept: §TAS-4.1.3

### Q-ct-tas-22
type: mcq
objective: TAS-4.2.1 · chapter: 4 · level: K2
stem: Automated scripts that ran in the test environment fail in pre-production because user names and passwords are written into the code. Which element of the deployment strategy was neglected?

- a) Software access: scripts should accept parameters so that credentials can change quickly
- b) Test script storage: the scripts should be kept in a repository under configuration management
- c) Data provisioning: the scripts should avoid static data and create the data they need
- d) Tools: the environment should have access to the licence server of the commercial tool
basis: concept: §TAS-4.2.1

### Q-ct-tas-23
type: not-stem
objective: TAS-4.2.2 · chapter: 4 · level: K2
stem: Which of the following is NOT a typical deployment risk or failure point of a test automation solution?

- a) Unplanned maintenance because an update of the SUT makes the solution work incorrectly
- b) Outdated test cases that stay in the suites and waste execution time
- c) A shorter execution time of the suite after tests have been moved to a lower level
- d) Forgetting that the automation is software that must itself be tested
basis: concept: §TAS-4.2.2

### Q-ct-tas-24
type: mcq
objective: TAS-4.2.3 · chapter: 4 · level: K2
stem: A new version of the automation solution is about to be deployed into production. What has to happen first?

- a) Announce the new version in the release notes of the SUT, then release it to the users
- b) Delete all test suites and rebuild them so that they fit the new version of the solution
- c) Test the updated solution: new functions, a suite run, report sending and no performance defects
- d) Reuse the deployment procedure of the old version unchanged, since it is version independent
basis: concept: §TAS-4.2.3

### Q-ct-tas-25
type: roman
objective: TAS-4.3.1 · chapter: 4 · level: K2
stem: Which of the following are test automation components of a test environment?

i. The system under test, whole or in parts
ii. The platform that hosts the components, such as virtual machines and containers
iii. The test automation framework with its libraries and templates
iv. The requirements of the SUT, in the version agreed with the product owner.
v. Test cases and test suites made of automated and manual steps

- a) i, ii, iii and iv only
- b) ii, iii, iv and v only
- c) i, ii, iv and v only
- d) i, ii, iii and v only
basis: concept: §TAS-4.3.1

### Q-ct-tas-26
type: mcq
objective: TAS-4.3.2 · chapter: 4 · level: K2
stem: Which list names infrastructure components and dependencies of test automation?

- a) Business analysts, product owners, testers and the steering group of the project
- b) Test cases, test suites, test reports and the defect log of the project
- c) Requirements, user stories, acceptance criteria and release notes of the product
- d) Host machines, the network, the platform and software dependencies
basis: concept: §TAS-4.3.2

### Q-ct-tas-27
type: mcq
objective: TAS-4.3.3 · chapter: 4 · level: K2
stem: Two microservices belong to different teams, and the teams want to be sure the services stay compatible and can communicate. Which testing serves this?

- a) Contract testing of the requests and responses the services agreed, consumer-driven, producer-driven or both
- b) Integration testing of both services in one shared staging environment with a fixed set of test data
- c) Load testing of both services together with the same number of virtual users in a staging environment
- d) Unit testing of the internal methods of each service, with the other service replaced by a test double
basis: concept: §TAS-4.3.3

### Q-ct-tas-28
type: mcq
objective: TAS-4.3.3 · chapter: 4 · level: K2
stem: The SUT has an API. What is the benefit of testing at the endpoint level instead of through the UI, and what does it require?

- a) It requires knowledge of the UI layout, since each endpoint test is recorded from screen actions
- b) It requires a deeper understanding of the endpoints and the data exchange that the UI hides
- c) It requires a second tool for the UI, since an endpoint test cannot run without a screen to start from
- d) It requires contract tests to be written first, since endpoint tests cannot show compatibility alone
basis: concept: §TAS-4.3.3

### Q-ct-tas-29
type: mcq
objective: TAS-5.1.1 · chapter: 5 · level: K3
stem: A manual run of a pack costs 500 minutes. An automated run, including maintenance, costs 100 minutes. Set-up and development cost 3200 minutes in total. After how many runs does the ROI reach 1?

- a) After 6 runs
- b) After 8 runs
- c) After 10 runs
- d) After 32 runs
basis: concept: §TAS-5.1.1

### Q-ct-tas-30
type: mcq
objective: TAS-5.1.1 · chapter: 5 · level: K3
stem: A manual run saves 1000 minutes when automated. Each automated run costs 200 minutes. Set-up and development cost 6000 minutes. What is the ROI after 5 runs?

- a) 0.83
- b) 0.67
- c) 0.71
- d) 0.57
basis: concept: §TAS-5.1.1

### Q-ct-tas-31
type: mcq
objective: TAS-5.2.1 · chapter: 5 · level: K2
stem: In one run 150 automated tests passed and 25 failed. The 25 failures were caused by 5 defects. What are the pass-fail ratio and the failures per defect?

- a) 0.17 and 5
- b) 6.0 and 0.2
- c) 0.17 and 0.2
- d) 6.0 and 5
basis: concept: §TAS-5.2.1

### Q-ct-tas-32
type: mcq
objective: TAS-5.3.1 · chapter: 5 · level: K3
stem: Before starting automation at a large insurer, a TAE learns that another team already runs an active automation solution for similar systems and that staging environments are shared. What should the TAE do?

- a) Check whether the existing solution fits the objectives for reuse and agree the use of the shared environments
- b) Check the existing solution for reuse, then take over the shared environments for the new project's own use
- c) Start a separate solution first and compare it with the existing one when its first tests are running
- d) Ask the experts of the other team for their risks and lessons learned, then build a new solution of its own
basis: concept: §TAS-5.3.1

### Q-ct-tas-33
type: mcq
objective: TAS-5.3.2 · chapter: 5 · level: K3
stem: A project's developers use Java, its testers know little programming, a pipeline exists and the sponsor is supportive. Which first objective follows from these characteristics?

- a) Automate the UI tests in the proprietary language of a vendor tool, so that testers need no programming
- b) Wait for a larger budget before any objective is set, since the skills of the testers are the main factor
- c) Automate end-to-end UI tests in a Python framework that the testers learn alone, outside the pipeline
- d) Automate API regression tests in Java, the developers' language, and train two testers
basis: concept: §TAS-5.3.2

### Q-ct-tas-34
type: roman
objective: TAS-5.3.2 · chapter: 5 · level: K3
stem: Which statements about project characteristics that shape test automation objectives are true?

i. The programming language should preferably be the one the developers use.
ii. A lack of stakeholder buy-in can prevent automation from being used.
iii. Team knowledge and experience matter less than the choice of the tool.
iv. Domains differ in regulation and standards, which can restrict the objectives.
v. The number of platforms a project covers does not change the number of solutions needed.

- a) i, iii and iv only
- b) ii, iii and v only
- c) i, ii and iv only
- d) ii, iv and v only
basis: concept: §TAS-5.3.2

### Q-ct-tas-35
type: mcq
objective: TAS-5.4.1 · chapter: 5 · level: K2
stem: Test automation report data shows that many failures are concentrated in one module. What can the data be used for?

- a) To report only the stable modules, so that stakeholders can judge the progress of the project
- b) To focus on the defect cluster and to advise developers on the areas of code to improve
- c) To compare the cluster with the test effort and to move the testers to modules with fewer failures
- d) To replace the management report with the detailed log, which shows every failing step of the module
basis: concept: §TAS-5.4.1

### Q-ct-tas-36
type: mcq
objective: TAS-6.1.1 · chapter: 6 · level: K2
stem: Several regression tests use the same customer record, and one test needs an order id that another test creates. Which transition factors apply?

- a) Data sharing and test interdependency, since tests use the same record and one needs another's output
- b) Transition costs and functional coverage, since both of them depend on the customer record in use
- c) Executable tests and test execution preconditions, since the order id is a precondition of the SUT
- d) Functional overlap and executable tests, since tests that share data repeat the same steps
basis: concept: §TAS-6.1.1

### Q-ct-tas-37
type: mcq
objective: TAS-6.1.1 · chapter: 6 · level: K2
stem: A team converts manual regression tests to automated ones. What should it check before converting a test?

- a) That the manual test has a long runtime, because only long tests repay the effort of conversion
- b) That the manual test is written in the format of the automation tool, so that it can be imported
- c) That the manual test works correctly, because a broken manual test is a wrong starting point
- d) That the manual test has never failed, because a failing manual test cannot be converted
basis: concept: §TAS-6.1.1

### Q-ct-tas-38
type: mcq
objective: TAS-6.1.2 · chapter: 6 · level: K2
stem: A team adapts its solution for continuous testing, and the updated version has some performance defects. What is the recommended handling?

- a) Deploy the update anyway, since continuous testing needs every new version live without delay
- b) Hold back the update until every known defect is fixed, since the solution must be free of defects
- c) Roll the update out to a pilot team and leave the performance defects out of the release notes
- d) Weigh the risks of the defects against the benefits, update or wait, and publish release notes
basis: concept: §TAS-6.1.2

### Q-ct-tas-39
type: mcq
objective: TAS-6.2.1 · chapter: 6 · level: K3
stem: A suite takes 80 minutes. The requirements traceability matrix shows 20 of 90 requirements without any test, and 40 scripts repeat the same long set-up. Which evaluation is the best?

- a) Name no improvement area until more evidence exists, then rewrite the suite from scratch
- b) Add tests for the uncovered requirements, build one shared set-up component and collect run times
- c) Add tests for the uncovered requirements and delete the 40 scripts that repeat the long set-up
- d) Raise the code coverage target to full coverage and build one shared set-up component
basis: concept: §TAS-6.2.1

### Q-ct-tas-40
type: matching
objective: TAS-6.2.1 · chapter: 6 · level: K3
stem: Match the evidence found in an evaluation (1-4) with the improvement area it points to (A-D).

1. Many scripts repeat the same login steps
2. The traceability matrix lists requirements without a test
3. Scripts fail because the data they need does not exist when they start
4. Engineers do not know which reusable functions already exist

A. Add tests for the uncovered functionality
B. Automate the preconditions of the tests
C. Build one reusable component and correct the overlap
D. Improve awareness and consistent use of reusable components

- a) 1-D, 2-B, 3-C, 4-A
- b) 1-A, 2-C, 3-D, 4-B
- c) 1-B, 2-D, 3-A, 4-C
- d) 1-C, 2-A, 3-B, 4-D
basis: concept: §TAS-6.2.1
