# Certified Tester Quality in DevOps (CT-QDO) — v1.0

> **Status:** current as far as the issuer's page shows: it offers "CT-QDO Syllabus v1.0" for download [KB#806], and a text search of the fetched page found no retirement or replacement notice (a search, not a verified entry). The syllabus is Version 1.0, a General Release dated 2026/04/17, and its revision history lists only v1.0 [KB#805]. **Name resolution:** ISTQB has exactly one matching product, "Certified Tester Quality in DevOps (CT-QDO)"; the syllabus title is "Quality in DevOps (CT-QDO) Syllabus" [KB#804]. It is a new certification, so few third-party books or courses exist yet.
> **Level:** Specialist   ·   **Last checked:** 2026-10-16

> **By the end you can**
> - recall the exam facts: 40 questions, 45 points, 30 points to pass, 60 minutes [KB#808] [KB#809] [KB#810] [KB#811]
> - explain DevOps, the wall of confusion, CALMS, the three ways and the DORA metrics, and where QA fits (K2)
> - distinguish DevOps roles, SRE service levels and team patterns and anti-patterns (K2)
> - implement quality assurance activities in a DevOps context and a CI/CD pipeline, step by step (K3)
> - implement uniform quality reporting from automated and manual results, and prepare API and contract testing (K3)
> - explain test data, environments, regression, exploratory and crowd testing in a pipeline, and apply quality hunting (K2 and K3)
> - recall the tool categories, release strategies, infrastructure as code, feature toggles, branching, chaos engineering, telemetry, SBOM and containers (K1 and K2)

## 1. At a glance
| Item | Value | Source |
|---|---|---|
| Official name / version / release date | Certified Tester Quality in DevOps (CT-QDO) [KB#804]; syllabus Version 1.0, General Release dated 2026/04/17 [KB#805] | [KB#804] [KB#805] |
| Prerequisite | ISTQB Certified Tester Foundation Level (CTFL) v4.0 or previous versions; the syllabus entry criteria are a CTFL certificate and an interest in software testing and DevOps, with six months of experience as a system or user acceptance tester or as a developer and an accredited course strongly recommended | [KB#807] |
| Exam | 40 questions [KB#808] · 45 points [KB#809] · pass mark 30 points [KB#810] · 60 minutes, plus 25% extra time for non-native-language candidates [KB#811] | [KB#808] [KB#809] [KB#810] [KB#811] |
| Pass rule | 30 / 45 = 66.7% [calc] | [KB#810] [KB#809] |
| Minimum training time | 20.2 hours of instruction over at least three days, across four chapters [KB#812] | [KB#812] |
| Business outcomes | nine, QDO-BO1 to BO9 [KB#813] | [KB#813] |
| Learning objectives | 43 in total: 10 K1, 28 K2, 5 K3 (counted from this page's objective entries, section 3 [calc]); the levels are K1, K2 and K3 | [calc] |
| Official sample exam | "CT-QDO Sample Exam Questions v1.0" and "CT-QDO Sample Exam Answers v1.0" are listed on the ISTQB page | [KB#819] |

Not confirmed: the exam fees, the group structure of the official exam table (which objectives share one question), and the points of each individual question (the 45 points on 40 questions would match if each K3 question were worth two points: 9 + 26 + 5 x 2 = 45 [calc]).

## 2. Who it is for, and how to study this page
CT-QDO is for anyone at the intersection of quality and DevOps: testers, test analysts, test automation engineers, test managers, quality leads, developers, DevOps engineers, site reliability engineers, operations engineers, scrum masters and product owners [KB#807]. DevOps teams own quality collectively, and this syllabus gives them a common language. For a fresh QA engineer in a team that deploys weekly or daily, it explains where your work sits in the pipeline: not as the final gate but as a set of activities at every stage, from user-story refinement to production monitoring. It is also the best syllabus to prepare for interviews about CI/CD, release strategies and "what does QA do in DevOps?".

How to study this page:
1. Read the At a glance and Syllabus map sections once to see the shape; the automation and manual tasks chapter carries the most exam weight.
2. Work through the Core concepts section chapter by chapter. Every objective has its own heading with its id, so a bank item can point straight to it.
3. Do the Worked example, Try it and Now alone blocks with a pencil; check them against the Answer key in section 9 only afterwards.
4. Sit the practice bank (practice/ct-qdo.md) against the clock, log every error by objective in the error log of section 9, and finish with the Recall sheet at the end of this page, closed-book. The calendar in section 9 says when.

## 3. Syllabus map
Minutes are the minimum accredited-training time per chapter; they also show where the exam weight sits. All sections are examinable except the introduction, the hands-on objectives and the appendices, and the keywords under the chapter headings are examinable (their exact K-level is not confirmed here).

| Ch. | Title | Minutes | Share of 1210 [calc] | Exam questions |
|---|---|---|---|---|
| 1 | Fundamentals of DevOps | 140 [KB#814] | 11.6% [calc] | 8 [KB#1910] |
| 2 | Quality Assurance (QA) and Testing in DevOps | 360 | 29.8% [calc] | 9 [KB#1911] |
| 3 | Automated and Manual Tasks in DevOps | 510 [KB#816] | 42.1% [calc] | 13 [KB#1912] |
| 4 | Tools and Practices in DevOps | 200 [KB#817] | 16.5% [calc] | 10 [KB#1913] |

The minutes sum to 1210 [calc], which is the 20.2 hours of. The exam-questions column and the K-level split of each chapter are quoted from the sentences of the Exam Structures & Rules tables ("There is a total of N questions required for Chapter k"), one entry per chapter [KB#1910] [KB#1911] [KB#1912] [KB#1913]. The K totals are their sums: K1 = 9, K2 = 26, K3 = 5 [calc]. Which objectives share one exam question cannot be read cleanly from the table text, so it is not confirmed.

Every learning objective of the syllabus, with its level and its verified entry:

| Objective | Level | Learning objective | Source |
|---|---|---|---|
| QDO-1.1.1 | K1 | Recall key concepts of DevOps | [KB#1633] |
| QDO-1.1.2 | K1 | Recall the wall of confusion concepts in DevOps | [KB#1634] |
| QDO-1.1.3 | K2 | Explain DORA metrics of delivery performance and operational performance | [KB#1635] |
| QDO-1.1.4 | K2 | Differentiate the elements of CALMS in terms of quality assurance | [KB#1636] |
| QDO-1.1.5 | K2 | Explain how quality assurance supports the three ways of DevOps | [KB#1637] |
| QDO-1.1.6 | K2 | Explain the benefits, risks, and pitfalls of DevOps | [KB#1638] |
| QDO-1.2.1 | K2 | Distinguish the DevOps team roles | [KB#1639] |
| QDO-1.2.2 | K2 | Explain the concept of site reliability engineering (SRE) related to DevOps | [KB#1640] |
| QDO-1.2.3 | K2 | Distinguish the different DevOps team patterns and anti-patterns | [KB#1641] |
| QDO-2.1.1 | K3 | Implement quality assurance activities in a DevOps context | [KB#1642] |
| QDO-2.1.2 | K2 | Compare test objectives that support DevOps with sequential development models and Agile software development | [KB#1643] |
| QDO-2.1.3 | K2 | Explain continuous testing in a DevOps context | [KB#1644] |
| QDO-2.1.4 | K2 | Explain how pull requests support quality | [KB#1645] |
| QDO-2.2.1 | K2 | Explain quality assurance and testing in continuous discovery and its practices | [KB#1646] |
| QDO-2.2.2 | K2 | Explain quality assurance and testing in continuous integration and its practices | [KB#1647] |
| QDO-2.2.3 | K2 | Explain quality assurance and testing in continuous delivery and its practices | [KB#1648] |
| QDO-2.2.4 | K2 | Explain quality assurance and testing in continuous deployment and its practices | [KB#1649] |
| QDO-2.2.5 | K2 | Explain quality assurance and testing in release on demand and its practices | [KB#1650] |
| QDO-2.2.6 | K3 | Apply quality assurance and testing knowledge to implement a CI/CD pipeline | [KB#1651] |
| QDO-3.1.1 | K2 | Explain how a single source of truth for testware supports quality assurance | [KB#1652] |
| QDO-3.1.2 | K2 | Explain how automation supports traceability between the test basis and testware | [KB#1653] |
| QDO-3.1.3 | K3 | Implement uniform quality reporting practices in the CI/CD pipeline with information from both automated testing and manual testing | [KB#1654] |
| QDO-3.1.4 | K2 | Explain the benefits of test data management automation | [KB#1655] |
| QDO-3.1.5 | K2 | Explain the benefits of statistical analysis of test results over long periods of time | [KB#1656] |
| QDO-3.1.6 | K2 | Explain the benefits of standardized, controlled, and automated test environment management | [KB#1657] |
| QDO-3.2.1 | K2 | Explain how regression testing integrates into various CI/CD pipeline activities | [KB#1658] |
| QDO-3.2.2 | K3 | Prepare API testing | [KB#1659] |
| QDO-3.2.3 | K2 | Compare the extent of test automation in DevOps to Agile software development and sequential development models | [KB#1660] |
| QDO-3.3.1 | K2 | Give examples of manual testing for a DevOps organization | [KB#1661] |
| QDO-3.3.2 | K2 | Explain how exploratory testing can work with a CI/CD pipeline | [KB#1662] |
| QDO-3.3.3 | K2 | Explain how crowd testing can support the culture of feedback | [KB#1663] |
| QDO-3.3.4 | K3 | Apply quality hunting events to support the culture of learning | [KB#1664] |
| QDO-4.1.1 | K1 | Recall the capabilities of tools in DevOps | [KB#1665] |
| QDO-4.1.2 | K2 | Explain the tools supporting quality assurance and testing in DevOps | [KB#1666] |
| QDO-4.2.1 | K1 | Recall the non-testing activities within the CI/CD pipeline | [KB#1667] |
| QDO-4.2.2 | K2 | Explain the different key release strategies in DevOps | [KB#1668] |
| QDO-4.2.3 | K2 | Summarize the concepts of infrastructure as code | [KB#1669] |
| QDO-4.2.4 | K1 | Recall feature toggles as a way to separate deployment from release | [KB#1670] |
| QDO-4.2.5 | K1 | Recall branching strategies | [KB#1671] |
| QDO-4.2.6 | K1 | Recall chaos engineering | [KB#1672] |
| QDO-4.2.7 | K1 | Recall telemetry and observability | [KB#1673] |
| QDO-4.2.8 | K1 | Recall software bill of materials to support configuration management | [KB#1674] |
| QDO-4.2.9 | K1 | Recall containerization | [KB#1675] |

## 4. Core concepts, explained
Each objective has its own heading with its id and level, so a bank item can refer to it, and its first line cites the verified syllabus entry. The text after that line is our explanation of the syllabus, not its wording. Each syllabus part opens with its length, its share of the exam and an often-confused table: the exam swaps these pairs on purpose, so learn each pair side by side. The applied (K3) objectives carry a Worked example, a Try it and a Now alone block, in that order; their answers are in the Answer key of the Exam preparation section.

**Chapter 1: Fundamentals of DevOps (140 minutes) [KB#814]; exam: 8 questions, K1 = 2, K2 = 6, K3 = 0, K4 = 0 [KB#1910]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| QA / QE | Quality assurance is all activities giving confidence that quality requirements will be met; quality engineering is all quality-related activities that make the software meet the customer's needs, so it is the wider term. |
| DevOps / framework, role or team | DevOps is a culture of collaboration, communication and continuous improvement; it is not a framework, standard, role, separate team, tool or goal. |
| Throughput / stability metrics | Change lead time and deployment frequency measure throughput; change fail percentage and failed deployment recovery time measure stability. |
| Delivery metrics / reliability | The four delivery metrics relate to the process; reliability (availability, latency, performance efficiency, scalability) relates to software in use. |
| SLA / SLO / SLI | The agreement is the binding commitment, the objective is the target value or range, the indicator is the measure. |
| Team pattern / anti-pattern | Patterns are collaboration, shared ops responsibilities and an SRE team; anti-patterns are silos, "Dev does not need Ops" and DevOps as a tools team. |

### QDO-1.1.1 Recall key concepts of DevOps (K1) {#QDO-1.1.1}
Syllabus objective [KB#1633].

DevOps stands for "Development and Operations": people working together to build, deliver and run software. Beyond writing code it covers analysis, continuous integration, functional and non-functional testing (especially security), deployment, delivery, release, infrastructure management, maintenance and production monitoring, and success is measured by delivery outcomes and by use of the right quality software. DevOps is a culture promoting collaboration, communication and continuous improvement, not a framework, standard, role, function, separate team, tool or goal. It strongly advocates automation and monitoring at all phases, often as CI/CD pipelines. The principles are customer-centric action, create with the end in mind, end-to-end responsibility, cross-functional autonomous teams, continuous improvement and automate everything you can. DevOps is usually drawn as an infinity loop: continuous discovery, continuous integration, continuous delivery, continuous deployment and release on demand.

### QDO-1.1.2 Recall the wall of confusion concepts in DevOps (K1) {#QDO-1.1.2}
Syllabus objective [KB#1634].

The wall of confusion is the separation between development and operations in sequential models. Development wants to change the software continuously; operations prefer stability. The result is silos with conflicting goals, little communication, manual processes and inconsistent environments. QA and testing traditionally sit on the development side of the wall. DevOps breaks the wall down by integrating the teams, improving communication and collaboration, and leadership removes inefficient processes and prevents blame culture by stressing shared responsibility. Testing across both Dev and Ops is a key factor in breaking the wall, and the same applies to other silos such as security, business analysis or usability.

### QDO-1.1.3 Explain DORA metrics of delivery performance and operational performance (K2) {#QDO-1.1.3}
Syllabus objective [KB#1635].

The DORA research gives four delivery metrics. **Throughput:** change lead time (code commit to successful production deployment; short for high performers) and deployment frequency (high for high performers). **Stability:** change fail percentage (share of deployments causing production failures that need a hotfix or rollback; small for high performers) and failed deployment recovery time (short for high performers). High performers score well on all four, which needs test automation, CI/CD automation, collaboration, test-first approaches, the whole-team approach, well-chosen deployment strategies and continuous monitoring. DORA added reliability (availability, latency, performance efficiency, scalability) as an indicator of operational performance: the four metrics relate to process, reliability relates to software in use. QA contributes to reliability through test-first approaches, non-functional testing, chaos engineering and quality hunting [KB#820].

*Worked example.* In 30 days a team deployed 40 times, 6 deployments failed, recovery times were 25, 90, 40, 15, 60 and 35 minutes, and 12 sampled changes had commit-to-production times of 4, 6, 3, 22, 5, 7, 3, 9, 48, 6, 4 and 5 hours.
- Deployment frequency = 40 / 30 days = 1.33 deployments per day.
- Change lead time: sorted 3, 3, 4, 4, 5, 5, 6, 6, 7, 9, 22, 48; median = (5 + 6) / 2 = 5.5 hours; the mean (about 10.2 hours) is skewed by the outlier, so report the median or the distribution.
- Change fail percentage = 6 / 40 = 15%.
- Failed deployment recovery time: sorted 15, 25, 35, 40, 60, 90; median = (35 + 40) / 2 = 37.5 minutes.
- How QA moves the numbers: automated tests in the pipeline shorten lead time and raise frequency; better coverage and release strategies lower the fail percentage; rollback tests, feature toggles and monitoring shorten recovery time.

### QDO-1.1.4 Differentiate the elements of CALMS in terms of quality assurance (K2) {#QDO-1.1.4}
Syllabus objective [KB#1636].

CALMS is the framework assessing an organisation's ability to adopt DevOps and measuring success during a transformation [KB#821]. **Culture:** changing processes and tools is not enough; teams own quality together and testing is inside the team. **Automation:** automate as much as possible in the pipeline (build, deployment, provisioning, static analysis, tests, "everything as code") to push small changes continuously and speed up feedback. **Lean:** remove waste and make testing not a bottleneck; rethink when and how testing is done. **Measurement:** actionable metrics on quality and efficiency to improve products and the lifecycle. **Sharing:** an open culture of sharing challenges, successes and good practices; QA creates information to share, such as feedback from automated tests on functionality and testability. Other versions exist, such as CALMR in SAFe with R for recovery.

### QDO-1.1.5 Explain how quality assurance supports the three ways of DevOps (K2) {#QDO-1.1.5}
Syllabus objective [KB#1637].

The three ways come from "The Phoenix Project" [KB#821]. **Flow:** work moves quickly from development to operations with few handovers, small batches and no bottlenecks; QA supports it by test-first approaches. **Feedback loop:** fast and continuous feedback detects and fixes issues early; QA supports it by continuous test automation, standardised pre-production environments and monitoring that gathers real usage data. **Continuous learning and experimentation:** a culture of improvement, calculated risk-taking and learning from success and failure; QA supports it by targeted testing of new features, organised quality events such as quality hunting and comprehensive regression testing.

### QDO-1.1.6 Explain the benefits, risks, and pitfalls of DevOps (K2) {#QDO-1.1.6}
Syllabus objective [KB#1638].

Benefits include assessing quality at every phase, early and frequent feedback, on-time delivery at lower cost, faster response to change and faster recovery from production failures, better time to market, faster scaling through infrastructure as code, better collaboration, less stress from frequent small releases, fewer vendor and third-party issues and better return on test automation. Risks and pitfalls: lacking management support; removing or replacing Ops instead of transforming it; replacing Agile instead of extending it; believing there is one way to do DevOps; DevOps as a job title only; creating a DevOps team while other teams do not change; cutting people through automation instead of making people more efficient; buying pipeline tools and forgetting cultural change; a pipeline with little or no test automation; using only automated testing where manual testing would help.

### QDO-1.2.1 Distinguish the DevOps team roles (K2) {#QDO-1.2.1}
Syllabus objective [KB#1639].

A role is a set of responsibilities and tasks, not necessarily a job title. The core roles of a cross-functional DevOps team are business analyst, developer, tester and operations engineer, often supported by a product owner and a scrum master. All members are responsible for quality engineering. Members choose any task that fits their skills, may have several roles over time or in parallel and may pair on a task. The team holds all skills needed so it still functions when a member is unavailable. Some specialised tasks (such as setting up the platform) may go to a platform team that offers self-service tools and reliable infrastructure. Any work product is handled by at least two people, for example through pull requests; any member may be author, contributor or reviewer [KB#822].

### QDO-1.2.2 Explain the concept of site reliability engineering (SRE) related to DevOps (K2) {#QDO-1.2.2}
Syllabus objective [KB#1640].

SRE applies software engineering to IT operations and infrastructure; it originates at Google. Its main goal is maintaining service reliability by balancing release velocity with stability, usually through automation, monitoring and proactive capacity planning, with automated feedback loops keeping systems within defined service levels. Customer and supplier formalise service levels in service level agreements (SLAs), which are binding commitments. Service level objectives (SLOs) describe what the system must comply with and include a target value or range; service level indicators (SLIs) are quantitative measures used to decide whether SLOs are met. SLIs are measured through testing during development and through monitoring (observability and telemetry) in operations, and automated regression runs measure SLIs at pipeline stages [KB#822]. SRE follows three phases: plan and design the infrastructure, implement and deploy it, then operate, maintain and optimise it.

*Worked example.* An SLO of 99.9% availability over 30 days allows 30 x 24 x 60 x 0.001 = 43.2 minutes of unavailability. The SLI is the measured availability from monitoring; if it reads 99.95%, the SLO is met and the SLA, which is built on it, is not at risk.

### QDO-1.2.3 Distinguish the different DevOps team patterns and anti-patterns (K2) {#QDO-1.2.3}
Syllabus objective [KB#1641].

The structure depends on software complexity (higher complexity encourages silos), technical leadership and its ability to set a shared goal, the readiness of IT operations to change and the skills to lead the transformation. Three team topologies, listed without preference [KB#822]: **Dev and Ops collaboration** (smooth cooperation, each learns the basics of the other, needs a shared goal and cultural change); **fully shared ops responsibilities** (operations people integrated into the Dev teams, the building team also runs the feature); **SRE team** (Dev teams provide test evidence that their work products meet the SRE team's standards without being directly involved in operations; this pattern can slip into anti-patterns). Anti-patterns: **Dev and Ops silos** ("over the wall", "done" means feature complete and not released), **"Dev does not need Ops"** (new cloud-based Dev teams think so) and **DevOps as a tools team** (a separate team builds the tooling without integration into daily practice).

**Chapter 2: Quality Assurance (QA) and Testing in DevOps (360 minutes) [KB#812]; exam: 9 questions, K1 = 0, K2 = 7, K3 = 2, K4 = 0 [KB#1911]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Continuous delivery / continuous deployment | In delivery a person decides whether to deploy; in deployment every change that passes the automated tests goes to production with no human decision. |
| Deployment / release | Deployment puts software in production; release gives users access; release on demand decouples them with feature management. |
| Commit stage / acceptance stage | The commit stage tests at the technical level (compile, low-level tests, static analysis); the acceptance stage tests conformity to the specification and user needs. |
| Blue-green / canary | Blue-green swaps two identical environments after testing; canary exposes a small subset of users first and widens. |
| Dark launch / A/B testing | A dark launch runs the feature in production unseen by users; A/B testing shows variants to different user segments and compares metrics. |
| Quality policy / test policy | Both are overarching guidelines and may be combined in one document; the policies cover roles, organisation of teams and implementation. |

### QDO-2.1.1 Implement quality assurance activities in a DevOps context (K3) {#QDO-2.1.1}
Syllabus objective [KB#1642].

DevOps builds quality in from the start ("right first time"), as an elaboration of the Agile mindset. A team implements activities for built-in quality and for information about the achieved level, supported by a documented quality policy and test policy. They are grouped by three aspects of quality. **Products:** business value as the main goal, architecture that enables productivity, correct functional and non-functional characteristics, and preventive (collaborative story writing, pair programming) and detective (static and dynamic testing) activities across the lifecycle. **Processes:** fully integrated monitoring, controlling, reporting and alerting of indicators for value and quality, a risk-based approach to effort and scheduling, the infrastructure and tooling for quality engineering in the pipeline, and continuous improvement. **People:** hypothesis-driven development, a collaborative working environment and a focus on continuous improvement. The policies describe the roles and responsibilities of cross-functional teams, may be based on product risk analysis, the test pyramid and the testing quadrants, and result in a QE strategy; the principles are a test-first approach and "automate everything you can".

*Worked example.* A team of seven builds a booking service and must produce a QE overview.
- Products: acceptance criteria written by specification by example in refinement (preventive); unit and component tests in the commit stage; exploratory charters for usability (detective).
- Processes: a dashboard showing build success rate and test results per stage; alerts on error-rate spikes in production; the pipeline definition stored with the code; a retrospective every two weeks that reviews one metric.
- People: each story states a hypothesis ("we believe a saved card will lift checkout completion; we proceed when completion rises 5%"); pull requests reviewed by two members; pairing on risky changes.
- Policy: one combined quality and test policy of one page: test first, automate what you can, roles shared by the cross-functional team.
*Try it.* A five-person team runs a mobile app and has no policy, no monitoring and a manual release every month. Finish: one preventive activity and one detective activity for products, two process activities, and one people practice. Name the first work product you would write.

*Now alone.* A payments team has an end-of-iteration test phase run by a separate test group. Describe the QA activities you would move or add for each of the three aspects (products, processes, people) and the metric that shows the change worked.

### QDO-2.1.2 Compare test objectives that support DevOps with sequential development models and Agile software development (K2) {#QDO-2.1.2}
Syllabus objective [KB#1643].

The three ways require a fully integrated approach: quality is built in and testing tells whether the right level is delivered at the right moment. In sequential models testing happens at separate levels, by specialised test teams. In Agile the team tests to confirm that a story is done and acceptance criteria are met; deferring test tasks to the end of an iteration causes inefficiency and risk. DevOps extends this: every work product is independently finished and delivered, and testing is an integral part of development. Test objectives are similar in all three (information about quality to build confidence), but Agile and DevOps also need early and continuous feedback. Automation differs: sequential teams can succeed without automated test execution; Agile automates mostly regression; DevOps automates all test levels and types, because automation is essential for flow. Manual testing, especially exploratory, remains necessary: some aspects (usability) are hard to assess automatically and some stakeholders want to see the results themselves.

### QDO-2.1.3 Explain continuous testing in a DevOps context (K2) {#QDO-2.1.3}
Syllabus objective [KB#1644].

Continuous testing integrates test activities throughout the lifecycle, from concept to production and beyond, instead of a separate phase. Principles: **test early and often** (assess and report quality early, reduce cost and impact of defects); **cross-functional collaboration** (quality is everyone's responsibility, like the whole-team approach); **automation and tooling integration** (quick feedback and consistency from automated tests in the pipeline); **production monitoring and observability** (extend testing into production, track performance, detect anomalies, gather user behaviour); **adaptive improvement** (use data and feedback from test activities to refine test strategies). The framework example is holistic testing by Gregory and Crispin.

### QDO-2.1.4 Explain how pull requests support quality (K2) {#QDO-2.1.4}
Syllabus objective [KB#1645].

A pull request (PR), also called a merge request, is an agreement that the author asks one or more team members to review the code before it merges into the main branch; a branch is a separate line of development in version control. PRs support quality by encouraging collaboration and knowledge sharing, by acting as a quality gate that starts an automated test run in the pipeline, by enforcing coding standards through manual review supported by static analysis, by improving traceability (a clear history of changes and decisions), by limiting the amount of change and risk through small changes, by ensuring only approved changes enter the main branch, and by promoting accountability, including review by all teams affected.

### QDO-2.2.1 Explain quality assurance and testing in continuous discovery and its practices (K2) {#QDO-2.2.1}
Syllabus objective [KB#1646].

Continuous discovery is the practice of frequently discovering and evaluating customer and stakeholder needs and ideas to decide what value to build next. Three activities: **discover** (new features that solve stakeholder problems, validated by interviews or quick UX prototypes), **plan** (quality characteristics and risks of the feature, sliced into smaller stories incrementally) and **understand** (a shared view of each story; a test-first approach with ATDD or BDD and specification by example, the definition of ready, and a common definition of done). Having DoR and DoD checklists defined, agreed and followed is a QA best practice.

### QDO-2.2.2 Explain quality assurance and testing in continuous integration and its practices (K2) {#QDO-2.2.2}
Syllabus objective [KB#1647].

For each merged change, CI builds the whole software and runs a comprehensive set of automated static and dynamic tests. If the build or the tests fail, everybody stops and fixes it at once ("stop-and-fix", a lean quality aspect); the fix may be a rollback. The goal is software always in a working, potentially shippable state, which is a statement about quality, not value. Practices: everything in configuration management (test scripts, deployment scripts, test data, environment configuration), automation scripts that ease investigating failures, and small incremental changes. The CI pipeline has two parts [KB#824]: the **commit stage** (compilation, low-level automated tests, static analysis; code review usually after it passes) and the **automated acceptance stage** (conformity to the specification and user needs, any test types, parallel runs). With several teams, each has its own CI part connected to a common organisational CD part.

### QDO-2.2.3 Explain quality assurance and testing in continuous delivery and its practices (K2) {#QDO-2.2.3}
Syllabus objective [KB#1648].

Continuous delivery keeps the software always in a deployable state, including for production; whether it is deployed is a person's decision based on test results and readiness assessments. After the CI stages the software goes to production-like test environments for further testing, with test automation, experience-based techniques or both; smoke tests after each deployment check that it succeeded; tests may run on several environments in parallel. QE practices: deployment automation (consistency, compliance, audit trail), standardised test environments and test data management, and infrastructure as code for consistent, repeatable infrastructure. The adopted release strategy guides how often and how to deploy and release.

### QDO-2.2.4 Explain quality assurance and testing in continuous deployment and its practices (K2) {#QDO-2.2.4}
Syllabus objective [KB#1649].

Continuous deployment automatically deploys every change that passed its automated tests to production, with no human involvement; deployment is not necessarily release. Confidence rests on QE practices from discovery to delivery, an automated and controlled deployment process, trust in the automated suite, deployment and release strategies, and the ability to respond rapidly (roll back or roll forward). Testing in production reduces risk and generates feedback: a **dark launch** runs the feature in production unseen by users; **blue-green deployment** keeps two identical environments, tests on green while blue stays live, then swaps roles and allows a fast rollback; a **canary release** exposes a small subset of users (random, known beta testers, a region) and widens if no critical defects appear; **A/B testing** compares variants shown to different segments by metrics and keeps the winner.

### QDO-2.2.5 Explain quality assurance and testing in release on demand and its practices (K2) {#QDO-2.2.5}
Syllabus objective [KB#1650].

Release on demand releases features immediately or incrementally according to business needs, decoupling deployment and release: a deployed feature stays hidden until access is granted in a controlled way with feature management and toggles, so the business can pick the best market moment. Decoupling architecture elements so each is releasable separately reduces the risk of interruptions and allows different release strategies per building block. Release can include non-software work such as manuals, training, release notes, operational procedures, legal contracts and marketing. After release, continuous monitoring checks quality against agreed objectives and triggers corrective action; IT service management activities such as a service desk support quality; observability and other feedback channels show business benefits, and the learning is used to choose the next value and to improve processes, practices, people and architecture.

### QDO-2.2.6 Apply quality assurance and testing knowledge to implement a CI/CD pipeline (K3) {#QDO-2.2.6}
Syllabus objective [KB#1651].

Implement the pipeline incrementally in six steps (after Humble and Farley) [KB#824]:
1. Model the value stream from commit to release and create a **walking skeleton**: the steps exist without detailed content and quality gates trigger the next step.
2. Automate build and deployment: a build on every check-in, automatic deployment to a test environment, reproducible environments and data (infrastructure as code, containers).
3. Automate the **commit stage**: static analysis, unit tests and a selection of component, integration and system tests, plus vulnerability and dependency scanning, a quality gate and, once it grows past about five minutes, parallel jobs.
4. Automate the **acceptance stage**: start with a few tests of every type and grow, not one type completely first.
5. Automate the release: follow the deployment and release strategy, fast rollback and an audit trail.
6. Evolve the pipeline: measure efficiency (lead time of activities) and remove non-value-adding jobs.

*Worked example.* A webshop team has a manual release every four weeks; the plan for the first three steps and the quality gates, with a tool-neutral sketch.
- Step 1: draw the stream (commit, build, unit tests, deploy to test, acceptance tests, release) and create an empty pipeline in which each stage only prints its name; each gate is "previous stage green".
- Step 2: build on every push; deploy the build to a test environment created from code; seed the test data from a script.
- Step 3: commit stage with static analysis, dependency scan and unit tests, gate "coverage at least 70%"; target 5 minutes; when it takes 12 minutes, split unit tests into 3 parallel jobs of about 4 minutes.
```text
pipeline:
  commit-stage (target < 5 min, every push and pull request):
    - build
    - static-analysis + dependency-scan
    - unit-tests --coverage-min 70        # quality gate
  acceptance-stage (needs commit-stage, parallel jobs):
    - api-tests | contract-tests | ui-smoke
  deploy-to-test (needs acceptance-stage):
    - deploy (infrastructure-as-code) ; smoke-tests
  release (manual approval = continuous delivery; automatic = continuous deployment):
    - canary 5% ; monitor SLIs ; promote or rollback
```
*Try it.* A team has a commit stage of 14 minutes and an acceptance stage with only UI tests. Finish: say which pipeline steps they are at, how many parallel jobs bring the commit stage to about 5 minutes if the work splits evenly, and which test types to add first in the acceptance stage.

*Now alone.* A bank must add an audit trail and fast rollback to its pipeline and has a fully manual release decision. Order the six steps by what to do next, and say which step gives the audit trail.

**Chapter 3: Automated and Manual Tasks in DevOps (510 minutes) [KB#816]; exam: 13 questions, K1 = 0, K2 = 10, K3 = 3, K4 = 0 [KB#1912]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Synthetic data / cloning / subsetting / masking | Synthetic data is generated; cloning copies for volume; subsetting takes a smaller representative slice keeping references; masking hides personal data. |
| API testing / contract testing | API testing covers functional, reliability, performance and security aspects; contract testing checks the provider and consumers against a shared contract and supplements other tests. |
| Exploratory / crowd testing | Exploratory is done by team members or a user representative with a charter; crowd testing uses an external virtual group breadth-first on real devices. |
| Quality hunting / bug hunting | Quality hunting seeks the most valuable view of the quality level; bug hunting rewards the number of defects found. |
| Traceability / single source of truth | Traceability links related work products; the single source of truth stores each information type in exactly one place. |
| Statistical analysis / quality report | Statistical analysis finds trends and patterns over runs; the quality report combines pipeline and manual results for the current cycle. |

### QDO-3.1.1 Explain how a single source of truth for testware supports quality assurance (K2) {#QDO-3.1.1}
Syllabus objective [KB#1652].

A single source of truth (SSOT) stores each information type in exactly one place, so all teams see accurate, consistent, up-to-date data. Where it lives: **information management systems** (backlog items, defects, project and product documentation), **version control** (source code, build and deployment scripts, infrastructure as code, pipeline definitions, test cases, test automation code and text-form test data), **artifact management** (dependencies, binaries and binary test data) and **observability systems** (traces, logs, metrics). Benefits: centralisation, consistency, automation (integration with the toolchain), collaboration and auditability (a clear history of changes).

### QDO-3.1.2 Explain how automation supports traceability between the test basis and testware (K2) {#QDO-3.1.2}
Syllabus objective [KB#1653].

Traceability links requirements, user stories, code and testware so teams can verify that every requirement has been implemented, tested, delivered, deployed and released. Bi-directional traceability supports maintenance: a changed requirement points to the places to change, and the root cause of a code defect leads back to a story. Tools register and monitor the relations and update traceability matrices dynamically, reducing the risk of manual tracking; configuration management and task management tools provide it. It supports collaboration across development, testing and operations, defect tracking and compliance, and enables the continuous activities.

### QDO-3.1.3 Implement uniform quality reporting practices in the CI/CD pipeline with information from both automated testing and manual testing (K3) {#QDO-3.1.3}
Syllabus objective [KB#1654].

Each pipeline stage creates information for quality reporting; some is automatic (build success, test pass or fail), some comes from manual testing (acceptance, exploratory, coverage in a test management tool). Reporting should be consistent for each pipeline cycle and automated; manual results are included typically through a test management tool; report generators integrate all sources into one accessible location (SSOT). The eight steps: determine the KPIs and metrics (code quality, coverage, performance, build stability, build success rate, deployment frequency, failed deployment recovery time, vulnerabilities); collect data; automate gathering from the stages; clean and normalise; store centrally; visualise in dashboards; enable continuous monitoring; make the dashboard accessible to stakeholders. Benefits include continuous tracking of metrics, trends and bottlenecks, proactive security compliance, transparency and data-driven retrospectives.

*Worked example.* Last week's data from a pipeline and a test management tool.
- Pipeline: 60 builds, 51 green, so build success rate = 51 / 60 = 85%.
- Automated tests: 1,200 run, 1,176 passed, so pass rate = 98%.
- Manual: 3 exploratory sessions, 2 reported no issues, 1 found a usability defect; 2 acceptance scenarios passed out of 2.
- Combined quality report: build success 85% (target 90%, red), automated pass rate 98% (target 97%, green), exploratory open defects 1 (amber), deployments 4, failed deployments 1 (25% change fail percentage).
- Steps used: KPIs chosen (1), pipeline data collected automatically (2 and 3), manual results imported from the test management tool (3), central store (5), dashboard (6 and 7).
*Try it.* This week: 40 builds, 38 green; 900 automated tests, 855 passed; 2 exploratory sessions found 2 defects; 6 deployments, 1 failed. Finish: build success rate, automated pass rate, change fail percentage, and mark each against the targets (build success 90%, automated pass rate 97%, change fail percentage at most 15%).

*Now alone.* A team's dashboard shows only the pipeline's green and red builds, while exploratory results sit in a spreadsheet and the security scan results in an email. Name the steps of the reporting process they skipped and design the single report with five KPIs and their sources.

### QDO-3.1.4 Explain the benefits of test data management automation (K2) {#QDO-3.1.4}
Syllabus objective [KB#1655].

Managing test data manually reduces flow and slows feedback. Automated test data management accelerates test cycles, improves coverage, reduces errors and inconsistent results, improves data security and follows privacy rules, and needs all roles to decide which data to focus on. Key aspects: data design, generation (valid and invalid data, edge cases, boundary values), validation, organisation (stored in version control, available on demand), anonymisation, and refresh and cleanup. Practices: **synthetic data creation** (from formatting rules, production data structure or pre-trained GenAI models), **cloning** (high-volume data for performance and load testing), **subsetting** (a smaller representative subset keeping references) and **masking** (modify or hide personally identifiable information such as name, address, email, phone number, IP address or location). Risks: incomplete coverage (generated data may not reflect real complexity), resource use, and breach of security and compliance rules through improper masking, which may result in fines [KB#825].

### QDO-3.1.5 Explain the benefits of statistical analysis of test results over long periods of time (K2) {#QDO-3.1.5}
Syllabus objective [KB#1656].

Short term, individual test results inform stakeholders about quality and risk; long term, statistical analysis shows trends and patterns about the software, the processes and the people, and the residual risks, and supports decisions. Stakeholders gain confidence from metrics such as requirements coverage, code coverage, defect density and mean time between failures. AI-based predictive analytics can predict future results and trigger process improvement or reallocation of resources. Statistics also compare variants in A/B testing and evaluate non-functional tests such as performance tests against load profiles. Over one or many runs it shows whether quality rises after every iteration, finds inconsistent (flaky) tests and test automation keywords with long execution times, so execution time and cost can be optimised. Tools should be integrated into the pipeline and a dashboard can display the outcomes.

### QDO-3.1.6 Explain the benefits of standardized, controlled, and automated test environment management (K2) {#QDO-3.1.6}
Syllabus objective [KB#1657].

Standardised environments remove variability from inconsistent configurations, giving reliable and reproducible results and less time wasted on environment-caused defects. Automation replaces slow manual set-up with rapid, repeatable provisioning, so environments can be created and torn down as needed and teams test and iterate more often. Controlled environments are right-sized: no over-provisioning (waste) and no under-provisioning (bottlenecks), and on-demand provisioning lowers cost. Infrastructure as code gives replicable environments that remove ambiguity about configuration, improve collaboration among testers, developers and operations, help remove the wall of confusion and can be replicated in the cloud for more testing demand or larger teams.

### QDO-3.2.1 Explain how regression testing integrates into various CI/CD pipeline activities (K2) {#QDO-3.2.1}
Syllabus objective [KB#1658].

Regression testing shows that changes do not adversely affect existing functionality and is a safety net given frequent change; practically, all pipeline test automation first covers new functionality and then becomes regression testing. Regression tests usually run in parallel on several environments of the same type, each supporting its test type. Running everything on every execution wastes time, cost and energy, so teams keep several regression suites with different coverage, run for different purposes and frequencies: some before the merge, some after, some overnight. Selection is based on risk (for example heat maps of the code changed in the latest commit), tags and filters, and the features affected by a change. The pipeline runs the full suite before release, balancing the number of tests against coverage; regression testing should be as fully automated as possible and part of the pipeline design.

### QDO-3.2.2 Prepare API testing (K3) {#QDO-3.2.2}
Syllabus objective [KB#1659].

API testing focuses on the interfaces between systems and verifies functional suitability, reliability, performance efficiency and security: whether data exchange is consistent, correct, timely and secure [KB#826]. Functional testing checks behaviour for all inputs; reliability testing checks behaviour under different scenarios; performance testing measures response times, throughput and scalability; security testing validates authentication, authorisation and data protection. Benefits: faster feedback than GUI testing, easy pipeline integration and early testing (shift left). Challenges: thorough coverage of complex APIs, keeping tests updated with evolving contracts, and dependencies on external APIs or services. **Contract testing** is a type of integration testing that tests each application in isolation to see whether the messages it sends or receives conform to a documented shared contract; it checks structure, format, headers, status codes and data types of requests and responses, not the business logic behind the API, and matters in microservices. Steps: define the contract; write contract tests (consumer and provider use the same contract); run them in the pipeline; version and manage contracts in version control. Trade-offs: contract tests supplement other API tests, contract changes need coordination between teams, and the team must invest in tooling and shared standards.

*Worked example.* A consumer-side contract check for GET /orders/{id}; it runs as plain Python and shows what is verified (a real project would use a contract-testing tool).
```python
CONTRACT = {                       # agreed response for GET /orders/{id}
    "status": 200,
    "fields": {"id": int, "state": str, "total": float},
}

def check_contract(status, body):
    errors = []
    if status != CONTRACT["status"]:
        errors.append(f"status {status} != {CONTRACT['status']}")
    for name, kind in CONTRACT["fields"].items():
        if name not in body:
            errors.append(f"missing field {name}")
        elif not isinstance(body[name], kind):
            errors.append(f"{name} should be {kind.__name__}")
    return errors

assert check_contract(200, {"id": 7, "state": "Paid", "total": 19.9}) == []
assert check_contract(200, {"id": "7", "state": "Paid"}) == [
    "id should be int", "missing field total"]
```
*Try it.* Add a field "currency" (a string) to the contract and write the assertion for a body that returns the currency as a number. Finish: the expected error list, and the contract step in which the new field belongs.

*Now alone.* A provider team renames the field "state" to "status" and all their own tests stay green, while the consumer breaks in the pipeline. Explain which test type would have caught it first, in which pipeline stage you would run it and what you would version.

### QDO-3.2.3 Compare the extent of test automation in DevOps to Agile software development and sequential development models (K2) {#QDO-3.2.3}
Syllabus objective [KB#1660].

Timing and emphasis differ. Sequential models introduce automation beyond unit testing in the testing phase after development, with a limited feedback loop. Agile integrates automation throughout the lifecycle with a higher focus on unit, component and component integration testing. In DevOps, automation is a core enabler of CI/CD with a wider scope across levels and types, heavy reliance on infrastructure as code for test environments, and often testing in production through blue-green deployment and canary releases; fast automated feedback comes from pre-merge testing, testing in production and monitoring. The main challenge is the different requirements of the separate test levels (a fully integrated system for end-to-end versus mocked services for component tests); containerisation helps with isolated, reproducible environments. Culture differs too: sequential models treat testing as a distinct phase, Agile promotes collaboration with developers and product owners, and DevOps blurs role boundaries further by involving testers in code reviews, monitoring and observability, and developers in testing and monitoring.

### QDO-3.3.1 Give examples of manual testing for a DevOps organization (K2) {#QDO-3.3.1}
Syllabus objective [KB#1661].

Automation does not remove manual testing, because testing gathers information so stakeholders can establish confidence. Reasons: manual testing gives different information (usability is hard to automate and easy to test manually), some stakeholders gain extra confidence when they see the software themselves, and manual testing is flexible, uses human judgement and can be cheaper in a given situation. It is needed during pipeline activities and possibly in live operation (A/B testing, or software deployed to production but hidden by feature toggles). Examples: static testing of requirements and stories in refinement sessions (a "four amigos" session with business analysis, development, testing and operations), reviews of code and work products in pull requests, exploratory testing, crowd testing and quality hunting [KB#827].

### QDO-3.3.2 Explain how exploratory testing can work with a CI/CD pipeline (K2) {#QDO-3.3.2}
Syllabus objective [KB#1662].

Exploratory testing is more than testing without documented cases: it is rigorous, analytical investigation, the counterpart of automation (automated feedback comes from tools, exploratory feedback from people). Tests are designed, executed and evaluated at the same time while the tester learns about the test object. Although executed manually, exploratory sessions can be triggered from the pipeline, and tools may support test creation during the exploration, execution, recording of results and evidence such as screenshots. Results should be registered in the pipeline so quality gates and reports include them with the automated results. Charters can be defined early (in story refinement) as a backlog of testing work, or created when a need arises, for example after unexpected automated results. Sessions run in a temporary environment created by the pipeline, in staging or in production (controlled by feature toggles). Infrastructure as code can explore the impact of different infrastructure versions [KB#827].

### QDO-3.3.3 Explain how crowd testing can support the culture of feedback (K2) {#QDO-3.3.3}
Syllabus objective [KB#1663].

Crowd testing uses a virtual group, usually external to the organisation and geographically distributed, representing real users on real devices who test simultaneously, typically guided by a charter as in exploratory testing. Uses: beta testing after a canary release, A/B testing, post-release feedback collection and real-world device testing. The focus is breadth first: many personas and software-hardware combinations tested quickly. Advantage: many situations and configurations covered fast, with specialised organisations managing selection, charters and result gathering. Disadvantages: more and deeper preparation effort for the team, a large amount of data to report on and review for unjustified feedback, and the need for good instructions to the crowd. Risks: confidentiality (harder to manage with a larger crowd), knowledge (some applications need product knowledge) and motivation (payment "by the bug" favours easy defects) [KB#827].

### QDO-3.3.4 Apply quality hunting events to support the culture of learning (K3) {#QDO-3.3.4}
Syllabus objective [KB#1664].

Quality hunting is a collaborative, gamified event in which quality hunting teams (for example half the size of an Agile team) compete in a limited time to give the most valuable assessment of the quality level of a test object. Its main goal is a shared view of the quality level; competing teams are challenged to find fresh ways to assess quality and to give insight into one or more quality aspects. Findings are recorded like the debriefing in exploratory testing; defects found follow the normal defect management process. The game element is a small reward for the team with the most informative report or most specific angle. It is not bug hunting, which rewards finding defects and may lead to irrelevant defects without a view of the quality and risk level. It is a manual activity integrated into the pipeline step that tests the overall business process, and the discussion between teams builds the culture of collaboration and learning [KB#827].

*Worked example.* Plan for a team of twelve before a major release (illustrative).
- Preparation: a goal ("current quality level of checkout and returns"), a test environment and data prepared by the pipeline, a debrief template, one small prize.
- Teams: four teams of three, each given a different angle (accessibility, unusual data, mobile network, a business scenario from support tickets).
- Time box: 60 minutes of hunting, 30 minutes of debrief; each team records findings and its judgement of the quality level per aspect.
- Scoring: judged on the usefulness of the quality assessment and on the angle's originality, never on the number of defects.
- Follow-up: defects enter the normal defect process; insights feed the quality report and the next retrospective.
*Try it.* A team of nine wants a quality hunt for a new search feature. Finish: team count and size (about half the size of an Agile team), two angles, the time box and the scoring criterion. State why "most bugs wins" is the wrong rule.

*Now alone.* A product owner proposes a quality hunt with a trophy for the person who files the most defects. Redesign the event so it meets the syllabus goal, and say what outputs go into the CI/CD pipeline reporting.

**Chapter 4: Tools and Practices in DevOps (200 minutes) [KB#817]; exam: 10 questions, K1 = 7, K2 = 3, K3 = 0, K4 = 0 [KB#1913]**

*Often confused in this chapter:*

| Pair | What decides the answer |
|---|---|
| Telemetry / observability | Telemetry gathers the data; observability (logs, traces, metrics) analyses it; continuous monitoring checks against KPIs. |
| Declarative / imperative IaC | Declarative states the desired end state; imperative gives the steps to reach it. |
| Trunk-based development / feature branches | Trunk-based pushes every change to the main branch after the commit stage and needs mature automation; feature branches are short-lived and merged by pull request. |
| Release / operational / experiment / permission toggle | Release toggles drive release on demand; operational toggles control behaviour in real time; experiment toggles support A/B tests; permission toggles control access by user or role. |
| Rolling release / phased rollout / progressive delivery | Rolling replaces instances gradually; phased goes by region or group; progressive delivery combines canary and phased. |
| Container / virtual machine | A container is a lightweight form of virtualisation packaging an application and its dependencies into one executable unit. |

### QDO-4.1.1 Recall the capabilities of tools in DevOps (K1) {#QDO-4.1.1}
Syllabus objective [KB#1665].

DevOps tools enable continuous discovery, integration, testing, delivery, deployment and monitoring by automating workflows and improving collaboration. The syllabus summarises fifteen categories with their capabilities: information management; source code management; continuous integration; continuous deployment; environment and infrastructure management; build artifact management; code quality and security; integration and test automation; performance and security testing; telemetry (monitoring and observability); chaos engineering and fault injection; test data; test management; collaboration and communication; and operations quality and reliability. Know the pairing of category and capability, for example version control and branching for source code management, IaC and provisioning for environment management, contract and API testing for integration and test automation, and fault injection for chaos engineering.

### QDO-4.1.2 Explain the tools supporting quality assurance and testing in DevOps (K2) {#QDO-4.1.2}
Syllabus objective [KB#1666].

The tools can be grouped by function. In coding and integration: **static analysis and code quality** tools (standards, defects, code smells, vulnerabilities), **unit testing** tools (fast developer feedback), **dependency scanning** tools (third-party risks, outdated packages, licence issues) and **integration and API testing** tools. Nearer deployment: **functional and UI testing**, **performance testing**, **security testing** and **test data management** tools. Supporting enablers: **environment provisioning** tools (production-like test environments) and **configuration management** tools (consistent settings across development, testing and production). Together they detect defects early, keep code quality and provide information about software quality.

### QDO-4.2.1 Recall the non-testing activities within the CI/CD pipeline (K1) {#QDO-4.2.1}
Syllabus objective [KB#1667].

Seven non-testing activities: source code management; branching and merging (including pull requests); build artifacts and dependency management; conflict resolution and coding standards (including static analysis); pipeline configuration (isolated, consistent environments often through containerisation, and feature toggles through command-line arguments or environment variables); release management (coordinating and approving releases, rollback strategies, tagging versions, deployment strategies such as blue-green or canary); and monitoring and feedback (telemetry, metrics, alerts).

### QDO-4.2.2 Explain the different key release strategies in DevOps (K2) {#QDO-4.2.2}
Syllabus objective [KB#1668].

Release strategies minimise risk (less downtime, gradual exposure, early incident detection), optimise deployment (faster, no repetitive tasks) and deliver seamless value (uninterrupted user experience, rapid incident resolution) [KB#828]. The key strategies: **canary releases**; **blue-green deployments**; **rolling releases** (gradually replacing instances, ensuring continuous availability, common in large-scale systems); **phased rollout** (incremental by region, user group or other segment); **progressive delivery** (canary plus phased: incremental release to targeted users or regions for validation and feedback); **hotfix deployment** (an urgent release to fix critical production defects, prioritising speed over thorough testing); **dark launching** (deployed but inaccessible to users). Organisations often combine them, for example a hotfix released with a phased rollout.

### QDO-4.2.3 Summarize the concepts of infrastructure as code (K2) {#QDO-4.2.3}
Syllabus objective [KB#1669].

Infrastructure as code (IaC) manages and provisions infrastructure through machine-readable definition files, treating infrastructure as software with descriptive models and version-controlled code. QA in IaC involves automated static testing, peer review and configuration validation for reliability, security and compliance before deployment. Teams edit the IaC source, not the target environment. The **declarative** approach specifies the desired state (for example three servers always running); the **imperative** approach gives the steps. **Idempotency** means scripts produce the same result however many times they are applied, preventing configuration drift. IaC integrates with configuration management (track changes, roll back), removes repetitive manual work and supports **environment parity** across development, testing and production, which reduces "it works on my machine" and supports continuous delivery [KB#828].

### QDO-4.2.4 Recall feature toggles as a way to separate deployment from release (K1) {#QDO-4.2.4}
Syllabus objective [KB#1670].

A feature toggle is a mechanism that changes system behaviour without changing code. In production it defines which users or environments reach a feature (for example enabled for testers only), which separates deployment from release. Types: **release**, **operational**, **experiment** and **permission** toggles [KB#828]. Toggles add conditional logic and complexity, so track and document them and retire obsolete ones; test both the on and off settings and test interdependent features.

*Worked example.* Toggle combinations grow quickly: two independent toggles give 2 x 2 = 4 on/off combinations to consider, and ten toggles give 2^10 = 1,024. That is why obsolete toggles must be removed and interdependent ones tested together.

### QDO-4.2.5 Recall branching strategies (K1) {#QDO-4.2.5}
Syllabus objective [KB#1671].

Branching allows parallel work and merging integrates a branch into another; a merge conflict occurs when both branches change the same code, and resolving it takes time. The two strategies usually applied to achieve continuous delivery capability are [KB#828]: **trunk-based development** (after successful commit-stage tests every change goes directly to the main branch; this needs a mature team and a high level of pipeline test automation) and **feature branches** (created for a specific change and deleted after merging; a pull request merges them or collects feedback; keep them short-lived, at most a couple of days, aiming for hours). Branching strategies also apply to testware, because all code and testware live in version control.

### QDO-4.2.6 Recall chaos engineering (K1) {#QDO-4.2.6}
Syllabus objective [KB#1672].

Chaos engineering is the discipline of experimenting on a system to build confidence in its ability to withstand turbulent conditions in production, by intentionally injecting failures and observing the response. Failures can be simulated from single instances (virtual machines, containers) up to whole cloud regions. The insights improve design, operations and incident response, and uncover hidden defects before they impact users. It depends on a fast, reliable pipeline that can deploy changes to production and roll back painlessly; cloud providers usually offer fault injection tools for controlled experiments.

### QDO-4.2.7 Recall telemetry and observability (K1) {#QDO-4.2.7}
Syllabus objective [KB#1673].

After release, continuous monitoring gathers information on quality and starts control actions when quality is not progressing as expected; it often starts in production but may apply to any environment. **Telemetry** gathers the data; **observability** analyses it using logging, tracing and metrics to give a coherent view of the software's state for reactive and proactive maintenance, auditability, controllability and debugging. Examples: production telemetry (memory, CPU load, latency, request counts), user telemetry (click tracking, form completion rates, navigation flow, session duration) and endpoint telemetry for security monitoring. Machine learning can help find anomalies in log data, and team telemetry can measure DevOps team maturity.

### QDO-4.2.8 Recall software bill of materials to support configuration management (K1) {#QDO-4.2.8}
Syllabus objective [KB#1674].

A software bill of materials (SBOM) records information about each component the team uses or creates and the relations between them: component identification, current version, author or owner, functionality, consistency with other components, dependencies, conflicts of the current version with previous versions, cryptographic hashes to authenticate it, and licensing conditions. Teams maintain it with tooling integrated into the pipeline, and keeping it up to date should be part of the definition of done. It supports maintainability and vulnerability management by associating known vulnerabilities with the components used; when a vulnerability is detected the pipeline stops to prevent deploying insecure software.

### QDO-4.2.9 Recall containerization (K1) {#QDO-4.2.9}
Syllabus objective [KB#1675].

Containerisation is a lightweight form of virtualisation that packages an application and its dependencies into a single executable unit called a container. Benefits: consistent environments for every test level ("it works on my machine" disappears), parallel tests that do not interfere with each other and keep test data clean, on-demand deployment and removal of environments, and environment definitions stored as code so central changes reach future environments. Challenges: stateful application testing needs extra set-up, and third-party components make security a concern that needs diligent dependency management.

## 5. How it is done in practice — step by step
A first-month procedure for a team that wants to put quality into its delivery pipeline, using only things from this syllabus. Every step has an input, an output and a "done when" test that you can answer yourself with yes or no. Section 6 runs one story through the same eight steps.

| Step | Input | Output | Done when |
|---|---|---|---|
| 1. Map the value stream | the current path from commit to release | a map marking where quality information is produced and where it is missing | every stage has an owner, an input and an output |
| 2. Agree policy, ready and done | the map and the team's risks | a short quality and test policy, a definition of ready and a definition of done with test activities | the team has agreed all three in writing |
| 3. Put everything in one place | tests, pipeline code, environment definitions, test data | each information type stored in exactly one system (version control, artifact store, information system) | nothing lives only on a laptop or in an email |
| 4. Build the walking skeleton and the commit stage | the map and the repository | a pipeline with all stages, then a commit stage with static analysis, unit tests and a quality gate | a push runs the commit stage and a failing gate stops the pipeline |
| 5. Grow the acceptance stage | the stable commit stage | a few tests of each type: API, contract, thin UI smoke | each test type has at least one automated test in the pipeline |
| 6. Automate data and environments | the test data needs and the infrastructure | masked or synthetic data and environments created from code or containers | a new environment and its data are created without manual steps |
| 7. Choose release strategy and toggles | the risk of each change | a release strategy, toggles tested on and off, and an SLO with an SLI | a change can be released and rolled back without a meeting |
| 8. Report and review | pipeline results, manual results, production telemetry | one quality report and the DORA metrics, reviewed in the retrospective | stakeholders read one dashboard and one metric is picked for improvement |

Tools that fit: a version control and pull-request platform, a CI/CD server, an artifact store, a test management tool for manual results, and a monitoring stack. The syllabus names categories, not products.

## 6. Illustrative case study
*Illustrative scenario, not a real company.*

**Context.** A telecom team of eight releases monthly; a separate operations group deploys at weekends, and the QA engineer is a gate at the end of a long test phase. Lead time from commit to production is several weeks, one in five releases needs a hotfix, and test environments take days to create.

*Worked example.* The story run through the eight steps of section 5 (all figures illustrative):
1. **Map the value stream.** Commit, build, manual test phase, weekend deployment. Finding: environment creation takes 3 days; commit to production takes about 26 days. Done when: each stage has an owner.
2. **Policy, ready and done.** A one-page combined quality and test policy; the definition of ready requires acceptance criteria written by example; the definition of done adds "tests automated and in the pipeline".
3. **One place.** Tests, pipeline and environment definitions move into version control; manual results into the test management tool.
4. **Walking skeleton and commit stage.** An empty pipeline first; then static analysis, unit and component tests with a 5-minute target; pull requests become the first quality gate.
5. **Acceptance stage.** API tests, contract tests with the billing service and a thin UI smoke; a nightly regression suite; exploratory charters created whenever the nightly suite behaves unexpectedly.
6. **Data and environments.** Environments are provisioned from code and containers; masked data replaces copies of production.
7. **Release.** A 5% canary with feature toggles; SLIs for latency and error rate watched against SLOs.
8. **Report and review.** After 3 months: lead time 4 days, weekly deployments, change fail percentage 9% (from 22%), recovery time halved.

**Outcome (hypothetical).** Testers spend a third of their time on exploratory work and quality hunting events before large releases.

**Lesson.** The biggest gain came from the first two steps, finding the real bottleneck (environments) and moving testing earlier, not from adding more tools.

## 7. Common pitfalls and how to avoid them
| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| "DevOps" as a job title or tools team | Misreading DevOps as tooling | Culture first; integrate Dev, Ops and QA | A separate DevOps team owns the pipeline alone |
| A pipeline with no test automation | Pipeline tools are bought first | Build quality gates and test stages into the walking skeleton | Green builds that ship defects |
| Everything automated, no manual testing | The slogan "automate everything" | Keep exploratory, crowd and usability checks | Usability complaints after releases |
| Slow commit stage | Piling tests into one job | Keep it near five minutes; split into parallel jobs | Developers avoid committing |
| Ignoring broken builds | Culture of blame | Stop-and-fix; roll back quickly | Red builds for days |
| Unmasked production data in test | Convenience | Masking, subsetting, synthetic data | Real customer names in test reports |
| Feature toggle sprawl | Toggles are never removed | Track, document and retire toggles; test on and off | Nobody knows what a toggle does |
| Contract tests treated as full API tests | Over-trust | Combine them with functional, performance and security API tests | Production failures despite green contracts |
| Quality hunting run as bug hunting | A prize for the most defects | Reward the most informative quality assessment | Reports list defect counts and no quality view |
| Vanity metrics (test counts) | Easy to collect | Use the DORA metrics and one quality report | Counts rise, failures per release unchanged |

## 8. Mentor notes for a fresh QA engineer
**Learn first:** version control and pull requests, how your team's pipeline stages are defined, and the four DORA metrics. Read your pipeline file; you do not need to write it on day one.

**Practise this week:** list your team's stages on one page and mark which tests run where and how long each takes; find the slowest stage; propose one change (parallelise, or move a test to a lower level). Compute your team's DORA numbers from the deployment history with the method of the DORA objective.

**A mistake juniors make:** waiting for "QA environment ready" instead of asking for infrastructure as code, and testing only at the end. The syllabus wants QA activities in every loop stage.

**How to show this at work:** present a one-page quality report that combines pipeline results with exploratory findings and links requirements to tests, and offer a quality hunt before the next large release.

## 9. Exam preparation
Format: 40 questions, 45 points, pass at 30 points, 60 minutes, 25% extra for non-native candidates [KB#808] [KB#809] [KB#810] [KB#811]. That is 90 seconds a question [calc].

**Study plan by chapter** (our suggestion, not an ISTQB figure). Hours are proportional to the training minutes: hours = 36 x chapter minutes / 1210, rounded to the nearest hour [calc].

| Chapter | Hours | Focus |
|---|---|---|
| 1 Fundamentals | 4 [calc] | DORA, CALMS, three ways, SLA / SLO / SLI, team patterns |
| 2 QA and testing | 11 [calc] | continuous delivery versus deployment, release strategies, the six pipeline steps |
| 3 Automated and manual | 15 [calc] | SSOT, reporting steps, test data, contract testing, crowd testing and quality hunting |
| 4 Tools and practices | 6 [calc] | tool categories, release strategies, IaC, toggles, branching, SBOM |

**Spaced calendar, seven weeks** (our suggestion). New material follows the table above, so the study hours add up to 36 [calc]. Recall cells of 15 minutes are taken from the week's hours: redo the closed-book Recall prompts of a chapter one, three, seven and fourteen days after you first studied it [calc].

| Week | Hours | New material | Recall cells (closed-book) | Check |
|---|---|---|---|---|
| 1 | 4 [calc] | chapter 1 | the chapter 1 prompts on the days named above | none |
| 2 | 6 [calc] | chapter 2, part A: policy, objectives, continuous testing, pull requests, discovery, CI | chapter 1 | the Try it block of the quality-assurance objective |
| 3 | 5 [calc] | chapter 2, part B: delivery, deployment, release on demand, the pipeline steps | chapter 2 part A, then chapter 1 | the Try it block of the pipeline objective |
| 4 | 8 [calc] | chapter 3, part A: SSOT, traceability, reporting, data, statistics, environments | chapter 2, mixed | the Try it block of the reporting objective |
| 5 | 7 [calc] | chapter 3, part B: regression, API and contract testing, manual testing | chapter 3 part A, then chapter 2 | the Now alone blocks |
| 6 | 6 [calc] | chapter 4 | chapters 1 to 3, mixed | the Now alone blocks |
| 7 | 4 [calc] | none | the prompts of your weakest three chapters | the practice bank as a timed mock, then review every error; then the official sample exam |

**Error log** (copy it, one row per wrong answer on the mock or a drill):

| Item | Objective | Cause: misread, did not know, or careless | Fix and the date to redo it |
|---|---|---|---|
| Q-ct-qdo-__ | QDO-_.__ | | |

**Ready when:** the mock scores at least 36 of 40 [calc] (90%, because this bank is easier than the real exam, so we ask for more than the pass mark), twice, with the order of the items rebuilt, and no objective has two open rows in the error log. Then sit the official sample exam. A score on this bank is not a score on the exam.

**Traps in the wording.** (1) Continuous *delivery* needs a human decision to deploy; continuous *deployment* does not. (2) Deployment is not release; release on demand and feature toggles decouple them [KB#828]. (3) Change fail percentage is a stability metric; deployment frequency is throughput [KB#820]. (4) The SLA binds, the SLO is the target, the SLI is the measurement [KB#822]. (5) Quality hunting is not bug hunting [KB#827]. (6) Keywords are examined at K2, so know the glossary definitions.

Practice: the original practice bank is one mock of forty items with the same chapter and K-level split as the exam table [KB#1910] [KB#1911] [KB#1912] [KB#1913], in practice/ct-qdo.md; its key and the reason for every wrong option are apart in practice/ct-qdo.key.md. The official sample exam is listed on the ISTQB page ("CT-QDO Sample Exam Questions v1.0" [KB#819]); link only, we do not copy it: https://istqb.org/?sdm_process_download=1&download_id=9633

### Taster questions
Original questions, not from any ISTQB paper.

*Try it.* Taster 1. After all pipeline tests pass, a release manager clicks "deploy to production". What is this? a) continuous deployment   b) continuous delivery   c) release on demand   d) a canary release

*Try it.* Taster 2. 8 of 50 deployments in a month needed a rollback. Which DORA metric and value? a) deployment frequency, 8   b) change fail percentage, 16%   c) change lead time, 50   d) recovery time, 8%

*Try it.* Taster 3. Which release strategy runs two identical environments and swaps them after tests pass on the new one? a) canary release   b) rolling release   c) blue-green deployment   d) dark launch

*Try it.* Taster 4. The commit stage takes 12 minutes. What does the syllabus suggest? a) remove the unit tests   b) split it into parallel jobs   c) run it only nightly   d) move it after the acceptance stage

*Try it.* Taster 5. Which test type validates the agreement between provider and consumers without testing the provider's business logic? a) performance testing   b) regression testing   c) contract testing   d) exploratory testing

### Answer key
*Worked example.* Answers to the taster questions (cover this part until you have answered; illustrative data):
- 1: b. A person decides to deploy; continuous deployment has no human decision.
- 2: b. 8 / 50 = 16% [calc]; change fail percentage is a stability metric.
- 3: c. Blue-green deployment keeps two identical environments and swaps them.
- 4: b. Once the commit stage gets long (over about five minutes), split it into parallel jobs.
- 5: c. Contract testing checks structure, format, status codes and data types of the agreement.

*Worked example.* Answers to the Try it and Now alone blocks, by objective (illustrative data):
- QDO-2.1.1: Try it: preventive: collaborative story writing or pair programming; detective: static review or unit tests; processes: a pipeline dashboard and a retrospective; people: hypothesis-driven development; first work product: the combined quality and test policy. Now alone: move automated tests into the iteration, add pair work and review (products), a dashboard and alerts (processes) and shared ownership of quality (people); metric: change fail percentage or lead time.
- QDO-2.2.6: Try it: they are at steps 2 and 3 (a long commit stage and a thin acceptance stage); 14 / 5 = about 3 parallel jobs (each of about 4.7 minutes); first add API and contract tests, then a thin UI smoke. Now alone: step 5 (automate the release) gives rollback and the audit trail; order: step 1 value stream map, step 2 automate build and deployment, step 3 commit stage, step 4 acceptance, step 5 release, step 6 evolve.
- QDO-3.1.3: Try it: build success 38 / 40 = 95% (target met); automated pass rate 855 / 900 = 95% (below 97%, red); change fail percentage 1 / 6 = 16.7% (above 15%, red); exploratory defects are 2 open. Now alone: they skipped automating the gathering, central storage and a shared dashboard; five KPIs with sources: build success (pipeline), automated pass rate (test runner), exploratory open defects (test management tool), vulnerabilities (security scanner), deployment frequency (deployment tool).
- QDO-3.2.2: Try it: assertion with a body where currency is a number gives the error list ["currency should be str"] with other fields correct; the field belongs in "define the contract" and then the tests. Now alone: contract testing, in the commit or acceptance stage of the pipeline of both provider and consumer; version the contract in version control.
- QDO-3.3.4: Try it: about four to five people per team means two teams of four and one of five, or four or five angles; time box of an hour; score by usefulness of the quality assessment; "most bugs wins" is bug hunting, which finds irrelevant defects without a quality view. Now alone: reward the most informative assessment of the quality level in a time box, debrief like exploratory testing, defects through the normal process, results into the quality report.

## 10. Sources
1. ISTQB, Certified Tester Quality in DevOps (CT-QDO) certification page — https://istqb.org/certifications/certified-tester-quality-in-devops-ct-qdo/ — retrieved 2026-10-15 — supports [KB#806] [KB#807] [KB#808] [KB#809] [KB#810] [KB#811] [KB#813] [KB#819].
2. ISTQB, CT-QDO Syllabus v1.0 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=9630 — retrieved 2026-10-16 — supports [KB#804] [KB#805] [KB#820] [KB#821] [KB#822] [KB#824] [KB#825] [KB#826] [KB#827] [KB#828] and the 43 objective entries of section 3.
3. ISTQB, Exam Structures & Rules tables v1.19 (PDF) — https://istqb.org/?sdm_process_download=1&download_id=3832 — retrieved 2026-10-16 — supports [KB#1910] [KB#1911] [KB#1912] [KB#1913], the chapter question counts of sections 3 and 4.
4. ISTQB, CT-QDO Sample Exam Questions v1.0 (link only) — https://istqb.org/?sdm_process_download=1&download_id=9633 — retrieved 2026-10-16 — listed on the official page [KB#819].
5. Research checkpoint: research/ct-qdo.md and the raw text research/_raw/ct-qdo/ (the explanations follow the syllabus text; worked numbers were computed in this run; the contract-check snippet was run).

## Recall sheet
Closed-book prompts, ten to twelve per chapter. Answer each one aloud or on paper before you look at the answers in the last section of this page, Recall answers.

**Chapter 1: Fundamentals of DevOps** [KB#814]

- a) Name the six DevOps principles in short.
- b) Why does the wall of confusion exist?
- c) Name the four DORA delivery metrics and say which are throughput and which stability.
- d) Name the five elements of CALMS.
- e) Name the three ways of DevOps.
- f) How does QA support the flow? [obj: QDO-1.1.5] [KB#1637]
- g) Name three benefits and three pitfalls of DevOps. [obj: QDO-1.1.6] [KB#1638]
- h) Which roles form a cross-functional DevOps team? [obj: QDO-1.2.1] [KB#1639]
- i) What do SLA, SLO and SLI stand for, and which one is measured by monitoring?
- j) Name the three team topologies and the three anti-patterns. [obj: QDO-1.2.3] [KB#1641]

**Chapter 2: QA and Testing in DevOps**

- a) Name the three aspects of quality.
- b) What do the quality policy and the test policy describe?
- c) Name the five principles of continuous testing.
- d) Name four ways pull requests support quality.
- e) Name the three activities of continuous discovery.
- f) What is the stop-and-fix rule?
- g) What separates the commit stage from the acceptance stage?
- h) What differs between continuous delivery and continuous deployment?
- i) Explain dark launch, blue-green deployment, canary release and A/B testing.
- j) What does release on demand decouple? [obj: QDO-2.2.5] [KB#1650]
- k) Name the six steps of implementing a CI/CD pipeline.

**Chapter 3: Automated and Manual Tasks in DevOps** [KB#816]

- a) Name the four kinds of system that serve as single sources of truth and what each stores.
- b) Why does automation matter for traceability? [obj: QDO-3.1.2] [KB#1653]
- c) Name the eight steps of quality reporting.
- d) Name the four test data practices.
- e) Name two risks of test data management automation.
- f) What can statistical analysis of test results show?
- g) What are the benefits of automated test environments?
- h) How do teams choose which regression tests to run? [obj: QDO-3.2.1] [KB#1658]
- i) Name the four steps of contract testing.
- j) Compare the extent of test automation in sequential, Agile and DevOps. [obj: QDO-3.2.3] [KB#1660]
- k) Give three examples of manual testing in DevOps. [obj: QDO-3.3.1] [KB#1661]
- l) Name three risks of crowd testing.

**Chapter 4: Tools and Practices in DevOps** [KB#817]

- a) Name five tool categories. [obj: QDO-4.1.1] [KB#1665]
- b) Name four kinds of tool that support QA and testing. [obj: QDO-4.1.2] [KB#1666]
- c) Name four non-testing activities of the pipeline. [obj: QDO-4.2.1] [KB#1667]
- d) Name the seven key release strategies. [obj: QDO-4.2.2] [KB#1668]
- e) What is idempotency?
- f) Name the four types of feature toggle.
- g) Name the two branching strategies for continuous delivery.
- h) What is chaos engineering?
- i) What is the difference between telemetry and observability?
- j) What does an SBOM record, and what happens when a vulnerability is found?
- k) Name two benefits and two challenges of containers. [obj: QDO-4.2.9] [KB#1675]

## Recall answers
Cover this part until you have answered.

**Chapter 1** [KB#814]

a) customer-centric action; create with the end in mind; end-to-end responsibility; cross-functional autonomous teams; continuous improvement; automate everything you can; b) development wants change and operations want stability, so silos form; c) change lead time and deployment frequency (throughput); change fail percentage and failed deployment recovery time (stability); d) culture; automation; lean; measurement; sharing; e) flow; feedback loop; continuous learning and experimentation; f) through test-first approaches; g) for example earlier feedback, faster recovery, better collaboration; and lacking management support, DevOps as a job title, tools without culture change; h) business analyst, developer, tester, operations engineer, often a product owner and scrum master; i) service level agreement (binding), objective (target), indicator (measure); the indicator is measured by monitoring in operations and by testing in development; j) Dev and Ops collaboration, fully shared ops responsibilities, SRE team; Dev and Ops silos, Dev does not need Ops, DevOps as a tools team

**Chapter 2**

a) products; processes; people; b) roles and responsibilities of cross-functional teams, organisation of multiple teams and implementation; c) test early and often; cross-functional collaboration; automation and tooling integration; production monitoring and observability; adaptive improvement; d) collaboration and knowledge sharing; a quality gate that starts automated runs; enforcing standards; traceability; small changes; e) discover; plan; understand; f) when the build or tests fail the team stops and fixes it at once, possibly by rollback; g) the commit stage tests the software at the technical level, the acceptance stage tests conformity to the specification and user needs; h) a person decides in delivery, no human decision in deployment; i) dark launch is a feature in production hidden from users; blue-green swaps two identical environments; canary exposes a small subset first; A/B testing compares variants by metrics; j) deployment and release; k) model the value stream and build a walking skeleton; automate build and deployment; automate the commit stage; automate the acceptance stage; automate the release; evolve the pipeline

**Chapter 3** [KB#816]

a) information management systems (backlog items, defects, documents); version control (code, scripts, tests, text data); artifact management (binaries, binary test data); observability systems (traces, logs, metrics); b) tools update the links between requirements, code and testware automatically and reduce the risk of manual tracking; c) determine KPIs; collect data; automate gathering; clean and normalise; store centrally; visualise; enable continuous monitoring; make it accessible; d) synthetic data, cloning, subsetting, masking; e) incomplete coverage; resource use; breach of security and compliance rules; f) trends and patterns, flaky tests, long-running keywords, A/B comparison; g) reliable and reproducible results, faster cycles, right-sized resources, lower cost; h) by risk, heat maps of changed code, tags and filters, and affected features; i) define the contract; write contract tests; run them in the pipeline; version and manage contracts; j) sequential late and limited, Agile throughout with more unit and component focus, DevOps as the core enabler across levels and types; k) static review of stories, review in pull requests, exploratory testing, crowd testing, quality hunting; l) confidentiality; knowledge; motivation

**Chapter 4** [KB#817]

a) any five of the fifteen categories, such as version control, CI, IaC, test automation, telemetry; b) static analysis, unit testing, dependency scanning, API and integration, functional and UI, performance, security, test data; c) source code management; branching and merging; build artifacts; conflict resolution and coding standards; pipeline configuration; release management; monitoring and feedback; d) canary; blue-green; rolling; phased rollout; progressive delivery; hotfix; dark launching; e) applying a script many times gives the same result, which prevents configuration drift; f) release; operational; experiment; permission; g) trunk-based development and short-lived feature branches; h) experimenting on a system by injecting failures to build confidence in its resilience; i) telemetry gathers the data, observability analyses it; j) identification, version, owner, functionality, dependencies, hashes and licences; the pipeline stops; k) consistent and disposable environments and parallel clean tests; stateful testing is hard and third-party components raise security concerns
