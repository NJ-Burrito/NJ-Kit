# CTFL practice bank

An 80-item pool made of two 40-item mock exams: Q-ctfl-01 to Q-ctfl-40 is mock 1 and Q-ctfl-41 to Q-ctfl-80 is mock 2. Each mock follows the official exam table of the CTFL v4.0 syllabus: 8 / 6 / 4 / 11 / 9 / 2 questions for chapters 1 to 6 and K1 8, K2 24, K3 8 (chapter counts are KB entries 1131 to 1136; the K totals are their sum [calc]). Each item tests one objective. The formats are mixed as in the official sample exams: single choice, select two, roman-numeral statements, matching and NOT-stems. All items are original; they are not taken from any ISTQB paper, and the official sample exams A to D (link only) remain the readiness test. A score on this bank is not a score on the exam. The key and the reasons are in practice/ctfl.key.md.


## Mock 1


### Q-ctfl-01
type: multi(select 2)
objective: FL-1.1.1 · chapter: 1 · level: K1
stem: Which TWO of the following are typical objectives of testing?

- a) Removing the cause of a failure from the code
- b) Reducing the level of risk of inadequate software quality
- c) Archiving the testware for the next release
- d) Specifying the architecture of the software
- e) Evaluating work products such as requirements and code
basis: concept: §FL-1.1.1

### Q-ctfl-02
type: mcq
objective: FL-1.2.2 · chapter: 1 · level: K1
stem: A team reviews how it writes and follows its coding standards, so that fewer defects are made in the first place. Which term describes this activity?

- a) Quality assurance (QA)
- b) Quality control
- c) Debugging
- d) Maintenance testing
basis: concept: §FL-1.2.2

### Q-ctfl-03
type: mcq
objective: FL-1.2.3 · chapter: 1 · level: K2
stem: A tax module shows a wrong total in production. The investigation finds that the developer applied a wrong rounding rule in the code. The developer was under heavy time pressure and had never been trained on the tax rules. Which element of this story is the root cause?

- a) The wrong rounding rule in the code
- b) The wrong total shown in production
- c) The developer's mistake when applying the rule
- d) The time pressure and the missing training on the tax rules
basis: concept: §FL-1.2.3

### Q-ctfl-04
type: mcq
objective: FL-1.3.1 · chapter: 1 · level: K2
stem: Over three releases a team has re-run the same 200 regression tests. They no longer reveal new defects, yet customers keep reporting defects in features those tests never touch. Which testing principle does this best illustrate?

- a) Defects cluster together in a few modules of the system
- b) Exhaustive testing is impossible, so risk must guide the effort
- c) Testing shows the presence of defects, not their absence
- d) Tests wear out, so they must be reviewed and refreshed
basis: concept: §FL-1.3.1

### Q-ctfl-05
type: matching
objective: FL-1.4.1 · chapter: 1 · level: K2
stem: Match the test activities (1-4) with their typical tasks (A-D).

1. Test analysis
2. Test design
3. Test implementation
4. Test completion

A. Create test suites and load test data into the test environment
B. Identify the features to be tested and define test conditions
C. Archive the testware and hand it over to the maintenance team
D. Design and prioritise test cases

- a) 1-B, 2-D, 3-A, 4-C
- b) 1-A, 2-B, 3-C, 4-D
- c) 1-A, 2-B, 3-D, 4-C
- d) 1-B, 2-C, 3-A, 4-D
basis: concept: §FL-1.4.1

### Q-ctfl-06
type: not-stem
objective: FL-1.4.3 · chapter: 1 · level: K2
stem: Which of the following is NOT testware that is typically created during test implementation?

- a) Test logs that record the outcome of each test run
- b) A test execution schedule that orders the test suites
- c) Automated test scripts built from the test procedures
- d) Test data loaded into the test environment
basis: concept: §FL-1.4.3

### Q-ctfl-07
type: mcq
objective: FL-1.5.3 · chapter: 1 · level: K2
stem: A bank hands all its testing to an external company. Soon the developers stop checking their own changes, because they expect the testers to find every problem. Which statement names this effect?

- a) A drawback of independence: developers may lose their sense of responsibility for quality
- b) A benefit of independence: testers see failures that developers overlook
- c) A benefit of independence: testers can challenge the assumptions of the team
- d) A drawback of independence: isolation of the testers from the development team
basis: concept: §FL-1.5.3

### Q-ctfl-08
type: mcq
objective: FL-1.1.2 · chapter: 1 · level: K2
stem: A tester runs a test and the checkout page shows a wrong total. A developer then locates the faulty line and changes it. Which term describes the developer's activity?

- a) Testing
- b) Confirmation testing
- c) Regression testing
- d) Debugging
basis: concept: §FL-1.1.2

### Q-ctfl-09
type: not-stem
objective: FL-2.1.2 · chapter: 2 · level: K1
stem: Which of the following is NOT a good testing practice that applies in every software development lifecycle?

- a) Each development activity has a corresponding test activity
- b) Each test level has its own specific test objectives
- c) Testers wait until the code is complete before they review any work product
- d) Test analysis and design for a level start during the matching development activity
basis: concept: §FL-2.1.2

### Q-ctfl-10
type: mcq
objective: FL-2.1.3 · chapter: 2 · level: K1
stem: A developer writes a failing automated component test, then writes just enough code to make it pass, and then refactors. Which test-first approach is this?

- a) Acceptance test-driven development (ATDD)
- b) Behaviour-driven development (BDD)
- c) Test-driven development (TDD)
- d) Model-based testing
basis: concept: §FL-2.1.3

### Q-ctfl-11
type: roman
objective: FL-2.1.1 · chapter: 2 · level: K2
stem: Which statements about the impact of the chosen software development lifecycle on testing are true?

i. In a sequential model, executable code usually arrives late, so most dynamic testing happens after the build.
ii. In an iterative model, tests are run in every iteration.
iii. In an iterative model, regression automation matters less because each increment is small.
iv. In a sequential model, testers cannot take part before the code exists.
v. The lifecycle can change the level of test documentation that is needed.

- a) i, ii and iii only
- b) ii, iii and iv only
- c) ii, iv and v only
- d) i, ii and v only
basis: concept: §FL-2.1.1

### Q-ctfl-12
type: mcq
objective: FL-2.2.1 · chapter: 2 · level: K2
stem: A team checks that the payment service and the order service exchange messages correctly through their shared interface, while the rest of the system is replaced by stubs. Which test level is this?

- a) Component testing in isolation
- b) System testing of the whole product
- c) Acceptance testing by the business
- d) Component integration testing
basis: concept: §FL-2.2.1

### Q-ctfl-13
type: mcq
objective: FL-2.2.3 · chapter: 2 · level: K2
stem: A defect in the discount calculation is fixed. The tester first re-executes the test case that failed. Which kind of testing is this?

- a) Confirmation testing
- b) Regression testing
- c) Maintenance testing
- d) Exploratory testing
basis: concept: §FL-2.2.3

### Q-ctfl-14
type: not-stem
objective: FL-2.3.1 · chapter: 2 · level: K2
stem: Which of the following is NOT a typical trigger for maintenance testing?

- a) A planned upgrade of the operating system of the production server
- b) Completion of system testing before the first release
- c) Migration of the application to a new hosting platform
- d) A patch that fixes a vulnerability in the delivered software
basis: concept: §FL-2.3.1

### Q-ctfl-15
type: mcq
objective: FL-3.1.1 · chapter: 3 · level: K1
stem: Which of the following can be examined by static testing?

- a) The response time of the deployed system under load
- b) The behaviour of a function called with invalid input
- c) The memory consumption of a running service
- d) The acceptance criteria of a user story
basis: concept: §FL-3.1.1

### Q-ctfl-16
type: matching
objective: FL-3.2.3 · chapter: 3 · level: K1
stem: Match the review roles (1-4) with their responsibilities (A-D).

1. Manager
2. Moderator
3. Scribe
4. Author

A. Collates the potential defects found in individual review and records decisions of the meeting
B. Decides what is to be reviewed and provides resources such as staff and time
C. Ensures the meeting runs effectively, including time management and a safe environment
D. Creates the work product under review and fixes it

- a) 1-A, 2-B, 3-C, 4-D
- b) 1-A, 2-B, 3-D, 4-C
- c) 1-B, 2-C, 3-A, 4-D
- d) 1-B, 2-C, 3-D, 4-A
basis: concept: §FL-3.2.3

### Q-ctfl-17
type: mcq
objective: FL-3.1.3 · chapter: 3 · level: K2
stem: Which defect is found more easily by static testing than by dynamic testing?

- a) A response time that exceeds the stated limit under load
- b) A wrong total shown after a particular sequence of user actions
- c) A variable that is declared in the code but never used
- d) A crash that occurs only when two users edit one record at once
basis: concept: §FL-3.1.3

### Q-ctfl-18
type: roman
objective: FL-3.2.4 · chapter: 3 · level: K2
stem: Which statements about review types are true?

i. A walkthrough is typically led by the author.
ii. An informal review follows a defined process with formally documented output.
iii. In an inspection, the author may also act as the scribe.
iv. A technical review is performed by technically qualified reviewers and led by a moderator.
v. Individual preparation before the meeting is optional in an inspection.

- a) i, ii and v only
- b) i and iv only
- c) ii, iii and iv only
- d) iii and v only
basis: concept: §FL-3.2.4

### Q-ctfl-19
type: mcq
objective: FL-4.1.1 · chapter: 4 · level: K2
stem: A tester derives tests from the control flow of a method in order to cover all of its branches. Which category of test technique is this?

- a) Black-box
- b) White-box
- c) Experience-based
- d) Static analysis
basis: concept: §FL-4.1.1

### Q-ctfl-20
type: mcq
objective: FL-4.3.2 · chapter: 4 · level: K2
stem: Each numbered line of this pseudo-code is one executable statement.

```
1  read(age)
2  fee = 20
3  if age < 18 then
4      fee = 10
5  if age >= 65 then
6      fee = 5
7  print(fee)
8  log(fee)
```

Two tests are run, with age = 10 and age = 30. What are the statement coverage and the branch coverage?

- a) Statement 87.5%, branch 75%
- b) Statement 75%, branch 50%
- c) Statement 100%, branch 100%
- d) Statement 75%, branch 87.5%
basis: concept: §FL-4.3.1

### Q-ctfl-21
type: mcq
objective: FL-4.3.3 · chapter: 4 · level: K2
stem: Which of the following is a limitation of white-box testing?

- a) It can find defects even when the specification is vague or outdated
- b) It can be applied in code reviews as well as by running tests
- c) It may miss defects caused by requirements that were never implemented
- d) It gives an objective measure of how much of the code the tests exercised
basis: concept: §FL-4.3.3

### Q-ctfl-22
type: mcq
objective: FL-4.4.1 · chapter: 4 · level: K2
stem: From defect data of earlier projects, a tester builds a list of likely mistakes: empty mandatory fields, very long names, special characters, and double-clicking the submit button. The tester then designs one test to provoke each of them. Which technique is this?

- a) Error guessing
- b) Exploratory testing
- c) Checklist-based testing
- d) Equivalence partitioning
basis: concept: §FL-4.4.1

### Q-ctfl-23
type: mcq
objective: FL-4.4.3 · chapter: 4 · level: K2
stem: A tester executes tests that cover the conditions of a high-level list. Experienced colleagues built the list from their knowledge of why and how software fails, and the team keeps it up to date. Which technique is this?

- a) Error guessing
- b) Checklist-based testing
- c) Exploratory testing
- d) Equivalence partitioning
basis: concept: §FL-4.4.3

### Q-ctfl-24
type: mcq
objective: FL-4.5.2 · chapter: 4 · level: K2
stem: Which of the following is an example of rule-oriented acceptance criteria?

- a) Given a registered customer with 100 or more in the cart, when the customer checks out, then delivery is free
- b) As a customer I want free delivery on large orders so that I save money
- c) The checkout page must look like the approved mock-up in the design tool
- d) Free delivery applies from 100 upwards; a coupon cannot be combined with the member discount
basis: concept: §FL-4.5.2

### Q-ctfl-25
type: mcq
objective: FL-4.2.1 · chapter: 4 · level: K3
stem: An order form accepts an integer quantity and treats it as shown in the table. Only integers can be entered.

| Quantity | Treatment |
|---|---|
| below 1 | rejected |
| 1 to 9 | unit price |
| 10 to 99 | bulk price |
| 100 to 1000 | wholesale price |
| above 1000 | rejected |

A tester runs tests with the quantities 0, 5, 50 and 500. What equivalence partitioning coverage do these tests achieve?

- a) 60%
- b) 66.7%
- c) 80%
- d) 100%
basis: concept: §FL-4.2.1

### Q-ctfl-26
type: mcq
objective: FL-4.2.2 · chapter: 4 · level: K3
stem: A field accepts integers from 20 to 80 and rejects every other integer. How many test values are needed for 100% coverage with 3-value boundary value analysis?

- a) 4
- b) 6
- c) 8
- d) 12
basis: concept: §FL-4.2.2

### Q-ctfl-27
type: mcq
objective: FL-4.2.3 · chapter: 4 · level: K3
stem: The full decision table of an online shop is shown below (T = true, F = false). The shop's rule is that only members can enter a coupon.

| Condition | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Customer is a member | T | T | T | T | F | F | F | F |
| Coupon entered | T | T | F | F | T | T | F | F |
| Order total is 100 or more | T | F | T | F | T | F | T | F |

How many columns must be exercised to reach 100% decision table coverage?

- a) 4
- b) 6
- c) 7
- d) 8
basis: concept: §FL-4.2.3

### Q-ctfl-28
type: mcq
objective: FL-4.2.4 · chapter: 4 · level: K3
stem: The state table of an order is shown below. An empty cell means the event is not allowed in that state. Every test case starts in the state Cart.

| State | pay | ship | cancel |
|---|---|---|---|
| Cart | Paid | | Cancelled |
| Paid | | Shipped | Cancelled |
| Shipped | | | |
| Cancelled | | | |

What is the minimum number of test cases needed to reach 100% valid transitions coverage?

- a) 1
- b) 2
- c) 3
- d) 4
basis: concept: §FL-4.2.4

### Q-ctfl-29
type: mcq
objective: FL-4.5.3 · chapter: 4 · level: K3
stem: A team uses ATDD for this user story: "As a member I want to download an invoice as a PDF so that I can file it." Acceptance criteria: AC1 a member can download the PDF of any invoice with the status Paid. AC2 an invoice that is not Paid offers no download action. AC3 the download starts within 3 seconds. Which of the following test cases is a NEGATIVE test derived from these criteria?

- a) Given a Paid invoice, when the member selects Download, then a PDF of the invoice is saved
- b) Given a Paid invoice of 5 MB, when the member selects Download, then the download starts within 3 seconds
- c) Given a Paid invoice, when the member opens the invoice list on a phone, then the layout fits the screen
- d) Given an invoice with the status Overdue, when the member opens it, then no Download action is offered
basis: concept: §FL-4.5.3

### Q-ctfl-30
type: mcq
objective: FL-5.2.1 · chapter: 5 · level: K1
stem: A risk has a likelihood of 4 and an impact of 3, both on a scale from 1 (low) to 5 (high). Risk level is likelihood multiplied by impact. What is the risk level?

- a) 4
- b) 7
- c) 12
- d) 15
basis: concept: §FL-5.2.1

### Q-ctfl-31
type: not-stem
objective: FL-5.1.1 · chapter: 5 · level: K2
stem: Which of the following is NOT typically part of a test plan?

- a) The test approach, including test levels and test types
- b) The list of defects found during test execution
- c) The entry criteria and exit criteria for the test activities
- d) The budget and the schedule for the testing work
basis: concept: §FL-5.1.1

### Q-ctfl-32
type: mcq
objective: FL-5.1.3 · chapter: 5 · level: K2
stem: The team agrees that testing of the release is finished when all planned tests have been run and no critical defect is open. What kind of criterion is this?

- a) An exit criterion
- b) An entry criterion
- c) A test objective
- d) A test condition
basis: concept: §FL-5.1.3

### Q-ctfl-33
type: mcq
objective: FL-5.2.3 · chapter: 5 · level: K2
stem: Product risk analysis rates the risk "the payment module may contain a security defect that exposes card data" as high in likelihood and very high in impact. Which approach to the testing of this module follows from that rating?

- a) Light testing with a few exploratory sessions near the end
- b) Testing it together with the other modules in the last week
- c) Thorough testing with rigorous techniques, started early
- d) Re-running the existing regression suite only
basis: concept: §FL-5.2.3

### Q-ctfl-34
type: multi(select 2)
objective: FL-5.2.4 · chapter: 5 · level: K2
stem: A team has analysed the product risk "the new report engine may return wrong totals". Which TWO actions mitigate this risk by testing?

- a) Assign testers who have experience with financial reports
- b) Record the risk in the risk register
- c) Report the risk in the weekly test progress report
- d) Use a technique and coverage level suited to the risk, such as a decision table with every feasible column exercised
- e) Ask the vendor of the report engine to carry part of the risk by contract
basis: concept: §FL-5.2.4

### Q-ctfl-35
type: mcq
objective: FL-5.3.2 · chapter: 5 · level: K2
stem: At the end of a release a tester documents which risks remain open, what deviated from the test plan, and the lessons learned. Which test report is this?

- a) A test completion report
- b) A test progress report
- c) A defect report
- d) A test log
basis: concept: §FL-5.3.2

### Q-ctfl-36
type: mcq
objective: FL-5.1.4 · chapter: 5 · level: K3
stem: For one task a tester gives these estimates in person-days: most optimistic 3, most likely 9, most pessimistic 27. What is the three-point estimate for the task?

- a) 9
- b) 11
- c) 13
- d) 15
basis: concept: §FL-5.1.4

### Q-ctfl-37
type: mcq
objective: FL-5.1.5 · chapter: 5 · level: K3
stem: Four test cases are to be prioritised. Always run next the executable test with the highest risk level. A test is executable only after the test it depends on has been run.

| Test | Risk level | Depends on |
|---|---|---|
| T1 | 12 | none |
| T2 | 20 | T3 |
| T3 | 6 | none |
| T4 | 15 | T1 |

In which order are the tests run?

- a) T2, T4, T1, T3
- b) T1, T4, T3, T2
- c) T3, T2, T1, T4
- d) T3, T1, T4, T2
basis: concept: §FL-5.1.5

### Q-ctfl-38
type: mcq
objective: FL-5.5.1 · chapter: 5 · level: K3
stem: A tester filed the defect report below.

| Field | Content |
|---|---|
| ID | DEF-212 |
| Title | Search page shows an error for the term "shoes" |
| Date and reporter | 2026-03-04, L. Haddad |
| Test object and environment | web shop, build 2.4.1, staging |
| Context | test case TC-77 |
| Steps to reproduce | open the search page, enter "shoes", press Search |
| Actual result | an error page with code 500 is displayed |
| Severity and priority | high, high |

Which critical information is missing from the report?

- a) The root cause of the defect in the code
- b) The environment in which the failure occurred
- c) The steps needed to reproduce the failure
- d) The expected result of the search
basis: concept: §FL-5.5.1

### Q-ctfl-39
type: mcq
objective: FL-6.2.1 · chapter: 6 · level: K1
stem: A team buys a test automation tool but plans no time to maintain the automated scripts. Which risk of test automation does this show?

- a) Unrealistic expectations of the functionality of the tool
- b) Neglected version control of the test work products
- c) The effort to maintain the automated tests is underestimated
- d) Poor support and upgrades from the tool vendor
basis: concept: §FL-6.2.1

### Q-ctfl-40
type: mcq
objective: FL-6.1.1 · chapter: 6 · level: K2
stem: A team wants to see how the response time of a web service changes as the number of virtual users grows. Which type of tool supports this best?

- a) A test management tool
- b) A performance testing tool
- c) A static analysis tool
- d) A code coverage tool
basis: concept: §FL-6.1.1

## Mock 2


### Q-ctfl-41
type: mcq
objective: FL-1.5.2 · chapter: 1 · level: K1
stem: Which of the following is an advantage of the whole team approach?

- a) Better communication and team dynamics
- b) Testers see failures that developers overlook because they do not share the developers' assumptions
- c) Fast feedback on code quality from continuous integration
- d) Test analysis and design start during requirements work
basis: concept: §FL-1.5.2

### Q-ctfl-42
type: not-stem
objective: FL-1.1.1 · chapter: 1 · level: K1
stem: Which of the following is NOT a typical objective of testing?

- a) Locating the faulty statement in the code and correcting it
- b) Verifying that the specified requirements are fulfilled
- c) Building confidence in the quality of the test object
- d) Checking compliance with contractual, legal or regulatory requirements
basis: concept: §FL-1.1.1

### Q-ctfl-43
type: mcq
objective: FL-1.2.1 · chapter: 1 · level: K2
stem: A pricing defect is found during system testing and removed before the release. Which reason why testing is necessary does this show?

- a) Testing represents the interests of the stakeholders during development
- b) Testing may be required by contracts, laws or standards
- c) Testing builds confidence in the quality of the product
- d) Testing finds defects that can then be removed, which raises quality
basis: concept: §FL-1.2.1

### Q-ctfl-44
type: mcq
objective: FL-1.3.1 · chapter: 1 · level: K2
stem: A team found and fixed every defect that its tests revealed. After the release, users reject the product because it does not support their daily workflow. Which testing principle does this best illustrate?

- a) Absence-of-defects fallacy: having no known defects does not mean needs are met
- b) Defects cluster together: a few modules hold most of the defects in a system
- c) Early testing saves time and money: defects are cheaper to remove when found early
- d) Testing is context dependent: different systems are tested differently
basis: concept: §FL-1.3.1

### Q-ctfl-45
type: mcq
objective: FL-1.4.2 · chapter: 1 · level: K2
stem: A team tests a medical device and another team tests a casual game. Which context factor mainly explains why the first team writes much more test documentation?

- a) The business domain and the regulations that come with it
- b) The size of the test team
- c) The test management tool in use
- d) The lifecycle model the team follows
basis: concept: §FL-1.4.2

### Q-ctfl-46
type: multi(select 2)
objective: FL-1.4.4 · chapter: 1 · level: K2
stem: Which TWO of the following are benefits of maintaining traceability between the test basis, test cases and results?

- a) Reducing repetitive manual work
- b) Seeing failures that the developers' assumptions hide
- c) Analysing the impact when a requirement changes
- d) Finding unused variables without running the code
- e) Measuring test coverage against the requirements
basis: concept: §FL-1.4.4

### Q-ctfl-47
type: mcq
objective: FL-1.4.5 · chapter: 1 · level: K2
stem: Dana decides the test approach, monitors progress against the plan and writes the test completion report. Maya designs test cases, prepares test data and executes the tests. Which statement assigns the testing roles correctly?

- a) Dana has the testing role and Maya has the test management role
- b) Both have the test management role, because both contribute to the plan
- c) Both have the testing role, because only engineers take part in testing
- d) Dana has the test management role and Maya has the testing role
basis: concept: §FL-1.4.5

### Q-ctfl-48
type: mcq
objective: FL-1.5.1 · chapter: 1 · level: K2
stem: A tester reports a failure with the sentence "The developer's login code is sloppy." Which generic skill does the report mainly lack?

- a) Communication skills for constructive feedback
- b) Domain knowledge of the business area of the application
- c) Technical knowledge of the programming language used
- d) Curiosity about the ways in which the product could fail
basis: concept: §FL-1.5.1

### Q-ctfl-49
type: mcq
objective: FL-2.1.3 · chapter: 2 · level: K1
stem: Which of the following is a test-first approach to development?

- a) Continuous integration and delivery
- b) Behaviour-driven development (BDD)
- c) Exploratory testing in sessions
- d) Risk-based test prioritisation
basis: concept: §FL-2.1.3

### Q-ctfl-50
type: mcq
objective: FL-2.1.2 · chapter: 2 · level: K1
stem: When should test analysis and test design for a test level start?

- a) When the previous test level has finished
- b) When the code of the test object is complete
- c) After the first defect has been reported
- d) During the matching development activity
basis: concept: §FL-2.1.2

### Q-ctfl-51
type: mcq
objective: FL-2.1.4 · chapter: 2 · level: K2
stem: A team's CI pipeline runs component tests and static analysis on every commit. Which effect of DevOps on testing does this show?

- a) Stable test environments built through automated processes
- b) Greater visibility of non-functional quality
- c) Fast feedback on code quality, supporting shift left
- d) Less repetitive manual regression testing
basis: concept: §FL-2.1.4

### Q-ctfl-52
type: mcq
objective: FL-2.1.5 · chapter: 2 · level: K2
stem: A team starts writing test cases while the requirements are still being reviewed, and runs component tests and static analysis in every CI build. Which concept does this illustrate?

- a) Shift right
- b) Regression testing
- c) Maintenance testing
- d) Shift left
basis: concept: §FL-2.1.5

### Q-ctfl-53
type: mcq
objective: FL-2.1.6 · chapter: 2 · level: K2
stem: In a retrospective a team notes that its regression tests take too long to run and agrees to automate them. Which benefit of retrospectives does this show?

- a) Better quality of the test basis
- b) Increased test effectiveness and efficiency
- c) Better cooperation between development and testing
- d) Team bonding and learning
basis: concept: §FL-2.1.6

### Q-ctfl-54
type: matching
objective: FL-2.2.2 · chapter: 2 · level: K2
stem: Match the test types (1-4) with the examples (A-D).

1. Functional testing
2. Non-functional testing
3. White-box testing
4. Change-related testing

A. Checking that the response time stays within the limit with many concurrent users
B. Checking that the interest calculation follows the specification
C. Measuring how many branches of the code the tests execute
D. Re-running tests after a fix to detect side effects

- a) 1-A, 2-B, 3-C, 4-D
- b) 1-B, 2-A, 3-C, 4-D
- c) 1-A, 2-B, 3-D, 4-C
- d) 1-B, 2-A, 3-D, 4-C
basis: concept: §FL-2.2.2

### Q-ctfl-55
type: mcq
objective: FL-3.2.1 · chapter: 3 · level: K1
stem: Which of the following is a benefit of early and frequent stakeholder feedback?

- a) Misunderstandings about the requirements are found before they cause costly rework
- b) Fewer stakeholders need to be involved when the first release is delivered
- c) Requirements stop changing once the first feedback has been given
- d) The test team can skip the review of the requirements
basis: concept: §FL-3.2.1

### Q-ctfl-56
type: mcq
objective: FL-3.2.5 · chapter: 3 · level: K1
stem: Which of the following contributes to a successful review?

- a) The same checklist is used for every kind of work product
- b) Reviews start only when the work product is complete
- c) Findings are compared across authors to rank their quality
- d) Large documents are reviewed in small chunks, giving authors early feedback
basis: concept: §FL-3.2.5

### Q-ctfl-57
type: mcq
objective: FL-3.1.2 · chapter: 3 · level: K2
stem: While reviewing the requirements, a reviewer notices that two requirements contradict each other, before any code exists. Which value of static testing does this show?

- a) Defects are found early and are cheaper to correct
- b) Defects are found that dynamic testing cannot detect, such as unreachable code
- c) Development productivity increases through better design
- d) Communication between the team members improves
basis: concept: §FL-3.1.2

### Q-ctfl-58
type: mcq
objective: FL-3.2.2 · chapter: 3 · level: K2
stem: A reviewer reads a user story alone and writes down seven potential defects and three questions. Which activity of the review process is this?

- a) Review initiation
- b) Individual review
- c) Communication and analysis
- d) Fixing and reporting
basis: concept: §FL-3.2.2

### Q-ctfl-59
type: mcq
objective: FL-4.1.1 · chapter: 4 · level: K2
stem: Which characteristic belongs to white-box test techniques?

- a) Tests are derived from user stories and business processes
- b) Tests rely on the tester's knowledge of similar applications
- c) Tests are derived from the code, and coverage is measured on statements or branches
- d) Tests are derived from use cases, and the internal structure is not needed
basis: concept: §FL-4.1.1

### Q-ctfl-60
type: mcq
objective: FL-4.3.1 · chapter: 4 · level: K2
stem: A function has 40 executable statements. The tests run so far exercise 30 of them, and a manager reports "75%". Which measure is this?

- a) Statement coverage
- b) Branch coverage
- c) Requirements coverage
- d) Defect detection percentage
basis: concept: §FL-4.3.1

### Q-ctfl-61
type: mcq
objective: FL-4.3.2 · chapter: 4 · level: K2
stem: A test set achieves 100% branch coverage of a component. What can be said about the statement coverage of the same test set?

- a) It is below 100%, because branches ignore unconditional code
- b) It is 100% as well
- c) It is at least 50%, but the exact value cannot be known
- d) It cannot be compared, because the two measure different things
basis: concept: §FL-4.3.2

### Q-ctfl-62
type: mcq
objective: FL-4.4.2 · chapter: 4 · level: K2
stem: A tester has a time-boxed session and a charter. During it the tester designs, runs and evaluates tests while learning about the product. Which technique is this?

- a) Error guessing
- b) Checklist-based testing
- c) Exploratory testing
- d) Decision table testing
basis: concept: §FL-4.4.2

### Q-ctfl-63
type: mcq
objective: FL-4.5.1 · chapter: 4 · level: K2
stem: A team writes the acceptance criteria that tell when a user story is done. Which of the three Cs of a user story is this?

- a) Card
- b) Conversation
- c) Collaboration
- d) Confirmation
basis: concept: §FL-4.5.1

### Q-ctfl-64
type: roman
objective: FL-4.4.3 · chapter: 4 · level: K2
stem: Which statements about checklist-based testing are true?

i. Checklist items should be detailed step-by-step scripts.
ii. Items that can be checked automatically should be left off the checklist.
iii. A checklist should be maintained as experience grows.
iv. A checklist guarantees that all requirements are covered.
v. A checklist can be built from experience of why and how software fails.

- a) i, ii and iii only
- b) ii, iii and v only
- c) i, ii and iv only
- d) ii, iv and v only
basis: concept: §FL-4.4.3

### Q-ctfl-65
type: mcq
objective: FL-4.2.1 · chapter: 4 · level: K3
stem: A basket form has two inputs. Quantity is an integer: 1 to 10 is processed normally, 11 to 50 needs approval, and every other integer is rejected. Coupon type accepts "none" or "percent"; any other text is rejected. What is the minimum number of test cases needed for 100% equivalence partitioning coverage with Each Choice coverage? (Ignore defect masking between the two inputs.)

- a) 3
- b) 4
- c) 7
- d) 12
basis: concept: §FL-4.2.1

### Q-ctfl-66
type: mcq
objective: FL-4.2.2 · chapter: 4 · level: K3
stem: A discount field accepts integers from 1 to 9 (standard) and from 20 to 29 (premium). Every other integer, including 10 to 19, is rejected. How many test values are needed for 100% coverage with 2-value boundary value analysis?

- a) 4
- b) 6
- c) 8
- d) 12
basis: concept: §FL-4.2.2

### Q-ctfl-67
type: mcq
objective: FL-4.2.3 · chapter: 4 · level: K3
stem: A minimised decision table for a loan decision is shown below (- = irrelevant).

| Condition | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Income verified | T | T | T | F |
| Existing debt | F | T | T | - |
| Guarantor present | - | T | F | - |
| Action | Approve | Approve with limit | Refuse | Refuse |

Four tests are run: (income verified, no debt, guarantor); (income verified, no debt, no guarantor); (income verified, debt, guarantor); (income not verified, no debt, guarantor). What decision table coverage do they achieve?

- a) 25%
- b) 50%
- c) 75%
- d) 100%
basis: concept: §FL-4.2.3

### Q-ctfl-68
type: mcq
objective: FL-4.2.4 · chapter: 4 · level: K3
stem: The valid transitions of a player are shown in this state table. An empty cell means the event is not allowed.

| State | start | pause | resume | stop |
|---|---|---|---|---|
| Idle | Running | | | |
| Running | | Paused | | Stopped |
| Paused | | | Running | Stopped |
| Stopped | | | | |

One test case runs the events start, pause, resume, stop from the state Idle. What coverage does it achieve?

- a) All states 100%, valid transitions 80%
- b) All states 100%, valid transitions 100%
- c) All states 75%, valid transitions 80%
- d) All states 100%, valid transitions 60%
basis: concept: §FL-4.2.4

### Q-ctfl-69
type: mcq
objective: FL-4.5.3 · chapter: 4 · level: K3
stem: A team uses ATDD for the user story "As a customer I want to apply one coupon per order so that I get a discount." AC1: a valid coupon reduces the order total by its value. AC2: a second coupon on the same order is rejected with the message "Only one coupon per order". AC3: an expired coupon is rejected. Which test case is derived from AC2?

- a) Given an order without a coupon, when the customer enters a valid coupon, then the total is reduced by the coupon value
- b) Given an order without a coupon, when the customer enters an expired coupon, then the coupon is rejected
- c) Given an order with one coupon applied, when the customer enters a second valid coupon, then it is rejected and the total is unchanged
- d) Given an order with one coupon applied, when the customer removes it, then the total returns to the original value
basis: concept: §FL-4.5.3

### Q-ctfl-70
type: mcq
objective: FL-5.3.1 · chapter: 5 · level: K1
stem: A dashboard shows 120 test cases run, of which 100 passed and 20 failed. Which kind of metric is this?

- a) A defect metric
- b) A test progress metric
- c) A product quality metric
- d) A risk metric
basis: concept: §FL-5.3.1

### Q-ctfl-71
type: roman
objective: FL-5.1.7 · chapter: 5 · level: K2
stem: Which statements about the testing quadrants are true?

i. Quadrant 1 holds technology-facing tests that support the team, such as component tests.
ii. Quadrant 2 holds technology-facing tests that critique the product, such as performance tests.
iii. Quadrant 3 holds business-facing tests that critique the product, such as usability testing and user acceptance testing.
iv. Quadrant 4 holds technology-facing tests that critique the product, such as performance and security tests.
v. Quadrant 4 contains only manual tests.

- a) i, ii and iii only
- b) i, ii and v only
- c) i, iii and iv only
- d) i, iv and v only
basis: concept: §FL-5.1.7

### Q-ctfl-72
type: mcq
objective: FL-5.2.2 · chapter: 5 · level: K2
stem: A team lists the risk "the report engine may calculate totals incorrectly". How is this risk classified?

- a) A project risk
- b) A residual risk
- c) A contingency risk
- d) A product risk
basis: concept: §FL-5.2.2

### Q-ctfl-73
type: mcq
objective: FL-5.3.3 · chapter: 5 · level: K2
stem: A self-organising agile team meets every morning at a task board. Which way of communicating the status of testing fits this team best?

- a) A formal written test report every day
- b) A signed weekly document from the test manager
- c) Talking at the daily meeting, with a dashboard or the task board
- d) A regulatory submission after every iteration
basis: concept: §FL-5.3.3

### Q-ctfl-74
type: not-stem
objective: FL-5.4.1 · chapter: 5 · level: K2
stem: Which of the following is NOT ensured by configuration management?

- a) Every configuration item is uniquely identified
- b) Changes to configuration items are tracked
- c) Test work products are related to each other to keep traceability
- d) Every configuration item is free of defects
basis: concept: §FL-5.4.1

### Q-ctfl-75
type: multi(select 2)
objective: FL-5.2.4 · chapter: 5 · level: K2
stem: A team has analysed the product risk "data export may corrupt files". Which TWO are responses to this risk?

- a) Record the risk in the risk register
- b) Mitigate the risk by testing, for example with regression tests on the export
- c) Report the risk status in the weekly progress report
- d) Transfer part of the risk to a third party, for example a supplier or an insurer
- e) Estimate the effort for the export tests with a three-point estimate
basis: concept: §FL-5.2.4

### Q-ctfl-76
type: mcq
objective: FL-5.1.4 · chapter: 5 · level: K3
stem: In this organisation, past projects show a ratio of 3 : 2 between development effort and test effort. The development effort of the new project is estimated at 150 person-days. What is the estimated test effort based on this ratio?

- a) 50
- b) 75
- c) 100
- d) 225
basis: concept: §FL-5.1.4

### Q-ctfl-77
type: mcq
objective: FL-5.1.5 · chapter: 5 · level: K3
stem: Four tests cover these requirements.

| Test | Requirements covered |
|---|---|
| T1 | R1, R2 |
| T2 | R2, R3, R4 |
| T3 | R1, R5 |
| T4 | R4 |

The team applies coverage-based prioritisation: the first test is the one that covers the most requirements, and each following test is the one that adds the most requirements not covered yet. Which are the first two tests?

- a) T2, then T3
- b) T1, then T2
- c) T2, then T1
- d) T3, then T2
basis: concept: §FL-5.1.5

### Q-ctfl-78
type: mcq
objective: FL-5.5.1 · chapter: 5 · level: K3
stem: A tester adds two valid coupons of 10 each to an order of 100. The requirement says that only one coupon may be applied per order. The page accepts both coupons and shows a total of 80. Which entries for the defect report are correct?

- a) Expected result: the second coupon is rejected and the total is 90. Actual result: both coupons are applied and the total is 70.
- b) Expected result: the second coupon is rejected and the total is 90. Actual result: both coupons are applied and the total is 80.
- c) Expected result: the second coupon is rejected and the total is 80. Actual result: both coupons are applied and the total is 80.
- d) Expected result: both coupons are applied and the total is 80. Actual result: the second coupon is rejected and the total is 90.
basis: concept: §FL-5.5.1

### Q-ctfl-79
type: not-stem
objective: FL-6.2.1 · chapter: 6 · level: K1
stem: Which of the following is NOT a benefit of test automation?

- a) Repetitive manual work, such as re-running regression tests, is reduced
- b) Coverage and other measures are assessed more objectively
- c) The effort needed to maintain the automated tests disappears
- d) Feedback on a new build arrives sooner
basis: concept: §FL-6.2.1

### Q-ctfl-80
type: matching
objective: FL-6.1.1 · chapter: 6 · level: K2
stem: Match the tool types (1-4) with their purposes (A-D).

1. Test management tool
2. Code coverage tool
3. Performance testing tool
4. CI/CD pipeline tool

A. Generates load with many virtual users and measures response times
B. Measures which statements and branches the tests execute
C. Links requirements, test cases and results and reports on progress
D. Builds, tests and deploys the product automatically after each change

- a) 1-A, 2-B, 3-C, 4-D
- b) 1-A, 2-B, 3-D, 4-C
- c) 1-C, 2-B, 3-D, 4-A
- d) 1-C, 2-B, 3-A, 4-D
basis: concept: §FL-6.1.1
