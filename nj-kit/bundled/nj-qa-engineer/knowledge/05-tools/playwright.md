# Playwright (TypeScript) — @playwright/test 1.64.1

> **Status:** current — the npm registry record for `@playwright/test` is version 1.64.1 [KB#92], licence Apache-2.0 [KB#94].
> **Level:** Tool (test automation, web UI + API)   ·   **Last checked:** 2026-10-16 against playwright.dev docs; the code on this page was run on that date (`samples/RESULTS.md`)

## 1. What it is and when to use it

Playwright Test is the test runner that ships with the Playwright browser-automation library. It drives Chromium, WebKit and Firefox on Windows, Linux and macOS, with native mobile emulation for Chrome on Android and Mobile Safari [KB#108]. You write tests in TypeScript (or JavaScript), and one install gives you the runner, assertions, parallelism, reporters, a trace viewer and a code generator, so a QA engineer does not have to assemble five libraries before writing the first test.

**Use it when** you must automate end-to-end checks of a web application, you want the same tool to call the application's API (see section 4), and you value stable tests over clever ones. Its stability comes from one design decision: locators are the central piece of auto-waiting and retry-ability, so you rarely write sleeps [KB#125].

| Need | Playwright | Selenium WebDriver | Cypress |
|---|---|---|---|
| Language | TypeScript/JavaScript (this page); other bindings exist | Many languages | JavaScript/TypeScript |
| Waiting | Automatic for locators and web-first assertions [KB#125][KB#126] | You write explicit waits | Automatic retry-ability |
| Browsers in one run | Chromium, WebKit, Firefox via `projects` [KB#108] | Anything with a driver | One open browser at a time (see the Cypress page) |
| Best for | New web E2E + API suites | Existing Java/C#/Python suites, Grid estates | Front-end teams who want a runner inside the browser |

Choose Selenium when the company already owns a large Selenium/Grid estate or a non-JavaScript team. Choose Playwright for a new suite. Do not use any UI automation tool for load testing (use k6 or JMeter) or to prove accessibility (it only finds a subset, see the axe page).

## 2. Setup

**Version checked:** `@playwright/test` 1.64.1, retrieved 2026-10-16 [KB#92].

**System requirements.** The docs list Node.js latest 22.x, 24.x or 26.x [KB#104]. The npm metadata of the same release says `engines: node >=20` [KB#97]. These two disagree. Treat the docs as the supported statement and use Node 22 or 24 LTS; do not rely on Node 20. Supported OS: Windows 11 or later, Windows Server 2019 or later, or WSL; macOS 14 (Sonoma) or later; Debian 12/13 and Ubuntu 22.04/24.04/26.04 on x86-64 or arm64 [KB#106].

**Install on Windows (PowerShell or Git Bash):**

```bash
mkdir todo-e2e && cd todo-e2e
npm init playwright@latest
```

The command either initializes a new project or adds Playwright to an existing one; `yarn create playwright` and `pnpm create playwright` also work [KB#99]. It creates `playwright.config.ts`, `package.json`, a lockfile and a `tests/` folder with an `example.spec.ts`, and downloads the browser binaries [KB#101]. This page and its samples ran on `@playwright/test@1.64.1`; `npm init playwright@latest` installs whatever is latest on the day, so to follow the page exactly run `npm install -D @playwright/test@1.64.1` and then `npx playwright install`. To upgrade later, run `npm install -D @playwright/test@latest`, then `npx playwright install` to fetch the matching browsers (add `--with-deps` on Linux CI, where it installs OS libraries).

**Install in CI:** the docs' GitHub Actions job runs `npm ci`, then `npx playwright install --with-deps`, then `npx playwright test` [KB#131]. Alternatively run in the docs' container image, for example `mcr.microsoft.com/playwright:v1.64.0-noble` [KB#132]; pin the image tag to the same version as your `package.json`.

## 3. Step-by-step guide

**Goal:** a first real test against a public application, then run it locally, in UI mode, and read the HTML report. The target is the TodoMVC demo `https://demo.playwright.dev/todomvc/` (the same demo the Playwright docs use for codegen [KB#123]). Everything below was run against it on 2026-10-16. To use your own application, change `baseURL` and the locators.

**Step 1. Configure.** Edit `playwright.config.ts`. In the docs' example config the runner options sit at the top level (`testDir`, `fullyParallel`, `forbidOnly`, `retries`, `workers`, `globalTimeout`, `reporter`, `projects`, `webServer`) and `use` holds `baseURL` and `trace` [KB#111].

```ts
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: 'tests',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,          // fail CI if someone left test.only
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: 'html',
  use: {
    baseURL: 'https://demo.playwright.dev/todomvc/',
    trace: 'on-first-retry',
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
  ],
});
```

Why these values: the CLI default is no retries [KB#114], so you choose them; the docs example uses `retries: process.env.CI ? 2 : 0` [KB#1124]. The CI docs recommend one worker on CI for stability and reproducibility [KB#1130]. `trace: 'on-first-retry'` is the setting the docs recommend for CI [KB#122]. The `baseURL` ends with a slash and the tests open `'./'`, because the app lives under `/todomvc/`; a path starting with `/` would resolve against the host root.

**Step 2. Write the test** in `tests/todos.spec.ts`:

```ts
import { test, expect } from '@playwright/test';

test.describe('todos', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('./');
  });

  test('a new todo appears in the list', async ({ page }) => {
    await page.getByPlaceholder('What needs to be done?').fill('buy milk');
    await page.getByPlaceholder('What needs to be done?').press('Enter');
    await expect(page.getByTestId('todo-title')).toHaveText('buy milk');
    await expect(page.getByTestId('todo-count')).toContainText('1 item left');
  });

  test('a completed todo leaves the Active filter', async ({ page }) => {
    await page.getByPlaceholder('What needs to be done?').fill('buy milk');
    await page.getByPlaceholder('What needs to be done?').press('Enter');
    await page.getByRole('checkbox', { name: 'Toggle Todo' }).check();
    await page.getByRole('link', { name: 'Active' }).click();
    await expect(page.getByTestId('todo-item')).toHaveCount(0);
  });
});
```

`test.beforeEach` inside `test.describe` runs before each test in the group, so every test starts on a fresh page. Each test creates its own data, so the two can run in parallel.

**Step 3. Run it.**

```bash
npx playwright test                 # headless, all projects
npx playwright test --headed        # watch the browser
npx playwright test --ui            # UI mode: time travel with a watch mode [KB#128]
npx playwright test -g "completed todo"   # run by title
npx playwright test --debug         # PWDEBUG=1, no timeout, headed, one worker [KB#117]
npx playwright show-report          # open the HTML report [KB#129]
```

The CLI options `--ui`, `--headed`, `--project` and `-g/--grep` are documented in the CLI reference [KB#118]; `-x` or `--max-failures` stops after the first failures, and `--shard` runs one part of the suite [KB#1127][KB#1126].

**Step 4. Read a failure.** The HTML report opens automatically when some tests failed (option `open`: `always`, `never` or `on-failure`) [KB#129]. Open the failed test, check the error line, then the trace. A trace is opened with `npx playwright show-trace path/to/trace.zip` [KB#122]. A trace shows each action, a DOM snapshot before and after, network calls and console output. A failing assertion prints the expected and the received value, so the first thing to read is that pair (Task 3 below makes you read one).

**Step 5. Record to learn, not to ship.** `npx playwright codegen demo.playwright.dev/todomvc` records your clicks and generates test code [KB#123]. Use it to discover role names and labels, then rewrite the output by hand using the rules in section 5.

## 4. Core features with examples

The examples in this section run against the same TodoMVC page (4.5 uses a public fake API, 4.4 a public login demo). Each block was run on 2026-10-16.

### 4.1 Locators and auto-waiting

The docs list these recommended built-in locators: `getByRole`, `getByText`, `getByLabel`, `getByPlaceholder`, `getByAltText`, `getByTitle` and `getByTestId`; the last reads `data-testid` by default and other attributes can be configured [KB#124]. `getByRole` matches what a user and assistive technology see, so it is where to start. Locators are the central piece of auto-waiting and retry-ability [KB#125].

```ts
await page.getByRole('listitem').filter({ hasText: 'call mum' }).getByRole('checkbox').check();
await page.getByPlaceholder('What needs to be done?').fill('walk dog');
await expect(page.getByTestId('todo-title').first()).toBeVisible();
```

Chaining (a list item filtered by its text, then the checkbox inside it) is how you target one of many identical controls without an index.

### 4.2 Web-first assertions

`await expect(locator).toBeVisible()` retries until the condition holds or the assertion times out; the auto-retrying matchers include `toBeVisible`, `toHaveText`, `toHaveCount`, `toHaveURL` and `toHaveTitle` [KB#126]. The assertion timeout is separate from the test timeout and is 5 seconds by default [KB#1128]. A failed soft assertion (`expect.soft`) does not stop the test but marks it as failed [KB#127], which is useful for checking many fields of one page in a single run.

```ts
await expect(page.getByTestId('todo-item')).toHaveCount(3);          // retries until 3 items
await expect.soft(page.getByTestId('todo-count')).toContainText('3 items left');
await expect.soft(page.getByTestId('todo-title').first()).toHaveText('buy milk');
```

Do not write `expect(await locator.isVisible()).toBe(true)`: that reads once and does not wait.

### 4.3 Fixtures and shared setup

A fixture gives each test exactly what it needs and cleans it up. Custom fixtures are created with `test.extend()`, which creates a new `test` object that includes the fixture [KB#133].

```ts
import { test as base, expect, type Page } from '@playwright/test';

class TodoPage {
  constructor(private page: Page) {}
  async open() { await this.page.goto('./'); }
  async add(title: string) {
    const box = this.page.getByPlaceholder('What needs to be done?');
    await box.fill(title);
    await box.press('Enter');
  }
}

export const test = base.extend<{ todoPage: TodoPage }>({
  todoPage: async ({ page }, use) => {
    const todoPage = new TodoPage(page);
    await todoPage.open();
    await use(todoPage);
  },
});
export { expect };
```

A spec then imports `test` from this file instead of `@playwright/test`: `import { test, expect } from './fixtures';`.

### 4.4 Authentication once, reuse everywhere

Log in once in a *setup project* and save the state. The docs config declares the setup project with a `testMatch` for `*.setup.ts`; the browser projects declare `dependencies: ['setup']` and use `storageState: 'playwright/.auth/user.json'`, so tests start already authenticated [KB#135]. For one group only, call `test.use({ storageState: ... })` inside `test.describe` [KB#136]. Add `playwright/.auth` to `.gitignore`: it holds live session cookies. The example logs in to the public demo `https://the-internet.herokuapp.com/login` (it publishes its demo user `tomsmith` and password on the login page), and the password is passed in through an environment variable so that your own suites never hard-code one.

```ts
// playwright.auth.config.ts
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: 'tests-auth',
  use: { baseURL: 'https://the-internet.herokuapp.com' },
  projects: [
    { name: 'setup', testMatch: /.*\.setup\.ts/ },
    { name: 'chromium',
      use: { ...devices['Desktop Chrome'], storageState: 'playwright/.auth/user.json' },
      dependencies: ['setup'] },
  ],
});
```

```ts
// tests-auth/auth.setup.ts
import { test as setup, expect } from '@playwright/test';

const authFile = 'playwright/.auth/user.json';

setup('authenticate', async ({ page }) => {
  await page.goto('/login');
  await page.getByLabel('Username').fill('tomsmith');
  await page.getByLabel('Password').fill(process.env.DEMO_PASSWORD ?? '');
  await page.getByRole('button', { name: 'Login' }).click();
  await expect(page.getByText('You logged into a secure area!')).toBeVisible();
  await page.context().storageState({ path: authFile });
});
```

```ts
// tests-auth/secure.spec.ts
import { test, expect } from '@playwright/test';

test('the saved login opens the secure area directly', async ({ page }) => {
  await page.goto('/secure');
  await expect(page.getByRole('heading', { name: 'Secure Area', exact: true })).toBeVisible();
});
```

Note `exact: true`: without it the role locator matched two headings on that page, and Playwright refuses to act on an ambiguous locator (a "strict mode violation").

### 4.5 API testing with the `request` fixture

The built-in `request` fixture respects configuration options such as `baseURL` and `extraHTTPHeaders` [KB#134]. Use it to create test data fast and then verify it in the UI, which is far quicker than clicking through a form. The example posts to a public fake API (`jsonplaceholder.typicode.com`), which echoes what you send and stores nothing.

```ts
import { test, expect } from '@playwright/test';

test.use({ baseURL: 'https://jsonplaceholder.typicode.com' });

test('POST /posts echoes what we send', async ({ request }) => {
  const res = await request.post('/posts', { data: { title: 'buy milk', userId: 1 } });
  expect(res.status()).toBe(201);
  const body = await res.json();
  expect(body.title).toBe('buy milk');
});
```

### 4.6 Parallelism, timeouts, retries

Test files run in parallel by default; tests inside one file run in order in the same worker unless `fullyParallel` is set [KB#115], or `test.describe.configure({ mode: 'parallel' })` is used [KB#137]. The CLI `--workers` option takes a number or a percentage of the logical CPU cores, 1 runs a single worker, and the default is 50% [KB#116]; the config option also accepts a percentage such as `'50%'` [KB#112]. To disable parallelism, limit the workers to one [KB#1125]. The default per-test timeout is 30 seconds, including time in fixtures and `beforeEach` hooks [KB#120]; the global timeout defaults to unlimited [KB#138], so set `globalTimeout` in CI as a safety net.

### 4.7 Sharding

To split a suite into four shards, each running one fourth of the tests, run `npx playwright test --shard=1/4` through `--shard=4/4`; the shards can run in parallel on different jobs [KB#121]. The form is `current/all`, 1-based [KB#1126]. Use it when a full run exceeds your pipeline's time budget.

### 4.8 Reporters

`--reporter` defaults to `list` locally and `dot` on CI [KB#119]; the reporters page documents the Line, Dot, HTML, Blob, JSON and JUnit reporters and GitHub Actions annotations [KB#1129]. Reporters can be combined in the config [KB#130]:

```ts
import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: 'tests',
  use: { baseURL: 'https://demo.playwright.dev/todomvc/' },
  reporter: [['list'], ['junit', { outputFile: 'results/junit.xml' }], ['html', { open: 'never' }]],
});
```

JUnit XML is what Jira/Xray and Azure DevOps import (see section 6).

## 5. Best practices

1. **Locate by role and label, not CSS paths.** `getByRole('button', { name: 'Sign in' })` survives a redesign; `div:nth-child(3) > button` does not [KB#124].
2. **Never `waitForTimeout`.** Rely on auto-waiting and web-first assertions [KB#125][KB#126]. A fixed sleep is slow when the app is fast and flaky when it is slow.
3. **Keep tests independent.** Each test creates what it needs (for example through the `request` fixture [KB#134]) and does not depend on another test's leftovers. Independence is what lets files run in parallel [KB#115].
4. **Log in once** with a setup project and `storageState` [KB#135], not in every test.
5. **Use `forbidOnly` in CI** so a stray `test.only` fails the pipeline instead of silently skipping the suite.
6. **Retries are a diagnostic tool, not a cure.** Use the docs' CI retries [KB#1124] with `trace: 'on-first-retry'` [KB#122] and treat every test that needed a retry as a bug report against the test or the product. The report marks such tests as flaky.
7. **One assertion target per test, soft assertions for field checks** [KB#127].
8. **Secrets from environment variables,** never from the repo. Add `playwright/.auth` and `test-results/` to `.gitignore`.
9. **Pin versions.** Lock `@playwright/test` in `package-lock.json` and use the matching container tag [KB#132] so a browser update never changes results on a Tuesday.
10. **Test what you control.** Point suites at your own environment or a stub; the public demos on this page are for learning, and a third party can change or go offline without warning.

## 6. Integration

**GitHub Actions.** The docs' workflow checks out, sets up Node (`lts/*`), runs `npm ci`, installs browsers with `--with-deps`, runs the tests and uploads `playwright-report/` for 30 days [KB#131]. The docs example pins `checkout@v6`, `setup-node@v6` and `upload-artifact@v5`; the upload-artifact README currently shows a newer major [KB#955]; check the READMEs of the other two actions before copying.

```yaml
name: e2e
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-node@v6
        with:
          node-version: lts/*
      - run: npm ci
      - run: npx playwright install --with-deps
      - run: npx playwright test
        env:
          DEMO_PASSWORD: ${{ secrets.DEMO_PASSWORD }}
      - uses: actions/upload-artifact@v5
        if: ${{ !cancelled() }}
        with:
          name: playwright-report
          path: playwright-report/
          retention-days: 30
```

**Sharding in CI.** Add a `matrix: shard: [1, 2, 3, 4]` and run `npx playwright test --shard=${{ matrix.shard }}/4` [KB#121]. Each shard produces its own report; the `blob` reporter exists to merge them [KB#1129] if you need one report.

**Jira / Azure DevOps.** Emit JUnit with the reporter in 4.8 and import it: Xray Cloud accepts JUnit results through its import API and Azure Pipelines publishes them with `PublishTestResults@2` (see the Jira and Azure DevOps pages). Name tests with the ticket key, for example `test('PROJ-231 completed todo leaves the Active filter', ...)`, so results link back to the requirement.

**Reporting.** `npx playwright show-report` opens the HTML report [KB#129]; in CI upload it as an artifact.

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Tests pass locally, fail in CI | Different Node/browser versions, slower machine, parallel workers share data | Same container image [KB#132], one worker while debugging [KB#1125], unique test data per test | Failures only on shards/CI, fixed by re-run |
| Fixed sleeps (`waitForTimeout`) | Tester copies manual timing | Web-first assertions [KB#126] | Suite time grows linearly with tests |
| Shared login state mutated by tests | One `storageState` reused for tests that change the account | Per-group `test.use` [KB#136] or a separate user per project | Order-dependent failures |
| Brittle CSS/XPath selectors | Recorded by codegen and not cleaned | Role/label locators [KB#124]; test ids agreed with developers | Many failures after a front-end refactor |
| A locator matches two elements | A loose name such as `Secure Area` also matches a sentence that contains it | A narrower locator, or `exact: true` | The error says "strict mode violation ... resolved to 2 elements" |
| `test.only` committed | Debugging leftover | `forbidOnly` in CI | A "green" run with only one test |
| Retries hide flakiness | Teams raise `retries` until red turns green | Review the flaky list weekly; keep to the docs' CI value [KB#1124] | Rising count of "flaky" in the report |
| Reading values once, asserting later | `expect(await el.textContent())` does not retry | `await expect(el).toHaveText(...)` [KB#126] | Intermittent failures right after navigation |
| Secrets or `.auth` committed | Convenience | `.gitignore`, CI secrets | A security scan flags cookies in the repo |
| Trusting the Node 20 metadata | npm `engines` allows it, docs do not [KB#97][KB#104] | Run on a docs-listed Node | Install warnings or odd runtime errors |

## 8. Mentor notes

**Learn first (week 1):** `npm init playwright@latest`, then rewrite the sample test against the TodoMVC demo. Learn the four locators you will use most (`getByRole`, `getByLabel`, `getByText`, `getByTestId`) and `expect(...).toBeVisible/toHaveText`. Skip fixtures and sharding until you have 20 tests.

**Practise this week:** Day 1 install and run `--ui`. Day 2 do Tasks 1 and 2 of section 10. Day 3 add a test that creates data through the `request` fixture. Day 4 do Task 3, then break a locator on purpose and find it with the trace viewer [KB#122]. Day 5 put the suite in GitHub Actions and download the report.

**A mistake juniors make:** recording with codegen and committing the output. Generated code uses whatever selector was handy and has no assertions that mean anything. Treat it as a draft.

**Find the flaw.** A colleague hands you this test and says it is flaky: `await page.click('.new-todo'); await page.waitForTimeout(2000); expect(await page.locator('.todo-list li').count()).toBe(1);`. Name three problems and rewrite it. A good answer rejects the fixed sleep, the one-time read and the CSS path, and uses a role or placeholder locator with a web-first assertion [KB#126].

**How to show the skill at work:** bring a pull request that adds one stable test for a bug that escaped last sprint, with the trace attached from a deliberately failing run and a green run. Ask the developers to agree `data-testid` names for the two or three controls you need most.

## 9. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A four-person team ships a retail web app weekly. Regression is a 90-minute manual checklist run before every release.

**Problem.** Releases slip because the checklist is run late, and a coupon bug reached production twice.

**What was applied.** The QA engineer automated the ten highest-risk journeys (login, search, cart, coupon, checkout, order cancel) with Playwright. Data was created through the `request` fixture [KB#134]; login used a setup project with `storageState` [KB#135]; the suite ran in GitHub Actions with the docs' CI retries, `trace: 'on-first-retry'` and the HTML report uploaded as an artifact [KB#131]. Four shards [KB#121] kept the pipeline inside its time limit.

**Measurable outcome (scenario figures).** Regression time fell from 90 minutes manual to 12 minutes automated on every pull request; the coupon defect class was caught on the branch, before merge, in the next two sprints. Flaky tests were tracked from the report's flaky list and fixed within the week.

**Lesson.** Automate by risk, not by page count; keep the first suite small, independent and visible in the pull request.

## 10. Do it yourself

Three tasks against `https://demo.playwright.dev/todomvc/`. Work in a project built from sections 2 and 3 (its `baseURL` is the demo address). Each task has one done-test: run the command; it must print what is expected. No steps are given.

### Task 1: Add a todo and check the counter

Write `tests/task1.spec.ts`: open the app, add the todo "task one", and check that the list shows it and the counter reads "1 item left".

Done when:

```bash
npx playwright test tests/task1.spec.ts --reporter=list
```

Expected: the output contains `1 passed` and the exit code is 0.

### Task 2: Complete a todo and filter

Write `tests/task2.spec.ts`: add the todos "write" and "ship", tick only "ship", open the Completed filter and check that exactly one item is listed and it is "ship".

Done when:

```bash
npx playwright test tests/task2.spec.ts --reporter=list
```

Expected: the output contains `1 passed` and the exit code is 0.

### Task 3: Make a test fail and read the failure

Write `tests/task3.spec.ts`: add one todo, then assert that two todo items exist. The test must fail, and the failure must name both numbers.

Done when:

```bash
npx playwright test tests/task3.spec.ts --reporter=list
```

Expected: the output contains `Expected: 2`, `Received: 1` and `1 failed`, and the exit code is 1.

## 11. Check yourself

Three questions in `practice/playwright.md` test the tasks: Q-playwright-01 (objective TASK-1), Q-playwright-02 (objective TASK-2) and Q-playwright-03 (objective TASK-3). Seven more questions in the same bank cover sections 3 to 6. Answer them closed-book; the key and the reasons are in `practice/playwright.key.md`.

## 12. Sources

1. npm registry: @playwright/test latest — https://registry.npmjs.org/@playwright/test/latest — retrieved 2026-10-16 — [KB#92][KB#94][KB#97]
2. playwright docs: Introduction — https://playwright.dev/docs/intro — retrieved 2026-10-16 — [KB#99][KB#101][KB#104][KB#106][KB#108]
3. playwright docs: Test configuration — https://playwright.dev/docs/test-configuration — retrieved 2026-10-16 — [KB#111][KB#112][KB#1124]
4. playwright docs: Command line — https://playwright.dev/docs/test-cli — retrieved 2026-10-16 — [KB#113][KB#114][KB#116][KB#117][KB#118][KB#119][KB#138][KB#1126][KB#1127]
5. playwright docs: Parallelism — https://playwright.dev/docs/test-parallel — retrieved 2026-10-16 — [KB#115][KB#137][KB#1125]
6. playwright docs: Timeouts — https://playwright.dev/docs/test-timeouts — retrieved 2026-10-16 — [KB#120][KB#1128]
7. playwright docs: Sharding — https://playwright.dev/docs/test-sharding — retrieved 2026-10-16 — [KB#121]
8. playwright docs: Trace viewer — https://playwright.dev/docs/trace-viewer — retrieved 2026-10-16 — [KB#122]
9. playwright docs: Codegen — https://playwright.dev/docs/codegen — retrieved 2026-10-16 — [KB#123]
10. playwright docs: Locators — https://playwright.dev/docs/locators — retrieved 2026-10-16 — [KB#124][KB#125]
11. playwright docs: Assertions — https://playwright.dev/docs/test-assertions — retrieved 2026-10-16 — [KB#126][KB#127]
12. playwright docs: UI mode — https://playwright.dev/docs/test-ui-mode — retrieved 2026-10-16 — [KB#128]
13. playwright docs: Reporters — https://playwright.dev/docs/test-reporters — retrieved 2026-10-16 — [KB#129][KB#130][KB#1129]
14. playwright docs: CI — https://playwright.dev/docs/ci — retrieved 2026-10-16 — [KB#131][KB#132][KB#1130]
15. playwright docs: Fixtures — https://playwright.dev/docs/test-fixtures — retrieved 2026-10-16 — [KB#133]
16. playwright docs: API testing — https://playwright.dev/docs/api-testing — retrieved 2026-10-16 — [KB#134]
17. playwright docs: Authentication — https://playwright.dev/docs/auth — retrieved 2026-10-16 — [KB#135][KB#136]
18. actions/upload-artifact README — https://github.com/actions/upload-artifact — retrieved 2026-10-15 — [KB#955]

Not confirmed: the config-file default for `workers`; the docs fetched for this page did not state it. Research checkpoint: `research/playwright.md`.
