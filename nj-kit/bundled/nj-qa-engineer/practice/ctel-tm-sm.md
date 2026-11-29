# CTEL-TM-SM practice bank

The 14 multiple-choice items of the Part 1 exam (Q-ctel-tm-sm-01 to Q-ctel-tm-sm-14) and 3 scenario essays (Q-ctel-tm-sm-15 to Q-ctel-tm-sm-17). The multiple-choice split follows the exam table (KB entries 493 and 495): 13 mandatory items with the question counts per objective, and one item from the selectable pair; objectives at K6 are examined only in essays (KB entry 468), so the essays carry them. Each item tests one objective. All items are original, not taken from any ISTQB paper; the official sample exam (link only) remains the readiness test. The key, the reasons and the essay rubrics are in practice/ctel-tm-sm.key.md.

### Q-ctel-tm-sm-01
type: mcq
objective: SM-2.2.1 · chapter: 2 · level: K4
stem: A bank’s compliance office audits each quarterly release, and its quality goal is “every change traceable to an approved requirement”. Which test mission fits this goal and this release rhythm?

- a) Inform the product director about customer-visible quality and readiness before each two-week release
- b) Reduce fixing cost by finding defects in the earliest phase of every project they could appear in
- c) Show the compliance office, before each quarterly release, that every approved requirement was tested
- d) Confirm to the auditors that the team follows its documented test process in every sprint
basis: concept: §SM-2.2.1

### Q-ctel-tm-sm-02
type: not-stem
objective: SM-2.2.1 · chapter: 2 · level: K4
stem: A test team has 40 person-days for six two-week sprints. One full regression run costs 12 person-days, and checking the changed services in one sprint costs 2 person-days. The regulator’s date cannot move. Which proposal does NOT fit within the budget?

- a) One full regression run, plus a check of the changed services in every sprint
- b) Two full regression runs, plus a check of the changed services in every second sprint
- c) Three full regression runs, and no separate check of the changed services
- d) Three full regression runs, plus a check of the changed services in every sprint
basis: concept: §SM-2.2.1

### Q-ctel-tm-sm-03
type: mcq
objective: SM-2.2.3 · chapter: 2 · level: K3
stem: A policy objective reads: “Before every weekly release, tell the product owner whether the regression risk is acceptable.” Which set has one effectiveness, one efficiency and one satisfaction metric that fit this objective?

- a) Critical defects found in test per release; cost per defect found in test against a production defect; developers’ rating of how helpful the defect reports were
- b) Share of risk items covered by regression tests; person-hours per regression run; product owner’s rating of how helpful the regression summary was
- c) Share of requirements covered by at least one test; test cases written per tester-day; testers’ rating of how helpful their tool is
- d) Escaped defects per quarter; share of tests that are automated; managers’ rating of how helpful the quarterly dashboard was
basis: concept: §SM-2.2.3

### Q-ctel-tm-sm-04
type: roman
objective: SM-2.2.3 · chapter: 2 · level: K3
stem: A team defines metrics for its policy objective “release only when the quality is known”. Which statements classify them correctly?

i. Share of critical defects found before release: effectiveness.
ii. Hours spent preparing the weekly status report: efficiency.
iii. Release board’s rating of how helpful the weekly status report was: satisfaction.
iv. Hours spent preparing the weekly status report: satisfaction.
v. Share of critical defects found before release: efficiency.

- a) i, ii and iii only
- b) i, ii and iv only
- c) ii, iii and v only
- d) i, iv and v only
basis: concept: §SM-2.2.3

### Q-ctel-tm-sm-05
type: mcq
objective: SM-2.3.1 · chapter: 2 · level: K4
stem: A small team of experienced testers must test a product with poor and changing documentation. Which strategy blend is most likely to succeed?

- a) Reactive exploratory testing combined with a risk-based analytical layer
- b) Methodical checklist testing combined with a requirements-based analytical layer
- c) Model-based testing from an operational profile combined with a regression layer
- d) Standard-compliant process testing combined with a model-based layer of tests
basis: concept: §SM-2.3.1

### Q-ctel-tm-sm-06
type: matching
objective: SM-2.3.1 · chapter: 2 · level: K4
stem: Match the situation (1-4) with the most suitable strategy (A-D).

1. Stable, documented requirements that must be covered and traced
2. Stakeholders know exactly what should be covered
3. Frequent releases with high regression risk
4. A regulator prescribes a process

A. Process- or standard-compliant
B. Analytical
C. Consultative
D. Regression-averse or automation

- a) 1-C, 2-B, 3-D, 4-A
- b) 1-B, 2-C, 3-A, 4-D
- c) 1-D, 2-C, 3-B, 4-A
- d) 1-B, 2-C, 3-D, 4-A
basis: concept: §SM-2.3.1

### Q-ctel-tm-sm-07
type: mcq
objective: SM-2.3.2 · chapter: 2 · level: K4
stem: A team has used the same methodical checklist for years. A new payment provider is released with a severe defect that no checklist item mentions. What is the most likely cause?

- a) The testers who ran the tests lacked knowledge of the payment domain
- b) The stakeholders who were consulted disagreed on what to test
- c) The process standard was applied to a problem it does not fit
- d) The basis for the test conditions was not kept current as the product changed
basis: concept: §SM-2.3.2

### Q-ctel-tm-sm-08
type: multi(select 2)
objective: SM-2.3.2 · chapter: 2 · level: K4
stem: A requirements-based strategy missed many defects after the business changed its priorities during the project. Which TWO causes are likely?

- a) The team automated too much regression
- b) The test team had too much budget
- c) Unmanaged change to the requirement documents
- d) Unengaged stakeholders who did not update their input
- e) The testers used too many exploratory sessions
basis: concept: §SM-2.3.2

### Q-ctel-tm-sm-09
type: mcq
objective: SM-5.7.2 · chapter: 5 · level: K4
stem: Engineering proposes to make “Component” a mandatory field in the shared defect tracker. Defects imported nightly from the vendor’s tool have no component, and the support dashboard filters by component. What is the best analysis result?

- a) Accept, with imports paused until the vendor adds the field, a one-off migration of old defects and a notice to engineering
- b) Accept, with a default component for imports, updated dashboard filters and a notice to all users
- c) Accept for engineering only, with a separate project for imported defects, new filters and a notice to the vendor
- d) Reject it, keep the field optional, add a report of defects without a component and a notice to project managers
basis: concept: §SM-5.7.2

### Q-ctel-tm-sm-10
type: mcq
objective: SM-6.4.1 · chapter: 6 · level: K4
stem: A separate software quality assurance team exists. The test team and the SQA team both collect defect data, but with different severity schemes. What should the Test Manager do?

- a) Adopt the SQA team’s scheme and ask the test team to convert its data
- b) Keep both schemes and publish both sets of figures side by side
- c) Compare processes and metrics with the SQA manager and agree one severity scheme
- d) Ask the project manager to choose one scheme for this project and report only that one
basis: concept: §SM-6.4.1

### Q-ctel-tm-sm-11
type: mcq
objective: SM-6.4.1 · chapter: 6 · level: K4
stem: Before a quality programme starts, the CIO says: “Testing is our quality management, so we only need more testing.” Which reply from the Test Manager matches how the syllabus describes quality management?

- a) “Testing is one quality activity; the programme also needs reviews, process standards and management buy-in.”
- b) “Testing is the core; reviews and standards belong to the developers and need no programme.”
- c) “Process maturity replaces most testing; we can shrink the test team once the programme starts.”
- d) “Quality management is the SQA team’s job; the test team stays outside the programme.”
basis: concept: §SM-6.4.1

### Q-ctel-tm-sm-12
type: mcq
objective: SM-8.2.2 · chapter: 8 · level: K2
stem: In a Scrum team the testers join the daily meeting, estimate stories with the developers and help write the automated checks inside the sprint. Which agile concept does this describe?

- a) Continuous integration, which runs the automated tests on every commit
- b) Whole-team ownership of quality, with testers working inside the team
- c) Short feedback loops, where each iteration delivers a working increment
- d) Exploratory charters, which replace all planned test design in each sprint
basis: concept: §SM-8.2.2

### Q-ctel-tm-sm-13
type: mcq
objective: SM-8.2.2 · chapter: 8 · level: K2
stem: A company moves from one waterfall project with a master test plan to six Scrum teams. The Test Manager asks how her role is likely to change. Which answer is consistent with the syllabus?

- a) The role becomes owner of one shared automation code base that all six teams must use
- b) The role merges with the development lead, who also writes each team’s test strategy
- c) The role may reform into Scrum Master, Product Owner or quality coach in a team
- d) The role stays a central office that assigns testers to the teams each sprint
basis: concept: §SM-8.2.2

### Q-ctel-tm-sm-14
type: mcq
objective: SM-4.6.1 · chapter: 4 · level: K2
stem: Before the project starts, which item must be resolved when merging test strategies with a third-party test organization?

- a) Which test environment hardware each side will buy
- b) Which organization’s staff receive the other’s training
- c) Which organization’s test cases are rewritten in the other’s notation
- d) Which defect tool, metrics and reporting frequency both organizations use
basis: concept: §SM-4.6.1

### Q-ctel-tm-sm-15
type: essay
objective: SM-2.2.2 · chapter: 2 · level: K6
stem: Scenario. A logistics company releases its parcel-tracking app every two weeks (10 working days). The test policy draft has two objectives: Defect Detection Percentage of at least 95 percent, and zero critical defects in production. A full manual regression takes 7 working days, the team has 3 testers and no automation group, and the tool budget is 20000 a year. Define, describe and evaluate the test objectives, priorities and goals, including their long-term effects on the software, on quality and on the dependencies (organizational, economic and technical), and propose a revised set.

basis: concept: §SM-2.2.2

### Q-ctel-tm-sm-16
type: essay
objective: SM-2.3.3 · chapter: 2 · level: K6
stem: Scenario. A mobile-games studio updates its game with new content every week and sells in-game items through a payment service. It has 8 testers inside 4 feature teams, strong developers, requirements kept as tickets with short acceptance notes, and no regulator. An outsourced vendor tests the localization into 6 languages. A failed release costs in-game revenue within hours. Create the test strategy document for this studio: the important elements, the strategy mix by test level with success factors, the main strategy risks and their mitigation, the metrics, and how the document will be governed.

basis: concept: §SM-2.3.3

### Q-ctel-tm-sm-17
type: essay
objective: SM-2.4.1 · chapter: 2 · level: K6
stem: Scenario. An insurer has one 40-page test strategy for 12 teams, written in 2019 for waterfall projects. Two agile teams ignore it, it has no metrics section, and it demands full scripted test cases while the policy objective is to release every two weeks. The CIO asks you to evaluate the policy and strategy and to improve them in the short term and in the long term. Define and evaluate against practical, complete and consistent, describe your improvements and how you will check that they worked.

basis: concept: §SM-2.4.1
