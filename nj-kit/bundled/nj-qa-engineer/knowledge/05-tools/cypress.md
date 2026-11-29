# Cypress — 16.2.0

> **Status:** current — npm latest is 16.2.0 [KB#246], released Oct 13, 2026 per the Cypress changelog [KB#247]; the app is MIT licensed [KB#303]. Cypress Cloud (the paid service) is separate.
> **Level:** Tool (web end-to-end and component testing)   ·   **Last checked:** 2026-10-16 against docs.cypress.io; the code on this page was run on that date with Cypress 16.2.0 (`samples/RESULTS.md`)

## 1. What it is and when to use it

Cypress is a JavaScript/TypeScript test runner built for web applications. It installs from npm, opens an interactive app that shows your page next to a command log, and re-runs tests when you save a file. Its defining idea is **retry-ability**: each command that retries does so for up to 4 seconds by default (`defaultCommandTimeout`) [KB#261], so you rarely write waits. It also does component testing, mounting components in a real browser, not a simulated DOM [KB#297].

**Use Cypress when** the team is JavaScript/TypeScript, developers will write and read the tests with you, and the application is a single-origin web app. Fast feedback in the browser while you write is its strength.

**Know its limits before choosing it:** Cypress does not support controlling more than one open browser at a time [KB#283]; each test is bound to a single superdomain, and cross-origin navigation inside a test requires `cy.origin` [KB#285][KB#288]; Electron is deprecated and WebKit support is experimental [KB#292].

| | Cypress | Playwright | Selenium |
|---|---|---|---|
| Languages | JS/TS | TS/JS (+others) | Many |
| Multi-origin in one test | `cy.origin` needed [KB#288] | Normal | Normal |
| Multiple browsers/tabs at once | No [KB#283] | Yes | Yes |
| Component testing | Yes [KB#297] | Not covered in this KB | No |
| Paid cloud | Cypress Cloud | None required | Vendors |

## 2. Setup

**Version checked:** 16.2.0 [KB#246].

**Requirements.** Windows 10 and 11 (x64) and Windows Server 2019, 2022 and 2025 (x64) [KB#251]. Node.js 22.x, 24.x and >=26.x [KB#253]. npm >=10.1.0 is required; Yarn Classic >=1.22.22, Yarn Modern >=4.x and pnpm >=8.x are also supported [KB#255].

**Install:**

```bash
mkdir cypress-demo && cd cypress-demo
npm init -y
npm install cypress --save-dev
npx cypress open
```

`npm install cypress --save-dev` is the documented install [KB#248]; `npx cypress open` opens Cypress and `npx cypress run` runs the tests to completion, headlessly by default [KB#249]. If the postinstall binary download is blocked by a proxy, the docs give `npx cypress install` as the fallback. On Windows, if `npx cypress run` stops with `bad option: --smoke-test`, the environment variable `ELECTRON_RUN_AS_NODE` is set in your shell (some editors and agents set it); unset it and run again (observed 2026-10-16).

**Config file.** Cypress is configured with `defineConfig` from `cypress`, with `e2e` and `component` configuration objects; `devServer` is a required option of the component configuration object [KB#266]:

```ts
// cypress.config.ts
import { defineConfig } from 'cypress';

export default defineConfig({
  e2e: {
    baseUrl: 'https://example.cypress.io',
    specPattern: 'cypress/e2e/**/*.cy.{js,jsx,ts,tsx}',
  },
});
```

`baseUrl` defaults to null, and `e2e.specPattern` defaults to `cypress/e2e/**/*.cy.{js,jsx,ts,tsx}` [KB#264].

**Browsers.** Cypress officially supports the latest 3 major versions of Chrome, Firefox and Edge [KB#290].

**CI.** See section 6.

## 3. Step-by-step guide

**Goal:** test the Cypress example todo app: add a todo, complete one, filter the list; run it interactively, headless, and with a JUnit report. The target is the public app `https://example.cypress.io/todo` (with the config above its `baseUrl` is `https://example.cypress.io`). It starts with two items, "Pay electric bill" and "Walk the dog". Everything below was run against it on 2026-10-16.

**Step 1. Create the spec** `cypress/e2e/todo.cy.ts`:

```ts
describe('todo', () => {
  beforeEach(() => {
    cy.visit('/todo');
  });

  it('starts with two items', () => {
    cy.get('.todo-list li').should('have.length', 2);
  });

  it('a new todo appears in the list and the counter', () => {
    cy.get('[data-test=new-todo]').type('buy milk{enter}');
    cy.get('.todo-list li').should('have.length', 3).last().should('contain.text', 'buy milk');
    cy.get('.todo-count').should('contain.text', '3 items left');
  });

  it('a completed todo leaves the Active filter', () => {
    cy.contains('.todo-list li', 'Pay electric bill').find('.toggle').check();
    cy.contains('a', 'Active').click();
    cy.get('.todo-list li').should('have.length', 1);
  });
});
```

Each test starts with `cy.visit('/todo')`, so it begins from the same two items and the tests do not depend on each other. For your own application, change `baseUrl` and the selectors, and ask developers for `data-test` attributes.

**Step 2. Open it.** `npx cypress open`, choose E2E testing, pick a browser, click the spec. The command log on the left shows each step; hover to see the page at that moment.

**Step 3. Run headless.** `npx cypress run` [KB#249]. Add `--browser chrome` or `--spec cypress/e2e/login.cy.ts` to narrow.

**Step 4. Add a report.** With the built-in JUnit reporter [KB#294]:

```bash
npx cypress run --reporter junit --reporter-options "mochaFile=results/my-test-output-[hash].xml,toConsole=true"
```

The docs note that with several spec files a static `mochaFile` name is overwritten by each spec; use the `[hash]` placeholder, as above.

**Step 5. Commit and run in CI** (section 6).

## 4. Core features with examples

### 4.1 Commands, retry-ability and timeouts
`cy.get`, `cy.contains`, `.type`, `.click` and `.should` form chains; commands that query the DOM retry. `defaultCommandTimeout` defaults to 4000 ms [KB#257], which is the time to wait until most DOM-based commands time out. Other defaults: `pageLoadTimeout` 60000 ms, `requestTimeout` 5000 ms, `responseTimeout` 30000 ms, `taskTimeout` 60000 ms [KB#259]. Retries apply to the last query plus its assertions; the usual trap is mixing `cy.get` results into `then` callbacks, which do not retry.

```ts
cy.visit('/todo');
cy.get('.todo-list li').should('have.length', 2);   // retries up to the timeout
cy.get('.todo-count').should('contain.text', '2 items left');
```

### 4.2 Network control with `cy.intercept`
`cy.intercept(method, url, staticResponse)` spies on or stubs matching requests [KB#271]:

```ts
cy.intercept('GET', '**/comments/*', { statusCode: 500 }).as('getComment');
cy.visit('/commands/network-requests');
cy.get('.network-btn').click();
cy.wait('@getComment').its('response.statusCode').should('eq', 500);
```

Stubbing lets you test error states (a server error, a timeout, an empty list) that are hard to trigger in a real environment. The example uses the Cypress example page for network requests, whose button fires the request.

### 4.3 API calls with `cy.request`
`cy.request` sends the HTTP request from Node.js, so CORS does not apply, and it shares cookies with the browser [KB#273]. Use it to create data or log in fast:

```ts
cy.request('POST', 'https://jsonplaceholder.typicode.com/posts', { title: 'buy milk', userId: 1 })
  .its('status').should('eq', 201);
```

### 4.4 Sessions
`cy.session(id, setup)` caches the session created by `setup` and restores it, optionally with a `validate` option [KB#268]:

The example logs in to the public demo `https://the-internet.herokuapp.com/login` (it publishes its demo user `tomsmith` and password on the login page). The password is passed in as an environment variable, so your own suites never hard-code one. In Cypress 16 `Cypress.env()` no longer exists and throws (observed 2026-10-16); read the value with `cy.env()`.

```ts
// cypress/support/commands.ts
Cypress.Commands.add('login', (user: string, pw: string) => {
  cy.session([user], () => {
    cy.visit('https://the-internet.herokuapp.com/login');
    cy.get('#username').type(user);
    cy.get('#password').type(pw, { log: false });
    cy.contains('button', 'Login').click();
    cy.url().should('include', '/secure');
  });
});
```

```ts
// in a test; run with CYPRESS_DEMO_PASSWORD set
cy.env(['DEMO_PASSWORD']).then(({ DEMO_PASSWORD }) => {
  cy.login('tomsmith', DEMO_PASSWORD);
});
cy.visit('https://the-internet.herokuapp.com/secure');
cy.contains('h2', 'Secure Area').should('be.visible');
```

### 4.5 Custom commands
`Cypress.Commands.add(name, callbackFn)` adds a custom command; `Cypress.Commands.overwrite(name, callbackFn)` replaces an existing one [KB#275]. The login command above is an example. For TypeScript, declare the command's type in a `cypress/support/index.d.ts` file (see the Cypress TypeScript docs).

### 4.6 Fixtures
`cy.fixture` loads data from `fixturesFolder`, which defaults to `cypress/fixtures` [KB#277]:

With `cypress/fixtures/orders.json` containing an array of three objects:

```ts
cy.fixture('orders.json').then((orders) => {
  expect(orders).to.have.length(3);
});
```

### 4.7 Test isolation
By default Cypress runs each test in a clean browser context; the behaviour is controlled by the `testIsolation` option [KB#281]. Do not turn it off to share state between tests; use `cy.session`.

### 4.8 Cross-origin
Different origins within one test require `cy.origin()`; without it, visiting two origins in one test errors [KB#288]. A typical case is a login on an identity provider; the example crosses from the example site to the login demo:

```ts
cy.visit('/');
cy.origin('https://the-internet.herokuapp.com', () => {
  cy.visit('/login');
  cy.get('#username').type('tomsmith');
});
```

### 4.9 Component testing
Components are mounted in a real browser [KB#297], configured through the component configuration object, whose `devServer` option is required [KB#266]. Use component tests for form validation, a table's sorting, a modal's focus handling; use E2E for journeys.

### 4.10 Cypress Cloud
`--parallel` requires `--record`, and Cypress can run recorded tests in parallel across multiple machines [KB#299]. This needs a Cypress Cloud account and a record key, so it was not run (`not run: needs a Cypress Cloud account`):

```bash
cypress run --record --key=abc123 --parallel
```

The free trial is 30 days with 50,000 test results and 50 users; steady-state free-plan limits were not found in the fetched docs [KB#301]. Cloud is optional; you can run Cypress free of charge without it.

## 5. Best practices

1. **Select by a dedicated attribute** (`data-test`, as the example app does, or `data-testid`), not CSS classes.
2. **Do not use a fixed `cy.wait(ms)`.** Alias a request and `cy.wait('@alias')` [KB#271], or assert on the element [KB#257].
3. **Log in through the API or `cy.session`,** not through the UI in every test [KB#268][KB#273].
4. **Keep each test independent;** rely on test isolation [KB#281].
5. **Stub only what you must.** Use `cy.intercept` for error states and slow third parties [KB#271]; keep happy-path tests on the real back end.
6. **Use custom commands for repeated actions,** not for assertions that should be visible in the test [KB#275].
7. **One origin per test when possible;** use `cy.origin` deliberately [KB#285][KB#288].
8. **Unique report file names** with `[hash]` when using the JUnit reporter.
9. **Pin the Cypress version** in `package.json` and mirror the Node range in CI [KB#253].

## 6. Integration

**GitHub Actions.** The docs' basic setup uses the official action [KB#305]:

```yaml
name: Cypress Tests
on: push
jobs:
  cypress-run:
    runs-on: ubuntu-24.04
    steps:
      - name: Checkout
        uses: actions/checkout@v7
      - name: Cypress run
        uses: cypress-io/github-action@v7
        with:
          build: npm run build
          start: npm start
```

The action builds, starts the app and runs `cypress run`. Upload the JUnit folder and any screenshots/videos with `actions/upload-artifact` (see the GitHub Actions page [KB#955]).

**Reporters.** Cypress uses the spec reporter by default; `junit` and `teamcity` are built into Cypress as 3rd party Mocha reporters [KB#294].

**Jira / Azure DevOps.** Emit JUnit and import it to Xray (Jira page) or publish with `PublishTestResults@2` (Azure DevOps page). Put the ticket key in the test title.

**Parallelisation.** `--record --parallel` with Cypress Cloud [KB#299], or split specs across CI jobs yourself (matrix by folder) when you do not use Cloud.

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Test needs two sites or tabs | Single browser and superdomain limit [KB#283][KB#285] | `cy.origin` [KB#288]; or choose another tool for the journey | "Cross origin" errors |
| Flaky element lookups | Assertions placed inside `.then` do not retry | Keep `.should` chained to the query [KB#257] | Passes on the second run |
| Hard-coded `cy.wait(ms)` | Copying old examples | Alias and wait for the network [KB#271] | Suite time grows |
| Login through UI every test | Convenience | `cy.session` [KB#268] | Slow suite, rate-limited auth |
| Overwritten JUnit files | Static `mochaFile` | `[hash]` placeholder | Only the last spec in the report |
| `Cypress.env()` throws in Cypress 16 | Old examples read variables that way | Use `cy.env([...])` (section 4.4) | A "`Cypress.env()` was removed" error |
| `bad option: --smoke-test` on Windows | `ELECTRON_RUN_AS_NODE` is set in the shell | Unset it before `npx cypress run` | Cypress will not start |
| Wrong Node/npm version | Install rules [KB#253][KB#255] | Match the CI Node version | Install errors |
| Relying on Electron/WebKit | Deprecated/experimental [KB#292] | Test Chrome, Firefox, Edge [KB#290] | Browser-specific failures |
| Expecting parallel without Cloud | `--parallel` needs `--record` [KB#299] | Split specs in CI | Option errors |
| Sharing state between tests | Disabling isolation | Keep `testIsolation` default [KB#281] | Order-dependent failures |

## 8. Mentor notes

**Learn first:** `cy.visit`, `cy.get`, `cy.contains`, `.type`, `.click`, `.should`, and why the Cypress command log is not a normal script (commands queue and run later). Learn `cy.intercept` second [KB#271].

**Practise this week:** Day 1 install and run a spec in `cypress open` [KB#249]. Day 2 login tests with test ids. Day 3 stub an API failure with `cy.intercept`. Day 4 move login into `cy.session` [KB#268]. Day 5 run in GitHub Actions with a JUnit report [KB#294][KB#305].

**A mistake juniors make:** assuming Cypress can drive any browser flow. Know the single-origin, single-browser limits before you promise coverage of an OAuth or multi-window journey [KB#283][KB#285].

**How to show the skill at work:** add a component test for the form that causes most bugs, and a short README showing `npx cypress open` and the three commands a developer needs.

## 9. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A React front-end team of five developers has no automated UI checks; the QA engineer joins.

**Problem.** UI regressions in the order form appear every sprint, and developers are reluctant to maintain tests in a separate tool or language.

**What was applied.** The QA engineer used Cypress so developers could run tests with `npx cypress open` [KB#249]; component tests mounted the form in a real browser [KB#297]; `cy.intercept` simulated server errors [KB#271]; login used `cy.session` [KB#268]; GitHub Actions ran the suite on every push [KB#305].

**Measurable outcome (scenario figures).** The order-form regressions dropped from about four per sprint to one; developers added 12 of the 35 tests themselves.

**Lesson.** The right tool is the one the whole team will keep alive; Cypress's JavaScript fit made that happen.

## 10. Do it yourself

Three tasks against the Cypress example todo app `https://example.cypress.io/todo`. Work in a project built from sections 2 and 3 (its `baseUrl` is `https://example.cypress.io`). Each task has one done-test: run the command; it must print what is expected. No steps are given.

### Task 1: Add a todo and check the counter

Write `cypress/e2e/task1.cy.ts`: open the app, add the todo "task one", and check that the list now has three items, the last one is "task one", and the counter reads "3 items left".

Done when:

```bash
npx cypress run --spec cypress/e2e/task1.cy.ts
```

Expected: the output contains `1 passing` and `All specs passed!`, and the exit code is 0.

### Task 2: Complete a todo and filter

Write `cypress/e2e/task2.cy.ts`: tick "Walk the dog", open the Completed filter and check that exactly one item is listed and it is "Walk the dog".

Done when:

```bash
npx cypress run --spec cypress/e2e/task2.cy.ts
```

Expected: the output contains `1 passing` and `All specs passed!`, and the exit code is 0.

### Task 3: Stub a failing request

Write `cypress/e2e/task3.cy.ts`: stub every `GET` request whose URL ends in `/comments/<id>` with status 500, open `/commands/network-requests`, click the network button, wait for the aliased request and check that its response status is 500.

Done when:

```bash
npx cypress run --spec cypress/e2e/task3.cy.ts
```

Expected: the output contains `1 passing` and `All specs passed!`, and the exit code is 0.

## 11. Check yourself

Three questions in `practice/cypress.md` test the tasks: Q-cypress-01 (objective TASK-1), Q-cypress-02 (objective TASK-2) and Q-cypress-03 (objective TASK-3). Seven more questions in the same bank cover sections 1 to 6. Answer them closed-book; the key and the reasons are in `practice/cypress.key.md`.

## 12. Sources

1. cypress npm registry: cypress latest — https://registry.npmjs.org/cypress/latest — retrieved 2026-10-15 — [KB#246]
2. cypress docs: changelog (16.2.0) — https://docs.cypress.io/app/releases/changelog — retrieved 2026-10-15 — [KB#247]
3. cypress docs: install — https://docs.cypress.io/app/get-started/install-cypress — retrieved 2026-10-15 — [KB#248][KB#251][KB#253][KB#255]
4. cypress docs: command line (cypress run / open) — https://docs.cypress.io/app/run-tests/command-line — retrieved 2026-10-15 — [KB#249]
5. cypress docs: configuration (timeouts, baseUrl, specPattern) — https://docs.cypress.io/app/configure/configuration — retrieved 2026-10-15 — [KB#257][KB#259][KB#264]
6. cypress docs: retry-ability — https://docs.cypress.io/app/core-concepts/retry-ability — retrieved 2026-10-15 — [KB#261]
7. cypress docs: advanced installation — https://docs.cypress.io/app/get-started/advanced-installation — retrieved 2026-10-15 — [KB#266]
8. cypress docs: cy.session — https://docs.cypress.io/api/commands/session — retrieved 2026-10-15 — [KB#268]
9. cypress docs: cy.intercept — https://docs.cypress.io/api/commands/intercept — retrieved 2026-10-15 — [KB#271]
10. cypress docs: cy.request — https://docs.cypress.io/api/commands/request — retrieved 2026-10-15 — [KB#273]
11. cypress docs: Cypress.Commands custom commands — https://docs.cypress.io/api/cypress-api/custom-commands — retrieved 2026-10-15 — [KB#275]
12. cypress docs: cy.fixture — https://docs.cypress.io/api/commands/fixture — retrieved 2026-10-15 — [KB#277]
13. cypress docs: test isolation — https://docs.cypress.io/app/core-concepts/test-isolation — retrieved 2026-10-15 — [KB#281]
14. cypress docs: trade-offs — https://docs.cypress.io/app/core-concepts/trade-offs — retrieved 2026-10-15 — [KB#283][KB#285]
15. cypress docs: cross-origin testing — https://docs.cypress.io/app/write-tests/cross-origin-testing — retrieved 2026-10-15 — [KB#288]
16. cypress docs: launching browsers — https://docs.cypress.io/app/run-tests/launching-browsers — retrieved 2026-10-15 — [KB#290][KB#292]
17. cypress docs: reporters — https://docs.cypress.io/app/run-tests/reporters — retrieved 2026-10-15 — [KB#294]
18. cypress docs: component testing get started — https://docs.cypress.io/app/write-tests/component-testing/get-started — retrieved 2026-10-15 — [KB#297]
19. cypress docs: Cloud parallelization — https://docs.cypress.io/cloud/features/smart-orchestration/parallelization — retrieved 2026-10-15 — [KB#299]
20. cypress docs: Cloud free trial — https://docs.cypress.io/cloud/get-started/free-trial — retrieved 2026-10-15 — [KB#301]
21. cypress app LICENSE (github cypress-io/cypress) — https://raw.githubusercontent.com/cypress-io/cypress/develop/LICENSE — retrieved 2026-10-15 — [KB#303]
22. cypress docs: GitHub Actions CI — https://docs.cypress.io/app/run-tests/continuous-integration/github-actions — retrieved 2026-10-15 — [KB#305]
23. actions/upload-artifact README — https://github.com/actions/upload-artifact — retrieved 2026-10-15 — [KB#955]

Not confirmed: Cypress Cloud steady-state free-plan limits and pricing; Cypress 16 breaking changes versus 15; exhaustive option tables for `cy.visit`, `cy.get`, `cy.contains`. Research checkpoint: `research/cypress.md`.
