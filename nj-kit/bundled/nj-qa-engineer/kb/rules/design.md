# Rule pack: design (test design)

### R-DESIGN-001 · Name the coverage item of every test case
**Rule:** Write down the coverage item (partition, boundary value, decision-table column or state transition) that each test case covers, next to the test case.
**When:** Designing or reviewing any black-box test case.
**Because:** #976, #977, #978, #979
**Strength:** binding
**Decay:** evergreen
**Tags:** test-design, coverage, traceability, ctfl

### R-DESIGN-002 · Test the invalid partitions
**Rule:** List the invalid partitions for every input and exercise each one at least once, because coverage counts invalid partitions as well as valid ones.
**When:** Applying equivalence partitioning to an input field, parameter or API field.
**Because:** #976
**Strength:** binding
**Decay:** evergreen
**Tags:** test-design, equivalence-partitioning, ctfl

### R-DESIGN-003 · Say which boundary variant you used
**Rule:** Record whether you used 2-value or 3-value boundary value analysis, because each gives a different set of coverage items.
**When:** Applying boundary value analysis to an ordered partition such as numbers, dates or lengths.
**Because:** #977
**Strength:** binding
**Decay:** evergreen
**Tags:** test-design, boundary-value-analysis, ctfl

### R-DESIGN-004 · Use a decision table for combined conditions
**Rule:** When behaviour depends on a combination of conditions, build a decision table and cover every feasible column.
**When:** Requirements contain several conditions that together decide the outcome (discounts, eligibility, permissions).
**Because:** #978
**Strength:** binding
**Decay:** evergreen
**Tags:** test-design, decision-table, ctfl

### R-DESIGN-005 · State the transition coverage level
**Rule:** For stateful behaviour, state whether you cover all states, all valid transitions or all transitions, and attempt invalid transitions (one per test case) only at the all-transitions level.
**When:** Designing tests for a workflow, an order status, a login lockout or any state machine.
**Because:** #979
**Strength:** binding
**Decay:** evergreen
**Tags:** test-design, state-transition, ctfl

### R-DESIGN-006 · Do not read 100 percent statement coverage as fully tested
**Rule:** Report branch coverage for decision logic and never present statement coverage alone as proof of thorough testing, because 100 percent branch coverage implies 100 percent statement coverage but not the reverse.
**When:** Reading or reporting a code coverage figure.
**Because:** #980
**Strength:** binding
**Decay:** evergreen
**Tags:** coverage, white-box, reporting, ctfl

### R-DESIGN-007 · Charter, timebox, debrief
**Rule:** Run exploratory testing as time-boxed sessions with a written charter (mission, objectives, scope) and finish each one with a debrief.
**When:** Planning or running any exploratory testing.
**Because:** #981, #1034
**Strength:** binding
**Decay:** evergreen
**Tags:** exploratory, charter, session-based, agile

### R-DESIGN-008 · Add experience-based tests from defect history
**Rule:** Complement specification-based tests with error guessing and checklists built from past failures, and update the checklists from defect analysis.
**When:** After the specification-based tests are designed, or when a defect escapes to a later phase.
**Because:** #982, #983
**Strength:** advisory
**Decay:** evergreen
**Tags:** error-guessing, checklist, experience-based, ctfl

### R-DESIGN-009 · Aim extra effort at defect clusters
**Rule:** Spend extra test effort on the components where defects have clustered, and move the focus when the clusters move.
**When:** Prioritising test effort within a release or a regression suite.
**Because:** #973
**Strength:** advisory
**Decay:** evergreen
**Tags:** risk-based, defect-clustering, prioritisation, ctfl

### R-DESIGN-010 · Keep traceability from basis to defect
**Rule:** Maintain traceability between test basis, test conditions, test cases, results and defects so that coverage and the impact of a change can be evaluated.
**When:** Writing test cases, changing a requirement, or preparing an audit or a coverage report.
**Because:** #975
**Strength:** advisory
**Decay:** evergreen
**Tags:** traceability, coverage, impact-analysis, ctfl

### R-DESIGN-011 · Write acceptance criteria that can be tested
**Rule:** Write acceptance criteria as scenarios (Given/When/Then) or as rules (checklist or input-output table) before the story is built, and derive the acceptance tests from them.
**When:** Refining a user story or reviewing one for Definition of Ready.
**Because:** #998, #999
**Strength:** binding
**Decay:** evergreen
**Tags:** acceptance-criteria, bdd, atdd, agile

### R-DESIGN-012 · Review the specification before code exists
**Rule:** Review requirements and designs from a tester's point of view and run static analysis before dynamic tests, because static testing finds defects early and some that dynamic testing cannot.
**When:** A requirement, design or code change enters the team before implementation or test execution.
**Because:** #1003, #1004, #1005
**Strength:** advisory
**Decay:** evergreen
**Tags:** shift-left, static-testing, review, ctfl
