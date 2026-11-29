# Certified Tester Acceptance Testing (CT-AcT) — Version 2019

> **Status:** current status not confirmed. The ISTQB page offers the 2019 syllabus as a download [KB#725], and a scripted text search of the fetched page found no retirement, replacement or sunset wording (a search, not a verified entry; it is logged in research/qa-up/cb3-b-absence.txt). Neither the page nor the syllabus says "current", so re-check before booking. The official name is "Certified Tester Acceptance Testing (CT-AcT)" [KB#721].
> **Level:** Specialist stream, Foundation Level syllabus (the cover reads "Specialist Syllabus, Foundation Level") [KB#722]; the Foundation Level certificate is the entry requirement [KB#726] [KB#745]   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 40 questions, pass mark 26, 60 minutes [KB#727] [KB#729] [KB#730]
> - explain how requirements, user stories, acceptance criteria and acceptance tests relate, and describe ATDD and BDD (K2) [KB#1402] [KB#1406]
> - develop acceptance criteria that meet good practices for a given user story (K3) [KB#1407]
> - apply the Gherkin language to design acceptance tests for a user story (K3) [KB#1409]
> - construct a simple BPMN/DMN model and derive acceptance tests for a coverage criterion (K3) [KB#1412] [KB#1413]
> - give examples of ISO 25010 sub-characteristics and relate usage scenarios to the four pillars of UX requirements analysis (K2) [KB#1422] [KB#1424]
> - explain high-level performance tests and why security acceptance criteria are needed (K2) [KB#1426] [KB#1416]
> - apply social and communication skills, analyze business-level discrepancies and summarize reporting (K3 and K2) [KB#1417] [KB#1418] [KB#1419]

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name / version / release date | Certified Tester Acceptance Testing (CT-AcT); the ISTQB page labels the download "v1.0 2019" and the PDF says "Version 2019"; released 21 June 2019 | [KB#721] [KB#723] [KB#724] |
| Prerequisite | the Certified Tester Foundation Level (CTFL) certificate, obtained before the exam | [KB#726] [KB#745] |
| Exam | 40 questions · 40 points · pass mark 26 · 60 minutes | [KB#727] [KB#728] [KB#729] [KB#730] |
| Pass rule and extra time | at least 65% is the general ISTQB rule (26 / 40 = 65% [calc]); 25% extra time when the exam is not in your native language | [KB#535] [KB#732] |
| Training time | no single total is printed in the syllabus: a minimum time is given for each learning objective and the total per chapter sits in the chapter heading; the five chapters add up to 600 minutes (80 + 165 + 150 + 95 + 110 [calc]) | [KB#742] [calc] |
| Learning objectives | 27 in total: 3 at K1, 19 at K2, 5 at K3 (counted from this book's objective entries in section 3 [calc]) | [calc] |
| Exam questions by level | K1 4, K2 26, K3 10 (the sum of the five chapter rows of the official exam table [calc]) | [KB#1878] [KB#1879] [KB#1880] [KB#1881] [KB#1882] |
| Business outcomes | not confirmed (the count could not be backed by a quotable span) | not confirmed |
| Scope | user acceptance testing (UAT), contractual and regulatory acceptance testing, alpha and beta testing; operational acceptance testing is not addressed | [KB#743] |
| Cognitive levels | K1, K2 and K3 only | [KB#744] |

Two numbers worth memorising now: **26 of 40**, and **ten K3 questions from only five K3 objectives** [calc], two questions each: acceptance criteria, Gherkin, the process model, the tests derived from it and social skills. That is where the exam is won.

## 2. Who it is for, and how to study this page
Acceptance testing is where the business says "yes" or "no" to a release. It sits on the border between business analysis and testing, so this certification is written for both: testers who must understand business rules and processes, and business analysts or product owners who must define testable acceptance criteria. For a fresh QA engineer it teaches the most employable habit in the field: turning a vague requirement into a measurable true-or-false statement, agreeing it with the business before coding starts, and then proving it.

How to study this page:
1. Read At a glance and the Syllabus map once to see the shape.
2. Work through the Core concepts chapter by chapter. Every objective has its own heading with its id, so a bank item can point straight to it.
3. Do the Try it and Now alone blocks with a pencil and check them against the Answer key in section 9 only afterwards.
4. Sit the practice bank (practice/ct-act.md) against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book. The calendar in section 9 says when.

## 3. Syllabus map
The syllabus has five chapters with examinable content (the five rows below [calc]). The minutes are the chapter-heading times; the exam column is quoted from the official exam table, one entry per chapter. The syllabus uses three cognitive levels: K1 Remember, K2 Understand, K3 Apply [KB#744].

| Chapter | Title | Minutes | Exam questions and levels |
|---|---|---|---|
| 1 | Introduction and Foundations | 80 [KB#734] | 6 questions, K1 = 2, K2 = 4, K3 = 0 [KB#1878] |
| 2 | Acceptance Criteria, Acceptance Tests and Experience-Based Practices | 165 [KB#735] | 10 questions, K1 = 0, K2 = 6, K3 = 4 [KB#1879] |
| 3 | Business Process and Business Rules Modeling | 150 [KB#736] | 8 questions, K1 = 0, K2 = 4, K3 = 4 [KB#1880] |
| 4 | Acceptance Testing for Non-Functional Requirements | 95 [KB#737] | 8 questions, K1 = 1, K2 = 7, K3 = 0 [KB#1881] |
| 5 | Collaborative Acceptance Testing | 110 [KB#738] | 8 questions, K1 = 1, K2 = 5, K3 = 2 [KB#1882] |

Every learning objective of the syllabus, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| AcT-1.1.1 | K1 | Recall the relationship between business goals, business needs and requirements | [KB#1401] |
| AcT-1.1.2 | K2 | Explain the relationship between requirements / user stories, acceptance criteria and acceptance tests | [KB#1402] |
| AcT-1.1.3 | K2 | Explain how the quality of requirements / user stories and acceptance criteria affects acceptance testing | [KB#1403] |
| AcT-1.2.1 | K2 | Summarize the relationship between acceptance testing activities and business analysis activities | [KB#1404] |
| AcT-1.2.2 | K2 | Explain how testers and business analysts collaborate in acceptance testing activities | [KB#1405] |
| AcT-1.2.3 | K2 | Describe Acceptance Test-Driven Development (ATDD) and Behavior-Driven Development (BDD) | [KB#1406] |
| AcT-2.1.1 | K3 | For a given requirement or user story, develop a set of acceptance criteria that meet good practices | [KB#1407] |
| AcT-2.2.1 | K2 | Explain test approaches and test techniques for acceptance testing | [KB#1408] |
| AcT-2.2.2 | K3 | Apply the Gherkin language for designing acceptance tests for a given user story | [KB#1409] |
| AcT-2.3.1 | K2 | Summarize how exploratory testing can be used for acceptance testing | [KB#1410] |
| AcT-2.3.2 | K2 | Summarize the relationship between beta testing and acceptance testing | [KB#1411] |
| AcT-3.1.1 | K3 | Construct a simple business process/rule model using BPMN and/or DMN notations | [KB#1412] |
| AcT-3.2.1 | K3 | Derive a set of acceptance tests covering a given coverage criterion from a given, simple business process/rule model (in BPMN or DMN) | [KB#1413] |
| AcT-3.3.1 | K2 | Summarize the good practices of business process and business rule modeling for acceptance testing | [KB#1414] |
| AcT-3.3.2 | K2 | Explain how business process and business rule modeling can be used for ATDD | [KB#1415] |
| AcT-4.1.1 | K2 | Give examples of ISO 25010 non-functional sub-characteristics that should be considered in acceptance tests | [KB#1422] |
| AcT-4.1.2 | K1 | Recall quality in use characteristics according to the ISO 25010 standard | [KB#1423] |
| AcT-4.2.1 | K2 | Relate different types of usage scenarios to the four pillars of UX requirements analysis | [KB#1424] |
| AcT-4.2.2 | K2 | Summarize different methods for testing usability within the respective domains of application | [KB#1425] |
| AcT-4.3.1 | K2 | Explain high-level performance tests according to given efficiency requirements | [KB#1426] |
| AcT-4.3.2 | K2 | Recognize the impact of different perspectives on performance acceptance criteria | [KB#1427] |
| AcT-4.4.1 | K2 | Explain why security acceptance criteria and related high-level security tests are required for a project in accordance with a given security requirement | [KB#1416] |
| AcT-5.1.1 | K3 | For a given situation, apply social and communication skills relevant for collaborative acceptance testing activities | [KB#1417] |
| AcT-5.2.1 | K2 | Explain how to analyze discrepancies between actual and expected outcomes at the business level in a given context | [KB#1418] |
| AcT-5.2.2 | K2 | Summarize reporting activities for acceptance testing for stakeholders | [KB#1419] |
| AcT-5.2.3 | K2 | Explain different QA techniques for acceptance testing activities | [KB#1420] |
| AcT-5.3.1 | K1 | Recall scope and objectives of tool support for acceptance testing activities | [KB#1421] |

## 4. Core concepts, explained
Each objective has its own heading with its id and level, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording. Each syllabus part opens with its size and an often-confused table: the exam swaps these pairs on purpose, so learn each pair side by side. The applied (K3) objectives carry a Worked example, a Try it and a Now alone block, in that order; their answers are in the Answer key of the Exam preparation section.

**Chapter 1: Introduction and Foundations (80 minutes) [KB#734]; exam: 6 questions, K1 = 2, K2 = 4, K3 = 0 [KB#1878]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Business goal / business need / requirement | They describe, at different levels of abstraction, what shall be achieved: the goal is the organisation's aim, the need is a specific gap or opportunity, the requirement is what the solution must do. |
| Acceptance criterion / acceptance test case | The criterion is a true-or-false statement that says what to test; the test case says how to verify it. |
| Vague requirement / testable requirement | A vague one makes testers fill the gap with assumptions; a testable one can fail. |
| ATDD / BDD | ATDD builds acceptance tests together during requirements analysis in any textual or graphic form; BDD is the form tied to the Given-When-Then Gherkin language. |
| Business analyst / tester | Different responsibilities, complementary activities: the analyst owns the business need, the tester owns the evidence that it is met. |

### AcT-1.1.1 Recall the relationship between business goals, business needs and requirements (K1) {#AcT-1.1.1}
Syllabus objective [KB#1401].

The business analyst first understands the organisation's overall goals, then describes specific needs and a business case, and only then elicits requirements for the solution. Goals, needs, business requirements and product requirements describe at different levels of abstraction what shall be achieved. In Agile the same ideas appear as features and user stories. The word "requirements" in the syllabus covers business and product requirements.

### AcT-1.1.2 Explain the relationship between requirements / user stories, acceptance criteria and acceptance tests (K2) {#AcT-1.1.2}
Syllabus objective [KB#1402].

Acceptance criteria belong to one requirement or user story and extend its definition. They are measurable statements, each either true or false, and they are the test conditions: they say what to test, not the test procedure. Acceptance test cases are derived from the criteria and say how to verify them. Business analysts and testers, with developers, should create criteria and tests together during elicitation so that "acceptable" means the same thing to all from the start.

### AcT-1.1.3 Explain how the quality of requirements / user stories and acceptance criteria affects acceptance testing (K2) {#AcT-1.1.3}
Syllabus objective [KB#1403].

If the requirement is vague or ambiguous, testers make assumptions about what stakeholders expect, the acceptance tests are flawed, and the result is rework or invalid tests that nobody notices. Testers therefore work closely with business analysts until ambiguities are resolved. For user stories the syllabus points to the INVEST checklist (Independent, Negotiable, Valuable, Estimable, Small, Testable) and to the ISO/IEC/IEEE standard on requirements engineering as sources of good practice.

### AcT-1.2.1 Summarize the relationship between acceptance testing activities and business analysis activities (K2) {#AcT-1.2.1}
Syllabus objective [KB#1404].

Requirements engineering in business analysis feeds test planning, test analysis and test design: the detailed requirements are part of the test basis, and testers can help define and verify the acceptance criteria. Solution evaluation in business analysis pairs with test implementation, execution and completion: the analyst reviews test procedures, clarifies issues, may help create business test data and may help judge results. When requirements change, both roles assess the impact together.

### AcT-1.2.2 Explain how testers and business analysts collaborate in acceptance testing activities (K2) {#AcT-1.2.2}
Syllabus objective [KB#1405].

Their common goal is the product with the highest value for the customer. Beyond joint discussions and reviews of artifacts, they can plan tests together on the basis of risk analysis, so that the right test cases are written and prioritised. Cross-training is a benefit: the more testers know about the business and the more analysts know about structured testing, the better they work together. Working in separate silos hides misunderstandings until the release is close.

### AcT-1.2.3 Describe Acceptance Test-Driven Development (ATDD) and Behavior-Driven Development (BDD) (K2) {#AcT-1.2.3}
Syllabus objective [KB#1406].

In sequential models testers design acceptance tests after the requirements are final. In Agile, criteria and tests are created during requirements analysis and backlog refinement, which applies the early testing principle. In ATDD the tests are produced together by business analysts, product owners, testers and developers. BDD uses the natural-language scripting language Gherkin in the Given-When-Then format; those statements become the acceptance tests and the basis for automation. Both treat the tests as living documentation that business people can read, and the two terms are sometimes used interchangeably.

**Chapter 2: Acceptance Criteria, Acceptance Tests and Experience-Based Practices (165 minutes) [KB#735]; exam: 10 questions, K1 = 0, K2 = 6, K3 = 4 [KB#1879]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| What / how | Criteria say what is to be achieved; they never prescribe the technical solution. |
| Requirements-based / experience-based technique | One derives tests from each criterion; the other relies on the tester's knowledge and is not driven by predefined procedures. |
| Given / When / Then | Given puts the test object in a state, When is the action, Then is the observable result. |
| Exploratory session / beta testing | A session is time-boxed, run in-house and has a charter; beta testing happens at users' own sites with no procedures and no charter. |
| Scenario / scenario outline | A scenario is one example; an outline repeats the same steps with a table of examples. |

### AcT-2.1.1 For a given requirement or user story, develop a set of acceptance criteria that meet good practices (K3) {#AcT-2.1.1}
Syllabus objective [KB#1407].

Good criteria are precise, measurable and concise; they say what is to be achieved and not how; they cover non-functional as well as functional needs; and they are reviewed (walkthrough, technical review or planning meeting). To develop them, read the story, list the behaviours that must be true or false for the business to accept it, then rewrite each draft until a reviewer can say what a failing result looks like.

*Worked example.* Story: "As a returning customer I want to reset my password so that I can get back into my account." Draft criteria and their repair:
- Draft "Reset works quickly." Problem: not measurable. Rewritten: the reset e-mail arrives within 60 seconds of the request in 95 % of cases under normal load.
- Draft "The system sends a secure token using JWT." Problem: names the solution. Rewritten: the reset link works once and expires 30 minutes after it is issued.
- Draft "Users can reset." Problem: vague, not true or false. Rewritten: a registered address gets a reset e-mail; an unregistered address shows the same on-screen message and no e-mail is sent.
- Missing: a non-functional criterion. Added: the form is usable with a screen reader, and a new password of fewer than 12 characters shows an error message.

*Try it.* Story: "As a librarian I want to see overdue loans so that I can send reminders." Draft criterion: "The overdue list is easy to use and shows the right books." Finish: name the two defects of the draft, then write two rewritten criteria, one functional and one non-functional, each true or false.

*Now alone.* Story: "As a shopper I want to filter products by price so that I only see what I can afford." Write four acceptance criteria that meet the good practices, including one non-functional criterion, and mark which of them would fail the "what, not how" rule if you had written it as "use an indexed SQL query".

### AcT-2.2.1 Explain test approaches and test techniques for acceptance testing (K2) {#AcT-2.2.1}
Syllabus objective [KB#1408].

Requirements-based testing derives test cases from each criterion with the black-box techniques of the Foundation syllabus, such as equivalence partitioning and boundary value analysis. It is complemented by business-process-based testing (possibly with decision tables), experience-based testing, risk-based testing and model-based testing. Traceability between requirement or story, criterion and test case is maintained so that coverage can be reported.

### AcT-2.2.2 Apply the Gherkin language for designing acceptance tests for a given user story (K3) {#AcT-2.2.2}
Syllabus objective [KB#1409].

Gherkin phrases acceptance tests declaratively: Given the situation, When an action on the system, Then the observable result (And continues a step). Steps talk about user actions and business outcomes, not about buttons or colours, so the scenarios survive a redesign and can drive automation through keyword-driven testing. A scenario outline with an examples table covers many data rows with one scenario.

*Worked example.* The password story as a feature file:

```gherkin
Feature: Password reset

  Scenario: Registered user requests a reset
    Given a registered customer
    When the customer requests a password reset
    Then a reset e-mail is sent within 60 seconds
    And the reset link expires 30 minutes after it was issued

  Scenario: Unregistered address gives no clue
    Given no customer is registered with the address
    When someone requests a password reset for that address
    Then the same confirmation message is shown as for a registered address
    And no e-mail is sent

  Scenario Outline: New password length
    Given the customer opened a valid reset link
    When the customer enters a new password of <length> characters
    Then the password is <result>

    Examples:
      | length | result   |
      | 11     | rejected |
      | 12     | accepted |
      | 64     | accepted |
      | 65     | rejected |
```

*Try it.* Story: "As a member I want free shipping on orders of 100 or more so that I am encouraged to buy more." The first scenario is given: Given a member with a basket worth 100 / When the member opens the checkout / Then shipping costs nothing. Finish: write a second scenario for a basket just below the threshold and turn both into one scenario outline with an examples table of three rows.

*Now alone.* Story: "As a customer I want to cancel an order that has not shipped so that I am not charged." Write one scenario for a cancellable order and one for an order already shipped, using only user actions and visible results (no field names, no buttons).

### AcT-2.3.1 Summarize how exploratory testing can be used for acceptance testing (K2) {#AcT-2.3.1}
Syllabus objective [KB#1410].

Exploratory testing is experience-based and not driven by detailed predefined procedures. It runs in uninterrupted, time-boxed sessions: the tester learns the product, designs tests, performs them and interprets the results. Testers can be domain experts who do not know the product. Good practice is a test charter (purpose, target, scope, setup, duration and tactics such as the user type to simulate), sessions in pairs or teams, and use as a complement to formal techniques for fast feedback on new features.

### AcT-2.3.2 Summarize the relationship between beta testing and acceptance testing (K2) {#AcT-2.3.2}
Syllabus objective [KB#1411].

Beta testing is acceptance testing by potential or existing users at their own location, often for off-the-shelf or SaaS products. It has no predefined procedures or charter and is usually undocumented except for the findings. It finds defects in varied real configurations and can avoid costly hotfixes, but it is not systematic or measurable, guarantees no set of covered requirements and comes late. Acceptance testing must therefore not be limited to beta testing.

**Chapter 3: Business Process and Business Rules Modeling (150 minutes) [KB#736]; exam: 8 questions, K1 = 0, K2 = 4, K3 = 4 [KB#1880]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| BPMN / DMN | BPMN models the workflow (tasks, gateways, events); DMN models decisions and business rules as decision tables. |
| Path / rule | A path is a route through the process; a rule is one column or row of a decision table. |
| Coverage item / coverage criterion | The item is the thing counted (a path, a rule, a story); the criterion is the target (every item at least once). |
| Gherkin / process model | Both are living documentation; the model adds a picture of the workflow, which is what supports visual ATDD. |
| Simple model / full model | For the exam a simple model has few modelling elements and uses only the element types of the syllabus. |

### AcT-3.1.1 Construct a simple business process/rule model using BPMN and/or DMN notations (K3) {#AcT-3.1.1}
Syllabus objective [KB#1412].

Organisations want business process assurance: order-to-cash, on-boarding or production planning must run without disruption. The syllabus uses a subset of BPMN for workflows (start and end events, tasks, gateways, sequence flows) and DMN for decisions and business rules as decision tables. To construct a model, name the start and end events, list the tasks in order, add a gateway wherever the flow splits, and move every rule-heavy decision into a table whose rows have mutually exclusive conditions.

*Worked example.* Process text: a webshop receives an order and checks stock. If the item is out of stock the customer is notified and the process ends. Otherwise a discount is applied, payment is taken and, if payment succeeds, the order ships; if payment fails, the process ends with a failure notice.
- Events: start "order received"; end "order shipped"; end "customer notified"; end "payment failed".
- Tasks, in order: check stock; apply discount (business rule task); take payment; ship order; notify customer.
- Gateways: exclusive gateway after "check stock" (in stock / out of stock) and exclusive gateway after "take payment" (success / failure).
- Decision table for the discount task: customer type (standard or gold) against order total (below 100 or at least 100) gives four rules with the discounts 0, 5, 10 and 15 percent; the conditions do not overlap, so every input matches exactly one rule.

*Try it.* Process text: a clerk receives a leave request. If the remaining leave balance is smaller than the days requested, the request is rejected. Otherwise the manager approves or rejects it; an approved request is booked in the calendar. Finish the model: list the events, tasks and gateways, and say how many end events it needs.

*Now alone.* Model this process: a customer submits a refund request; the system checks whether the purchase is within 30 days; within 30 days a refund below 50 is approved automatically and a larger refund goes to a supervisor; outside 30 days the request is declined. Give events, tasks, gateways and a decision table for the approval rule.

### AcT-3.2.1 Derive a set of acceptance tests covering a given coverage criterion from a given, simple business process/rule model (in BPMN or DMN) (K3) {#AcT-3.2.1}
Syllabus objective [KB#1413].

Agree the coverage items first: user stories, requirements or risks annotated on the model; decisions (rules) in the decision tables; user scenarios (different paths); or all paths, usually without loops. Full coverage means every occurrence of the chosen item is exercised at least once, and criteria can be combined, for example all paths of the main scenario but one path of each alternative. Because one test can cover a path and a rule at once, the minimum number of tests for a combined criterion is usually smaller than the sum of the items.

*Worked example.* Use the webshop model of the previous objective: three paths without loops (P1 in stock and payment succeeds, P2 in stock and payment fails, P3 out of stock) and the four discount rules R1 to R4, which are all on the paths through the discount task, that is P1 and P2.
- Criterion "all paths": 3 tests, one per path.
- Criterion "all rules": 4 tests with inputs that hit R1, R2, R3 and R4, for example standard 50, standard 100, gold 99.99, gold 150.
- Combined "all paths and all rules": the four rule tests all run along P1 (payment succeeds), then one test for P2 and one for P3, so 6 tests, not 3 + 4 = 7.
- Standard 100 also tests the boundary of the order total.

*Try it.* A process has two paths without loops. Only one path contains a business rule task, whose decision table has three rules. Finish: how many tests does "all paths and all rules" need at minimum, and which path carries how many?

*Now alone.* A model has four paths without loops, A to D. Paths A and B pass through a rule task with five rules; paths C and D do not. Give the minimum number of tests for "all paths and all rules" and say which paths carry how many tests. Then give the number for "all paths" alone.

### AcT-3.3.1 Summarize the good practices of business process and business rule modeling for acceptance testing (K2) {#AcT-3.3.1}
Syllabus objective [KB#1414].

Model only what is going to be tested; use decision tables for rule-heavy flows; keep the diagram simple and push detail into sub-processes; model collaboratively and review the result with the business; annotate the diagram with links to stories and risks so that priorities and traceability are visible.

### AcT-3.3.2 Explain how business process and business rule modeling can be used for ATDD (K2) {#AcT-3.3.2}
Syllabus objective [KB#1415].

The model can serve as the shared acceptance test design in visual ATDD: the team agrees the picture, derives the tests from it before the build, and uses it again to decide which regression tests to run when requirements change. Like Gherkin it is living documentation; its added value is that the whole workflow is visible at once.

**Chapter 4: Acceptance Testing for Non-Functional Requirements (95 minutes) [KB#737]; exam: 8 questions, K1 = 1, K2 = 7, K3 = 0 [KB#1881]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Product quality / quality in use | Product quality characteristics describe the system; quality in use describes the outcome of a user's interaction with it. |
| Usability / user experience | Usability is effectiveness, efficiency and satisfaction in a context of use; UX adds aesthetic and emotional factors. |
| Expert review / think-aloud | An expert checks the interface against heuristics; users speak their actions and impressions aloud while they use it. |
| User / business / technical perspective | Perceived response time; concurrent users, scenarios and expected times; bandwidth, CPU, RAM, balancing and caching. |
| Load / stress / endurance | Expected workload; beyond-expected workload; sustained workload over time. |

### AcT-4.1.1 Give examples of ISO 25010 non-functional sub-characteristics that should be considered in acceptance tests (K2) {#AcT-4.1.1}
Syllabus objective [KB#1422].

Non-functional failures cause dissatisfaction, lost sales, rejection and liability, so acceptance covers them. The product quality model of the ISO standard has the characteristics performance efficiency, compatibility, usability, reliability, security, maintainability and portability, each with sub-characteristics: for example time behaviour, resource utilization and capacity under performance efficiency, or confidentiality, integrity, non-repudiation, accountability and authenticity under security. An acceptance strategy chooses and prioritises the ones the business cares about.

### AcT-4.1.2 Recall quality in use characteristics according to the ISO 25010 standard (K1) {#AcT-4.1.2}
Syllabus objective [KB#1423].

Quality in use has five characteristics related to the outcome of an interaction with a system: effectiveness, efficiency, satisfaction, freedom from risk and context coverage. They are particularly helpful in acceptance testing because they describe the user's experience.

### AcT-4.2.1 Relate different types of usage scenarios to the four pillars of UX requirements analysis (K2) {#AcT-4.2.1}
Syllabus objective [KB#1424].

The four pillars are user analysis (who the users are: skills, background, characteristics, personas), task analysis (which functions and user behaviour are needed, for example by use cases and scenarios), context analysis (where and under what conditions the product is used: light, movement, stress, device) and competition analysis (what competitors do well). Match a scenario to the pillar it informs: "a nurse uses the tablet while walking and wearing gloves" is context; "a first-time user with little technical skill" is user. Accessibility belongs here too, since human limitations must be considered when criteria and tests are designed.

### AcT-4.2.2 Summarize different methods for testing usability within the respective domains of application (K2) {#AcT-4.2.2}
Syllabus objective [KB#1425].

Five approaches are named: checklist-based evaluations by users, expert reviews against heuristics, walkthrough and think-aloud techniques, biometrics-based evaluations (for example eye movement recording) and log-file analysis of how users really behaved. Choose by what you need: quick expert findings, users' own words, objective attention data, or evidence from real usage after release.

### AcT-4.3.1 Explain high-level performance tests according to given efficiency requirements (K2) {#AcT-4.3.1}
Syllabus objective [KB#1426].

A performance test simulates concurrent users or transactions with tools to create a workload close to real use, measures the response times of key elements (web server, application server, database) and compares them with pre-defined requirements; memory, input/output and CPU can be measured as well. The cycle of test, analysis and improvement repeats until the target is reached. Types are load, stress and endurance (stability) tests, and the workload model can be steady state, increasing, scenario-based or artificial. In acceptance testing these tests are mostly addressed in operational acceptance by the operating teams, but analysts and testers help write objective criteria.

### AcT-4.3.2 Recognize the impact of different perspectives on performance acceptance criteria (K2) {#AcT-4.3.2}
Syllabus objective [KB#1427].

Performance criteria must address three perspectives. User: perceived response time, since users abandon a site that is too slow. Business: the number of concurrent users, the kinds of scenarios and the expected response times, which also vary with location and time zone. Technical: bandwidth, CPU, RAM, load balancing and caching. A criterion written from one perspective only leaves the other two unchecked.

### AcT-4.4.1 Explain why security acceptance criteria and related high-level security tests are required for a project in accordance with a given security requirement (K2) {#AcT-4.4.1}
Syllabus objective [KB#1416].

Use the organisation's security policy as the basis. Assess the value of the information and prioritise the security risks; define measurable criteria for authentication, authorization and accounting, input sanitization, cryptography and privacy; write high-level security test cases (context, main steps, expected result) from the requirements and criteria; some are run by the acceptance tester and others by specialised security testers, depending on technical complexity. Without such criteria a security requirement stays an intention that nobody can accept or reject.

**Chapter 5: Collaborative Acceptance Testing (110 minutes) [KB#738]; exam: 8 questions, K1 = 1, K2 = 5, K3 = 2 [KB#1882]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Defect priority / business impact | Impact is judged with the analyst from the process path and the rule that was wrongly implemented; priority is the order of fixing. |
| Release / release with reservations / reject | Release when criteria are met; with reservations when known errors have communicated workarounds; reject until critical defects are fixed and retested. |
| Test summary report / defect report | The summary reports results and the impact of open defects to stakeholders; a defect report describes one failure. |
| Review / traceability | Reviewing checks the quality of criteria, cases and reports; bi-directional traceability enables coverage analysis. |
| Tool for requirements / tool for tests | Requirements, Agile project, process management and model-based testing tools support the analyst side; test management, automation and defect tools support the tester side. |

### AcT-5.1.1 For a given situation, apply social and communication skills relevant for collaborative acceptance testing activities (K3) {#AcT-5.1.1}
Syllabus objective [KB#1417].

The audience is varied: business analysts, technical analysts, testers, business representatives, sponsors and automation specialists. Useful means are serious games, role playing and workshops; useful attitudes are building trust, talking openly, sharing a vision, defusing problems with positive communication and principled negotiation (separate people from the problem, focus on interests, generate options, use objective criteria). To apply them, read the situation, name the people involved, pick the technique that fits and state the first sentence you would say.

*Worked example.* Situation: the product owner says "the report is wrong", the developer says "it matches the specification", and the tester has a failed acceptance test. Application:
- Separate the people from the problem: state the facts first, "the total on the report differs from the total on the order".
- Focus on interests: the owner wants correct figures, the developer wants a stable release.
- Use an objective criterion: the acceptance criterion agreed for the report.
- Choose the means: a short workshop with the analyst, run around the shared criterion rather than around opinions.

*Try it.* Situation: a business representative rejects a test result with "your test is not realistic" and leaves the workshop. Finish: name the technique you would use before the next meeting, the interest behind the objection, and one objective criterion you would propose.

*Now alone.* Situation: two stakeholders each want their own feature to be accepted first, and the sponsor is unavailable. Describe how you apply principled negotiation in four steps, and which means (serious game, role playing or workshop) fits best and why.

### AcT-5.2.1 Explain how to analyze discrepancies between actual and expected outcomes at the business level in a given context (K2) {#AcT-5.2.1}
Syllabus objective [KB#1418].

Defect analysis is joint. The tester identifies which acceptance criteria are not satisfied; the business analyst helps assess the business impact and priority (low, medium, high or critical) by following the paths of the process model and finding the business rule that was implemented wrongly. The question to answer is not only "what broke" but "what does this mean for the business".

### AcT-5.2.2 Summarize reporting activities for acceptance testing for stakeholders (K2) {#AcT-5.2.2}
Syllabus objective [KB#1419].

Reports use the language of the audience, metrics and a test summary report with the impact of open defects. The decision offered is one of three: release as it is; release with reservations (known errors with workarounds are communicated to users and support, and a risky feature may be left out); or reject until critical defects are fixed and retested.

### AcT-5.2.3 Explain different QA techniques for acceptance testing activities (K2) {#AcT-5.2.3}
Syllabus objective [KB#1420].

Quality assurance activities include reviewing the acceptance criteria and test cases, maintaining traceability (bi-directional traceability enables coverage analysis) and reviewing test reports. They prevent weak criteria from reaching the test phase.

### AcT-5.3.1 Recall scope and objectives of tool support for acceptance testing activities (K1) {#AcT-5.3.1}
Syllabus objective [KB#1421].

Tool categories named: requirements management, Agile project management, business process management, test management and automation, model-based testing and defect management. Tools support the work; they do not replace the shared understanding the previous chapters build.

## 5. How it is done in practice — step by step
A first-day procedure for a new user story, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer with yes or no. Section 6 runs one story through the same steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Join refinement and write criteria | the story, the product owner and a developer | acceptance criteria that are precise, measurable, concise, true or false, with at least one non-functional criterion | every criterion says what and not how, and a reviewer can state what a failing result looks like |
| 2. Choose techniques | the criteria | for each criterion a technique: equivalence partitioning and boundary values for simple rules, a decision table for rule-heavy logic, process paths for flows, a charter for unknown territory | every criterion names a technique |
| 3. Write the scenarios | the criteria and techniques | Given-When-Then scenarios (an outline for data rows), tagged with the story id | a business analyst has reviewed them and no step names a screen element |
| 4. Model the critical flow | the process text and the rules | a BPMN workflow and a DMN table, with agreed coverage items | the business has reviewed the model and the minimum test list is derived from it |
| 5. Plan non-functional acceptance | the quality characteristics that matter | performance criteria from the user, business and technical perspectives; security criteria with the security specialists | each criterion is measurable and has an owner |
| 6. Execute | scenarios, a build and the charter | automated scenario results, exploratory session notes, UAT results | every planned test has a logged result |
| 7. Analyze defects together | failed tests, the model | each failure tied to a criterion, a path, a rule and a business impact | the analyst has agreed the impact and priority |
| 8. Report | all results and the open defects | a report in business language with a recommendation: release, release with reservations, or reject | the decision maker can answer "can we release?" from the report alone |
| 9. Maintain | changed requirements | updated criteria, scenarios and models, and regression tests selected from the model | every changed criterion has a changed test |

Tools that fit: a tracker for stories and defects, a test management tool or a shared repository for scenarios, and an automation framework that reads Gherkin once it is stable.

## 6. Illustrative case study
*Illustrative scenario, not a real company.*

**Context.** A fictional textile firm is replacing its order-management system. Business users must sign off before go-live.

**Problem.** Requirements were free text. In the first demo finance rejected the discount logic and the warehouse said the stock check was not what had been agreed. Testers had been writing cases from the text and were guessing.

*Worked example.* One story run through the steps of section 5 (all data is illustrative):
1. **Criteria.** A joint workshop rewrites the vague sentence "Gold customers get a good discount" into criteria such as "a gold customer with an order of at least 100 gets 15 %" and "a standard customer below 100 gets 0 %". Done when: a reviewer can say what failing looks like for each.
2. **Techniques.** The discount is rule-heavy, so a decision table; the stock check is flow-heavy, so process paths; the warehouse scanner is unknown territory, so an exploratory charter.
3. **Scenarios.** Eight Gherkin scenarios and one outline with four rows are attached to the story and reviewed by the analyst.
4. **Model.** The analyst and tester draw the order process (two exclusive gateways) and the four-rule discount table; the finance lead finds two missing rules. Coverage "all paths and all rules" gives 6 tests where separate counting would give 7.
5. **Non-functional.** Performance criteria are written from three viewpoints: page load for users, concurrent order clerks at month end for the business, database CPU for the technical side.
6. **Execute.** The scenarios run in the pipeline; two exploratory sessions with warehouse staff reveal a barcode scanner behaviour no document mentioned.
7. **Analyze.** A failed test is traced to the gold-customer rule at the boundary of 100; the analyst agrees it is high impact.
8. **Report.** Open defects are listed with their business impact; the recommendation is release with reservations because one report layout defect has a workaround.
9. **Maintain.** When a rule changes, the table is updated and the tests derived from it are re-selected.

**Outcome.** The sign-off meeting became a check against an artefact everybody had reviewed instead of an argument about opinions; one layout defect went live with a documented workaround.

**Lesson.** Criteria and models written together before the build turned business opinion into tests that could fail.

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Vague criteria ("fast", "user-friendly") | Writing them quickly | Make each criterion true or false with a measure | You cannot say what a failing result looks like |
| Criteria that prescribe the solution | Developers write them | Ask "what", not "how" | Criteria mention frameworks or tables |
| Testers and analysts work in silos | Separate teams and timelines | Joint refinement and joint review of models and criteria | Surprises at the demo |
| Gherkin tied to screen elements | Copying recorded scripts | Write user actions and outcomes | Scenarios break on every redesign |
| Relying on beta testing only | It is cheap and feels real | Systematic acceptance tests from criteria plus beta | Nobody can say which requirements are covered |
| Ignoring non-functional criteria | The business only talks features | Add a quality-in-use and quality-characteristics checklist to every refinement | The first complaints are about speed or access |
| Reporting in technical language | Copying the defect tool output | Translate to business impact; use the summary report | Managers ask "so can we release?" |
| Models with everything in them | Wanting to be complete | Model only what you test; use sub-processes | Diagrams nobody reviews |
| Performance criteria from one viewpoint | The first requirement mentions only users | State user, business and technical measures | The criterion has no load figure or no resource limit |

## 8. Mentor notes for a fresh QA engineer
**Learn first:** Given-When-Then and "a criterion is a true-or-false statement". Then the BPMN basics: task, gateway, start and end event.

**Practise this week:** take three open stories on your team, rewrite their acceptance criteria as measurable statements and show them to the product owner. Draw one process on paper and count its paths.

**A mistake juniors make:** writing the acceptance tests after the code is done, from the finished screen. The tests should exist before the build, because the point is to agree what acceptable means.

**How to show this at work:** bring a one-page model with annotated stories and the derived test list to a refinement session; ask the business to confirm the rules, not the test steps.

## 9. Exam preparation
Format: 40 questions, 40 points, pass mark 26, 60 minutes [KB#727] [KB#728] [KB#729] [KB#730]. That is 90 seconds a question [calc].

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are about twice the training minutes divided by 60, rounded to the half hour [calc]:

| Chapter | Hours | Focus |
|---|---|---|
| 1 Introduction and Foundations | 2.5 [calc] | goal, need, requirement; criterion versus test case; ATDD versus BDD |
| 2 Criteria, tests, experience-based | 5.5 [calc] | rewrite criteria; write Gherkin; charter versus beta |
| 3 Process and rule modeling | 5 [calc] | build a small model, count paths and rules, derive the minimum tests |
| 4 Non-functional | 3 [calc] | ISO characteristics, four pillars, three performance perspectives |
| 5 Collaborative | 3.5 [calc] | negotiation means, defect analysis, the three release decisions |

**Spaced calendar, six weeks** (our suggestion). The study hours total 19.5 [calc]. Recall cells of 15 minutes come out of the week's hours: redo the closed-book Recall prompts of a chapter a week and three weeks after you first studied it [calc].

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 4 [calc] | chapter 1 and the start of chapter 2 | none | the Try it blocks of what you studied |
| 2 | 4 [calc] | rest of chapter 2 | chapter 1 prompts | the Now alone blocks of chapter 2 |
| 3 | 4 [calc] | chapter 3 | chapter 2 prompts | model drills: count paths and rules by hand |
| 4 | 3.5 [calc] | chapter 4 and chapter 5 | chapters 1 and 2 prompts, mixed | the Try it blocks of chapter 5 |
| 5 | 2 [calc] | none | chapters 3 to 5 prompts, mixed | the practice bank, one sitting, then review every error |
| 6 | 2 [calc] | none | the objectives in your error log | the official sample exam, timed |

**Error log** (copy it, one row per wrong answer on the bank or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ct-act-__ | AcT-_.___ | | |

**Ready when:** the bank sitting scores at least 32 of 40 [calc] (80 %, above the pass mark because this bank is easier than the real exam), no objective has two open rows in the error log, and the official sample exam, sat timed, reaches the pass mark of 26 points [KB#729]. A score on this bank is not a score on the exam.

**Traps in the wording.** "Which is NOT...", "BEST describes", "MOST correct". Model items give a process or a table and ask for a count: derive it yourself before you read the options. Pairs swapped on purpose are in the often-confused tables of section 4.

Practice: the original bank in practice/ct-act.md follows the official chapter and level table [KB#1878] [KB#1879] [KB#1880] [KB#1881] [KB#1882]; its key and the reason for every wrong option are in practice/ct-act.key.md. The official sample exam (link only, questions are copyrighted): https://istqb.org/?sdm_process_download=1&download_id=3586

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. Which statement is an acceptance criterion in the syllabus sense? a) Use a cache for sessions.   b) A search for an existing product name lists it first within two seconds.   c) The login button is blue.   d) Developers write unit tests.

*Try it.* Taster 2. A process has two sequential exclusive gateways, each with two branches that rejoin before the next one. How many paths without loops are there? a) 2   b) 3   c) 4   d) 8

*Try it.* Taster 3. A decision table has 4 rules. The process has 3 paths, and the rule task lies on only one of them. What is the minimum number of tests for all paths and all rules? a) 4   b) 6   c) 7   d) 12

*Try it.* Taster 4. Why must acceptance testing not be limited to beta testing? a) Beta testing is forbidden for SaaS.   b) Beta testing needs a charter.   c) Beta testing is not systematic or measurable and comes late.   d) Beta testing cannot find defects.

*Try it.* Taster 5. After UAT two defects remain open, both with workarounds, none critical. Which release decision fits? a) Reject   b) Release with reservations   c) Release as it is without telling support   d) Postpone the exam

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. It is measurable, true or false, and says what, not how.
- 2: c. Two choices at each of two gateways give four routes.
- 3: b. The path with the rule task runs four times, one per rule, and each of the other two paths runs once.
- 4: c. Beta testing guarantees no coverage of requirements and is late.
- 5: b. Known errors with workarounds are communicated to users and support.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- AcT-2.1.1: Try it: "easy to use" is not measurable and "the right books" is vague; for example "the list shows every loan more than 14 days past its due date" and "the list loads in two seconds for 500 overdue loans". Now alone: for example "only products priced within the chosen range are shown", "an empty result shows a message", "a minimum above the maximum shows an error", "the filtered list loads within two seconds"; the SQL wording would break the what-not-how rule.
- AcT-2.2.2: Try it: Given a member with a basket worth 99.99 / When the member opens the checkout / Then shipping costs 5; the outline has the columns basket and shipping with three rows. Now alone: one scenario where an unshipped order is cancelled and the refund is announced, one where a shipped order cannot be cancelled and a message says so.
- AcT-3.1.1: Try it: events: start "request received", end "request rejected", end "leave booked", end "request rejected by manager" (three end events if the two rejections are kept apart); tasks: check balance, decide, book in calendar; gateways: balance check and manager decision. Now alone: start "refund requested"; tasks: check purchase age, decide refund; gateways: within 30 days, then amount; decision table: amount below 50 gives automatic approval, otherwise supervisor.
- AcT-3.2.1: Try it: 3 tests on the path with the rule task plus 1 on the other path = 4 tests. Now alone: 5 tests on paths A and B in total (for example 3 on A and 2 on B) plus 1 each on C and D = 7 tests; "all paths" alone needs 4.
- AcT-5.1.1: Try it: principled negotiation; the interest is probably confidence in the data used; propose a joint review of one real production case against the criterion. Now alone: separate people from the problem, ask for each side's interest, generate options such as splitting the release or ordering by business value, and decide with an objective criterion such as risk; a workshop fits best because both stakeholders are present.

## 10. Sources
1. ISTQB — Certified Tester Acceptance Testing (CT-AcT) certification page — https://istqb.org/certifications/certified-tester-acceptance-testing-ct-act/ — retrieved 2026-10-15 — supports [KB#721] [KB#725] [KB#727] [KB#728] [KB#729] [KB#730].
2. ISTQB — CT-AcT Syllabus, Version 2019 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3585 — retrieved 2026-10-15 — supports [KB#722] [KB#723] [KB#724] [KB#726] [KB#734] [KB#735] [KB#736] [KB#737] [KB#738] [KB#742] [KB#743] [KB#744] [KB#745] and the 27 objective entries of section 3.
3. ISTQB — Exam Structures and Rules v1.2 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3829 — retrieved 2026-10-15 — supports [KB#732] [KB#535].
4. ISTQB — Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1878] [KB#1879] [KB#1880] [KB#1881] [KB#1882].
5. ISTQB — CT-AcT Sample Exam A, Questions v1.3 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3586 — retrieved 2026-10-16.
6. Research checkpoint research/ct-act.md; raw text research/_raw/ct-act/. Worked examples are original teaching material built on the syllabus's rules; they are not syllabus text.

## Recall sheet
Closed-book prompts, ten per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Introduction and Foundations** [KB#734]

- a) Put goal, need, business requirement in order of abstraction and say what they describe.
- b) Is an acceptance criterion a test condition or a test case?
- c) Name the two values a criterion can take.
- d) Who should create criteria and tests together, and when?
- e) What happens when a requirement is vague?
- f) What does INVEST stand for?
- g) Which business analysis activity pairs with test design?
- h) Which business analysis activity pairs with test execution?
- i) How do ATDD and BDD differ?
- j) What does "living documentation" mean?

**Chapter 2: Acceptance Criteria, Acceptance Tests and Experience-Based Practices** [KB#735]

- a) Name three good practices for acceptance criteria.
- b) Why must a criterion not name the technical solution?
- c) Which black-box techniques derive tests from criteria?
- d) What does traceability connect?
- e) Say Given, When and Then in one phrase each.
- f) What does a scenario outline add to a scenario?
- g) What is a test charter and what does it contain?
- h) What is a session in exploratory testing?
- i) Give two strengths and two weaknesses of beta testing.
- j) Why is beta testing alone not enough?

**Chapter 3: Business Process and Business Rules Modeling** [KB#736]

- a) What does BPMN model and what does DMN model?
- b) Name three BPMN element types.
- c) What is a business rule task?
- d) What makes a model simple for the exam?
- e) Name four possible coverage items.
- f) What does full coverage of a chosen item mean?
- g) Why does a combined criterion need fewer tests than the sum?
- h) Name three good practices for process modeling.
- i) What does the model add to Gherkin for ATDD?
- j) How does a model help when a requirement changes?

**Chapter 4: Acceptance Testing for Non-Functional Requirements** [KB#737]

- a) Name the seven product quality characteristics.
- b) Name the five quality in use characteristics.
- c) What is the difference between usability and user experience?
- d) Name the four pillars of UX requirements analysis.
- e) Name the five usability testing methods.
- f) Which tests simulate concurrent users and what do they compare with?
- g) Name the three types of performance test.
- h) Name the three perspectives of performance criteria.
- i) Who mostly runs performance tests in acceptance testing, and why do analysts still help?
- j) What must a security acceptance criterion be, and who may run the tests?

**Chapter 5: Collaborative Acceptance Testing** [KB#738]

- a) Name four means for building collaboration.
- b) Name the four ideas of principled negotiation.
- c) Who finds the unsatisfied criteria in defect analysis, and who helps judge business impact?
- d) What scale does the syllabus use for business priority?
- e) Why does a report use the language of the audience?
- f) Name the three release decisions.
- g) When is release with reservations the right decision?
- h) Name two QA activities for acceptance testing.
- i) What does bi-directional traceability enable?
- j) Name four tool categories.

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#734]

a) goal (organisation's aim), then need (specific gap), then requirement (what the solution must do): different levels of abstraction describing what shall be achieved; b) a test condition: it says what to test; c) true or false; d) business analysts, testers and developers, during requirements elicitation; e) testers make assumptions and the tests may be flawed, causing rework or invalid tests; f) Independent, Negotiable, Valuable, Estimable, Small, Testable; g) requirements engineering; h) solution evaluation; i) ATDD builds tests together in any textual or graphic form, BDD uses Gherkin in Given-When-Then; j) the tests can be read and understood by business people and stay current as a description of the product.

**Chapter 2** [KB#735]

a) precise, measurable, concise; say what not how; cover non-functional needs; reviewed; b) the criterion must stay valid whatever the implementation and must be reviewable by the business; c) equivalence partitioning and boundary value analysis; d) requirements or stories, criteria and test cases; e) the state, the action, the observable result; f) one scenario repeated over a table of examples; g) a short plan for a session: purpose, target, scope, setup, duration, tactics; h) uninterrupted, time-boxed testing in which the tester learns, designs, performs and interprets; i) finds defects in real configurations and avoids costly hotfixes; but not systematic or measurable and late; j) it guarantees no coverage of requirements.

**Chapter 3** [KB#736]

a) BPMN the workflow, DMN decisions and rules as tables; b) tasks, gateways, events; c) a task that applies a decision table; d) few elements and only the element types of the syllabus; e) stories, requirements or risks; decisions or rules; user scenarios; all paths; f) every occurrence of the item is covered at least once; g) one test can cover a path and a rule at once; h) model only what is tested; use decision tables for rule-heavy flows; keep it simple with sub-processes; model and review collaboratively; annotate with stories and risks; i) a picture of the workflow, so visual ATDD is possible; j) it shows what to re-test and which regression tests to choose.

**Chapter 4** [KB#737]

a) performance efficiency, compatibility, usability, reliability, security, maintainability, portability; b) effectiveness, efficiency, satisfaction, freedom from risk, context coverage; c) UX adds aesthetic and emotional factors to usability; d) user, task, context, competition analysis; e) checklist-based evaluation, expert review, walkthrough and think-aloud, biometrics, log-file analysis; f) performance tests; the measured response times against the pre-defined requirements; g) load, stress, endurance (stability); h) user, business, technical; i) the operating teams mostly, but analysts and testers write objective criteria; j) measurable; the acceptance tester or specialised security testers.

**Chapter 5** [KB#738]

a) serious games, role playing, workshops, trust-building and open talk; b) separate people from the problem, focus on interests, generate options, use objective criteria; c) the tester; the business analyst; d) low, medium, high, critical; e) because the audience decides on business impact, not on technical detail; f) release, release with reservations, reject; g) known errors with workarounds, communicated to users and support; h) reviewing criteria and test cases; maintaining traceability; reviewing reports; i) coverage analysis in both directions; j) requirements management, Agile project management, business process management, test management and automation, model-based testing, defect management.
