# The QA workflow, end to end — from requirement to completion report

> **Status:** current — mapped to the CTFL v4.0.1 test process [KB#974], with tool behaviour taken from verified vendor-documentation entries checked 2026-10-15.
> **Level:** Practice (all levels)   ·   **Last checked:** 2026-10-15

## 1. Why a workflow, and how to read this page

A QA team that works from memory repeats the same arguments every sprint: when can testing start, who decides a defect is real, and when are we done? A written workflow answers those once. This page gives the QA work workflow in eight stages and shows, for each stage, what goes in, what comes out, which tool holds it (Jira, Azure DevOps, Playwright, a CI pipeline), and which rule in `kb/rules/` keeps it honest.

The diagrams follow one drawing convention, taken from the house workflow-diagram standard: **every decision shows both answers**, every arrow is labelled with the condition it represents, loops back are drawn as their own arrows (never hidden), and the chain reads left to right from one start to one end. If a diagram and the text ever disagree, fix the text and the diagram together.

The eight stages are not a waterfall. The CTFL syllabus says the test process activities are often iterative or parallel and are tailored to the system and the project [KB#974]. In a two-week sprint all eight stages happen inside the sprint, many times, for small slices of work.

## 2. The workflow at a glance

```mermaid
flowchart LR
  S(["Start: story or change arrives"]) --> A["1. Requirement analysis: review the test basis"]
  A --> A2{"Is every requirement testable?"}
  A2 -- "no: raise questions to the owner" --> A
  A2 -- "yes" --> B["2. Test planning: scope, risks, approach, estimate"]
  B --> C["3. Test design: conditions and test cases"]
  C --> D["4. Test implementation: scripts, data, environment"]
  D --> E{"Entry criteria met?"}
  E -- "no: fix build, data or environment" --> D
  E -- "yes" --> F["5. Test execution: run manual and automated tests"]
  F --> G{"Did a test fail?"}
  G -- "yes" --> H["6. Defect management: report, triage, fix, confirm"]
  G -- "no" --> I["7. Monitoring and reporting"]
  H --> J{"Fix confirmed and regression green?"}
  J -- "no: reopen the defect" --> H
  J -- "yes" --> I
  I --> K{"Exit criteria met?"}
  K -- "no, plan still valid: next cycle" --> F
  K -- "no, risk or scope changed: re-plan" --> B
  K -- "yes" --> L["8. Test completion: summary, archive, lessons"]
  L --> Z(["End: release decision with evidence"])
```

*Reading the diagram.* Stage 1 loops on itself until the requirement can be tested; stage 4 loops until the entry criteria hold; stage 6 loops until the fix is confirmed; stage 7 either runs another execution cycle or goes back to planning when something material changed. Monitoring and control run throughout; the diagram shows the reporting point because that is where the decision to continue or stop is taken.

## 3. Stage by stage

### 3.1 Requirement analysis (CTFL: test analysis, plus static testing)

**In:** user story, acceptance criteria, design notes, the test basis. **Do:** review the requirement from a tester's point of view before any code exists, because static testing finds defects early and some that dynamic testing cannot [KB#1004] [KB#1003]. Ask: is each criterion true or false? does it have a number? what is missing (errors, limits, roles)? Early and frequent stakeholder feedback prevents costly misunderstanding [KB#1005]. Identify test conditions and the product risks they address. **Out:** a list of questions, test conditions, and risk notes in the story. **Rules:** `R-DESIGN-011`, `R-DESIGN-012`.

### 3.2 Test planning

**In:** the analysed stories, the release scope. **Do:** decide scope, test levels and types, techniques, entry and exit criteria for each level [KB#984], the environment, the roles and the estimate with its assumptions [KB#1011]. Assess product risks by likelihood and impact [KB#991] and let the assessed risks choose the depth of testing [KB#1038]. Tailor the strategy to the project [KB#1025]. **Out:** a test plan (in Jira as a Test Plan with Xray, in Azure Test Plans as a Test Plan [KB#410]), a risk register, and an estimate. **Rules:** `R-MANAGEMENT-001`, `R-MANAGEMENT-002`, `R-MANAGEMENT-004`, `R-MANAGEMENT-005`, `R-MANAGEMENT-009`.

### 3.3 Test design

**In:** test conditions and the plan. **Do:** apply the techniques and write down the coverage item each test case covers: equivalence partitions, boundary values, decision-table columns, state transitions [KB#976] [KB#977] [KB#978] [KB#979]; add exploratory charters and checklists for what the techniques do not reach [KB#981] [KB#983]. Keep traceability from requirement to test case [KB#975]. **Out:** test cases linked to requirements, charters, test data needs. **Rules:** `R-DESIGN-001` to `R-DESIGN-010`.

### 3.4 Test implementation

**In:** designed test cases. **Do:** prepare testware: manual steps, automated scripts, test data, the environment, the CI job. For automation, keep locators in one place per page, assert with retrying matchers and avoid fixed sleeps [KB#1035] [KB#126] [KB#1029]; keep URLs and credentials in configuration, never in scripts [KB#1042] [KB#1043]. Organise test cases into suites and sequences. **Out:** a runnable suite (specs, collection, manual suite), data, a pipeline file under `.github/workflows` [KB#941] or an Azure pipeline. **Rules:** `R-AUTOMATION-005` to `R-AUTOMATION-015`.

### 3.5 Test execution

**In:** a build, a ready environment, the suites. **Do:** run the tests, manually in a test runner and automatically in the pipeline; compare actual and expected results; log results. In Azure DevOps, Test Runner records each step result and lets you create a bug from a failing step [KB#413] [KB#414]; in Xray a Test Execution aggregates a chosen collection of tests [KB#476]; in Playwright run `npx playwright test` locally and shard in CI with `--shard=1/4` [KB#118] [KB#121]. When many tests fail at once, check the environment before blaming the product [KB#1039]. **Out:** results per test, evidence, failures to analyse. **Rules:** `R-AUTOMATION-012`, `R-AUTOMATION-013`.

### 3.6 Defect management

**In:** a failure. **Do:** confirm that it is reproducible and that it is a product defect (see the classification in `R-AUTOMATION-013`); report it with the fields in section 7 of `mentor-path.md` [KB#994]; fill severity and priority separately [KB#995]; triage; follow the workflow (section 6 below) until the developer's fix is confirmed and a regression set is green [KB#990]. **Out:** a closed defect with evidence and its phase of introduction and detection [KB#1019]. **Rules:** `R-DEFECTS-001` to `R-DEFECTS-007`.

### 3.7 Monitoring, control and reporting

**In:** results, defects, the plan. **Do:** compare actuals with the plan, watch risks (new risks mean the register changes [KB#1007]), and report. A test report is tailored to its audience and contains more than a pass rate: progress, product quality, defect, risk and coverage measures [KB#1015] [KB#993]. Metrics are defined at planning from the objectives [KB#1014] and used as feedback, not as targets [KB#1030]. In CI, publish the report even when tests fail [KB#945]; in Azure DevOps use test analytics for the pass rate over time [KB#433]. **Out:** a progress report and a decision: continue, re-plan, or stop. **Rules:** `R-MANAGEMENT-006`, `R-MANAGEMENT-007`, `R-MANAGEMENT-008`, `R-CI-001`.

### 3.8 Test completion

**In:** met exit criteria. **Do (practice judgement):** check that no planned defect is left open without a decision; write the test summary report with residual risk; archive the testware (tests, data, environment notes) for the next release; hold a retrospective with data and named owners; record what to change. Whatever your team agrees, write it in the Definition of Done (section 8). **Out:** a summary report, archived testware, a list of improvements. **Rules:** `R-MANAGEMENT-009`, `R-DEFECTS-006`.

## 4. Mapping to the CTFL test process

The CTFL syllabus names the test process activities as planning, monitoring and control, analysis, design, implementation, execution, and completion [KB#974]. The workflow above keeps those activities and adds the stage that daily work needs most, defect management, as its own box.

| CTFL activity [KB#974] | Workflow stage on this page | Typical output (testware) | Main tool |
|---|---|---|---|
| Test planning | 2. Test planning | Test plan, risk register, estimate | Jira Test Plan (Xray) or Azure Test Plans |
| Test analysis | 1. Requirement analysis | Test conditions, review questions | Story and acceptance criteria in Jira or Azure Boards |
| Test design | 3. Test design | Test cases with coverage items, charters | Xray tests, Azure test cases, Playwright spec outlines |
| Test implementation | 4. Test implementation | Scripts, data, suites, pipeline | Playwright, Postman, Git, CI |
| Test execution | 5. Test execution | Test results and logs | Playwright runner, Azure Test Runner, Xray Test Execution |
| (part of execution and monitoring) | 6. Defect management | Defect reports, confirmed fixes | Jira bug, Azure bug |
| Test monitoring and control | 7. Monitoring and reporting | Progress reports, decisions | HTML report, Azure analytics, Xray reports |
| Test completion | 8. Test completion | Summary report, archived testware | Wiki, repository, tracker |

Traceability ties the stages together: it links the test basis, test conditions, test cases, results and defects, and supports coverage evaluation and impact analysis [KB#975].

```mermaid
flowchart LR
  ST["Story or requirement in Jira or Azure Boards"] -- "covered by" --> TC["Test case: Xray test, Azure test case, or Playwright spec"]
  TC -- "executed in" --> RUN["Test execution or pipeline run"]
  RUN --> R{"Result"}
  R -- "pass" --> COV["Coverage and result shown on the story"]
  R -- "fail" --> BUG["Defect linked to the story and the test"]
  BUG -- "fixed and confirmed" --> RUN
  COV --> REP["Progress and summary report"]
```

In Azure Test Plans, requirement tracking works for test cases linked through a requirement-based suite, and each case added to such a suite is linked to the backlog item automatically [KB#407] [KB#409]. In Xray the coverage status of a coverable issue depends on the status of its related tests [KB#492].

## 5. Tool mapping by stage

| Stage | Jira (with Xray or Zephyr) | Azure DevOps | Playwright and API tools | CI |
|---|---|---|---|---|
| 1. Requirement analysis | Story, acceptance criteria, comments | Backlog item; the Scrum process tracks work with backlog items, tasks and bugs [KB#418] | none | none |
| 2. Planning | Xray Test Plan; static plans take tests added explicitly, dynamic plans need Enterprise [KB#479]; Zephyr test plans group cycles [KB#496] | Test Plan with static, requirement-based or query-based suites [KB#404] | Choose projects and browsers in `playwright.config.ts` [KB#111] | Plan the pipeline stages [KB#824] |
| 3. Design | Test types Manual, Generic, Cucumber [KB#467]; Test Sets [KB#472] | Test case with shared steps and parameters [KB#411] [KB#412] | Locators by role, fixtures [KB#124] [KB#133] | none |
| 4. Implementation | Preconditions [KB#474] | none | Specs, page objects, `request` fixture [KB#134]; Postman tests with `pm.test` [KB#159] | Workflow file in `.github/workflows` [KB#941] |
| 5. Execution | Test Execution [KB#476] | Test Runner [KB#413] | `npx playwright test`, UI mode, sharding [KB#118] [KB#128] [KB#121]; Postman CLI `collection run` [KB#155] | Triggers, matrix, runners [KB#942] [KB#952] |
| 6. Defects | Bug work type, workflow with statuses and transitions [KB#440] [KB#441]; attach through REST [KB#453] | Create bug from a failing step [KB#414] | Trace viewer for evidence [KB#122] | Link the run in the bug |
| 7. Reporting | Xray JUnit import [KB#487]; dashboards and filters [KB#442] [KB#443] | Test analytics and the Tests tab [KB#433] [KB#422] | HTML reporter [KB#129] | Upload reports even on failure [KB#945]; job summary [KB#957] |
| 8. Completion | Release, filters of done work (JQL examples [KB#692]) | Archive plan and suites | Archive the repository tag | Retain artifacts within the retention limit [KB#956] |

## 6. The defect lifecycle

CTAL-TM describes a simple defect workflow as moving a defect report through states such as open, in progress, rejected, resolved and closed, with consecutive states normally belonging to different responsible roles, and recommends limiting report information to what defect management or process improvement will use [KB#1016] [KB#1017] [KB#1018]. The diagram applies that simple model.

```mermaid
stateDiagram-v2
  [*] --> Open: tester reports with evidence
  Open --> InProgress: triage accepts it and assigns a developer
  Open --> Rejected: triage finds not a defect, a duplicate, or cannot reproduce
  InProgress --> Resolved: developer delivers a fix
  Resolved --> Closed: tester confirms the fix and regression is green
  Resolved --> Open: tester finds the fix fails - reopen
  Rejected --> Closed: reporter agrees with the reason
  Rejected --> Open: reporter adds evidence and disagrees
  Closed --> [*]
```

Keep the number of states small: every extra state is a place where defects can wait with no owner (rule `R-DEFECTS-005`). Jira workflows map the steps and statuses of a work item, and transitions are the actions that move it between statuses [KB#440] [KB#441].

## 7. The pipeline view of execution

In a continuous-integration pipeline the same stages run automatically on every change. The CT-QDO syllabus recommends building a pipeline in incremental steps, starting from a walking skeleton, automating build and deployment, and keeping the commit stage near five minutes by splitting it into parallel jobs once it grows beyond that [KB#824]. The diagram shows the test part.

```mermaid
flowchart LR
  C0(["Commit or pull request"]) --> BLD["Build"]
  BLD --> UNIT["Unit and component tests"]
  UNIT --> G1{"All green?"}
  G1 -- "no: stop and fix the build" --> C0
  G1 -- "yes" --> API["API tests: Postman CLI or Playwright request fixture"]
  API --> UI["UI smoke tests: Playwright"]
  UI --> REP["Upload reports and traces, even on failure"]
  REP --> G2{"Quality gate passed?"}
  G2 -- "no: block the merge" --> C0
  G2 -- "yes" --> OK(["Merge or deploy to the next stage"])
```

Two rules matter most here. Publish the report even when the run is red (rule `R-CI-001`), and make a failed test fail the build and require the check before merging (rule `R-CI-003`).

## 8. Definition of Ready and Definition of Done for testing

In Agile the CTFL syllabus calls the exit criteria the Definition of Done, the team's objective measures for a releasable item, and the entry criteria for a user story to start development or testing the Definition of Ready [KB#986]. Typical exit criteria include coverage measures, the number of unresolved defects, defect density, failed test counts, and yes-or-no checks such as "planned tests executed" [KB#985]. The two checklists below are a starting point: adapt them with your team, because the syllabus defines the concepts, not the content. The lists are practice recommendations, each tied to the verified fact it rests on.

**Definition of Ready for testing (a story may enter testing when):**

- [ ] Acceptance criteria are written as scenarios or rules and each can be answered true or false [KB#998].
- [ ] The test basis (design, mock-ups, API contract) is available and reviewed [KB#1004].
- [ ] Product risks for the story are assessed by likelihood and impact [KB#991].
- [ ] Test data, accounts and the environment are named and available [KB#1042].
- [ ] The build is deployed and a smoke check passes (entry criterion for execution) [KB#984].
- [ ] The estimate for testing is recorded with its assumptions [KB#1011].
- [ ] Dependencies on other teams or third parties are known.

**Definition of Done for testing (a story is done when):**

- [ ] The planned test cases and exploratory sessions have run, and sessions had a charter and a debrief [KB#985] [KB#981].
- [ ] Coverage measures agreed in the plan are met: each test case names its coverage item [KB#976] [KB#978].
- [ ] No unresolved defect above the agreed severity remains; each fixed defect was confirmed and the regression set is green [KB#985] [KB#990].
- [ ] New or changed automated tests are in the suite, run in CI and are green; flaky tests are reported, not hidden [KB#1040].
- [ ] Traceability from requirement to test to result is updated [KB#975].
- [ ] The report is updated with progress, quality and risk measures, and residual risk is stated [KB#993] [KB#1007].
- [ ] Open questions and lessons learned are recorded for the retrospective.

Exit by running out of time or budget is also possible, if the stakeholders accept the risk that remains [KB#985]. Say so openly instead of calling the item done.

## 9. Common failure points in the workflow

| Where the workflow breaks | What it looks like | Fix |
|---|---|---|
| Stage 1 is skipped | Testers find requirement problems only at execution | Review the story before planning; rule `R-DESIGN-012` |
| Stage 4 has no entry check | Tests fail because the environment or data is wrong | Entry criteria and a smoke check; rule `R-MANAGEMENT-009` |
| Failures are all logged as defects | Mass failures at one timestamp; developers lose trust | Classify by cause; rule `R-AUTOMATION-013` |
| Defects close without confirmation | The same defect returns | Confirm, then regress; rule `R-DEFECTS-004` |
| Reports show only the pass rate | Surprise at release | Add risk and coverage; rule `R-MANAGEMENT-008` |
| Completion is skipped | The same problems appear next release | A short retrospective with data and owners |

## 10. Sources

1. ISTQB CTFL v4.0.1 syllabus, sections 1.4.1, 1.4.4, 4.2, 4.4, 5.1 to 5.5: https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/ — retrieved 2026-10-15 — KB entries 974, 975, 976 to 985, 986, 990, 994, 995, 998, 1003 to 1005.
2. ISTQB CTAL-TM v3.0 syllabus, sections 1.3, 2.1 to 2.3: https://istqb.org/certifications/certified-tester-advanced-level-test-management-ctal-tm-v3-0/ — retrieved 2026-10-15 — KB entries 1006 to 1025.
3. ISTQB CT-QDO v1.0 syllabus, CI/CD pipeline steps: https://istqb.org/certifications/ — retrieved 2026-10-15 — KB entry 824.
4. Microsoft Learn, Azure Test Plans and Azure Pipelines documentation: https://learn.microsoft.com/azure/devops/test/ — retrieved 2026-10-15 — KB entries 404 to 433.
5. Atlassian and Xray documentation: https://developer.atlassian.com and https://docs.getxray.app — retrieved 2026-10-15 — KB entries 440 to 499.
6. Playwright documentation: https://playwright.dev/docs/intro — retrieved 2026-10-15 — KB entries 111 to 137.
7. GitHub Actions documentation: https://docs.github.com/actions — retrieved 2026-10-15 — KB entries 941 to 962.
8. House workflow-diagram standard (drawing conventions): `skills/nj-workflow-diagram/SKILL.md` in the nj-plugin repository.
