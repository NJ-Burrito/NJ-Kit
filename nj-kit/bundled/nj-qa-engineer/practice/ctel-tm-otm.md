# CTEL-TM-OTM practice bank

The 14 multiple-choice items of the Part 2 exam (Q-ctel-tm-otm-01 to Q-ctel-tm-otm-14) and 3 scenario essays (Q-ctel-tm-otm-15 to Q-ctel-tm-otm-17). The multiple-choice split follows the exam table (KB entry 637): 12 mandatory items with the question counts per objective, and two items from the selectable objectives; objectives at K5 and K6 are examined only in essays (KB entry 632), so the essays carry them. Each item tests one objective. All items are original, not taken from any ISTQB paper; the official sample exam (link only) remains the readiness test. The key, the reasons and the essay rubrics are in practice/ctel-tm-otm.key.md.

### Q-ctel-tm-otm-01
type: mcq
objective: OTM-4.2.1 · chapter: 4 · level: K3
stem: A contract says the vendor develops and unit-tests a booking module, and the insurer’s team performs integration, system and acceptance testing. Which statement describes the testing responsibilities in this third-party relationship?

- a) The vendor delivers a finished product, tested at all levels, which the recipient only accepts against agreed criteria
- b) The vendor develops a portion and unit-tests it; the recipient integrates it and runs the later test levels
- c) The recipient develops the module and the vendor runs system and acceptance testing under the recipient’s strategy
- d) Both parties test at every level, the vendor from its own plan and the recipient from the agreed test strategy
basis: concept: §OTM-4.2.1

### Q-ctel-tm-otm-02
type: mcq
objective: OTM-4.3.1 · chapter: 4 · level: K4
stem: A vendor in another time zone builds a module for you. Which set of SLA items is suitable?

- a) Severity 1 fix within one hour at any time, questions answered within the hour, support round the clock
- b) Severity 1 fix within a week, questions answered in one day, support only during the vendor’s own office hours
- c) Severity 1 and 2 fixes within a week, questions answered by e-mail, support through a monthly status review
- d) Severity 1 fix or workaround in one working day, questions answered in one day, support in the overlap of both time zones
basis: concept: §OTM-4.3.1

### Q-ctel-tm-otm-03
type: mcq
objective: OTM-4.5.1 · chapter: 4 · level: K4
stem: The vendor delivers a component that is developed but has no unit-test evidence. What should the internal team do?

- a) Run a smoke test, then accept the component into integration and leave unit testing to the vendor
- b) Rely on the vendor’s statement and run acceptance tests
- c) Assume no unit testing, plan fuller integration and system tests, track the cost
- d) Return the component and pause the plan
basis: concept: §OTM-4.5.1

### Q-ctel-tm-otm-04
type: roman
objective: OTM-4.5.1 · chapter: 4 · level: K4
stem: Which statements about the level of testing for third-party deliveries are true?

i. A developed and tested product needs acceptance testing against pre-defined criteria.
ii. A developed and unit-tested product needs a review of its coverage metrics before acceptance into integration.
iii. A developed but untested product can go straight to acceptance.
iv. If the third party does all testing of your product, the strategy and approach must be agreed with it.
v. Metrics gathered now can support giving the Test Manager authority to accept or reject in future contracts.

- a) ii, iii, iv and v only
- b) i, ii, iv and v only
- c) i, iii, iv and v only
- d) i, ii, iii and v only
basis: concept: §OTM-4.5.1

### Q-ctel-tm-otm-05
type: mcq
objective: OTM-6.3.1 · chapter: 6 · level: K4
stem: In a risk assessment workshop for test-related project risks, which outputs complete the workshop?

- a) Product quality risks with likelihood and impact scores, to order the tests
- b) Project issues that have already occurred, with causes and owners
- c) Risks passed to the vendor by contract, with their penalty clauses
- d) Test-related project risks with owners, mitigations, triggers and a reporting route
basis: concept: §OTM-6.3.1

### Q-ctel-tm-otm-06
type: mcq
objective: OTM-7.2.1 · chapter: 7 · level: K4
stem: You must control system testing of a retail release. Which set of metrics is the most effective?

- a) Requirements coverage, review findings, inspection effort, specification size
- b) Customer satisfaction, production incidents, repair time, ticket volume
- c) Execution progress against plan, defect trend, risk coverage, blocked cases
- d) Unit statement coverage, build failures, code churn, static analysis warnings
basis: concept: §OTM-7.2.1

### Q-ctel-tm-otm-07
type: multi(select 2)
objective: OTM-7.2.1 · chapter: 7 · level: K4
stem: Which TWO metrics most directly control the progress of a system test level?

- a) Cases executed per week against the plan
- b) Lines of code per developer
- c) Defects opened and closed per week
- d) Number of meetings held
- e) Size of the requirements document
basis: concept: §OTM-7.2.1

### Q-ctel-tm-otm-08
type: matching
objective: OTM-7.4.2 · chapter: 7 · level: K4
stem: Match the audience (1-4) with the weekly test report level and media (A-D).

1. A sponsor who reads only summaries
2. Developers who fix the defects
3. A vendor working in the shared tracker
4. A small team sitting in one room

A. An executive dashboard with a short weekly meeting
B. The detailed defect report
C. The shared tracker view
D. A board review at the team's stand-up

- a) 1-A, 2-B, 3-C, 4-D
- b) 1-B, 2-A, 3-C, 4-D
- c) 1-A, 2-B, 3-D, 4-C
- d) 1-C, 2-B, 3-A, 4-D
basis: concept: §OTM-7.4.2

### Q-ctel-tm-otm-09
type: mcq
objective: OTM-7.5.2 · chapter: 7 · level: K4
stem: A dashboard at week seven of ten shows more tests executed than planned, a pass rate far above expectation, no open critical defects and defect discovery collapsing while a fifth of the tests are unexecuted. What is the best reading?

- a) Quality improved, so cut the remaining test effort in the weeks left before the planned release
- b) The pass rate may flatter quality; check the selection and the risks of the unexecuted tests
- c) The exit criteria are met; report green
- d) The environment is unstable; extend the schedule by two weeks
basis: concept: §OTM-7.5.2

### Q-ctel-tm-otm-10
type: multi(select 2)
objective: OTM-7.5.2 · chapter: 7 · level: K4
stem: Which TWO observations should make a Test Manager hesitate before reporting green?

- a) The pass rate is far above the expected rate
- b) All environments are available
- c) Defect discovery fell sharply while many high-risk tests are unexecuted
- d) Reports are validated before they are sent
- e) Automation covers a large share of the regression tests
basis: concept: §OTM-7.5.2

### Q-ctel-tm-otm-11
type: mcq
objective: OTM-7.6.1 · chapter: 7 · level: K2
stem: Why does a Test Manager need basic quality control techniques such as a Shewhart chart?

- a) Select test cases by statistical sampling instead of risk analysis
- b) Estimate remaining defects from the discovery curves of earlier releases
- c) See whether a measure stays within control limits; investigate signals, not people
- d) Compute the number of testers from the last release’s defect counts
basis: concept: §OTM-7.6.1

### Q-ctel-tm-otm-12
type: not-stem
objective: OTM-8.4.1 · chapter: 8 · level: K4
stem: A competitor launched last week and product wants an early partial release. Which of the following is NOT an appropriate influence on testing?

- a) Dropping the exit criteria for the payment module because the date is fixed
- b) Relaxing exit criteria for low-risk modules with the project team’s documented approval
- c) Adding upgrade-path tests because several versions will be in the field
- d) Preparing a rollback plan and reporting residual risk before the decision
basis: concept: §OTM-8.4.1

### Q-ctel-tm-otm-13
type: not-stem
objective: OTM-4.4.1 · chapter: 4 · level: K2
stem: Which of the following is NOT a suitable communication strategy for an offshore development team?

- a) Exchanging information only by unscheduled messages, with no agreed language
- b) Weekly detailed status reports from the vendor and daily defect reports from the test team
- c) Standard defect tools with published severity and priority schemes shared by both sides
- d) Meeting times that are set across time zones and holidays, with an agreed written language
basis: concept: §OTM-4.4.1

### Q-ctel-tm-otm-14
type: mcq
objective: OTM-9.2.1 · chapter: 9 · level: K2
stem: Why does a Test Manager track effectiveness, efficiency and satisfaction metrics?

- a) Justify the budget by test cases run per tester
- b) Decide promotions from defects found per hour
- c) Check weekly progress against the test plan and escalate any deviation to the project manager
- d) Find improvement opportunities and monitor improvement efforts
basis: concept: §OTM-9.2.1

### Q-ctel-tm-otm-15
type: essay
objective: OTM-6.2.4 · chapter: 6 · level: K5
stem: Scenario. A bank’s mobile app project has a test plan of 870 hours for a release in 10 weeks with 4 testers. In week 5 the business asks for a new “instant transfer” function of 15 function points and, separately, moves the release date forward by 2 weeks. Your estimating model: 2 test cases per function point, 1.0 hour to design a case, 0.5 hour per run with 2 runs per case, 1.5 defects per function point at 1.5 hours each, and 12 existing cases affected by the change that must be re-run twice at 0.5 hour. Evaluate the impact of the two changes on the test estimate and the plan, and write the options for the steering committee.

basis: concept: §OTM-6.2.4

### Q-ctel-tm-otm-16
type: essay
objective: OTM-7.3.1 · chapter: 7 · level: K6
stem: Scenario. You manage system testing of a 10-week insurance release with 12 testers, a development lead, a vendor and a project manager. Executives complain that they get either nothing or too much. Create the internal test results report set for the team, development and project management: name each report, its audience, frequency, owner, data source and the main metrics, and say how you validate the data before it is distributed.

basis: concept: §OTM-7.3.1

### Q-ctel-tm-otm-17
type: essay
objective: OTM-6.2.3 · chapter: 6 · level: K5
stem: Scenario. Week 8 of a 12-week execution phase on a retail platform. Plan: 66 percent of 300 cases executed (198) and 160 defects found. Actual: 150 cases executed and 230 defects found; the environment was down for 30 hours; 20 cases are blocked; 40 defects await fixes for more than a week. The sponsor asks whether the release date is safe. Evaluate the current conditions as part of test control, identify the deviations, propose effective measures and say what you report.

basis: concept: §OTM-6.2.3
