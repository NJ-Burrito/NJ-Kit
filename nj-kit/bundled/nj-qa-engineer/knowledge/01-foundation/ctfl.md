# Certified Tester Foundation Level (CTFL) v4.0

> **Status:** current as far as the issuer's page shows: it offers the syllabus v4.0.1 for download [KB#1123], and a text search of the fetched page found no sunset, retirement or replacement notice (a search, not a verified entry). The syllabus in force is v4.0.1, an errata release of 15.09.2024 [KB#3]; v4.0 was the general release of 21.04.2023 [KB#2]. The product exists under exactly the name used here [KB#1].
> **Level:** Foundation   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 40 questions, pass mark 26, 60 minutes [KB#6] [KB#8] [KB#10]
> - explain the seven principles and the activities of the test process (K2)
> - distinguish error, defect, failure and root cause, and testing from debugging (K2)
> - compare test levels, test types, review types, and static with dynamic testing (K2)
> - derive test cases with equivalence partitioning, boundary value analysis, decision tables, state transition and ATDD (K3)
> - explain statement and branch coverage, error guessing, exploratory and checklist-based testing (K2)
> - estimate test effort, prioritise tests, rate risk and prepare a defect report (K3)
> - classify test tools and list the benefits and risks of test automation (K2)
## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name / code / version | Certified Tester Foundation Level (CTFL) v4.0 | [KB#1] |
| Release dates | v4.0 general release 21.04.2023; v4.0.1 errata 15.09.2024 | [KB#2] [KB#3] |
| Prerequisite to sit it | not confirmed (the issuer's page states no entry requirement for CTFL itself) | not confirmed |
| What it is a prerequisite for | all other ISTQB certifications where Foundation Level is required | [KB#5] |
| Exam | 40 questions · 40 points (one point each) · pass mark 26 points · 60 minutes | [KB#6] [KB#1859] [KB#1860] [KB#8] [KB#10] |
| Pass rule | at least 65% (26 / 40 = 65% [calc]) | [KB#9] |
| Extra time | +25% for candidates not examined in their native language, so 75 minutes [calc] | [KB#1861] |
| Minimum training time required by the syllabus | 1135 minutes (18 h 55 min) across six chapters | [KB#12] |
| Learning objectives | 64 in total: 14 K1, 42 K2, 8 K3 (counted from this book's objective entries, section 3 [calc]; the syllabus prints no total) | [calc] |
| Business outcomes | 14 (FL-BO1 to FL-BO14) | [calc] count of the FL-BO list in [KB#24] |

Two numbers worth memorising now: **26 of 40**, and **only 8 objectives are K3** [calc], five in chapter 4 (EP, BVA, decision tables, state transition, ATDD) and three in chapter 5 (estimation, prioritisation, defect report). That is where the exam is won.
## 2. Who it is for, and how to study this page
CTFL is the entry ticket to the ISTQB scheme. It teaches the shared vocabulary of testing, so that a tester in Amman, a developer in Berlin and a product owner on a call mean the same thing by "regression test" or "test condition". The issuer's page lists testers, test analysts, test engineers, test consultants, test managers, user acceptance testers and developers as the core audience, and also project managers, quality managers and business analysts who need the basics.

For a fresh QA engineer it matters twice. Job adverts and tenders still use "ISTQB Foundation" as a screening filter. More usefully, the syllabus is a compact toolbox: seven principles, a test process, four black-box and two white-box techniques, review types, a risk model and a defect report. The later Advanced certificates build on these words. The syllabus applies to Waterfall, Agile, DevOps and continuous delivery alike.

How to study this page:
1. Read the At a glance and Syllabus map sections once to see the shape.
2. Work through the Core concepts section chapter by chapter. Each objective has its own heading with its id, so a bank item can point straight to it.
3. Do the Try it and Now alone blocks with a pencil and check them against the answer key in section 9 only afterwards.
4. Sit mock 1 of the practice bank (practice/ctfl.md) against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book. The study calendar in section 9 says when.
## 3. Syllabus map
Minutes are the minimum accredited-training time per chapter; they also show where the exam weight sits. The syllabus uses three cognitive levels: K1 Remember, K2 Understand, K3 Apply [KB#1862].

| Ch. | Title | Minutes | Share of 1135 [calc] | Exam questions |
|---|---|---|---|---|
| 1 | Fundamentals of Testing | 180 [KB#13] | 15.9% [calc] | 8 [KB#1131] |
| 2 | Testing Throughout the Software Development Lifecycle | 130 [KB#14] | 11.5% [calc] | 6 [KB#1132] |
| 3 | Static Testing | 80 [KB#15] | 7.0% [calc] | 4 [KB#1133] |
| 4 | Test Analysis and Design | 390 [KB#16] | 34.4% [calc] | 11 [KB#1134] |
| 5 | Managing the Test Activities | 335 [KB#17] | 29.5% [calc] | 9 [KB#1135] |
| 6 | Test Tools | 20 [KB#18] | 1.8% [calc] | 2 [KB#1136] |

Shares are rounded to one decimal, so they add up to 100.1% [calc]. The exam-questions column and the K-level split of every chapter are quoted from the sentences of the Exam Structures & Rules tables v1.19 ("There is a total of N questions required for Chapter k"), one entry per chapter [KB#1131] [KB#1132] [KB#1133] [KB#1134] [KB#1135] [KB#1136]. The K totals are their sums: K1 = 8, K2 = 24, K3 = 8 [calc]. Which objectives share one exam question (the official groups) cannot be read from that PDF table, so it is not confirmed.

Every learning objective of the syllabus, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| FL-1.1.1 | K1 | Identify typical test objectives | [KB#1059] |
| FL-1.1.2 | K2 | Differentiate testing from debugging | [KB#1060] |
| FL-1.2.1 | K2 | Exemplify why testing is necessary | [KB#1061] |
| FL-1.2.2 | K1 | Recall the relation between testing and quality assurance | [KB#1062] |
| FL-1.2.3 | K2 | Distinguish between root cause, error, defect, and failure | [KB#1063] |
| FL-1.3.1 | K2 | Explain the seven testing principles | [KB#1064] |
| FL-1.4.1 | K2 | Explain the different test activities and related tasks | [KB#1065] |
| FL-1.4.2 | K2 | Explain the impact of context on the test process | [KB#1066] |
| FL-1.4.3 | K2 | Differentiate the testware that supports the test activities | [KB#1067] |
| FL-1.4.4 | K2 | Explain the value of maintaining traceability | [KB#1068] |
| FL-1.4.5 | K2 | Compare the different roles in testing | [KB#1069] |
| FL-1.5.1 | K2 | Give examples of the generic skills required for testing | [KB#1070] |
| FL-1.5.2 | K1 | Recall the advantages of the whole team approach | [KB#1071] |
| FL-1.5.3 | K2 | Distinguish the benefits and drawbacks of independence of testing | [KB#1072] |
| FL-2.1.1 | K2 | Explain the impact of the chosen software development lifecycle on testing | [KB#1073] |
| FL-2.1.2 | K1 | Recall good testing practices that apply to all software development lifecycles | [KB#1074] |
| FL-2.1.3 | K1 | Recall the examples of test-first approaches to development | [KB#1075] |
| FL-2.1.4 | K2 | Summarize how DevOps might have an impact on testing | [KB#1076] |
| FL-2.1.5 | K2 | Explain shift left | [KB#1077] |
| FL-2.1.6 | K2 | Explain how retrospectives can be used as a mechanism for process improvement | [KB#1078] |
| FL-2.2.1 | K2 | Distinguish the different test levels | [KB#1079] |
| FL-2.2.2 | K2 | Distinguish the different test types | [KB#1080] |
| FL-2.2.3 | K2 | Distinguish confirmation testing from regression testing | [KB#1081] |
| FL-2.3.1 | K2 | Summarize maintenance testing and its triggers | [KB#1082] |
| FL-3.1.1 | K1 | Recognize types of work products that can be examined by static testing | [KB#1083] |
| FL-3.1.2 | K2 | Explain the value of static testing | [KB#1084] |
| FL-3.1.3 | K2 | Compare and contrast static testing and dynamic testing | [KB#1085] |
| FL-3.2.1 | K1 | Identify the benefits of early and frequent stakeholder feedback | [KB#1086] |
| FL-3.2.2 | K2 | Summarize the activities of the review process | [KB#1087] |
| FL-3.2.3 | K1 | Recall which responsibilities are assigned to the principal roles when performing reviews | [KB#1088] |
| FL-3.2.4 | K2 | Compare and contrast the different review types | [KB#1089] |
| FL-3.2.5 | K1 | Recall the factors that contribute to a successful review | [KB#1090] |
| FL-4.1.1 | K2 | Distinguish black-box test techniques, white-box test techniques and experience-based test techniques | [KB#1091] |
| FL-4.2.1 | K3 | Use equivalence partitioning to derive test cases | [KB#1092] |
| FL-4.2.2 | K3 | Use boundary value analysis to derive test cases | [KB#1093] |
| FL-4.2.3 | K3 | Use decision table testing to derive test cases | [KB#1094] |
| FL-4.2.4 | K3 | Use state transition testing to derive test cases | [KB#1095] |
| FL-4.3.1 | K2 | Explain statement testing | [KB#1096] |
| FL-4.3.2 | K2 | Explain branch testing | [KB#1097] |
| FL-4.3.3 | K2 | Explain the value of white-box testing | [KB#1098] |
| FL-4.4.1 | K2 | Explain error guessing | [KB#1099] |
| FL-4.4.2 | K2 | Explain exploratory testing | [KB#1100] |
| FL-4.4.3 | K2 | Explain checklist-based testing | [KB#1101] |
| FL-4.5.1 | K2 | Explain how to write user stories in collaboration with developers and business representatives | [KB#1102] |
| FL-4.5.2 | K2 | Classify the different options for writing acceptance criteria | [KB#1103] |
| FL-4.5.3 | K3 | Use acceptance test-driven development (ATDD) to derive test cases | [KB#1104] |
| FL-5.1.1 | K2 | Exemplify the purpose and content of a test plan | [KB#1105] |
| FL-5.1.2 | K1 | Recognize how a tester adds value to iteration and release planning | [KB#1106] |
| FL-5.1.3 | K2 | Compare and contrast entry criteria and exit criteria | [KB#1107] |
| FL-5.1.4 | K3 | Use estimation techniques to calculate the required test effort | [KB#1108] |
| FL-5.1.5 | K3 | Apply test case prioritization | [KB#1109] |
| FL-5.1.6 | K1 | Recall the concepts of the test pyramid | [KB#1110] |
| FL-5.1.7 | K2 | Summarize the testing quadrants and their relationships with test levels and test types | [KB#1111] |
| FL-5.2.1 | K1 | Identify risk level by using risk likelihood and risk impact | [KB#1112] |
| FL-5.2.2 | K2 | Distinguish between project risks and product risks | [KB#1113] |
| FL-5.2.3 | K2 | Explain how product risk analysis may influence thoroughness and test scope | [KB#1114] |
| FL-5.2.4 | K2 | Explain what measures can be taken in response to analyzed product risks | [KB#1115] |
| FL-5.3.1 | K1 | Recall metrics used for testing | [KB#1116] |
| FL-5.3.2 | K2 | Summarize the purposes, content, and audiences for test reports | [KB#1117] |
| FL-5.3.3 | K2 | Exemplify how to communicate the status of testing | [KB#1118] |
| FL-5.4.1 | K2 | Summarize how configuration management supports testing | [KB#1119] |
| FL-5.5.1 | K3 | Prepare a defect report | [KB#1120] |
| FL-6.1.1 | K2 | Explain how different types of test tools support testing | [KB#1121] |
| FL-6.2.1 | K1 | Recall the benefits and risks of test automation | [KB#1122] |

## 4. Core concepts, explained
Each objective has its own heading with its id and level, so a bank item can refer to it, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording. Each syllabus part opens with its length, its share of the exam and an often-confused table: the exam swaps these pairs on purpose, so learn each pair side by side. The applied (K3) objectives carry a Worked example, a Try it and a Now alone block, in that order, and their answers are in the Answer key of the Exam preparation section.

**Chapter 1: Fundamentals of Testing (180 minutes) [KB#13]; exam: 8 questions, K1 = 2, K2 = 6, K3 = 0 [KB#1131]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Testing / debugging | Testing triggers failures or finds defects; debugging finds the cause, analyses it and removes it. |
| Error / defect / failure / root cause | The mistake a person makes; the flaw it leaves in a work product; the wrong behaviour users see; the earliest actionable reason behind the mistake. |
| Quality control / quality assurance | Control is product-oriented and corrective (testing); assurance is process-oriented and preventive. |
| Test analysis / test design | Analysis decides what to test (test conditions); design decides how to test (test cases and test data). |
| Test management role / testing role | Management plans, monitors, controls and completes; testing analyses, designs, implements and executes. |
| Benefit / drawback of independence | A benefit is seeing different failures; drawbacks are isolation, delays and developers feeling less responsible for quality. |


### FL-1.1.1 Identify typical test objectives (K1) {#FL-1.1.1}
Syllabus objective [KB#1059].

Testing can evaluate work products such as requirements and code, trigger failures and find defects, ensure the required coverage of a test object, reduce the risk of inadequate quality, verify that requirements are met, check compliance with contractual, legal and regulatory requirements, give stakeholders the information to decide, build confidence in quality, and validate that the test object works as stakeholders expect. The objectives depend on context, so a test plan says which ones it pursues.

### FL-1.1.2 Differentiate testing from debugging (K2) {#FL-1.1.2}
Syllabus objective [KB#1060].

Testing triggers failures (dynamic testing) or finds defects directly (static testing). Debugging is a separate activity: it finds the cause of a failure, analyses it and removes it. After a fix, confirmation testing checks that the failure is gone and regression testing checks that nothing else broke.

### FL-1.2.1 Exemplify why testing is necessary (K2) {#FL-1.2.1}
Syllabus objective [KB#1061].

Testing finds defects that can then be removed, which raises quality; it represents stakeholders' interests during development; and contracts, laws or standards may require it. Example: a pricing defect found in a test costs a code change, the same defect found by customers costs refunds and trust.

### FL-1.2.2 Recall the relation between testing and quality assurance (K1) {#FL-1.2.2}
Syllabus objective [KB#1062].

Testing is a quality control activity: it is product-oriented and corrective, because it finds defects in what has been built. Quality assurance (QA) is process-oriented and preventive: it makes sure the way of working is followed so that fewer defects are made. Good testing supports QA, and QA supports good testing.

### FL-1.2.3 Distinguish between root cause, error, defect, and failure (K2) {#FL-1.2.3}
Syllabus objective [KB#1063].

A person makes an error (a mistake) and puts a defect into a work product; running the defect can cause a failure; the root cause is the earliest actionable reason, found by root cause analysis. Example: the product owner states the VAT rule wrongly (root cause), the developer codes the wrong rate (error, then defect), the invoice shows a wrong total in production (failure). A false positive reports a defect that is not there; a false negative misses one that is.

### FL-1.3.1 Explain the seven testing principles (K2) {#FL-1.3.1}
Syllabus objective [KB#1064].

The seven principles, named so you can match a scenario to one: (1) testing shows the presence, not the absence, of defects; (2) exhaustive testing is impossible, so use techniques and risk; (3) early testing saves time and money; (4) defects cluster together; (5) tests wear out, so refresh them; (6) testing is context dependent; (7) the absence-of-defects fallacy: a system with no known defects can still fail the users' needs.

### FL-1.4.1 Explain the different test activities and related tasks (K2) {#FL-1.4.1}
Syllabus objective [KB#1065].

The activities are test planning, test monitoring and control, test analysis, test design, test implementation, test execution and test completion. They are iterative, not strictly sequential. Keep two questions apart: analysis decides what to test (test conditions), design decides how to test (test cases and test data).

### FL-1.4.2 Explain the impact of context on the test process (K2) {#FL-1.4.2}
Syllabus objective [KB#1066].

The same test process is shaped by context: stakeholders and their expectations, the team, the business domain, technical factors, project constraints (scope, time, budget, resources), organisational factors, the software development lifecycle and the available tools. A banking app and a game are tested differently. For example, a safety-critical or regulated domain usually calls for more formal and more documented testing than an internal tool.

### FL-1.4.3 Differentiate the testware that supports the test activities (K2) {#FL-1.4.3}
Syllabus objective [KB#1067].

Each activity leaves testware: the test plan (planning); progress reports (monitoring and control); prioritised test conditions (analysis); test cases, charters and coverage items (design); test procedures, suites, test data and the execution schedule (implementation); test logs and defect reports (execution); the completion report, lessons learned and change requests (completion).

### FL-1.4.4 Explain the value of maintaining traceability (K2) {#FL-1.4.4}
Syllabus objective [KB#1068].

Traceability links test basis, test conditions, test cases, results and defects. It lets you measure coverage, run impact analysis when a requirement changes, make testing auditable, and explain progress and quality to stakeholders in terms they understand.

### FL-1.4.5 Compare the different roles in testing (K2) {#FL-1.4.5}
Syllabus objective [KB#1069].

Two roles exist. The test management role owns the test process, the team and the leadership of planning, monitoring and control, and completion. The testing role owns the engineering side: analysis, design, implementation and execution. One person can hold both, and the roles shift over a project.

### FL-1.5.1 Give examples of the generic skills required for testing (K2) {#FL-1.5.1}
Syllabus objective [KB#1070].

Generic skills: testing knowledge, thoroughness, carefulness, curiosity and attention to detail, communication skills (listening, giving feedback constructively), analytical and critical thinking, creativity, technical knowledge and domain knowledge. Defects must be reported as facts about the product, never as criticism of a person.

### FL-1.5.2 Recall the advantages of the whole team approach (K1) {#FL-1.5.2}
Syllabus objective [KB#1071].

In the whole team approach any team member with the right skills can do any task, everyone is responsible for quality, and the team shares one workspace (physical or virtual). Benefits: better communication and team dynamics, more skills in the team, and testers working with business representatives and developers from the start.

### FL-1.5.3 Distinguish the benefits and drawbacks of independence of testing (K2) {#FL-1.5.3}
Syllabus objective [KB#1072].

Independence runs from the author (none) through peers in the team, testers outside the team, to testers outside the organisation (very high). Benefit: independent testers see different failures and can challenge assumptions. Drawbacks: isolation from developers, delayed feedback, an adversarial relationship, developers feeling less responsible for quality, and testers blamed as a bottleneck.

**Chapter 2: Testing Throughout the Software Development Lifecycle (130 minutes) [KB#14]; exam: 6 questions, K1 = 2, K2 = 4, K3 = 0 [KB#1132]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Test level / test type | A level says at which stage and on which object you test; a type says what you test (functional, non-functional, black-box, white-box, change-related), and any type can occur at any level. |
| Confirmation / regression testing | Confirmation re-checks the defect that was fixed; regression looks for side effects elsewhere. |
| TDD / ATDD / BDD | TDD drives code with component tests; ATDD derives tests from acceptance criteria; BDD states behaviour as readable Given / When / Then examples. |
| Component integration / system integration testing | The first targets interfaces between components; the second targets interfaces between systems or services. |
| Modification / migration / retirement | The three kinds of maintenance-testing trigger: a change to the running system, a move to another platform, and the end of the system's life. |
| Sequential / iterative models | Sequential models test mostly after the build; iterative models test in every iteration and rely on regression automation. |


### FL-2.1.1 Explain the impact of the chosen software development lifecycle on testing (K2) {#FL-2.1.1}
Syllabus objective [KB#1073].

The lifecycle changes the scope and timing of test activities, the level of test documentation, the choice of techniques, the extent of automation and the tester's role. Sequential models (waterfall, V-model) test mostly after build; iterative and incremental models (Scrum, Kanban) test in every iteration and rely on regression automation.

### FL-2.1.2 Recall good testing practices that apply to all software development lifecycles (K1) {#FL-2.1.2}
Syllabus objective [KB#1074].

Four practices hold in every lifecycle: each development activity has a matching test activity; each test level has its own test objectives; test analysis and design for a level start during the matching development activity; and testers join discussions that define and refine requirements and review work products as soon as drafts exist.

### FL-2.1.3 Recall the examples of test-first approaches to development (K1) {#FL-2.1.3}
Syllabus objective [KB#1075].

Test-first approaches write the tests before the code: test-driven development (TDD) drives code from component tests, acceptance test-driven development (ATDD) derives tests from acceptance criteria, and behaviour-driven development (BDD) expresses behaviour in plain Given When Then sentences.

### FL-2.1.4 Summarize how DevOps might have an impact on testing (K2) {#FL-2.1.4}
Syllabus objective [KB#1076].

DevOps gives fast feedback on code quality, supports shift left through continuous integration with component tests and static analysis, helps build stable test environments, increases attention to non-functional quality and reduces repeated manual testing through the delivery pipeline. Challenges: the pipeline must be defined and its tools maintained, and automation needs extra effort.

### FL-2.1.5 Explain shift left (K2) {#FL-2.1.5}
Syllabus objective [KB#1077].

Shift left means doing testing activities earlier: reviewing specifications from a tester's view, writing tests before code (TDD, ATDD, BDD), using continuous integration and delivery for fast feedback, running static analysis before dynamic tests and starting non-functional tests at component level.

### FL-2.1.6 Explain how retrospectives can be used as a mechanism for process improvement (K2) {#FL-2.1.6}
Syllabus objective [KB#1078].

A retrospective is held at the end of a project or iteration: the team discusses what worked, what to improve and how, and records the agreed actions. For testing it raises effectiveness and efficiency, the quality of testware and of the test basis, and the cooperation between development and testing. Typical benefits: higher test effectiveness and efficiency, better quality of the testware and of the test basis, team bonding and learning, and better cooperation between development and testing.

### FL-2.2.1 Distinguish the different test levels (K2) {#FL-2.2.1}
Syllabus objective [KB#1079].

Five test levels: component, component integration, system, system integration and acceptance (user, operational, contractual and regulatory acceptance, alpha and beta). Levels differ in test object, test objectives, test basis, typical defects and failures, and approach and responsibilities. Component integration testing targets the interfaces and interactions between components.

### FL-2.2.2 Distinguish the different test types (K2) {#FL-2.2.2}
Syllabus objective [KB#1080].

Test types are groups of tests with one purpose: functional (what the system does), non-functional (how well, for example performance efficiency, compatibility, usability, reliability, security, maintainability, portability), black-box (from the specification) and white-box (from the structure). Any type can be applied at any level. Change-related testing re-runs tests after a fix or change: confirmation testing checks the fix, regression testing looks for side effects elsewhere.

### FL-2.2.3 Distinguish confirmation testing from regression testing (K2) {#FL-2.2.3}
Syllabus objective [KB#1081].

Confirmation testing asks: is the original defect fixed? It re-runs the failed tests. Regression testing asks: did the change break anything else, in this component or elsewhere? Regression suites run many times and change slowly, so they are strong candidates for early automation.

### FL-2.3.1 Summarize maintenance testing and its triggers (K2) {#FL-2.3.1}
Syllabus objective [KB#1082].

Maintenance testing is testing a live system after a change. Triggers: modification (enhancements, corrections, emergency fixes, environment upgrades, patches), migration to another platform (including data conversion) and retirement (data migration or archiving). Its scope depends on the risk of the change, the size of the system and of the change; impact analysis tells you how wide to go.

**Chapter 3: Static Testing (80 minutes) [KB#15]; exam: 4 questions, K1 = 2, K2 = 2, K3 = 0 [KB#1133]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Static / dynamic testing | Static testing examines a work product without running it; dynamic testing runs the software to trigger failures. |
| Walkthrough / technical review / inspection | A walkthrough is led by the author; a technical review is led by a moderator with technical reviewers; an inspection is the most formal, with a defined process and exit criteria. |
| Informal review / inspection | The informal review has no defined process and no formal output; the inspection has both. |
| Moderator / scribe / manager | The moderator runs the meeting, the scribe records, the manager decides what is reviewed and provides resources. |
| Review / static analysis tool | A review fits any work product people can read; a tool needs a formal structure such as code or a model. |


### FL-3.1.1 Recognize types of work products that can be examined by static testing (K1) {#FL-3.1.1}
Syllabus objective [KB#1083].

Almost any work product a person can read can be examined: requirements and specifications, epics and user stories with acceptance criteria, architecture and design, code, test plans and test cases, user guides, contracts, project plans and models. Static analysis tools apply to code and other formally structured work products.

### FL-3.1.2 Explain the value of static testing (K2) {#FL-3.1.2}
Syllabus objective [KB#1084].

Static testing finds defects early, when they are cheapest to fix, and finds defects dynamic testing cannot, such as ambiguity in a requirement, unreachable code or a design pattern used wrongly. It also improves communication and a shared understanding of the work product. Further values: defects that dynamic testing cannot find (for example unreachable code), better design and more maintainable code that raise development productivity, lower cost and time of development and testing, and better communication between team members.

### FL-3.1.3 Compare and contrast static testing and dynamic testing (K2) {#FL-3.1.3}
Syllabus objective [KB#1085].

Static testing finds defects directly in a work product without running it; dynamic testing runs the software and sees failures. Static can start earlier and judge maintainability; only dynamic finds run-time problems such as memory leaks or slow response. They complement each other, and both can address functional and non-functional quality.

### FL-3.2.1 Identify the benefits of early and frequent stakeholder feedback (K1) {#FL-3.2.1}
Syllabus objective [KB#1086].

Early and frequent stakeholder feedback lets quality problems be communicated early and prevents misunderstanding of requirements. Without it the product may drift from the stakeholders' vision, causing costly rework, missed deadlines and blame.

### FL-3.2.2 Summarize the activities of the review process (K2) {#FL-3.2.2}
Syllabus objective [KB#1087].

The review process has five activities: planning (scope, purpose, exit criteria, effort), review initiation (distribute the work product and explain roles and objectives), individual review (each reviewer notes potential defects), communication and analysis (discuss, prioritise, decide on each finding and take a review decision) and fixing and reporting (defect reports, fixes, metrics, check of exit criteria).

### FL-3.2.3 Recall which responsibilities are assigned to the principal roles when performing reviews (K1) {#FL-3.2.3}
Syllabus objective [KB#1088].

Manager: decides what is reviewed and provides resources. Author: creates and fixes the work product. Moderator (facilitator): runs the meeting, mediates and manages time. Scribe: records defects, decisions and findings. Reviewer: examines the work product. Review leader: takes overall responsibility, chooses participants, time and place.

### FL-3.2.4 Compare and contrast the different review types (K2) {#FL-3.2.4}
Syllabus objective [KB#1089].

In rising formality: an informal review has no defined process; a walkthrough is led by the author and educates reviewers and builds consensus; a technical review is led by a trained moderator with technically qualified reviewers; an inspection is the most formal, led by a trained facilitator (never the author), with defined roles, checklists and collected metrics.

### FL-3.2.5 Recall the factors that contribute to a successful review (K1) {#FL-3.2.5}
Syllabus objective [KB#1090].

Success factors: clear objectives and measurable exit criteria, a review type that fits the objective and work product, reviews in small chunks so concentration lasts, feedback to authors and stakeholders, enough preparation time, management support, a culture of learning rather than blame, training and well-run meetings.

**Chapter 4: Test Analysis and Design (390 minutes) [KB#16]; exam: 11 questions, K1 = 0, K2 = 6, K3 = 5 [KB#1134]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| EP / BVA | EP uses one value per partition; BVA uses the edges of ordered partitions only. |
| 2-value / 3-value BVA | 2-value takes each boundary and its neighbour in the adjacent partition; 3-value takes each boundary and both neighbours. |
| Valid transitions / all transitions coverage | The first exercises the valid transitions only; the second also attempts the invalid ones. |
| Statement / branch coverage | Statement counts executed statements; branch counts executed decision outcomes; full branch coverage implies full statement coverage, not the reverse. |
| Error guessing / exploratory / checklist-based | Error guessing attacks a list of likely errors; exploratory designs and executes together in a time-boxed session; checklist-based follows a maintained high-level list. |
| Scenario-oriented / rule-oriented criteria | Scenario-oriented criteria use Given / When / Then; rule-oriented criteria are a list of rules or a table of inputs and outputs. |


### FL-4.1.1 Distinguish black-box test techniques, white-box test techniques and experience-based test techniques (K2) {#FL-4.1.1}
Syllabus objective [KB#1091].

Black-box techniques derive tests from the specification without looking at the code and find deviations from requirements. White-box techniques derive tests from the structure (code, architecture) and measure coverage of structure items. Experience-based techniques use the tester's knowledge of past defects. Every technique has coverage items, and coverage is items exercised divided by items identified.

### FL-4.2.1 Use equivalence partitioning to derive test cases (K3) {#FL-4.2.1}
Syllabus objective [KB#1092].

Equivalence partitioning (EP) divides the inputs into partitions whose values the software should treat the same way, so one test per partition is enough. Partitions must not overlap and must not be empty. Valid partitions hold values the component should process, invalid partitions hold values it should reject, so include them. Coverage is partitions exercised divided by partitions identified. With several inputs the simplest criterion is Each Choice: every partition of every input at least once.

*Worked example.* An exam portal accepts an integer score from 0 to 100: 0 to 49 is "fail", 50 to 100 is "pass", anything else is rejected.
- Partition: P1; Range: below 0; Valid?: invalid; Test value: -5
- Partition: P2; Range: 0 to 49; Valid?: valid (fail); Test value: 30
- Partition: P3; Range: 50 to 100; Valid?: valid (pass); Test value: 75
- Partition: P4; Range: above 100; Valid?: invalid; Test value: 120
- Four tests give 4 / 4 = 100% EP coverage. Running only 30 and 75 gives 2 / 4 = 50%.

*Try it.* A field accepts a whole quantity from 1 to 50. Partitions so far: P1 below 1 (invalid) and P2 1 to 50 (valid). Finish: name the missing partition P3, pick one value for each partition, and give the EP coverage of the two tests 25 and 51.

*Now alone.* A parcel service ships whole weights from 0 to 5 kg as standard and from 6 to 20 kg as freight; anything else is refused. List the partitions with one test value each, and say how many tests give 100% EP coverage.

### FL-4.2.2 Use boundary value analysis to derive test cases (K3) {#FL-4.2.2}
Syllabus objective [KB#1093].

Boundary value analysis (BVA) applies to ordered partitions, because defects hide where a boundary is shifted or missing. A boundary value is the minimum or maximum of a partition. 2-value BVA tests each boundary value and its closest neighbour in the adjacent partition; 3-value BVA tests the boundary value and both neighbours. Coverage is boundary values exercised divided by boundary values identified.

*Worked example.* Same exam portal. Boundary values: 0 and 49 (fail), 50 and 100 (pass).
- Version: 2-value; Values to test: -1, 0, 49, 50, 100, 101; Count: 6
- Version: 3-value; Values to test: -1, 0, 1, 48, 49, 50, 51, 99, 100, 101; Count: 10
- If the code says `score > 50` instead of `score >= 50`, the value 50 returns "fail" instead of "pass" and both versions catch it. The extra values of the 3-value set expose other faults: a developer who writes `x == 10` instead of `x <= 10` passes the 2-value tests 10 and 11, and only 9 shows the defect.

*Try it.* A field accepts an integer age from 18 to 65; other values are invalid. For the boundary value 18, 2-value BVA gives 17 and 18. Finish: do the same for 65, then list the full 2-value set and its size.

*Now alone.* A field accepts integers from 1 to 1000. Orders of 1 to 99 get no discount, 100 to 500 get a discount, 501 to 1000 need manual approval. Ignore values outside the field. Give the 2-value and the 3-value sets for the boundaries between the three partitions, and their sizes.

### FL-4.2.3 Use decision table testing to derive test cases (K3) {#FL-4.2.3}
Syllabus objective [KB#1094].

Decision table testing suits business rules where combinations of conditions give different outcomes. Rows hold conditions and actions, and each column is a rule. Notation: T and F for a condition, - for irrelevant, N/A for infeasible, X for an action that occurs. Coverage items are the feasible columns; n Boolean conditions give 2^n columns before you minimise by merging columns where a condition does not matter.

*Worked example.* Rule text: "Members get 10% off. Orders of 100 or more ship free. A coupon gives 5% off." Asked what happens when a member also has a coupon, the product owner decides: a coupon cannot be combined with the member discount.
- Member; R1: T; R2: T; R3: T; R4: T; R5: F; R6: F; R7: F; R8: F
- Order >= 100; R1: T; R2: T; R3: F; R4: F; R5: T; R6: T; R7: F; R8: F
- Coupon; R1: T; R2: F; R3: T; R4: F; R5: T; R6: F; R7: T; R8: F
- 10% off; R1: X; R2: X; R3: X; R4: X
- Free shipping; R1: X; R2: X; R5: X; R6: X
- 5% off; R5: X; R7: X
- Three conditions give 2^3 = 8 columns. For a member the coupon is irrelevant, so R1 and R2 merge into (T, T, -) and R3 and R4 into (T, F, -). Six columns remain, and 6 tests give 6 / 6 = 100% decision-table coverage. The rule text never said what a member with a coupon gets; the table forced the question before any code existed.

*Try it.* Rule: delivery is free for members, and for non-members whose basket is 50 or more. Conditions: Member, Basket >= 50. The four columns are (T, T), (T, F), (F, T) and (F, F); delivery is free in the first three. Finish: which columns merge, how many remain, and what is the coverage of 3 tests?

*Now alone.* A loan is allowed only if the card is valid, the member has fewer than 5 books out and nobody else has reserved the book. Conditions: Valid card, Fewer than 5 books, Reserved by someone else. Draw the full table, then minimise it: how many columns before and after?

### FL-4.2.4 Use state transition testing to derive test cases (K3) {#FL-4.2.4}
Syllabus objective [KB#1095].

A state diagram shows states and valid transitions; a transition label reads event [guard] / action. A state table has states as rows and events as columns, and its empty cells are the invalid transitions. The syllabus names three coverage criteria: all states (the weakest), valid transitions (0-switch, the most used) and all transitions (valid ones executed, invalid ones attempted, each in its own test to avoid defect masking). Valid-transition coverage guarantees all-states coverage; all-transitions guarantees both and is the minimum for safety-critical software.

*Worked example.* An order has five states and five valid transitions.
- State \ Event: Created; pay: Paid; cancel: Cancelled
- State \ Event: Paid; ship: Shipped; cancel: Cancelled (refund)
- State \ Event: Shipped; deliver: Delivered
- State \ Event: Delivered
- State \ Event: Cancelled
- The table has 5 x 4 = 20 cells: 5 valid and 15 invalid.
- - All states: two tests are enough, (pay, ship, deliver) and (cancel), which reach all 5 states.
- - Valid transitions: three tests, (pay, ship, deliver), (cancel) and (pay, cancel), cover all 5 valid transitions: 5 / 5.
- - All transitions: the three tests above plus 15 single-attempt tests such as "deliver while Created": (5 + 15) / 20 = 100%.
- The invalid tests matter commercially: can a shipped order be cancelled and refunded?

*Try it.* A document has states Draft, Submitted and Approved and events submit, approve and reject. Valid transitions: Draft + submit gives Submitted; Submitted + approve gives Approved; Submitted + reject gives Draft. Start the state table (3 x 3 = 9 cells) and finish: how many cells are invalid, and can ONE test cover every valid transition?

*Now alone.* A ticket has states Open, InProgress and Closed and events start, close and reopen. Valid transitions: Open + start gives InProgress; Open + close gives Closed; InProgress + close gives Closed; Closed + reopen gives Open. Give the number of cells, valid and invalid transitions, the shortest test for valid-transition coverage, and the number of tests for all-transitions coverage.

### FL-4.3.1 Explain statement testing (K2) {#FL-4.3.1}
Syllabus objective [KB#1096].

Statement coverage is executable statements exercised divided by all executable statements. Example: for a function with two separate if decisions, one test that takes both true outcomes runs every statement, so statement coverage is full, yet the false outcomes were never taken.

### FL-4.3.2 Explain branch testing (K2) {#FL-4.3.2}
Syllabus objective [KB#1097].

A branch is a transfer of control between two nodes of the control flow, unconditional or conditional (the true and false outcomes of a decision). Branch coverage is branches exercised divided by all branches. Full branch coverage guarantees full statement coverage, not the other way round.

### FL-4.3.3 Explain the value of white-box testing (K2) {#FL-4.3.3}
Syllabus objective [KB#1098].

White-box testing takes the implementation into account, so it can find defects even when the specification is vague or outdated, and coverage gives an objective measure that does not depend on the tester's bias. Its weakness: it cannot find defects of omission, requirements the code never implemented.

### FL-4.4.1 Explain error guessing (K2) {#FL-4.4.1}
Syllabus objective [KB#1099].

Error guessing uses the tester's knowledge of past failures and typical developer mistakes to predict defects. A fault attack works through a list of likely failures, for example empty input, a huge file, special characters or a wrong date format.

### FL-4.4.2 Explain exploratory testing (K2) {#FL-4.4.2}
Syllabus objective [KB#1100].

In exploratory testing design, execution and learning happen together, usually in a time-boxed session guided by a test charter, followed by a debrief. It is valuable when the specification is thin or time is short, and it complements scripted testing.

### FL-4.4.3 Explain checklist-based testing (K2) {#FL-4.4.3}
Syllabus objective [KB#1101].

Checklist-based testing derives test conditions from a checklist built from experience, defect data, what users value and why software fails. Items are phrased as questions, kept high level, and updated as experience grows.

### FL-4.5.1 Explain how to write user stories in collaboration with developers and business representatives (K2) {#FL-4.5.1}
Syllabus objective [KB#1102].

A user story has three Cs: Card (the short statement), Conversation (the discussion that explains it) and Confirmation (the acceptance criteria). Good stories follow INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable. Testers add value by asking the questions that expose gaps.

### FL-4.5.2 Classify the different options for writing acceptance criteria (K2) {#FL-4.5.2}
Syllabus objective [KB#1103].

Acceptance criteria can be scenario-oriented (Given When Then), rule-oriented (a verification list or an input-output table) or written in another format the team agrees on. Whatever the format, each criterion must be clear enough to be tested.

### FL-4.5.3 Use acceptance test-driven development (ATDD) to derive test cases (K3) {#FL-4.5.3}
Syllabus objective [KB#1104].

Acceptance test-driven development (ATDD) is a test-first approach. A specification workshop with a business representative, a developer and a tester clears up gaps and ambiguity in the user story and fixes the acceptance criteria. Tests are then derived from those criteria before the feature is built: positive tests first (correct behaviour, no exceptions), then negative tests, then non-functional tests. Tests are written so stakeholders understand them, for example in Given When Then form, and they become executable requirements.

*Worked example.* Story: "As a member I want to reset my password so that I can regain access." Rule-oriented criteria: the reset link is valid for 30 minutes; the new password has at least 8 characters; the previous password is refused.
- Test: T1; Type: positive; Check: link used at minute 10, password of 12 characters: accepted
- Test: T2; Type: negative; Check: link used at minute 31: refused
- Test: T3; Type: negative; Check: password of 7 characters: refused
- Test: T4; Type: negative; Check: password equal to the previous one: refused
- Test: T5; Type: non-functional; Check: the reset page answers within 2 seconds under normal load

*Try it.* Story: "As a shopper I want to apply a coupon so that I get a discount." Criteria: a coupon code has 6 characters; one coupon per order; expired coupons are rejected. Given: T1 positive, a valid 6-character coupon shows the discount. Finish: write the negative tests, one per criterion.

*Now alone.* Story: "As a customer I want to download my invoice as a PDF so that I can file it." Criteria: only for orders in status Paid; the file is under 5 MB; the download starts within 3 seconds. Derive the tests in the required order: positive, negative, non-functional.

**Chapter 5: Managing the Test Activities (335 minutes) [KB#17]; exam: 9 questions, K1 = 1, K2 = 5, K3 = 3 [KB#1135]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Entry / exit criteria | Entry criteria are preconditions to start an activity; exit criteria are postconditions that say it is done. |
| Project risk / product risk | A project risk threatens how the project is managed and controlled; a product risk threatens the quality of the product. |
| Severity / priority | Severity is the impact on stakeholders; priority is the order in which to fix. |
| Test progress report / test completion report | Progress is reported during the work; completion is the summary at the end, with residual risks. |
| Ratio-based / extrapolation / Wideband Delphi / three-point | Historical ratios; extrapolating measurements from the current project; iterative expert estimation; a weighted estimate from optimistic, likely and pessimistic values. |
| Mitigation / acceptance / transfer / contingency plan | Mitigation by testing lowers the risk level; acceptance lives with it; transfer hands part to a third party; a contingency plan prepares the reaction. |


### FL-5.1.1 Exemplify the purpose and content of a test plan (K2) {#FL-5.1.1}
Syllabus objective [KB#1105].

A test plan records context (scope, objectives, test basis), assumptions and constraints, stakeholders, communication, a risk register, the test approach (levels, types, techniques, criteria, independence, metrics, data and environment), and the budget and schedule. It is a living document, updated as the project changes.

### FL-5.1.2 Recognize how a tester adds value to iteration and release planning (K1) {#FL-5.1.2}
Syllabus objective [KB#1106].

In iteration planning the tester joins user story writing, risk analysis, testability checks, task breakdown and effort estimates. In release planning the tester helps define epics, stories and acceptance criteria, takes part in risk analysis and estimates test effort across the release.

### FL-5.1.3 Compare and contrast entry criteria and exit criteria (K2) {#FL-5.1.3}
Syllabus objective [KB#1107].

Entry criteria are preconditions to start an activity: environment ready, test basis available, smoke tests passed. Exit criteria say when to stop: planned coverage reached, unresolved defects within limits, planned tests run. In Agile they appear as the Definition of Ready and the Definition of Done.

### FL-5.1.4 Use estimation techniques to calculate the required test effort (K3) {#FL-5.1.4}
Syllabus objective [KB#1108].

Estimation predicts the effort a test task needs. The syllabus names four techniques: ratios (effort ratios taken from past projects), extrapolation (measured data from the first iterations of the current project), Wideband Delphi (experts estimate alone, discuss deviations and repeat; Planning Poker is a variant) and three-point estimation: E = (a + 4m + b) / 6 from the optimistic a, most likely m and pessimistic b estimates, with the standard deviation SD = (b - a) / 6. [calc]

*Worked example.* Ratios: past projects ran a development-to-test effort ratio of 3:2 and the new project has 600 person-days of development, so test effort = 600 x 2 / 3 = 400 person-days. Three-point: a = 6, m = 9, b = 18 person-hours gives E = (6 + 36 + 18) / 6 = 10 and SD = (18 - 6) / 6 = 2, reported as 10 +/- 2, so between 8 and 12 person-hours. Extrapolation: the last three iterations took 30, 36 and 33 person-hours, so the forecast is (30 + 36 + 33) / 3 = 33 person-hours.

*Try it.* Ratios: past projects ran a development-to-test effort ratio of 4:1 and the new project has 200 person-days of development. First step: test effort = 200 x 1 / 4. Finish the calculation.

*Now alone.* Three-point: a = 3, m = 6, b = 21 person-hours. Give E, SD and the range E +/- SD.

### FL-5.1.5 Apply test case prioritization (K3) {#FL-5.1.5}
Syllabus objective [KB#1109].

Test case prioritisation puts tests in execution order. Strategies: risk-based (highest risk level first), coverage-based (the tests that reach the most coverage first; "additional coverage" picks next the test that adds the most new coverage) and requirements-based (by the priority of the requirement). A dependency overrides priority: if a high-priority test needs a lower-priority one first, the lower one runs first.

*Worked example.* T1 payment, risk 15, needs T2; T2 login, risk 12; T3 page layout, risk 4; T4 refund, risk 10, needs T1. By risk the order is T1, T2, T4, T3; the dependency of T1 on T2 moves T2 first: T2, T1, T4, T3.

*Try it.* Tests A (risk 8), B (risk 20, needs D), C (risk 12) and D (risk 5). By risk the order is B, C, A, D. Finish: apply the dependency.

*Now alone.* Tests P (risk 10), Q (risk 25, needs R), R (risk 7, needs S), S (risk 3) and T (risk 15). Give the execution order.

### FL-5.1.6 Recall the concepts of the test pyramid (K1) {#FL-5.1.6}
Syllabus objective [KB#1110].

The test pyramid shows that many small, fast, isolated tests (component level) belong at the bottom, fewer integration or service tests in the middle, and a few slow end-to-end tests at the top. The higher the layer, the more costly and slower each test.

### FL-5.1.7 Summarize the testing quadrants and their relationships with test levels and test types (K2) {#FL-5.1.7}
Syllabus objective [KB#1111].

The quadrants split tests by audience and purpose. Q1 technology-facing and supporting the team: component and integration tests. Q2 business-facing and supporting the team: functional tests, examples, API tests. Q3 business-facing and critiquing the product: exploratory, usability and user acceptance tests. Q4 technology-facing and critiquing the product: smoke tests and non-functional tests apart from usability.

### FL-5.2.1 Identify risk level by using risk likelihood and risk impact (K1) {#FL-5.2.1}
Syllabus objective [KB#1112].

Risk level combines likelihood and impact. Quantitatively, level = likelihood x impact; qualitatively, a risk matrix. Example: payment fails under load, likelihood 3 and impact 5 on a five-point scale, level 15 [calc]; login page misaligned on a tablet, 4 x 1, level 4 [calc]. Test the first harder and earlier.

### FL-5.2.2 Distinguish between project risks and product risks (K2) {#FL-5.2.2}
Syllabus objective [KB#1113].

Project risks concern managing the project: organisational delays, skill gaps and conflicts, scope creep, poor tool support, supplier failure. Product risks concern the quality of the product: a wrong calculation, a security hole, inadequate response time, a poor user experience.

### FL-5.2.3 Explain how product risk analysis may influence thoroughness and test scope (K2) {#FL-5.2.3}
Syllabus objective [KB#1114].

Product risk analysis decides which test levels, types and techniques to use, how thoroughly each area is tested, and in which order. High risks get deeper, earlier and more independent testing; low risks get less.

### FL-5.2.4 Explain what measures can be taken in response to analyzed product risks (K2) {#FL-5.2.4}
Syllabus objective [KB#1115].

Responses to a product risk: choose testers with suitable experience, run reviews and static analysis, apply techniques and coverage levels that fit the risk, add the right test types and run dynamic and regression testing. Risk can also be accepted, transferred or covered by a contingency plan, and it is monitored afterwards.

### FL-5.3.1 Recall metrics used for testing (K1) {#FL-5.3.1}
Syllabus objective [KB#1116].

Metrics cover project progress (task completion, effort), test progress (cases run, passed, failed, blocked), product quality (availability, response time), defects (number found and fixed, defect density, defect detection percentage), risk (residual risk), coverage (requirements, code) and cost. Metric families: test progress (test cases run, passed and failed), defects (for example defect density), product quality (for example mean time to failure), risk (for example the residual risk level), coverage, and cost.

### FL-5.3.2 Summarize the purposes, content, and audiences for test reports (K2) {#FL-5.3.2}
Syllabus objective [KB#1117].

A test progress report serves the team during monitoring and control: period, progress against plan, impediments and workarounds, metrics, new risks and next steps. A test completion report serves stakeholders at a milestone: what was tested, deviations from plan, status against exit criteria, residual risks and reusable testware.

### FL-5.3.3 Exemplify how to communicate the status of testing (K2) {#FL-5.3.3}
Syllabus objective [KB#1118].

Status can be communicated by talking to the team, dashboards and task boards (CI/CD dashboards, burn-down charts), electronic channels such as email and chat, online documentation and formal test reports. Choose the channel by audience and urgency. The best form depends on the test strategy, regulations and, in a self-organising team, on the team itself.

### FL-5.4.1 Summarize how configuration management supports testing (K2) {#FL-5.4.1}
Syllabus objective [KB#1119].

Configuration management identifies and version-controls every item, including testware and the test object, and keeps their relationships and traceability. It lets a failure be reproduced against the exact build and keeps builds and releases consistent in continuous delivery.

### FL-5.5.1 Prepare a defect report (K3) {#FL-5.5.1}
Syllabus objective [KB#1120].

A defect report must let someone who was not there reproduce and judge the problem. Fields: a unique identifier, a title with a short summary, the date, issuing organisation and author, the test object and test environment, the context (test case, activity, lifecycle phase, technique), a description of the failure with steps to reproduce, logs and screenshots, the expected and the actual result, the severity (impact on stakeholders), the priority to fix, the status and references. Severity is the impact; priority is the order of fixing; fill both.

*Worked example.* Illustrative data.
- Field: ID; Content: DEF-0412
- Field: Title; Content: Order total shows 100.00 instead of 90.00 for a member
- Field: Date and author; Content: 2026-03-02, Rana
- Field: Test object and environment; Content: Checkout 2.3 on staging
- Field: Steps; Content: add an item priced 100.00, sign in as a member, open the basket
- Field: Expected result; Content: total 90.00 (10% member discount)
- Field: Actual result; Content: total 100.00
- Field: Severity and priority; Content: high (wrong amount charged); high
- Field: Status; Content: new

*Try it.* Pressing Pay twice quickly creates two orders. Given: Title "Double click on Pay creates two orders"; Steps: add an item, open payment, click Pay twice within one second. Finish: the expected result, the actual result, and severity and priority with a one-line reason each.

*Now alone.* A login with a username of 256 characters shows a blank page instead of an error message. Write the full report.

**Chapter 6: Test Tools (20 minutes) [KB#18]; exam: 2 questions, K1 = 1, K2 = 1, K3 = 0 [KB#1136]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Test management / test execution / non-functional tools | Management tools hold requirements, tests and results; execution tools run tests; non-functional tools generate load or probe security. |
| Benefit / risk of automation | Benefits are less repetitive work and more consistency; risks are unrealistic expectations and underestimated maintenance. |


### FL-6.1.1 Explain how different types of test tools support testing (K2) {#FL-6.1.1}
Syllabus objective [KB#1121].

Tool categories: managing testing and testware (test, defect and configuration management, CI/CD), static testing, test design and implementation, test execution and coverage, non-functional testing, DevOps and collaboration tools, and anything else that helps, even a spreadsheet. In practice: a performance tool generates load and measures response time; a coverage tool measures which statements and branches the tests ran; a test management tool links requirements, tests and results; a CI/CD tool builds, tests and deploys each change.

### FL-6.2.1 Recall the benefits and risks of test automation (K1) {#FL-6.2.1}
Syllabus objective [KB#1122].

Benefits: less repetitive manual work, more consistency and repeatability, more objective measures, easier access to test information, faster feedback and more time for deeper tests. Risks: unrealistic expectations, wrong effort estimates, automating where manual is better, over-reliance on the tool, dependency on a vendor or an abandoned open-source tool, and incompatibility with the platform or regulation.

## 5. How it is done in practice — step by step
A first-day procedure for a new user story, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one story through the same nine steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Read the story and its acceptance criteria (static testing) | the story text | a list of queries about every ambiguity, and a verdict: testable, or sent back (the T in INVEST) | every ambiguity is written as a query and the story is marked testable or returned |
| 2. Rate the product risks | the story and the answers to the queries | a short risk list; each risk has a likelihood and an impact on a scale of one to five, and a level (likelihood times impact) | every risk has a level and the list is sorted by level |
| 3. Analysis: decide what to test | acceptance criteria, answers, the risk list | test conditions, each with a technique: EP and BVA for ordered numeric input, a decision table for combined rules, a state table for a status lifecycle | every acceptance criterion maps to a test condition and every test condition names a technique |
| 4. Design: decide how to test | the test conditions | test cases and test data; each case names the coverage item it covers (partition, boundary value, column or transition) | coverage is stated per technique as covered items over all items, and the gaps are known |
| 5. Estimate and plan | the test cases and the risk list | an estimate per task from optimistic, likely and pessimistic values, entry criteria, exit criteria and a run order | the estimate is a range, and each entry and exit criterion can be checked with yes or no |
| 6. Implement and execute | the test cases and a build that meets the entry criteria | a test log of expected against actual results; tests run in risk order with dependencies respected; one time-boxed exploratory session with a charter | every planned test has a logged result and the charter is closed |
| 7. Report defects | every failed test | one defect report per failure: title, steps, expected result, actual result, environment, severity and priority | another person can reproduce each failure from the report alone |
| 8. Confirm and regress | the fix and the defect report | a confirmation test of the original failure, then the regression suite chosen by impact analysis | the original failure is gone and no regression test newly fails |
| 9. Complete | all results and the open defects | the completion report, the residual risks, the lessons learned and the archived testware | the exit criteria are checked one by one and the report says which are met |

Tools that fit: a tracker for stories and defects (Jira or Azure DevOps), a test management tool or a spreadsheet for cases and coverage, and an automation framework for the regression part once it is stable.

## 6. Illustrative case study
*Illustrative scenario, not a real company.*

**Context.** A four-person team builds the checkout of a small online shop. The discount rules sit in a two-line paragraph of the story, and a free-shipping defect reached production in an earlier sprint. The only test so far is one happy-path order.

*Worked example.* The story run through the nine steps of section 5 (all data is illustrative):
1. **Read the story.** Queries written down: may a member also use a coupon, and does free shipping start at 100 or above 100? Verdict: returned until both are answered. Done when: both queries are in the tracker and the story is marked returned.
2. **Rate the risks.** Wrong total charged: likelihood 3, impact 5, level 15. Wrong shipping fee: likelihood 2, impact 3, level 6. Done when: the list is sorted and the wrong total is first.
3. **Analysis.** The product owner answers: a coupon cannot be combined with the member discount, and free shipping starts at 100 or more. Conditions: member, coupon, order total at least 100. Techniques: a decision table for the three conditions and BVA for the order total. Done when: each of the three rules maps to a condition and each condition names its technique.
4. **Design.** The full decision table has 8 columns; a coupon without membership is impossible, which removes 2, leaving 6 test cases. 3-value BVA around 100.00 gives the values 99.99, 100.00 and 100.01, 3 test cases. Coverage: 6 of 6 columns and 3 of 3 boundary values. Done when: both fractions are written next to the cases.
5. **Estimate and plan.** For the 9 tests the three-point estimate is optimistic 2, most likely 4 and pessimistic 12 person-hours, so E = (2 + 4 x 4 + 12) / 6 = 5. Entry criteria: build deployed and smoke tests green. Exit criteria: all 9 tests run and no open critical defect.
6. **Implement and execute.** The six table tests run first (highest risk), then the 3 boundary tests, then one exploratory session of 30 minutes with the charter "coupons and member discount at the shipping threshold". Done when: all 9 results are logged and the charter is closed.
7. **Report defects.** Two failures: free shipping applied at 99.99, and a coupon stacked on the member discount. Each report has title, steps, expected result, actual result, environment and build, severity high and priority high. Done when: a developer reproduces both from the reports alone.
8. **Confirm and regress.** The developer fixes both; the 2 failed tests pass, and the 7 other tests of the suite still pass. Done when: no test fails.
9. **Complete.** Exit criteria checked: 9 of 9 tests run, no open critical defect. Residual risk: shipping to island addresses was out of scope. Lesson: ask the open queries before designing.

**Outcome.** Nine designed tests replaced the single happy-path order, and two defects were found before release. In the next sprint no discount-related defect was reported from production.

**Lesson.** The cheapest defect was the one found in the story text, before any code existed (principle three, early testing). The technique did not make the tester smarter; it made the gaps visible.

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Treating full statement coverage as "fully tested" | Coverage numbers feel like proof | Know that branch coverage subsumes statement coverage and that neither shows omitted code | A report quotes only a percentage, with no tests behind it |
| Confusing severity and priority | Both sound like "how bad" | Severity is impact on stakeholders, priority is the order of fixing; fill both | Every defect is "critical" and "urgent" |
| Skipping invalid partitions in EP | The specification only describes valid input | Add the invalid partitions on both sides of every input | The test list contains only successful paths |
| Using BVA on unordered data | The technique is learned as a recipe | BVA needs ordered partitions: numbers, dates, lengths | "Boundaries" of a country dropdown |
| Mixing up confirmation and regression testing | Both run after a fix | Confirmation is the original defect; regression is everything else that might break | The fix is closed after retesting only the fixed screen |
| Writing test cases with no stated coverage item | Test cases feel productive | Name the partition, column or transition each case covers | Nobody can say what is not covered |
| Reviewing people instead of work products | Reviews feel personal | Objectives concern the work product; never evaluate participants | Authors skip the review meetings |
| Letting automation replace thinking | Tools promise speed | Automate the stable regression part first and keep exploratory sessions | The suite is green but users report defects |

## 8. Mentor notes for a fresh QA engineer
**Learn first:** the seven principles, the test process vocabulary, then chapter 4. Chapters 4 and 5 are 64% of the training minutes [calc] and nearly all of the K3 questions.

**Practise this week:** take one real screen of your product with a numeric field and a status flow. Write the EP table, the 3-value BVA list and a state table for it on one page, and show it to a developer. Their reaction is worth more than a day of reading.

**A mistake juniors make:** they treat the syllabus as vocabulary to memorise and never compute. K3 tasks need the arithmetic: partitions counted, columns counted, the estimation formula, 3-value BVA lists. Practise with a pencil.

**How to show this at work:** attach the coverage table to your test report ("all partitions covered, all boundary values covered"). Managers remember a number; developers respect a gap you found in the requirement before they wrote code.

## 9. Exam preparation
Format: 40 questions, 40 points, pass at 26 (65%), 60 minutes, 75 for non-native candidates [calc] [KB#6] [KB#8] [KB#9] [KB#10] [KB#1861]. That is 90 seconds a question [calc].

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are proportional to the training minutes: hours = 40 x chapter minutes / 1135, rounded to the nearest hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Fundamentals | 6 [calc] | principles in scenarios, error / defect / failure |
| 2 SDLC | 5 [calc] | levels vs types, confirmation vs regression, shift left |
| 3 Static | 3 [calc] | review types and roles |
| 4 Techniques | 14 [calc] | compute EP, BVA, decision tables and state transitions by hand |
| 5 Management | 12 [calc] | estimation formulas, prioritisation, risk, defect report fields |
| 6 Tools | 1 [calc] | benefit and risk lists |

**Spaced calendar, eight weeks** (our suggestion). New material follows the table above, so the study hours add up to 41 [calc]. Recall cells of 15 minutes are taken from the week's hours: redo the closed-book Recall prompts of a chapter one, three, seven and fourteen days after you first studied it [calc]. Mock 1 and mock 2 of the practice bank are a week apart, and each is a fresh set you have not seen.

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 6 [calc] | chapter 1 | the chapter 1 prompts on the days named above | none |
| 2 | 8 [calc] | chapter 2 and chapter 3 | chapter 1 again (a week later); chapter 2 and 3 prompts | none |
| 3 | 7 [calc] | chapter 4, part A: EP, BVA, decision tables | chapters 1 to 3, mixed | one drill per technique |
| 4 | 7 [calc] | chapter 4, part B: state transition, white-box, experience-based, ATDD | chapter 4 part A, then chapters 2 and 3 | one drill per technique |
| 5 | 6 [calc] | chapter 5, part A: plan, criteria, estimation, prioritisation | chapter 4, mixed | the Try it blocks |
| 6 | 7 [calc] | chapter 5, part B: risk, reports, defect report; chapter 6 | chapters 1 to 5, mixed | the Now alone blocks |
| 7 | 4 [calc] | none | the prompts of your weakest three chapters | mock 1, then review every error |
| 8 | 3 [calc] | none | the objectives in your error log | mock 2 a week after mock 1, then the official sample exam A |

**Error log** (copy it, one row per wrong answer on a mock or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ctfl-__ | FL-_.___ | | |

**Ready when:** a fresh mock scores at least 32 of 40 [calc] (80%, because this bank is easier than the real exam, so we ask for more than the pass mark), twice, a week apart, and no objective has two open rows in the error log. Then sit the official sample exams. A score on this bank is not a score on the exam: ISTQB's own sample exams are the readiness test, and four sets, A to D, are published on the official page.

**Traps in the wording.** "Which is NOT...", "BEST describes", "MOST likely". K3 items give you a specification and ask for a count or a value: answer from your own derivation before you look at the options. Pairs that are swapped on purpose are in the often-confused tables of the Core concepts section: severity and priority, confirmation and regression, test analysis and test design, project risk and product risk, walkthrough and inspection.

Practice: the original practice bank is a pool of eighty items in two mocks of forty, each with the same chapter and K-level split as the exam table [KB#1131] [KB#1132] [KB#1133] [KB#1134] [KB#1135] [KB#1136], in practice/ctfl.md; its key and the reason for every wrong option are apart in practice/ctfl.key.md. Official sample exams are published by ISTQB (links only, we do not copy them): Sample Exam A questions (https://istqb.org/?sdm_process_download=1&download_id=3352) [KB#26]; B (https://istqb.org/?sdm_process_download=1&download_id=3359); C (https://istqb.org/?sdm_process_download=1&download_id=3369); D (https://istqb.org/?sdm_process_download=1&download_id=3376).

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. A field accepts a whole quantity from 1 to 50. Which set covers all boundary values with 2-value BVA? a) 1, 50   b) 0, 1, 50, 51   c) 0, 1, 2, 49, 50, 51   d) 1, 25, 50

*Try it.* Taster 2. A state table has 4 states and 3 events, and 6 of its cells hold valid transitions. How many cells must be exercised or attempted for 100% all-transitions coverage? a) 6   b) 12   c) 18   d) 9

*Try it.* Taster 3. The three-point estimates for a task are a = 4, m = 10, b = 22 person-hours. What is E? a) 10   b) 11   c) 12   d) 14

*Try it.* Taster 4. One test runs every statement of a function but takes only the true outcome of its single if. Which statement is correct? a) Branch coverage is 100%   b) Statement coverage is 100% and branch coverage is below 100%   c) Both are below 100%   d) Branch coverage cannot be measured

*Try it.* Taster 5. A fix for a production defect is delivered. Which testing shows FIRST that the original problem is solved? a) Regression testing   b) Confirmation testing   c) Maintenance testing   d) Exploratory testing

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. The boundaries are 1 and 50; each is tested with its neighbour in the adjacent partition. Option c is the 3-value set.
- 2: b. 4 x 3 = 12 cells, all exercised or attempted [calc]; valid-transition coverage alone would be 6.
- 3: b. E = (4 + 40 + 22) / 6 = 11 [calc]; SD = (22 - 4) / 6 = 3.
- 4: b. Every statement ran, but the false outcome of the if was never taken.
- 5: b. Confirmation testing checks the original defect; regression follows to find side effects.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- FL-4.2.1: Try it: P3 is above 50 (invalid); values 0, 25, 51 (one per partition); tests 25 and 51 cover P2 and P3, so 2 / 3 = 66.7%. Now alone: four partitions (below 0 invalid, 0 to 5 standard, 6 to 20 freight, above 20 invalid), for example -1, 3, 10, 25; four tests give 100%.
- FL-4.2.2: Try it: 65 gives 65 and 66; the full 2-value set is 17, 18, 65, 66, so 4 values. Now alone: 2-value set 99, 100, 500, 501 (4 values); 3-value set 98, 99, 100, 101, 499, 500, 501, 502 (8 values).
- FL-4.2.3: Try it: members merge into (T, -); the columns are (T, -), (F, T), (F, F); 3 remain, and 3 tests give 3 / 3 = 100%. Now alone: 8 columns before; 4 after: (T, T, F) loan allowed, (F, -, -) refused, (T, F, -) refused, (T, T, T) refused.
- FL-4.2.4: Try it: 9 cells, 3 valid, so 6 invalid; yes, one test: submit, reject, submit, approve covers all 3 valid transitions. Now alone: 9 cells, 4 valid, 5 invalid; one test (close, reopen, start, close) covers all 4 valid transitions; all-transitions needs 1 + 5 = 6 tests.
- FL-4.5.3: Try it: T2 a 5-character coupon is rejected; T3 a second coupon on the same order is rejected; T4 an expired coupon is rejected. Now alone: T1 a Paid order downloads a PDF; T2 an order not Paid offers no download; T3 an invoice over 5 MB is not delivered as a normal download; T4 the download starts within 3 seconds.
- FL-5.1.4: Try it: 200 x 1 / 4 = 50 person-days. Now alone: E = (3 + 24 + 21) / 6 = 8; SD = (21 - 3) / 6 = 3; range 8 +/- 3, so 5 to 11 person-hours.
- FL-5.1.5: Try it: D, B, C, A (B needs D, so D moves first). Now alone: S, R, Q, T, P (Q needs R, R needs S; then T by risk 15, then P by risk 10).
- FL-5.5.1: Try it: expected one order and one charge; actual two orders and two charges; severity high (money taken twice); priority high (fix before the next release). Now alone: a complete report names a title (blank page for a 256-character username), steps (open login, enter 256 letters as username, submit), expected (an error message), actual (blank page, no message), severity medium (no data loss, a shorter name works) and priority medium, with the reasons given.

## 10. Sources
1. ISTQB, Certified Tester Foundation Level (CTFL) v4.0 certification page — https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/ — retrieved 2026-10-16 — supports [KB#1] [KB#1123] [KB#5] [KB#6] [KB#1859] [KB#8] [KB#10] [KB#1861] [KB#24] [KB#26].
2. ISTQB, CTFL Syllabus v4.0.1 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3345 — retrieved 2026-10-16 — supports [KB#2] [KB#3] [KB#12] to, [KB#24] [KB#1862] and the 64 objective entries of section 3.
3. ISTQB, Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1131] [KB#1132] [KB#1133] [KB#1134] [KB#1135] [KB#1136], the chapter question counts of sections 3 and 4.
4. ISTQB, Exam Structures and Rules v1.2 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3829 — retrieved 2026-10-16 — supports [KB#1860] [KB#9].
5. ISTQB, CTFL v4.0 Sample Exam A questions v1.7 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3352 — retrieved 2026-10-16 — listed on the official page [KB#26].
6. ISTQB, CTFL v4.0 Sample Exam B questions v1.7 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3359 — retrieved 2026-10-16 — listed on the official page [KB#26].
7. ISTQB, CTFL v4.0 Sample Exam C questions v1.6 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3369 — retrieved 2026-10-16 — listed on the official page [KB#26].
8. ISTQB, CTFL v4.0 Sample Exam D questions v1.5 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3376 — retrieved 2026-10-16 — listed on the official page [KB#26].

## Recall sheet
Closed-book prompts, ten per chapter (eleven for the fifth chapter). Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Fundamentals of Testing** [KB#13]

- a) Name four typical test objectives.
- b) Which finds the cause of a failure and removes it: testing or debugging?
- c) Which of error, defect, failure and root cause is the earliest actionable reason?
- d) Name the seven principles in short.
- e) Is testing quality control or quality assurance?
- f) List the seven test activities.
- g) Which decides what to test: analysis or design?
- h) Name two testware items produced by test implementation.
- i) Name the two roles in testing.
- j) Give one benefit and one drawback of independence of testing.

**Chapter 2: Testing Throughout the Software Development Lifecycle** [KB#14]

- a) Name the five test levels.
- b) Name the four test types.
- c) Which checks that the original defect is fixed: confirmation or regression testing?
- d) Name three triggers of maintenance testing.
- e) What does shift left mean?
- f) Name three test-first approaches.
- g) Name one benefit of DevOps for testing.
- h) Which lifecycle tests in every iteration: sequential or iterative?
- i) Name one good practice true in every lifecycle.
- j) What is a retrospective for?

**Chapter 3: Static Testing** [KB#15]

- a) Name three work products static testing can examine.
- b) Name one defect static testing finds and dynamic testing cannot.
- c) Name the five review activities.
- d) Which review role records defects and decisions?
- e) Which review type is the most formal?
- f) Who leads a walkthrough?
- g) Name two success factors of a review.
- h) Why is early stakeholder feedback valuable?
- i) Which role decides what is reviewed?
- j) Which finds memory leaks: static or dynamic testing?

**Chapter 4: Test Analysis and Design** [KB#16]

- a) What do black-box techniques derive tests from?
- b) State the coverage formula.
- c) May EP partitions overlap or be empty?
- d) What is Each Choice coverage?
- e) How do 2-value and 3-value BVA differ?
- f) Which coverage implies the other: branch or statement?
- g) Which technique uses a charter and a time box?
- h) Name the three Cs of a user story.
- i) In which order does ATDD derive tests?
- j) Name the three state transition coverage criteria.

**Chapter 5: Managing the Test Activities** [KB#17]

- a) Name four contents of a test plan.
- b) Which defines when to stop: entry or exit criteria?
- c) Name the four estimation techniques.
- d) Write the three-point formula.
- e) Name three prioritisation strategies.
- f) How is risk level calculated?
- g) Is scope creep a project risk or a product risk?
- h) What forms the base of the test pyramid? [obj: FL-5.1.6] [KB#1110]
- i) Which quadrant holds exploratory testing?
- j) Name five fields of a defect report.
- k) Name two ways in which a tester adds value in iteration and release planning. [obj: FL-5.1.2] [KB#1106]

**Chapter 6: Test Tools** [KB#18]

- a) Name five tool categories.
- b) Name three benefits of test automation.
- c) Name three risks of test automation.
- d) Which tests are the first candidates for automation?
- e) Name a risk linked to a tool vendor or open-source tool.
- f) Name two risks of test automation.
- g) Which type of tool holds requirements, test cases and results together?
- h) Which tools help manage testware and defects?
- i) Which tools support the delivery pipeline?
- j) Why keep some manual exploratory testing?

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#13]

a) find defects; build confidence; give stakeholders information to decide; verify requirements; b) debugging; c) the root cause; d) presence not absence of defects; exhaustive testing impossible; early testing; defect clustering; tests wear out; context dependence; absence-of-defects fallacy; e) quality control; QA is process-oriented and preventive; f) planning; monitoring and control; analysis; design; implementation; execution; completion; g) analysis (design decides how); h) test procedures, test suites, test data or the execution schedule; i) the test management role and the testing role; j) different failures are seen; but isolation from developers

**Chapter 2** [KB#14]

a) component; component integration; system; system integration; acceptance; b) functional; non-functional; black-box; white-box; c) confirmation testing; d) modification; migration; retirement; e) doing testing activities earlier in the lifecycle; f) TDD; ATDD; BDD; g) fast feedback on code quality, or less repeated manual testing; h) iterative and incremental; i) every development activity has a matching test activity; j) to find what worked and what to improve, and record actions

**Chapter 3** [KB#15]

a) requirements; user stories; code; test plans; b) ambiguity in a requirement, or unreachable code; c) planning; initiation; individual review; communication and analysis; fixing and reporting; d) the scribe; e) inspection; f) the author; g) clear objectives; small chunks; management support; h) quality problems and misunderstandings surface early; i) the manager; j) dynamic testing

**Chapter 4** [KB#16]

a) the specification, not the code; b) items exercised divided by items identified; c) no, neither; d) every partition of every input at least once; e) 2-value adds one neighbour per boundary value, 3-value adds both; f) full branch implies full statement; g) exploratory testing; h) Card, Conversation, Confirmation; i) positive, negative, non-functional; j) all states; valid transitions; all transitions

**Chapter 5** [KB#17]

a) context; assumptions and constraints; risk register; test approach; budget and schedule; b) exit criteria; c) ratios; extrapolation; Wideband Delphi; three-point estimation; d) E = (a + 4m + b) / 6 [calc]; e) risk-based; coverage-based; requirements-based; f) likelihood x impact; g) a project risk; h) many small, fast component tests; i) Q3, business-facing and critiquing the product; j) id; title; test object and environment; steps; expected and actual result; severity; priority; k) helps write user stories and acceptance criteria; takes part in risk analysis; estimates the test effort; plans the testing of the stories

**Chapter 6** [KB#18]

a) test management; static testing; design and implementation; execution and coverage; non-functional; DevOps; collaboration; b) less repetitive work; consistency; faster feedback; objective measures; c) unrealistic expectations; wrong estimates; over-reliance on the tool; d) regression tests; e) dependency on a vendor, or an abandoned open-source tool; f) unrealistic expectations of the tool; underestimated cost and effort of introduction and maintenance; g) a test management tool; h) test, defect and configuration management tools; i) DevOps and CI/CD tools; j) tools do not replace human critical thinking
