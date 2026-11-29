# Certified Tester Expert Level Implementing Test Process Improvement (CTEL-ITP-ITPI) — syllabus 2011

> **Status:** the ISTQB page lists the syllabus as "CTEL-ITP Syllabus v1.0 2011" [KB#888], and the Part 2 sample exam states "Compatible with Syllabus version 1.0" on its cover [KB#925]. The syllabus itself is Version 2011, dated 1st November 2011 [KB#885]. Whether the certification is still current is **not confirmed**: no verified entry records a retirement or replacement notice, and the search that was made for one is not a verified entry. This is Part 2 of the two parts of CTEL-ITP; Part 1 is CTEL-ITP-ATP [KB#879] [KB#880]. The product exists under exactly the name used here [KB#878].
> **Level:** Expert   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 25 multiple-choice questions in 45 minutes, two of three essays in 90 minutes, pass at 88 of 135 points [KB#889] [KB#890] [KB#891] [KB#892]
> - summarise the Establishing, Acting and Learning phases, compare top-down and bottom-up improvement, and select and prioritise recommendations and a pilot (K2 and K4)
> - create a test improvement policy and a test improvement plan (K6)
> - explain the Test Process Group and the other improvement entities, evaluate organizational structures and design one for a given scope (K2, K4, K6)
> - apply interviewing, listening, note-taking and analytical skills, and assess the soft-skill deficits of candidates (K3 and K5)
> - summarise the change management process, analyse attitudes with the Satir model, recommend measures for acceptance and create a plan that considers change (K2, K4, K5, K6)
> - assess critical success factors, recommend measures against project risks, and create a plan that considers culture (K5 and K6)
> - describe how improvement adapts to agile and iterative life cycles (K2)

Objective ids on this page are written `ITPI-` plus the syllabus number, so that `ITPI-6.4.2` is the syllabus's "LO 6.4.2" [KB#1369]; the prefix is ours, the numbers and levels are the syllabus's. The syllabus numbers its sections differently from its objectives (for example the objective on prioritising recommendations sits under a different section number than the text on setting priorities), so this page names topics instead of section numbers.

## 1. At a glance

| Item | Value | Source |
|---|---|---|
| Official name / code / version | Certified Tester Expert Level Implementing Test Process Improvement (CTEL-ITP-ITPI); syllabus "Improving the Testing Process (Implementing Improvement and Change)", Version 2011, dated 1st November 2011; the ISTQB page labels it "v1.0 2011" | [KB#878] [KB#884] [KB#885] [KB#888] |
| Prerequisite to sit it | the Foundation Level (CTFL) certificate and the Advanced Level Test Manager (CTAL-TM) certificate, and a pass in the Expert Level exam; at least 5 years of practical testing experience and at least 2 years of industry experience in the specific Expert Level topic | [KB#882] [KB#883] |
| Exam, multiple-choice part | 25 questions · 35 points · 45 minutes | [KB#889] |
| Exam, essay part | 2 of 3 essay questions · 100 points (50 per essay) · 90 minutes | [KB#890] |
| Exam, total and pass mark | 135 minutes and 135 points; 88 points to pass; the rules also say "65 percent or above overall" | [KB#891] [KB#892] [KB#893] |
| Extra time | 25 percent for non-native speakers (shown as 34 minutes on the 135-minute exam) | [KB#894] |
| Pass mark history | the exam-structure document records a revision dated 2014/04/27 that updated the passing score for Expert Level | [KB#903] |
| Training time | chapters six to ten of the syllabus: 900 + 465 + 285 + 300 + 60 = 2,010 minutes [calc]; the whole process chapter is counted, and the syllabus does not split it between the two parts | [KB#904] [KB#905] [KB#906] [KB#907] [KB#908] |
| Business outcomes | ten, listed on the ISTQB page; each essay covers at least two of the codes TP 1.2, TP 6, TP 7, TP 8, TP 9 and TP 10, and TP 4 may be included but is not required; how the page's ten texts map to the codes is **not confirmed** | [KB#902] [KB#901] |
| Certificate validity | 7 years; after the first 5 years it may be extended for another 7 years, with no limit on extensions; extension by re-taking the exam or by earning at least 200 Certification Extension Credits in at least two activity categories | [KB#881] [KB#920] [KB#921] |

How the points work: 88 of 135 is 65.2% [calc]. The essays carry 100 of the 135 points [calc], so a strong essay pair carries a weak multiple-choice paper, but no multiple-choice score can hide a weak essay pair.

## 2. Who it is for, and how to study this page

Part 1 (CTEL-ITP-ATP) decides what to improve. This part is about making the improvement stick. The ISTQB page describes the role as ensuring that the implementation of test process improvements takes place effectively and stands the best chance of success, covering the improvement process, organization, change management and success factors [KB#878] [KB#879]. It is for the person who carries an approved assessment report into a real organization: prioritises the recommendations, writes the improvement plan, picks and runs a pilot, sets up the group that owns the work, and handles the part most programmes get wrong, which is people. The syllabus says it outright: the bulk of the investment in improvement is typically in deployment.

For a QA engineer who never carries the title, every retrospective action item, every tool rollout and every "from Monday we all do X" follows the same pattern. This syllabus gives the vocabulary and the checks for it.

How the exam shapes the study: multiple choice may contain only K2, K3 and K4 objectives, and K5 and K6 are examined only in the essays [KB#895] [KB#896]; the essays are 100 of the 135 points [KB#890] [KB#891]. The multiple-choice half rewards precise recall of the structures and the models; the essay half rewards creating and recommending with stated criteria.

How to study this page:
1. Read At a glance and the Syllabus map once to see the shape.
2. Work through the Core concepts chapter by chapter. Every objective has its own heading with its id, so a bank item can point straight to it.
3. Do each Try it and Now alone block on paper before you open the Answer key in the Exam preparation section.
4. Sit the multiple-choice mock in `practice/ctel-itp-itpi.md` against the clock, then write the three scenario essays by hand and mark yourself against the rubric in `practice/ctel-itp-itpi.key.md`.
5. Finish with the Recall sheet at the end of this page, closed-book.

## 3. Syllabus map

Minutes are the allocated training time per chapter; the exam document gives no per-chapter question counts, so the share of the exam per chapter is **not confirmed**.

| Ch. | Title | Minutes | What Part 2 uses | Source |
|---|---|---|---|---|
| 6 | Process for Improvement | 900 for the whole chapter, shared with Part 1 | the policy, Establishing, Acting and Learning objectives | [KB#904] [KB#912] |
| 7 | Organization, Roles and Skills | 465 | all of it | [KB#905] |
| 8 | Managing Change | 285 | all of it | [KB#906] |
| 9 | Critical Success Factors | 300 | all of it | [KB#907] |
| 10 | Adapting to Different Life Cycle Models | 60 | all of it | [KB#908] |

The Initiating and Diagnosing objectives of chapter six belong to Part 1 (CTEL-ITP-ATP). Every learning objective of Part 2, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| ITPI-6.1.1 | K2 | Summarize the key elements of a test policy | [KB#1358] |
| ITPI-6.1.2 | K6 | Create a test (improvement) policy | [KB#1359] |
| ITPI-6.4.1 | K2 | Summarize the activities of the Establishing phase of the IDEAL improvement framework | [KB#1368] |
| ITPI-6.4.2 | K4 | Select and prioritize recommendations using a given criteria list | [KB#1369] |
| ITPI-6.4.3 | K2 | Compare top-down and bottom-up improvement approaches | [KB#1370] |
| ITPI-6.4.4 | K2 | Summarize the typical contents of a test improvement plan | [KB#1371] |
| ITPI-6.4.5 | K6 | Create a test improvement plan | [KB#1372] |
| ITPI-6.5.1 | K2 | Summarize the activities of the Acting phase of the IDEAL improvement framework | [KB#1373] |
| ITPI-6.5.2 | K4 | Select an appropriate pilot from a list of possibilities | [KB#1374] |
| ITPI-6.6.1 | K2 | Summarize the activities of the Learning phase of the IDEAL improvement framework | [KB#1375] |
| ITPI-7.1.1 | K2 | Understand the roles, tasks and responsibilities of a Test Process Group within a test improvement program | [KB#1376] |
| ITPI-7.1.2 | K4 | Evaluate the different organizational structures to organize a test improvement program | [KB#1377] |
| ITPI-7.1.3 | K2 | Understand the impact of outsourcing or off-shoring of development activities on the organization of a test process improvement program | [KB#1378] |
| ITPI-7.1.4 | K6 | Design an organizational structure for a given scope of a test process improvement program | [KB#1379] |
| ITPI-7.2.1 | K2 | Understand the individual roles in a test process improvement program | [KB#1380] |
| ITPI-7.3.1 | K2 | Understand the skills necessary to perform an assessment | [KB#1381] |
| ITPI-7.3.2 | K5 | Assess test professionals (e.g., potential members of a Test Process Group / Technical Working Group) with regard to their deficits of the principal soft skills needed to perform an assessment | [KB#1382] |
| ITPI-7.3.3 | K3 | Apply interviewing skills, listening skills and note-taking skills during an assessment, e.g., when performing interviews during “Diagnosing the current situation” | [KB#1383] |
| ITPI-7.3.4 | K3 | Apply analytical skills during an assessment, e.g., when analyzing the results during “Diagnosing the current situation” | [KB#1384] |
| ITPI-7.3.5 | K2 | Understand presentational and reporting skills during a test process improvement program | [KB#1385] |
| ITPI-7.3.6 | K2 | Understand persuasion skills during a test process improvement program | [KB#1386] |
| ITPI-8.2.1 | K2 | Summarize the fundamental change management process | [KB#1387] |
| ITPI-8.2.2 | K6 | Create a test improvement plan considering change management issues, with appropriate steps and actions | [KB#1388] |
| ITPI-8.3.1 | K2 | Summarize the role of human factors in the change management process | [KB#1389] |
| ITPI-8.3.2 | K4 | Analyze people's attitude to change and relate them to the Satir model | [KB#1390] |
| ITPI-8.3.3 | K5 | Recommend measures to create acceptance of the changes by the people involved | [KB#1391] |
| ITPI-9.1.1 | K2 | Explain the risks behind not considering the critical success factors | [KB#1392] |
| ITPI-9.1.2 | K5 | Assess the critical success factors for a test improvement project | [KB#1393] |
| ITPI-9.1.3 | K5 | Recommend appropriate measures to mitigate the projects risks identified | [KB#1394] |
| ITPI-9.2.1 | K2 | Understand the factors involved in setting a culture for improvement | [KB#1395] |
| ITPI-9.2.2 | K6 | Create a test improvement plan considering cultural factors | [KB#1396] |
| ITPI-10.1.1 | K2 | Understand the factors that influence the way improvement is organized and that this is always context dependent | [KB#1397] |
| ITPI-10.1.2 | K2 | Summarize the test improvement approach in agile environments | [KB#1398] |
| ITPI-10.1.3 | K2 | Summarize the test improvement approach in iterative environments | [KB#1399] |
| ITPI-10.1.4 | K2 | Give examples of where test process improvement models need to be adapted to be suitable for agile and/or iterative life-cycles | [KB#1400] |

K-levels at Expert level: K5 means "evaluate" and K6 means "create". Multiple choice may contain only K2, K3 and K4 objectives, and K5 and K6 objectives are examined only by the essay component [KB#895] [KB#896]. The essay component of Part 2 covers these K5 and K6 objectives: 6.1.2 (K6), 6.4.5 (K6), 7.1.4 (K6), 7.3.2 (K5), 8.2.2 (K6), 8.3.3 (K5), 9.1.2 (K5), 9.1.3 (K5) and 9.2.2 (K6); the objective 6.4.5 is flagged high priority and recommended in essays [KB#900]. An exam holds three essays, two must be answered, each is nominally given 45 minutes, and nothing is gained by answering the third; essays are scenario-based and each covers at least two business outcomes [KB#897] [KB#898] [KB#901].

The syllabus gives an average training-time guideline per objective: K2 15 minutes, K3 60, K4 75, K5 90 and K6 90 [KB#911]. A chapter with several K5 and K6 objectives (change and success factors) deserves long practice.

The multiple-choice table of Part 2 lists twenty mandatory objectives: 6.1.1, 6.4.2, 6.4.3, 6.4.4, 6.5.2, 7.1.1, 7.1.2, 7.1.3, 7.2.1, 7.3.3, 7.3.4, 8.2.1, 8.3.1, 8.3.2, 9.1.1, 9.2.1, 10.1.1, 10.1.2, 10.1.3 and 10.1.4 [KB#1937]. Read in order against the row "Number of Questions per LO" [KB#1938], 6.4.2, 7.3.3 and 10.1.2 carry two questions and the others one, which is our reading by position. Those slots are twenty-three mandatory questions; two more questions come from two sets of selectable objectives, one from each (6.4.1, 6.5.1 and 6.6.1; 7.3.1, 7.3.5 and 7.3.6) [KB#899]. So chapter ten, only sixty minutes of syllabus, supplies at least five of the twenty-five questions [calc]: do not skip it.
## 4. Core concepts, explained

Each objective has its own heading with its id and level, so a bank item can refer to it, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording. Each chapter opens with its length and an often-confused table. The applied and higher objectives (K3 to K6) carry a Worked example, a Try it and a Now alone block, in that order; their answers are in the Answer key of the Exam preparation section. All scenarios are illustrative, not real companies.

**Chapter 6: Process for Improvement, policy, Establishing, Acting and Learning (900 minutes for the whole chapter) [KB#904]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Strategic / tactical action plan | Strategic spans three to five years and the whole organization, integrated with other improvement and quality initiatives; tactical is short, typically a year or less, and details the work of the Test Process Group. |
| Top-down / bottom-up | Top-down covers several projects or the organization with a dedicated owner; bottom-up covers one or two projects, is less formal and prototypes improvements. |
| Quick win / long-term improvement | A quick win shows return on investment and motivates; a long-term improvement can address culture and organization. |
| Pilot / roll-out | A pilot is a risk-reducing trial on a realistic project; the roll-out follows a defined process after positive lessons. |
| Test policy / test improvement policy | The improvement policy is based on the overall test policy; improvement should be a stated objective in the test policy. |

### ITPI-6.1.1 Summarize the key elements of a test policy (K2) {#ITPI-6.1.1}
Syllabus objective [KB#1358].

Test process improvement should be a stated objective within the organization's testing policy, and the improvement policy should be based on the overall test policy. The syllabus sends you to the Advanced Level syllabus for the contents of a test policy, so the full list of its key elements is **not confirmed** here. A practical outline (ours, not the syllabus's): purpose and the business goals served; scope; objectives with owner and review date; roles; how progress is measured; how deviations are escalated; links to wider quality initiatives.

### ITPI-6.1.2 Create a test (improvement) policy (K6) {#ITPI-6.1.2}
Syllabus objective [KB#1359].

Creating a policy means producing a short document that a sponsor can sign: it states why the organization improves testing, what it wants, who owns it and how it will know. It must be derived from the overall test policy and aligned to the business goals.

*Worked example.* Illustrative: Harbor Logistics, six squads and an offshore test team.
- Purpose: reduce production failures and release delay; serves the business goals of reliability and speed.
- Scope: all squads and the offshore team; test levels system and regression.
- Objectives: median regression time down from nine days to six within a year; no severity-1 escapes for two releases; each with an owner and a review date.
- Roles: sponsor (VP Engineering), Test Process Group, two working groups.
- Measurement: detection percentage and lead-time slippage, reviewed quarterly.
- Escalation: deviations of more than 10% go to the steering group.
- Link: aligned to the company quality programme.

*Try it.* A small software house (forty people, one product) wants improvement to be official. Start the policy: write the purpose in two lines, give one scope decision and one measurable objective with an owner, and name the document it must be derived from.

*Now alone.* Create a one-page improvement policy for a bank with scripted tests, an annual audit and a sponsor who wants stage gates. Include purpose, scope, three objectives with owners and dates, roles, measures, escalation and the link to the overall test policy.

### ITPI-6.4.1 Summarize the activities of the Establishing phase of IDEAL (K2) {#ITPI-6.4.1}
Syllabus objective [KB#1368].

IDEAL activities of Establishing: set priorities, develop the approach, plan the actions. The end result is typically a test improvement plan. The considerations are setting priorities, developing an implementation approach and planning the actions needed for the improvements.

### ITPI-6.4.2 Select and prioritize recommendations using a given criteria list (K4) {#ITPI-6.4.2}
Syllabus objective [KB#1369].

Recommendations are prioritised against criteria, each of which may be weighted by the need for the improvement and by the stakeholders involved. The minimum criteria: duration (quick wins show return and motivate; long-term ones address culture and organization), implementation risk (can you return to the previous state; does the improvement carry others that depend on it; are resources really available; where will resistance come from), cost and benefit expressed as return on investment, link to the objectives, and leverage (high, medium or low impact on specific objectives). Analysing means scoring transparently and stating the dependencies.

*Worked example.* Illustrative weights: link to objectives 30%, cost and benefit 25%, risk 20% (a higher score means lower risk), duration 15% (higher means quicker), leverage 10%; each criterion scored 1 to 5.
- R-03 environment booking and smoke check: 5, 4, 4, 5, 3 gives 5 x 0.30 + 4 x 0.25 + 4 x 0.20 + 5 x 0.15 + 3 x 0.10 = 1.50 + 1.00 + 0.80 + 0.75 + 0.30 = 4.35.
- R-05 risk-based regression selection: 4, 5, 3, 3, 5 gives 1.20 + 1.25 + 0.60 + 0.45 + 0.50 = 4.00.
- R-09 company-wide tool replacement: 2, 2, 1, 1, 4 gives 0.60 + 0.50 + 0.20 + 0.15 + 0.40 = 1.85.
- Decision: R-03 first (a quick win that shows return), R-05 next, R-09 deferred; note that R-05 depends on R-03's environment.

*Try it.* Same weights. R-11 (shared defect taxonomy) scores 4, 3, 5, 4, 4 and R-12 (new tool for test data) scores 3, 3, 2, 2, 3. Finish: compute both weighted scores, rank them against R-03 and R-05, and state one dependency.

*Now alone.* Weights: link 40%, cost and benefit 30%, risk 20%, duration 10%, leverage 0%. Score three recommendations of your own with 1 to 5 values, compute the weighted totals, rank them, and say what changes if the sponsor moves 10 points of weight from link to duration.

### ITPI-6.4.3 Compare top-down and bottom-up improvement approaches (K2) {#ITPI-6.4.3}
Syllabus objective [KB#1370].

Top-down: scope covers several projects or the organization; ownership by a dedicated team; formal and detailed analysis to find commonalities (good and bad practice) across projects; presentation and negotiation skills to reach consensus; critical success factors are managing people, sponsorship and expectations. Bottom-up: scope covers one or two projects; ownership in a project team; less formal (an analytic approach instead of a full model); the typical aim is to prototype improvements, gain experience and build support; it fits limited funding where costs and benefits must first be shown; proven results can feed a later top-down roll-out.

### ITPI-6.4.4 Summarize the typical contents of a test improvement plan (K2) {#ITPI-6.4.4}
Syllabus objective [KB#1371].

The planning activities define the contents: agreed measures based on the recommendations; the performance indicators required; related improvements prioritised and combined into packages (step-wise improvement); each issue linked to recommendations and indicators, for example in an improvements database; the chosen approach; the schedule of changes; the groups or teams that implement them; the assigned tasks; all documented in the plan. IDEAL knows two plans: a strategic action plan (three to five years, the whole organization, integrated with other improvement and quality initiatives) and a tactical action plan (a year or less, the detailed activities of the Test Process Group).

### ITPI-6.4.5 Create a test improvement plan (K6) {#ITPI-6.4.5}
Syllabus objective [KB#1372].

This is the high-priority objective of the second part. A plan that earns full credit has purpose and objectives with indicators, scope, packages with timing, approach, schedule with owners and resources, risks with mitigations, change management actions (chapter eight) and monitoring.

*Worked example.* Illustrative skeleton for Harbor Logistics.
- Purpose and vision: link to business goals and sponsor.
- Objectives and indicators: median lead-time slippage at most 10% by the end of the third quarter; detection percentage at least 92%.
- Scope: squads, levels, what is in and out.
- Packages: package A (quick wins, weeks 1 to 6), package B (process, months 2 to 5).
- Approach: bottom-up pilot in the Payments squad, then top-down roll-out.
- Schedule, milestones, resources: tasks with owners, Test Process Group time budgeted.
- Risks: resistance, key-person dependency, funding, each with a mitigation.
- Change management: communication plan, training, champions.
- Monitoring: indicators, review cadence, decision gates.

*Try it.* Approved recommendations: R-03 (booking, four weeks) and R-05 (regression selection, three months, depends on R-03). Sponsor: head of engineering, funding limited. Start the plan: choose the approach, write two objectives with indicators, order the packages and state one risk with its mitigation.

*Now alone.* Create a full plan for a team of twenty testers rolling out a shared defect taxonomy to six squads over two quarters. Include every section of the skeleton, the strategic or tactical level you choose and why, and the decision gate for the roll-out.

### ITPI-6.5.1 Summarize the activities of the Acting phase of IDEAL (K2) {#ITPI-6.5.1}
Syllabus objective [KB#1373].

IDEAL activities of Acting: create the solution, pilot or test it, refine it, implement it. The considerations are selecting and executing pilots, and managing and controlling the change. Piloting reduces the risk of failure, gains experience and builds support, especially for major changes to working practice or heavy demands on resources. The plan's indicators are collected and compared with the objectives; a positive pilot may lead to a roll-out through a defined process.

### ITPI-6.5.2 Select an appropriate pilot from a list of possibilities (K4) {#ITPI-6.5.2}
Syllabus objective [KB#1374].

Balance four factors: realism (representative of the real world, not just easy or quick), scalability (will the results transfer to all contexts), impact on current projects (do not pilot on a current project unless the impact is acceptable; running new practice in parallel is safer but may mean doing the same task twice), and the risk of failure (financial and motivational).

*Worked example.* Illustrative candidates.
- A: Payments squad, realistic and medium size, release in six weeks.
- B: a small internal tools team, easy and quick but not representative.
- C: the largest legacy squad, representative but its release is next week.
- Choose A. B fails realism and scalability; C fails impact on current projects.
- Mitigation for A: run the new smoke check in parallel with the old practice for the first two cycles.

*Try it.* Candidates: X, a greenfield team with no legacy and a free calendar; Y, a typical squad with a release in two months; Z, a regulated squad with a release in two weeks. Finish: rate each on the four factors and choose.

*Now alone.* You must pilot a new defect taxonomy. Candidates: a team of three, a typical squad of twelve in the middle of a release, a typical squad of twelve between releases, and an offshore team. Choose with reasons on all four factors, and state the mitigation.

### ITPI-6.6.1 Summarize the activities of the Learning phase of IDEAL (K2) {#ITPI-6.6.1}
Syllabus objective [KB#1375].

IDEAL activities of Learning: analyze and validate, and propose future solutions. During and after implementation, project retrospectives are held with the stakeholders to analyse the achieved objectives. The organization or person who implemented the improvement usually manages the retrospectives, typically as workshops. The result may be a new improvement cycle, for example starting again at diagnosing.

**Chapter 7: Organization, Roles and Skills (465 minutes) [KB#905]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Executive Council / Management Steering Group / Technical Working Group | Strategy and direction in very large organizations; goals, success criteria, priorities and resources; time-limited research, prototyping and revision of the tactical plan. |
| Test Process Group / ad-hoc improvement group | The permanent group owns the process and controls implementation to the end; an ad-hoc group often disbands before improvements are complete. |
| Test process improver / assessor | The improver may only suggest improvements and is limited by influence; the assessor needs specific model knowledge and sometimes formal accreditation. |
| Effective / ineffective inner people (transactional analysis) | Natural child, adult and nurturing parent help to get information; critical parent, rebellious child and compliant child do not. |
| Emotional intelligence / transactional analysis / codependent behaviour | Four abilities with emotions; six inner people; a pattern in which one person compensates for another's shortcomings. |

### ITPI-7.1.1 Understand the roles, tasks and responsibilities of a Test Process Group (K2) {#ITPI-7.1.1}
Syllabus objective [KB#1376].

A Test Process Group (TPG) is a group of individuals who may cooperate with other quality-related organizations. It should be a permanent part of the organization, not ad hoc, because: ad-hoc groups are limited to one project or problem and may disband before improvements are fully implemented; a permanent group has wider scope and can propose organization-wide improvements; the many skills needed are best developed in a specialised group; it can act as the process owner and as a channel to stakeholders; and many maturity models, TMMi for one, treat a permanent TPG as a sign of higher maturity. Its members should include respected practitioners from management, development and testing, which raises acceptance of its proposals. It also takes responsibility for training, and its goals, membership, roles, responsibilities and interfaces are written down and aligned with the test policy.

### ITPI-7.1.2 Evaluate the different organizational structures to organize a test improvement program (K4) {#ITPI-7.1.2}
Syllabus objective [KB#1377].

The syllabus names the IDEAL improvement organization with three entities: the Executive Council (very large organizations; strategy and direction), the Management Steering Group (high-level managers; sets goals, success criteria and priorities, guides implementation, supplies resources, sets up working groups) and the Technical Working Groups (exist only as long as needed; research problems, propose solutions, prototype, revise the tactical plan). Smaller programmes weigh the value of a separate improvement organization against its costs. Evaluate by scope, size, permanence needed and cost.

*Worked example.* Illustrative: evaluate three structures for a 300-person engineering organization with six squads.
- Option 1, an ad-hoc volunteer group: cheap; fails permanence and ownership; a risk of disbanding before roll-out is complete.
- Option 2, a permanent TPG plus a steering group plus time-boxed working groups: costs about three people; fits the organization-level scope; gives ownership and a channel to sponsors.
- Option 3, the full structure including an Executive Council: too heavy; the council is for very large organizations.
- Evaluation: choose option 2; revisit option 3 if the programme grows to the whole company.

*Try it.* A 40-person company with one product wants to improve testing in two squads. Evaluate (a) no separate organization, (b) a permanent TPG of two part-timers with a manager as sponsor, (c) the full IDEAL structure. Finish: your ranking and the deciding reason.

*Now alone.* A company of 1,200 people in four countries starts a three-year programme. Evaluate the structures that the syllabus names for it, including how an offshore team is represented, and recommend one with the cost you accept.

### ITPI-7.1.3 Understand the impact of outsourcing or off-shoring on the organization of a test process improvement program (K2) {#ITPI-7.1.3}
Syllabus objective [KB#1378].

Where part of the software life cycle is outsourced or off-shored, communication of problems, root causes, solutions, evidence and plans is harder. Focus on: political, cultural or contractual misunderstandings that may block improvement; the timing and order of communications, with local holidays and time zones; informing and involving all parties from initiation to roll-out; and eliciting feedback from all parties. Typical problems: the on-shore and off-shore teams differ in process maturity, efficiency and effectiveness; expectations of process, communication and quality culture differ widely; assumed processes are not aligned; and change attempts on one side cause cultural clashes.

### ITPI-7.1.4 Design an organizational structure for a given scope of a test process improvement program (K6) {#ITPI-7.1.4}
Syllabus objective [KB#1379].

Designing means choosing the entities, their members, charters, time budgets and links to the offshore teams, and defending the choice for the stated scope.

*Worked example.* Illustrative: a 300-person engineering organization, six squads and two offshore test teams.
- Management Steering Group: head of engineering (chair), QA director, two squad leads, one offshore delivery manager; meets monthly; owns objectives and budget.
- Test Process Group: three permanent members (a test lead from each of two squads and a part-time process analyst); charter includes training and metrics.
- Technical Working Groups: "environment management" for six weeks and "regression selection" for three months, each with a time-boxed charter.
- Executive Council: not set up, because the organization is not very large.
- Offshore: informed and involved from the start; time zones and local holidays checked; feedback asked from both sides.

*Try it.* A 120-person company has three squads and one outsourced test vendor. Begin the design: name the steering group chair and members, say whether you need a permanent TPG and with how many people, and name one working group with its time box.

*Now alone.* Design the structure for a 2,000-person organization with eight squads, two offshore sites and a three-year programme: entities, members, charters, meeting rhythm, interfaces with the test policy owners, and the way offshore sites give feedback.

### ITPI-7.2.1 Understand the individual roles in a test process improvement program (K2) {#ITPI-7.2.1}
Syllabus objective [KB#1380].

The test process improver must be able to perform the tasks of the syllabus, but there is a limit to the change an improver can achieve: if developers or the customer control their own testing, it may be out of scope. The improver should understand the scope of what can be improved, ask management and other groups for support, and may be limited to suggesting improvements rather than implementing them. In an organizational programme the improver may report to an overall change manager. Because of the many technical and soft skills needed, a specific assessor role may be assigned; with a model-based approach the assessor needs specific knowledge of the model and may need formal training and certification (the TMMi Foundation distinguishes lead-assessors and assessors).

### ITPI-7.3.1 Understand the skills necessary to perform an assessment (K2) {#ITPI-7.3.1}
Syllabus objective [KB#1381].

Skills relevant to both the test process improver and the assessor: interviewing, listening, presentational and reporting, analytical and note-taking skills. Additionally relevant to the improver: skills of persuasion and management skills (planning, estimating, decision-making, risk management). All of them are required of anyone performing an assessment; particular skills may also be required of members of a Test Process Group or Technical Working Group.

### ITPI-7.3.2 Assess test professionals with regard to their deficits of the principal soft skills needed to perform an assessment (K5) {#ITPI-7.3.2}
Syllabus objective [KB#1382].

Assessing a person is evaluating evidence against the soft skills: interviewing, listening, presenting and reporting, analysing, note-taking, persuading. Say what you observed, what is missing, what the consequence is for the role, and what you recommend.

*Worked example.* Illustrative: a candidate for the Test Process Group with strong analytical skills, weak listening (interrupts in interviews) and no experience presenting to managers.
- Evidence: an observed mock interview in which the candidate interrupted four times; a sample report that is accurate but has no management summary.
- Deficits: listening (active listening not used), presentation to managers.
- Recommendation: admit as a Technical Working Group member now; coach on active listening; pair with a senior colleague for the next management summary; reassess in three months.
- Not recommended yet: lead assessor role.

*Try it.* A candidate asks closed questions only, reads the questionnaire word for word, and takes notes on a laptop in a way that hides the face. Finish: name the three deficits, the evidence you would collect, and one recommendation each.

*Now alone.* Assess a candidate who is persuasive and well organised but fills every silence, never summarises and promises results he cannot support. List the deficits, the evidence needed, the consequence for an interview and your recommendation about the role.

### ITPI-7.3.3 Apply interviewing, listening and note-taking skills during an assessment (K3) {#ITPI-7.3.3}
Syllabus objective [KB#1383].

The interview process: open (clarify goals and targets), ask questions, listen, summarise regularly, check (deepen understanding with new questions), close (explain the next steps). Good style: open-ended questions that do not invite yes or no, never reading a questionnaire word for word, guiding a discussion with interpersonal skills. Active listening focuses on the person and gives a structured way of responding. Note-taking: mind maps, natural text, key words, diagrams; a laptop may be a barrier; recording needs permission, agreement on use and on destruction; in workshops notes can be shown openly on flip charts.

*Worked example.* Illustrative: interviewing a tester after test scope was halved.
- Open: "I want to understand how testing really works; what you say is not attributed to you."
- Ask: "Walk me through the last release's regression."
- Listen and summarise: "So the environment was late and you dropped exploratory sessions."
- Check: "What would you have tested with more time?"
- Pattern: "I just do my best" is a codependent indicator; do not accept it as a finding, ask what happens to quality.
- Close: next steps, feedback date, confidentiality repeated. Notes: a mind map of three branches (environment, scope, schedule).

*Try it.* An interviewee answers every question with one word. Your first two questions failed because they were closed. Finish: rewrite them as open questions, state the summary you give after the third answer, and name the note-taking form you use.

*Now alone.* Script the first five minutes of an interview with a developer who sits next to the manager's office, including opening, two open questions, one summary, one check and the consent wording if you want to record.

### ITPI-7.3.4 Apply analytical skills during an assessment (K3) {#ITPI-7.3.4}
Syllabus objective [KB#1384].

The general analytical skills: summarise gathered information; identify trends and patterns; transform information into other formats (text to process flow, mind map to presentation); know when statistical analysis is appropriate and when not; understand and tell apart cause and effect, correlation and coincidence; understand the application and analysis of statistical information.

*Worked example.* Illustrative data: the share of reopened defects was 8%, 9%, 14% and 15% over four releases, and the release in which it jumped also introduced a new test environment and a new team lead.
- Summary: reopen rate doubled between release two and release three.
- Trend: the rise is a step, not a drift.
- Cause, correlation or coincidence: the new environment and the new lead both coincide with the jump; no evidence yet separates them, so do not report a cause.
- Next evidence: reopen rate by environment and by author.
- Format change: turn the table into a line chart for the sponsor.

*Try it.* Escapes per release: 6, 5, 4, 9, 8. Finish: describe the trend, list two things that coincide with the jump that you must not call causes, and name the evidence you would ask for.

*Now alone.* The detection percentage fell from 90% to 82% in the quarter the team doubled. Summarise, state what you can and cannot claim, name the coincidences, and say whether statistical analysis is appropriate with five data points.

### ITPI-7.3.5 Understand presentational and reporting skills during a test process improvement program (K2) {#ITPI-7.3.5}
Syllabus objective [KB#1385].

Presentation and reporting obtain buy-in, show results clearly and suggest specific improvements. Be selective and choose a few key ideas, be specific about how your ideas work in the customer's context, be realistic with timescales, talk the language of the managers, anticipate questions. Management sponsors typically take the value view of quality, so present high-level information that affects their business. Specific skills include information design, choosing media, using evidence from metrics and statistics properly, proper use of diagrams and charts, public speaking and eliciting feedback.

### ITPI-7.3.6 Understand persuasion skills during a test process improvement program (K2) {#ITPI-7.3.6}
Syllabus objective [KB#1386].

Persuasion matters where key stakeholders must be convinced of an improvement, where there is initial resistance, or where a person has little time to decide. A simple technique: set objectives, select the audience, choose an approach, use a hook to get attention, know the subject, and ask for the objective or a next step towards it. Persuasion techniques also belong to sales and marketing, and the syllabus quotes a warning against them.

**Chapter 8: Managing Change (285 minutes) [KB#906]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Satir model / Kübler-Ross model | Satir: old status quo, foreign element, chaos, transforming ideas, practice and integration, new status quo; Kübler-Ross: emotional stages from relief to discovery. Neither is a linear timetable. |
| Quick win / big-bang | Quick wins that will stay in place build momentum; big-bang changes are avoided in favour of incremental roll-out. |
| Guiding team / improvement team | The guiding team is formed early (the Test Process Group, early adopters as champions); the improvement team owns the plan so the effort does not let up. |
| Communicate for buy-in / empower others | The first explains alignment, benefit and what differs from earlier failures; the second removes obstacles and gives a feedback mechanism. |

### ITPI-8.2.1 Summarize the fundamental change management process (K2) {#ITPI-8.2.1}
Syllabus objective [KB#1387].

The syllabus uses the eight-step change process of Kotter and Rathgeber, in four groups. Set the stage: create a sense of urgency (objective measures plus the risk of not changing, visible management support); pull together the guiding team (the Test Process Group, early adopters as champions and multipliers). Decide what to do: develop the change vision and strategy (manage expectations; clear scope: "we are not changing the world"). Make it happen: communicate for understanding and buy-in (alignment with goals, benefit to employees, previous successes and failures, prototypes, motivation); empower others to act (remove obstacles, provide possibly anonymous feedback); produce short-term wins (quick wins that stay in place, published and rewarded); do not let up (a separate improvement team owns the plan). Make it stick: create a new culture (incremental roll-out, avoid big-bang, publicise results, learn from missed objectives, install continuous improvement).

### ITPI-8.2.2 Create a test improvement plan considering change management issues (K6) {#ITPI-8.2.2}
Syllabus objective [KB#1388].

Build the plan from the eight steps: each step becomes at least one action with an owner, a date and an indicator, plus a risk line for the resistance you expect.

*Worked example.* Illustrative change plan rows for a mandatory daily environment smoke check.
- Step 1, urgency: present the baseline of nine-day regression and its cost to the business; owner: sponsor; week 1; indicator: management attendance.
- Step 2, guiding team: name the Test Process Group and one champion per squad; owner: QA director; week 2; indicator: champions named.
- Step 4, communicate: explain alignment with the goals and what differs from the failed template pack; owner: Test Process Group; week 3; indicator: questions answered in the first session.
- Step 5, empower: an anonymous feedback form and a booking-rule review; week 4; indicator: responses received.
- Step 6, quick win: publish the first cycle that finishes in six days; owner: Test Process Group; week 8; indicator: recognition message sent.
- Step 8, new culture: update onboarding and policy documents; owner: QA director; month 6.
- Risk line: resistance expected from squads that lost bookings under a previous attempt; mitigation: co-own the rules.

*Try it.* Rolling out a shared definition of "done" for testing across five squads. Begin the plan: write the actions for steps 1, 2 and 6 with owner, date and indicator, and one risk line.

*Now alone.* Create the change management part of an improvement plan for introducing risk-based regression selection, covering all eight steps in a table with owner, date, indicator, and the risk line for the squad that will resist.

### ITPI-8.3.1 Summarize the role of human factors in the change management process (K2) {#ITPI-8.3.1}
Syllabus objective [KB#1389].

An individual's or team's reaction to change depends on previous experience with change, attitude to change, trust in the organization and the extent to which the team owns the change. The change process must allow for awareness, discussion and differences of attitude. The syllabus also points to individual differences: personality types (Myers-Briggs), what motivates a person to change, whether teams adopt early or late, learning styles (Honey and Mumford) and the preference to adapt existing methods or to innovate (Kirton).

### ITPI-8.3.2 Analyze people's attitude to change and relate them to the Satir model (K4) {#ITPI-8.3.2}
Syllabus objective [KB#1390].

The Satir model: old status quo, introduction of a foreign element, chaos, transforming ideas, practice and integration, new status quo. The syllabus adds the Kübler-Ross stages (relief, shock or surprise, denial, anger, bargaining, depression, acceptance, experimentation, discovery) and stresses that neither is linear: people may skip, repeat or reorder stages.

*Worked example.* Illustrative: week three of the smoke-check roll-out.
- Observation 1: testers A and B reopen old tickets and call the check "extra work"; reading: anger and denial, in the chaos stage after the foreign element.
- Observation 2: tester C stays late to fix the check's flakiness unasked; reading: experimentation, a possible transforming idea.
- Observation 3: the squad lead says nothing in meetings; reading: withdrawal or chaos, to be checked, not assumed.
- Relation to Satir: the group is in chaos; C has found a transforming idea; practice and integration has not begun.
- Caution: the stages are not a timetable; do not label people.

*Try it.* Two weeks after a mandatory template change: one team follows it silently, one team argues in every retrospective, one tester has built a script that fills the template. Finish: place each against the Satir stages and say what you cannot conclude.

*Now alone.* A team returns to the old process three weeks after a change and says "it was better before". Analyse: which stage is likely, what is the wrong inference, which evidence would tell you whether the transforming idea exists, and how you would relate each finding to Satir.

### ITPI-8.3.3 Recommend measures to create acceptance of the changes by the people involved (K5) {#ITPI-8.3.3}
Syllabus objective [KB#1391].

Recommending is choosing measures that fit the attitudes found, with reasons and a priority. Measures come from the eight steps and the human factors: ownership and a say in the content, evidence from the pilot, champions, anonymous feedback, quick wins that stay, incremental roll-out, recognition, and management support when problems arise.

*Worked example.* Illustrative: the group in chaos, one champion, the squad lead silent.
- Measure 1: let tester C present the fixes to the squad (turns the experiment into a transforming idea); high priority.
- Measure 2: show the data from the pilot, so the discussion is about evidence; high priority.
- Measure 3: give A and B a say in the check's content (ownership); medium priority.
- Measure 4: a 30-minute feedback session with anonymous input first; medium priority.
- Measure 5: publish the first quick win; low effort.
- Not recommended: a deadline reminder or a mandate e-mail; it ignores the chaos stage.

*Try it.* A squad accepts the new check in meetings but does not run it. Finish: name the likely attitude, recommend three measures with a priority, and name one measure you would not take.

*Now alone.* Recommend measures to gain acceptance of a new test-data policy in a team where two seniors openly oppose it, a lead is neutral and juniors are eager. State the priority, the reason and the risk of each measure.

**Chapter 9: Critical Success Factors (300 minutes) [KB#907]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Getting started / getting the job done | The first set relates to Initiating and Diagnosing (objectives, sponsorship, formal project, time, ambition against maturity, change process); the second to implementation (short cycles, targets, ownership, monitoring, involvement, resistance). |
| Command and control / team-driven culture | The first prefers detailed processes and scripted tests; the second suits the manifesto values, agile work and exploratory testing. |
| Consultant support / consultant ownership | Use consultants for knowledge and skills; do not let them take full responsibility. |

### ITPI-9.1.1 Explain the risks behind not considering the critical success factors (K2) {#ITPI-9.1.1}
Syllabus objective [KB#1392].

Change management is itself a key success factor, and the syllabus adds two sets. Getting started: clear, measurable, realistic objectives; management commitment and sponsorship; improvement organised as a formal project; people with time scheduled; ambitions mapped to the maturity of the organization; a change management process. Getting the job done: short cycles with feedback; measurable targets each cycle; process ownership; monitoring of all change steps; testers involved; other stakeholders involved when problems lie outside testing; resistance managed; existing practice reused; a stable team; tools, skills and human factors considered; consultants used without full responsibility; awareness of external standards; terminology defined up front; relationships built; progress shown; approvals obeyed; alignment with other initiatives; development and testing maturity kept broadly in step. Ignoring a factor means the corresponding risk (no sponsor, no time, no owner, early loss of momentum) goes unmanaged.

### ITPI-9.1.2 Assess the critical success factors for a test improvement project (K5) {#ITPI-9.1.2}
Syllabus objective [KB#1393].

Assessing means taking each factor, stating its status in the programme, rating the risk and justifying the rating with evidence.

*Worked example.* Illustrative assessment rows.
- Sponsorship: the sponsor goes on parental leave from month two; risk high.
- People time: testers have 10% allocated but a release crunch hits in month three; risk high.
- Measurable targets: targets exist for the pilot, none for the roll-out; risk medium.
- Consultant dependency: an external consultant leads the workshops; risk medium.
- Development and test maturity: developers have no unit-test practice; risk medium.
- Overall: two high risks, both in the first three months; they decide the order of mitigation.

*Try it.* Programme facts: improvement runs as side work with no formal project; the target is "better quality"; the Test Process Group has no time budget; the last attempt failed. Finish: assess the four factors involved (formal project, objectives, time, previous failure) with risk and evidence.

*Now alone.* Assess the critical success factors of a programme with a new sponsor, a strong pilot team, a consultant owning the plan, a regulator audit in month four and development teams that will not change their entry criteria. Give status, risk and evidence per factor and name the highest risk.

### ITPI-9.1.3 Recommend appropriate measures to mitigate the project risks identified (K5) {#ITPI-9.1.3}
Syllabus objective [KB#1394].

A recommendation pairs each risk with a measure, an owner and a time, and says what you did not choose. Follow the assessment above.

*Worked example.* Illustrative mitigations for the assessment rows.
- Sponsor on leave: name a deputy sponsor now and add the role to the steering group charter; owner: QA director.
- Release crunch: freeze improvement tasks in crunch weeks and plan a buffer; owner: Test Process Group.
- No roll-out targets: add per-cycle targets before the roll-out starts; owner: steering group.
- Consultant dependency: pair the consultant with an internal owner and keep the plan inside the company; owner: head of engineering.
- Maturity mismatch: include unit-test enablement in the second wave of the plan.
- Rejected: asking the sponsor to postpone leave; it does not remove the risk.

*Try it.* Two risks: no time scheduled for testers; the improvement is announced as "extra work" by the manager. Finish: write one measure each with owner and timing, and one measure you reject with the reason.

*Now alone.* Recommend measures for the risks in the Now alone assessment above (new sponsor, consultant owning the plan, audit in month four, developers who will not change entry criteria), ordered by risk, with owner, timing and the residual risk.

### ITPI-9.2.1 Understand the factors involved in setting a culture for improvement (K2) {#ITPI-9.2.1}
Syllabus objective [KB#1395].

Factors: the management culture (command and control, consultative, team-driven); the geographical location (some models are better accepted in some regions); goals, policies and attitude toward improvement, including earlier results; relationships between departments (after a merger, procedures from the "other" organization meet resistance); the life cycle model (sequential, iterative, agile, home-grown or none) and the test approach (automated, manual, scripted, exploratory, mixed, ad hoc). The Test Process Improvement manifesto, modelled on the Agile Manifesto, favours flexibility over detailed processes, best practices over templates, deployment orientation over process orientation, reviews over quality assurance departments, and business-driven over model-driven; it is easier to sell in team-driven, agile organizations than under command and control with scripted tests.

### ITPI-9.2.2 Create a test improvement plan considering cultural factors (K6) {#ITPI-9.2.2}
Syllabus objective [KB#1396].

Adapt the plan's formality, rhythm and vocabulary to the culture, and say what you change and what you keep.

*Worked example.* Illustrative: a hierarchical bank with scripted tests and annual audits.
- Sponsor: a formal sponsor letter and a signed plan with stage gates, which fit a control culture.
- Pilot: one low-risk programme, results published in the audit pack.
- Retrospectives: held as phase-end lessons-learned reviews, not weekly stand-ups.
- Metrics: reported in the format the auditors already read.
- Contrast with a start-up: no letter, one retrospective action per sprint, improvement lives in the backlog.

*Try it.* A distributed agile company with exploratory testing and no written test process. Begin the plan: choose the formality of the sponsorship, the retrospective rhythm and the form of the improvement backlog; name the manifesto value you rely on.

*Now alone.* Create the cultural part of an improvement plan for a company formed by a merger in which one side runs agile and the other command and control: sponsorship, pilot team, vocabulary, retrospectives, metrics, and the way you avoid "their" procedures being rejected.

**Chapter 10: Adapting to Different Life Cycle Models (60 minutes) [KB#908]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Life cycle choice / improvement method choice | The life cycle may favour methods (agile favours short Deming cycles and cause-effect diagrams) but should not dictate them. |
| Maturity target / life cycle | A target level, for example a CMMI level, does not dictate a life cycle or an improvement method. |

### ITPI-10.1.1 Understand the factors that influence how improvement is organized (K2) {#ITPI-10.1.1}
Syllabus objective [KB#1397].

Improvement methods are not tied to any life cycle, but improvement is always context dependent. The factors: the management culture, the life cycle model (it influences the frequency of process changes that projects accept) and the test approach (it influences which type of change is acceptable). Improvement teams identify whether the chosen life cycle predisposes certain choices, find the right fit of method for the context, and identify suitable test structures and practices.

### ITPI-10.1.2 Summarize the test improvement approach in agile environments (K2) {#ITPI-10.1.2}
Syllabus objective [KB#1398].

Agile means an emphasis on self-managing teams that change their own processes as needed, and a relationship to lean thinking, which favours short Deming cycles and cause-effect diagrams. Retrospectives at the end of each sprint give very fast feedback and a chance to improve every few days. Agile testing, as in Scrum or Extreme Programming, can give the test structure that suits agile processes. This does not mean other techniques or model-based approaches cannot be used with agile life cycles.

### ITPI-10.1.3 Summarize the test improvement approach in iterative environments (K2) {#ITPI-10.1.3}
Syllabus objective [KB#1399].

In an iterative context you might use ideas from the Rational Unified Process. Many alternative ideas lead to different improvement paths compared with the traditional sequential models. In sequential models such as the V-model, the feedback loops at phase ends (verification and validation) can suggest improvements to the test process, using any method of the syllabus.

### ITPI-10.1.4 Give examples of where models need to be adapted for agile and/or iterative life cycles (K2) {#ITPI-10.1.4}
Syllabus objective [KB#1400].

The content-based models with a sequential emphasis have to be tailored extensively in an agile context; model assumptions about a "standard" project, phases and documents may not hold; staged maturity paths must be interpreted for short iterations; template-heavy practices may conflict with the manifesto values. Examples to give: a template-based test strategy phase before any iteration; phase-end reviews that agile teams replace by sprint retrospectives; a maturity target that is met by documents agile teams do not write.

## 5. How it is done in practice — step by step

A working improver follows this sequence after an assessment. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one story through the same nine steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Check the assessment report | the report from the diagnosing phase | a completed recommendation register: identifier, impact, cost and benefit, timescale, risk, dependencies for each entry | no recommendation has a missing field, and gaps went back to the assessor |
| 2. Prioritize | the register and the sponsor's weights | a scoring sheet: criteria, weights, scores, ranking, dependencies | the sponsor agreed the weights before scoring and signed the ranking |
| 3. Choose the implementation approach | the ranking and the scope | an approach memo: top-down, bottom-up or both, with the roll-out trigger | the memo names why the other approach was not chosen |
| 4. Write the improvement plan | the memo and the ranking | a plan with a strategic and a tactical layer: objectives with indicators, packages, schedule, owners, risks | the steering group reviewed version one and every package has an owner |
| 5. Stand up the organization | the plan | a steering group, a Test Process Group and working groups, each with a charter | the charters are signed, the members are named and their time is allocated |
| 6. Prepare change management | the plan and the attitudes of the teams | the eight-step change table with owners and dates, an attitude map and a communication calendar | every step has an owner, a date and an indicator |
| 7. Run the pilot | the chosen pilot and the plan's indicators | a pilot report with measures against the targets | the indicators were collected for the agreed cycles and compared with the targets |
| 8. Roll out incrementally | the pilot report and the stage gates | a roll-out schedule per team and published quick wins | each team passed its stage gate before the next started |
| 9. Monitor the success factors and learn | the programme data | a review of the critical success factors, escalations for high risks, a lessons-learned workshop and an updated policy | high risks have an owner and a date, and the workshop decided whether another cycle starts |

Tools that fit: Jira or Azure DevOps boards for the improvements database and linked recommendations; a spreadsheet for weighted scoring; wiki pages for charters; dashboards for indicators.

## 6. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** "Harbor Logistics" has two hundred engineers in six squads and an outsourced test team abroad. An assessment (in the style of Part 1) recommended nine improvements. Management approved a six-month programme.

**Problem.** A "quality initiative" three years ago produced a template pack nobody uses. Squad leads expect the same. The sponsor is the VP Engineering, who has limited time.

*Worked example.* The story run through the nine steps of section 5 (all data is illustrative):
1. **Check the report.** Seven of the nine recommendations had all fields; two lacked cost estimates and went back. Done when: the register is complete.
2. **Prioritize.** Weighted scoring placed environment booking (R-03, 4.35) and risk-based regression selection (R-05, 4.00) first; a company-wide tool replacement (R-09, 1.85) was deferred. Done when: the sponsor signed the ranking.
3. **Approach.** Bottom-up pilot with the Payments squad, then top-down roll-out for the other five squads; funding limited, so benefits must be shown first. Roll-out trigger: pilot indicators within target for two cycles.
4. **Plan.** Strategic layer: three years, linked to the quality programme; tactical layer: one year, with packages A (weeks 1 to 6) and B (months 2 to 5). Reviewed by the steering group.
5. **Organization.** A steering group chaired by the VP, a permanent Test Process Group of three, two time-boxed working groups; the offshore team lead joins the steering group monthly to address the maturity gap.
6. **Change management.** The kick-off cited the failed template pack openly ("what will be different this time"), named a champion per squad, collected anonymous feedback weekly and published each quick win.
7. **Pilot.** Payments squad chosen for realism and scalability; the new smoke check ran in parallel with the old practice for two cycles. Regression time fell from 9 to 6.5 days.
8. **Roll-out.** Five of six squads in four months; one squad refused the booking process until its lead co-owned the rules.
9. **Monitor and learn.** The sponsor's deputy named; people time ring-fenced outside release weeks; the consultant used for templates but the plan owned internally; a weekly anonymous score rose from 2.6 to 3.8 on a 1 to 5 scale; the lessons-learned workshop started a second cycle at diagnosing.

**Lesson.** The technical changes were small. What carried the programme was open acknowledgement of the previous failure, visible quick wins, a permanent owner (the Test Process Group) and a pilot that was realistic rather than easy.

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Treating improvement as a project that ends at go-live | Budget goes to design, not deployment | Plan deployment effort first; the syllabus says most investment is in deployment | The plan has a detailed design phase and a one-line "roll-out" |
| Ad-hoc improvement group disbands | Volunteers return to project work | A permanent Test Process Group with a charter and a time budget | Nobody can name who owns the plan |
| Unrealistic pilot chosen for speed | Wanting an early win | Check realism, scalability, impact on projects and risk of failure | The pilot team is the best-staffed, easiest team |
| Big-bang roll-out | Pressure from management | Incremental roll-out and quick wins that will not be undone | Everyone is told to switch on one date |
| Ignoring the emotional response | The change plan covers tools and templates only | Use Satir and Kübler-Ross as a conversation guide and give anonymous feedback | Meetings go silent and ticket arguments increase |
| Consultant owns the programme | Internal skills are missing | Consultants supply knowledge, an internal owner holds the plan | Decisions wait for the consultant's calendar |
| Cultural mismatch | The same method is pushed everywhere | Adapt formality to the management culture and the life cycle | Agile teams are asked for gate documents, or the reverse |
| Quick wins that need undoing | Short-term optics | Choose wins that stay in place | A win is reversed after the next re-organization |
| Development and test maturity out of step | Improvement covers testing only | Align goals and ambition with the maturity of development | Test asks for entry criteria that development cannot meet |

## 8. Mentor notes for a fresh QA engineer

**Learn first:** the eight change steps and the Satir model. They make you better at every team change, not only improvement programmes.

**Practise this week:** take one small change you want (a pull-request checklist, for example). Write it as a mini-plan: an objective with a number, a pilot team, an indicator, a feedback route, and what will be different from earlier attempts.

**A mistake juniors make:** announcing a process change by e-mail and measuring success by "sent". Building processes is easy; deploying them is the challenge.

**How to show this at work:** volunteer to run your next retrospective's follow-up: track each action to done, publish the quick wins and report the indicator after two sprints.

**Career fit:** the certification assumes the Foundation and Advanced Test Manager certificates and years of testing experience, so use the material as a stretch goal rather than a first certificate [KB#882] [KB#883].

## 9. Exam preparation

Format: multiple choice 25 questions, 35 points, 45 minutes; two of three essays, 100 points, 90 minutes; 88 points to pass [KB#889] [KB#890] [KB#892]. The time split is nominal: each essay is about 45 minutes [KB#897].

**Study plan** (our suggestion, not an ISTQB figure). Hours are the training minutes divided by 25 and rounded [calc]. For the process chapter only the Part 2 objectives count; their training time is the sum of the guideline per level (K2 15, K4 75, K6 90 minutes [KB#911]) over the ten objectives, which is 420 minutes [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 6 Establishing, Acting, Learning | 17 [calc] | one full improvement plan, one weighted prioritisation, one pilot choice |
| 7 Organization and skills | 19 [calc] | one organization design, two skill assessments, one interview script |
| 8 Managing change | 11 [calc] | one eight-step change plan, one Satir analysis |
| 9 Critical success factors | 12 [calc] | two success-factor assessments with mitigations |
| 10 Life cycle models | 2 [calc] | agile and iterative contrasts |

**Spaced calendar, ten weeks** (our suggestion). About 8 hours a week [calc]. Recall cells of 15 minutes are taken from the week's hours: from week three redo the closed-book Recall prompts of an earlier week (one and three weeks back).

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 9 [calc] | chapter 6: policy and Establishing | none yet | the Try it blocks of chapter 6, part one |
| 2 | 8 [calc] | chapter 6: Acting and Learning | week 1 prompts | the Try it blocks of chapter 6, part two |
| 3 | 10 [calc] | chapter 7: organization and roles | week 1 and week 2 prompts | the Try it blocks of organization |
| 4 | 9 [calc] | chapter 7: skills | week 2 and week 3 prompts | the Try it blocks of skills |
| 5 | 11 [calc] | chapter 8 | chapters 6 and 7, mixed | the Try it blocks of chapter 8 |
| 6 | 12 [calc] | chapter 9 | chapter 8, then chapter 6 | the Now alone blocks so far |
| 7 | 2 [calc] | chapter 10 | chapters 7 to 9, mixed | none |
| 8 | 6 [calc] | none | the prompts of your weakest three chapters | the multiple-choice mock, then review every error |
| 9 | 6 [calc] | none | the objectives in your error log | essays 1 and 2, marked against the rubric |
| 10 | 5 [calc] | none | the error log only | essay 3, the official sample exam, then review |

**Error log** (copy it, one row per wrong answer or lost rubric point):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ctel-itp-itpi-__ | ITPI-_._._ | | |

**Ready when:** a fresh mock scores at least 20 of 25 [calc] (80%; this bank is easier than the real exam), twice, a week apart; each essay meets at least 80% of its rubric lines [needs: peer] (fallback: mark yourself line by line and re-read the key a day later); and no objective has two open rows in the error log. Then sit the official sample exam. A score on this bank is not a score on the exam.

**Traps in the wording.** "Create" (K6) wants a structure and content, not a description; "recommend" (K5) wants criteria, a decision and a justification; for Satir and Kübler-Ross items the correct answer almost always includes that the stages are not linear. Choose answers that name the scope and the sponsor. In the multiple-choice half look for the one answer that fits the stated scenario, not the one that is generally true.

Practice: the original bank is in `practice/ctel-itp-itpi.md`: 25 multiple-choice items sized as the multiple-choice part of the exam [KB#889], plus three scenario essays; its key, the reason for every wrong option and the essay rubrics are apart in `practice/ctel-itp-itpi.key.md`. The official sample exam (link only, not copied): Part 2 Sample Exam A questions (https://istqb.org/?sdm_process_download=1&download_id=3678) and answers (https://istqb.org/?sdm_process_download=1&download_id=3680), released 17 February 2022 [KB#918] [KB#919].

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. An improvement owner has funding for one project only and needs evidence before asking for more. Which approach fits? a) top-down   b) bottom-up   c) a strategic action plan for the whole organization   d) an Executive Council first

*Try it.* Taster 2. Which is a reason for a permanent Test Process Group rather than an ad-hoc group? a) an ad-hoc group has wider scope   b) a permanent group can control implementation until improvements are complete   c) a permanent group replaces the steering group   d) an ad-hoc group owns the process

*Try it.* Taster 3. Three weeks after a mandatory change a team lead says "this is worse than before, let us go back". Which statement is correct? a) the change has failed   b) the team is likely in chaos, and stages are not a linear timetable   c) the new status quo has been reached   d) the team must now be in denial

*Try it.* Taster 4. A pilot candidate is the easiest, smallest team, with a release in three months. Which factors does it violate most? a) realism and scalability   b) impact on current projects   c) risk of failure only   d) cost and benefit

*Try it.* Taster 5. A sponsor asks for a plan for a command-and-control organization with scripted tests. Which feature fits the culture best? a) only sprint retrospectives   b) a formal sponsor letter and a signed plan with stage gates   c) no written plan, only a backlog   d) removing all documents

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. A pilot-sized scope with a project team; proven results can feed a later top-down roll-out.
- 2: b. Ad-hoc groups have limited scope and may disband; a permanent group controls implementation and owns the process.
- 3: b. Chaos after the foreign element; the stages are not linear, so people may skip, repeat or reorder them.
- 4: a. An unrepresentative pilot may not scale to real projects.
- 5: b. Formal sponsorship and stage gates, a signed plan, results in the existing audit channel.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- ITPI-6.1.2: Try it: purpose "reduce production failures and release delay"; scope: the one product and its test levels; objective: median regression time down by a stated number of days, owner the test lead; derived from the overall test policy. Now alone: purpose, scope, three objectives with owners and dates, roles (sponsor, Test Process Group, working groups), measures, escalation, the link to the overall policy, and stage gates for the audit culture.
- ITPI-6.4.2: Try it: R-11 = 4 x 0.30 + 3 x 0.25 + 5 x 0.20 + 4 x 0.15 + 4 x 0.10 = 3.95 [calc]; R-12 = 3 x 0.30 + 3 x 0.25 + 2 x 0.20 + 2 x 0.15 + 3 x 0.10 = 2.65 [calc]; ranking R-03 4.35, R-05 4.00, R-11 3.95, R-12 2.65; dependency: R-11 needs the squads to agree the taxonomy. Now alone: any three scored items with totals computed from 0.40, 0.30, 0.20, 0.10, 0; after moving 10 points from link to duration the quick wins gain and the long-term items lose, so check whether the ranking flips.
- ITPI-6.4.5: Try it: bottom-up pilot of R-03 then top-down; objectives "regression within a stated number of days" and "smoke check run daily"; packages A (R-03, weeks 1 to 4) and B (R-05, months 2 to 4, after R-03); risk: key-person dependency, mitigation a named deputy. Now alone: all nine skeleton sections; a tactical plan of two quarters inside a strategic frame; the gate: pilot squad within target for two cycles.
- ITPI-6.5.2: Try it: X is not realistic (greenfield), Z has the wrong impact (release in two weeks, regulated); choose Y, a typical squad with a release in two months. Now alone: the typical squad between releases (realistic, low impact); reject the team of three (not scalable), the squad mid-release (impact) and the offshore team (risk), with parallel running as the mitigation.
- ITPI-7.1.2: Try it: rank (b) first, a permanent group of two part-timers with a manager as sponsor; (a) second, no owner; (c) last, too heavy for forty people. Now alone: a Management Steering Group with offshore delegates, a permanent Test Process Group and time-boxed working groups; an Executive Council only if the organization counts as very large, which you justify; the cost you accept is the permanent group.
- ITPI-7.1.4: Try it: chair the head of engineering; members a QA lead, two squad leads and the vendor's manager; a permanent Test Process Group of two or three; a working group "defect taxonomy" with an eight-week time box. Now alone: Executive Council yes (very large), steering group monthly, Test Process Group of five or six with training duty, working groups with charters, interface to the test policy owner, offshore feedback through steering delegates and a survey.
- ITPI-7.3.2: Try it: deficits in interviewing style (closed questions, verbatim questionnaire) and note-taking (laptop barrier); evidence: an observed mock interview and the notes; recommend coaching on open questions and a paper or mind-map alternative. Now alone: deficits in listening (fills silences), summarising and realism in promises; evidence: a mock interview and a review of earlier reports; do not make him lead assessor yet; coach and reassess.
- ITPI-7.3.3: Try it: "Tell me how testing went in the last release" and "what gets in the way?"; summary after the third answer; note-taking by key words or a mind map. Now alone: opening with confidentiality, two open questions, a summary, a check question and a consent sentence for recording with use and destruction.
- ITPI-7.3.4: Try it: escapes dipped then stepped up at the fourth release; coincidences: a team change or a new environment, not causes; evidence: escapes by module and by author. Now alone: the fall is real in the data; the cause is not shown: doubling the team, new modules and new tools coincide; five data points are too few for strong statistics.
- ITPI-8.2.2: Try it: step 1 baseline of rework from different "done" definitions, owner sponsor, week 1, indicator management attendance; step 2 name the Test Process Group and a champion per squad, owner QA lead, week 2, indicator champions named; step 6 first squad meeting the shared definition, owner Test Process Group, week 8, indicator recognition message; risk line: squads with their own definition. Now alone: a table of eight rows with owner, date, indicator, and a risk line for the resisting squad.
- ITPI-8.3.2: Try it: silent follower: possible compliance or withdrawal, to be checked; arguing team: anger in chaos; script writer: experimentation, a transforming idea; you cannot conclude any order or timetable. Now alone: likely chaos; the wrong inference is that the change failed; look for a transforming idea (someone experimenting) and for evidence that practice and integration has begun.
- ITPI-8.3.3: Try it: passive acceptance without ownership; recommend a say in the content (high), pilot data (high), a champion (medium); do not send another reminder. Now alone: seniors given a design role (high), pilot evidence (high), juniors as champions (medium), anonymous feedback (medium); the risk is that the seniors' opposition spreads if they are ignored.
- ITPI-9.1.2: Try it: no formal project (high), objective "better quality" is not measurable (high), no time budget (high), previous failure means resistance (medium to high); evidence for each from the facts given. Now alone: new sponsor (medium), pilot team strong (low), consultant owns the plan (high), audit in month four (high), development entry criteria (high); the highest is the consultant owning the plan.
- ITPI-9.1.3: Try it: ring-fence testers' time in the plan, owner the head of engineering, before the start; re-announce the change as a sponsored project with the manager co-signing, owner the sponsor, week 1; reject a heroic overtime request. Now alone: order consultant ownership first (pair with an internal owner), then development entry criteria (a joint working group), audit month four (schedule the pilot before it), new sponsor (a briefing in week 1); name the residual risk after each.
- ITPI-9.2.2: Try it: informal sponsorship by a short message, sprint-length retrospectives, a backlog of improvements in the existing tool; the manifesto value flexibility over detailed processes. Now alone: a joint sponsor pair, a pilot team mixing both sides, shared vocabulary defined first, retrospectives at phase and sprint level, metrics in the format each side reads, and "our procedures" language instead of "their" or "your".

## 10. Sources
1. ISTQB, Certified Tester Expert Level Implementing Test Process Improvement (CTEL-ITP-ITPI) certification page — https://istqb.org/certifications/certified-tester-expert-level-implementing-test-process-improvement-ctel-itp-itpi/ — retrieved 2026-10-16 — supports [KB#878] [KB#879] [KB#880] [KB#881] [KB#882] [KB#883] [KB#888] [KB#902].
2. ISTQB, Certified Tester Expert Level Syllabus, Improving the Testing Process (Implementing Improvement and Change), 2011 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3677 — retrieved 2026-10-16 — supports [KB#884] [KB#885] [KB#886] [KB#887] [KB#911] [KB#912] [KB#913] [KB#914] [KB#915] [KB#916] [KB#917] and the objective entries of section 3. The explanations in section 4 follow the syllabus text for chapters six to ten.
3. ISTQB, Expert Level Exam Structure and Rules v2.32 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3834 — retrieved 2026-10-16 — supports [KB#889] [KB#890] [KB#891] [KB#892] [KB#893] [KB#894] [KB#895] [KB#896] [KB#897] [KB#898] [KB#899] [KB#900] [KB#901] [KB#903] [KB#1937] [KB#1938].
4. ISTQB, CTEL-ITP Part 2 Sample Exam A questions v1.1 (link only) — https://istqb.org/?sdm_process_download=1&download_id=3678 — retrieved 2026-10-16 — [KB#918] [KB#925]; answers v1.1 — https://istqb.org/?sdm_process_download=1&download_id=3680 — [KB#919].
5. ISTQB, Expert Level Certification Extension Process v1.1 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3685 — retrieved 2026-10-16 — supports [KB#920] [KB#921] [KB#922] [KB#923].

## Recall sheet
Closed-book prompts per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 6: Establishing, Acting and Learning** [KB#904]

- a) Name the key elements of an improvement policy. [obj: ITPI-6.1.1] [KB#1358]
- b) Name the three IDEAL activities of Establishing. [obj: ITPI-6.4.1] [KB#1368]
- c) Name the criteria for setting priorities. [obj: ITPI-6.4.2] [KB#1369]
- d) Give two features of top-down and two of bottom-up. [obj: ITPI-6.4.3] [KB#1370]
- e) What distinguishes a strategic from a tactical action plan? [obj: ITPI-6.4.4] [KB#1371]
- f) Name the planning activities that fill an improvement plan. [obj: ITPI-6.4.4] [KB#1371]
- g) Name the four IDEAL activities of Acting. [obj: ITPI-6.5.1] [KB#1373]
- h) Name the four pilot-selection factors. [obj: ITPI-6.5.2] [KB#1374]
- i) Name the IDEAL activities of Learning. [obj: ITPI-6.6.1] [KB#1375]
- j) Who usually manages the retrospectives, and in what form?

**Chapter 7: Organization, Roles and Skills** [KB#905]

- a) Name three reasons for a permanent Test Process Group. [obj: ITPI-7.1.1] [KB#1376]
- b) Name the three entities of the IDEAL improvement organization.
- c) Name two problems of off-shore or outsourced improvement. [obj: ITPI-7.1.3] [KB#1378]
- d) What limits a test process improver? [obj: ITPI-7.2.1] [KB#1380]
- e) Which skills belong to both improver and assessor? [obj: ITPI-7.3.1] [KB#1381]
- f) Name the six steps of the interview process. [obj: ITPI-7.3.3] [KB#1383]
- g) Name the four abilities of emotional intelligence.
- h) Name the effective and the ineffective inner people.
- i) Give two indicators of codependent behaviour.
- j) Name three presentation tips. [obj: ITPI-7.3.5] [KB#1385]
- k) Name the steps of the persuasion technique. [obj: ITPI-7.3.6] [KB#1386]

**Chapter 8: Managing Change** [KB#906]

- a) Name the four groups of the eight-step change process. [obj: ITPI-8.2.1] [KB#1387]
- b) Which steps need a champion and which an improvement team?
- c) Name the components of the Satir model.
- d) Name four of the Kübler-Ross stages.
- e) What do reactions to change depend on? [obj: ITPI-8.3.1] [KB#1389]
- f) Why are stages not a timetable?

**Chapter 9: Critical Success Factors** [KB#907]

- a) Name three "getting started" factors. [obj: ITPI-9.1.1] [KB#1392]
- b) Name three "getting the job done" factors.
- c) Name the five values of the Test Process Improvement manifesto. [obj: ITPI-9.2.1] [KB#1395]
- d) Which cultures suit the manifesto?
- e) What is the role of consultants?
- f) Why must development and test maturity stay in step?

**Chapter 10: Adapting to Different Life Cycle Models** [KB#908]

- a) What influences how improvement is organized? [obj: ITPI-10.1.1] [KB#1397]
- b) Name two features of improvement in agile environments. [obj: ITPI-10.1.2] [KB#1398]
- c) Where do feedback loops sit in a sequential model? [obj: ITPI-10.1.3] [KB#1399]
- d) Give an example of a model that needs adapting for agile. [obj: ITPI-10.1.4] [KB#1400]
- e) Does a target maturity level dictate a life cycle?

## Recall answers
Cover this part until you have answered.

**Chapter 6** [KB#904]

a) purpose and business goals; scope; objectives with owner and date; roles; measures; escalation; links to wider initiatives; b) set priorities; develop the approach; plan the actions; c) duration; implementation risk; cost and benefit; link to objectives; leverage; d) top-down: several projects, dedicated owner, formal; bottom-up: one or two projects, project team, prototype; e) strategic spans three to five years and the organization; tactical is a year or less and details the group's work; f) agree measures; set indicators; package related improvements; link issues to recommendations; decide the approach; schedule; form teams; assign tasks; document; g) create the solution; pilot it; refine it; implement it; h) realism; scalability; impact on current projects; risk of failure; i) analyze and validate; propose future solutions; j) the organization or person who implemented the improvement, typically as workshops

**Chapter 7** [KB#905]

a) wider scope; control until improvements are complete; skills concentrated; process owner and channel; higher maturity indicator; b) Executive Council; Management Steering Group; Technical Working Group; c) different maturity of the teams; clashes of culture and communication; d) the improver's influence: other groups may control their own testing; e) interviewing; listening; presentation and reporting; analytical; note-taking; f) open; ask; listen; summarize; check; close; g) perceiving, using, understanding and managing emotions; h) effective: natural child, adult, nurturing parent; ineffective: critical parent, rebellious child, compliant child; i) "I do my best"; "never mind"; denial of risk; calling wrong behaviour normal; j) be selective; be specific; be realistic about time; talk the managers' language; anticipate questions; k) set objectives; select audience; choose approach; use a hook; know the subject; ask for the objective

**Chapter 8** [KB#906]

a) set the stage; decide what to do; make it happen; make it stick; b) step two builds the guiding team with champions; step seven needs a separate improvement team; c) old status quo; foreign element; chaos; transforming ideas; practice and integration; new status quo; d) denial; anger; bargaining; depression; acceptance; e) previous experience of change, attitude, trust in the organization, ownership of the change; f) people may skip, repeat or reorder stages

**Chapter 9** [KB#907]

a) measurable objectives; sponsorship; formal project; time scheduled; ambition mapped to maturity; change process; b) short cycles; targets each cycle; process ownership; monitoring; testers involved; resistance managed; c) flexibility over detailed processes; best practices over templates; deployment over process orientation; reviews over quality assurance departments; business-driven over model-driven; d) team-driven, agile organizations with exploratory testing; e) knowledge and skills, without taking full responsibility; f) to avoid process inconsistencies

**Chapter 10** [KB#908]

a) management culture, life cycle model, test approach; b) self-managing teams; short Deming cycles and cause-effect diagrams; retrospectives each sprint; c) at phase ends as verification and validation; d) a content model with a sequential emphasis; e) no
