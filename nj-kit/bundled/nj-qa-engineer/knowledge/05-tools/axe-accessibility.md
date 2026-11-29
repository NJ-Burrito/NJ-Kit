# axe-core and Lighthouse — automated accessibility testing

> **Status:** current — axe-core 4.14.0 (MPL-2.0) [KB#837][KB#839]; Lighthouse 13.5.0 (Apache-2.0) [KB#868]; WCAG 2.2 is a W3C Recommendation dated 12 December 2024 [KB#873].
> **Level:** Tool (accessibility testing)   ·   **Last checked:** 2026-10-16 against the axe-core and Lighthouse READMEs, npm registry, W3C and the Playwright docs; the code on this page was run on that date (`samples/RESULTS.md`)

## 1. What it is and when to use it

**Accessibility testing** checks that people with disabilities can use a product: screen-reader users, keyboard-only users, people with low vision, and others. The yardstick is **WCAG** (Web Content Accessibility Guidelines). WCAG is built on four principles: perceivable, operable, understandable and robust (POUR) [KB#874].

Two tools cover the automated part:

- **axe-core** is an accessibility rules engine (from Deque) that you run against a rendered page. It is the engine inside many other tools. Its README states that on average 57% of WCAG issues can be found automatically [KB#843].
- **Lighthouse** is Google's audit tool; its accessibility category scores a page, based on axe user-impact assessments [KB#871].

**Use them when** you want a cheap, repeatable first check on every page or build: missing alt text, low colour contrast, unlabeled form fields, wrong ARIA. **Do not use them to certify a site.** About 57% [KB#843] means roughly 43% of issues need a human [calc: 100-57]; Lighthouse also lists manual checks that automated audits do not cover, such as "Interactive controls are keyboard-focusable" and "The page has a logical tab order" [KB#872].

| Need | axe-core | Lighthouse accessibility |
|---|---|---|
| Run inside your own test (Playwright, Cypress) | Yes, via `@axe-core/playwright` / `cypress-axe` [KB#857][KB#863] | No, a separate run |
| Detailed violations with element and rule | Yes [KB#847] | Yes, but a score-oriented report |
| One number to track | No | Yes, a score [KB#871] |
| Page-level audit incl. performance/SEO | No | Yes [KB#870] |

## 2. Setup

**Versions checked:** axe-core 4.14.0 [KB#837]; `@axe-core/playwright` 4.14.0, MPL-2.0 [KB#857]; `cypress-axe` 1.7.0, MIT [KB#863]; Lighthouse 13.5.0, Apache-2.0 [KB#868].

**axe-core only:**

```bash
npm install axe-core --save-dev
```
This is the README install command [KB#841].

**With Playwright:**

```bash
npm install --save-dev @axe-core/playwright
```
The package name and version come from the npm registry [KB#857]; the install line itself is not on the Playwright accessibility page (not confirmed there). The page shows `import AxeBuilder from '@axe-core/playwright'`.

**With Cypress** (Cypress v10 and above) [KB#865]:

```bash
npm install --save-dev axe-core cypress cypress-axe
```
Then add `import 'cypress-axe'` to `cypress/support/e2e.js`; in a test call `cy.visit(...)`, then `cy.injectAxe()`, then `cy.checkA11y()`. `cy.injectAxe()` must be called after `cy.visit()` [KB#867].

**Lighthouse CLI:**

```bash
npm install -g lighthouse
lighthouse https://the-internet.herokuapp.com/login --only-categories=accessibility
```
Install command [KB#869]; `--only-categories` accepts accessibility, best-practices, performance and seo [KB#870]. For HTML output use the README form `--output html --output-path ./report.html` (the README shows the space form, not `--output=html`).

**Windows/CI:** all of this is npm, so PowerShell or Git Bash works; Lighthouse needs a Chrome installation on the machine.

## 3. Step-by-step guide

**Goal:** add an accessibility check to a Playwright suite, understand the result, and fix one violation. The target is the public login demo `https://the-internet.herokuapp.com/login`; everything below was run against it on 2026-10-16.

**Step 1. Add the dependency** (section 2).

**Step 2. Write the test.** The Playwright docs pattern limits the scan to WCAG A and AA rules with `withTags` [KB#859]:

```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('login page has no automatically detectable WCAG A or AA violations', async ({ page }) => {
  await page.goto('https://the-internet.herokuapp.com/login');

  const accessibilityScanResults = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
    .analyze();

  expect(accessibilityScanResults.violations).toEqual([]);
});
```

**Step 3. Run it:** `npx playwright test`. On this page the test passes, but `incomplete` is not empty (Step 5). On a real product the first run usually fails; that is the point.

**Step 4. Read a violation.** The axe result object has four components: `passes`, `violations`, `incomplete` and `inapplicable` [KB#847]. In a violation, each entry has a rule `id`, an `impact`, a description, a help URL and the failing `nodes` (selector and HTML). Impact is one of minor, moderate, serious or critical (null when the check passes) [KB#851]. Example of what you will see (shape; values vary):

```json
{
  "id": "color-contrast",
  "impact": "serious",
  "help": "Elements must meet minimum color contrast ratio thresholds",
  "nodes": [{ "target": ["#submit"], "html": "<button id=\"submit\">Sign in</button>" }]
}
```

**Step 5. Handle `incomplete`.** Axe returns elements as incomplete where it cannot be certain and manual review is needed [KB#845]; the API docs call them "needs review" results that were aborted and require further testing [KB#849]. On the login page above, `color-contrast` is incomplete. Log them, then check each by hand. Do not treat them as passes.

**Step 6. Scan in the right state.** `analyze()` scans the page in its current state, so UI interactions must complete (use `waitFor` or an assertion) before you call it [KB#861]. To check an open dialog, open it, wait for it, then analyze. This whole test builds its own page, so it runs anywhere:

```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('the open dialog has no violations', async ({ page }) => {
  await page.setContent(`<!doctype html><html lang="en"><head><title>Dialog</title></head><body><main>
    <button onclick="document.getElementById('d').showModal()">Add address</button>
    <dialog id="d" aria-label="New address"><p>Street</p></dialog></main></body></html>`);
  await page.getByRole('button', { name: 'Add address' }).click();
  await expect(page.getByRole('dialog')).toBeVisible();
  const results = await new AxeBuilder({ page }).include('dialog').analyze();
  expect(results.violations).toEqual([]);
});
```

(`include()` scopes the scan to a selector; check the `@axe-core/playwright` docs for the options on your version.)

**Step 7. Fix and re-run.** For a contrast violation such as the one in the JSON above, adjust the colour pair to meet the required ratio, re-run, and see the rule move from `violations` to `passes`. (The TodoMVC demo has a real one: Task 3 below reads it.)

**Step 8. Run Lighthouse for the page-level score:**

```bash
lighthouse https://the-internet.herokuapp.com/login --only-categories=accessibility --output html --output-path ./login-a11y.html
```

## 4. Core features with examples

### 4.1 The axe result object
`passes`, `violations`, `incomplete`, `inapplicable` [KB#847]. `inapplicable` lists rules that did not run because no matching content was found [KB#849]. So a page with no video has an inapplicable video-captions rule, which is not a pass or a failure.

### 4.2 Rule tags and WCAG levels
A tag such as `wcag111` references WCAG success criterion 1.1.1 [KB#855]. The tags table includes `wcag2a`, `wcag2aa`, `wcag21aa`, `wcag22aa` and `best-practice` [KB#853]. Choose tags to match your target:

| Goal | Tags (as in the Playwright docs pattern [KB#859]) |
|---|---|
| WCAG 2.0/2.1 A and AA | `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa` |
| Add the WCAG 2.2 AA rules | add `wcag22aa` [KB#853][KB#873] |
| Extra advice | `best-practice` [KB#853] |

### 4.3 Impact levels
Minor, moderate, serious, critical [KB#851]. Use them to prioritise: fail the build on `critical` and `serious`, report the rest.

```ts
const blocking = accessibilityScanResults.violations.filter(
  v => v.impact === 'critical' || v.impact === 'serious'
);
expect(blocking).toEqual([]);
```

### 4.4 Cypress
`cypress-axe` provides `cy.injectAxe()` (after `cy.visit()`) and `cy.checkA11y()` [KB#867]:

```ts
it('login page has no WCAG A/AA violations', () => {
  cy.visit('https://the-internet.herokuapp.com/login');
  cy.injectAxe();
  cy.checkA11y(null, {
    runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] },
  });
});
```

Without the second argument `cy.checkA11y()` runs every rule, best-practice rules included; on this login page that run reported 4 violations (observed on 2026-10-16), while the A and AA tags above report none. Choose the tags on purpose, as in 4.2.

### 4.5 Lighthouse scoring
The accessibility score is a weighted average of pass/fail audits; a page gets no partial points for an audit, and the weights are based on axe user-impact assessments [KB#871]. A perfect score means every scored automated audit passed; it does not mean the page is accessible, because manual checks are not covered [KB#872]. The numeric weights were not extracted from the scoring page (not confirmed).

### 4.6 WCAG 2.2 criteria you will meet
WCAG 2.2 added criteria. Level A: 3.2.6 Consistent Help and 3.3.7 Redundant Entry [KB#877]. Level AA: 2.5.8 Target Size (Minimum) [KB#875], 2.4.11 Focus Not Obscured (Minimum), 2.5.7 Dragging Movements [KB#876] and 3.3.8 Accessible Authentication (Minimum) [KB#877]. Level AAA: 2.4.12 Focus Not Obscured (Enhanced), 2.4.13 Focus Appearance and 3.3.9 Accessible Authentication (Enhanced) [KB#876]. Which of these axe automates is not covered by this KB: assume that dragging, consistent help, redundant entry and authentication need manual testing.

### 4.7 What to test by hand
Automation cannot judge whether alt text is meaningful, whether the reading order makes sense, or whether a keyboard user can complete the checkout. Lighthouse's own manual-check list says interactive controls must be keyboard-focusable and the page must have a logical tab order [KB#872]. A five-minute manual pass: (1) Tab through the page with no mouse and watch the focus; (2) zoom to 200%; (3) turn on a screen reader (NVDA on Windows) and listen to the heading structure; (4) check every image's alternative text makes sense.

## 5. Best practices

1. **Automate the cheap part, test the rest by hand** [KB#843][KB#872].
2. **Scan the page in the right state** (dialogs open, errors shown) [KB#861].
3. **Pick tags to match the legal or contractual target** and write it down (for example the WCAG 2.2 AA rules [KB#873]) [KB#853][KB#859].
4. **Fail the build on critical/serious,** track the rest on a list [KB#851].
5. **Keep `incomplete` visible** and review it [KB#845].
6. **Scan key templates, not only the home page:** login, search, product, checkout, error pages.
7. **Fix the cause once** in the design system (a button colour) and scan again.
8. **Track the Lighthouse score as a trend,** not as a certificate [KB#871].
9. **Pin versions** of axe-core and Lighthouse; rule sets change between releases [KB#837][KB#868].

## 6. Integration

**Playwright / Cypress in CI.** Accessibility tests are normal tests: they run wherever the suite runs and fail the pipeline when `violations` is non-empty [KB#859][KB#867]. Attach the violations JSON with `testInfo.attach` (Playwright) so the report shows the rule and element.

**Lighthouse in CI (GitHub Actions).**

```yaml
name: a11y
on: [pull_request]
jobs:
  lighthouse:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: lts/*
      - run: npm install -g lighthouse
      - run: lighthouse https://the-internet.herokuapp.com/login --only-categories=accessibility --output json --output-path ./lh.json --chrome-flags="--headless" 
      - uses: actions/upload-artifact@v7
        if: ${{ !cancelled() }}
        with:
          name: lighthouse
          path: lh.json
```

Install command and category option: [KB#869][KB#870]. The `--chrome-flags` option and the `json` output are Lighthouse CLI features not individually confirmed in this KB; check `lighthouse --help`. Action majors follow the action READMEs (GitHub Actions page [KB#955]).

**Jira.** Name each bug after the rule and the page (`color-contrast on /login`), set priority from the axe impact [KB#851], and attach the report.

**Reporting.** axe violations JSON for developers; Lighthouse HTML for stakeholders [KB#871].

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| "No violations" taken as "accessible" | Automated coverage is partial [KB#843] | Add the manual pass (4.7) | A user with a screen reader cannot checkout |
| Scanning before the page is ready | `analyze()` scans the current state [KB#861] | Wait for the state, then analyze | Flaky or empty results |
| Ignoring `incomplete` | Looks like noise | Review each [KB#845][KB#849] | Contrast problems found late by users |
| `cy.injectAxe()` before `cy.visit()` | Order mistake | Inject after visit [KB#867] | Error that axe is not defined |
| Only the home page tested | Convenience | Scan key templates and states | Bugs in checkout and forms |
| Chasing a perfect score | Metric focus [KB#871] | Fix by user impact [KB#851] | Cosmetic fixes while keyboard traps remain |
| Wrong tag set | Copy-paste | Choose WCAG version/level deliberately [KB#853] | Audit finds failures the scan never tested |
| Version drift | New rules appear | Pin versions [KB#837] | A sudden rise in violations after an upgrade |
| Treating WCAG 2.2 criteria as automated | Assumed coverage | Test dragging, help, authentication by hand [KB#876][KB#877] | Audit failures on those criteria |

## 8. Mentor notes

**Learn first:** POUR [KB#874], how to tab through a page, and what a screen reader announces for a button without a label. Then read one axe violation end to end.

**Practise this week:** Day 1 run Lighthouse accessibility on three pages [KB#869][KB#870]. Day 2 add an `AxeBuilder` test to one Playwright spec [KB#859]. Day 3 fix one violation with a developer. Day 4 do a keyboard-only pass of your login and checkout. Day 5 write the manual checklist for your team [KB#872].

**A mistake juniors make:** reporting "the site is WCAG AA compliant" because the axe test is green. Report what was tested and what was not.

**How to show the skill at work:** attach an axe result and a short screen-reader recording to a bug; propose the tag set the team will gate on; ask for accessible names on controls in the design review, before code.

## 9. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A retailer's checkout must meet WCAG 2.2 AA by a contract date.

**Problem.** The team has no accessibility test, and the last manual audit found 60 issues late in the release.

**What was applied.** The QA engineer added `AxeBuilder` scans to the checkout Playwright suite with AA tags [KB#859], failing on critical and serious [KB#851]; a Lighthouse job reported the page score trend [KB#871]; incomplete results were reviewed each sprint [KB#845]; a manual keyboard and screen-reader pass covered what automation does not [KB#872], including the new 2.2 criteria [KB#875][KB#877].

**Measurable outcome (scenario figures).** Automated findings fell from 38 to 3 within two sprints; the audit's 60 issues were mostly manual-only items (focus order, error messages), which the manual checklist now catches earlier.

**Lesson.** Automation removes the repeatable defects cheaply; the remaining work is human and should start early.

## 10. Do it yourself

Three tasks, run in a project built from sections 2 and 3 (`@playwright/test`, `@axe-core/playwright`). Each task has one done-test: run the command; it must print what is expected. No steps are given.

### Task 1: Scan a real page and keep `incomplete` visible

Write `tests/task1.spec.ts`: open `https://the-internet.herokuapp.com/login`, scan it with the four WCAG A and AA tags, print the ids of the `incomplete` results, and assert that there are no violations.

Done when:

```bash
npx playwright test tests/task1.spec.ts --reporter=list
```

Expected: the output contains `incomplete: color-contrast`, the last line reads `1 passed` and the exit code is 0.

### Task 2: Make axe name a defect

Write `tests/task2.spec.ts`: load a page you build with `page.setContent` that has a valid `lang`, a `title`, a `main` and one `<img src="logo.png">` with no alt text. Scan it with no tag filter and assert that the violation ids contain `image-alt` and that its impact is `critical`.

Done when:

```bash
npx playwright test tests/task2.spec.ts --reporter=list
```

Expected: the last line reads `1 passed` and the exit code is 0.

### Task 3: Fail the build on serious findings and read the failure

Write `tests/task3.spec.ts`: open `https://demo.playwright.dev/todomvc/`, scan with the four WCAG A and AA tags, keep only the violations whose impact is `critical` or `serious`, and assert that the list of their rule ids is empty. The test must fail, and the failure must name the rule.

Done when:

```bash
npx playwright test tests/task3.spec.ts --reporter=list
```

Expected: the output contains `"color-contrast"`, the last line reads `1 failed` and the exit code is 1.

## 11. Check yourself

Three questions in `practice/axe-accessibility.md` test the tasks: Q-axe-accessibility-01 (objective TASK-1), Q-axe-accessibility-02 (objective TASK-2) and Q-axe-accessibility-03 (objective TASK-3). Six more questions in the same bank cover sections 1 to 6. Answer them closed-book; the key and the reasons are in `practice/axe-accessibility.key.md`.

## 12. Sources

1. axe-core npm registry: latest — https://registry.npmjs.org/axe-core/latest — retrieved 2026-10-15 — [KB#837]
2. axe-core README (GitHub raw) — https://raw.githubusercontent.com/dequelabs/axe-core/develop/README.md — retrieved 2026-10-15 — [KB#839][KB#841][KB#843][KB#845]
3. axe-core LICENSE (GitHub raw) — https://raw.githubusercontent.com/dequelabs/axe-core/develop/LICENSE — retrieved 2026-10-15 — [KB#839]
4. axe-core docs: API.md (GitHub raw) — https://raw.githubusercontent.com/dequelabs/axe-core/develop/doc/API.md — retrieved 2026-10-15 — [KB#847][KB#849][KB#851][KB#853][KB#855]
5. @axe-core/playwright npm registry: latest — https://registry.npmjs.org/@axe-core/playwright/latest — retrieved 2026-10-15 — [KB#857]
6. playwright docs: Accessibility testing — https://playwright.dev/docs/accessibility-testing — retrieved 2026-10-15 — [KB#859][KB#861]
7. cypress-axe npm registry: latest — https://registry.npmjs.org/cypress-axe/latest — retrieved 2026-10-15 — [KB#863]
8. cypress-axe README (GitHub raw) — https://raw.githubusercontent.com/component-driven/cypress-axe/master/README.md — retrieved 2026-10-15 — [KB#865][KB#867]
9. lighthouse npm registry: latest — https://registry.npmjs.org/lighthouse/latest — retrieved 2026-10-15 — [KB#868]
10. lighthouse README (GitHub raw) — https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/readme.md — retrieved 2026-10-15 — [KB#869][KB#870]
11. Lighthouse docs: Accessibility scoring — https://developer.chrome.com/docs/lighthouse/accessibility/scoring — retrieved 2026-10-15 — [KB#871][KB#872]
12. W3C WCAG 2.2 (TR) — https://www.w3.org/TR/WCAG22/ — retrieved 2026-10-15 — [KB#873][KB#874][KB#875][KB#876][KB#877]
13. actions/upload-artifact README — https://github.com/actions/upload-artifact — retrieved 2026-10-15 — [KB#955]

Not confirmed: the WCAG 2.2 success-criterion total; Lighthouse per-audit weights; European Accessibility Act and other legal mentions; the `@axe-core/playwright` install line on the Playwright page. Research checkpoint: `research/axe-accessibility.md`.
