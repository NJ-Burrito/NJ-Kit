# Certified Tester Model-Based Tester (CT-MBT) v1.1

> **Status:** current as far as the issuer's page shows: it offers "ISTQB CT-MBT Syllabus v1.1" for download [KB#327], and a text search of the fetched page found no sunset, retirement or replacement notice (a search logged in research/qa-up/cb5-b-absence.txt, not a verified entry). The syllabus in force is v1.1 of 2024-02-23; v1.0 was dated 2015-10-23, both marked "General release version" [KB#325]. ISTQB lists the certification as "Certified Tester Model-Based Tester (CT-MBT)"; the syllabus title reads "Certified Tester Model-Based Testing (CT-MBT) Syllabus V1.1" [KB#323].
> **Level:** Specialist   ·   **Last checked:** 2026-10-16
>
> **By the end you can**
> - recall the exam facts: 40 questions, 40 points, pass mark 26 points, 60 minutes [KB#330] [KB#332] [KB#334] [KB#337]
> - describe the benefits of MBT and the four misleading expectations and pitfalls that go with it (K2)
> - tell a system model, an environment (usage) model and a test model apart, and name the quality characteristics of an MBT model (K2, K1)
> - develop a simple workflow model and a simple state transition model with fewer than 15 elements (K3) [KB#1575] [KB#1576]
> - classify the families of test selection criteria and generate tests from a model for a given objective (K2, K3)
> - apply a given selection criterion to a model, and combine criteria by composition or addition (K3)
> - explain high-level and low-level test cases, offline and online execution, and the test adaptation layer, and update a model after a change (K2, K3)
> - describe ROI factors, cost factors and KPIs of an MBT deployment (K2, K1)

## 1. At a glance

| Item | Value | Source |
|---|---|---|
| Official name / code / version | Certified Tester Model-Based Tester (CT-MBT), syllabus v1.1 | [KB#323] |
| Release dates | v1.1 released 2024-02-23; v1.0 was dated 2015-10-23 | [KB#325] |
| Prerequisite to sit it | the Certified Tester Foundation Level certificate | [KB#329] |
| Recommended, not required | at least a minimal background in software development or testing, such as six months of experience, and an ISTQB-accredited course | [KB#357] |
| Exam | 40 questions · 40 points (one point each) · pass mark 26 points · 60 minutes | [KB#330] [KB#332] [KB#334] [KB#337] |
| Pass rule | 26 / 40 = 65% [calc] | [calc] |
| Extra time | +25% for candidates not examined in their native language | [KB#337] |
| Minimum training time required by the syllabus | 725 minutes (12 hours 05 minutes) across five chapters | [KB#340] |
| Learning objectives | 36 in total: 9 K1, 22 K2, 5 K3 (counted from section 3 of this page [calc]; the syllabus prints no total) | [calc] |
| Business outcomes | 5 (MBT-BO1 to MBT-BO5) | [KB#341] |
| Examined levels | all content is examinable at K1 level except the Introduction and the Appendices; the levels used are K1, K2 and K3; the keywords under the chapter headings must be remembered | [KB#355] |
| Official sample exam | Sample Exam A, questions and answers (v1.2), listed on the ISTQB page and linked in the sources | [KB#359] |

Two numbers worth memorising now: **26 of 40**, and **only 5 objectives are K3** [calc], two in the modeling chapter, two in the selection chapter and one in the implementation chapter. Not confirmed here: the exam fee, and the real exam provider's retake rules.

## 2. Who it is for, and how to study this page

CT-MBT is for testers, test analysts, technical test analysts, test managers, developers and architects who want to generate tests from models instead of writing every test case by hand. Business analysts and product owners benefit too, because the models are drawn in notations they can read. The certificate proves you can build a small test model (a workflow or a state machine), decide which tests to generate from it, and connect those tests to an automation framework. It matters in practice because the models double as a communication tool: reviewing a state diagram with a business analyst finds requirement gaps before any code exists, which is the cheapest moment to find them [KB#365].

How to study this page:
1. Read the At a glance and Syllabus map sections once to see the shape.
2. Work through the Core concepts section chapter by chapter. Each objective has its own heading with its id, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording.
3. Do the Worked example, Try it and Now alone blocks of the five applied objectives with a pencil, and check them against the answer key in section 9 only afterwards.
4. Sit the mock in the practice bank (practice/ct-mbt.md) against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book.

## 3. Syllabus map

Minutes are the minimum accredited-training time per chapter; they also show where the weight sits. The syllabus uses three examined levels: K1 Remember, K2 Understand, K3 Apply [KB#355].

| Ch. | Title | Minutes | Exam questions |
|---|---|---|---|
| 1 | Introduction to Model-Based Testing | 90 [KB#344] | 7 [KB#1919] |
| 2 | MBT Modeling | 250 [KB#346] | 13 [KB#1920] |
| 3 | Selection Criteria for Test Case Generation | 205 [KB#349] | 9 [KB#1921] |
| 4 | MBT Test Implementation and Execution | 120 [KB#350] | 5 [KB#1922] |
| 5 | Evaluating and Deploying an MBT Approach | 60 [KB#353] | 6 [KB#1923] |

The exam-questions column and the K-level split of every chapter are quoted from the sentences of the Exam Structures & Rules tables v1.19 ("There is a total of N questions required for Chapter k"), one entry per chapter [KB#1919] [KB#1920] [KB#1921] [KB#1922] [KB#1923]. Their sums are the totals of the exam: K1 = 13, K2 = 22, K3 = 5 over 40 questions [calc]. The keywords under each chapter heading must be remembered, a K1 skill [KB#355]; this may be why the exam has more K1 questions than the syllabus has K1 objectives (13 against 9 [calc]), but the tables do not say so. Chapters two to four hold 575 of the 725 training minutes [calc] and 27 of the 40 questions [calc].

Every learning objective of the syllabus, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| MBT-1.1.1 | K2 | Describe expected benefits of MBT | [KB#1569] |
| MBT-1.1.2 | K2 | Describe misleading expectations and pitfalls of MBT | [KB#1570] |
| MBT-1.2.1 | K2 | Summarize the activities specific to MBT when deployed in a test process | [KB#1571] |
| MBT-1.2.2 | K1 | Recall the essential MBT work products (inputs and outputs) | [KB#1572] |
| MBT-1.3.1 | K2 | Explain how MBT integrates into software development lifecycle processes | [KB#1573] |
| MBT-1.3.2 | K2 | Explain how MBT supports requirements engineering | [KB#1574] |
| MBT-2.1.1 | K3 | Develop a simple MBT model for a test object and predefined test objectives using a workflow-based modeling language (refer to section 8.1 – "simple" means less than 15 modeling elements) | [KB#1575] |
| MBT-2.1.2 | K3 | Develop a simple MBT model for a test object and predefined test objectives using a state transition-based modeling language (refer to section 8.2 – "simple" means less than 15 modeling elements) | [KB#1576] |
| MBT-2.1.3 | K2 | Provide examples of MBT models describing the system, the environment or the test | [KB#1577] |
| MBT-2.1.4 | K2 | Give examples of how an MBT model depends on the test objectives | [KB#1578] |
| MBT-2.2.1 | K1 | Recall examples of modeling language categories commonly used for MBT | [KB#1579] |
| MBT-2.2.2 | K2 | Give examples of good fits between test objectives and modeling language categories for different systems and project objectives | [KB#1580] |
| MBT-2.3.1 | K1 | Recall quality characteristics for MBT models | [KB#1581] |
| MBT-2.3.2 | K2 | Describe classic mistakes and pitfalls during modeling activities for MBT | [KB#1582] |
| MBT-2.3.3 | K2 | Explain the advantages of linking requirements and process related information to the MBT model | [KB#1583] |
| MBT-2.3.4 | K2 | Explain the necessity of guidelines for MBT modeling | [KB#1584] |
| MBT-2.3.5 | K2 | Provide examples where reuse of existing models (from requirements phase or development phase) is or is not appropriate | [KB#1585] |
| MBT-2.3.6 | K1 | Recall tool types supporting specific MBT modeling activities | [KB#1586] |
| MBT-2.3.7 | K2 | Summarize iterative MBT model development, review and validation | [KB#1587] |
| MBT-3.1.1 | K2 | Classify the various families of test selection criteria used for test generation from models | [KB#1588] |
| MBT-3.1.2 | K3 | Generate test cases from an MBT model to achieve given test objectives in a given context | [KB#1589] |
| MBT-3.1.3 | K2 | Provide examples of model coverage, data-related, pattern- and scenario-based and project-based test selection criteria | [KB#1590] |
| MBT-3.1.4 | K2 | Recognize how MBT test selection criteria relate to ISTQB Foundation Level test techniques | [KB#1591] |
| MBT-3.2.1 | K1 | Recall degrees of test work product generation automation | [KB#1592] |
| MBT-3.2.2 | K3 | Apply given test selection criteria to a given MBT model | [KB#1593] |
| MBT-3.2.3 | K2 | Describe good practices of MBT test selection criteria | [KB#1594] |
| MBT-4.1.1 | K2 | Explain the difference between high-level and low-level test cases in the MBT context | [KB#1595] |
| MBT-4.1.2 | K2 | Explain the different kinds of test execution in the MBT context | [KB#1596] |
| MBT-4.1.3 | K3 | Perform updates of an MBT model and test generation caused by changes in requirements, test objects or test objectives | [KB#1597] |
| MBT-4.2.1 | K2 | Explain which kind of test adaptation may be necessary for test execution in MBT | [KB#1598] |
| MBT-5.1.1 | K2 | Describe ROI factors for MBT introduction | [KB#1599] |
| MBT-5.1.2 | K2 | Explain how the objectives of the project are related to the characteristics of the MBT approach | [KB#1600] |
| MBT-5.1.3 | K1 | Recall selected metrics and key performance indicators to measure the progress and results of MBT activities | [KB#1601] |
| MBT-5.2.1 | K1 | Recall good practices for test management, change management and collaborative work when deploying MBT | [KB#1602] |
| MBT-5.2.2 | K1 | Recall cost factors of MBT | [KB#1603] |
| MBT-5.2.3 | K1 | Recall the necessity of integrating the MBT tool with configuration management, requirements management, test management and test automation tools | [KB#1604] |

## 4. Core concepts, explained

Each objective has its own heading with its id and level, so a bank item can refer to it, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording; a bracketed entry after a sentence is a verified detail from the syllabus text. Each chapter opens with its length, its share of the exam and an often-confused table: the exam swaps these pairs on purpose, so learn each pair side by side. The five applied (K3) objectives carry a Worked example, a Try it and a Now alone block, in that order; their answers are in section 9.

**Chapter 1: Introduction to Model-Based Testing (90 minutes) [KB#344]; exam: 7 questions, K1 = 2, K2 = 5, K3 = 0 [KB#1919]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Effectiveness / efficiency | Effectiveness: communication with stakeholders, detecting misunderstandings, tests before a real system exists. Efficiency: early modeling avoids defects, reuse, automation, different suites from one model, a single point of maintenance [KB#365]. |
| Benefit / misleading expectation | Benefits come from the model; the misleading expectations are "MBT solves all problems", "MBT is just tooling", "models are always correct" and test case explosion [KB#365]. |
| MBT / classic techniques | MBT extends and supports equivalence partitioning, boundary value analysis, decision tables and state transition testing; it does not replace them [KB#362]. |
| Sequential / Agile adaptation | Sequential: model as early as possible. Agile: iterative, incremental models, tests generated for the iteration, user stories in the test basis [KB#2004]. |
| Classic analysis and design / MBT-specific activities | MBT adds modeling and the generation of testware with selection criteria [KB#2003]. |

### MBT-1.1.1 Describe expected benefits of MBT (K2) {#MBT-1.1.1}
Syllabus objective [KB#1569].

Model-based testing is an advanced test approach that uses models, and it extends the classic techniques; the MBT model is detailed enough to generate test cases automatically [KB#362]. The benefits fall under two headings. Effectiveness: communication with stakeholders, early detection of misunderstandings, and test cases generated before any real system exists. Efficiency: early modeling avoids defects, MBT work products are reused, automation, different test suites from the same model, and a single point of maintenance [KB#365]. MBT is mostly used at the higher test levels and mainly for functional testing [KB#968].

### MBT-1.1.2 Describe misleading expectations and pitfalls of MBT (K2) {#MBT-1.1.2}
Syllabus objective [KB#1570].

The syllabus lists four: MBT solves all problems; MBT is just a matter of tooling; models are always correct; test case explosion will occur. The last one is a risk to manage, mainly with purely combinatorial generation [KB#365]. The answer to each is the same idea: MBT supports the classic techniques, tools come after measurable objectives, a model needs verification and validation like any work product, and selection criteria keep the number of tests under control.

### MBT-1.2.1 Summarize the activities specific to MBT when deployed in a test process (K2) {#MBT-1.2.1}
Syllabus objective [KB#1571].

MBT adds modeling and the generation of testware with selection criteria [KB#2003]. Across the test process: planning can include MBT tooling and guidelines; analysis and design can include modeling activities and the choice of selection criteria; implementation and execution can include test generation and test adaptation; monitoring and control can include advanced coverage metrics and model-based impact analysis; completion can include establishing model libraries for re-use [KB#2003].

### MBT-1.2.2 Recall the essential MBT work products (inputs and outputs) (K1) {#MBT-1.2.2}
Syllabus objective [KB#1572].

Inputs include the test strategy, the test basis, incident and defect reports and logs from earlier executions, and method and process guidelines; outputs are different kinds of testware, starting with the MBT models themselves and including test cases, procedures, data and scripts [KB#2005].

### MBT-1.3.1 Explain how MBT integrates into software development lifecycle processes (K2) {#MBT-1.3.1}
Syllabus objective [KB#1573].

In a sequential lifecycle, start modeling as soon as possible so unclear or inconsistent requirements surface early. In an Agile lifecycle, the models are developed iteratively and incrementally, tests are generated for the content of the iteration, and user stories are part of the test basis [KB#2004]. In both, MBT is mostly used at the higher test levels (system, system integration, acceptance), less in component and component integration testing, and primarily for functional testing, with enriched or dedicated models possible for security, load or reliability [KB#968].

### MBT-1.3.2 Explain how MBT supports requirements engineering (K2) {#MBT-1.3.2}
Syllabus objective [KB#1574].

Models communicate expected behaviour between business, development and testing; reviewing a model finds unclear or inconsistent requirements before code exists. Linking model elements to requirements gives traceability in both directions [KB#2006] and shifts test design to the left [KB#2003].

**Chapter 2: MBT Modeling (250 minutes) [KB#346]; exam: 13 questions, K1 = 4, K2 = 7, K3 = 2 [KB#1920]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| System model / environment (usage) model / test model | The system as intended; the environment or expected usage, for example a Markov chain; a model of one or several test cases [KB#366]. |
| Syntactic / semantic / pragmatic quality | Correctness against the language and guideline rules; validity of the content; suitability for the objective and the generator. Tools check syntax and partly semantics, reviews check semantic and pragmatic quality [KB#369]. |
| Structural / data / behavioral / integrated language | Structural: components, interfaces. Data: class diagrams, value specifications. Behavioral: activity diagrams, state machines, BPMN. Integrated: UML as a whole [KB#2010]. |
| Workflow language / state transition language | The workflow language is a subpart of UML activity diagrams; the state transition language is a subpart of UML state machines [KB#969]. |
| Verification / validation after reuse | An unchanged design model gives verification tests only; validation needs an independent model enriched by the tester [KB#2008]. |

### MBT-2.1.1 Develop a simple MBT model using a workflow-based modeling language (K3) {#MBT-2.1.1}
Syllabus objective [KB#1575].

The simple workflow language of Appendix A is a subpart of UML activity diagrams: initial and final nodes, rounded rectangles for actions, diamonds for decision and merge nodes, arrows for flows, bars for fork and join, dashed lines linking requirement identifiers, and rectangles for sub diagrams [KB#969]. "Simple" means fewer than 15 modeling elements [KB#1575]. The syllabus does not say how to count them; this page counts nodes, actions, diamonds and bars, and counts arrows separately. Read the text once, mark every action, every decision and every parallel part, then draw.

*Worked example.* "Request a refund": the customer sends a request; the system checks the amount; above 100 EUR a manager approves, otherwise approval is automatic; then the refund is paid. Data are illustrative.
- Elements: initial node (1), action "Receive request" (2), action "Check amount" (3), decision diamond "amount above 100?" (4), action "Manager approval" (5), action "Automatic approval" (6), merge diamond (7), action "Pay refund" (8), final node (9).
- Nine elements are fewer than 15, so the model is simple.
- A dashed line links requirement REQ-1 (approval rule) to the decision diamond.
- Check: every path from the initial node reaches the final node, and every decision has labelled outgoing flows.

*Try it.* A password reset: the user requests a reset, the system sends an email, and the model then needs a decision "link used in time?". First elements given: initial node, action "Request reset", action "Send email", decision diamond. Finish: label the two outgoing flows, add the actions and the final node for both outcomes, add the merge, and count the elements.

*Now alone.* A support ticket: the customer submits it; the agent triages it; then, in parallel, the agent checks the contract and the customer receives an automatic reply; when both are done the agent answers and the ticket closes. Draw the model with the correct elements for the parallel part and give the element count.

### MBT-2.1.2 Develop a simple MBT model using a state transition-based modeling language (K3) {#MBT-2.1.2}
Syllabus objective [KB#1576].

The state transition language is a subpart of UML state machines: states as rounded rectangles and transitions annotated "event [condition] / action" [KB#969]. Again "simple" means fewer than 15 modeling elements [KB#1576]; this page counts states and nodes, and gives the transitions separately. Find the states first (the things the system remembers), then the events, then the conditions.

*Worked example.* A login rule: after three wrong passwords the account is locked; a correct password returns to the idle state; a locked account stays locked until an administrator unlocks it. Data are illustrative.
- States: Idle, Failed once, Failed twice, Locked (4 states, plus the initial node).
- Transitions: wrongPassword from Idle to Failed once; wrongPassword from Failed once to Failed twice; wrongPassword / lockAccount from Failed twice to Locked; correctPassword from Failed once or Failed twice back to Idle; unlock from Locked to Idle.
- Count: 4 states and the initial node are 5 elements; the seven transitions are the six above plus the initial transition into Idle, so even with transitions counted the total is 12, fewer than 15, and the model is simple.
- Why no state "Failed three times": the third wrong password goes straight to Locked.

*Try it.* A door lock has the states Locked and Unlocked. The correct code opens it; two wrong codes in a row raise an alarm; a reset returns to Locked. First part given: Locked to Unlocked on correctCode. Finish: add the states needed to count wrong codes and the alarm, write every transition as "event [condition] / action", and count the elements.

*Now alone.* A ticket has the statuses New, In progress, Resolved and Closed. A new ticket is picked up; a resolved ticket is closed after confirmation or goes back to In progress when the customer disagrees. Draw the model, list the transitions and count the elements.

### MBT-2.1.3 Provide examples of MBT models describing the system, the environment or the test (K2) {#MBT-2.1.3}
Syllabus objective [KB#1577].

A system model describes the system as intended, so tests generated from it check conformance (for example a class diagram or a state machine). An environment or usage model describes the surroundings or the expected usage, for example a Markov chain of user behaviour. A test model is a model of one or several test cases, for example an abstract test case description [KB#366]. A real MBT model usually combines them.

### MBT-2.1.4 Give examples of how an MBT model depends on the test objectives (K2) {#MBT-2.1.4}
Syllabus objective [KB#1578].

The test objective decides the focus of the model: to verify that the business workflow is implemented correctly, model the workflow; to check responses in a specific state, use a state machine; to check the availability of an interface, describe its structure; to gain confidence in expected usage, use a usage model [KB#2011] [KB#366]. A combination of objectives can ask contradictory things of a model, and the answer is separate models for separate objectives [KB#2017].

### MBT-2.2.1 Recall examples of modeling language categories commonly used for MBT (K1) {#MBT-2.2.1}
Syllabus objective [KB#1579].

Structural languages (for example the UML component diagram), data languages (UML class diagrams, value specifications), behavioral languages (UML activity or interaction diagrams, state machines, BPMN) and integrated languages (UML itself) [KB#2010].

### MBT-2.2.2 Give examples of good fits between test objectives and modeling language categories for different systems and project objectives (K2) {#MBT-2.2.2}
Syllabus objective [KB#1580].

State transition diagrams for the expected behaviour of a control or command test object; activity diagrams or BPMN for the workflow of end-to-end testing of an information system; decision tables for business rules in system testing [KB#2011].

### MBT-2.3.1 Recall quality characteristics for MBT models (K1) {#MBT-2.3.1}
Syllabus objective [KB#1581].

Syntactic quality (correctness), semantic quality (validity) and pragmatic quality (suitability). Tools may check syntax and partly semantics; reviews check semantic and pragmatic quality; model simulators add dynamic checks [KB#369].

### MBT-2.3.2 Describe classic mistakes and pitfalls during modeling activities for MBT (K2) {#MBT-2.3.2}
Syllabus objective [KB#1582].

Too many or too few details (the wrong abstraction level) and trying to build one model that covers everything; it is better to write two models that emphasize particular aspects, for example a state transition diagram to verify and an activity diagram to validate [KB#2009].

### MBT-2.3.3 Explain the advantages of linking requirements and process related information to the MBT model (K2) {#MBT-2.3.3}
Syllabus objective [KB#1583].

Linked requirements let the generator link tests to requirements automatically, measure requirements coverage by generated tests, and support impact analysis when requirements change [KB#2006]. Other information can be attached too, for example risks, priorities, duration or required test equipment, which supports test management [KB#1992].

### MBT-2.3.4 Explain the necessity of guidelines for MBT modeling (K2) {#MBT-2.3.4}
Syllabus objective [KB#1584].

Modeling guidelines are documented instructions for how to design, write and read MBT models; projects without them take additional risks because testers make the classic modeling mistakes more easily [KB#2007].

### MBT-2.3.5 Provide examples where reuse of existing models is or is not appropriate (K2) {#MBT-2.3.5}
Syllabus objective [KB#1585].

Reusing a system design model creates a single-source problem: an error in the original propagates and testing is not independent; unchanged, it gives verification tests only. For validation, start from an existing requirements model and enrich it with testing aspects [KB#2008].

### MBT-2.3.6 Recall tool types supporting specific MBT modeling activities (K1) {#MBT-2.3.6}
Syllabus objective [KB#1586].

Model editors write models; model simulators execute different paths through a model to validate it; a test case generator (and test data generator) produces the tests [KB#2012].

### MBT-2.3.7 Summarize iterative MBT model development, review and validation (K2) {#MBT-2.3.7}
Syllabus objective [KB#1587].

Develop the model in small steps, generate tests each time and review with stakeholders, so errors and gaps are found before test execution; test generation acts as a simulation of the model. Developing the model iteratively is recommended and the derived tests are generated and executed repeatedly [KB#369].

**Chapter 3: Selection Criteria for Test Case Generation (205 minutes) [KB#349]; exam: 9 questions, K1 = 3, K2 = 4, K3 = 2 [KB#1921]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Composition / addition | Composition keeps only tests that fulfil all applied criteria (intersection); addition keeps tests that fulfil at least one (union) [KB#1999]. |
| Random / stochastic | Random: all alternatives equally probable. Stochastic: alternatives can have different probabilities [KB#1990]. |
| Requirements coverage / model coverage | The first covers requirements linked to the model; the second covers items of the model's structure such as states and transitions [KB#1988]. |
| State / transition / transition-pair / path coverage | Each state; each transition; each consecutive pair of transitions; all paths, typically without loops. |
| Manual / automated / semi-automated generation | Manual has a low maturity level; automated output is used as is; semi-automated uses a tool plus manual steps in between or at the end [KB#2002]. |
| Selection criterion / coverage item | A coverage item is a model element such as a state; a selection criterion chooses which tests to generate [KB#1987] [KB#1988]. |

### MBT-3.1.1 Classify the various families of test selection criteria used for test generation from models (K2) {#MBT-3.1.1}
Syllabus objective [KB#1588].

From one model many suites can be generated, and selection criteria choose a meaningful subset. The syllabus presents six families [KB#1987]: requirements coverage; model coverage; data-related criteria; random (with the stochastic variant); scenario-based and pattern-based; project-driven [KB#1988] [KB#1990] [KB#1991] [KB#1992]. MBT tools support at least one, but generally not all, of them.

### MBT-3.1.2 Generate test cases from an MBT model to achieve given test objectives in a given context (K3) {#MBT-3.1.2}
Syllabus objective [KB#1589].

Read the objective, pick the criterion, and walk the model until every coverage item is reached. Prefer the fewest tests that cover all items; when a loop exists, decide how often it may repeat.

*Worked example.* An order model has the transitions T1 Cart to PaymentPending, T2 PaymentPending to Paid, T3 PaymentPending to Cart (declined), T4 PaymentPending to Cancelled, T5 Paid to Shipped, T6 Paid to Cancelled and T7 Shipped to Delivered. Objective: all-transitions coverage, every test starts in Cart. Illustrative example created for this page.
- Test A: T1, T3, T1, T2, T5, T7 (the decline loop and the happy path).
- Test B: T1, T2, T6 (cancel after payment).
- Test C: T1, T4 (cancel before payment).
- Coverage: 7 of 7 transitions and 6 of 6 states. Three tests are the minimum, because T4, T6 and T7 each end a path and no path can contain two of them.
- With test A alone only 5 of 7 transitions are covered; the missing T4 and T6 are the two cancel paths, where refund defects hide.

*Try it.* A ticket model has t1 New to InProgress, t2 InProgress to Resolved, t3 Resolved to Closed and t4 Resolved to InProgress. Objective: all-transitions coverage from New. First path given: t1, t2, t3. Finish: which transition is missing, and how many tests are needed in total?

*Now alone.* A model has u1 Start to A, u2 A to B, u3 A to C, u4 B to End and u5 C to End. Generate the tests for all-transitions coverage from Start, give their number, and say how many transition pairs the model has and whether your tests cover all of them.

### MBT-3.1.3 Provide examples of model coverage, data-related, pattern- and scenario-based and project-based test selection criteria (K2) {#MBT-3.1.3}
Syllabus objective [KB#1590].

Model coverage examples by notation: on activity diagrams or business process models, activity, branch or gateway and path coverage; on state transition diagrams, state and transition coverage, transition-pair coverage and path coverage; on decision tables, every condition or decision and every action; on data domains, equivalence-partition and boundary-value coverage; on a textual model, statement and branch coverage. Data-related criteria relate to techniques such as equivalence partitioning and boundary value analysis and include heuristics such as pairwise or n-wise generation [KB#1989]. Scenario-based selection uses predefined scenarios (a use case or a user story) and pattern-based selection uses partially defined scenarios applied to the model [KB#1991]. Project-driven selection uses information added to the model such as risks, priorities or required test equipment [KB#1992].

*Data-related example (our own).* A quantity field accepts 1 to 99. Equivalence classes: below the range, valid, above the range; 2-value boundary values: 0, 1, 99, 100; 3-value: 0, 1, 2, 98, 99, 100. Pairwise: three payment methods × two delivery options × three coupon states give 18 full combinations [calc] while a pairwise suite needs only 9 [calc]; a script checked that one such 9-row set covers all 21 value pairs [calc].

### MBT-3.1.4 Recognize how MBT test selection criteria relate to ISTQB Foundation Level test techniques (K2) {#MBT-3.1.4}
Syllabus objective [KB#1591].

MBT extends and supports the Foundation techniques: equivalence partitioning, boundary value analysis, decision table testing and state transition testing [KB#362]. The model can contain their coverage items (partitions, boundary values) or be combined with other representations such as decision tables [KB#1989]. Data-related criteria relate to equivalence partitioning and boundary value analysis [KB#1989].

### MBT-3.2.1 Recall degrees of test work product generation automation (K1) {#MBT-3.2.1}
Syllabus objective [KB#1592].

Manual test generation (deriving tests by hand from the model; low maturity), automated test generation (the work products are generated by a tool and used as is) and semi-automated test generation (a tool is used, with manual steps in between or at the end) [KB#2002].

### MBT-3.2.2 Apply given test selection criteria to a given MBT model (K3) {#MBT-3.2.2}
Syllabus objective [KB#1593].

Applying a criterion means marking which of the available tests satisfy it. Combine criteria by composition (only tests that satisfy all: the intersection) or addition (tests that satisfy at least one: the union) [KB#1999]. Selection must be reproducible, so document the criteria and the reasons [KB#2000].

*Worked example.* Five generated tests with their properties. Data are illustrative.
- Test A: covers REQ-1, ends in Delivered.
- Test B: covers REQ-2, ends in Cancelled.
- Test C: covers REQ-2, ends in Delivered.
- Test D: covers REQ-1, ends in Cancelled.
- Test E: covers REQ-3, ends in Delivered.
- Criterion X is "covers REQ-2": B and C. Criterion Y is "ends in Cancelled": B and D.
- Composition of X and Y (intersection): B alone. Addition of X and Y (union): B, C and D, three tests.

*Try it.* Use the five tests above with criterion X "covers REQ-1" and criterion Y "ends in Delivered". First step given: X selects A and D. Finish: list Y, then the result of composition and of addition.

*Now alone.* Six tests: P covers REQ-1 and REQ-2; Q covers REQ-2; R covers REQ-3; S covers REQ-1 and REQ-3; T covers none; U covers REQ-2 and REQ-3. Criterion X is "covers REQ-2", criterion Y is "covers REQ-3". Give the tests selected by composition and by addition and say which approach gives the larger suite.

### MBT-3.2.3 Describe good practices of MBT test selection criteria (K2) {#MBT-3.2.3}
Syllabus objective [KB#1594].

One criterion is often not enough, so combine criteria, for example requirements coverage with model coverage, or scenario or pattern criteria with data-related criteria. The choice depends on the objective, the tool, the design of the model and the tester's experience. Selection must be reproducible, planned and documented, and the model is the master while generated tests are derived work products [KB#2000]. Criteria are also the way to master test case explosion. Pros and cons by family [KB#1993] [KB#1994] [KB#1995] [KB#1996] [KB#1997] [KB#1998]: requirements coverage is often mandatory for regulation but needs a precise definition; model coverage shows what is not covered but some criteria (all paths) explode; data-related criteria cover partitions but can be heavily combinatorial; random finds unexpected tests but can give long tests without business meaning; scenario or pattern selection supports regression but costs effort to maintain; project-driven selection helps test management but needs extra effort to link information.

**Chapter 4: MBT Test Implementation and Execution (120 minutes) [KB#350]; exam: 5 questions, K1 = 1, K2 = 3, K3 = 1 [KB#1922]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| High-level / low-level test case | High-level cases lack concrete input data and expected results; low-level cases have them [KB#376]. |
| Offline / online MBT | Offline generates the scripts (with expected results) first and runs them later; online generates and executes together, each step after the previous one, so a result can change the path [KB#376]. |
| Keyword-driven / data-driven adaptation | Keyword-driven: implement the model's keywords in the language of the execution tool. Data-driven: provide the concrete input data and expected results in a table or spreadsheet [KB#2013]. |
| Adaptation layer / model | The layer is a wrapper around the test object that separates test design from implementation details; the model stays abstract [KB#2013]. |

### MBT-4.1.1 Explain the difference between high-level and low-level test cases in the MBT context (K2) {#MBT-4.1.1}
Syllabus objective [KB#1595].

High-level test cases lack concrete values for input data and expected results and do not fix the steps in detail (for example they use partitions instead of values); low-level test cases have concrete values and detailed steps. Moving from high to low requires complete actions, concrete inputs and concrete expected results, defined in the model or outside it, for example in a mapping table [KB#376].

### MBT-4.1.2 Explain the different kinds of test execution in the MBT context (K2) {#MBT-4.1.2}
Syllabus objective [KB#1596].

Execution can be manual or automated. For automated execution, tests are either converted directly into scripts or run through a test adaptation layer; the two methods are offline MBT (generate first, execute later) and online MBT, also called on-the-fly (generation and execution together) [KB#376].

### MBT-4.1.3 Perform updates of an MBT model and test generation caused by changes (K3) {#MBT-4.1.3}
Syllabus objective [KB#1597].

A change in requirements, in the test object or its environment can affect the MBT model, the selection criteria and the adaptation layer; a change in the interface without a change in functional requirements usually touches only the adaptation layer. Change management follows impact analysis, exploration of change options, application of changes and review [KB#2015]. Then regenerate.

*Worked example.* The order model of the earlier example is in use. Data are illustrative.
- Change 1, a button is renamed and behaviour is unchanged: only the adaptation layer changes; the model, the criteria and the generated tests stay.
- Change 2, a new requirement "a delivered order can be returned within 14 days": the model gets a new state Returned and a new transition from Delivered; the criteria are checked (all-transitions now has eight items); the adapter gets a new keyword; the tests are regenerated and reviewed.
- Change 3, the test objective moves from "order states" to "refund amounts": a new data-related model and criteria are needed.

*Try it.* A payment provider changes its API: the same functions, but new field names. Behaviour and requirements are unchanged. Finish: which work products change, and which stay?

*Now alone.* A new requirement adds a state "Under review" between Paid and Shipped for orders above a threshold, with an extra transition for the review result. List the work products you update, in order, before you regenerate the tests.

### MBT-4.2.1 Explain which kind of test adaptation may be necessary for test execution in MBT (K2) {#MBT-4.2.1}
Syllabus objective [KB#1598].

For manual execution, adaptation documents the generated tests so they are complete and usable, for example with concrete data values. For automated execution it integrates the generated work products into the execution framework by keyword-driven adaptation (implement the keywords) or data-driven adaptation (concrete data in tables) [KB#2013]. Each script needs its precondition, set by a post-condition of the previous script or by set-up at its start [KB#2014]. Prepare the adaptation while modeling [KB#2013].

```python
# Illustrative adaptation layer: keywords of the order model mapped to a real system.
# 'shop' is a hypothetical client for the system under test.
class OrderAdapter:
    def __init__(self, shop):
        self.shop = shop
        self.order = None

    def checkout(self):                 # keyword for T1
        self.order = self.shop.checkout(cart_id="C-1")
        assert self.order.state == "PaymentPending"

    def cancel(self):                   # keyword for T4
        self.shop.cancel(self.order.id)
        assert self.shop.get(self.order.id).state == "Cancelled"


def run(adapter, keywords):
    for name in keywords:               # a generated test is just a keyword list
        getattr(adapter, name)()
```

A generated test such as `["checkout", "cancel"]` runs through `run`. When the GUI changes but the behaviour does not, only the adapter changes.

**Chapter 5: Evaluating and Deploying an MBT Approach (60 minutes) [KB#353]; exam: 6 questions, K1 = 3, K2 = 3, K3 = 0 [KB#1923]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Introduction costs / re-occurring costs | Introduction: for example evaluating tools, guidelines, training, licensing and the initial model. Re-occurring: modeling, refactoring models, generating tests, the adaptation layer [KB#2020]. |
| Savings / benefits for test quality | Savings: early requirements validation, less design effort, fewer test cases. Quality: better coverage and traceability [KB#2016]. |
| Awareness / interest / evaluation / trial use / adoption | The five steps of the adoption cycle, in this order; the pilot with KPIs is trial use [KB#378]. |
| Metric or KPI / cost factor | KPIs measure results (coverage, generated tests per person-day); cost factors are what the deployment costs [KB#2018] [KB#2020]. |

### MBT-5.1.1 Describe ROI factors for MBT introduction (K2) {#MBT-5.1.1}
Syllabus objective [KB#1599].

Costs at introduction and in operation are weighed against savings: early requirements validation, reduced effort in test design and implementation, early defect identification, test management support and a potential reduction in the number of test cases [KB#2016]. The adoption cycle is awareness, interest, evaluation, trial use (a pilot with KPIs) and adoption [KB#378].

### MBT-5.1.2 Explain how the objectives of the project are related to the characteristics of the MBT approach (K2) {#MBT-5.1.2}
Syllabus objective [KB#1600].

Organizational objectives such as better test quality, less effort and better communication need different MBT characteristics; a combination can contradict itself, and the answer is separate MBT models for separate test objectives [KB#2017].

### MBT-5.1.3 Recall selected metrics and key performance indicators to measure the progress and results of MBT activities (K1) {#MBT-5.1.3}
Syllabus objective [KB#1601].

Requirements traced into the model and their coverage by generated tests, size and complexity of the model, generated tests per person-day, defects found in requirements during modeling, reuse level of model elements, usage of the models by stakeholders, and efficiency gains in productivity and in defect detection [KB#2018].

### MBT-5.2.1 Recall good practices for test management, change management and collaborative work when deploying MBT (K1) {#MBT-5.2.1}
Syllabus objective [KB#1602].

Configuration management of all MBT work products (test basis, models and selection criteria, tests and scripts, adaptation layer), integration of test generation with continuous integration, and integration with requirements engineering and backlog management [KB#2019].

### MBT-5.2.2 Recall cost factors of MBT (K1) {#MBT-5.2.2}
Syllabus objective [KB#1603].

Initial costs include evaluating approaches and tools, guidelines, training, licensing and the initial model; re-occurring costs include modeling, refactoring models, generating executable tests and developing the adaptation layer [KB#2020].

### MBT-5.2.3 Recall the necessity of integrating the MBT tool with configuration management, requirements management, test management and test automation tools (K1) {#MBT-5.2.3}
Syllabus objective [KB#1604].

The MBT tool is integrated with configuration management, requirements management, test management and test automation tools; generated tests, scripts and traceability links can be exported to the test management tool and the automation framework [KB#2021].

## 5. How it is done in practice — step by step

A first-day procedure for turning one stateful feature into generated, executable tests, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one feature through the same eight steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. State the test objective | the feature and the project goal | one sentence that names what is verified or validated [KB#2011] | the objective is one sentence and names an audience |
| 2. Choose the model subject and language | the objective | the model subject (system, environment or test) and a language: state machine for stateful behaviour, activity diagram or BPMN for workflows, decision table for rules [KB#366] [KB#2011] | the choice is written down with one reason |
| 3. Agree the guidelines | the language and the team | a short guideline: naming, allowed subset, abstraction level, how requirements are linked [KB#2007] | two authors would model the same behaviour the same way |
| 4. Model iteratively and link requirements | the test basis | a model with fewer than 15 elements at first, with requirement links, reviewed with a stakeholder [KB#1575] [KB#2006] [KB#369] | the model is reviewed and every requirement is linked to an element |
| 5. Choose and combine selection criteria | the model and the objective | criteria such as all-transitions plus boundary values, combined by composition or addition, with the reasons recorded [KB#1999] [KB#2000] | the selection is reproducible from the model and the criteria |
| 6. Generate and review | the model and the criteria | high-level tests reviewed by the business analyst, then low-level tests with concrete data [KB#376] | each generated test traces to a criterion and a requirement |
| 7. Adapt and execute | the low-level tests | an adaptation layer (keywords or data mapping) and an offline run in the pipeline [KB#2013] [KB#2014] | all generated tests ran and each failure is classified as model, adapter or system |
| 8. Handle change and report | a change request and the results | impact analysis, updated model, criteria and adapter, regenerated tests, and a report of requirements coverage, model coverage and the KPIs [KB#2015] [KB#2018] | the report states what is covered and what is not |

Tooling note: MBT needs a model editor, optionally a model simulator, and a test case generator, plus exporters to the test management and automation tools [KB#2012] [KB#2021]. Specific products are not part of the syllabus and their facts are not verified in this knowledge base; check the vendor documentation before choosing one.

## 6. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A regional retailer's web shop ships every two weeks. The refund and cancellation logic has grown over three years and is covered by many hand-written regression cases that nobody trusts.

**Problem.** Each release the team spends days updating those cases, and two refund defects reached production in the last quarter, both in the "cancel after payment" path.

**Applied from CT-MBT, step by step.**
- Step one: the objective is "verify order state handling including refunds for the next release".
- Step two: a state machine is chosen because the order is a stateful object, and the model describes the system as intended.
- Step three: the team writes a half-page guideline (names, allowed UML subset, how requirements are linked).
- Step four: the QA engineer models the order lifecycle with requirements linked to transitions, reviews it with the business analyst and finds an undefined state: what happens to an order whose payment times out.
- Step five: she picks all-transitions plus transition-pair coverage and adds a scenario criterion for the refund flow, composed by addition, and records why.
- Step six: high-level tests go to the business analyst; low-level tests get concrete data.
- Step seven: the tests are exported as keyword lists to the existing pytest suite through a small adapter and run offline each night.
- Step eight: a GUI change touches only the adapter; a new return requirement touches model, criteria and adapter; a pilot reports requirements covered, generated tests per person-day and defects found during modeling.

**Measurable outcome (hypothetical).** Modeling takes a few days once; regression maintenance drops to a fraction because the model is the single point of change; the business review finds one undefined state before development.

**Lesson.** The value came from the review of the model and from knowing exactly which transitions were covered, not from the generator alone [KB#365].

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| One giant model of everything | Wanting a single source of truth | Two focused models, for example a state machine to verify and a workflow to validate [KB#2009] | Nobody can review the diagram on one page |
| Wrong abstraction level | Too few details leave the adapter huge; too many make the model unreadable | Fix the abstraction from the test objective and the audience [KB#2009] | Adapter code is longer than the model |
| Buying a tool first | "MBT is a tooling problem" belief | Define measurable objectives first, then pick tools [KB#365] | Licences bought, no pilot KPIs defined |
| Trusting the model | Models feel authoritative | Review, simulate and run generated tests early; an error in the model propagates to every test [KB#365] [KB#369] | Many generated tests fail for the same reason |
| Reusing the design model unchanged | Saves time | Write an independent test model; reuse gives verification only and a single-source problem [KB#2008] | MBT finds no defects the developers did not already expect |
| All-paths criterion on loops | "More coverage is better" | Choose state, transition or pair coverage, or bound loops; combine criteria [KB#1994] | The generator runs for hours or emits thousands of tests |
| No guidelines | Informality | Write short modeling guidelines before the first model [KB#2007] | Two authors model the same behaviour differently |
| No configuration management | Models seen as drawings | Version models, criteria, tests and adapter together [KB#2019] | Nobody can say which model version produced which tests |
| Selection that cannot be reproduced | Criteria and reasons are not written down | Document the criteria and the reasons [KB#2000] | A regeneration gives a different suite |

## 8. Mentor notes for a fresh QA engineer

**Learn first:** state transition testing and equivalence partitioning with boundary values from CTFL; MBT is those techniques made systematic [KB#362]. If you can draw a state diagram for a login lock-out rule in five minutes, you are ready for the modeling chapter.

**Practise this week:** pick one feature in your product (login with lock-out, password reset, order cancellation). Draw it as a state model with fewer than 15 elements [KB#1576], list the transitions, and write the minimum set of tests for all-transitions by hand. Then check transition-pair coverage and see which pairs you missed.

**A mistake juniors make:** modelling the design instead of the test objective, so the model contains everything the developers know and none of the failure paths a tester would try. Add the unusual transitions (timeouts, double clicks, cancel during payment), and keep the model independent of the design model [KB#2008].

**Show the skill at work:** bring a one-page state diagram to a refinement meeting, ask the product owner to confirm each arrow, and record the questions it raises. That demonstrates requirement validation, which is the highest-value claim of MBT [KB#365].

## 9. Exam preparation

Format: 40 questions, 40 points, pass at 26 points, 60 minutes, 25% extra time for non-native candidates [KB#330] [KB#332] [KB#334] [KB#337]. That is 90 seconds a question [calc].

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are proportional to the training minutes: hours = 30 × chapter minutes / 725, rounded to the nearest hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Introduction | 4 [calc] | benefits against misleading expectations; MBT activities by test process step; work products |
| 2 Modeling | 10 [calc] | draw six workflow models and six state models; quality characteristics; language categories |
| 3 Selection criteria | 8 [calc] | apply each criterion to a model and count tests; composition against addition |
| 4 Implementation | 5 [calc] | high and low level, offline and online, the adaptation layer, change impact |
| 5 Deployment | 2 [calc] | ROI factors, KPIs, cost tables |

**Spaced calendar, six weeks** (our suggestion). New material follows the table above, so the study hours add up to 29 [calc]; the last week also holds the mock and the official sample exam, so the whole plan is 33 hours [calc]. Recall cells of 15 minutes are taken from the week's hours and redo the closed-book Recall prompts of an earlier week.

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 5 [calc] | chapter 1, start of chapter 2 | none yet | the Worked example of the first applied objective |
| 2 | 6 [calc] | chapter 2 | chapter 1 prompts | one Try it of each modeling objective |
| 3 | 5 [calc] | end of chapter 2, start of chapter 3 | chapters 1 and 2 | the Now alone blocks of chapter 2 |
| 4 | 6 [calc] | chapter 3 | chapter 2, then chapter 3 | one Try it per criterion |
| 5 | 5 [calc] | chapter 4 | chapters 1 to 3 mixed | the Try it of the change objective |
| 6 | 6 [calc] | chapter 5, then the mock | the prompts of your weakest three chapters | the mock of the practice bank, then the official sample exam A |

**Error log** (copy it, one row per wrong answer on the mock or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ct-mbt-__ | MBT-_._._ | | |

**Ready when:** the mock of the practice bank scores at least 32 of 40 [calc] (80%, because this bank is easier than the real exam, so we ask for more than the 26-point pass mark), and no objective has two open rows in the error log. Then sit the official sample exam. A score on this bank is not a score on the exam: ISTQB's own sample exam is the readiness test.

**Traps in the wording.** (a) A requirements coverage question hinges on the definition: covering all behaviours of a requirement or just one [KB#1993]. (b) "Least likely to cause test case explosion" points away from all-paths and pure combinatorial criteria [KB#1994] [KB#1995]. (c) The online method generates each next step after executing the previous one [KB#376]. (d) Composition is the intersection and addition is the union [KB#1999]. (e) K3 questions ask you to derive a count from a small model: read the criterion name literally, because transition coverage is not transition-pair coverage. (f) Keywords are examined at K1, so know the plain definitions of the keywords under each chapter heading [KB#355].

Practice: the original practice bank is one mock of forty items, with the same chapter and K-level split as the exam table [KB#1919] [KB#1920] [KB#1921] [KB#1922] [KB#1923], in practice/ct-mbt.md; its key and the reason for every wrong option are apart in practice/ct-mbt.key.md. The official sample exam is published by ISTQB (a link only, we do not copy it): Sample Exam A questions (https://istqb.org/?sdm_process_download=1&download_id=3564) and answers (https://istqb.org/?sdm_process_download=1&download_id=3565) [KB#359].

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. A state model has 5 states and 8 transitions. A suite reaches every state with 3 tests. What can be concluded about transition coverage? a) It is complete   b) It is not guaranteed and must be checked   c) It is at least half   d) It equals the state coverage

*Try it.* Taster 2. One team keeps tests that cover REQ-7; another keeps tests that end in the state Cancelled. A suite keeps only tests that meet both conditions. Which combination is this? a) Addition   b) Composition   c) Random selection   d) Stochastic selection

*Try it.* Taster 3. Generated scripts are produced first, with expected results, and executed in tonight's pipeline. Which kind of MBT is this? a) Online MBT   b) Offline MBT   c) Manual generation   d) Pattern-based selection

*Try it.* Taster 4. A GUI button is renamed and the behaviour is unchanged. What must be updated? a) The model and the criteria   b) Only the test adaptation layer, if one exists   c) The requirements only   d) Nothing

*Try it.* Taster 5. A colleague reuses the developers' state diagram unchanged as the MBT model. Which is the main risk? a) The generator cannot read UML   b) A single-source problem, so the tests only verify the design   c) Too few states   d) Too many tests

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. Visiting every state does not guarantee that every transition is taken.
- 2: b. Composition keeps only tests that fulfil all criteria (intersection).
- 3: b. Scripts generated first and executed afterwards are offline MBT.
- 4: b. Behaviour is unchanged, so only the adaptation layer changes.
- 5: b. Reuse without change gives verification tests only and a single-source problem.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- MBT-2.1.1: Try it: the flow "yes" leads to the action "Set new password" and the flow "no" to the action "Show link expired"; a merge joins them, then the final node; elements: initial node, 4 actions, 1 decision, 1 merge and 1 final node, so 8 elements. Now alone: initial node, "Submit ticket", "Triage", a fork bar, two parallel actions ("Check contract", "Send automatic reply"), a join bar, "Answer", "Close ticket", final node: 10 elements, fewer than 15.
- MBT-2.1.2: Try it: add the states Wrong once and Alarm; transitions: correctCode from Locked to Unlocked; wrongCode from Locked to Wrong once; wrongCode from Wrong once to Alarm; correctCode from Wrong once to Unlocked; reset from Alarm to Locked; lock from Unlocked to Locked; elements: 4 states and 1 initial node are 5 elements; the transitions are the 6 above plus the initial one, 7, so 12 with transitions counted. Now alone: states New, In progress, Resolved, Closed; transitions: pickUp New to In progress, resolve In progress to Resolved, confirm Resolved to Closed, disagree Resolved to In progress; elements: 4 states and 1 initial node are 5 elements; the transitions are the 4 above plus the initial one, 5, so 10 with transitions counted.
- MBT-3.1.2: Try it: t4 is missing; one test is enough: t1, t2, t4, t2, t3. Now alone: two tests, u1, u2, u4 and u1, u3, u5; the model has four transition pairs (u1 u2, u1 u3, u2 u4, u3 u5) and the two tests cover all four.
- MBT-3.2.2: Try it: Y selects A, C and E; composition (intersection) selects A; addition (union) selects A, C, D and E. Now alone: X selects P, Q and U; Y selects R, S and U; composition selects U; addition selects P, Q, R, S and U, so addition gives the larger suite.
- MBT-4.1.3: Try it: only the adaptation layer changes (its calls and field mapping); the model, the criteria and the requirements stay, and the tests are rerun. Now alone: update the model (new state and transitions), check and update the selection criteria, update the adaptation layer (new keywords), review the changes, then regenerate the tests.

## 10. Sources
1. ISTQB, CT-MBT certification page — https://istqb.org/certifications/certified-tester-model-based-tester-ct-mbt/ — retrieved 2026-10-16 — supports [KB#323] [KB#327] [KB#329] [KB#330] [KB#332] [KB#334] [KB#337] [KB#341] [KB#359].
2. ISTQB, CT-MBT Syllabus v1.1 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3562 — retrieved 2026-10-16 — supports [KB#325] [KB#355] [KB#357] [KB#362] [KB#365] [KB#366] [KB#369] [KB#376] [KB#378] [KB#968] [KB#969], the learning-objective entries [KB#1569] to [KB#1604] and the detail entries [KB#1987] to [KB#2021].
3. ISTQB, Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1919] [KB#1920] [KB#1921] [KB#1922] [KB#1923], the chapter question counts of sections 3 and 4.
4. ISTQB, CT-MBT v1.1 Sample Exam A questions v1.2 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3564 — retrieved 2026-10-16 — listed on the official page [KB#359].
5. ISTQB, CT-MBT v1.1 Sample Exam A answers v1.2 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3565 — retrieved 2026-10-16 — listed on the official page [KB#359].

## Recall sheet
Closed-book prompts, about ten per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Introduction to Model-Based Testing** [KB#344]

- a) Name the two groups of motivations for MBT. [obj: MBT-1.1.1] [KB#1569]
- b) Name the four misleading expectations. [obj: MBT-1.1.2] [KB#1570]
- c) Which two activities are specific to MBT? [obj: MBT-1.2.1] [KB#1571]
- d) Name two input work products. [obj: MBT-1.2.2] [KB#1572]
- e) How does the model grow in an Agile lifecycle? [obj: MBT-1.3.1] [KB#1573]
- f) What does linking requirements to the model give? [obj: MBT-1.3.2] [KB#1574]

**Chapter 2: MBT Modeling** [KB#346]

- a) What does "simple" mean for a model you must develop? [obj: MBT-2.1.1] [KB#1575]
- b) How is a transition written in the state transition language? [obj: MBT-2.1.2] [KB#1576]
- c) Name the three model subjects. [obj: MBT-2.1.3] [KB#1577]
- d) Which test objective fits a business process model? [obj: MBT-2.1.4] [KB#1578]
- e) Name the four language categories. [obj: MBT-2.2.1] [KB#1579]
- f) Which language fits control and command behaviour? [obj: MBT-2.2.2] [KB#1580]
- g) Name the three quality characteristics. [obj: MBT-2.3.1] [KB#1581]
- h) Name two classic modeling mistakes. [obj: MBT-2.3.2] [KB#1582]
- i) Name two advantages of linking requirements. [obj: MBT-2.3.3] [KB#1583]
- j) Why write modeling guidelines? [obj: MBT-2.3.4] [KB#1584]
- k) What is the single-source problem? [obj: MBT-2.3.5] [KB#1585]
- l) What does a model simulator do? [obj: MBT-2.3.6] [KB#1586]
- m) Why develop and review the model iteratively? [obj: MBT-2.3.7] [KB#1587]

**Chapter 3: Selection Criteria for Test Case Generation** [KB#349]

- a) Name the six families of selection criteria. [obj: MBT-3.1.1] [KB#1588]
- b) What is the difference between composition and addition? [obj: MBT-3.1.2] [KB#1589]
- c) Name two model coverage criteria for state diagrams. [obj: MBT-3.1.3] [KB#1590]
- d) Which Foundation techniques do data-related criteria relate to? [obj: MBT-3.1.4] [KB#1591]
- e) Name the three degrees of generation automation. [obj: MBT-3.2.1] [KB#1592]
- f) What makes a selection reproducible? [obj: MBT-3.2.2] [KB#1593]
- g) Name one pro and one con of the random family. [obj: MBT-3.2.3] [KB#1594]

**Chapter 4: MBT Test Implementation and Execution** [KB#350]

- a) What do high-level test cases lack? [obj: MBT-4.1.1] [KB#1595]
- b) Define offline and online MBT. [obj: MBT-4.1.2] [KB#1596]
- c) Which work products can a requirement change affect? [obj: MBT-4.1.3] [KB#1597]
- d) Name the two ways to adapt tests for automation. [obj: MBT-4.2.1] [KB#1598]

**Chapter 5: Evaluating and Deploying an MBT Approach** [KB#353]

- a) Name two ROI savings. [obj: MBT-5.1.1] [KB#1599]
- b) How can contradicting organizational objectives be resolved? [obj: MBT-5.1.2] [KB#1600]
- c) Name two KPIs. [obj: MBT-5.1.3] [KB#1601]
- d) Name two good practices when deploying MBT. [obj: MBT-5.2.1] [KB#1602]
- e) Name two cost factors. [obj: MBT-5.2.2] [KB#1603]
- f) Which tools must the MBT tool integrate with? [obj: MBT-5.2.3] [KB#1604]

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#344]

a) effectiveness; efficiency; b) MBT solves all problems; MBT is just a matter of tooling; models are always correct; test case explosion will occur; c) modeling and the generation of testware; d) the test strategy; the test basis; defect reports and logs; guidelines; e) iteratively and incrementally, with tests generated per iteration and user stories in the test basis; f) automatic links between tests and requirements, and requirements coverage

**Chapter 2** [KB#346]

a) fewer than 15 modeling elements [KB#1575]; b) event [condition] / action; c) system model; environment or usage model; test model; d) verifying that the business workflow is implemented correctly; e) structural; data; behavioral; integrated; f) state transition diagrams; g) syntactic; semantic; pragmatic; h) wrong abstraction level; one model for everything; i) tests link to requirements; requirements coverage can be measured; j) they support review, a consistent syntax and reuse, and prevent classic mistakes; k) an error in the reused design model propagates, so tests lose independence; l) it executes paths through the model to validate it; m) errors and gaps are found before test execution

**Chapter 3** [KB#349]

a) requirements coverage; model coverage; data-related; random; scenario and pattern based; project-driven; b) composition keeps tests that fulfil all criteria; addition keeps tests that fulfil at least one; c) state coverage; transition coverage; transition-pair coverage; path coverage; d) equivalence partitioning and boundary value analysis; e) manual; automated; semi-automated; f) the same criteria on the same model give the same tests, with documented reasons; g) pro: finds unexpected tests; con: long tests without business meaning

**Chapter 4** [KB#350]

a) concrete values for input data and expected results; b) offline generates scripts first and runs them later; online generates and executes step by step; c) the model, the selection criteria, the adaptation layer; d) keyword-driven and data-driven adaptation

**Chapter 5** [KB#353]

a) early requirements validation; less test design effort; b) develop different MBT models for different test objectives; c) requirements coverage by generated tests; generated tests per person-day; d) configuration management of MBT work products; continuous integration; e) licensing; the initial model; f) configuration management; requirements management; test management; test automation tools
