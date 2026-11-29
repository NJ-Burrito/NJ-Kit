# Azure DevOps — Boards, Test Plans, Pipelines

> **Status:** current (Microsoft-hosted Azure DevOps Services docs, learn.microsoft.com). A rolling cloud service: no single version number applies (not confirmed).
> **Level:** Tool (work tracking, manual test management, CI/CD)   ·   **Last checked:** 2026-10-16 against learn.microsoft.com; Pipelines tasks and the Do-it-yourself files were checked locally, Boards and Test Plans need an organisation and were not run (`samples/RESULTS.md`)

## 1. What it is and when to use it

Azure DevOps is Microsoft's suite for planning, testing and shipping software. Three parts matter to a QA engineer:

- **Boards** track work: backlog items, tasks, bugs. A Kanban board shows each work item as a card in a column per workflow stage, and work-in-progress limits constrain how much is in progress at once [KB#420].
- **Test Plans** hold manual and exploratory testing: test plans, test suites, test cases, shared steps, parameters, a Test Runner that records results and creates bugs [KB#410][KB#413].
- **Pipelines** build and test code automatically from YAML, publish test results and artifacts [KB#423][KB#428][KB#432].

**Use it when** the team already works in the Microsoft ecosystem, or wants requirements, test cases, bugs and pipeline results in one tool with traceability between them: a requirement-based test suite is automatically linked to a backlog work item [KB#409], and you link a test to a requirement from the results section under the Tests tab of a build or release summary [KB#422].

| Need | Azure DevOps | Jira + Xray/Zephyr |
|---|---|---|
| Tracking + test cases + CI in one product | Yes (Boards, Test Plans, Pipelines) | Jira tracks; test management is a marketplace app; CI is separate |
| Manual test execution | Built in (Test Runner) [KB#413] | Through the app |
| Licensing | Manual test management needs the "Basic + Test Plans" access level [KB#416] | App licence per user/size |
| Best for | Microsoft-centred teams | Atlassian-centred teams |

Choose Jira when the organisation already runs on Atlassian. Do not choose Test Plans only for automated tests; automated results flow in from pipelines and do not need test cases authored by hand.

## 2. Setup

**What to check first.** (1) Your **access level**: Basic + Test Plans provides access to all features included in Basic and Azure Test Plans [KB#416]. Ask your administrator which level you hold before you plan to author test plans. (2) Your project's **process** (Agile, Scrum, Basic or CMMI), because it decides the work item type names. Scrum tracks work with product backlog items and tasks, code defects with Bug, and blocking issues with the Impediment type [KB#418]. The Agile and CMMI type lists were only partly confirmed from the fetched pages; open *Project settings > Process* to see your own types (not confirmed here).

**Windows and CI.** Boards and Test Plans are web-based, so no install is needed. For Pipelines you write `azure-pipelines.yml` in the repository. The `vmImage` input of a pool is valid only in the Microsoft-hosted pool [KB#430]; `ubuntu-latest` is the default Microsoft-hosted image for YAML pipelines when none is specified [KB#431]. Windows agents are available through other hosted-image labels (the current list is on the hosted-agents page; not confirmed here). A `*-latest` label can move to a newer image, so pin an explicit label if the pipeline must not change underneath you (general practice, not a quoted fact).

**Triggers.** YAML pipelines get an implied CI trigger on all branches unless the *Disable implied YAML CI trigger* setting is enabled, and `trigger: none` disables CI triggers [KB#432]. State your trigger explicitly in every pipeline.

## 3. Step-by-step guide

**Goal:** from a user story, create manual test cases, execute them with Test Runner, raise a bug from a failed step, and publish automated test results from a pipeline.

**Step 1. Create a test plan.** *Test Plans > New Test Plan*, name it `Checkout sprint plan`. A **Test Plan** groups test suites and test cases; a **Test Suite** groups test cases into scenarios; a **Test Case** defines a manual test [KB#410].

**Step 2. Choose suite types.** There are three suite types: static, requirement-based and query-based [KB#404].
- *Static:* a manual folder you fill by hand.
- *Requirement-based:* the suite is automatically linked to a backlog work item such as a user story [KB#409]. Requirement tracking is supported only for test cases linked through a requirement-based suite [KB#407], so use this type when you need coverage reports.
- *Query-based:* populated by a work item query, so matching test cases are included automatically [KB#406].

**Step 3. Write the test case.** Open the suite, *New > Test case*. Steps with expected results, for example:

| # | Action | Expected result |
|---|---|---|
| 1 | Open the cart with 2 items | Cart shows 2 lines and a total |
| 2 | Enter coupon `@Coupon@` | Discount line shown: `@Discount@` |
| 3 | Click Pay | Order confirmation page |

Parameters written as `@Name@` let the same test run with a table of values (a manual test can insert parameters in its steps and be repeated with a table of values) [KB#412]. Steps used in many tests (login) become **Shared Steps**, a separate work item type linked to each Test Case [KB#411].

**Step 4. Run it.** Select the test, *Run for web application*. Microsoft Test Runner runs manual tests, records the result of each step and can run tests against a specific build [KB#413].

**Step 5. Raise a bug.** When a step fails, mark it failed and select **Create bug** after entering a comment; the test steps and comments are added to the bug automatically [KB#414]. Check the generated bug title and severity before saving (the Mentor notes show a good bug).

**Step 6. Save results.** *Save and close* stores all test results in Azure Test Plans [KB#415].

**Step 7. Add an automated pipeline.** In `azure-pipelines.yml`:

```yaml
trigger:
  branches:
    include: [ main ]

pool:
  vmImage: 'ubuntu-latest'

steps:
  - script: npm ci
    displayName: Install
  - script: npx playwright install --with-deps
    displayName: Browsers
  - script: npx playwright test --reporter=junit
    displayName: Run tests
    env:
      PLAYWRIGHT_JUNIT_OUTPUT_FILE: results/junit.xml
  - task: PublishTestResults@2
    condition: succeededOrFailed()
    inputs:
      testResultsFormat: 'JUnit'
      testResultsFiles: 'results/junit.xml'
      failTaskOnFailedTests: true
```

This pipeline was parsed locally; running it needs an Azure DevOps organisation and an agent (`not run: needs an Azure DevOps organisation`).

`PublishTestResults@2` accepts the formats CTest, JUnit, NUnit 2, NUnit 3, Visual Studio Test (TRX) and xUnit 2, with JUnit as the default [KB#423]. `testResultsFiles` defaults to `**/TEST-*.xml` (change to `**/TEST-*.trx` for VSTest) [KB#424]; `mergeTestResults` and `failTaskOnFailedTests` both default to false [KB#425], so set `failTaskOnFailedTests: true` explicitly if you want the step to go red. The `script:` step and Playwright commands come from the Playwright page and are not part of the Azure docs fetched here; `condition: succeededOrFailed()` makes sure results publish even when tests fail (standard pipeline condition; not individually confirmed in this KB).

## 4. Core features with examples

### 4.1 Boards and queries
Boards show work items as cards [KB#420]. Queries use WIQL. The REST *Query By Wiql* call returns only work item IDs regardless of the SELECT fields, so you need a second call to fetch full work items by ID [KB#421]. A query to find open bugs:

```sql
SELECT [System.Id], [System.Title], [System.State]
FROM WorkItems
WHERE [System.TeamProject] = @project
  AND [System.WorkItemType] = 'Bug'
  AND [System.State] <> 'Closed'
ORDER BY [Microsoft.VSTS.Common.Priority] ASC
```

A query like this can also drive a **query-based test suite** [KB#406].

### 4.2 Test plans, suites, cases
See Steps 1 to 3. Suites can be organised by feature, sprint or release. Use requirement-based suites for coverage and query-based suites for "all regression-tagged cases" [KB#404][KB#406].

### 4.3 Shared steps and parameters
Shared Steps and Shared Parameters are separate work item types linked to Test Cases by the *Test Cases/Shared Steps* and *Reference By/References* link types [KB#411]. Fix a shared login step once and every test using it changes.

### 4.4 Test Runner and bugs
Test Runner records per-step results [KB#413]; failing a step, entering a comment and selecting Create bug adds the steps and comments to the bug [KB#414]. Use it for manual regression and exploratory sessions.

### 4.5 Exploratory testing
The **Test & Feedback** extension helps teams run exploratory tests and collect feedback; team members use it to submit bugs and capture screenshots and recordings [KB#434]. Use it for charter-based sessions: write the charter, run the session, file bugs with evidence.

### 4.6 Pipelines: tasks that matter to QA
- `PublishTestResults@2` [KB#423][KB#424][KB#425].
- `VSTest@3` is the newest version of the VSTest task and should be used; `testAssemblyVer2` is required when `testSelector` is `testAssemblies` [KB#426].
- `DotNetCoreCLI@2` with `command: test` has `publishTestResults` default to true [KB#427].
- `PublishPipelineArtifact@1`: `targetPath` defaults to `$(Pipeline.Workspace)` and `publishLocation` to `pipeline` [KB#428]; artifacts can be published as a pipeline artifact or to a file share [KB#435].
- `Bash@3`: `targetType` defaults to `filePath`; use `inline` to put script text directly [KB#429].

```yaml
- task: DotNetCoreCLI@2
  inputs:
    command: 'test'
    projects: '**/*Tests.csproj'
    publishTestResults: true

- task: PublishPipelineArtifact@1
  condition: succeededOrFailed()
  inputs:
    targetPath: 'playwright-report'
    artifact: 'playwright-report'
    publishLocation: 'pipeline'
```

### 4.7 Test analytics and traceability
Test analytics gives near real-time visibility into pass rate and results for builds and releases [KB#433]. In requirements traceability a test is linked to a requirement from the results section under the Tests tab of a build or release summary [KB#422]. These are what you show a release manager.

## 5. Best practices

1. **One requirement-based suite per story or feature** so traceability is automatic [KB#409][KB#407].
2. **Reuse with shared steps** (login, navigation) [KB#411].
3. **Parameterise** repeated scenarios instead of cloning cases [KB#412].
4. **Write a real expected result** in every step; "works" is not testable.
5. **Create bugs from Test Runner,** not by hand, to keep the evidence [KB#414].
6. **State pipeline triggers explicitly;** do not live with the implied all-branch trigger [KB#432].
7. **Always publish results, even on failure,** and set `failTaskOnFailedTests` deliberately [KB#425].
8. **Pin the hosted image** when stability matters; `*-latest` labels move.
9. **Keep automated tests in code and manual tests in Test Plans;** link both to the requirement. Do not duplicate every automated check as a manual case.

## 6. Integration

**CI to Test Plans.** Publish JUnit/TRX through `PublishTestResults@2` so results show in the pipeline Tests tab [KB#423][KB#433]. Associating automated tests with Test Case work items is a further feature of Test Plans not confirmed from the fetched pages.

**Playwright, Newman or k6 in a pipeline.** Run them in `script:` steps; install lines and commands are on those tools' pages. Publish the JUnit file with `PublishTestResults@2` and the HTML report with `PublishPipelineArtifact@1` [KB#428].

**With Jira.** Teams that track requirements in Jira but run CI in Azure Pipelines can keep Jira keys in test names so results map back; the integration route is the Jira page's JUnit import.

**Reporting.** Test analytics and the Tests tab for pipeline runs [KB#433][KB#422]; Kanban board and queries for work progress [KB#420][KB#421].

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Cannot see Test Plans / create cases | Wrong access level | Ask for Basic + Test Plans [KB#416] | The menu is missing or read-only |
| Coverage report empty | Cases added to a static suite, not requirement-based | Use requirement-based suites for tracked coverage [KB#407] | Backlog item shows no linked tests |
| Pipeline green but no test results | Wrong file pattern for the format | Match pattern to format; TRX needs `**/TEST-*.trx` [KB#424] | Tests tab empty |
| Failed tests do not fail the build | `failTaskOnFailedTests` defaults to false | Set it to true [KB#425] | Red tests in the tab with a green run |
| Unexpected builds on every branch | Implied trigger [KB#432] | Declare `trigger:` explicitly | Many runs after a push to a feature branch |
| Pipeline changes overnight | `windows-latest` moves | Pin the image label | A sudden toolchain difference |
| WIQL query returns only ids | API behaviour [KB#421] | Second call by id | Missing fields in a script |
| Assuming work item names across projects | Processes differ | Check *Project settings > Process* for the exact type names (not confirmed here for Agile and CMMI) | A query by type name returns nothing |
| Hand-written bugs without evidence | Skipping Create bug | Use Test Runner [KB#414] | Developers ask "how do I reproduce?" |

## 8. Mentor notes

**Learn first:** the four fields of a good test case (title, precondition, steps, expected result) and the difference between the three suite types [KB#404]. Then run ten cases in Test Runner and file one bug from a failed step [KB#414].

**Practise this week:** Day 1 find your access level and project process. Day 2 create a requirement-based suite for one story [KB#409]. Day 3 write a case with a parameter table [KB#412]. Day 4 execute it and raise a bug. Day 5 build a pipeline that runs one automated check and publishes JUnit [KB#423].

**A mistake juniors make:** treating "number of test cases" as progress. Report coverage per requirement and the Tests tab trend, not a count.

**A good bug (what Create bug should contain):** title in the form *Coupon applied twice on page refresh*, repro steps (auto-filled from the failed steps [KB#414]), actual vs expected, environment and build, screenshot/recording, severity and link to the requirement.

**How to show the skill:** bring a one-page traceability view: requirement, linked test cases, last result, open bugs [KB#422].

## 9. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A six-person team ships an invoicing app every two weeks. Manual tests live in a spreadsheet; bugs live in Boards.

**Problem.** Nobody can say which stories were tested for a release, and failed manual tests are re-described by hand in bugs.

**What was applied.** Test cases moved to Test Plans with requirement-based suites per story [KB#409]; shared steps for login [KB#411]; Test Runner for execution with Create bug [KB#414]; a pipeline running the Playwright smoke pack and publishing JUnit with failures failing the run [KB#423][KB#425]; test analytics reviewed at the release meeting [KB#433].

**Measurable outcome (scenario figures).** Release sign-off went from "ask QA" to a single board view; bug reports needed one fewer round of "steps please" because Test Runner attached them [KB#414]; the pipeline caught a broken coupon path on the first run after the merge.

**Lesson.** Traceability is a by-product of structuring suites by requirement, not extra reporting work.

## 10. Do it yourself

Azure DevOps itself needs an organisation, so these three tasks work on the files you would commit or paste into it, and each done-test runs on your own machine (Python 3 and `uv`). Running the pipeline or the query in a real organisation is `not run: needs an Azure DevOps organisation`. No steps are given.

### Task 1: A pipeline that publishes results and fails on red tests

Write `azure-pipelines.yml`: it triggers only on `main`, uses the `ubuntu-latest` Microsoft-hosted image, has one `script:` step, and ends with a `PublishTestResults@2` step that reads `results/junit.xml` in the JUnit format, runs even when the tests fail, and makes the step fail when tests fail.

Done when:

```bash
uv run --with pyyaml python -c "import yaml;d=yaml.safe_load(open('azure-pipelines.yml'));t=[s for s in d['steps'] if s.get('task')=='PublishTestResults@2'][0]['inputs'];print(d['trigger']['branches']['include'],d['pool']['vmImage'],t['failTaskOnFailedTests'])"
```

Expected: the output is `['main'] ubuntu-latest True` and the exit code is 0.

### Task 2: A WIQL query for open bugs

Write `open-bugs.wiql`: select the id, title and state of the work items of type Bug in the current project whose state is not Closed, ordered by priority ascending.

Done when:

```bash
python -c "q=open('open-bugs.wiql').read(); print('FROM WorkItems' in q, 'Bug' in q, 'ORDER BY' in q)"
```

Expected: the output is `True True True` and the exit code is 0.

### Task 3: A parameterised test case

Write `login-case.md` with two parts: a `## Steps` table (columns `#`, `Action`, `Expected result`) whose steps use the parameters `@Coupon@` and `@Discount@`, and a `## Parameters` table with one column per parameter and two data rows.

Done when:

```bash
python -c "import re;t=open('login-case.md').read();a,b=t.split('## Parameters');p=sorted(set(re.findall(r'@(\w+)@',a)));r=[l for l in b.splitlines() if l.startswith('|')];print(p==sorted(c.strip() for c in r[0].strip('|').split('|')),len(r)-2)"
```

Expected: the output is `True 2` and the exit code is 0.

## 11. Check yourself

Three questions in `practice/azure-devops.md` test the tasks: Q-azure-devops-01 (objective TASK-1), Q-azure-devops-02 (objective TASK-2) and Q-azure-devops-03 (objective TASK-3). Seven more questions in the same bank cover sections 1 to 6. Answer them closed-book; the key and the reasons are in `practice/azure-devops.key.md`.

## 12. Sources

1. Azure DevOps docs: Create test suites — https://learn.microsoft.com/en-us/azure/devops/test/create-test-suites — retrieved 2026-10-15 — [KB#404][KB#406][KB#407][KB#409]
2. Azure DevOps docs: about-work-items — https://learn.microsoft.com/en-us/azure/devops/boards/work-items/about-work-items — retrieved 2026-10-15 — [KB#410]
3. Azure DevOps docs: share-steps-between-test-cases — https://learn.microsoft.com/en-us/azure/devops/test/share-steps-between-test-cases — retrieved 2026-10-15 — [KB#411]
4. Azure DevOps docs: repeat-test-with-different-data — https://learn.microsoft.com/en-us/azure/devops/test/repeat-test-with-different-data — retrieved 2026-10-15 — [KB#412]
5. Azure DevOps docs: run-manual-tests — https://learn.microsoft.com/en-us/azure/devops/test/run-manual-tests — retrieved 2026-10-15 — [KB#413][KB#414][KB#415]
6. Azure DevOps docs: access-levels — https://learn.microsoft.com/en-us/azure/devops/organizations/security/access-levels — retrieved 2026-10-15 — [KB#416]
7. Azure DevOps docs: scrum-process — https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/scrum-process — retrieved 2026-10-15 — [KB#418]
8. Azure DevOps docs: kanban-overview — https://learn.microsoft.com/en-us/azure/devops/boards/boards/kanban-overview — retrieved 2026-10-15 — [KB#420]
9. Azure DevOps docs: wiql-syntax — https://learn.microsoft.com/en-us/azure/devops/boards/queries/wiql-syntax — retrieved 2026-10-15 — [KB#421]
10. Azure DevOps docs: requirements-traceability — https://learn.microsoft.com/en-us/azure/devops/pipelines/test/requirements-traceability — retrieved 2026-10-15 — [KB#422]
11. Azure DevOps docs: PublishTestResults@2 — https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/publish-test-results-v2 — retrieved 2026-10-15 — [KB#423][KB#424][KB#425]
12. Azure DevOps docs: VSTest@3 — https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/vstest-v3 — retrieved 2026-10-15 — [KB#426]
13. Azure DevOps docs: DotNetCoreCLI@2 — https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/dotnet-core-cli-v2 — retrieved 2026-10-15 — [KB#427]
14. Azure DevOps docs: PublishPipelineArtifact@1 — https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/publish-pipeline-artifact-v1 — retrieved 2026-10-15 — [KB#428]
15. Azure DevOps docs: Bash@3 — https://learn.microsoft.com/en-us/azure/devops/pipelines/tasks/reference/bash-v3 — retrieved 2026-10-15 — [KB#429]
16. Azure DevOps docs: pool YAML — https://learn.microsoft.com/en-us/azure/devops/pipelines/yaml-schema/pool — retrieved 2026-10-15 — [KB#430]
17. Azure DevOps docs: Microsoft-hosted agents — https://learn.microsoft.com/en-us/azure/devops/pipelines/agents/hosted — retrieved 2026-10-15 — [KB#431]
18. Azure DevOps docs: trigger YAML — https://learn.microsoft.com/en-us/azure/devops/pipelines/yaml-schema/trigger — retrieved 2026-10-15 — [KB#432]
19. Azure DevOps docs: test analytics — https://learn.microsoft.com/en-us/azure/devops/pipelines/test/test-analytics — retrieved 2026-10-15 — [KB#433]
20. Azure DevOps docs: Test & Feedback extension — https://learn.microsoft.com/en-us/azure/devops/test/perform-exploratory-tests — retrieved 2026-10-15 — [KB#434]
21. Azure DevOps docs: pipeline artifacts — https://learn.microsoft.com/en-us/azure/devops/pipelines/artifacts/pipeline-artifacts — retrieved 2026-10-15 — [KB#435]

Not confirmed: Agile and CMMI work item lists beyond the Bug type; the Test Case work item as a member of each process; Test Plans pricing; Services vs Server differences; the name of the traceability link type; associating automated tests with test cases. Research checkpoint: `research/azure-devops.md`.
