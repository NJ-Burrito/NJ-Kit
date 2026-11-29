# Certified Tester Expert Level Test Management — Strategic Test Management (CTEL-TM-SM), syllabus 2011

> **Status:** the ISTQB page lists the syllabus, the sample exams and the Exam Structure and Rules v2.32 among its Download Materials [KB#510]; the syllabus is Version 2011, formally released on 1 November 2011 [KB#454]. A scripted text search of the fetched page and documents for retired, withdrawn, sunset, deprecated, replaced and superseded found nothing (a search, not a verified entry), so “current” is **not confirmed** beyond that. This is the first of three parts of the Expert Level Test Management certification (CTEL-TM); the other two parts are CTEL-TM-OTM and CTEL-TM-MTT, and all three must be achieved for full CTEL-TM certification [KB#448].
> **Level:** Expert   ·   **Last checked:** 2026-10-16
> **Name check:** the name Nader gave matches the ISTQB product “Certified Tester Expert Level Test Management Strategic Test Management (CTEL-TM-SM)”; the page’s own content header misspells “Management” as “Managment”, which is a typo in the source and not a different product [KB#446].

> **By the end you can**
> - state the exam facts: 14 multiple-choice questions in 45 minutes (35 points), then two of three essays; pass at 88 of 135 points [KB#459] [KB#461] [KB#464]
> - discuss quality goals and define a test team’s mission, then define, evaluate and improve objectives, priorities and goals (K4, K6)
> - define effectiveness, efficiency and satisfaction metrics for the test process and for a test policy (K3, K6)
> - choose a strategy mix for a situation, explain why a strategy failed and create a test strategy document (K4, K6)
> - evaluate and improve policy and strategy for a company, an organization or a team (K6)
> - merge strategies with a third party, and analyse and plan the use of multi-use tools (K2, K4, K6)
> - place testing within quality management and across life cycle models, including agile and partial life cycle projects (K4, K2, K6)

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name / code / version / date | CTEL-TM-SM; syllabus “Certified Tester Expert Level Syllabus: Test Management (Managing Testing, Testers, and Test Stakeholders)”, Version 2011, formally released by the ISTQB General Assembly on 1 November 2011 (release line 1.11.2011); the ISTQB page lists the download as “CTEL-TM Syllabus v1.0 2011” | [KB#454] [KB#456] [KB#457] |
| Prerequisite | the Foundation Level (CTFL) and Advanced Level Test Manager (CTAL-TM) certificates and a pass in the Expert Level exam; at least 5 years of practical testing experience and at least 2 years of industry experience in the specific Expert Level topic | [KB#452] |
| Exam: multiple choice | 14 questions, 45 minutes, exactly 35 points | [KB#459] |
| Exam: essays | 2 out of 3 essays, 90 minutes, exactly 100 points (50 per essay), each nominally 45 minutes | [KB#461] |
| Exam: total and pass mark | 135 minutes and exactly 135 points; 88 points to pass; 65% or above overall | [KB#463] [KB#464] |
| Extra time | 25% for non-native speakers, listed as 34 minutes | [KB#466] |
| Training time | the whole syllabus is allotted 3120 minutes of course teaching plus 1050 minutes of workplace exercises, 4170 minutes in all; chapter 2 is 555 minutes | [KB#491] [KB#477] |
| Learning objectives examined | 16 in total: 3 at K2, 1 at K3, 5 at K4 and 7 at K6 (counted from the objective entries in section 3) [calc] | [calc] |
| Business outcomes | the exam document names TM 2, TM 3 and TM 6 for the Part 1 essays; the ISTQB page lists ten outcomes unnumbered, and how the codes map to them is not confirmed | [KB#500] [KB#643] |
| Certificate validity | 7 years; after the first 5 years extension for another 7 years, without a limit on the number of extensions, by re-taking the exam or by at least 200 Certification Extension Credits from at least two activity categories | [KB#450] [KB#505] [KB#506] [KB#507] |

Part 1 draws on chapters 2, 4 (one objective), 5 (the multi-use tool objectives), 6 (one objective), 8 and 9 (one objective) [KB#493] [KB#495]; the whole-chapter minutes of those six chapters are 2745 [calc]. Two numbers to hold: **14 questions** and **7 essay-only objectives** [KB#459] [KB#497].

## 2. Who it is for, and how to study this page
This part is for the test leader who is accountable for *why and how the organization tests*, not for one project’s schedule: the test mission, the policy, the strategy and the goals, and the measures that show whether they work. Its tools are useful at once: a strategy comparison you can bring to a planning meeting, a metric set that does not backfire, and a checklist for taking over a messy outsourced or maintenance project. For a fresh QA engineer it is a stretch certification, so read it as a map of why your team tests the way it does.

How to study this page:

1. Read the At a glance box and the Syllabus map once. Note which objectives are examined only in essays: they are the K6 ones.
2. Work through the Core concepts chapter by chapter. Every objective has its own heading with its id, so a bank item can point at it, and its first line cites the verified syllabus entry. The text after it is our explanation, not the syllabus wording.
3. For each applied objective (K3 and above) do the three blocks in order: read the Worked example, finish the Try it, then do the Now alone with the answer covered. The answers are in the Answer key of the Exam preparation section.
4. Sit the multiple-choice items of the practice bank (practice/ctel-tm-sm.md) against the clock, then write the three essays under time. The key and the rubrics are apart in practice/ctel-tm-sm.key.md.
5. Finish with the Recall sheet at the end of this page, closed-book. The study calendar in section 9 says when.

## 3. Syllabus map
The objective ids carry a part prefix (MTT-, OTM- or SM-) that is this book’s, not ISTQB’s; the syllabus numbers and K-levels after it are the syllabus’s. The syllabus is one document shared by the three TM parts. Part 1 draws its learning objectives (LOs) from chapter 2 and from single sections of chapters 4, 5, 6 and 9, and from chapter 8. Every objective of this part, with its level and the verified entry that states it (the other objectives of those chapters are examined in Part 2):

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| SM-2.2.1 | K4 | Discuss quality goals and define a test team’s mission | [KB#1137] |
| SM-2.2.2 | K6 | Define, describe and evaluate test objectives, priorities and goals with long-term effects | [KB#1138] |
| SM-2.2.3 | K3 | Define effectiveness, efficiency and satisfaction metrics for the test process | [KB#1139] |
| SM-2.3.1 | K4 | Analyze a situation and determine which strategies or blends will succeed | [KB#1140] |
| SM-2.3.2 | K4 | Analyze why a test strategy failed | [KB#1141] |
| SM-2.3.3 | K6 | Create a test strategy document | [KB#1142] |
| SM-2.4.1 | K6 | Define, evaluate and improve test policy and strategy | [KB#1143] |
| SM-4.6.1 | K2 | Summarize what to consider when merging test strategies with a third party | [KB#1144] |
| SM-5.7.1 | K2 | Define issues to consider with multi-use tools | [KB#1145] |
| SM-5.7.2 | K4 | Analyze a proposed change to a multi-use tool and its impact | [KB#1146] |
| SM-5.7.3 | K6 | Create a rollout plan for a new multi-use tool across its life cycle | [KB#1147] |
| SM-6.4.1 | K4 | Define how testing fits into an organization’s quality management programme | [KB#1148] |
| SM-8.2.1 | K6 | Evaluate and report advantages and disadvantages of each life cycle model | [KB#1149] |
| SM-8.2.2 | K2 | Describe agile concepts that influence the testing approach | [KB#1150] |
| SM-8.3.1 | K6 | Compare partial life cycle project types with pure development projects | [KB#1151] |
| SM-9.3.1 | K6 | Define, evaluate and report effectiveness, efficiency and satisfaction metrics for a test policy | [KB#1152] |

| Chapter | Minutes | Source |
|---|---|---|
| 2 Test Missions, Policies, Strategies and Goals | 555 | [KB#477] |
| 4 Managing External Relationships (one objective examined here) | 330 | [KB#480] |
| 5 Managing Across the Organization (the multi-use tool objectives only) | 780 | [KB#482] |
| 6 Project Management Essentials (one objective examined here) | 615 | [KB#484] |
| 8 Testing Considerations for Domain and Project Factors (three objectives examined here) | 270 | [KB#488] |
| 9 Evaluating Effectiveness and Efficiency (one objective examined here) | 195 | [KB#489] |

The six chapters together are 2745 minutes [calc]. Minutes are whole-chapter allocations; the syllabus gives no per-part total.

Where each objective is examined. Multiple choice may test only K2, K3 and K4 objectives; K5 and K6 objectives can be examined only in the essay component [KB#468]. The multiple-choice half has 14 questions [KB#459]: 13 mandatory ones with the counts below [KB#493], plus one question from either 4.6.1 or 5.7.1, the examiner picking one of the two [KB#495]. The essay half draws on the objectives marked below [KB#497].

| Objective | Multiple choice | Essay | Source |
|---|---|---|---|
| SM-2.2.1 | mandatory, 2 questions | no | [KB#493] |
| SM-2.2.2 | not examined (K6) | yes, high priority | [KB#497] [KB#502] |
| SM-2.2.3 | mandatory, 2 questions | no | [KB#493] |
| SM-2.3.1 | mandatory, 2 questions | no | [KB#493] |
| SM-2.3.2 | mandatory, 2 questions | no | [KB#493] |
| SM-2.3.3 | not examined (K6) | yes, high priority | [KB#497] [KB#502] |
| SM-2.4.1 | not examined (K6) | yes, high priority | [KB#497] [KB#502] |
| SM-4.6.1 | selectable, one of two | no | [KB#495] |
| SM-5.7.1 | selectable, one of two | no | [KB#495] |
| SM-5.7.2 | mandatory, 1 question | no | [KB#493] |
| SM-5.7.3 | not examined (K6) | yes | [KB#497] |
| SM-6.4.1 | mandatory, 2 questions | no | [KB#493] |
| SM-8.2.1 | not examined (K6) | yes | [KB#497] |
| SM-8.2.2 | mandatory, 2 questions | no | [KB#493] |
| SM-8.3.1 | not examined (K6) | yes | [KB#497] |
| SM-9.3.1 | not examined (K6) | yes | [KB#497] |

The two selectable objectives are 4.6.1 and 5.7.1: exactly one of them is examined, the examiner chooses, so be ready for both [KB#495]. The three essays are scenario-based, each covers at least 2 business outcomes, two are answered, and no credit is given for a third [KB#471] [KB#473]. The business outcomes TM 2, TM 3 and TM 6 must be covered across the set of three essays [KB#500]; the objectives 2.2.2, 2.3.3 and 2.4.1 are recommended in the essays as high priority [KB#502]. How the TM codes map to the unnumbered list of ten outcomes on the ISTQB page is **not confirmed**. The page’s content list also names “Verifying Quality” (entrance and exit criteria for third-party work), but the exam document places that objective in Part 2.

## 4. Core concepts, explained
Each objective has its own heading with its id and level, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording. Each chapter opens with an often-confused table: the exam swaps these pairs on purpose, so learn each pair side by side. The applied objectives (K3 and above) carry a Worked example, a Try it and a Now alone block, in that order; their answers are in the Answer key of section 9. All figures in the blocks are illustrative data.

**Chapter 2: Test Missions, Policies, Strategies and Goals (555 minutes) [KB#477]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Mission / policy / strategy | The mission is the why (what testing is for), the policy states the destination and the objectives (the what), the strategy is the map (the how). |
| Strategy / test approach | The strategy is the organization’s means of implementing the policy; a test approach is that strategy as implemented for one project. |
| Effectiveness / efficiency / satisfaction | Effectiveness asks whether the right things were found, efficiency whether it was done economically, satisfaction whether stakeholders were helped. |
| Objective / goal | An objective says what is wanted; a goal is the target value of a metric for it. |
| Practical / complete / consistent | Practical: it can be implemented at every level; complete: it addresses the important elements; consistent: internally and with project and organization imperatives. |
| Analytical / reactive strategy | Analytical strategies derive tests from a test basis or from risk analysis; reactive strategies design tests once the test object arrives. |
| Methodical / process-compliant strategy | A methodical strategy uses a fixed set of conditions such as a checklist; a process-compliant strategy follows a process defined by others. |

### SM-2.2.1 Discuss quality goals and define a test team’s mission (K4) {#SM-2.2.1}
Syllabus objective [KB#1137].

Testing by itself has no business value; it gets value when it connects to something a key stakeholder values. The Test Manager evaluates that connection and defines a mission and goals related to stakeholder objectives. Typical objectives are to find defects that matter to customers with enough information to fix them, to manage quality risks by running important tests first, to align procedures and quality gates with other stakeholders, to provide information on quality and readiness, and to find less critical defects and workarounds for the help desk. Context shapes the mission: deadlines, life cycle, budget and business priority all limit what is achievable.

*Worked example.* Stakeholder: the product director of a retail mobile app that ships every two weeks. Quality goal: customer-visible quality with no surprises at release.
- Mission: “Provide the product director with timely, trustworthy information about customer-visible quality and release readiness, at a cost that fits two-week releases.”
- Objective 1: find defects that would hurt customers before release
- Objective 2: report readiness at every release decision
- Constraints named: a 2-week cycle limits regression depth, so the mission is achieved through risk-ordered testing and automation.

*Try it.* An insurer’s quality goal is “settle claims correctly within 3 days”. Write a one-sentence mission for its test team and name two constraints.

*Now alone.* A health-app start-up with one tester and a 6-week runway wants a test mission. Write it, two objectives and the main constraint.

### SM-2.2.2 Define, describe and evaluate test objectives, priorities and goals with long-term effects (K6) {#SM-2.2.2}
Syllabus objective [KB#1138].

Every objective of the test organization should carry metrics for effectiveness, efficiency or stakeholder satisfaction, with targets (goals). At the K6 level you also judge what each objective does over time to the software, to quality and to the dependencies: organizational, economic and technical. A goal met by a method that damages another objective, for example delaying every release to reach a detection target, is a conflict you must name and balance.

*Worked example.* Policy objective: Defect Detection Percentage (DDP) of at least 90 percent; another objective: release every 2 weeks (10 working days).
- Check the goal: a full manual regression needs 6 working days, leaving 4 days for new features; the two objectives conflict
- Long-term effects: software (fewer escapes), quality (higher confidence), dependencies: organizational (an automation group is needed), economic (tools about 40000 a year), technical (environment capacity)
- Evaluation and proposal: automate regression to 1 day, so DDP 90 percent and the 10-day cycle both hold; review after 3 releases.

*Try it.* A goal is “zero severity 1 escapes”. Name one long-term side effect on schedule and one on the team, and propose a balanced goal.

*Now alone.* Evaluate the goal “automate 100 percent of regression tests within a year” for a team with 3 testers and a changing product.

### SM-2.2.3 Define effectiveness, efficiency and satisfaction metrics for the test process (K3) {#SM-2.2.3}
Syllabus objective [KB#1139].

Metrics come in three families. Effectiveness shows whether the right things were done, for example that the test cases cover the most important quality risks. Efficiency shows economy, for example that automation reduces regression effort. Satisfaction shows how stakeholders perceive the help, for example that the project team finds the results helped steer the project. Name an opportunity for improvement for each metric you define. One working rule (ours, so that the tasters and the bank agree) settles the borderline cases: whether the information was sufficient for a stated need, for example in a survey on sufficiency, is effectiveness; how helpful stakeholders feel the results were is satisfaction.

*Worked example.* Objective: find defects that would hurt customers before release.
- Effectiveness: critical defects escaping to production at most 1 per quarter; DDP at least 90 percent
- Efficiency: cost per defect found in test at most 25 percent of the cost per production defect
- Satisfaction: developers rate how helpful the defect reports were for fixing at 4.0 of 5 or better
- Improvement opportunity: if satisfaction is low, add a defect report template.

*Try it.* Objective: tell the team whether the release is ready. Define one metric for each family.

*Now alone.* Objective: keep regression risk low in a weekly-release product. Define a metric for each family and one improvement opportunity.

### SM-2.3.1 Analyze a situation and determine which strategies or blends will succeed (K4) {#SM-2.3.1}
Syllabus objective [KB#1140].

The strategy is how the organization implements its policy; the project’s approach is that strategy applied. The syllabus describes seven families, and a mix is normal. Compare them on the test basis, benefits, success factors and risks.

| Strategy | How conditions are chosen | Success factors | Main risks |
|---|---|---|---|
| Analytical (requirements- or risk-based) | analyse the test basis or the stakeholder risks | basis documents or stakeholder input available early | unmanaged document change; poor documents; unengaged stakeholders |
| Model-based | a model of the environment, inputs and behaviour | an accurate model and tools to automate execution | insufficient data; wrong tools; bias to positive paths |
| Methodical | a fixed predetermined set of conditions such as a checklist | current checklists and a stable test object | an outdated basis causes coverage gaps |
| Process- or standard-compliant | follow a process defined by others | the standard fits the problem | misapplying the standard |
| Reactive (exploratory, attacks) | tests designed once the test item arrives | highly skilled, experienced testers with domain knowledge | hard to track coverage and oracles |
| Consultative | stakeholders tell the team what to cover | consulted people know what to test | conflicting priorities; wrong people consulted |
| Regression-averse / automation | extensive automation at one or more levels | maintainable automation at the right levels | missing skills; tests that resist automation |

*Worked example.* Situation: a bank’s new loan-origination system, regulated, 14 integrated services, requirements available but changing, a small team of experienced testers, a hard regulatory date.
- Choose analytical (risk-based plus requirements-based): fits the evidence the regulator needs and the available documents
- Add regression-averse automation at the API level for the integration surface, and a reactive component (exploratory sessions) to cover the gaps from changing documents
- Reject model-based (no usage data for a new system) and a purely consultative approach (many stakeholders with conflicting priorities)
- Risk to watch: unmanaged document change; require change notices and re-run the analysis on each baseline.

*Try it.* A start-up’s web shop has no written requirements, two experienced testers and a release every week. Choose a blend and name one risk.

*Now alone.* An aircraft-systems supplier must follow a standard and show traceability. Determine the strategies and justify them.

### SM-2.3.2 Analyze why a test strategy failed (K4) {#SM-2.3.2}
Syllabus objective [KB#1141].

Use the strategy families’ success factors and risks as a checklist. A failure usually shows one of: an outdated test basis, an unstable test object, missing skills, unmanaged change, wrong stakeholders, or a single strategy used alone where a blend was needed. Name the likely causes, not only the symptom, and propose a remedy that targets them.

*Worked example.* A methodical strategy has used the same 400-item checklist for 3 years on an e-commerce site. A new payment provider shipped with a severe defect that no checklist item mentioned.
- Cause 1: outdated test basis (the checklist was not updated for the new provider)
- Cause 2: unstable test object (the product changed while the conditions did not)
- Cause 3: no mix with a strategy that looks at change risk
- Remedy: add a risk-based layer triggered by change, review the checklist every quarter, and run a reactive session on every new integration.

*Try it.* A requirements-based strategy missed many defects after the business changed priorities in the middle of the project. Name two likely causes.

*Now alone.* An exploratory-only strategy found few defects after two experienced testers left and were replaced by juniors. Analyze the failure and propose a remedy.

### SM-2.3.3 Create a test strategy document (K6) {#SM-2.3.3}
Syllabus objective [KB#1142].

The document must contain the important elements, enable success factors and mitigate the causes of failure. Write it for the levels it covers: the same strategy rarely fits unit and acceptance testing. Keep it short enough to be used, and review it with development, product and the sponsor.

*Worked example.* Outline of a usable strategy document.
- Purpose and link to the policy: mission, objectives, owner, review date
- Product and stakeholder context: system, users, stakeholders and what each wants
- Strategy mix: which strategies at which test level and why (heavy automation at unit level, risk-based at system level), with their success factors
- Test levels and responsibilities: who tests what, entrance and exit criteria
- Risks and mitigation: strategy-specific risks, for example document change
- Metrics: effectiveness, efficiency and satisfaction metrics and goals
- Tools and environments, roles and training, and governance (review and deviations).

*Try it.* Write the first three sections (purpose, context, mix) for a payment-card issuer’s mobile wallet in 3 lines each.

*Now alone.* Create a one-page strategy document outline for a SaaS product with weekly releases, naming the mix by level, two metrics and one risk with mitigation.

### SM-2.4.1 Define, evaluate and improve test policy and strategy (K6) {#SM-2.4.1}
Syllabus objective [KB#1143].

Both documents must be practical (implementable at every level they cover), complete (they address the important elements) and consistent (internally and with project, process, product and organization imperatives). The ultimate measures are those derived from stakeholders’ objectives: effectiveness, efficiency and satisfaction. Blend and adjust until policy, test scope, company goals and the team align, and stay adaptive to new projects and reorganizations while keeping consistency across projects.

*Worked example.* One 40-page strategy serves all 12 teams.
- Practical? Two agile teams ignore it: no
- Complete? It has no metrics section: no
- Consistent? It demands full scripted test cases while the policy objective is “release every two weeks”: no
- Short-term improvement: a one-page tailoring guide for agile teams and a metrics section
- Long-term improvement: split into an organization-wide measurable policy and strategies per product family; review both after 2 releases using the satisfaction survey and the DDP trend.

*Try it.* A policy states “all products receive the same test depth”. Evaluate it for practicality, completeness and consistency in one line each.

*Now alone.* A strategy was written in 2019 for waterfall projects; the company now runs DevOps pipelines. Evaluate it and propose a short-term and a long-term improvement.

**Chapter 4: Managing External Relationships (330 minutes, one objective examined here) [KB#480]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Merging strategies / aligning approaches | Approaches need alignment, not uniformity: the results must meet the needs of the project’s test strategy, which has one owner. |
| Too little overlap / too much overlap | No defined overlap leaves gaps between parties; too much overlap wastes effort. |

### SM-4.6.1 Summarize what to consider when merging test strategies with a third party (K2) {#SM-4.6.1}
Syllabus objective [KB#1144].

Complications to resolve before the project starts are: merging defect-tracking tools, merging test-management tools, a unified automation strategy and tools, test levels and responsibilities, shared quality goals, understanding each party’s approach, entrance and exit criteria, a common glossary, common metrics and reporting frequency, security and confidentiality, and areas of responsibility and touch points. Reserve planning time in schedules and contracts. The strategy normally has one owner: the Test Manager of the organization procuring the services. A shared risk assessment process helps to unify it.

**Chapter 5: Managing Across the Organization (780 minutes, the multi-use tool objectives) [KB#482]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Multi-use tool / best-of-breed tool | A multi-use tool serves several functions with one data store; best-of-breed tools need integration effort. |
| Tool owner / tools group | The owner pays, maintains and decides for one tool; a tools group gives independent usage guidelines across tools. |
| Convert / retire | Conversion moves data on or off a tool while keeping integrity and service; retirement usually waits for a replacement and preserves archives. |

### SM-5.7.1 Define issues to consider with multi-use tools (K2) {#SM-5.7.1}
Syllabus objective [KB#1145].

A tool used by several functions, such as a defect tracker that also holds developer tasks and requirements, gives useful data only if each record carries identifiers that let each group be processed separately: a defect trend chart makes sense, a trend of developer tasks does not. Usage often grows undocumented, which hurts maintenance, updates, conversion and migration. Consider ownership, roles, integration points, change control, customization rules and support from purchase to retirement.

### SM-5.7.2 Analyze a proposed change to a multi-use tool and its impact (K4) {#SM-5.7.2}
Syllabus objective [KB#1146].

Every change to a shared tool needs an impact analysis across all groups that use it: fields and workflows, reports and dashboards that filter on them, imports and integrations, training, and service agreements with vendors. Recommend accept, adjust or reject, with the supporting actions.

*Worked example.* Proposal: engineering wants “Component” to be a mandatory field in the shared Jira project.
- Reports grouped by component improve
- Defects imported from the vendor’s tool have no component: import rules and a default value are needed
- Dashboards that filter “Component = empty” will break
- Training for 25 testers; the vendor integration SLA may need renegotiation
- Recommendation: accept with a migration script, a default value for imports, 2 weeks’ notice and an updated field guide.

*Try it.* A group asks to rename the status “Closed” to “Done” in a shared tracker. Name two groups or artefacts affected and a recommendation.

*Now alone.* The security team wants to restrict who can edit defects in the shared tracker. Analyze the impact and recommend.

### SM-5.7.3 Create a rollout plan for a new multi-use tool across its life cycle (K6) {#SM-5.7.3}
Syllabus objective [KB#1147].

Plan every phase of the tool life cycle: purchase and selection (a committee with all stakeholders, integration points, data types, ownership), update and support (change control, help desk, customization rules, backup and support SLAs), conversion (data integrity and continuity) and retirement (archives preserved and retrievable). Each phase has owners and exit checks.

*Worked example.* Introducing a new test management tool.
- Select: committee of test, development, BA, operations and procurement; a requirements list; a shortlist of 3; integration points with the defect tracker listed; exit check: selection record signed
- Pilot and integrate: integration with the tracker, roles defined, custom code ownership agreed; exit check: the pilot team completes one release cycle
- Roll out: training, migration of existing cases with data quality checks, severity and priority guidelines; exit check: 90 percent of active projects live
- Maintain: change approval, help-desk assignment, backup and restore SLA; exit check: first quarterly review held
- Convert and retire: a plan for the next conversion and an archive policy; exit check: archive retrieval tested.

*Try it.* Create the select and pilot phases of a rollout for a new requirements tool used by business analysts and testers: owners and exit checks.

*Now alone.* Create a full rollout plan for a shared automation dashboard: the five phases, one owner and one exit check each.

**Chapter 6: Project Management Essentials (615 minutes, one objective examined here) [KB#484]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Testing / quality assurance | Testing is one set of quality-related activities; quality management is wider, with reviews, verification, validation and process standardization. |
| Test policy / quality policy | A test policy covers testing; where the test team also acts as quality assurance, policy and strategy widen into a quality policy and strategy. |

### SM-6.4.1 Define how testing fits into an organization’s quality management programme (K4) {#SM-6.4.1}
Syllabus objective [KB#1148].

Testing is one part of a larger set of quality management activities (software quality assurance) that include reviews, verification and validation, process standardization and process maturity, and that apply to analysis, development and test deliverables. If the test team also acts as quality assurance, clarify with management which outcomes are expected and widen the policy and strategy accordingly. Where a separate quality assurance team exists, evaluate its processes, activities and metrics, find inconsistencies and resolve them with its manager. Quality management needs management buy-in.

*Worked example.* An organization has a separate SQA group and a test team.
- SQA owns process audits, reviews and standards; testing owns dynamic testing and test metrics
- Overlaps found: both collect defect data, with different severity schemes
- Resolution: one severity scheme, agreed with the SQA manager, and a one-page map showing which quality activity belongs to whom
- Management buy-in: the map is signed by the head of engineering.

*Try it.* Your test team is asked to also run code reviews and process audits. List what you clarify with management before accepting.

*Now alone.* An SQA team reports defect leakage with a different definition from yours. Define how you align testing with the quality programme.

**Chapter 8: Testing Considerations for Domain and Project Factors (270 minutes) [KB#488]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Waterfall / V-model | In both, testing is mostly when code is complete; the V-model plans early and reviews requirements during the earlier phases. |
| Iterative / agile | Iterative testing involves the first testable iteration with iteration-specific documents; agile testers are embedded from project initiation. |
| Integration project / maintenance project | An integration project assumes at least unit-tested incoming code of unknown quality; a maintenance project assumes little unit testing when processes are bypassed. |
| Quality coach / test organization advocate | In agile the Test Manager advocates testing activities, not the test organization. |

### SM-8.2.1 Evaluate and report advantages and disadvantages of each life cycle model (K6) {#SM-8.2.1}
Syllabus objective [KB#1149].

The life cycle determines the moment and level of involvement, the amount of documentation and the testing goals. In a sequential model testers are involved when code is complete; in the V-model they plan early and review requirements; in iterative models they join the first testable iteration with just-in-time planning; in agile they are embedded from initiation with light documentation and test automation. For a given situation list the advantages and disadvantages of each candidate and report both sides with a recommendation.

*Worked example.* Same product, regulated, two candidates.
- Agile: early feedback, integrated testers, low documentation; disadvantages: heavy regression load and thin traceability for the regulator
- V-model: traceability and early reviews; disadvantage: late dynamic feedback
- Recommendation: depends on the regulator’s documentation demand and the release cadence; with a regulator requiring full traceability and quarterly releases, choose the V-model with iterative test cycles, and report the loss of fast feedback.

*Try it.* Evaluate waterfall against iterative for a project with stable requirements and an external customer who signs off each phase. Give one advantage and one disadvantage of each.

*Now alone.* Evaluate agile and the V-model for a mobile app with weekly releases and no regulator, and report with a recommendation.

### SM-8.2.2 Describe agile concepts that influence the testing approach (K2) {#SM-8.2.2}
Syllabus objective [KB#1150].

Common agile concepts (Scrum, XP, Kanban, the Agile Manifesto principles): the whole team is responsible for quality; processes and tools are lightweight; test automation minimizes regression cost with developers helping to maintain it; a measurable definition of done that testers help write; good communication, light documentation and cross-training; testing throughout the iteration; early and frequent integration; continuous improvement. The Test Manager’s role may change into Scrum Master, Product Owner or an individual contributor, acting as a quality coach and an advocate for testing activities rather than for the test organization. Checklists and exploratory testing are used heavily.

### SM-8.3.1 Compare partial life cycle project types with pure development projects (K6) {#SM-8.3.1}
Syllabus objective [KB#1151].

Partial life cycle projects differ from pure development in the incoming quality, the available time and the documents. Integration (including COTS) projects get code assumed at least unit-tested, with reduced analysis and design time and unknown incoming quality; maintenance projects have emergency or scheduled releases and tempting extra fixes; hardware/software and embedded projects have complex configurations and prototype equipment; safety-critical projects need compliance, documentation and traceability. State clearly how each differs from a pure development project and what the test management response is.

*Worked example.* A 6-month maintenance release of an ERP add-on, with an emergency patch in month 3.
- Pure development would plan analysis, design and a full test cycle
- Here the plan is regression-first: run the automated regression suite (about 3 hours) on every build, choose targeted feature tests by impact analysis, treat the emergency patch as virtually untested
- Plan a 25 percent buffer in system test for that assumption and a scope freeze after month 4 to stop “convenient carrier” additions
- Differences stated: no involvement in requirements review, delivery in fixed windows, higher regression risk.

*Try it.* Compare an integration project (a commercial off-the-shelf package customized for a customer) with a pure development project in two points, and name one test management response.

*Now alone.* Compare a safety-critical project with a pure development project and give three differences and responses.

**Chapter 9: Evaluating Effectiveness and Efficiency (195 minutes, one objective examined here) [KB#489]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Process metric / policy-objective metric | Process metrics describe how the test process behaves (requirements covered, tests automated); policy-objective metrics describe whether a stated objective is met. |
| Metric / behaviour | People change behaviour to reach a metric, so unclear goals cause distortion; read metrics with the upstream processes in mind. |

### SM-9.3.1 Define, evaluate and report effectiveness, efficiency and satisfaction metrics for a test policy (K6) {#SM-9.3.1}
Syllabus objective [KB#1152].

Take each objective of the policy and give it metrics in the three families, with goals. Evaluate the measured values against the goals, explain the gaps (including upstream effects such as late requirement changes), and report the most important gap first. Two cautions: metrics change behaviour, and upstream processes influence them, so never read them in isolation.

*Worked example.* Policy objective: manage quality risk by testing in risk order.
- Effectiveness: 120 identified risks, 96 covered by executed tests, 96 / 120 = 80 percent (goal 90 percent); of 20 critical tests, 17 ran in the first 30 percent of execution time, 85 percent (goal 90 percent)
- Of 15 critical defects, 11 were found in the first 30 percent, 73 percent
- Efficiency: cost per risk item covered 240 (goal at most 250)
- Satisfaction: stakeholder perception survey 3.9 of 5 (goal 4.0)
- Evaluation: coverage is 10 points below goal, early critical tests 5 points below, cost within goal, survey just under
- Report: lead with the risk coverage gap, propose pulling 2 risk areas forward and one extra environment slot; flag the effect of late requirement changes and warn against reaching 90 percent by counting thin tests.

*Try it.* Objective: provide information on quality and readiness. Survey: 18 of 24 team members rate the reports timely. Reporting overhead is 7 percent of effort against a goal of 5 percent. Compute the satisfaction figure and evaluate.

*Now alone.* Objective: find less important defects and workarounds for the help desk. Define a metric in each family with a goal, and evaluate this result: help desk survey 3.2 of 5, cost of delivering information 4 percent of effort.

## 5. How it is done in practice — step by step
| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Interview stakeholders | the stakeholder list | a stakeholder map with what each values, what hurts and what good looks like in numbers | every key stakeholder has stated an objective |
| 2. Write or refresh the policy | the stakeholder map and the quality policy | a policy draft with mission, objectives, metrics and goals | the sponsor approved it and each objective has a metric and a target |
| 3. Choose the strategy mix | the product, risks, skills, documents and life cycle | a rationale page: which strategies are accepted or rejected and why | each of the seven families is explicitly accepted or rejected |
| 4. Write the strategy document | the rationale and the outline | a document tailored by test level | development, product and the sponsor reviewed it |
| 5. Check alignment | the document and two real projects | a gap list against practical, complete and consistent | every gap has an owner |
| 6. Handle third parties and tools | the contracts and the shared tools | a responsibility matrix and a tool charter | each external party and each shared tool has an owner, roles and change control |
| 7. Choose metrics | the policy objectives and last release’s data | a metrics sheet with definitions, baselines and caveats about behaviour | each objective has two or three metrics and a baseline |
| 8. Run, measure, report | the metrics sheet | a periodic dashboard in the audience’s language | the dashboard has been delivered on schedule and the side effects are noted |
| 9. Retrospect and revise | results of the last releases | a revision log of policy and strategy | the review took place and changes are recorded |

Tools that fit: Jira or Azure DevOps for the shared tracker and dashboards, a wiki for the policy and strategy documents, a spreadsheet for the metrics sheet and baselines, and a diagramming tool for the responsibility matrix.

## 6. Illustrative case study
*Worked example.* Illustrative scenario, not a real company. “Orchard Insurance” has 600 staff, 8 product teams, one outsourced test vendor for 2 legacy products and no organization-level test policy; each team runs a different approach. The CIO asks why testing “costs more every year yet production incidents have risen” and wants a policy and strategy she can defend to the board. The nine steps of section 5 are applied.
- Step one: the Test Manager interviews the CIO, the head of claims and the support director
- Step two: four objectives with metrics and goals (DDP of at least 90 percent, critical escapes at most 2 per quarter, reporting overhead at most 5 percent of effort, stakeholder satisfaction at least 4 of 5)
- Step three: risk-based plus requirements-based for core claims, automation at API level, exploratory sessions for new features; the vendor-tested legacy products move to a methodical strategy with a quarterly checklist review
- Step four: one strategy document tailored by test level
- Step five: the document is checked against 2 real projects and the gaps are closed
- Step six: one defect tool for all parties, a joint glossary, shared metrics, and the Orchard Test Manager as strategy owner; the shared tracker gets an owner and a change-approval process
- Step seven: a metrics sheet with baselines from the last release
- Step eight: a dashboard of the policy metrics with a note on side effects
- Step nine: review after 3 releases
- Outcome (illustrative figures): DDP rose from 78 percent to 91 percent, critical production escapes fell from 6 to 2 per quarter, reporting overhead fell from 9 percent to 5 percent and satisfaction rose from 3.1 to 4.0, while the test cost per release stayed flat
- Lesson: the board accepted the numbers because every metric hung from a stated objective.

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid it | Early warning sign |
|---|---|---|---|
| A policy with no measurable goals | Writing prose is easier than choosing targets | Every objective gets effectiveness, efficiency or satisfaction metrics with a target | Nobody can say whether the last release met the policy |
| One strategy for every project | Standardization pressure | Tailor strategy mixes by level and context; keep the policy common | Teams quietly ignore the strategy document |
| Relying on a single strategy | Familiarity with one approach | Use blends; add reactive or risk layers to methodical or consultative bases | Defects keep escaping in areas the main strategy does not look at |
| Metric distortion | People optimize what is measured | Plan the introduction of metrics, watch side effects, combine metrics | A metric improves while stakeholder satisfaction drops |
| Reading metrics without upstream context | Metrics look objective | Consider requirements, design and unit-test quality | DDP falls when requirements churn |
| Unclear third-party responsibilities | The contract was written without a test manager | Define levels, hand-offs, tools and strategy ownership up front | Gaps or duplicate testing at the boundary |
| A shared tool that grows undocumented | Each group adds fields and rules | Owner, change control, impact analysis and a tools group | Reports break after “small” configuration changes |
| One life cycle approach for partial projects | Maintenance or integration is treated like development | Assume nothing about incoming quality; smoke test first; regression-first plan | An emergency patch ships with no regression run |

## 8. Mentor notes for a fresh QA engineer
- **Learn first.** The policy, strategy and approach hierarchy and the three metric families (effectiveness, efficiency, satisfaction). Use them to label any metric you meet.
- **Practise this week.** Take your current team’s approach, name which of the seven strategy families it uses, and write down one risk for each from the table in the strategy objective.
- **A junior mistake.** Quoting a metric without its objective. “We run thousands of automated tests” means nothing until you say which risk they address and what they cost to maintain.
- **Show it at work.** Offer your lead a one-page “why we test this way”: mission, three metrics with goals and a risk list. It shows strategic thinking without needing a title.
- **Career fit.** The Expert Level assumes the Foundation and Advanced Test Manager certificates and years of experience; use it as a long-range target [KB#452].

## 9. Exam preparation
Format: 14 multiple-choice questions in 45 minutes (35 points) plus 2 of 3 scenario essays in 90 minutes (100 points); pass at 88 of 135 points [KB#459] [KB#461] [KB#463] [KB#464]. The 13 mandatory multiple-choice questions follow the counts in section 3 [KB#493] [KB#495]; K6 objectives appear only in the essays [KB#468] [KB#497].

**Study plan by chapter** (our suggestion, not an ISTQB figure; the weights follow the mandatory questions and the essay objectives, not the whole-chapter minutes). Chapter 2 gets 20 hours, chapters 4 and 5 together 8 hours, chapter 6 4 hours, chapter 8 9 hours and chapter 9 4 hours, 45 hours in all [calc].

**Spaced calendar, eight weeks** (our suggestion). Recall cells are 15 minutes each and are taken from the week’s hours: redo the closed-book prompts of a chapter one, three, seven and fourteen days after you first studied it. The study hours add up to 55 [calc] with the mock and essay weeks.

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 7 [calc] | chapter 2: mission, objectives, metrics | none yet | the Try it blocks |
| 2 | 7 [calc] | chapter 2: strategies, failures | week 1 prompts | the Try it blocks |
| 3 | 6 [calc] | chapter 2: strategy document, policy and strategy alignment | weeks 1 and 2 prompts | the Now alone blocks |
| 4 | 8 [calc] | chapters 4 and 5: third parties, multi-use tools | chapter 2, mixed | the Try it blocks |
| 5 | 8 [calc] | chapter 6 and chapter 9: quality management, metrics for the policy | chapters 2, 4 and 5 mixed | the Now alone blocks |
| 6 | 9 [calc] | chapter 8: life cycles, agile, partial life cycles | all prompts, weakest first | the Now alone blocks |
| 7 | 5 [calc] | none | the objectives in your error log | the multiple-choice items of the bank, timed |
| 8 | 5 [calc] | none | the objectives in your error log | three essays under time, then the official sample exam |

**Error log** (copy it, one row per wrong answer or missed rubric line):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ctel-tm-sm-__ | SM-_.__ | | |

**Ready when:** a fresh run of the 14 multiple-choice items scores at least 11 of 14 [calc] (78.6 percent; a count, because the points per item are not confirmed: 35 points over 14 items is 2.5 on average [calc]), each essay reaches at least 33 of its 50 rubric points [calc] (66 percent, near the 65 percent overall pass rule [KB#464]); then sit the official sample exam. A score on this bank is not a score on the exam.

**Traps in the wording.** “Create” and “define, evaluate and improve” (K6) need artefacts: a strategy outline, a metric table with goals, a judgement against practical, complete and consistent. “Analyze” (K4) asks for causes or fit, from the situation given. Ask which family a metric belongs to before you answer.

**Official sample exam.** ISTQB publishes “CTEL-TM Sample Exam A” version 1.0.1, listed on the ISTQB page as questions and answers: questions (https://istqb.org/?sdm_process_download=1&download_id=3718) and answers (https://istqb.org/?sdm_process_download=1&download_id=3720) [KB#503] [KB#504]. It is one Test Management paper linked from all three TM pages; whether it is specific to this first part is **not confirmed**. Use it as a timed rehearsal; we link it and never copy it.

**Practice.** The original bank in practice/ctel-tm-sm.md has the 14 multiple-choice items of Part 1 [KB#459] with the objective split of the exam table [KB#493] [KB#495], and 3 scenario essays with rubrics in practice/ctel-tm-sm.key.md.

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. A team found 90 defects in test and 10 more escaped to production. What is the Defect Detection Percentage? a) 80%   b) 90%   c) 10%   d) 100%

*Try it.* Taster 2. “Reporting overhead is at most 5% of test effort” is a metric of which family? a) Effectiveness   b) Efficiency   c) Satisfaction   d) None of these

*Try it.* Taster 3. A team has experienced testers and poor documents. Which strategy fits best? a) Methodical   b) Reactive   c) Process-compliant   d) Model-based

*Try it.* Taster 4. Which statement about a test policy and strategy is a test of consistency? a) It can be implemented at every level   b) It contains the important elements   c) It does not contradict the project and organization imperatives   d) It was approved by the CIO

*Try it.* Taster 5. A shared defect tracker gets a new mandatory field. Which analysis is required? a) None   b) Impact on all groups using the tool   c) Impact on testers only   d) Impact on the vendor only

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- taster 1: b. DDP = 90 / (90 + 10) = 90% [calc].
- taster 2: b. Overhead is an economy measure: efficiency.
- taster 3: b. A reactive strategy depends on skilled testers and works with poor documents.
- taster 4: c. Consistency means no contradiction internally or with project, process, product and organization imperatives.
- taster 5: b. A change to a multi-use tool needs an impact analysis across all the groups that use it.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- SM-2.2.1: Try it: For example: “Give claims management timely, trustworthy information on whether claims logic is correct and ready to release.” Constraints: a regulatory date and a fixed test budget. Now alone: Mission: give the founders quick, honest information about risks to patient data and core flows. Objectives: test the high-risk flows first; report readiness before each release. Constraint: one tester and limited time, so cover risk first and automate only what is stable.
- SM-2.2.2: Try it: Side effects: releases slip to find every last defect (schedule) and testers are blamed for any escape (team). Balanced goal: at most 1 severity 1 escape per quarter and DDP of at least 90 percent, with a release every 2 weeks. Now alone: It is not realistic; economic and technical effects: maintenance of unstable tests, lost exploratory time, dependency on a stable environment. Propose automating the stable high-risk 60 percent first and reviewing the target each quarter.
- SM-2.2.3: Try it: Effectiveness: 100 percent of go or no-go meetings use the test dashboard. Efficiency: reporting overhead at most 5 percent of test effort. Satisfaction: the product director rates “information was timely” at 4.5 of 5 or better. Now alone: Effectiveness: regressions found in production at most 2 per quarter. Efficiency: at least 80 percent of regression tests automated, reported weekly. Satisfaction: release managers rate regression confidence 4 of 5 or better. Opportunity: flaky tests cost time, so track and fix them.
- SM-2.3.1: Try it: Reactive (exploratory) with regression-averse automation for the stable core; consultative input from the product owner on priorities. Risk: hard to track coverage, so keep session charters and a risk list. Now alone: Process- or standard-compliant as the base, analytical (requirements-based and risk-based) for coverage and traceability, with automation for regression; reactive testing only as a supplement. Risk: misapplying the standard, so assign a standard owner.
- SM-2.3.2: Try it: Unmanaged document change (the basis was no longer current) and unengaged stakeholders (priorities changed without the test team’s analysis being updated). Now alone: Reactive testing depends on skilled, experienced testers with domain knowledge; the loss of skill removed the success factor. Remedy: add structure (charters, checklists, risk-based priorities), pair juniors with seniors and add an analytical layer.
- SM-2.3.3: Try it: Purpose: the strategy supports the policy of safe, fast releases and is owned by the Test Manager. Context: cardholders, risk officers, regulators and what each wants. Mix: risk-based at system level, automation at API level, exploratory for new features. Now alone: Mix: automated checks at unit and API level, risk-based system testing, exploratory sessions per release. Metrics: escaped critical defects per quarter and cycle time for regression. Risk: tests that resist automation; mitigate with testability reviews.
- SM-2.4.1: Try it: Not practical for products of different risk; incomplete without metrics and targets; inconsistent with risk-based objectives. Improve: tailor depth by risk and add measures. Now alone: It is impractical for pipelines (gated manual phases), inconsistent with the delivery model and probably incomplete for automation. Short term: a pipeline addendum with automated gates. Long term: rewrite policy and strategies around continuous delivery, with metrics and a review each half-year.
- SM-5.7.2: Try it: Dashboards and reports that filter on “Closed”, and the vendor integration that maps statuses; recommend accepting with the mapping updated, the reports edited and a notice before the change. Now alone: Impact: testers and vendors who update defects, automated imports that write to the tool, support workflows and audit needs. Recommend accepting with role-based edit rights for test and development, a service account for integrations and a change notice with training.
- SM-5.7.3: Try it: Select: committee of BA, test, development and procurement, owner the tools group, exit check a signed requirements list and shortlist. Pilot: integrate with the tracker and define roles, owner the tool owner, exit check one iteration run with traceability reports. Now alone: Select (committee; signed requirements), pilot and integrate (CI team; one release reported), roll out (test leads; all teams reporting), maintain (tool owner; change process and support SLA in place), convert and retire (tool owner; archive tested).
- SM-6.4.1: Try it: Which quality assurance outcomes are expected, who owns reviews and audits, what staffing and skills are needed, and how the policy and strategy widen to quality policy and quality strategy. Now alone: Compare the processes and metrics, find the inconsistency (the leakage definition), agree one definition with the SQA manager, document it in the quality programme and report with it; secure management agreement.
- SM-8.2.1: Try it: Waterfall: advantage clear phase sign-offs, disadvantage late feedback on the working system. Iterative: advantage early working increments, disadvantage more documentation and sign-off overhead per iteration. Now alone: Agile fits: early feedback, automation, light documentation; disadvantage: regression load and thin documentation. V-model: traceability but slow feedback and heavy documents. Recommend agile with automated regression and short charters, reporting the documentation trade-off.
- SM-8.3.1: Try it: Later involvement and unknown incoming quality (assumed at least unit-tested), reduced analysis and design time. Response: define the incoming quality, run a smoke test first and spot checks, and decide further testing from the first results. Now alone: Compliance with regulations and standards (response: standard-dictated documentation and coverage), traceability and versioning (version description documents), involvement in all phases (time for reviews at every phase and sign-off of changes).
- SM-9.3.1: Try it: Timely rating 18 / 24 = 75 percent; overhead is 2 points above the goal, so efficiency misses; report both with a proposal to automate the report and re-survey. Now alone: Effectiveness: help-desk survey on sufficiency (goal 4.0); efficiency: cost of delivering information at most 5 percent of effort (4 percent meets it); satisfaction: the same survey on satisfaction (goal 4.0). The 3.2 result misses the goal by 0.8: propose a short workaround list per release and re-survey.

## 10. Sources
1. ISTQB, Certified Tester Expert Level Test Management Strategic Test Management (CTEL-TM-SM) certification page — https://istqb.org/certifications/certified-tester-expert-level-test-management-strategic-test-management-ctel-tm-sm/ — retrieved 2026-10-15 — supports [KB#446] [KB#448] [KB#450] [KB#452] [KB#510] [KB#643].
2. ISTQB, Certified Tester Expert Level Syllabus: Test Management, 2011 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3709 — retrieved 2026-10-15 — supports [KB#454] [KB#456] [KB#457] [KB#491] and the objective entries of section 3. The explanations are ours; the worked examples are original.
3. ISTQB, Expert Level Exam Structure and Rules v2.32 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3834 — retrieved 2026-10-15 — supports [KB#459] [KB#461] [KB#463] [KB#464] [KB#466] [KB#468] [KB#469] [KB#471] [KB#473] [KB#493] [KB#495] [KB#497] [KB#500] [KB#502].
4. ISTQB, CTEL-TM Sample Exam A, questions — https://istqb.org/?sdm_process_download=1&download_id=3718 and answers — https://istqb.org/?sdm_process_download=1&download_id=3720 — retrieved 2026-10-16 (link only) — supports [KB#503] [KB#504].
5. ISTQB, Expert Level Certification Extension Policy v1.1 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3730 — retrieved 2026-10-15 — supports [KB#505] [KB#506] [KB#507] [KB#508].

## Recall sheet
Closed-book prompts, about a dozen per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 2: Test Missions, Policies, Strategies and Goals** [KB#477]

- a) Which of mission, policy and strategy is the why, the what and the how?
- b) What does every objective of the test organization need besides a statement?
- c) Name three typical objectives of a test team.
- d) What shapes the achievable mission?
- e) Name the three metric families with one example each.
- f) Name the seven strategy families.
- g) Which family depends on highly skilled, experienced testers?
- h) Name two causes of a strategy failing.
- i) What must a strategy document contain, enable and mitigate?
- j) Expand practical, complete and consistent for a policy.

**Chapters 4 and 5** [KB#480] [KB#482]

- a) Name three complications of merging test strategies with a third party. [obj: SM-4.6.1] [KB#1144]
- b) Who normally owns the strategy of a project with a third party?
- c) Why do multi-use tools need identifiers on records? [obj: SM-5.7.1] [KB#1145]
- d) Name three phases of a tool life cycle.
- e) What does an impact analysis of a tool change cover?

**Chapters 6, 8 and 9** [KB#484] [KB#488] [KB#489]

- a) Name three quality management activities besides testing.
- b) What do you do where a separate quality assurance team exists?
- c) In which life cycle model are testers embedded from project initiation?
- d) Name three agile concepts that influence testing. [obj: SM-8.2.2] [KB#1150]
- e) What is the Test Manager’s role in agile? [obj: SM-8.2.2] [KB#1150]
- f) Name two partial life cycle project types.
- g) What should a maintenance project assume about incoming code if processes are bypassed?
- h) Name two cautions when reading test metrics.

## Recall answers
Cover this part until you have answered.

**Chapter 2: Test Missions, Policies, Strategies and Goals** [KB#477]

a) mission = why; policy = what (destination and objectives); strategy = how (the map); b) metrics for effectiveness, efficiency or satisfaction, with goals; c) find defects that matter; manage quality risks; align procedures and gates; provide quality information; find workarounds; d) deadlines, life cycle, budget, business priority; e) effectiveness (cases cover important risks); efficiency (automation lowers regression effort); satisfaction (results helped steer the project); f) analytical; model-based; methodical; process- or standard-compliant; reactive; consultative; regression-averse or automation; g) reactive; h) outdated test basis; unstable test object; missing skills; unmanaged change; wrong stakeholders; one strategy alone; i) the important elements, success factors and causes of failure; j) implementable at every level; addresses the important elements; consistent internally and externally

**Chapters 4 and 5** [KB#480] [KB#482]

a) defect tools; test management tools; automation; levels and responsibilities; glossary; metrics; security; b) the Test Manager of the organization procuring the services; c) so each group can be processed separately, for example defects from developer tasks; d) purchase or selection; update, maintain and support; convert; retire; e) fields and workflows, reports, imports and integrations, training and service agreements

**Chapters 6, 8 and 9** [KB#484] [KB#488] [KB#489]

a) reviews; verification and validation; process standardization; process maturity; b) evaluate its processes, activities and metrics and resolve inconsistencies with its manager; c) agile; d) whole team responsible for quality; lightweight processes; test automation; definition of done; light documentation; testing throughout the iteration; e) quality coach and advocate for testing activities, not for the test organization; f) integration; maintenance; hardware and embedded; safety-critical; g) little unit testing; h) people change behaviour; upstream processes influence them
