# CTAL-AT practice bank

A 40-item mock exam for CTAL-AT, the size of the official exam (40 questions, KB entry 74). Its chapters follow the exam table (5 / 5 / 7 / 9 / 12 / 2 questions for chapters 1 to 6, KB entries 1864 to 1869), and so does its K-level split: K2 31, K3 6, K4 3 (the sum of the chapter splits [calc]). Each item tests one objective, and all 31 objectives are covered. The formats are mixed as in the official sample exams: single choice, select two, roman-numeral statements, matching and NOT-stems. All items are original; they are not taken from any ISTQB paper, and the official sample exam (link only, see the page) remains the readiness test. A score on this bank is not a score on the exam; the exam also weights questions by points, which this bank does not. The key and the reasons are in practice/ctal-at.key.md.

## Mock 1

### Q-ctal-at-01
type: mcq
objective: AT-1.1.1 · chapter: 1 · level: K2
stem: A team has just closed an iteration. Which of the following belongs to the testing performed after the iteration rather than during it?

- a) Black-box tests derived from the acceptance criteria of a new story of the sprint, run by the team
- b) Full non-functional testing of the integrated product on a staging environment
- c) A basic usability check of the new screen by the story's tester before the story is closed
- d) A time-boxed exploratory session on a story still in the sprint
basis: concept: §AT-1.1.1

### Q-ctal-at-02
type: mcq
objective: AT-1.2.1 · chapter: 1 · level: K2
stem: A critical checkout journey crosses a shop, a payment provider and a stock service. The pipeline is mature, with canary releases and monitoring, and one end-to-end run takes twenty-five minutes. Which approach follows the syllabus factors for end-to-end testing?

- a) End-to-end tests of every journey on each commit, run in parallel on a dedicated environment
- b) Component tests with service virtualisation, and end-to-end tests only after the release
- c) A few end-to-end tests of the critical journeys, contract tests per interface, and monitoring in production
- d) Manual exploratory sessions on the integrated system, backed by a nightly suite of all journeys
basis: concept: §AT-1.2.1

### Q-ctal-at-03
type: roman
objective: AT-1.3.1 · chapter: 1 · level: K2
stem: Consider these statements about formal and holistic testing.
i. Formal testing offers traceability from tests to defined requirements.
ii. Holistic testing is the stronger choice for producing conformance evidence in regulated contexts.
iii. Holistic testing brings customer, team and organisational perspectives into continuous testing.
iv. Formal testing is the quickest way to get feedback on ideas that are still unclear.
Which statements are correct?

- a) i and iii only
- b) i and ii only
- c) ii and iv only
- d) iii and iv only
basis: concept: §AT-1.3.1

### Q-ctal-at-04
type: matching
objective: AT-1.4.1 · chapter: 1 · level: K2
stem: Match each regression approach (1 to 4) to its description (A to D).
1. Incremental
2. Risk-based
3. Exploratory
4. Collaborative
A. Frequent workshops decide where regression effort goes and where automation is not worth it.
B. An automated subset chosen by the change runs on every commit.
C. Testers keep exploring how features interact, at regular intervals.
D. The whole team walks through the critical flows in a time-boxed bug bash.

- a) 1-B, 2-A, 3-C, 4-D
- b) 1-A, 2-B, 3-D, 4-C
- c) 1-B, 2-C, 3-D, 4-A
- d) 1-C, 2-D, 3-B, 4-A
basis: concept: §AT-1.4.1

### Q-ctal-at-05
type: mcq
objective: AT-1.4.1 · chapter: 1 · level: K2
stem: Automation is still immature in a team. Before each release the whole team spends half a day walking through the critical flows together and logs what looks wrong. Which regression approach is this?

- a) Incremental
- b) DevOps-oriented
- c) Risk-based
- d) Collaborative
basis: concept: §AT-1.4.1

### Q-ctal-at-06
type: mcq
objective: AT-2.1.1 · chapter: 2 · level: K2
stem: A medical-software company must show specialised exploratory and automation skills to its auditors. A five-person start-up wants everybody to cover several roles. Which staffing fits each company according to the syllabus on generalization and specialization?

- a) Medical company: generalists. Start-up: generalists
- b) Medical company: specialists. Start-up: specialists
- c) Medical company: specialists. Start-up: generalists
- d) Medical company: generalists. Start-up: specialists
basis: concept: §AT-2.1.1

### Q-ctal-at-07
type: multi(select 2)
objective: AT-2.1.2 · chapter: 2 · level: K2
stem: Which TWO actions are examples of motivating business representatives to perform test activities?

- a) Asking them to write the automation framework in the team's language
- b) Inviting them to bug bashes and usability sessions
- c) Moving the acceptance criteria to the end of the sprint
- d) Showing dashboards with business metrics such as support cost and feature adoption
- e) Sending their defect reports only to management
basis: concept: §AT-2.1.2

### Q-ctal-at-08
type: mcq
objective: AT-2.1.3 · chapter: 2 · level: K2
stem: Which statement best summarizes how the whole team approach assists the development team?

- a) Testers coach component testing and clarify criteria with examples early, so defects cost less
- b) Testers explain the product risks to the business at each sprint review
- c) Testers train the support team on the new features before the release
- d) Testers help the product owner write the acceptance criteria for the backlog
basis: concept: §AT-2.1.3

### Q-ctal-at-09
type: not-stem
objective: AT-2.2.1 · chapter: 2 · level: K2
stem: Which of the following is NOT a rule for using tissue testers?

- a) Do not explain too much to them about the design, so that their view stays fresh
- b) Expect the feedback to differ from person to person, as it depends on the individual
- c) Reuse the same tissue tester for every release to build their product knowledge
- d) Use them as a complement to structured testing
basis: concept: §AT-2.2.1

### Q-ctal-at-10
type: mcq
objective: AT-2.1.1 · chapter: 2 · level: K2
stem: A team of generalists lost the only person who knew the automation framework, and nobody can repair it. Which point about generalization and specialization does this show?

- a) Mob testing spreads knowledge of the product across the whole group
- b) T-shaped testers combine depth in one area with breadth in others
- c) Generalists can step in for a colleague who is absent
- d) Deep skills such as automation can be lost when all are generalists, so specialists remain needed
basis: concept: §AT-2.1.1

### Q-ctal-at-11
type: mcq
objective: AT-3.1.1 · chapter: 3 · level: K2
stem: Which activity belongs to release planning rather than to iteration planning?

- a) Refining the acceptance criteria of the stories in the coming sprint together with the business
- b) Confirming that environments and test data are stable from the first day of the coming sprint onward
- c) Choosing the test types, levels and techniques for each story of the coming sprint
- d) Outlining a strategy that covers functional and non-functional testing and the regression plan of the release
basis: concept: §AT-3.1.1

### Q-ctal-at-12
type: mcq
objective: AT-3.1.2 · chapter: 3 · level: K4
stem: An early-stage game start-up ships a changed product every day. It has CI and test doubles, no regulator, and a fast-changing product. Which outline of a project test strategy with the testing quadrants is most consistent with these context factors?

- a) Documented quadrant 2 acceptance tests traced to requirements, plus a manual quadrant 3 sign-off per release
- b) Automated quadrant 1 and 4 checks in the pipeline, plus exploratory quadrant 3 sessions per feature
- c) Quadrant 1 unit tests in the pipeline, with quadrants 2 and 3 left to the product owner
- d) Automated quadrant 2 acceptance tests, plus a manual quadrant 4 performance test before each major release
basis: concept: §AT-3.1.2

### Q-ctal-at-13
type: mcq
objective: AT-3.2.1 · chapter: 3 · level: K2
stem: Which description fits test monitoring and test control in Agile software development?

- a) Lightweight, visible metrics such as burn-down charts and dashboards, discussed in stand-ups, reviews and retrospectives
- b) A weekly report written by a test manager outside the team, approved by management and sent to the sponsors
- c) Metrics collected only at the end of the release and used to plan the next project
- d) Test control applied by a separate team that changes the sprint scope without informing the developers
basis: concept: §AT-3.2.1

### Q-ctal-at-14
type: not-stem
objective: AT-3.3.1 · chapter: 3 · level: K2
stem: Which of the following is NOT one of the types of coverage that the syllabus compares for test reporting?

- a) Requirements coverage, with acceptance tests linked to stories
- b) Exploratory coverage, such as the charters completed in sessions
- c) Staffing coverage, the share of working hours spent by testers
- d) Infrastructure and environment coverage, such as platforms and configurations
basis: concept: §AT-3.3.1

### Q-ctal-at-15
type: mcq
objective: AT-3.4.1 · chapter: 3 · level: K4
stem: Sprint A: 45 defects were found in testing and 5 reached production. Sprint B: 36 were found in testing and 14 reached production. The environments were stable and the share of automation did not change. What is the defect detection percentage of sprint B, and which improvement measure best fits the syllabus pairing of symptom and action?

- a) 72%; add service virtualisation to stabilise the environments
- b) 72%; improve charters and session-based test management
- c) 28%; improve charters and session-based test management
- d) 28%; add service virtualisation to stabilise the environments
basis: concept: §AT-3.4.1

### Q-ctal-at-16
type: mcq
objective: AT-3.4.2 · chapter: 3 · level: K2
stem: How does the syllabus suggest performing test process improvement in an Agile team?

- a) Apply a maturity model and plan the improvements by level
- b) Hire an external auditor and apply the findings in the next release
- c) Treat each change as a hypothesis, try it in a small experiment and check visible metrics
- d) Benchmark the team against the others and copy the best practices
basis: concept: §AT-3.4.2

### Q-ctal-at-17
type: mcq
objective: AT-3.3.1 · chapter: 3 · level: K2
stem: A team reports ninety per cent code coverage and says the feature is well tested. Which comment fits the syllabus on coverage for reporting?

- a) Use code coverage selectively, not as a proxy for quality, and add exploratory and requirements coverage
- b) Report code coverage by component, with the pass rate of the unit tests
- c) Report code coverage as a trend over the sprints, against a target of ninety per cent
- d) Report the coverage of the risks by tests, and leave code coverage out
basis: concept: §AT-3.3.1

### Q-ctal-at-18
type: mcq
objective: AT-4.1.1 · chapter: 4 · level: K2
stem: Which of the following is an example of testware used as a form of requirements?

- a) Given-When-Then scenarios written by the tester after the code and run once at the end of the sprint
- b) A traceability matrix linking each requirement to its test cases
- c) A test plan with the scope, the schedule and the resources
- d) BDD scenarios kept as executable specifications that run as regression tests
basis: concept: §AT-4.1.1

### Q-ctal-at-19
type: mcq
objective: AT-4.1.2 · chapter: 4 · level: K2
stem: Which description fits a testboard?

- a) A wall that shows the user journey of one persona as a sequence of scenes
- b) A board of coloured cards where rules, examples and questions are collected for one story
- c) A per-feature overview of the acceptance criteria and the main and alternative scenarios
- d) A board that shows each story of the sprint with its tasks moving from to-do to done
basis: concept: §AT-4.1.2

### Q-ctal-at-20
type: mcq
objective: AT-4.1.3 · chapter: 4 · level: K2
stem: When the time box of an example mapping session ends, the wall shows one yellow card, two blue cards, three green cards and nine red cards. What does this mainly signal?

- a) The team lacks knowledge of the story and should clarify the open questions before planning it
- b) The story is well understood and can enter the sprint with its rules and examples as acceptance criteria
- c) The story holds too many rules for one sprint and should be sliced before it is planned
- d) The examples are complete for every rule, so they can be turned into acceptance tests now
basis: concept: §AT-4.1.3

### Q-ctal-at-21
type: mcq
objective: AT-4.1.4 · chapter: 4 · level: K2
stem: The first story about login fixed the team's picture of the feature. Months later every new test still assumes the same interpretation, although the business meant something else. Which bias is at work?

- a) Confirmation bias
- b) Conformity bias
- c) Anchoring
- d) Automation bias
basis: concept: §AT-4.1.4

### Q-ctal-at-22
type: mcq
objective: AT-4.1.5 · chapter: 4 · level: K3
stem: The story "As a shopper I can pay for an order" is being sliced. The first slice is "pay by card with valid data". Which of the following is a slice by constraint, with criteria of its own?

- a) Pay by card with valid data: the order is confirmed and the receipt is mailed to the shopper
- b) Pay by card, fully: valid, invalid and declined cases handled together in one story
- c) Set up the payment provider account and the sandbox test keys for the shop
- d) Card declined: a message is shown, the order stays unpaid and no duplicate charge is made
basis: concept: §AT-4.1.5

### Q-ctal-at-23
type: mcq
objective: AT-4.1.5 · chapter: 4 · level: K3
stem: A story with five acceptance criteria was cut into three slices with new criteria. The team merges the slices' criteria and finds that one of the original criteria is covered by no slice. What does the slicing rule require?

- a) Review the slices with the business so that each one is testable on its own
- b) Adjust or add a slice so that the criteria of all slices together cover the original story
- c) Estimate each slice separately so that the sprint plan can use them
- d) Order the slices by value so that the most valuable one is built first
basis: concept: §AT-4.1.5

### Q-ctal-at-24
type: mcq
objective: AT-4.2.1 · chapter: 4 · level: K2
stem: A team shows a prototype of the story to users and reviews the story with the business to check that it describes what they need. Which requirements engineering activity is this?

- a) Elicitation
- b) Analysis
- c) Specification
- d) Validation
basis: concept: §AT-4.2.1

### Q-ctal-at-25
type: roman
objective: AT-4.1.3 · chapter: 4 · level: K2
stem: Consider these statements about example mapping.
i. A green card holds an example that illustrates a business rule.
ii. A red card holds a business rule.
iii. Many blue cards can mean that the story is too big.
iv. Expiry of the time box can itself be a signal that the story is not ready.
Which statements are correct?

- a) i, ii and iii only
- b) i, ii and iv only
- c) i, iii and iv only
- d) ii, iii and iv only
basis: concept: §AT-4.1.3

### Q-ctal-at-26
type: mcq
objective: AT-4.1.2 · chapter: 4 · level: K2
stem: A team draws a user journey as scenes on a wall and notices that the "forgot password" flow is missing. What did they use, and what did it reveal?

- a) A testboard, which tracks the execution status of each test case in the sprint
- b) A storyboard, which reveals assumptions and missing flows
- c) Example mapping, which counts the open questions about a story on coloured cards
- d) A burn-down chart, which shows the remaining work of the sprint
basis: concept: §AT-4.1.2

### Q-ctal-at-27
type: mcq
objective: AT-5.1.1 · chapter: 5 · level: K2
stem: Which of the following is an example of a test heuristic expressed as a rule of thumb?

- a) Stop testing when all planned tests have run and no high-severity defect is open
- b) Every statement of the code must be executed by at least one test in the suite
- c) If a module had defects before, test it again with extra attention, as defects cluster
- d) The product must behave as the approved specification states, step by step
basis: concept: §AT-5.1.1

### Q-ctal-at-28
type: mcq
objective: AT-5.1.2 · chapter: 5 · level: K2
stem: A tester analyses a new feature using the prompts Structure, Function, Data, Interfaces, Platform, Operations and Time. Which mnemonic is this?

- a) SFDIPOT
- b) FEW HICCUPPS
- c) RCRCRC
- d) I SLICED UP FUN
basis: concept: §AT-5.1.2

### Q-ctal-at-29
type: mcq
objective: AT-5.1.3 · chapter: 5 · level: K2
stem: A tester tries error guessing and fault attacks on the upload form of a product. Which test tour does this correspond to?

- a) The seedy districts
- b) The business district
- c) The historical district
- d) The tourist district
basis: concept: §AT-5.1.3

### Q-ctal-at-30
type: mcq
objective: AT-5.1.4 · chapter: 5 · level: K4
stem: Story: "As a librarian I can extend a loan once, unless another member has reserved the book." The tester analyses it to create a test charter. Which charter best follows the syllabus (mission and scope, derived from the actor and the criteria, positive and negative conditions)?

- a) Mission: explore the loan extension by following the steps of the story; scope: the extension screen only
- b) Mission: explore the loan extension for performance with many members; scope: the extension service
- c) Mission: explore the loan extension for rule violations; scope: second extensions, reserved books
- d) Mission: explore reservations for rule violations; scope: reserved books, not extensions
basis: concept: §AT-5.1.4

### Q-ctal-at-31
type: mcq
objective: AT-5.1.5 · chapter: 5 · level: K3
stem: You have a charter and a ninety-minute time box. Which sequence is a correct exploratory testing session?

- a) Agree the charter, explore within the time box while taking notes, debrief, decide the next session
- b) Write the cases, review them, run them step by step, report pass or fail for each
- c) Choose a partner, test together at one workstation, swap roles, share the notes
- d) Gather the group, rotate the driver at one screen, discuss as you go, hold a retrospective
basis: concept: §AT-5.1.5

### Q-ctal-at-32
type: mcq
objective: AT-5.1.5 · chapter: 5 · level: K3
stem: The acceptance criteria of a story are vague and the sprint ends in two days. Which action applies exploratory testing as the syllabus describes it?

- a) Review the story with the business and rewrite the acceptance criteria before testing
- b) Derive test cases from the story with equivalence partitioning and boundary values
- c) Pair with the developer and test the story together on the developer's machine
- d) Run a time-boxed session from a charter and record the coverage, anomalies and open questions
basis: concept: §AT-5.1.5

### Q-ctal-at-33
type: mcq
objective: AT-5.2.1 · chapter: 5 · level: K2
stem: Which description matches a typical mob testing session?

- a) Two people share one workstation, one tests while the other watches and takes notes
- b) One tester explores alone within a time box, using a charter, and then debriefs with the team
- c) Several people work at one screen, one drives, the others navigate, and roles rotate often
- d) Several people test in parallel on their own machines and pool their findings after the time box
basis: concept: §AT-5.2.1

### Q-ctal-at-34
type: mcq
objective: AT-5.2.2 · chapter: 5 · level: K2
stem: Which of the following is a cost of pair testing?

- a) The loss of the ability to explore the product freely and to follow hunches
- b) The effort of two people on one task, and possible personality friction
- c) Defects found by the pair cannot be reproduced by anybody afterwards
- d) It needs a separate moderator and a navigator for every single pair
basis: concept: §AT-5.2.2

### Q-ctal-at-35
type: mcq
objective: AT-5.2.3 · chapter: 5 · level: K2
stem: A login page was generated from the prompt "login page with email and password, redirect to dashboard". Which vibe testing activity follows?

- a) Review the generated code for style issues and security flaws
- b) Test behaviour beyond the prompt, such as an invalid e-mail and an administrator against a user
- c) Run the prompt through other models and compare the pages they generate
- d) Check the page against the wording of the prompt, step by step
basis: concept: §AT-5.2.3

### Q-ctal-at-36
type: mcq
objective: AT-5.3.1 · chapter: 5 · level: K3
stem: A test case reads: "Step 1: log in, open any report, export it and check it is fine. Expected: OK." Which smells does it show?

- a) Hardcoded Test Data, Bulk Steps and Typos
- b) Interdependent Tests, Click-Push-Press and Hotstepper
- c) Invalidation Heaven, Ambiguous Steps and Copy-Paste Duplication
- d) Bulk Steps, Ambiguous Steps and No Clear Expected Results
basis: concept: §AT-5.3.1

### Q-ctal-at-37
type: mcq
objective: AT-5.3.1 · chapter: 5 · level: K3
stem: A test case ends with: "Expected: an error is shown or the user is sent to the home page." What is the best correction according to the smell catalogue?

- a) Replace the expected result by the sentence "the system responds sensibly"
- b) Keep both outcomes and mark the case as flexible in the tracker
- c) Split it into separate deterministic cases, each with a single expected result
- d) Move the check to the end of the next case so that its result can be reused
basis: concept: §AT-5.3.1

### Q-ctal-at-38
type: multi(select 2)
objective: AT-5.2.1 · chapter: 5 · level: K2
stem: Which TWO of the following are roles in mob testing?

- a) Navigator
- b) Release manager
- c) Driver
- d) Sponsor
- e) Approver
basis: concept: §AT-5.2.1

### Q-ctal-at-39
type: mcq
objective: AT-6.1.1 · chapter: 6 · level: K2
stem: A team has repetitive, deterministic checks for stable functionality, some one-off checks, and a feature whose behaviour changes every few days. Which choice follows the syllabus on test automation approaches?

- a) Automate the repetitive checks of stable functionality; keep one-off and unstable ones manual
- b) Automate the checks that find the most defects, whether stable or not, as they pay back soonest
- c) Automate the checks of the fast-changing feature with a record-and-playback tool
- d) Automate the one-off checks first, to learn the tool on small scripts
basis: concept: §AT-6.1.1

### Q-ctal-at-40
type: mcq
objective: AT-6.2.1 · chapter: 6 · level: K2
stem: Which tool support helps exploratory testing in an Agile team?

- a) Test management tools that track the execution of scripted cases
- b) Continuous integration servers that run the regression suite on each commit
- c) Defect trackers that route each defect to the developer
- d) Session sheets and charters with screen recording tools, to capture notes and evidence
basis: concept: §AT-6.2.1
