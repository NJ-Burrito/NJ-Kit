# Certified Tester Advanced Level Test Management (CTAL-TM) v3.0

> **Status:** current as far as the issuer's page shows: version 3.0 is the version offered on the official page [KB#48], and the page shows no sunset, retirement or replacement banner. Whether earlier versions are retired is **not confirmed**: neither the page nor the syllabus states it. The syllabus revision history ends with V.3.0 dated 2024/05/03 and the remark 'Copy edited version released to NBs' [KB#50]; no separate general-release date is printed. The name you gave matches the official product exactly [KB#48]; no mismatch to report.
> **Level:** Advanced   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 50 questions, 88 points, pass mark 58 points, 120 minutes [KB#55] [KB#57] [KB#59]
> - summarize test planning, monitoring and control, and completion, and compare what stakeholders, lifecycles, levels and types change (K2)
> - analyze a project and select test activities, a test approach and a tool plan from its context (K4)
> - run risk-based testing: identify risks, rate likelihood and impact, choose depth-first or breadth-first, and report residual risk (K2, K4)
> - write S.M.A.R.T. objectives, run a retrospective and use the IDEAL, model-based and GQM approaches (K2, K3)
> - choose a metric set and an estimation technique, and turn results into a report that decides something (K4)
> - implement a defect workflow, use defect data and compute the cost of quality (K3)
> - analyze the skills a team needs, assess and develop them, and motivate the team (K2, K4)

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name / code / version | Certified Tester Advanced Level Test Management (CTAL-TM) v3.0 | [KB#48] |
| Revision history | the last row is V.3.0, dated 2024/05/03, remark 'Copy edited version released to NBs' | [KB#50] |
| Prerequisite | Foundation Level v4.0 or a previous version, plus sufficient practical experience | [KB#53] |
| Exam | 50 questions · 88 points · pass mark 58 points · 120 minutes, +25% for non-native-language candidates | [KB#55] [KB#57] [KB#59] |
| Pass rule | the ISTQB exam rules require at least 65% [KB#61]; 58 / 88 = 65.9% [calc] | [KB#61] |
| Minimum accredited training | 22.75 hours [KB#62], which is 1365 minutes [calc] = 750 + 390 + 225 | [KB#62] [KB#63] [KB#64] [KB#66] |
| Learning objectives | 48 in total: 36 K2, 5 K3, 7 K4, none K1 (counted from this book's objective entries in section 3 [calc]; the syllabus prints no total) | [calc] |
| Business outcomes | eleven, listed in section 0.4 of the syllabus | [KB#73] |
| Exam questions per chapter | 26 + 15 + 9 = 50 [calc] | [KB#1890] [KB#1891] [KB#1892] |
| Sample exams | Sample Exam A (questions and answers v1.3.3) and Sample Exam B (questions v1.1 and answers v1.1) are linked on the official page | [KB#75] |

Two numbers worth memorising now: **58 of 88 points**, and **twelve objectives at K3 or K4** [calc], five at K3 and seven at K4. That is where the exam is won.

## 2. Who it is for, and how to study this page
The syllabus is for testers, test consultants, test managers, user acceptance testers, Scrum Masters, project managers and product owners, and for anyone who wants an advanced understanding of managing testing. The official page names the Expert Level as a next step.

It is a management syllabus at the **project level**, not the organisation level. It describes two roles, the test management role (test manager, test lead, or a coach or facilitator in Agile teams) and the testing role. The test strategy of the organisation is taken as given; your job is to turn it into a project test strategy and make it work in sequential, Agile and hybrid projects.

For a fresh QA engineer this is not a certificate to sit in the first year. But reading it early pays: it tells you what your lead is trying to do when they ask for a risk list, an estimate with assumptions, or a defect that "has the severity and priority filled in properly". Many of its ideas (risk-based prioritisation, cost of quality, metrics that mean something) are tools you can use as an individual contributor.

How to study this page:
1. Read At a glance and the Syllabus map once to see the shape; the twelve K3 and K4 objectives are where the work is.
2. Work through Core concepts chapter by chapter. Each objective has its own heading with its id, so a bank item can point straight to it.
3. Do the Worked example, Try it and Now alone blocks with a pencil; check yourself against the answer key in section 9 only afterwards.
4. Sit the practice bank (practice/ctal-tm.md) against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book.

## 3. Syllabus map
Minutes are the minimum accredited-training time per chapter; they also show where the exam weight sits. The syllabus uses three cognitive levels in this certificate: K2 understand, K3 apply, K4 analyze (read from the objective verbs below). Per-chapter objective counts are counted from the rows below [calc].

| Ch. | Title | Minutes | Share of 1365 [calc] | Objectives [calc] | Exam questions |
|---|---|---|---|---|---|
| 1 | Managing the Test Activities | 750 [KB#63] | 54.9% [calc] | 28 [calc] | 26 [KB#1890] |
| 2 | Managing the Product | 390 [KB#64] | 28.6% [calc] | 12 [calc] | 15 [KB#1891] |
| 3 | Managing the Team | 225 [KB#66] | 16.5% [calc] | 8 [calc] | 9 [KB#1892] |

The three chapters' exam questions add up to 50 [calc], the exam total [KB#55]. The official table prints the K-level split of the questions, but this book holds no verified entry for it, so the split is **not confirmed** here; the bank follows the chapter counts only.

| Objective | Level | Text | Source |
|---|---|---|---|
| TM-1.1.1 | K2 | Summarize test planning | [KB#1732] |
| TM-1.1.2 | K2 | Summarize test monitoring and test control | [KB#1733] |
| TM-1.1.3 | K2 | Summarize test completion | [KB#1734] |
| TM-1.2.1 | K2 | Compare why different stakeholders are interested in testing | [KB#1735] |
| TM-1.2.2 | K2 | Explain why stakeholders' knowledge is important in test management | [KB#1736] |
| TM-1.2.3 | K2 | Explain testing in a hybrid software development model | [KB#1737] |
| TM-1.2.4 | K2 | Summarize test management activities for various software development lifecycles | [KB#1738] |
| TM-1.2.5 | K2 | Compare test management activities at various test levels | [KB#1739] |
| TM-1.2.6 | K2 | Compare test management activities for various test types | [KB#1740] |
| TM-1.2.7 | K4 | Analyze a given project and determine test management activities that emphasize test planning, test monitoring, and test control | [KB#1741] |
| TM-1.3.1 | K2 | Explain the various measures that risk-based testing takes in order to respond to risks | [KB#1742] |
| TM-1.3.2 | K2 | Give examples of different techniques a test manager can use for identifying risks related to product quality | [KB#1743] |
| TM-1.3.3 | K2 | Summarize the factors that determine the risk levels related to product quality | [KB#1744] |
| TM-1.3.4 | K4 | Select appropriate test activities to mitigate risks according to their risk level in a given context | [KB#1745] |
| TM-1.3.5 | K2 | Differentiate between heavyweight and lightweight examples of risk-based testing techniques | [KB#1853] |
| TM-1.3.6 | K2 | Give examples of success metrics and difficulties associated with risk-based testing | [KB#1854] |
| TM-1.4.1 | K2 | Explain typical choices for a test approach | [KB#1746] |
| TM-1.4.2 | K4 | Analyze an organizational test strategy and the project context to select the appropriate test approach | [KB#1747] |
| TM-1.4.3 | K3 | Use the S.M.A.R.T. goal methodology to define measurable test objectives and exit criteria | [KB#1748] |
| TM-1.5.1 | K2 | Explain how to use the IDEAL model for test process improvement on a given project | [KB#1749] |
| TM-1.5.2 | K2 | Summarize the model-based improvement approach to test process improvement and understand how to apply it on a project context | [KB#1750] |
| TM-1.5.3 | K2 | Summarize the analytical-based improvement approach to test process improvement and understand how to apply it on a project context | [KB#1751] |
| TM-1.5.4 | K3 | Implement a project or iteration retrospective to evaluate test processes and discover testing areas to improve | [KB#1752] |
| TM-1.6.1 | K2 | Summarize the best practices for tool introduction | [KB#1753] |
| TM-1.6.2 | K2 | Explain the impact of different technical and business aspects when deciding on a tool type | [KB#1754] |
| TM-1.6.3 | K4 | Analyze a given situation to create a plan for tool selection, covering risks, costs, and benefits | [KB#1755] |
| TM-1.6.4 | K2 | Differentiate among the stages of the tool lifecycle | [KB#1756] |
| TM-1.6.5 | K2 | Give examples for metric collection and evaluation by using tools | [KB#1757] |
| TM-2.1.1 | K2 | Give examples of metrics to achieve the test objectives | [KB#1758] |
| TM-2.1.2 | K2 | Explain how to control test progress using test metrics | [KB#1759] |
| TM-2.1.3 | K4 | Analyze test results to create test reports that empower stakeholders to make decisions | [KB#1760] |
| TM-2.2.1 | K2 | Explain the factors that need to be considered in test estimation | [KB#1761] |
| TM-2.2.2 | K2 | Give examples of factors which may influence test estimates | [KB#1762] |
| TM-2.2.3 | K4 | Select an appropriate technique or approach for test estimation for a given context | [KB#1763] |
| TM-2.3.1 | K3 | Implement a defect management process, including the defect workflow, that can be used to monitor and control defects | [KB#1764] |
| TM-2.3.2 | K2 | Explain the process and participants required for effective defect management | [KB#1765] |
| TM-2.3.3 | K2 | Explain the specifics of defect management in Agile software development | [KB#1766] |
| TM-2.3.4 | K2 | Explain the challenges of defect management in hybrid software development | [KB#1767] |
| TM-2.3.5 | K3 | Use the data and classification information that should be gathered during defect management | [KB#1768] |
| TM-2.3.6 | K2 | Explain how defect report statistics can be used to devise process improvement | [KB#1769] |
| TM-3.1.1 | K2 | Give examples of typical skills needed by test team members within four areas of competence | [KB#1770] |
| TM-3.1.2 | K4 | Analyze a given project context to determine required skills for test team members | [KB#1771] |
| TM-3.1.3 | K2 | Explain typical techniques for skill assessments for test team members | [KB#1772] |
| TM-3.1.4 | K2 | Differentiate between the typical approaches for developing skills of test team members | [KB#1773] |
| TM-3.1.5 | K2 | Explain skills required to manage a test team | [KB#1774] |
| TM-3.1.6 | K2 | Give examples of motivating and hygiene factors for test team members | [KB#1775] |
| TM-3.2.1 | K2 | Give examples for each of the four categories determining the cost of quality | [KB#1776] |
| TM-3.2.2 | K3 | Apply a cost-benefit calculation to estimate the added value of testing for stakeholders | [KB#1777] |

The seven K4 objectives are 1.2.7, 1.3.4, 1.4.2, 1.6.3, 2.1.3, 2.2.3 and 3.1.2; the five K3 are 1.4.3, 1.5.4, 2.3.1, 2.3.5 and 3.2.2 (read from the rows above [calc]). Learn those twelve as procedures, not as definitions. All keywords under chapter headings must be remembered.

The syllabus lists eleven business outcomes [KB#73]; in short, they ask you to manage testing in different projects, identify stakeholders and lifecycle models, organise risk sessions and use the results, define a project test strategy consistent with the organisation's, monitor, control and report, develop team skills, present a business case for testing, lead process improvement, plan and estimate, and create defect reports and a defect workflow.

## 4. Core concepts, explained

**Chapter 1: Managing the Test Activities (750 minutes) [KB#63]; exam: 26 questions [KB#1890]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Interest / influence | Interest is what a stakeholder wants to know; influence is what they can change. The matrix needs both. |
| Test strategy / test approach | The strategy says how testing meets the objectives in general; the approach is the chosen combination of levels, types, techniques and practices for this project. |
| Monitoring / control | Monitoring compares actual with plan; control acts on the difference. |
| Risk analysis / risk control | Analysis identifies and assesses; control monitors and mitigates. |
| Depth-first / breadth-first | Depth-first goes strictly by risk level; breadth-first touches every risk once before going deeper. |
| Heavyweight / lightweight techniques | Heavyweight is formal and documented (FMEA, fault tree); lightweight uses likelihood and impact on ordinal scales (PRAM, PRISMA, SST). |
| Model-based / analytical improvement | Model-based compares with a reference model (TMMi, TPI NEXT); analytical uses your own data (root causes, GQM). |
| IDEAL / GQM | IDEAL is the improvement cycle; GQM is a way to choose the metrics that tell you whether a step worked. |
| Non-recurring / recurring cost | Non-recurring is paid once (evaluation, purchase, first training); recurring returns every period (licences, maintenance). |


### TM-1.1.1 Summarize test planning (K2) {#TM-1.1.1}
Syllabus objective [KB#1732].

**Test planning** defines the test objectives, the approach, scope, resources, schedule, deliverables and participants. Start as early as possible, preferably before the requirements are final, and re-plan as the project moves. The tasks are: understand the context and organise the planning; identify and analyse the product risks; identify the ways to treat them; define the test approach, then estimate and allocate resources; and establish the test plan. All stakeholders must accept the plan, so settle disagreements before you baseline it.

### TM-1.1.2 Summarize test monitoring and test control (K2) {#TM-1.1.2}
Syllabus objective [KB#1733].

**Test monitoring** compares actual progress with the plan; **test control** takes corrective action when they differ. Control actions include implementing control directives, managing deviations, treating new and changed risks, establishing readiness to begin testing, and approving completion against the exit criteria. The plan states what is monitored; the metrics of chapter two feed it.

### TM-1.1.3 Summarize test completion (K2) {#TM-1.1.3}
Syllabus objective [KB#1734].

**Test completion** happens at milestones, not only at the end of the project. Create and approve the completion report, archive the testware, hand over testware and known defects to the people who maintain the product, clean and restore the test environment, and document lessons learned in a retrospective. In a sequential model the retrospective is part of completion.

### TM-1.2.1 Compare why different stakeholders are interested in testing (K2) {#TM-1.2.1}
Syllabus objective [KB#1735].

Stakeholders want different things from testing: developers and leads want fast, precise defect information; testers and test managers want a workable plan; project managers, product owners and business users want evidence for the release decision; the operations team wants a deployable, supportable product; customers and users want software that does their job. A **stakeholder analysis** belongs in the strategy and the plan. Compare the groups by asking what each one does with test results.

*Often confused:* a stakeholder's interest (what they want to know) is not their influence (what they can change); the matrix in the next objective keeps the two apart.

### TM-1.2.2 Explain why stakeholders' knowledge is important in test management (K2) {#TM-1.2.2}
Syllabus objective [KB#1736].

Test management needs to know who the stakeholders are, what they know about testing and what they decide. The **stakeholder matrix** (power-interest matrix) has four quadrants.

| | Low interest | High interest |
|---|---|---|
| **High influence** | Latents: keep satisfied; their decisions drive resources | Promoters: key collaborators; shape strategy and plan |
| **Low influence** | Apathetics: update at milestones; occasional input | Defenders: keep informed; qualitative feedback |

Knowing the quadrant tells you how often to report and what to report. A missed key stakeholder is a risk in its own right, because a decision can be reversed late.

### TM-1.2.3 Explain testing in a hybrid software development model (K2) {#TM-1.2.3}
Syllabus objective [KB#1737].

**Hybrid development** mixes sequential and Agile elements: as a step towards Agile, or because the mix fits a high-risk context. Test management then evaluates the team's ability to switch, strengthens collaboration, coordinates across teams (for example a scrum of scrums for testers), and tracks the work within sprints. The recurring problem is two worlds with different tools, vocabulary and reporting rhythm.

### TM-1.2.4 Summarize test management activities for various software development lifecycles (K2) {#TM-1.2.4}
Syllabus objective [KB#1738].

The syllabus compares a sequential model (for example the V-model) with an iterative one (for example Scrum).

| Aspect | Sequential (V-model) | Iterative (Scrum) |
|---|---|---|
| Estimation | early, detailed, per test level | per iteration, part of story planning |
| Testware | strategy, plan, cases, schedule, reports | acceptance criteria, Definition of Done, minimal documents |
| Roles | the test manager decides and manages | integrated roles; facilitator or coach |
| Tools | test management tools for the phases | CI/CD and automation are central |
| Reporting | milestone-based | continuous, real-time dashboards, velocity, burndown |

### TM-1.2.5 Compare test management activities at various test levels (K2) {#TM-1.2.5}
Syllabus objective [KB#1739].

Test management differs by test level, from component to acceptance testing. The test manager sets scope and completion criteria per level, coordinates the integration sequence with developers, keeps the system and acceptance strategies aligned with each other, and manages user acceptance logistics and sign-off. Compare levels by who owns them, what the test basis is and what completion means there.

### TM-1.2.6 Compare test management activities for various test types (K2) {#TM-1.2.6}
Syllabus objective [KB#1740].

Test management also differs by test type. Functional testing needs strategy and resource coordination; non-functional testing needs benchmarks and verification of compliance; black-box testing looks at coverage of user scenarios and stakeholder feedback; white-box testing looks at code coverage and needs technical insight. The manager's question per type is what resource, skill and measure it needs.

### TM-1.2.7 Analyze a given project and determine test management activities that emphasize test planning, test monitoring, and test control (K4) {#TM-1.2.7}
Syllabus objective [KB#1741].

A K4 task gives you a project and asks which management activities to emphasise: planning, monitoring or control. Read the context for the signals: a fixed scope with a long runway needs heavy up-front planning; an Agile team with changing priorities needs light planning and strong monitoring; a safety-critical release with an immovable date needs tight control (readiness checks, deviation handling). Justify the emphasis from the context, then say what you would watch.

*Worked example.* Project: a hospital builds a medication-dispensing module with regulatory sign-off and a fixed legal go-live date; requirements are stable; three suppliers deliver components.
- Signals: regulation, a fixed date, many suppliers, stable scope.
- Emphasis: planning (strict, early, with agreed entry and exit criteria per level) and control (deviation handling, readiness checks at every supplier hand-over); monitoring is formal and milestone-based.
- Why not light planning: nothing in the context rewards flexibility, everything rewards predictability.

*Try it.* Project: a start-up app released every week, scope reshuffled every sprint, one team, no regulation. Which activity do you emphasise, and name two signals from the context.

*Now alone.* Project: a bank migrates its payment engine in one weekend; the plan is stable but the supplier is late twice and the test environment is unreliable. Decide where the emphasis falls (planning, monitoring or control), name two signals, and name one concrete control action.


### TM-1.3.1 Explain the various measures that risk-based testing takes in order to respond to risks (K2) {#TM-1.3.1}
Syllabus objective [KB#1742].

Risk-based testing responds to product risks with measures chosen by risk level. It follows the risk management process: **risk analysis** (identification, then assessment) and **risk control** (monitoring and mitigation). Testing is the most important mitigation; the others are contingency plans, risk transfer and acceptance. Effort is proportional to risk: higher risk starts earlier and uses more rigorous techniques. Risk is not uniform inside a test object: a customer-facing component and an admin component differ.

### TM-1.3.2 Give examples of different techniques a test manager can use for identifying risks related to product quality (K2) {#TM-1.3.2}
Syllabus objective [KB#1743].

Identification techniques a test manager can use: expert interviews, independent assessments, retrospectives, risk workshops, brainstorming, checklists and past experience. Engage the broadest sample of stakeholders; missing a key stakeholder is a problem in itself, and each technique finds different risks.

### TM-1.3.3 Summarize the factors that determine the risk levels related to product quality (K2) {#TM-1.3.3}
Syllabus objective [KB#1744].

The risk level comes from likelihood and impact; determining it typically means assessing, for each risk item, the likelihood of occurrence and the impact upon occurrence [KB#79]. Factors that raise **likelihood**: technological complexity, an immature organisation, weak skills and motivation, conflict, supplier problems, distributed teams, weak leadership, time and budget pressure, lack of early quality assurance, a high rate of change. Factors that raise **impact**: frequency of use, criticality of the feature or business goal, damage to reputation, loss of income, financial, ecological or social losses, legal sanctions, integration issues, no reasonable workaround, safety needs. With extensive, statistically valid data the level is likelihood times impact; usually the scales are ordinal and a **risk matrix** gives a relative rating.

### TM-1.3.4 Select appropriate test activities to mitigate risks according to their risk level in a given context (K4) {#TM-1.3.4}
Syllabus objective [KB#1745].

A K4 task lists risks with their levels and the time or budget available, and asks which test activities to choose. The method: order the risks by level; for each, choose the activity whose rigour matches the level (static review early for requirement risks, a higher test level or technique for the highest risks, the best people on the highest risks); then decide depth-first or breadth-first when time is short. **Depth-first** goes strictly down the list by risk level; **breadth-first** gives every risk at least one test before going deeper. Use depth-first when the highest risks must be mitigated as early as possible; use breadth-first when stakeholders want an overall view of quality early. In practice start depth-first and switch to breadth-first as time runs short. If time runs out anyway, risk-based testing gives a justified recommendation: extend testing or accept the remaining risk. Report progress as **residual risk**.

*Worked example.* Risk items (likelihood and impact on scales of one to five, level = product): R1 payment timeout 4 x 5 = 20, eight planned tests; R2 login lockout 3 x 5 = 15, four tests; R3 coupon stacking 3 x 4 = 12, five tests; R4 export format 2 x 2 = 4, three tests; R5 tablet layout 4 x 1 = 4, two tests.
- Total 22 planned tests; time allows 12.
- Depth-first: R1 (8 tests) + R2 (4 tests) = 12. R3, R4 and R5 get no test; residual risk 12 + 4 + 4.
- Breadth-first: first one test for each of R1 to R5 = 5, then 7 more from the highest remaining risk (R1). All five risks are touched; R1 is fully tested, the others have one test each.
- Choice: if a release decision hinges on the payment risk, depth-first; if the sponsor wants an overall picture this week, breadth-first.

*Try it.* Four risks: A level 25 with six tests, B level 16 with five tests, C level 9 with four tests, D level 4 with two tests. Time allows 11 tests. Give the depth-first plan and the tests each risk gets.

*Now alone.* Five risks with levels 20, 15, 12, 8 and 6, each needing three tests (15 in total). Time allows eight. A sponsor wants "a view of every area by Friday". Choose depth-first or breadth-first, give the number of tests per risk, and state the residual risk you report.


### TM-1.3.5 Differentiate between heavyweight and lightweight examples of risk-based testing techniques (K2) {#TM-1.3.5}
Syllabus objective [KB#1853].

Risk-based testing techniques are classified as heavyweight or lightweight [KB#84]. **Heavyweight** techniques are formal, with detailed documentation, broad stakeholder groups and formulas, and are common in safety-critical work: hazard analysis, cost of exposure, failure mode and effect analysis (FMEA) and its variants, fault tree analysis. **Lightweight** techniques cost less effort and reduce the factors to likelihood and impact on ordinal scales: Systematic Software Testing (SST, which needs requirements), Pragmatic Risk Analysis and Management (PRAM) and Product Risk Management (PRISMA), which can work from stakeholder input alone. Choose by the context: regulation and consequence of failure push towards heavyweight.

### TM-1.3.6 Give examples of success metrics and difficulties associated with risk-based testing (K2) {#TM-1.3.6}
Syllabus objective [KB#1854].

Success metrics, asked in a retrospective: were stakeholders involved; did critical incidents in production reveal escapes; were high-priority defects found early; could results be explained in terms of risk; did the tests that were skipped have lower risk than the tests that were executed? Typical difficulties and the syllabus solution: it is hard to assess the risk level (use historical data and stakeholder opinion); the keen beginning is neglected under pressure (report risk regularly); the same risks appear in every project, a feeling of déjà vu (involve the right people and mitigate only what matters); key risks are missed (involve and train the appropriate people); stakeholders come and go (make the analysis iterative, not a one-off).

### TM-1.4.1 Explain typical choices for a test approach (K2) {#TM-1.4.1}
Syllabus objective [KB#1746].

A **test strategy** says how testing will be done to meet the test objectives; a **test approach** is the chosen combination of test levels, types and techniques plus other practices. Typical choices are analytical (risk-based or requirements-based), model-based, methodical (checklists), process- or standard-compliant, reactive (exploratory), consultative (guided by experts) and regression-averse (automation first). Test plans can be master (project) plans, level plans, quality-characteristic plans or iteration plans.

### TM-1.4.2 Analyze an organizational test strategy and the project context to select the appropriate test approach (K4) {#TM-1.4.2}
Syllabus objective [KB#1747].

A K4 task gives the organisational test strategy and the project context and asks which approach fits. Analyse these factors: the domain (regulation, standards), organisational goals, project goals and project type (customer-specific or market product), the test resources, the software lifecycle, interfaces to other systems, and the availability of test data. The organisational strategy is taken as given; your job is the project test strategy that is consistent with it. Write the choice as: factor, consequence, chosen element (level, type, technique), reason.

*Worked example.* Organisational strategy: risk-based, automation preferred for regression, independent system test. Project: a market web shop, weekly releases, four testers, a payment interface to a third party, no regulation beyond data protection.
- Factors and consequences: weekly releases push towards automated regression; the payment interface (an interface to another system) calls for contract and integration tests with a sandbox; four testers limit manual depth; data protection limits the use of production data.
- Approach: risk-based planning at the start of each release, automated regression in the pipeline, exploratory sessions for new features, synthetic test data.
- Consistency check: each element follows the organisational strategy, and the reason names the factor.

*Try it.* Organisational strategy: process-compliant with documented evidence for audits. Project: an internal reporting tool, one developer, no external interfaces, a quarterly release. Name two factors from the list and the approach element each one leads to.

*Now alone.* Organisational strategy: risk-based and model-based where the model exists. Project: a medical device firmware update, regulated, distributed team, a simulator for the hardware is available, the specification exists as state diagrams. Select an approach and give three factor-to-element pairs.


### TM-1.4.3 Use the S.M.A.R.T. goal methodology to define measurable test objectives and exit criteria (K3) {#TM-1.4.3}
Syllabus objective [KB#1748].

**S.M.A.R.T.** objectives are Specific, Measurable, Achievable, Relevant and Timely. Test objectives and exit criteria written this way can be monitored and decided on. The syllabus gives examples of objectives: meet the organisation's quality goals, comply with regulation, raise automation by a defined percentage, show that a refactoring introduced no defects, validate interface messages against their schema. Check each letter in turn; a vague word such as "thoroughly" is a sign that Measurable is missing.

*Worked example.* Weak: "Test the payment module thoroughly before release."
- S.M.A.R.T.: "By 20 November, execute all 42 planned payment test cases, with at most 2 open defects of severity high and none critical, and at least 95% of the risk items of level 12 or above covered by passing tests."
- Specific: payment, 42 cases. Measurable: 100%, 2 defects, 95%. Achievable: resources and dates agreed. Relevant: the project goal is a safe release. Timely: 20 November.

*Try it.* Weak: "Improve test automation soon." Rewrite it as one S.M.A.R.T. objective for a team with 200 automated tests and 600 test cases in total, and tick each letter.

*Now alone.* Weak exit criterion: "Quality should be good enough." Write three S.M.A.R.T. exit criteria for the release of a mobile banking app and state which letter each one satisfies best.


### TM-1.5.1 Explain how to use the IDEAL model for test process improvement on a given project (K2) {#TM-1.5.1}
Syllabus objective [KB#1749].

**IDEAL** stands for Initiating, Diagnosing, Establishing, Acting and Learning [KB#77]. It rests on ideas similar to plan-do-check-act. On a project or team the initiating phase is small and diagnosing can be a retrospective; establishing sets priorities and a plan, acting carries out the changes, learning feeds the next cycle. Use IDEAL as the frame and use the other approaches (model-based, analytical) as the way to diagnose.

### TM-1.5.2 Summarize the model-based improvement approach to test process improvement and understand how to apply it on a project context (K2) {#TM-1.5.2}
Syllabus objective [KB#1750].

**Model-based improvement** compares your process with a reference model. TMMi has five maturity levels, with process areas and improvement goals; it started as a complement to CMMI. TPI NEXT has sixteen key areas, four maturity levels per area and a maturity matrix. Both can be applied at project level by tailoring: pick the process areas that matter to the project, assess them, and plan the improvement steps. The risk is chasing the level instead of the benefit.

### TM-1.5.3 Summarize the analytical-based improvement approach to test process improvement and understand how to apply it on a project context (K2) {#TM-1.5.3}
Syllabus objective [KB#1751].

**Analytical-based improvement** uses your own data. Root cause analysis clusters the defects and draws an Ishikawa (fishbone) diagram; measures, metrics and indicators describe effectiveness, efficiency and predictability. **GQM (Goal-Question-Metric)** starts from a goal, asks questions that define the quality aspect from the stakeholder's view, and picks the metrics that answer the questions.

*Worked GQM.* Goal: reduce escaped defects in the payment area. Questions: where are defects found; which test level misses them; how severe are the escapes. Metrics: defects by phase of introduction and detection; defect detection percentage per level; production defects by severity.

### TM-1.5.4 Implement a project or iteration retrospective to evaluate test processes and discover testing areas to improve (K3) {#TM-1.5.4}
Syllabus objective [KB#1752].

A **retrospective** evaluates the test processes of a project or iteration. The steps: introduction (a safe atmosphere, no blame); collect data (a qualitative timeline and quantitative metrics); derive improvements (root cause analysis, brainstorming); decide actions (prioritise, give each an owner, a goal and a metric, and do not take on too many at once); close (review the retrospective itself). Document the results so the next iteration can review the actions. In sequential models the retrospective is part of test completion.

*Worked example.* Sprint retrospective of a four-person test team after a release that slipped by two days.
- Introduction: the facilitator states the rule, no blame, and the focus, testing.
- Collect data: timeline (environment down on day 3, build late on day 6); metrics (12 of 40 test cases blocked on day 6, 9 defects reopened).
- Derive: root cause of the blocked tests is a shared environment; the reopened defects trace to missing confirmation checks.
- Decide: action 1, a separate test environment, owner the test lead, metric blocked tests below 5%; action 2, a confirmation checklist, owner a senior tester, metric reopened defects below 3. Only two actions.
- Close: the team rates the meeting and agrees to review both actions in the next retrospective.

*Try it.* Your team found that the same three defect types escape every release. Write the five steps of the retrospective with one concrete entry for each step.

*Now alone.* You run the retrospective of a project where morale is low and the previous actions were never done. List the order of the five steps, one thing you do differently in the opening step, and two actions with owners and metrics.


### TM-1.6.1 Summarize the best practices for tool introduction (K2) {#TM-1.6.1}
Syllabus objective [KB#1753].

Tool types are commercial, open source and custom. **Good practice for introducing a tool:** find process-improvement opportunities, check technology compatibility and integration with the lifecycle, evaluate against clear and objective requirements, evaluate the vendor or the support for open source, plan coaching and training, weigh the licensing models, and finish with a proof of concept. For roll-out: run a pilot, adapt the process and the tool to each other, write guidelines, train, roll out in increments, collect usage feedback and define ownership.

### TM-1.6.2 Explain the impact of different technical and business aspects when deciding on a tool type (K2) {#TM-1.6.2}
Syllabus objective [KB#1754].

**Decision factors** for a tool type: regulations and security (commercial tools more often carry certification), financial aspects (open source usually has a lower initial cost, but every tool carries maintenance cost), stakeholder requirements, and the existing tool landscape. Technical aspects (platform, integration, scalability) and business aspects (cost, vendor stability, skills in the team) pull in different directions, and the manager explains the trade-off.

### TM-1.6.3 Analyze a given situation to create a plan for tool selection, covering risks, costs, and benefits (K4) {#TM-1.6.3}
Syllabus objective [KB#1755].

A K4 task describes a situation and asks for a plan for tool selection that covers risks, costs and benefits. Different viewpoints count: senior management needs a positive return on investment; operations prefers few tools; project leads need measurable value; users need usability; operational staff need maintainability. **Non-recurring costs:** requirements, evaluation and proof of concept, purchase or adaptation, guidelines, initial training, integration, hardware. **Recurring costs:** licences and support, maintenance, ongoing training, porting. Remember **opportunity cost**: time spent on the tool is time not spent on testing. Return-on-investment risks: organisational immaturity, vendor policy changes, higher costs, lower benefit. A pilot is the way to replace a guess by a measured number.

*Worked example.* An automation tool: non-recurring cost 20,000; recurring cost 8,000 per year; horizon three years, so total cost = 20,000 + 3 x 8,000 = 44,000.
- Benefit: manual regression hours saved, loaded rate 40 per hour. At 600 hours a year: 600 x 40 x 3 = 72,000; ROI = (72,000 - 44,000) / 44,000 = 63.6%.
- At only 300 hours a year: 36,000; ROI = (36,000 - 44,000) / 44,000 = -18.2%.
- Plan: the decision turns on a number nobody has measured, so run a pilot of four weeks on one suite, measure the hours saved, then decide. Risks to list: immature process, vendor price change, maintenance cost higher than planned.

*Try it.* Non-recurring cost 10,000; recurring cost 3,000 per year; horizon two years; benefit 25 hours a month saved at 40 per hour. Compute total cost, total benefit and ROI.

*Now alone.* A tool costs 30,000 once and 12,000 per year, horizon three years. The team expects to save 900 hours over the three years at 50 per hour. Compute ROI, say whether you would buy, and name the pilot measurement that would change your mind.


### TM-1.6.4 Differentiate among the stages of the tool lifecycle (K2) {#TM-1.6.4}
Syllabus objective [KB#1756].

The **tool lifecycle** has four stages: acquisition (assign a tool owner), support and maintenance, evolution, and retirement (preserve or archive the data). Differentiate them by the question each answers: what do we buy and who owns it; how do we keep it working; how do we adapt it as projects change; how do we leave it without losing data.

### TM-1.6.5 Give examples for metric collection and evaluation by using tools (K2) {#TM-1.6.5}
Syllabus objective [KB#1757].

Tools collect metrics that feed management decisions: test management tools give execution status, requirements tools give coverage, defect tools give status, severity, priority, density, defect detection percentage and lead time, static analysis tools give complexity, performance tools give response times, and coverage tools give structural coverage. Evaluate the numbers with the same care as any metric: a tool produces the number, it does not give it meaning.

**Chapter 2: Managing the Product (390 minutes) [KB#64]; exam: 15 questions [KB#1891]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Project / product / process metric | Project metrics show progress against exit criteria; product metrics show quality; process metrics show capability. |
| Metric-based / expert-based estimation | Metric-based needs history and ratios; expert-based needs experts (Delphi, poker, three-point). |
| Effort / time / cost | Effort is person-hours, time is calendar, cost is money; one can change without the others. |
| Severity / priority | Severity is the impact of the defect; priority is the order of fixing. |
| REJECTED / CLOSED | REJECTED is a decision that the report is not a defect to fix; CLOSED is the one terminal state, with a reason. |
| Phase of introduction / phase of detection | Introduction says where the fault was made; detection says where it was found; the gap is the cost-of-quality signal. |
| Defect report in Agile / in a sequential project | Agile writes a report only for defects that cannot be settled in conversation within the iteration. |


### TM-2.1.1 Give examples of metrics to achieve the test objectives (K2) {#TM-2.1.1}
Syllabus objective [KB#1758].

Metric categories: **project** metrics (progress against exit criteria), **product** metrics (quality attributes) and **process** metrics (capability and effectiveness). Define metrics during planning so they match the test objectives, then measure, monitor and report each. Examples: requirements coverage, product risk coverage, code coverage, actual against planned effort, percentage of executed tests per status against the plan, accumulated resolved against accumulated defects, actual against planned automated tests, actual against planned cost of testing.

### TM-2.1.2 Explain how to control test progress using test metrics (K2) {#TM-2.1.2}
Syllabus objective [KB#1759].

Use metrics to control progress: compare the measure with the plan and act on the difference. Monitoring-and-control metrics differ from completion metrics.

| Metric | Monitoring and control | Completion |
|---|---|---|
| Requirements coverage | X | X |
| Product risk coverage | X | X |
| Code coverage | X | |
| Actual against planned estimate | X | |
| Percentage of executed tests per status against the plan | X | X |
| Accumulated resolved against accumulated defects | X | |
| Actual against planned automated tests | | X |
| Actual against planned cost of testing | X | |

Risk metrics: the share of risks with all tests passed, with some failed, or not yet completely tested. Progress: planned, implemented, executed, passed, failed, blocked, skipped; effort actual against planned.

### TM-2.1.3 Analyze test results to create test reports that empower stakeholders to make decisions (K4) {#TM-2.1.3}
Syllabus objective [KB#1760].

A K4 task gives results and asks for a report that lets stakeholders decide. Report snapshots and trends; break defect data down by component, source, release, level introduced or detected, severity, root cause and status. Measure higher test levels against requirements, stories and risks; structural coverage fits lower levels, and full structural coverage at component level does not remove risk at higher levels. The report states the facts, the risk meaning and a recommendation.

*Worked example.* Planned 200 tests; 150 executed (126 passed, 24 failed); 20 blocked; 30 not run.
- Executed = 150 / 200 = 75%; passed = 126 / 200 = 63% of the plan and 126 / 150 = 84% of the executed; blocked = 20 / 200 = 10%.
- A report that says only "84% pass" hides that a quarter of the plan has not run and a tenth is blocked.
- Add risk coverage ("3 of 12 high risks have a failing test") and a recommendation: unblock the test environment, then re-plan the remaining 50.

*Try it.* Planned 100 tests; 60 executed (54 passed, 6 failed); 10 blocked; 30 not run. Compute executed, passed-of-plan, blocked and not-run percentages, and write the one sentence a sponsor needs.

*Now alone.* Release in three days. Planned 400 tests, executed 340, passed 300, failed 40; 20 blocked; 40 not run. Two of the five highest risks have failing tests. Write a three-line report: facts, risk meaning, recommendation.


### TM-2.2.1 Explain the factors that need to be considered in test estimation (K2) {#TM-2.2.1}
Syllabus objective [KB#1761].

Estimate effort (person-hours or story points), time (calendar and working days) and cost, and mind the time-cost-quality triangle. In Agile teams testing is estimated within the development work. Factors to consider: the product (quality of the test basis, size, complexity, quality-characteristic requirements), the development process (maturity, model, tools and environments), the people (skills, availability), the test results (defects found, rework) and the context (distribution, project complexity). Always document the assumptions and update the estimate as information changes.

### TM-2.2.2 Give examples of factors which may influence test estimates (K2) {#TM-2.2.2}
Syllabus objective [KB#1762].

Examples of factors that influence an estimate: a poor test basis raises analysis effort; a high defect rate raises rework and retest effort; an unstable environment adds waiting time; a new technology adds learning time; distributed teams add coordination time; a high-risk product needs more rigorous techniques. Give the direction of the effect (up or down) and say which part of the estimate it touches.

### TM-2.2.3 Select an appropriate technique or approach for test estimation for a given context (K4) {#TM-2.2.3}
Syllabus objective [KB#1763].

Test estimation techniques are metric-based or expert-based [KB#82]. **Metric-based** techniques use ratios and extrapolation from history. **Expert-based** techniques use Wideband Delphi, planning poker and the three-point estimate. **Selection criteria:** the estimation error you can accept (three-point gives a standard deviation), data availability (ratios and extrapolation need history), expert availability (Delphi and poker need experts), modelling knowledge, and time constraints. Rule of thumb in the syllabus: low complexity, use metric-based; high complexity, expert-based; sequential model, Wideband Delphi; Agile, planning poker. A K4 answer gives the choice and the reason from the context.

*Worked example.* Context: an Agile team, a new payment feature never built before, no history, five testers available in the planning meeting.
- Criteria: no data (rules out ratios and extrapolation), experts available, Agile, high novelty.
- Choice: planning poker, because the experts are present and the model is Agile.
- Three-point calculation for the same task as a cross-check: a = 20, m = 30, b = 58 person-days; E = (20 + 4 x 30 + 58) / 6 = 33; SD = (58 - 20) / 6 = 6.3; report 33 +/- 6.3, assumptions stated.

*Try it.* Context: a sequential project, the same type of release delivered six times with recorded effort, experts leaving the company. Which technique, and which two criteria decide it?

*Now alone.* Context: a regulated project, high complexity, no history, a sequential model, three experts available, and a sponsor who wants an error range. Select a technique, justify it with three criteria, and compute the three-point estimate for a = 12, m = 18, b = 36 person-days with its standard deviation.


### TM-2.3.1 Implement a defect management process, including the defect workflow, that can be used to monitor and control defects (K3) {#TM-2.3.1}
Syllabus objective [KB#1764].

**Lifecycle.** Detect and remove defects in every phase; the cost of quality is minimal at perfect phase containment. Not every failed test is a defect report, for example failing tests in test-driven development. A simple **defect workflow** has OPEN, IN PROGRESS, RESOLVED and CLOSED, plus REJECTED which leads to CLOSED; contexts add RE-OPENED, ACCEPTED, CLARIFICATION and DEFERRED.

| From | To | Typical owner who acts |
|---|---|---|
| OPEN | IN PROGRESS or REJECTED | developer or analyst |
| IN PROGRESS | RESOLVED or REJECTED | developer |
| RESOLVED | CLOSED (confirmation test passed) or RE-OPENED (failed) | tester |
| REJECTED | CLOSED (tester acknowledges) | tester |

Design rules from the syllabus: define the workflow organisation-wide if possible; show duplicates and false positives as a rejection reason; use one terminal state with a reason for closure; name states like those of other entities (stories, tasks); consecutive states belong to different roles; each non-terminal state has more than one outgoing transition; limit the mandatory attributes at transitions.

*Worked example.* A team keeps seven states: NEW, ASSIGNED, IN PROGRESS, FIXED, IN TEST, DONE and CLOSED, and defects sit in DONE for weeks.
- Check the rules: DONE and CLOSED are two terminal-like states with no reason for closure; FIXED and IN TEST have the same role (tester); NEW to ASSIGNED has one outgoing transition only.
- Redesign: OPEN, IN PROGRESS, RESOLVED, CLOSED with a reason (fixed, duplicate, rejected, deferred), plus REJECTED and RE-OPENED.
- Roles: developer moves OPEN to IN PROGRESS to RESOLVED; tester moves RESOLVED to CLOSED or RE-OPENED.

*Try it.* A tester confirms that a fix failed the retest. Which transition, who acts, and what must the report carry?

*Now alone.* A workflow has the states OPEN, IN PROGRESS, RESOLVED, CLOSED, and a defect is a duplicate of another one. Design the change: which state, which reason value, and who closes it. Then name two rules from the syllabus that your design respects.


### TM-2.3.2 Explain the process and participants required for effective defect management (K2) {#TM-2.3.2}
Syllabus objective [KB#1765].

**Cross-functional management:** a defect management committee (test manager, development, suppliers, product owner) decides in a triage meeting whether to fix, reject or defer, weighing benefits, risks and costs. Participants: the reporter, the owner who fixes, the tester who confirms, the product owner who prioritises, and the committee for contested cases. A tool is no substitute for communication; the triage meeting is where severity and priority are argued and agreed.

### TM-2.3.3 Explain the specifics of defect management in Agile software development (K2) {#TM-2.3.3}
Syllabus objective [KB#1766].

**In Agile teams** defect management is often lightweight. Write a defect report for defects that block the sprint, cannot be fixed in the iteration (some teams: not on the same day), need other teams or a supplier, or when a report is explicitly requested. Add unresolved ones to the product backlog. Talk first; the report records what the conversation cannot keep.

### TM-2.3.4 Explain the challenges of defect management in hybrid software development (K2) {#TM-2.3.4}
Syllabus objective [KB#1767].

**Hybrid challenges:** aligning the tools and attributes (synchronise the tools, preferably automatically), prioritisation across the two ways of working (involve product owners, meet more often but shorter), and aligned, transparent plans. A defect found by the Agile team in a component from the sequential supplier needs a path both sides accept.

### TM-2.3.5 Use the data and classification information that should be gathered during defect management (K3) {#TM-2.3.5}
Syllabus objective [KB#1768].

**Report content.** Mandatory in most environments: title, a detailed description with reproduction steps, severity and priority. Tool-generated: identifier, date and time, reporter, project and phase, state, owner, change history, references. Group any further data by purpose: resolution (component, release, environment), project status (workaround, affected requirements, cost of fixing or not), product quality (defect type, work product, affected characteristic) and process capability (phase introduced, detected and removed; root cause).

*Worked example.* A report arrives: "Checkout broken sometimes."
- Mandatory data missing: a title that names the failure, reproduction steps, severity, priority.
- Better: "Order total shows 0.00 after removing the last coupon" with steps (add coupon SAVE10, remove it, open the cart), severity high (money), priority high.
- Extra data by purpose: resolution (component pricing, release 2.4, environment staging), project status (workaround: reload the cart), product quality (defect type calculation, characteristic functional correctness), process (phase introduced: design, detected: system test).

*Try it.* A report says: "Search is slow." Name the three missing mandatory items, then add two extra data fields grouped by purpose.

*Now alone.* Defect: the export file loses the last row when the table has exactly 100 rows. Write the mandatory fields, and add three further fields, each from a different purpose group (resolution, project status, product quality, process capability).


### TM-2.3.6 Explain how defect report statistics can be used to devise process improvement (K2) {#TM-2.3.6}
Syllabus objective [KB#1769].

Defect report statistics feed process improvement. Phase of introduction against phase of detection gives **phase containment** and the cost of quality; the phase of introduction points to targeted prevention; root cause drives process change; defect location supports cluster analysis and refactoring; re-opened defects indicate weak debugging; duplicates and rejections indicate weak report quality. Not tracking defects "for efficiency" removes the data behind all of these.

**Chapter 3: Managing the Team (225 minutes) [KB#66]; exam: 9 questions [KB#1892]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Motivators / hygiene factors | Motivators create satisfaction when present; hygiene factors only prevent dissatisfaction. |
| Professional / methodological competence | Professional is test techniques, domain and project management; methodological is analysis and judgement. |
| Training / coaching | Training suits professional gaps; coaching and feedback suit social and personal gaps. |
| Tuckman phases / Belbin roles | Tuckman describes how a team develops over time; Belbin describes the roles people take. |
| Prevention / appraisal | Prevention stops defects being made; appraisal finds the defects that were made. |
| Internal / external failure | Internal failure is found before release; external failure is found after release. |


### TM-3.1.1 Give examples of typical skills needed by test team members within four areas of competence (K2) {#TM-3.1.1}
Syllabus objective [KB#1770].

Four areas of competence: **professional** (test techniques, domain knowledge, project management), **methodological** (analysis, judgement), **social** (communication, cooperation, conflict management) and **personal** (self-management, resilience, openness to learn). The ISTQB syllabi focus on professional competence, but the other three decide how well a team works.

### TM-3.1.2 Analyze a given project context to determine required skills for test team members (K4) {#TM-3.1.2}
Syllabus objective [KB#1771].

A K4 task gives a project context and asks which skills the team needs. Map the test activities to skills: planning needs conceptual knowledge; monitoring needs project management; analysis needs analytical skills; design needs test techniques; implementation needs judgement and technical skill; execution needs technical expertise; completion needs communication. Then add the context: domain, architecture, lifecycle. Agile demands more social competence and self-management. The result is a list of required skills with a needed level, ready for a gap analysis. Mentoring is one way to close a gap: a team member who is new to a role gets individual guidance from an experienced mentor, who acts as an ongoing resource to provide advice and assistance.

*Worked example.* Context: a banking mobile app moves to two-week sprints; a team of four. Skill levels 1 to 3.
- Test techniques (equivalence partitioning, boundary values, state transition): needed high; Ana 3, Omar 2, Lina 3, Sami 1; action: pairing, training for Sami.
- API test automation: needed medium; Ana 1, Omar 3, Lina 1, Sami 1; action: Omar mentors two people.
- Domain payments: needed high; Ana 2, Omar 1, Lina 3, Sami 1; action: domain workshop with the product owner.
- Communication in refinement: needed high; levels 3, 2, 2, 2; action: coaching.

*Try it.* Context: a hospital web portal moves from a sequential plan to three-week iterations; a team of three. Name four required skills that the move makes more important and say the competence area of each.

*Now alone.* Context: a team of three testers (levels 1 to 3) must test a payment API in Agile sprints. Needed: API automation high, security basics medium, refinement communication high. Current: Dana 3, 1, 2; Eli 1, 2, 3; Fadi 1, 1, 1. Build the gap list and one action per gap.


### TM-3.1.3 Explain typical techniques for skill assessments for test team members (K2) {#TM-3.1.3}
Syllabus objective [KB#1772].

Assess skills with a skills matrix and by having people demonstrate tasks (outline a strategy, review a test basis, write a completion report). Team-role models such as Belbin, DISG and PCM help to understand how people work together. Assessment is for development, not for ranking; announce its purpose before you run it.

### TM-3.1.4 Differentiate between the typical approaches for developing skills of test team members (K2) {#TM-3.1.4}
Syllabus objective [KB#1773].

Develop skills by training and education, self-study, peer learning, mentoring or coaching, and on-the-job training. Self-study and training suit professional and methodological competence; social and personal competence need coaching, feedback and reflection. Choose the approach from the kind of gap, not from habit.

### TM-3.1.5 Explain skills required to manage a test team (K2) {#TM-3.1.5}
Syllabus objective [KB#1774].

Managing a test team needs management skills plus social and personal competence. The **Tuckman** model describes the phases Forming, Storming, Norming, Performing and Adjourning, and each calls for different leadership behaviour: direct in forming, mediate in storming, support in norming, delegate in performing, recognise and close in adjourning.

### TM-3.1.6 Give examples of motivating and hygiene factors for test team members (K2) {#TM-3.1.6}
Syllabus objective [KB#1775].

Motivation, after Herzberg: **motivators** are recognition, autonomy, challenging tasks and advancement; **hygiene factors** are pay, management style, working conditions (such as stable environments and mature test objects), security and relationships. A missing hygiene factor demotivates, but its presence does not create satisfaction. Fix unstable environments, unclear specifications and overload first; then add motivators.

### TM-3.2.1 Give examples for each of the four categories determining the cost of quality (K2) {#TM-3.2.1}
Syllabus objective [KB#1776].

Four categories determine the **cost of quality** (Feigenbaum): **prevention** (training, early review), **appraisal** (static and dynamic testing, reviews), **internal failure** (fixing defects found before release, workarounds) and **external failure** (after release: lost revenue, legal costs, field fixes, even harm). Boehm's curve says that the cost of fixing a defect rises the later it is found. A post-release fix belongs to external failure.

### TM-3.2.2 Apply a cost-benefit calculation to estimate the added value of testing for stakeholders (K3) {#TM-3.2.2}
Syllabus objective [KB#1777].

A cost-benefit calculation estimates the added value of testing for stakeholders. Average savings per defect = average external failure cost - (average appraisal cost + average internal failure cost). Total cost of quality = (prevention + appraisal x defects found before release) + (internal failure x defects found before release) + (external failure x defects found after release). Present the figure together with the qualitative benefits (reputation, predictable releases, less legal liability) and remember that over-testing costs too: effort is proportional to risk.

*Worked example.* Unit costs (the syllabus numbers): prevention 180; appraisal 500 per defect; internal failure 200 per defect; external failure 4,000 per defect. Testing finds 200 defects before release and 10 escape.
- Average savings per defect = 4,000 - (500 + 200) = 3,300.
- Total cost of quality = 180 + 500 x 200 + 200 x 200 + 4,000 x 10 = 180,180.
- Without pre-release testing all 210 defects reach customers: 210 x 4,000 = 840,000.
- Added value of testing = 840,000 - 180,180 = 659,820; cross-check 3,300 x 200 - 180 = 659,820.

*Try it.* Appraisal 300 per defect, internal failure 150, external failure 2,500, prevention 100. Testing finds 80 defects before release. Compute the average savings per defect and the added value of testing if all 80 would otherwise escape (ignore the escapes).

*Now alone.* Prevention 250; appraisal 400 per defect; internal failure 100 per defect; external failure 3,000 per defect. Testing finds 150 defects, 6 escape. Compute the total cost of quality, the cost if all 156 had reached customers, and the added value.


## 5. How it is done in practice — step by step
How a test lead builds and runs the test plan for a three-month release, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one release through the same ten steps (A to J).

| Step | Input | Output | Done when |
|---|---|---|---|
| Step A: Stakeholder analysis | the project charter and the org chart | a stakeholder list placed in the power-interest matrix and a reporting plan | every stakeholder is in a quadrant and each quadrant has a reporting rhythm |
| Step B: Risk workshop | stakeholder list, product description | a risk register: each risk has a likelihood, an impact and a level | every risk has a level and the register is sorted by level |
| Step C: Strategy and approach | the organisational strategy, the risk register, domain, lifecycle, resources, interfaces, data | the project test strategy and approach: levels, types, techniques per risk | each risk of high level maps to an activity and each choice names the factor behind it |
| Step D: Objectives and criteria | strategy, project goals | S.M.A.R.T. test objectives and exit criteria per level, agreed with the promoters | each objective passes the five letters and the promoters have agreed |
| Step E: Estimate | activities from the strategy, history if any | a range per activity (three-point) with stated assumptions | each estimate has an expected value, a standard deviation and a list of assumptions |
| Step F: Resources and skills | estimate, team, tools | a skills matrix with gap actions; a plan for environments and tools | every needed skill has a named person or a gap action with an owner |
| Step G: Plan, review, approve | the products of steps C to F | a baselined test plan that all stakeholders accept | disagreements are settled and the plan is signed off |
| Step H: Run and monitor | the plan and test results | a weekly metric pack: progress, risk coverage, defects, effort against plan, residual risk; logged control actions | the pack is sent on time and every deviation has a control action or a decision to accept |
| Step I: Manage defects | failed tests | defect reports in one workflow, a triage meeting, statistics at each milestone | no defect is in a state without an owner and every closed defect has a reason |
| Step J: Complete | all results and the open defects | the completion report, archived testware, a retrospective, improvement actions with owners and metrics | the exit criteria are checked one by one and the actions are in the backlog |

Tools that fit: a tracker such as Jira or Azure DevOps for plan, risks, defects and dashboards, a spreadsheet for the risk register and estimates, and a test management tool for status metrics.

## 6. Illustrative case study
*Illustrative scenario, not a real company.*

**Context.** A health-insurance company runs a hybrid project: a claims engine built with a V-model by a supplier, and a customer app built by an internal Scrum team. The test lead has four testers.

*Worked example.* The release run through the ten steps of section 5 (all data is illustrative):
1. **Stakeholders.** The CFO is a latent (funds the environment, rarely reads defect reports), the claims managers are promoters, the call-centre leads are defenders, facilities is an apathetic. Reporting plan: a weekly risk summary to the promoters, a one-page cost and residual-risk note to the CFO at milestones. Done when: all 4 groups have a rhythm.
2. **Risk workshop.** 23 risks, scored on scales of one to five; the five highest have levels 15 to 20.
3. **Strategy.** The supplier part is sequential with system and acceptance levels; the app is iterative with automation in the pipeline. The five highest risks get 60% of the planned test effort.
4. **Objectives.** "By 20 November, execute all 410 planned tests, with no open critical defect and at least 95% of the risks of level 12 or above covered by passing tests." Done when: the promoters agree.
5. **Estimate.** Test execution: a = 20, m = 30, b = 58 person-days, so E = 33 and SD = 6.3, with the assumption that the environment is stable.
6. **Skills.** The skills matrix shows nobody can do API testing; one tester is trained and mentored.
7. **Plan.** The plan is baselined after the CFO and the supplier accept the exit criteria.
8. **Run and monitor.** Depth-first at the start, breadth-first for the last two weeks; the weekly pack shows risk coverage and residual risk.
9. **Defects.** One workflow with a reason for closure; defects are synchronised between the supplier's tool and the app team's tool every night; triage twice a week.
10. **Complete.** Retrospective actions: a second environment, a confirmation checklist. Business case: unit costs external failure 3,500, appraisal 400, internal failure 180 per defect, so the average saving is 3,500 - (400 + 180) = 2,920 per defect, and 200 pre-release defects give about 584,000.
**Outcome (illustrative numbers).** In two releases the deviation of actual from planned test effort fell from 35% to 12%, and escaped high-severity defects dropped from 9 to 3 per release. The CFO approved the budget for a test environment after the business case.

**Lesson.** Management of testing is the translation of testing into the language of the other stakeholders: risk, cost and decisions.

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Treating risk as a one-off list | The risk workshop is held at kick-off only | Make risk analysis iterative; review risk at every report cycle | New features appear that nobody risk-assessed |
| Reporting only pass rates | Easy to compute | Add risk coverage, residual risk, blocked and not-run counts | Stakeholders are surprised at go-live |
| Estimates without assumptions | Pressure for a single number | State the assumptions and the standard deviation; update when information changes | Estimates "fail" without anyone saying why |
| Ratings that mean nothing in a matrix | No shared scales | Define the ordinal scales and examples with the stakeholders | Everything is rated high |
| Measuring testers by defect counts | It is an easy metric | Use fair, controllable S.M.A.R.T. goals; defect counts are not within a tester's control | Rejected defects rise |
| One defect workflow with too many states | Added step by step over the years | Limit states and mandatory attributes; keep one terminal state | Defects sit in states nobody owns |
| Buying a tool without a pilot | The vendor demo is convincing | Proof of concept, pilot, return on investment with real numbers | Licences unused after half a year |
| Ignoring hygiene factors | Focus on incentives | Fix unstable environments, unclear specifications and workloads first | Good people leave despite praise |
| Choosing depth-first when stakeholders want an overall view | It is the default | Ask what decision the report supports; switch to breadth-first as time runs short | Low-level risks have no test at all at the deadline |

## 8. Mentor notes for a fresh QA engineer
**Learn first:** risk-based testing, because it changes what you test tomorrow, and the defect workflow and report content, because you use them daily.

**Practise this week:** take your current sprint. List ten product risks with likelihood and impact, order your tests by level, and note which risks have no test. Show it to your lead as a one-page table. Then compute a three-point estimate for your next testing task and tell the team the range, not a single number.

**A mistake juniors make:** treating this syllabus as "for managers only". Estimation with ranges, risk levels, cost of quality and a clean defect report are individual skills.

**How to show this at work:** when you raise a defect, add the risk it touches and the cost of leaving it. When you report status, include what is not yet tested. That is how a tester becomes a trusted voice before having the title.

## 9. Exam preparation
Format: 50 questions, 88 points, pass at 58 points (65.9% [calc]), 120 minutes, 150 for non-native candidates [calc] [KB#55] [KB#57] [KB#59]. That is 2.4 minutes a question [calc]. Questions carry different weights, because 88 points exceed 50 questions. A weighting of one point for K2, two for K3 and three for K4 reproduces the 88 points (26 x 1 + 10 x 2 + 14 x 3 = 88 [calc]); the exam table prints suggested points per question, but this book holds no verified entry for them, so the weighting is **not confirmed**. Practical meaning: the twelve K3 and K4 objectives matter more than their count suggests.

**Study plan by chapter** (our suggestion, not an ISTQB figure). Total study time is about twice the minimum training time, 2 x 22.75 = 45.5, rounded to 46 hours, shared in proportion to the chapter minutes [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Managing the Test Activities | 25 [calc] | risk-based testing with depth-first and breadth-first, strategy factors, S.M.A.R.T., IDEAL, TMMi and TPI NEXT, retrospective, tool return on investment |
| 2 Managing the Product | 13 [calc] | metric tables, estimation technique selection and calculation, defect workflow design, uses of defect data |
| 3 Managing the Team | 8 [calc] | competence areas, Tuckman, Herzberg, cost of quality formulas |

**Spaced calendar, eight weeks** (our suggestion). New material follows the table above, so the study hours of weeks one to six add up to 46 and the two mock weeks add 8, 54 in all [calc]. Recall cells of 15 minutes are taken from the week's hours: redo the closed-book Recall prompts of a chapter one, three, seven and fourteen days after you first studied it [calc].

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 8 [calc] | chapter 1: test process, context, stakeholders, lifecycles | none yet | the Try it blocks of the week |
| 2 | 9 [calc] | chapter 1: risk-based testing, strategy, S.M.A.R.T. | week 1 material | the Try it and Now alone blocks |
| 3 | 8 [calc] | chapter 1: improvement, retrospective, tools | weeks 1 and 2 | the Now alone blocks |
| 4 | 7 [calc] | chapter 2: metrics, reports, estimation | chapter 1, mixed | one estimate and one report from scratch |
| 5 | 6 [calc] | chapter 2: defect management | chapter 1 and the week 4 material | the defect workflow design |
| 6 | 8 [calc] | chapter 3: skills, motivation, cost of quality | chapters 1 and 2, mixed | the cost-benefit calculation |
| 7 | 4 [calc] | none | the prompts of your weakest chapter | the practice bank, whole, then review every error |
| 8 | 4 [calc] | none | the objectives in your error log | the practice bank again a week later, then the official sample exams |

**Error log** (copy it, one row per wrong answer on the bank or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ctal-tm-__ | TM-_.___ | | |

**Ready when:** the practice bank scores at least 40 of 50 [calc] (80%, because this bank is easier than the real exam, so we ask for more than the pass rule), twice, a week apart, and no objective has two open rows in the error log. Then sit the official sample exams. A score on this bank is not a score on the exam: ISTQB's own sample exams are the readiness test.

**Traps in the wording.** Depth-first against breadth-first. Metric-based against expert-based estimation. Which cost bucket a post-release fix falls into (external failure). Motivators against hygiene factors. Questions that say "select" or "analyze" want a justified choice by context, not a definition.

Practice: the original bank has 50 questions [KB#55] with the exam's chapter counts [KB#1890] [KB#1891] [KB#1892], in practice/ctal-tm.md; its key and the reason for every wrong option are apart in practice/ctal-tm.key.md. Official sample exams are published by ISTQB (links only, we do not copy them) [KB#75]: Sample Exam A questions (https://istqb.org/?sdm_process_download=1&download_id=3449), answers (https://istqb.org/?sdm_process_download=1&download_id=3451); Sample Exam B questions (https://istqb.org/?sdm_process_download=1&download_id=9612), answers (https://istqb.org/?sdm_process_download=1&download_id=9614).

### Taster questions
Original questions, not from any ISTQB paper.


*Try it.* Taster 1. Estimates for a test task are a = 10, m = 16, b = 34 person-days. What are the three-point estimate and the standard deviation? a) 16 and 4   b) 18 and 4   c) 20 and 6   d) 18 and 8

*Try it.* Taster 2. A team has time for only part of the planned tests. The stakeholders want an overall impression of quality as early as possible. Which prioritisation fits best? a) Strict depth-first   b) Breadth-first: at least one test per risk first, then by risk level   c) Random order   d) Alphabetical by feature

*Try it.* Taster 3. Per-defect costs: appraisal 300, internal failure 150, external failure 2,500. What is the average saving per defect found before release? a) 2,050   b) 2,350   c) 2,200   d) 2,950

*Try it.* Taster 4. Which factor is a hygiene factor in Herzberg's theory as used in the syllabus? a) Recognition for good work   b) A stable test environment and mature test objects   c) Increased autonomy   d) Professional advancement

*Try it.* Taster 5. A fix was delivered, the tester ran the confirmation test and it failed. Which transition fits the simple workflow? a) RESOLVED to CLOSED   b) RESOLVED to RE-OPENED   c) OPEN to REJECTED   d) CLOSED to OPEN

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. E = (10 + 4 x 16 + 34) / 6 = 18; SD = (34 - 10) / 6 = 4.
- 2: b. Breadth-first gives the overall view; depth-first leaves low risks untested.
- 3: a. 2,500 - (300 + 150) = 2,050.
- 4: b. Working conditions are hygiene factors; the others are motivators.
- 5: b. A failed confirmation test must not close the report.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- TM-1.2.7: Try it: Monitoring, with light planning: signals are weekly releases and a reshuffled scope, so short feedback loops matter more than a long plan. Now alone: Control: the signals are a late supplier and an unreliable environment; a control action is to postpone the start of test execution until a readiness check on the environment is passed.
- TM-1.3.4: Try it: A gets 6 and B gets 5, which is 11; C and D get none, so the residual risk is C (9) and D (4). Now alone: Breadth-first: one test for each of the five risks (5), then the remaining three tests go to the highest risks, 20 and 15 and 12, so the plan is 2, 2, 2, 1, 1. Residual risk: the untested part of every risk, reported with the largest share on the level 20 and 15 risks.
- TM-1.4.2: Try it: Domain/organisation: audit evidence leads to documented plans and traceable results; project type and size: one developer and a quarterly release lead to few levels and manual regression with a checklist. Now alone: Approach: model-based tests from the state diagrams, risk-based prioritisation, simulator for hardware. Pairs: regulation leads to documented evidence; state diagrams lead to model-based design; the simulator leads to earlier integration testing; distribution leads to written, unambiguous test procedures.
- TM-1.4.3: Try it: Example: by the end of the third sprint raise the share of automated regression tests from 200 of 600 (33%) to 300 of 600 (50%), owned by the test lead, using the sprint capacity already agreed. Measurable: 50%; Timely: third sprint; Specific: regression tests; Achievable: 100 tests in three sprints; Relevant: faster release feedback. Now alone: Example set: at least 98% of planned tests executed (Measurable); no open defect of severity critical and at most three of severity high (Specific, Measurable); all risk items of level 15 or above covered by passing tests by the release date (Relevant, Timely). Any equivalent measurable and dated criteria are accepted.
- TM-1.5.4: Try it: Introduction: no blame, focus on escapes. Collect: defect list by type and by level of detection. Derive: root cause analysis for the three types. Decide: two actions with an owner and a metric each. Close: review the meeting and set the date to review the actions. Now alone: Order: introduction, collect data, derive improvements, decide actions, close. Opening: restate the safe atmosphere and start by reviewing why the previous actions failed. Actions must each have an owner and a metric, for example owner the test lead with metric the share of earlier actions done.
- TM-1.6.3: Try it: Cost = 10,000 + 2 x 3,000 = 16,000; benefit = 25 x 24 x 40 = 24,000; ROI = (24,000 - 16,000) / 16,000 = 50%. Now alone: Cost = 30,000 + 3 x 12,000 = 66,000; benefit = 900 x 50 = 45,000; ROI = (45,000 - 66,000) / 66,000 = -31.8%, so not on these numbers. A pilot measuring the real hours saved per month would change the decision if it showed more than 1,320 hours over the horizon.
- TM-2.1.3: Try it: Executed 60%, passed 54% of the plan, blocked 10%, not run 30%. Sentence: only 60% of the plan has run and 40% is blocked or not run, so the 90% pass rate on executed tests does not support a release decision yet. Now alone: Facts: 85% executed, 75% passed of the plan, 10% failed, 5% blocked, 10% not run. Risk meaning: two of the five highest risks have failing tests, so the residual risk is concentrated where it hurts. Recommendation: fix and retest those two, unblock the rest, and decide on release after the retest, not before.
- TM-2.2.3: Try it: Metric-based (ratios or extrapolation from the six releases). Deciding criteria: data availability (history exists) and expert availability (experts are leaving). Now alone: Wideband Delphi (sequential model, high complexity, experts available), possibly with the three-point estimate for the range. Criteria: complexity, no history, expert availability, error range wanted. E = (12 + 72 + 36) / 6 = 20; SD = (36 - 12) / 6 = 4; 20 +/- 4 person-days.
- TM-2.3.1: Try it: RESOLVED to RE-OPENED (or back to IN PROGRESS in some workflows); the tester acts; the report carries the retest result, the build, and the steps showing the failure persists. Now alone: A REJECTED transition from OPEN by the developer or analyst with the reason duplicate and a reference to the original; the tester acknowledges and closes it. Rules respected: duplicates are shown as a rejection reason, and there is one terminal state with a reason for closure.
- TM-2.3.5: Try it: Missing: reproduction steps, severity and priority (and a title that names the failure). Extra, for example: resolution (component, environment) and process capability (phase introduced). Now alone: Mandatory: title (export drops the last row at exactly 100 rows), steps (create 100 rows, export, count rows), severity high (data loss), priority high. Extra: resolution (component export, release), project status (workaround: add an empty row), product quality (defect type boundary, characteristic functional correctness).
- TM-3.1.2: Try it: Examples: communication in refinement (social), self-management in short iterations (personal), test automation (professional), analysing changing requirements (methodological). Now alone: Gaps: API automation (needed high; only Dana has it, so Eli and Fadi are the gap): Dana mentors Eli and Fadi; security basics (needed medium; all below 3): a short course for all three; refinement communication (needed high; Dana 2 and Fadi 1 are below): coaching for Dana and Fadi, pair with Eli.
- TM-3.2.2: Try it: Average savings = 2,500 - (300 + 150) = 2,050; added value = 2,050 x 80 - 100 = 163,900. Now alone: Total = 250 + 400 x 150 + 100 x 150 + 3,000 x 6 = 250 + 60,000 + 15,000 + 18,000 = 93,250. Without testing: 156 x 3,000 = 468,000. Added value = 468,000 - 93,250 = 374,750.

## 10. Sources
1. ISTQB, Certified Tester Advanced Level Test Management (CTAL-TM) v3.0 page — https://istqb.org/certifications/certified-tester-advanced-level-test-management-ctal-tm-v3-0/ — retrieved 2026-10-16 — supports [KB#48] [KB#53] [KB#55] [KB#57] [KB#59] [KB#75].
2. ISTQB, CTAL-TM v3.0 Syllabus (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3445 — retrieved 2026-10-16 — supports [KB#50] [KB#62] [KB#73] [KB#77] [KB#79] [KB#82] [KB#84] and the 48 objective entries of section 3; also the source of all teaching content in section 4.
3. ISTQB, Exam Structures and Rules v1.2 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3829 — retrieved 2026-10-16 — supports [KB#61].
4. ISTQB, Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1890] [KB#1891] [KB#1892].
5. ISTQB, CTAL-TM Sample Exam A questions v1.3.3 and answers v1.3.3, Sample Exam B questions v1.1 and answers v1.1 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3449 — retrieved 2026-10-16 — listed on the official page [KB#75].

## Recall sheet
Closed-book prompts, one per objective. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Managing the Test Activities** [KB#63]

- a) List the tasks of test planning. [obj: TM-1.1.1] [KB#1732]
- b) Name three control actions. [obj: TM-1.1.2] [KB#1733]
- c) What happens at test completion? [obj: TM-1.1.3] [KB#1734]
- d) Who wants what from testing: name three stakeholder groups and their interest. [obj: TM-1.2.1] [KB#1735]
- e) Name the four quadrants of the stakeholder matrix and the action for each. [obj: TM-1.2.2] [KB#1736]
- f) What does test management do in a hybrid model? [obj: TM-1.2.3] [KB#1737]
- g) Contrast reporting in a sequential and an iterative lifecycle. [obj: TM-1.2.4] [KB#1738]
- h) Name two things test management does per test level. [obj: TM-1.2.5] [KB#1739]
- i) What does test management add for non-functional testing? [obj: TM-1.2.6] [KB#1740]
- j) How do you decide the emphasis between planning, monitoring and control? [obj: TM-1.2.7] [KB#1741]
- k) Name the parts of the risk management process. [obj: TM-1.3.1] [KB#1742]
- l) Name four risk identification techniques. [obj: TM-1.3.2] [KB#1743]
- m) What two factors give the risk level, and name two factors raising each. [obj: TM-1.3.3] [KB#1744]
- n) When do you choose depth-first and when breadth-first? [obj: TM-1.3.4] [KB#1745]
- o) Give one heavyweight and one lightweight risk technique. [obj: TM-1.3.5] [KB#1853]
- p) Name two difficulties of risk-based testing and the remedy. [obj: TM-1.3.6] [KB#1854]
- q) Define test strategy and test approach. [obj: TM-1.4.1] [KB#1746]
- r) Name four factors for choosing the approach. [obj: TM-1.4.2] [KB#1747]
- s) Expand S.M.A.R.T. [obj: TM-1.4.3] [KB#1748]
- t) Expand IDEAL. [obj: TM-1.5.1] [KB#1749]
- u) Name the two reference models of model-based improvement. [obj: TM-1.5.2] [KB#1750]
- v) Order the steps of GQM. [obj: TM-1.5.3] [KB#1751]
- w) List the steps of a retrospective. [obj: TM-1.5.4] [KB#1752]
- x) Name three good practices when introducing a tool. [obj: TM-1.6.1] [KB#1753]
- y) Name two factors deciding commercial against open-source tools. [obj: TM-1.6.2] [KB#1754]
- z) Give the formula for return on investment and one non-recurring and one recurring cost. [obj: TM-1.6.3] [KB#1755]
- aa) Name the stages of the tool lifecycle. [obj: TM-1.6.4] [KB#1756]
- ab) Which tool gives coverage of requirements? [obj: TM-1.6.5] [KB#1757]

**Chapter 2: Managing the Product** [KB#64]

- a) Name the three metric categories. [obj: TM-2.1.1] [KB#1758]
- b) Name a metric used in monitoring and control but not at completion. [obj: TM-2.1.2] [KB#1759]
- c) What three things does a decision-oriented report contain? [obj: TM-2.1.3] [KB#1760]
- d) Name the factor groups that influence a test estimate. [obj: TM-2.2.1] [KB#1761]
- e) Give an example of a factor that raises the estimate and why. [obj: TM-2.2.2] [KB#1762]
- f) Two families of estimation techniques and an example of each. [obj: TM-2.2.3] [KB#1763]
- g) Name the states of the simple defect workflow. [obj: TM-2.3.1] [KB#1764]
- h) Who decides in a triage meeting and what? [obj: TM-2.3.2] [KB#1765]
- i) When does an Agile team write a defect report? [obj: TM-2.3.3] [KB#1766]
- j) Name a challenge of defect management in hybrid projects. [obj: TM-2.3.4] [KB#1767]
- k) Name the mandatory fields of a defect report. [obj: TM-2.3.5] [KB#1768]
- l) What do re-opened defects and duplicates tell you? [obj: TM-2.3.6] [KB#1769]

**Chapter 3: Managing the Team** [KB#66]

- a) Name the four areas of competence. [obj: TM-3.1.1] [KB#1770]
- b) Which skill does test design need? [obj: TM-3.1.2] [KB#1771]
- c) Name two ways to assess skills. [obj: TM-3.1.3] [KB#1772]
- d) Which kind of competence needs coaching, not training? [obj: TM-3.1.4] [KB#1773]
- e) Name the phases of the Tuckman model. [obj: TM-3.1.5] [KB#1774]
- f) Give two motivators and two hygiene factors. [obj: TM-3.1.6] [KB#1775]
- g) Name the four categories of the cost of quality. [obj: TM-3.2.1] [KB#1776]
- h) Give the formula for the average savings per defect. [obj: TM-3.2.2] [KB#1777]

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#63]

a) understand the context and organise; identify and analyse product risks; identify risk treatment; define the approach, estimate and allocate resources; establish the plan, which all stakeholders accept; b) implement control directives; manage deviations; treat new and changed risks; establish readiness to begin testing; approve completion against the exit criteria; c) completion report approved; testware archived and handed over with known defects; environment cleaned and restored; lessons learned in a retrospective; d) developers want precise defect information; project managers and product owners want release evidence; operations wants a supportable product; customers want software that does their job; e) promoters: collaborate; latents: keep satisfied; defenders: keep informed; apathetics: update at milestones; f) evaluates the ability to switch, strengthens collaboration, coordinates across teams (scrum of scrums for testers), tracks work within sprints; g) sequential: milestone-based; iterative: continuous, real-time dashboards, velocity, burndown; h) sets scope and completion criteria; coordinates the integration sequence; keeps system and acceptance strategies aligned; manages acceptance logistics and sign-off; i) benchmarks and verification of compliance; j) read the signals in the context (stable scope and fixed date: planning; changing priorities: monitoring; immovable date with many suppliers: control) and justify; k) risk analysis (identification, assessment) and risk control (monitoring, mitigation); l) expert interviews; independent assessments; retrospectives; risk workshops; brainstorming; checklists; past experience; m) likelihood and impact; likelihood: complexity, time pressure; impact: criticality, no workaround; n) depth-first when the highest risks must be mitigated first; breadth-first when stakeholders want an overall view early; switch to breadth-first as time runs short; o) heavyweight: FMEA or fault tree analysis; lightweight: PRAM, PRISMA or SST; p) hard to assess the level: use history and opinion; key risks missed: involve and train the right people; the same risks each project: mitigate only what matters; q) the strategy says how testing meets the objectives; the approach is the chosen combination of levels, types, techniques and practices; r) domain and regulation; organisational and project goals; resources; lifecycle; interfaces; test data availability; s) Specific, Measurable, Achievable, Relevant, Timely; t) Initiating, Diagnosing, Establishing, Acting, Learning; u) TMMi and TPI NEXT; v) goal, then questions, then metrics that answer them; w) introduction; collect data; derive improvements; decide actions; close; x) check compatibility; evaluate against objective requirements; plan training; proof of concept; pilot; define ownership; y) regulations and security; financial aspects; stakeholder requirements; existing tool landscape; z) ROI = (benefit - cost) / cost; non-recurring: evaluation, purchase, first training; recurring: licences, maintenance; aa) acquisition, support and maintenance, evolution, retirement; ab) a requirements tool

**Chapter 2** [KB#64]

a) project, product, process; b) code coverage; actual against planned estimate; accumulated resolved against accumulated defects; actual against planned cost; c) facts, their risk meaning, a recommendation; d) product, development process, people, test results, context; e) a poor test basis raises analysis effort; a high defect rate raises rework and retest; f) metric-based: ratios, extrapolation; expert-based: Wideband Delphi, planning poker, three-point; g) OPEN, IN PROGRESS, RESOLVED, CLOSED, plus REJECTED leading to CLOSED; h) the defect management committee decides to fix, reject or defer; i) when the defect blocks the sprint, cannot be fixed in the iteration, needs another team or a supplier, or a report is requested; j) aligning tools and attributes; prioritisation; aligned transparent plans; k) title, detailed description with reproduction steps, severity, priority; l) re-opened: weak debugging; duplicates and rejections: weak report quality

**Chapter 3** [KB#66]

a) professional, methodological, social, personal; b) knowledge of test techniques; c) a skills matrix; demonstrating tasks; team-role models such as Belbin; d) social and personal competence; e) Forming, Storming, Norming, Performing, Adjourning; f) motivators: recognition, autonomy, challenging tasks, advancement; hygiene: pay, working conditions, security, relationships; g) prevention, appraisal, internal failure, external failure; h) external failure cost - (appraisal cost + internal failure cost)
