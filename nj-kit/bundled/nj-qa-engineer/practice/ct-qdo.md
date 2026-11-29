# CT-QDO practice bank

One mock of 40 items that follows the official exam table of the CT-QDO syllabus: 8 / 9 / 13 / 10 questions for the chapters in order, with the K-level split of each chapter (chapter counts are KB entries 1910 to 1913; K1 9, K2 26, K3 5 as their sum [calc]). Each item tests one objective. The formats are mixed as in the official sample exams: single choice, select two, roman-numeral statements, matching and NOT-stems. All items are original; they are not taken from any ISTQB paper, and the official sample exam (link only) remains the readiness test. A score on this bank is not a score on the exam. The key and the reasons are in practice/ct-qdo.key.md.

## Mock 1

### Q-ct-qdo-01
type: mcq
objective: QDO-1.1.1 · chapter: 1 · level: K1
stem: A manager says "we need a DevOps team that owns all the tools so the others can stay as they are". Which element should the manager put first, according to the syllabus?

- a) A CI/CD toolchain installed and run by a dedicated team
- b) A culture of collaboration among development, operations and quality
- c) Infrastructure as code definitions for every environment
- d) Site reliability practices with service level objectives
basis: concept: §QDO-1.1.1

### Q-ct-qdo-02
type: mcq
objective: QDO-1.1.2 · chapter: 1 · level: K1
stem: Development wants to ship changes constantly while operations want to minimise changes to production, which leads to silos and manual hand-overs. What is this metaphor called?

- a) The walking skeleton
- b) The value stream
- c) The wall of confusion
- d) The single source of truth
basis: concept: §QDO-1.1.2

### Q-ct-qdo-03
type: mcq
objective: QDO-1.1.3 · chapter: 1 · level: K2
stem: In one month a team made 25 production deployments and 4 of them needed a hotfix or rollback. What is the change fail percentage?

- a) 4%
- b) 16%
- c) 21%
- d) 25%
basis: concept: §QDO-1.1.3

### Q-ct-qdo-04
type: matching
objective: QDO-1.1.4 · chapter: 1 · level: K2
stem: Match the CALMS elements (1-4) with how QA and testing support them (A-D).

1. Automation
2. Lean
3. Measurement
4. Sharing

A. Provide actionable metrics on quality and efficiency to improve products and the lifecycle
B. Rethink when and how testing is done so that it is not a bottleneck
C. Run build, deployment, static analysis and tests in the pipeline for fast feedback
D. Create information to share, such as feedback on functionality and testability

- a) 1-C, 2-B, 3-A, 4-D
- b) 1-B, 2-C, 3-A, 4-D
- c) 1-C, 2-B, 3-D, 4-A
- d) 1-C, 2-A, 3-B, 4-D
basis: concept: §QDO-1.1.4

### Q-ct-qdo-05
type: mcq
objective: QDO-1.1.5 · chapter: 1 · level: K2
stem: A team runs continuous test automation, uses standardised pre-production environments and monitors production usage. Which of the three ways of DevOps does this mainly support?

- a) Flow, which moves work from development to operations in small, fast steps
- b) Feedback, which sends quality information from production back to the team
- c) Continual learning and experimentation, which builds a culture of taking risks
- d) Measurement, which supplies metrics on quality and efficiency of the pipeline
basis: concept: §QDO-1.1.5

### Q-ct-qdo-06
type: not-stem
objective: QDO-1.1.6 · chapter: 1 · level: K2
stem: Which of the following is NOT a typical risk or pitfall of a DevOps transformation?

- a) Introducing CI/CD pipeline tools only and forgetting the cultural change of the organisation
- b) Using DevOps as a job title only
- c) Implementing a CI/CD pipeline with little or no test automation
- d) Increasing collaboration and transparency with vendors and third parties
basis: concept: §QDO-1.1.6

### Q-ct-qdo-07
type: mcq
objective: QDO-1.2.1 · chapter: 1 · level: K2
stem: A tester says "I am only responsible for testing, quality is not my team's business". Which concept of the syllabus answers this view?

- a) Independence of testing from development
- b) Shift-left testing of the requirements
- c) Shared responsibility of the whole team for quality engineering
- d) Quality gates in the pipeline
basis: concept: §QDO-1.2.1

### Q-ct-qdo-08
type: roman
objective: QDO-1.2.2 · chapter: 1 · level: K2
stem: Which statements about service levels in SRE are correct?

i. A service level agreement is a binding commitment between customer and supplier.
ii. A service level objective includes a target value or range of values.
iii. A service level indicator is a qualitative opinion of the support desk.
iv. Service level indicators are measured by testing in development and by monitoring in operations.
v. An SLO is the measure used by the customer to cancel the contract.

- a) i, iii and iv only
- b) i, ii and iv only
- c) ii, iii and v only
- d) ii, iv and v only
basis: concept: §QDO-1.2.2

### Q-ct-qdo-09
type: mcq
objective: QDO-2.1.1 · chapter: 2 · level: K3
stem: A DevOps team wants quality built in from the start, covering products, processes and people. Which set of activities fits all three aspects?

- a) Static testing for products, static testing for processes and static testing for people
- b) A separate test phase after development for all three aspects
- c) Penetration testing for the products, a weekly status meeting for the processes and a team outing for the people involved
- d) Story writing and static testing (products), a quality dashboard (processes), hypothesis-driven development (people)
basis: concept: §QDO-2.1.1

### Q-ct-qdo-10
type: mcq
objective: QDO-2.1.2 · chapter: 2 · level: K2
stem: Which statement describes test automation in DevOps, compared with Agile and sequential development?

- a) In Agile automation focuses mostly on regression tests
- b) In sequential models automation is optional for success
- c) In DevOps automation covers all test levels and types
- d) In sequential models automation is added late in the test phase
basis: concept: §QDO-2.1.2

### Q-ct-qdo-11
type: multi(select 2)
objective: QDO-2.1.3 · chapter: 2 · level: K2
stem: Which TWO are core principles of continuous testing?

- a) Test early and often, from concept through production
- b) Run all tests only at the end of each quarterly release
- c) Leave quality to the dedicated testers so that others can focus on code
- d) Extend testing into production with monitoring and observability
- e) Freeze the test strategy after the first release
basis: concept: §QDO-2.1.3

### Q-ct-qdo-12
type: not-stem
objective: QDO-2.1.4 · chapter: 2 · level: K2
stem: Which of the following is NOT a way in which pull requests support quality?

- a) They act as a quality gate before code merges into the main branch
- b) They improve traceability through a clear history of changes and decisions
- c) They keep changes small, which limits risk
- d) They remove the need for automated tests in the pipeline
basis: concept: §QDO-2.1.4

### Q-ct-qdo-13
type: mcq
objective: QDO-2.2.1 · chapter: 2 · level: K2
stem: In continuous discovery, the team describes example scenarios of each user story together before coding and agrees the acceptance criteria. Which activity is this?

- a) Discover, which tests assumptions with users through interviews and prototypes
- b) Plan, which slices features into stories and agrees the priorities
- c) Release, which informs users and tests the feature in a canary release
- d) Understand, which describes examples with test-first approaches such as ATDD or BDD
basis: concept: §QDO-2.2.1

### Q-ct-qdo-14
type: mcq
objective: QDO-2.2.2 · chapter: 2 · level: K2
stem: After the build broke, a team kept merging and fixed it a week later. Which CI practice did it violate?

- a) Merging small changes into the main branch frequently
- b) Fixing a broken build immediately, possibly by rolling back
- c) Running an automated build with tests on every merge
- d) Keeping all code in one shared repository
basis: concept: §QDO-2.2.2

### Q-ct-qdo-15
type: mcq
objective: QDO-2.2.3 · chapter: 2 · level: K2
stem: Software is always in a deployable state and, after tests and a readiness assessment, a person decides to deploy it to production. Which practice is this?

- a) Continuous deployment: always deployable, and every passing change is released automatically
- b) Release on demand: a person triggers the release of a build that is checked afterwards
- c) Continuous delivery: always deployable, and a person triggers the release
- d) Continuous integration: changes are merged and built often, and a person tests and releases them
basis: concept: §QDO-2.2.3

### Q-ct-qdo-16
type: matching
objective: QDO-2.2.4 · chapter: 2 · level: K2
stem: Match the practices (1-4) with their descriptions (A-D).

1. Dark launch
2. Blue-green deployment
3. Canary release
4. A/B testing

A. Two identical environments are swapped after the new version passes its tests
B. Variants are shown to different user segments and compared by metrics
C. A small subset of users sees the change first and the rollout widens later
D. The feature runs in production without being exposed to users

- a) 1-D, 2-A, 3-C, 4-B
- b) 1-D, 2-C, 3-A, 4-B
- c) 1-A, 2-D, 3-C, 4-B
- d) 1-D, 2-A, 3-B, 4-C
basis: concept: §QDO-2.2.4

### Q-ct-qdo-17
type: mcq
objective: QDO-2.2.6 · chapter: 2 · level: K3
stem: A team has an empty pipeline in which every stage only prints its name and the quality gates trigger the next stage. Which of the six implementation steps is complete?

- a) Automating the commit stage with static analysis and unit tests
- b) Automating the acceptance stage with tests of each type
- c) Modelling the value stream and creating a walking skeleton
- d) Automating the release with a fast rollback and an audit trail
basis: concept: §QDO-2.2.6

### Q-ct-qdo-18
type: mcq
objective: QDO-3.1.1 · chapter: 3 · level: K2
stem: Which statement describes the single source of truth architecture?

- a) Build outputs, test results and reports are all stored in one artifact management system
- b) Logs, metrics and traces are all stored in one observability system
- c) Requirements, tickets and documents are all stored in one information management system
- d) Pipeline definitions, test cases and automation code are all stored in one version control system
basis: concept: §QDO-3.1.1

### Q-ct-qdo-19
type: mcq
objective: QDO-3.1.2 · chapter: 3 · level: K2
stem: A requirement changes. Which benefit does automated traceability between the test basis and testware give the team?

- a) Impact analysis: it shows which stories, code and tests the change affects
- b) Test selection: it picks the tests for a change from historical failure data
- c) Flaky detection: it finds tests whose results change without code changes
- d) Coverage reporting: it shows the share of code that the suite executes
basis: concept: §QDO-3.1.2

### Q-ct-qdo-20
type: mcq
objective: QDO-3.1.3 · chapter: 3 · level: K3
stem: In a quality report, 45 of the 50 pipeline builds in a week were successful. Which KPI value does the report show for the build success rate?

- a) 10%
- b) 90%
- c) 45%
- d) 80%
basis: concept: §QDO-3.1.3

### Q-ct-qdo-21
type: matching
objective: QDO-3.1.4 · chapter: 3 · level: K2
stem: Match the test data practices (1-4) with their descriptions (A-D).

1. Synthetic data creation
2. Test data cloning
3. Test data subsetting
4. Test data masking

A. Select a smaller representative part of production data and keep the references between items
B. Hide or modify personally identifiable information so the data is anonymous
C. Copy existing data to obtain high volumes for load and performance testing
D. Generate artificial data from formatting rules or structure analysis without using production data

- a) 1-D, 2-C, 3-A, 4-B
- b) 1-C, 2-D, 3-A, 4-B
- c) 1-D, 2-C, 3-B, 4-A
- d) 1-D, 2-A, 3-C, 4-B
basis: concept: §QDO-3.1.4

### Q-ct-qdo-22
type: mcq
objective: QDO-3.1.5 · chapter: 3 · level: K2
stem: A team analyses the results of the last hundred pipeline runs and spots a recurring pattern in when and where tests fail. Which benefit of statistical analysis is this?

- a) Predicting defect-prone areas from past failures
- b) Ordering the tests so that failures appear earlier
- c) Detecting trends and patterns in the stored results
- d) Estimating the effort of the next release from past runs
basis: concept: §QDO-3.1.5

### Q-ct-qdo-23
type: roman
objective: QDO-3.1.6 · chapter: 3 · level: K2
stem: Which statements about standardised, controlled and automated test environments are correct?

i. They give reliable and reproducible test results.
ii. They are right-sized, which avoids over-provisioning and under-provisioning.
iii. Infrastructure as code gives replicable environments that help remove the wall of confusion.
iv. They always need to be created by hand to be controlled.
v. They cannot be replicated in the cloud.

- a) i, iii and iv only
- b) ii, iii and v only
- c) ii, iv and v only
- d) i, ii and iii only
basis: concept: §QDO-3.1.6

### Q-ct-qdo-24
type: mcq
objective: QDO-3.2.1 · chapter: 3 · level: K2
stem: Running every regression test on every commit would take too long and waste energy. What does the syllabus suggest?

- a) Keep suites of different coverage and select tests by risk, tags and features
- b) Run the tests in parallel on many agents
- c) Subset the test data to shorten the runs
- d) Use self-healing locators to keep the tests stable
basis: concept: §QDO-3.2.1

### Q-ct-qdo-25
type: mcq
objective: QDO-3.2.2 · chapter: 3 · level: K3
stem: A team introduces contract testing between a provider and its consumers. In which order should it proceed?

- a) Define the contract, version the contracts, write the tests, run them in the pipeline
- b) Define the contract, write the tests, run them in the pipeline, version the contracts
- c) Define the contract, run the tests in the pipeline, write the tests, version the contracts
- d) Write the tests, define the contract, version the contracts, run them in the pipeline
basis: concept: §QDO-3.2.2

### Q-ct-qdo-26
type: mcq
objective: QDO-3.2.3 · chapter: 3 · level: K2
stem: Which statement about test automation in sequential development models is correct?

- a) Automation is a core enabler at every stage from commit to release
- b) Automation is mostly added late, in the test phase
- c) Automation concentrates on unit tests written in each iteration
- d) Automation is replaced by monitoring of production
basis: concept: §QDO-3.2.3

### Q-ct-qdo-27
type: mcq
objective: QDO-3.3.1 · chapter: 3 · level: K2
stem: Which task suits manual testing in a heavily automated DevOps team?

- a) Checking a build for known vulnerabilities in its components
- b) Running the contract tests between provider and consumers
- c) Exploring a new feature to learn about its usability and risks
- d) Verifying that a deployment can be rolled back within the limit
basis: concept: §QDO-3.3.1

### Q-ct-qdo-28
type: multi(select 2)
objective: QDO-3.3.2 · chapter: 3 · level: K2
stem: Which TWO statements describe exploratory testing within a CI/CD pipeline?

- a) Exploratory tests are always executed automatically by the pipeline
- b) Exploratory sessions can be triggered from the pipeline, for example after unexpected automated results
- c) Exploratory results are kept outside the pipeline so that quality gates ignore them
- d) Results are registered in the pipeline so that quality gates and reports include them
- e) Exploratory testing may not take place in production
basis: concept: §QDO-3.3.2

### Q-ct-qdo-29
type: mcq
objective: QDO-3.3.3 · chapter: 3 · level: K2
stem: A company wants quick feedback from many personas and device combinations after a canary release. Which approach supports this culture of feedback?

- a) Crowd testing with test charters, breadth first
- b) A quality hunt in which only the DevOps team members compete
- c) Contract testing between the provider and its consumers
- d) A single manual test run by the product owner
basis: concept: §QDO-3.3.3

### Q-ct-qdo-30
type: mcq
objective: QDO-3.3.4 · chapter: 3 · level: K3
stem: A team of twelve wants a quality hunting event. Which design follows the syllabus?

- a) Four small teams compete in a time box to report the highest number of defects
- b) One large team explores together in a time box and a facilitator ranks the findings
- c) Four small teams compete over a sprint to automate the most tests
- d) Four small teams compete in a time box to give the most valuable assessment of the quality
basis: concept: §QDO-3.3.4

### Q-ct-qdo-31
type: mcq
objective: QDO-4.1.1 · chapter: 4 · level: K1
stem: Which tool category provides capabilities such as fault injection, resilience testing and fault tolerance validation?

- a) Chaos engineering and fault injection
- b) Monitoring and observability
- c) Security and vulnerability scanning
- d) Performance and load testing
basis: concept: §QDO-4.1.1

### Q-ct-qdo-32
type: not-stem
objective: QDO-4.1.2 · chapter: 4 · level: K2
stem: Which of the following is NOT a typical tool for supporting QA and testing in the coding and integration phases?

- a) A tool that provisions the production network hardware by hand
- b) A static analysis tool that enforces the coding standards of the team
- c) A dependency scanning tool that finds outdated packages
- d) A unit testing tool that gives developers fast feedback
basis: concept: §QDO-4.1.2

### Q-ct-qdo-33
type: mcq
objective: QDO-4.2.1 · chapter: 4 · level: K1
stem: Which of the following is a non-testing activity within a CI/CD pipeline?

- a) Managing dependency versions and build artifacts
- b) Scanning the dependencies for known vulnerabilities
- c) Checking the code against the coding standards
- d) Watching production for errors after the release
basis: concept: §QDO-4.2.1

### Q-ct-qdo-34
type: mcq
objective: QDO-4.2.2 · chapter: 4 · level: K2
stem: Which release strategy combines elements of canary releases and phased rollouts to release incrementally to targeted users or regions?

- a) Canary release: a small set of users first, then everyone
- b) Progressive delivery: canary and phased rollouts combined, by user group or region
- c) Phased rollout: all users reached in planned stages over time
- d) Ring deployment: stages of users from internal to external rings
basis: concept: §QDO-4.2.2

### Q-ct-qdo-35
type: roman
objective: QDO-4.2.3 · chapter: 4 · level: K2
stem: Which statements about infrastructure as code (IaC) are correct?

i. IaC manages infrastructure through machine-readable definition files.
ii. Idempotency means a script gives the same result however often it is applied.
iii. The declarative approach lists the exact steps to reach a state.
iv. IaC supports environment parity between development, test and production.
v. Teams edit the target environment directly to stay in sync.

- a) i, iii and v only
- b) ii, iii and iv only
- c) i, ii and iv only
- d) i, iv and v only
basis: concept: §QDO-4.2.3

### Q-ct-qdo-36
type: mcq
objective: QDO-4.2.4 · chapter: 4 · level: K1
stem: Which type of feature toggle supports A/B testing by exposing different features to user segments?

- a) Release toggle
- b) Operational toggle
- c) Permission toggle
- d) Experiment toggle
basis: KB#2081

### Q-ct-qdo-37
type: mcq
objective: QDO-4.2.5 · chapter: 4 · level: K1
stem: Which branching strategy pushes every change directly to the main branch after the commit stage and requires mature test automation?

- a) Feature branching: each feature merged to main when complete after review
- b) Release branching: stabilisation on a branch per release before merging to main
- c) Gitflow: changes collected on a develop branch and merged to main at release
- d) Trunk-based development: short-lived changes merged to main after the commit stage
basis: concept: §QDO-4.2.5

### Q-ct-qdo-38
type: mcq
objective: QDO-4.2.6 · chapter: 4 · level: K1
stem: A team injects failures into production-like systems on purpose to build confidence in their resilience. What is this called?

- a) Contract testing
- b) Blue-green deployment
- c) Chaos engineering
- d) Static analysis
basis: concept: §QDO-4.2.6

### Q-ct-qdo-39
type: mcq
objective: QDO-4.2.7 · chapter: 4 · level: K1
stem: Which statement describes telemetry correctly?

- a) Collecting data from systems in use, such as logs, metrics and traces
- b) Analysing the collected data to explain unknown behaviour of a system
- c) Watching known metrics against thresholds and raising alerts
- d) Replaying production traffic against a test environment
basis: concept: §QDO-4.2.7

### Q-ct-qdo-40
type: mcq
objective: QDO-4.2.8 · chapter: 4 · level: K1
stem: When a vulnerability is detected in a component listed in the software bill of materials, what happens in the CI/CD pipeline?

- a) The security gate warns and the pipeline continues with a flagged release
- b) The security gate fails and the pipeline stops before deployment
- c) The security gate passes now and checks again at the next release
- d) The security gate triggers a rollback of the last production deployment
basis: concept: §QDO-4.2.8

