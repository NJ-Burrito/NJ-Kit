# Postman and Newman — API testing

> **Status:** Postman app: current. **Newman 6.2.3 is no longer maintained** and does not support the collection v3 format used since Postman v12; Postman names the Postman CLI as the preferred runner [KB#139][KB#143][KB#144][KB#145].
> **Level:** Tool (API testing, manual and automated)   ·   **Last checked:** 2026-10-16 against learning.postman.com and the Newman README; the collections and commands on this page were run with Newman against the public practice API on that date (`samples/RESULTS.md`)

## 1. What it is and when to use it

Postman is an application for building, sending and testing HTTP requests. You group requests into *collections*, attach JavaScript test scripts to them, and run the whole collection by hand in the *collection runner*, from a command line, or on a schedule in a *monitor*. Newman is the older open-source command-line runner for Postman collections; the Postman CLI is its successor.

**Use Postman when** you need to explore an API quickly, share a set of working requests with developers, write assertions on status codes and response bodies without a full code project, or run a smoke test of an environment on a schedule. Postman monitors continuously check the health and performance of APIs [KB#165]. Postman mocks use JavaScript request handlers and response logic to return dynamic responses, so front-end work can start before the back end is ready [KB#164].

| Need | Postman | Playwright `request` fixture | Code library (REST Assured, requests) |
|---|---|---|---|
| Learning curve | Lowest: a GUI | Needs TypeScript | Needs a language and project |
| Version control | Collection JSON export, awkward diffs | Plain code in git | Plain code in git |
| Shared with non-coders | Yes | No | No |
| Best at | Exploration, quick regression, contract smoke | API + UI in one test | Large, complex API suites |

Choose code when the suite grows large, needs loops, database checks or heavy data setup. Choose Postman for exploration and for the first automated API smoke pack.

## 2. Setup

**Versions checked:** the npm registry record lists Newman 6.2.3 [KB#139]; Newman is licensed Apache-2.0 [KB#142]; its README says to ensure Node.js >= v16 [KB#140]. The Postman app and Postman CLI are rolling releases; no single version is recorded here (not confirmed).

**Postman app (Windows).** Download the installer from the vendor and sign in. The Free plan is limited to one user and cannot create a team (March 2026 plan change) [KB#157]; collection runs are unlimited on all plans [KB#158]. Check the current plans page before promising a team workspace to your manager.

**Newman (legacy runner).** Installed globally with `npm install -g newman` [KB#141]; this page runs it as `npx newman` from a project folder:

```console
npm init -y
npm install newman
npx newman run posts.postman_collection.json -e jsonplaceholder.postman_environment.json
```

Read the next paragraph before you choose it for a new project.

**Postman CLI (preferred by Postman):**

```console
npm install -g postman-cli
postman collection run <collection> -r <reporter>
```

Postman's docs name the Postman CLI as the preferred tool for running collections from the command line [KB#145]; it installs with `npm install -g postman-cli` [KB#146] and runs a collection with `postman collection run <collection> -r <reporter>` [KB#155]. Newman is no longer maintained and cannot read the collection v3 format used by Postman v12 and later [KB#143][KB#144]. **Rule of thumb:** if your collections are exported in the older v2.x JSON format, Newman still works (the collections in `samples/postman/jp/` are in the older format); for anything saved from a current Postman app, use the Postman CLI, and confirm on the Postman docs page before adopting either.

**CI:** both tools are Node packages, so a CI job needs Node, the `npm install -g` line, and a collection file or ID. See section 6.

## 3. Step-by-step guide

**Goal:** build a collection for the public practice API `https://jsonplaceholder.typicode.com` (a fake REST API: it accepts writes, answers as if they worked and stores nothing), add tests, run it with data, and run it headless. Everything below was run against it on 2026-10-16.

**Step 1. Create the collection and environment.** In Postman, create a collection `posts` and an environment `jsonplaceholder` with a variable `baseUrl` = `https://jsonplaceholder.typicode.com`. Requests use `{{baseUrl}}/posts/1`. Keep secrets such as tokens as environment variables that you do not export to git.

**Step 2. Add requests.** `GET {{baseUrl}}/posts/1`, `POST {{baseUrl}}/posts` with the JSON body below, and `DELETE {{baseUrl}}/posts/1`. Put them in a folder `Posts`, and add `GET {{baseUrl}}/users/1` in a folder `Users`.

```json
{"title": "buy milk", "body": "2 litres", "userId": 1}
```

**Step 3. Add tests.** A `pm.test(name, function)` call wraps assertions [KB#159]. In the *Scripts / Tests* tab of `GET /posts/1`:

```js
pm.test("Status test", function () {
    pm.response.to.have.status(200);
});

pm.test("Post has the expected shape", function () {
    const body = pm.response.json();
    pm.expect(body).to.have.property("id", 1);
    pm.expect(body).to.have.property("userId", 1);
    pm.expect(body.title).to.be.a("string").that.is.not.empty;
});

pm.test("Responds in under 2000 ms", function () {
    pm.expect(pm.response.responseTime).to.be.below(2000);
});
```

The first test is the pattern shown in the Postman test-scripts documentation [KB#159]. The other calls (`pm.response.json()`, `pm.expect`, `pm.response.responseTime`) follow the same `pm` API; they ran without error under Newman on the run date. On `POST /posts` assert the created status and the echo:

```js
pm.test("Created", function () {
    pm.response.to.have.status(201);
});

pm.test("The title is echoed and an id is assigned", function () {
    const body = pm.response.json();
    pm.expect(body.title).to.equal("buy milk");
    pm.expect(body.id).to.be.a("number");
});
```

**Step 4. Set up shared logic once.** A pre-request script on the collection runs before every request in that collection [KB#161]. Use it for something every request needs, such as a request id header or a token refresh.

```js
// Collection > Scripts > Pre-request
pm.request.headers.add({ key: "X-Request-Id", value: Date.now().toString() });
```

**Step 5. Run with data.** The collection runner can take iteration data from a data file [KB#162]. Create `posts.csv`:

```csv
id,expectedStatus
1,200
2,200
99999,404
```

Make a request `GET {{baseUrl}}/posts/{{id}}` and give it this test, which reads the column of the current row:

```js
pm.test("Status matches the data row", function () {
    pm.response.to.have.status(Number(pm.iterationData.get("expectedStatus")));
});
```

`{{id}}` takes the `id` column of the current row. One run now checks three scenarios, which is data-driven testing at the API level; the third row proves that the API answers an unknown id with a not-found status.

**Step 6. Run from the command line.** With the Postman CLI [KB#155]:

```console
postman collection run <collection> -r cli,junit
```

Built-in Postman CLI reporters are `cli`, `json`, `junit` and `html` [KB#156]. With Newman, for a v2.x export [KB#147][KB#148][KB#152]:

```console
npx newman run posts-data.postman_collection.json -e jsonplaceholder.postman_environment.json -d posts.csv -n 3 -r cli,junit --reporter-junit-export results/newman.xml
```

`-d` takes a JSON or CSV data file [KB#147]; `-n` sets the iteration count [KB#148]; `--reporter-junit-export` sets the JUnit file path [KB#152]. Postman CLI commands exit 0 on success and non-zero on failure for most commands [KB#166], which is what makes a pipeline step go red. The Newman run above printed a summary table whose `failed` column was 0 for iterations, requests and assertions, and exited 0.

## 4. Core features with examples

### 4.1 Collections, folders, requests
A collection is the unit you run and export. Use folders to group by feature (`Posts`, `Users`). Newman's `--folder` option can be repeated to run several folders or single requests [KB#149]:

```console
npx newman run posts.postman_collection.json -e jsonplaceholder.postman_environment.json --folder "Posts" --folder "Users"
```

### 4.2 Environments and variables
An environment holds values that change per target (`baseUrl`, credentials). Command-line overrides: Newman's `--env-var` and `--global-var` take `key=value` pairs and can be repeated [KB#153]. Newman's `-g/--globals` variables have lower precedence than environment variables with the same name [KB#154]. A full precedence order across global, collection, environment, local and data scopes was **not confirmed** from the fetched pages; do not rely on a remembered order, and give variables distinct names across scopes to avoid the question.

### 4.3 Tests and assertions
Tests are JavaScript in the Tests/Scripts tab, wrapped in `pm.test` [KB#159]. Good API checks, in order of value: status code, response schema/shape, business values, response time, headers (`Content-Type`). Avoid asserting an entire response body string; it breaks whenever an unrelated field appears.

### 4.4 Pre-request scripts
Run before a request (on the request, folder or collection). The collection-level script runs before every request [KB#161].

### 4.5 Collection runner and data files
The runner executes a collection in order, with iterations from a data file [KB#162]. Use the runner for regression during exploration and the CLI for automation.

### 4.6 Bail and exit behaviour
Newman's `--bail` accepts the modifiers `folder` and `failure` to stop the run [KB#150]:

```console
npx newman run posts.postman_collection.json -e jsonplaceholder.postman_environment.json --bail failure
```

Use it for smoke packs where one failure makes the remaining requests meaningless (for example, login failed).

### 4.7 Reporters
Newman's built-in reporters are `cli`, `json`, `junit`, `progress` and `emojitrain` [KB#151]. An HTML reporter for Newman is a third-party package and is not in the vendor docs (not confirmed here). The Postman CLI ships an `html` reporter [KB#156].

### 4.8 Specs, mocks, monitors
Spec Hub imports OpenAPI, AsyncAPI, protobuf, GraphQL and Smithy specification files [KB#163]. Import an OpenAPI file to get a collection skeleton, then add tests. Mocks return dynamic responses from JavaScript handlers [KB#164]. Monitors run a collection on a schedule and check API health and performance [KB#165]; use one as a cheap production smoke test, limited to safe, read-only requests.

## 5. Best practices

1. **Every request gets at least one assertion.** A request with no test only proves the server answered.
2. **Assert behaviour, not a snapshot.** Check status, shape and key values [KB#159].
3. **Use environments, never hard-coded URLs or tokens.** One collection, many targets.
4. **Make requests independent, or chain them deliberately.** If request two needs the id from request one, store it in a variable in a script and name the dependency in the request description. Use `--bail failure` [KB#150] to stop when a dependency fails.
5. **Version the collection.** Export to git, or review changes in Postman. Name files `posts.postman_collection.json`.
6. **Keep secrets out of exports.** Use environment variables with initial/current value discipline; never commit a token.
7. **Data-drive repeated scenarios** with a CSV [KB#162] instead of copy-pasting requests.
8. **Test negative paths.** For every create, one invalid body, one missing credential, one unknown id (Step 5 does the last). Developers rarely cover these.
9. **Do not use Postman as a load tool.** A collection run is sequential and not a performance test; use k6 or JMeter.
10. **Test what you control.** The public practice API is for learning; a third party can change it or go offline without warning. Point real suites at your own environment.

## 6. Integration

**GitHub Actions (Postman CLI).**

```yaml
name: api-smoke
on:
  pull_request:
  schedule:
    - cron: '0 6 * * *'
jobs:
  smoke:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: lts/*
      - run: npm install -g postman-cli
      - run: postman collection run <collection> -r cli,junit
      - uses: actions/upload-artifact@v7
        if: ${{ !cancelled() }}
        with:
          name: api-results
          path: |
            postman-cli-reports/
            results/
```

`upload-artifact@v7` is the version shown in that action's README [KB#955]; check the `checkout` and `setup-node` READMEs before copying their versions. The Postman CLI lines are [KB#146][KB#155]. Authenticating the Postman CLI to fetch a collection by ID needs an API key stored as a repository secret (the exact login command was not confirmed in this KB; read the Postman CLI page).

**Newman instead of the CLI** (only for v2.x exports): replace the run line with `npm install -g newman` and `newman run ... -r cli,junit --reporter-junit-export results/newman.xml` [KB#141][KB#152].

**Azure DevOps.** Use a script step that installs the CLI and runs the collection, then `PublishTestResults@2` with `testResultsFormat: JUnit` to show results in the Tests tab (see the Azure DevOps page).

**Jira / Xray.** JUnit files from the `junit` reporter [KB#152][KB#156] can be imported to Xray Cloud; name requests with the ticket key (for example `SHOP-ID create post echoes the title`) so results link to the requirement.

**Reporting.** JUnit for tools, `html` or `cli` output for humans [KB#156].

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Adopting Newman for a new project | Older tutorials | Check status first: Newman is unmaintained and cannot read v3 collections [KB#143][KB#144]; use the Postman CLI [KB#145] | Import errors on a collection exported from a current app |
| Tests that only check the success status | Fast to write | Add shape and value assertions [KB#159] | Bugs escape although "all green" |
| Secrets in exported environments | Convenience | Keep tokens out of the exported file | A token appears in git history |
| Request order dependency | Variables set by an earlier request | Document the chain; `--bail failure` [KB#150] | Failures cascade through the run |
| Same variable name in many scopes | Copy/paste | Distinct names; precedence is not confirmed here | A value differs between the app and the CLI |
| Reporting depends on a third-party reporter | A tutorial used `htmlextra` | Prefer built-in `junit`/`html` reporters [KB#151][KB#156] | CI breaks on a reporter upgrade |
| Assuming Free is team-ready | Old plan knowledge | The Free plan is one user, no team [KB#157] | You cannot invite a colleague |
| Treating a collection run as a performance test | Runner shows response times | Use k6/JMeter for load | Response times vary run to run, no baseline |
| A data file column the request does not use | The header is spelled `Id` but the request says `{{id}}` | Match the column name to the variable exactly | The request URL keeps the literal `{{id}}` text |
| Asserting a created id on a fake API | The practice API echoes a write but stores nothing | Assert the echo; read the object back only on an API that stores it | A follow-up GET of the new id answers not found |

## 8. Mentor notes

**Learn first:** send a GET and a POST by hand, read the status line and headers, then write your first `pm.test` [KB#159]. Understand what the success, client-error and server-error status classes mean before automating anything.

**Practise this week:** Day 1 build a collection against the public practice API of this page. Day 2 add three tests per request. Day 3 add an environment and a CSV data file [KB#162]. Day 4 run it with Newman or the Postman CLI and produce a JUnit file [KB#155][KB#156]. Day 5 put it in a pipeline.

**A mistake juniors make:** testing only the happy path and trusting a green run. Add one negative request per endpoint.

**Find the flaw.** A colleague's test is `pm.test("ok", function () { pm.response.to.have.status(200); });` on every request, and the suite is "green". Name two kinds of defect it cannot catch and how you would extend it. A good answer names a wrong body with the right status, a slow response, and a missing negative case, and adds shape, value and unknown-id checks.

**How to show the skill at work:** share a collection that new developers can run in one command, with a README line showing the command. When you find an API bug, attach the request, the response and the failing test.

## 9. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A team of three developers and one QA engineer is building an orders API while the web front end is still being designed.

**Problem.** Integration problems surface late: front-end developers discover contract changes only when the page breaks.

**What was applied.** The QA engineer imported the team's OpenAPI file into Postman [KB#163], generated a collection, and added tests for status, shape and key values to each request [KB#159]. A mock server returned example responses so the front-end team could start early [KB#164]. A nightly run with the Postman CLI in CI posted JUnit results [KB#155][KB#156], and a monitor checked the staging health endpoint [KB#165].

**Measurable outcome (scenario figures).** Contract-breaking changes were reported within one day instead of at integration week; the smoke pack of 40 requests ran in 35 seconds.

**Lesson.** A small, readable collection with real assertions becomes the shared definition of the contract.

## 10. Do it yourself

Three tasks against `https://jsonplaceholder.typicode.com`. Work in a folder where you ran `npm init -y` and `npm install newman` (section 2). Write each collection as a Postman collection JSON file (the older v2 format that Newman reads) (build it in the app and export it, or write the JSON by hand). Each task has one done-test: run the command; it must print what is expected. No steps are given.

### Task 1: Read a post and check it

Write `task1.postman_collection.json`: one `GET /posts/1` request with a test that checks the status is 200 and the `userId` of the post is 1.

Done when:

```bash
npx newman run task1.postman_collection.json
```

Expected: the `assertions` row of the summary table shows `1` executed and `0` failed, and the exit code is 0.

### Task 2: Create a post and check the echo

Write `task2.postman_collection.json`: one `POST /posts` request with a JSON body whose `title` is "task two", and a test that checks the status is 201, the `title` is echoed and the new `id` is 101.

Done when:

```bash
npx newman run task2.postman_collection.json
```

Expected: the `assertions` row shows `1` executed and `0` failed, and the exit code is 0.

### Task 3: Drive three scenarios from a data file

Write `task3.postman_collection.json` and `task3.csv`: a `GET /posts/{{id}}` request that is run once per row of the data file. The rows are id 1 expecting 200, id 2 expecting 200 and id 99999 expecting 404; the test compares the response status with the row's expected status.

Done when:

```bash
npx newman run task3.postman_collection.json -d task3.csv
```

Expected: the `iterations` row shows `3` executed and `0` failed, the `assertions` row shows `3` executed and `0` failed, and the exit code is 0.

## 11. Check yourself

Three questions in `practice/postman.md` test the tasks: Q-postman-01 (objective TASK-1), Q-postman-02 (objective TASK-2) and Q-postman-03 (objective TASK-3). Seven more questions in the same bank cover sections 2 to 6. Answer them closed-book; the key and the reasons are in `practice/postman.key.md`.

## 12. Sources

1. newman npm registry: latest — https://registry.npmjs.org/newman/latest — retrieved 2026-10-15 — [KB#139]
2. newman README (GitHub raw) — https://raw.githubusercontent.com/postmanlabs/newman/develop/README.md — retrieved 2026-10-15 — [KB#140][KB#141][KB#147][KB#148][KB#149][KB#150][KB#151][KB#152][KB#153][KB#154]
3. newman LICENSE (GitHub raw) — https://raw.githubusercontent.com/postmanlabs/newman/develop/LICENSE.md — retrieved 2026-10-15 — [KB#142]
4. postman docs: Newman CLI integration — https://learning.postman.com/docs/reference/newman-cli/command-line-integration-with-newman/ — retrieved 2026-10-15 — [KB#143][KB#144][KB#145]
5. postman docs: Postman CLI installation — https://learning.postman.com/docs/postman-cli/postman-cli-installation/ — retrieved 2026-10-15 — [KB#146]
6. postman docs: Postman CLI reporters — https://learning.postman.com/docs/postman-cli/postman-cli-reporters/ — retrieved 2026-10-15 — [KB#155][KB#156]
7. postman docs: about plans — https://learning.postman.com/docs/billing/about-plans/ — retrieved 2026-10-15 — [KB#157][KB#158]
8. postman docs: test scripts — https://learning.postman.com/docs/tests-and-scripts/write-scripts/test-scripts/ — retrieved 2026-10-15 — [KB#159]
9. postman docs: intro to scripts — https://learning.postman.com/docs/tests-and-scripts/write-scripts/intro-to-scripts/ — retrieved 2026-10-15 — [KB#161]
10. postman docs: collection runs — https://learning.postman.com/docs/tests-and-scripts/running-collections/intro-to-collection-runs/ — retrieved 2026-10-15 — [KB#162]
11. postman docs: import a specification — https://learning.postman.com/docs/design-apis/specifications/import-a-specification/ — retrieved 2026-10-15 — [KB#163]
12. postman docs: mock servers overview — https://learning.postman.com/docs/design-apis/mock-apis/overview/ — retrieved 2026-10-15 — [KB#164]
13. postman docs: intro to monitors — https://learning.postman.com/docs/monitoring-your-api/intro-monitors/ — retrieved 2026-10-15 — [KB#165]
14. postman docs: Postman CLI agents and CI — https://learning.postman.com/docs/postman-cli/postman-cli-agents-and-ci/ — retrieved 2026-10-15 — [KB#166]
15. actions/upload-artifact README — https://github.com/actions/upload-artifact — retrieved 2026-10-15 — [KB#955]

Not confirmed: variable scope precedence across all scopes; exact `pm.environment.set` and `pm.collectionVariables` examples; the Postman CLI login command for CI; Postman Flows; current pricing beyond the Free-plan facts above.
