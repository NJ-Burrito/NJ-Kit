# Jira and test management (Xray, Zephyr Scale) — overview

> **Status:** Jira Cloud and Xray Cloud docs are undated, so no version is recorded (not confirmed). Atlassian states Jira Software Data Center end of life is March 28, 2029 [KB#462]; new customers could no longer buy new Data Center subscriptions from March 30, 2026 [KB#465].
> **Level:** Tool (issue tracking + test management)   ·   **Last checked:** 2026-10-15

## 1. What it is and when to use it

Jira is Atlassian's issue tracker. A Jira Cloud work item can represent a software bug, a project task, or a leave request form [KB#436], so the same tool tracks stories, bugs and tasks [KB#437]. A *work type* (formerly "issue type") defines a type of task by capturing relevant information in its unique fields [KB#438]; in company-managed spaces, work types also act as labels that help sort and report on tasks [KB#439].

Jira itself does **not** manage test cases, test runs and coverage. For that, teams add a marketplace app. Two common ones:

- **Xray** adds issue types `Test`, `Test Set`, `Precondition`, `Test Plan` and `Test Execution` [KB#472][KB#474][KB#476][KB#479], with Manual, Generic and Cucumber test types [KB#467].
- **Zephyr Scale** (Cloud, formerly TM4J) adds a test library, test cycles and test plans, with Jira links in a Traceability section [KB#494][KB#496][KB#499][KB#501].

| Need | Plain Jira | Jira + Xray | Jira + Zephyr Scale |
|---|---|---|---|
| Track bugs and stories | Yes | Yes | Yes |
| Reusable test cases, executions | No | Yes, as Jira issues | Yes, in a test library [KB#499] |
| Coverage of a requirement | Manual links only | Test coverage status depends on related Tests [KB#492] | Traceability section [KB#501] |
| Automation results import | No | REST import: JUnit, Cucumber [KB#487][KB#490] | Not confirmed here (REST endpoints not fetched) |

**Use Jira when** your organisation tracks work in Atlassian. **Add Xray or Zephyr when** you need test cases, executions and traceability inside Jira. If the team is on Azure DevOps, see that page instead. A neutral comparison beyond the rows above is not possible from the sources fetched (pricing and feature parity are not confirmed).

## 2. Setup

**What you need.** A Jira Cloud site, a space (project), and permission to create work items in it. The REST call that creates an issue needs the Create issues permission in the target project [KB#451]. For Xray or Zephyr, an administrator installs the app from the Atlassian Marketplace. Data Center (self-hosted) is on an end-of-life track [KB#462][KB#465], so new learning should target Cloud.

**API access.** Jira Cloud REST API basic authentication uses an Atlassian account email address and an API token [KB#460]. Create the token in your Atlassian account security settings and keep it in a CI secret, never in the repository. Xray Cloud has its own REST API: global base URL `https://xray.cloud.getxray.app/`, with regional endpoints for deployments that use data residency (use the URL that matches your Xray region) [KB#481]; you obtain a token from a Client Id and Client Secret, and it expires after 24 hours [KB#483]. The rate limit is 300 requests per 5 minutes for Xray Standard and 1000 for Xray Enterprise [KB#485].

**Windows and CI.** Everything here is a web app or a REST call, so `curl` on Windows (PowerShell or Git Bash) is enough to try the examples.

## 3. Step-by-step guide

**Goal:** report a bug with evidence, link it to its story, then show automated results in Jira.

**Step 1. Write the bug.** Create a work item of type Bug in the space. A bug report that developers act on has: a title with the symptom and place (*Coupon applied twice after page refresh*), environment and build, numbered steps, expected vs actual result, evidence, and a link to the story it breaks. Priority is a standard field (queries use it, for example `priority = High` [KB#449]). A *severity* field is not part of the documents fetched here; many teams add a custom field for it (not confirmed).

**Step 2. Attach evidence.** Through the UI, drag a screenshot or recording onto the work item. Through the API, attachments go to `/rest/api/3/issue/{issueIdOrKey}/attachments` [KB#455] as multipart/form-data with the file in a form field named `file` and the header `X-Atlassian-Token: no-check` [KB#453]:

```bash
curl --location --request POST \
  'https://your-domain.atlassian.net/rest/api/3/issue/SHOP-231/attachments' \
  -u "qa@example.com:$JIRA_API_TOKEN" \
  -H 'X-Atlassian-Token: no-check' \
  -F 'file=@screenshot.png'
```

The `-u` form follows the basic-auth rule of email plus API token [KB#460].

**Step 3. Link the bug to the story.** In the work item, choose *Link work item*, relation *is caused by* / *relates to* (names depend on your site's link types; not confirmed). Keep the story key in the bug title too if your team's filters depend on it.

**Step 4. Move it through the workflow.** A workflow maps out the steps and statuses a task can go through and defines the process [KB#440]. Transitions are the actions that move a work item between statuses [KB#441]. Typical bug path: *Open > In Progress > In Review > Ready for QA > Done*, with *Re-opened* when your re-test fails. Your site may differ.

**Step 5. Find your work with JQL.** See the JQL section below.

**Step 6. Import automated results into Xray.** After a Playwright or other run produces `junit.xml`, send it to Xray Cloud. The import endpoint path is `/api/v1/import/execution/junit` with `projectKey` as a query parameter [KB#487]:

```bash
curl --request POST \
  -H "Authorization: Bearer $token" \
  --data @"junit.xml" \
  "https://xray.cloud.getxray.app/api/v1/import/execution/junit?projectKey=SHOP"
```

The curl example in the docs sends the XML with the bearer token; the HTTP method is shown by the example rather than in words (confirm on the page for your Xray version). Cucumber JSON results go to `/api/v1/import/execution/cucumber/multipart` [KB#490]. Xray creates or updates a Test Execution containing the results.

## 4. Core features with examples

### 4.1 JQL (Jira Query Language)
JQL filters work items. Examples from Atlassian's documentation:

```
type = Bug
priority = High
status in (Done, Duplicate) and statusCategory = Done ORDER BY assignee
fixVersion in unreleasedVersions() OR fixVersion is empty
```

`type = Bug` finds work items whose work type is Bug [KB#694]; `priority = High` filters by priority [KB#449]; the `status in (...)` form lists done statuses [KB#692]; `fixVersion in unreleasedVersions() OR fixVersion is empty` selects unscheduled or unreleased-version work items [KB#693]. A useful QA query combines them (this combination is composed from the fields above, not copied from the docs):

```
project = SHOP AND type = Bug AND priority = High AND statusCategory != Done ORDER BY created DESC
```

In the REST v3 reference, 'Search for issues using JQL (GET)' is marked 'Currently being removed', and the enhanced JQL search is available at `/rest/api/3/search/jql` [KB#458].

**Check a query without a site.** The tool `samples/jira/tasks/jqlcheck.py` of this project is a small syntax checker, not Jira: it accepts `field operator value` clauses, `AND`, `OR`, `NOT`, parentheses, `in (...)` lists, `is empty`, functions such as `unreleasedVersions()` and `ORDER BY`, prints the normalised query and exits 1 on a syntax error. It does not know your site's fields, so a clean parse says the syntax is right, not that the query finds anything.

### 4.2 Filters and dashboards
A saved search is called a filter and can be updated, shared, subscribed, deleted, copied and starred [KB#442]. Any Jira user can create a dashboard [KB#443]. Build a "Bugs by priority and status" dashboard gadget over a saved filter for the standing report.

### 4.3 Creating issues through the API
`POST /rest/api/3/issue` creates an issue, or a subtask when subtask creation is enabled, and needs Create issues permission in the target project [KB#451]. A minimal body is `{"fields": {"project": {"key": "SHOP"}, "summary": "...", "issuetype": {"name": "Bug"}}}` (the JSON body example was not captured from the fetched page; check the API reference for required fields in your space).

### 4.4 Xray: tests, sets, plans, executions
- **Test types:** Manual (Steps kind, default), Generic (Unstructured) and Cucumber (Gherkin) [KB#467]; the default type is assigned automatically when a Test or Precondition is created [KB#470].
- **Precondition:** like step 0 for Tests, and must have the same kind as the test type it is associated with [KB#474].
- **Test Set:** a flat list of Tests used as the basis for Test Executions or Test Plans [KB#472].
- **Test Execution:** an issue type that aggregates a collection of Tests you choose [KB#476].
- **Test Plan:** a static Test Plan takes Tests added via the Xray issue picker; dynamic Test Plans require Xray Enterprise [KB#479].
- **Coverage:** the test coverage status of a coverable issue (for example a story) depends on the status of its related Tests [KB#492].

Typical flow: Story > Tests (linked) > Test Plan for the release > Test Execution per build > results (manual or imported) > coverage status on the story.

### 4.5 Zephyr Scale (Cloud) in brief
Test cycles are containers of ordered test cases assigned to testers and environments [KB#494]. Test plans behave as a group of linked test cycles for aggregated reports [KB#496]. Test cases in the library can be shared across Jira spaces [KB#499], and test artifacts link to a Jira issue in the Traceability section [KB#501]. Zephyr Squad and Zephyr Essential: status not verified; check the vendor's current policy before choosing them.

### 4.6 Authentication for Xray
Exchange Client Id and Client Secret for a token (valid 24 hours [KB#483]) and send it as `Authorization: Bearer ...`. In CI, fetch a fresh token at the start of each job; do not store the token.

## 5. Best practices

1. **One bug, one problem.** Do not bundle three symptoms into one work item.
2. **Reproduce twice before filing,** and include the build or version.
3. **Evidence on every bug:** screenshot or video, logs, request/response for API issues [KB#453].
4. **Link every Test to a requirement,** so coverage status is meaningful [KB#492].
5. **Use Test Plans for releases and Test Executions for runs,** not one giant execution [KB#476][KB#479].
6. **Keep JQL filters shared and named** (`QA - Open High Bugs`) [KB#442]; dashboards read from filters [KB#443].
7. **Name automated tests with the Jira key** so JUnit imports map to requirements [KB#487].
8. **Secrets in CI secrets only;** rotate API tokens [KB#460].
9. **Mind rate limits** when scripting Xray calls: 300 requests per 5 minutes on Standard [KB#485]; batch results into one import rather than one call per test.

## 6. Integration

**GitHub Actions.** After the test step, a job step posts `junit.xml` with the curl command in section 3 [KB#487], using secrets for the Client Id, Client Secret and token. See the GitHub Actions page for the surrounding workflow.

**Azure Pipelines.** Publish JUnit to the pipeline Tests tab with `PublishTestResults@2`, then call the same Xray endpoint from a script step (see the Azure DevOps page).

**Playwright / Selenium / Cypress.** All can emit JUnit; Cucumber-based suites can emit Cucumber JSON for the cucumber endpoint [KB#490].

**Reporting.** Jira dashboards over filters [KB#442][KB#443]; Xray coverage on the story [KB#492]; Zephyr aggregated reports from test plans [KB#496].

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Testing work lives in a spreadsheet, bugs in Jira | No test-management app | Choose Xray/Zephyr or Azure Test Plans; link to stories | Nobody can list tests per story |
| Attachment upload returns an error | Missing `X-Atlassian-Token: no-check` header or wrong field name | Field `file` and the header [KB#453] | 4xx on upload |
| Expired Xray token | Token lasts 24 hours [KB#483] | Fetch token per CI job | An authorisation error on night runs |
| Hitting Xray rate limits | One API call per test [KB#485] | One JUnit import per run | Rate-limit errors |
| Using the search endpoint marked for removal | Old scripts [KB#458] | Use `/rest/api/3/search/jql` | Removal notices in the API reference |
| Precondition with the wrong kind | Mixed test types [KB#474] | Match precondition kind to the test type | Cannot associate precondition |
| Expecting dynamic Test Plans on Standard | Needs Enterprise [KB#479] | Check the licence first | Option missing |
| Planning on Data Center | EOL March 28, 2029 [KB#462] | Plan Cloud | Vendor notices |
| Severity assumed to exist | Not a standard field here | Add a custom field and agree values | Reports without severity |

## 8. Mentor notes

**Learn first:** the bug lifecycle in your workflow [KB#440][KB#441] and five JQL queries you will use daily [KB#694][KB#449][KB#692].

**Practise this week:** Day 1 file one bug with a screenshot. Day 2 write and save three filters. Day 3 build a dashboard from them [KB#443]. Day 4 try the attachment curl against a sandbox space. Day 5 if Xray is installed, create a Test, a Test Plan and a Test Execution and watch the story's coverage change [KB#492].

**A mistake juniors make:** filing a bug with the title "login not working". Name the symptom, the place and the condition. Another: closing a bug because "cannot reproduce" without trying the reporter's data and build.

**How to show the skill at work:** keep a personal filter of bugs you filed that are still open and re-test them before the stand-up. Be the person whose bugs developers can fix without asking a question.

## 9. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A product team of eight uses Jira for stories. Test cases are in a document; automated Playwright results are only in CI logs.

**Problem.** For each release nobody can answer "which stories have passing tests?", and bug reports lack evidence.

**What was applied.** The team installed Xray; each story got linked Tests [KB#476][KB#492]; a Test Plan per release held the regression Tests [KB#479]; the pipeline imported `junit.xml` to Xray after each run [KB#487]; a QA dashboard ran on shared filters [KB#442][KB#443]. A bug template required environment, steps and an attachment [KB#453].

**Measurable outcome (scenario figures).** Release readiness was read from the stories' coverage status in two minutes instead of a half-day meeting; reopened bugs fell because every bug carried reproducible steps and evidence.

**Lesson.** The tool does not create quality; linking tests to requirements and importing automated results does.

## 10. Do it yourself

Three tasks. Work in `samples/jira/tasks` of this project, where the checker `jqlcheck.py` and the local stand-in `mock_jira.py` live (Python 3, `curl`). No Jira site is needed: Tasks 1 and 2 are checked by the syntax parser, Task 3 by a local stand-in server that checks only the request shape cited on this page [KB#453]. Each task has one done-test: run the command; it must print what is expected. No steps are given.

### Task 1: Open high-priority bugs, newest first

Write `task1.jql`: bugs of the space `SHOP` with priority High whose status category is not Done, newest created first.

Done when:

```bash
python jqlcheck.py task1.jql --has "project = SHOP" --has "type = Bug" --has "priority = High" --has "statusCategory != Done" --order "created DESC"
```

Expected: the first line is your normalised query, the last line is `ok`, and the exit code is 0.

### Task 2: Bugs not fixed in a released version

Write `task2.jql`: bugs whose fix version is in an unreleased version or is empty. Mind the precedence of `AND` and `OR`: the bug type must apply to both alternatives.

Done when:

```bash
python jqlcheck.py task2.jql --has "type = Bug" --has "fixVersion in unreleasedVersions()" --has "fixVersion is empty"
```

Expected: the first line is exactly `type = Bug AND (fixVersion in unreleasedVersions() OR fixVersion is empty)`, the last line is `ok`, and the exit code is 0.

### Task 3: Attach evidence to a bug

Start the stand-in in a second terminal with `python mock_jira.py`. Write `task3.sh`: one `curl` command that attaches `screenshot.png` to the work item `SHOP-1` on `http://127.0.0.1:8099`, as the Jira page describes the attachment call, and prints the HTTP status code as its last line.

Done when:

```bash
bash task3.sh
```

Expected: the output ends with these two lines (the size may differ), and the exit code is 0. Without the right header the stand-in refuses the call, and without the form field named `file` it reports a bad request.

```text
[{"filename": "screenshot.png", "size": 212}]
200
```

## 11. Check yourself

Three questions in `practice/jira.md` test the tasks, one per task:

```text
Q-jira-01  TASK-1
Q-jira-02  TASK-2
Q-jira-03  TASK-3
```

The other questions in the same bank cover the step-by-step guide, the features and the integration. Answer them closed-book; the key and the reasons are in `practice/jira.key.md`.

## 12. Sources

1. Jira Cloud docs: What is a work item — https://support.atlassian.com/jira-software-cloud/docs/what-is-a-work-item/ — retrieved 2026-10-15 — [KB#436][KB#437]
2. Jira Cloud docs: work types differ by space type — https://support.atlassian.com/jira-software-cloud/docs/issue-types-how-do-team-managed-and-company-managed-projects-differ/ — retrieved 2026-10-15 — [KB#438][KB#439]
3. Jira Cloud docs: how to create workflows — https://support.atlassian.com/jira-software-cloud/docs/how-to-create-workflows/ — retrieved 2026-10-15 — [KB#440][KB#441]
4. Jira Cloud docs: save your search as a filter — https://support.atlassian.com/jira-software-cloud/docs/save-your-search-as-a-filter/ — retrieved 2026-10-15 — [KB#442]
5. Jira Cloud docs: create and edit dashboards — https://support.atlassian.com/jira-software-cloud/docs/create-and-edit-dashboards/ — retrieved 2026-10-15 — [KB#443]
6. Jira Cloud docs: JQL fields — https://support.atlassian.com/jira-software-cloud/docs/jql-fields/ — retrieved 2026-10-15 — [KB#449][KB#694]
7. Jira Cloud platform REST v3: issues — https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issues/ — retrieved 2026-10-15 — [KB#451]
8. Jira Cloud platform REST v3: issue attachments — https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issue-attachments/ — retrieved 2026-10-15 — [KB#453][KB#455]
9. Jira Cloud platform REST v3: issue search — https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issue-search/ — retrieved 2026-10-15 — [KB#458]
10. Jira Cloud platform: basic auth for REST APIs — https://developer.atlassian.com/cloud/jira/platform/basic-auth-for-rest-apis/ — retrieved 2026-10-15 — [KB#460]
11. Atlassian: Data Center end-of-life — https://www.atlassian.com/licensing/data-center-end-of-life — retrieved 2026-10-15 — [KB#462][KB#465]
12. Xray Cloud docs: space settings test types — https://docs.getxray.app/space/XRAYCLOUD/44566481/Space%20Settings%3A%20Test%20Types — retrieved 2026-10-15 — [KB#467][KB#470]
13. Xray Cloud docs: Test Set — https://docs.getxray.app/space/XRAYCLOUD/44565163/Test%20Set — retrieved 2026-10-15 — [KB#472]
14. Xray Cloud docs: Precondition — https://docs.getxray.app/space/XRAYCLOUD/44565159/Precondition — retrieved 2026-10-15 — [KB#474]
15. Xray Cloud docs: Test Execution — https://docs.getxray.app/space/XRAYCLOUD/44565117/Test%20Execution — retrieved 2026-10-15 — [KB#476]
16. Xray Cloud docs: Test Plan — https://docs.getxray.app/space/XRAYCLOUD/44565153/Test%20Plan — retrieved 2026-10-15 — [KB#479]
17. Xray Cloud docs: REST API — https://docs.getxray.app/space/XRAYCLOUD/44565892/REST%20API — retrieved 2026-10-15 — [KB#481][KB#483][KB#485]
18. Xray Cloud docs: Import Execution Results - REST — https://docs.getxray.app/space/XRAYCLOUD/44566897/Import%20Execution%20Results%20-%20REST — retrieved 2026-10-15 — [KB#487][KB#490]
19. Xray Cloud docs: coverage status calculation — https://docs.getxray.app/space/XRAYCLOUD/44565101/Understanding%20the%20calculation%20of%20coverage%20status%20and%20the%20status%20of%20Tests — retrieved 2026-10-15 — [KB#492]
20. SmartBear TM4J (Zephyr Scale Cloud) docs: workflow strategies — https://support.smartbear.com/tm4j-cloud/docs/en/get-started/workflow-strategies.html — retrieved 2026-10-15 — [KB#494][KB#496][KB#499][KB#501]
21. Jira Cloud docs: example JQL queries for board filters — https://support.atlassian.com/jira-software-cloud/docs/example-jql-queries-for-board-filters/ — retrieved 2026-10-15 — [KB#692][KB#693]

Not run: the REST calls and the Xray import need a Jira site and an Xray Cloud account; the page's tasks use a syntax parser and a local stand-in instead (see `samples/RESULTS.md`).

Not confirmed: a standard severity field; a Jira Cloud vs Data Center feature comparison; Zephyr Squad and Essential status; Zephyr REST endpoints; the JSON body of the create-issue call. Research checkpoint: `research/jira.md`.
