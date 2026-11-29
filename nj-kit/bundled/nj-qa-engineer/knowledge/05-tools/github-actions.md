# Git and GitHub Actions for test CI — Git 2.56.0

> **Status:** current — Git 2.56.0 as stated on the git-scm.com install page [KB#926]. GitHub Actions is a hosted service: no single version applies. Action versions shown below are those in each action's own README on 2026-10-15: `actions/checkout@v7` [KB#963], `actions/setup-node@v7` [KB#964], `actions/upload-artifact@v7` [KB#955], `actions/cache@v6` [KB#954].
> **Level:** Tool (version control + continuous integration)   ·   **Last checked:** 2026-10-15 against git-scm.com and docs.github.com

## 1. What it is and when to use it

**Git** records the history of your files so a team can work in parallel, review changes and go back in time. Test code, test data, test plans in Markdown and CI files all belong in Git. **GitHub Actions** is the automation service attached to a GitHub repository: a *workflow* (a YAML file) starts on an *event* (a push, a pull request, a schedule), runs *jobs* on a machine, and reports pass or fail on the commit.

**Use them when** your tests should run automatically on every change, so a broken test or product is found in minutes, while the author still remembers the change. For a QA engineer this means: you push a test, the pipeline runs it on a clean machine, and a red check blocks the merge when it should.

| Need | GitHub Actions | Azure Pipelines | Jenkins (not covered) |
|---|---|---|---|
| Where the code lives | GitHub | Azure Repos or GitHub | Any |
| Pipeline file | `.github/workflows/*.yml` [KB#941] | `azure-pipelines.yml` | Jenkinsfile |
| Hosted machines | Ubuntu, Windows, macOS VMs [KB#950] | Microsoft-hosted [KB#430] | You host |

## 2. Setup

**Git on Windows.** Install Git for Windows (the git-scm.com install page states the current version, 2.56.0 [KB#926]) and check:

```bash
git --version
git config --global user.name "Your Name"
git config --global user.email "you@company.example"
```

**Repository.** Create the repo on GitHub, then `git clone <url>`: it copies a repository into a new directory [KB#928].

**Actions.** No installation: workflow files must be stored in the `.github/workflows` directory of the repository [KB#941]. GitHub-hosted runners are available with Ubuntu Linux, Windows, or macOS; each is a new VM hosted by GitHub [KB#950], so every run starts clean. The documented labels in the workflow examples are `ubuntu-latest` and `windows-latest` [KB#951].

**Plan limits (as stated in the billing docs).** The use of standard GitHub-hosted runners is free in public repositories [KB#961]. The per-plan allowance of minutes and artifact storage for private repositories, and the minute multipliers for Windows and macOS runners, are not confirmed here (the billing table could not be tied to a single plan row); read the billing page for your plan before running heavy suites on private repositories or on Windows.

**Secrets.** Add them in the repository settings; reference them with the `secrets` context, as in `${{ secrets.NAME }}` [KB#958].

## 3. Step-by-step guide

**Goal:** put a Playwright (or any npm) test suite in Git, work on a branch, open a pull request, and have a workflow run the tests and block the merge on failure.

**Step 1. Start from a clean state.**

```bash
git status                     # working tree status [KB#936]
git pull                       # fetch and integrate remote changes [KB#932]
```

**Step 2. Create a branch.** `git switch -c <new-branch-name>` creates a new branch and switches to it [KB#927]:

```bash
git switch -c test/SHOP-231-coupon-checks
```

**Step 3. Make a change and commit.** `git add` stages file contents into the index [KB#929]; `git commit` records the changes to the repository [KB#930]:

```bash
git add tests/coupon.spec.ts
git commit -m "SHOP-231: add coupon negative tests"
git log --oneline -5           # commit logs [KB#937]
```

**Step 4. Push.** `git push` updates remote refs along with associated objects [KB#931]:

```bash
git push -u origin test/SHOP-231-coupon-checks
```

**Step 5. Add the workflow** `.github/workflows/test-ci.yml` (composed from documented pieces; checked with actionlint, not run on GitHub):

```yaml
name: test-ci
on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: 24
      - run: npm ci
      - run: npx playwright install --with-deps
      - run: npx playwright test
        env:
          SHOP_PASSWORD: ${{ secrets.SHOP_PASSWORD }}
      - name: Upload test results
        if: ${{ !cancelled() }}
        uses: actions/upload-artifact@v7
        with:
          name: test-results
          path: playwright-report/
          retention-days: 5
      - name: Job summary
        if: ${{ !cancelled() }}
        run: echo "Tests finished for ${{ github.sha }}" >> $GITHUB_STEP_SUMMARY
```

What each piece means: `on` lists the events (push, pull_request, and `workflow_dispatch`, which must be configured under `on:` to let the workflow be triggered manually [KB#949]); `jobs.<id>.runs-on` defines the machine type [KB#942]; `concurrency` with `cancel-in-progress: true` cancels in-progress runs in the same group [KB#947], so an old push does not waste minutes; `if: ${{ !cancelled() }}` uses a status-check function in an `if:`, which is allowed for functions such as `always()` and `failure()` [KB#945], here so that the report uploads even when tests fail; `retention-days` cannot exceed the limit set by the repository, organisation or enterprise [KB#956]; `echo markdown >> $GITHUB_STEP_SUMMARY` adds Markdown to the job summary [KB#957]. The exact literal `if: ${{ !cancelled() }}` was composed from the documented function, not copied from a docs example.

**Step 6. Open a pull request and read the check.** On the PR page the check shows pass or fail; click *Details* to read logs and download the artifact.

**Step 7. Make it a gate.** Required status checks on a protected branch must pass before collaborators can merge changes into it [KB#962]. In *Settings > Branches*, add a protection rule for `main` and select the workflow's job as required. The exact mapping from a job name to a required check name was not confirmed from the fetched text: pick it from the list GitHub shows after the first run.

**Step 8. Merge.** After review and green checks, merge. Then `git switch main && git pull` and delete the branch.

## 4. Core features with examples

### 4.1 Git commands QA uses daily
| Command | Meaning |
|---|---|
| `git clone <url>` | Copies a repository into a new directory [KB#928] |
| `git status` | Shows the working tree status [KB#936] |
| `git add <file>` | Stages file contents into the index [KB#929] |
| `git commit` | Records changes to the repository [KB#930] |
| `git switch -c <name>` | Creates a new branch and switches to it [KB#927] |
| `git fetch` | Downloads objects and refs from another repository without merging [KB#933] |
| `git pull` | Fetches from and integrates with another repository or a local branch [KB#932] |
| `git push` | Updates remote refs along with associated objects [KB#931] |
| `git merge` | Joins two or more development histories together [KB#934] |
| `git rebase` | Reapplies commits on top of another base tip [KB#935] |
| `git log` | Shows commit logs [KB#937] |
| `git stash` | Stashes the changes in a dirty working directory away [KB#938] |
| `git tag` | Creates, lists, deletes or verifies tags [KB#939] |

**Worked example: you are mid-change and a developer asks you to check a bug on `main`.**

```bash
git stash                      # park uncommitted work [KB#938]
git switch main
git pull
# ...reproduce the bug, write the failing test...
git switch test/SHOP-231-coupon-checks
git stash pop                  # bring the parked work back
```

**Worked example: your branch is behind `main`.** `git fetch` then either `git merge origin/main` (joins histories, keeps a merge commit) or `git rebase origin/main` (reapplies your commits on top of main's tip, giving a linear history). Rule: rebase only commits that nobody else has based work on; never rebase a shared branch.

**Tags** mark releases: `git tag -a release-candidate -m "release candidate"`, then push the tag with its name (book example form).

### 4.2 `.gitignore`
Patterns are read from a `.gitignore` file in the same directory as the path, or in any parent directory up to the top-level of the working tree [KB#940]. For a test project:

```
node_modules/
test-results/
playwright-report/
playwright/.auth/
.env
```

### 4.3 Workflow structure
Key names: `name`, `on`, `jobs.<id>.runs-on` [KB#942], `steps` (`uses` for actions, `run` for commands), `with`, `env`. `jobs.<job_id>.needs` names jobs that must complete successfully before this job runs [KB#943]; with `if: always()` a job runs even when a job it depends on did not succeed [KB#944]. Use `needs` to run an end-to-end job only after the unit-test job passes.

```yaml
jobs:
  unit:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npm run test:unit
  e2e:
    needs: unit
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npx playwright install --with-deps && npx playwright test
  report:
    needs: [unit, e2e]
    if: ${{ always() }}
    runs-on: ubuntu-latest
    steps:
      - run: echo "report step"
```

### 4.4 Events
Scheduled workflows are declared with `on: schedule` and a `cron:` expression; they run in UTC by default and the shortest interval is once every 5 minutes [KB#948]. `workflow_dispatch` must be configured under `on:` to allow manual runs [KB#949]:

```yaml
on:
  schedule:
    - cron: '0 3 * * 1-5'     # 03:00 UTC on weekdays
  workflow_dispatch:
```

### 4.5 Matrix
`strategy.matrix` defines variations of a job; `strategy.fail-fast` and `continue-on-error` control how job failures are handled [KB#952], and `fail-fast: true` cancels all in-progress jobs of the matrix if any job fails [KB#966]. Set `fail-fast: false` when you want all combinations reported:

```yaml
jobs:
  test:
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest]
        node: [22, 24]
    runs-on: ${{ matrix.os }}
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: ${{ matrix.node }}
      - run: npm ci && npm test
```

### 4.6 Caching
Setup-node caching is enabled by default with package manager detection when no `cache` input is provided [KB#953]. For other directories use `actions/cache` (README version v6 [KB#954]):

```yaml
- uses: actions/cache@v6
  with:
    path: ~/.cache/ms-playwright
    key: ${{ runner.os }}-playwright-${{ hashFiles('package-lock.json') }}
```

(The path and `hashFiles` key are an illustration; the README example uses `path` and `key` [KB#954].)

### 4.7 Artifacts
`actions/upload-artifact` stores files from a run [KB#955]; `retention-days` is capped by the repository, organisation or enterprise setting [KB#956]. Artifact storage also counts against your plan (limits not confirmed here; see the billing page).

### 4.8 Secrets
Referenced with the `secrets` context, for example `${{ secrets.SuperSecret }}` [KB#958]. Secrets are not passed to the runner for workflows triggered from a forked repository, except `GITHUB_TOKEN` [KB#959]: pull requests from forks cannot use your secrets, so design a path for them (for example run only the unit tests).

### 4.9 Service containers
Service containers are declared under `jobs.<job_id>.services`; a workflow that uses them must use a Linux runner [KB#946]:

```yaml
services:
  redis:
    image: redis
    ports:
      - 6379:6379
```

(The Redis image is the docs' example service; adapt it to a database your application uses.)

### 4.10 Concurrency and job summary
`concurrency` with `cancel-in-progress: true` cancels in-progress jobs or workflows in the same group [KB#947]. The job summary page shows Markdown from `$GITHUB_STEP_SUMMARY` [KB#957], a good place for "N passed, M failed, link to report". The `job.status` context is success, failure or cancelled [KB#965].

## 5. Best practices

1. **Small branches, small pull requests,** named with the ticket key.
2. **Never commit secrets,** use the `secrets` context, `${{ secrets.NAME }}` [KB#958], and `.gitignore` credentials and auth state [KB#940].
3. **Run tests on every pull request** and require the check before merge [KB#962].
4. **Always upload the report** with `if: ${{ !cancelled() }}` [KB#945].
5. **Cancel superseded runs** with `concurrency` [KB#947].
6. **Cache dependencies** [KB#953][KB#954] but never cache test results.
7. **Pin actions to a major version** and read each README when upgrading [KB#955][KB#963].
8. **Matrix only what matters,** with `fail-fast: false` for diagnosis [KB#952].
9. **Keep Windows runners for Windows-specific tests;** use Linux for the bulk (billing multipliers not confirmed here; check the billing page).
10. **Schedule a nightly full run** [KB#948] and keep pull-request runs fast.

## 6. Integration

**Playwright, Cypress, Selenium, k6, ZAP, axe.** Each tool's page has a ready CI job; they all use the same skeleton as Step 5: checkout, setup, run, upload report.

**Jira.** Put the ticket key in branch names and commit messages (`SHOP-7: ...`): Jira links the commits and pull requests to the work item (the Jira development panel; setup depends on your Jira site, not confirmed here). Post JUnit results to Xray from a CI step (Jira page).

**Azure DevOps.** If code is on GitHub but tracking in Azure Boards, the same branch/commit naming works; the Azure DevOps page shows the pipeline equivalents.

**Reporting.** The job summary [KB#957], the uploaded report [KB#955], and the check on the pull request [KB#962].

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Reports missing when tests fail | Upload step skipped after a failure | `if: ${{ !cancelled() }}` [KB#945] | Artifact absent on red runs |
| Secrets empty on fork PRs | Secrets are not passed for forks [KB#959] | Separate no-secret job for forks | Auth failures only on external PRs |
| Wasted minutes | Many pushes, each starting a run | `concurrency` + `cancel-in-progress` [KB#947] | Long queue of old runs |
| Included minutes exhausted | Free use is documented for public repositories only [KB#961]; private-repo allowances are plan-specific (not confirmed here) | Nightly heavy suite, fast PR suite, Linux first | Billing warning |
| Merged with a red check | No branch protection | Required status checks [KB#962] | Broken `main` |
| Scheduled run at an unexpected hour | Cron is UTC [KB#948] | Convert from local time | Runs at odd hours |
| Service container fails on Windows | Linux only [KB#946] | Use a Linux runner | "Services are not supported" |
| `needs` job skipped after a failure | Default behaviour [KB#943][KB#944] | `if: always()` on the report job | No report when tests fail |
| Rebased a shared branch | Rewriting history [KB#935] | Merge shared branches; rebase your own | Colleagues report "diverged" |
| Committed `.env` or auth state | No `.gitignore` [KB#940] | Ignore it before the first commit | Secret scanner alert |
| Action major changed under you | Floating or old tags | Pin and review [KB#955] | Sudden workflow errors |

## 8. Mentor notes

**Learn first:** the daily loop `status`, `switch -c`, `add`, `commit`, `push`, `pull` [KB#936][KB#927][KB#929][KB#930][KB#931][KB#932], and how to read a failed Actions log from the bottom up.

**Practise this week:** Day 1 clone, branch, commit, push. Day 2 open a pull request. Day 3 add the Step 5 workflow and read the run. Day 4 break a test on purpose and see the red check and the artifact. Day 5 add branch protection with a required check [KB#962] and try a matrix [KB#952].

**A mistake juniors make:** committing straight to `main`, or force-pushing to "fix" history. Work on branches; ask before any history rewrite.

**How to show the skill at work:** make the pipeline the team's definition of done: a pull request template that links the ticket, the check that runs the tests, and the job summary [KB#957] that tells a reviewer what was tested.

## 9. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A team of seven keeps its Playwright suite in the application repository; tests are run manually before release.

**Problem.** Broken tests are found days after the change; releases wait for QA to "run the suite".

**What was applied.** A `test-ci` workflow ran on every pull request [KB#941]; `unit` then `e2e` jobs with `needs` [KB#943]; reports uploaded on failure too [KB#945][KB#955]; a nightly schedule ran the full matrix on Linux and Windows [KB#948][KB#952]; `concurrency` cancelled superseded runs [KB#947]; `main` required the check [KB#962]; secrets came from repository secrets [KB#958].

**Measurable outcome (scenario figures).** Time from a breaking change to a red check dropped from days to minutes; monthly minutes stayed inside the plan's allowance (scenario figure) after caching and cancelling old runs.

**Lesson.** The pipeline is the shared test runner; branch protection turns it from information into a gate.

## 10. Do it yourself

Three tasks. Work in `samples/github-actions/tasks` of this project, with the workflow checker `actionlint` (a static checker for workflow files) on your path; `check_task.py` is the structure check. Each task has one done-test: run the command; it must print what is expected. No steps are given. The checks prove the file is well-formed and wired as asked; they do not run on GitHub.

### Task 1: A workflow that runs your tests

Write `task1.yml`: it starts on a push to `main`, on every pull request and on a manual run, and has one job on an Ubuntu runner that checks out the code, sets up Node (any LTS version), runs `npm ci` and then `npm test`.

Done when:

```bash
actionlint task1.yml && python check_task.py 1 task1.yml
```

Expected: actionlint prints nothing, then the script prints `ok`; the exit code is 0.

### Task 2: Order the jobs and keep the report

Write `task2.yml` for pull requests with three jobs: `unit`; `e2e`, which runs only after `unit` succeeds and uploads the folder `playwright-report/` even when tests fail; and `summary`, which runs after both and also when one of them failed, and writes their results to the job summary.

Done when:

```bash
actionlint task2.yml && python check_task.py 2 task2.yml
```

Expected: actionlint prints nothing, then the script prints `ok`; the exit code is 0.

### Task 3: Break a workflow and read the error

Write `task3.yml` with two jobs, `unit` and `e2e`, where `e2e` needs a job name that does not exist (a typo in `needs`). The checker must reject it, and its message must name the missing job.

Done when:

```bash
actionlint task3.yml
```

Expected: the output contains `job "e2e" needs job "uint" which does not exist in this workflow` and `[job-needs]` (use the typo `uint`), and the exit code is 1.

## 11. Check yourself

Three questions in `practice/github-actions.md` test the tasks, one per task:

```text
Q-github-actions-01  TASK-1
Q-github-actions-02  TASK-2
Q-github-actions-03  TASK-3
```

The other questions in the same bank cover the step-by-step guide, the features and the integration. Answer them closed-book; the key and the reasons are in `practice/github-actions.key.md`.

## 12. Sources

1. Azure DevOps docs: pool YAML — https://learn.microsoft.com/en-us/azure/devops/pipelines/yaml-schema/pool — retrieved 2026-10-15 — [KB#430]
2. git-scm install page (latest version) — https://git-scm.com/install/ — retrieved 2026-10-15 — [KB#926]
3. git-scm docs: git-switch — https://git-scm.com/docs/git-switch — retrieved 2026-10-15 — [KB#927]
4. git-scm docs: git-clone — https://git-scm.com/docs/git-clone — retrieved 2026-10-15 — [KB#928]
5. git-scm docs: git-add — https://git-scm.com/docs/git-add — retrieved 2026-10-15 — [KB#929]
6. git-scm docs: git-commit — https://git-scm.com/docs/git-commit — retrieved 2026-10-15 — [KB#930]
7. git-scm docs: git-push — https://git-scm.com/docs/git-push — retrieved 2026-10-15 — [KB#931]
8. git-scm docs: git-pull — https://git-scm.com/docs/git-pull — retrieved 2026-10-15 — [KB#932]
9. git-scm docs: git-fetch — https://git-scm.com/docs/git-fetch — retrieved 2026-10-15 — [KB#933]
10. git-scm docs: git-merge — https://git-scm.com/docs/git-merge — retrieved 2026-10-15 — [KB#934]
11. git-scm docs: git-rebase — https://git-scm.com/docs/git-rebase — retrieved 2026-10-15 — [KB#935]
12. git-scm docs: git-status — https://git-scm.com/docs/git-status — retrieved 2026-10-15 — [KB#936]
13. git-scm docs: git-log — https://git-scm.com/docs/git-log — retrieved 2026-10-15 — [KB#937]
14. git-scm docs: git-stash — https://git-scm.com/docs/git-stash — retrieved 2026-10-15 — [KB#938]
15. git-scm docs: git-tag — https://git-scm.com/docs/git-tag — retrieved 2026-10-15 — [KB#939]
16. git-scm docs: gitignore — https://git-scm.com/docs/gitignore — retrieved 2026-10-15 — [KB#940]
17. github docs: workflow syntax — https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions — retrieved 2026-10-15 — [KB#941][KB#942][KB#943][KB#944][KB#945][KB#946][KB#947][KB#951]
18. github docs: events that trigger workflows — https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows — retrieved 2026-10-15 — [KB#948][KB#949]
19. github docs: about GitHub-hosted runners — https://docs.github.com/en/actions/using-github-hosted-runners/using-github-hosted-runners/about-github-hosted-runners — retrieved 2026-10-15 — [KB#950]
20. github docs: running variations of jobs (matrix) — https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/running-variations-of-jobs-in-a-workflow — retrieved 2026-10-15 — [KB#952]
21. actions/setup-node README — https://github.com/actions/setup-node — retrieved 2026-10-15 — [KB#953][KB#964]
22. actions/cache README — https://github.com/actions/cache — retrieved 2026-10-15 — [KB#954]
23. actions/upload-artifact README — https://github.com/actions/upload-artifact — retrieved 2026-10-15 — [KB#955]
24. github docs: storing and sharing data (artifacts) — https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/storing-and-sharing-data-from-a-workflow — retrieved 2026-10-15 — [KB#956]
25. github docs: workflow commands (job summary) — https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/workflow-commands-for-github-actions — retrieved 2026-10-15 — [KB#957]
26. github docs: using secrets in GitHub Actions — https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions — retrieved 2026-10-15 — [KB#958][KB#959]
27. github docs: billing for GitHub Actions — https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions — retrieved 2026-10-15 — [KB#961]
28. github docs: about protected branches — https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches — retrieved 2026-10-15 — [KB#962]
29. actions/checkout README — https://github.com/actions/checkout — retrieved 2026-10-15 — [KB#963]
30. github docs: accessing contextual information (contexts) — https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/accessing-contextual-information-about-workflow-runs — retrieved 2026-10-15 — [KB#965][KB#966]

Not confirmed: the Actions minutes and artifact storage included in each plan (the billing table could not be tied to one plan row); Windows/macOS runner minute multipliers; the job-name to required-status-check mapping; a docs literal for `if: ${{ !cancelled() }}` (composed from the documented function); the Jira development-panel setup. Research checkpoint: `research/github-actions.md`.
