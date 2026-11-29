# Playwright practice bank

Ten original multiple-choice questions for the Playwright page (`knowledge/05-tools/playwright.md`). Questions 1 to 3 test the three Do-it-yourself tasks (`objective: TASK-1` to `TASK-3`); the rest test the concepts of sections 3 to 6. They are not taken from any vendor material. The key and the why-not lines are in `practice/playwright.key.md`.

### Q-playwright-01
objective: TASK-1 · chapter: 10 · level: K3
stem: Task 1 adds one todo and then checks the counter. Which line checks the counter the web-first way, so it keeps retrying until the text appears?
a) expect(page.getByTestId('todo-count')).toContainText('1 item left'); b) expect(await page.getByTestId('todo-count').textContent()).toContain('1 item left'); c) expect(await page.getByTestId('todo-count').isVisible()).toBe(true); d) await expect(page.getByTestId('todo-count')).toContainText('1 item left');
basis: KB#126

### Q-playwright-02
objective: TASK-2 · chapter: 10 · level: K3
stem: Task 2 has two todos, "write" and "ship", and must tick only "ship". Which locator method picks the list item that holds that text, so that the filtered locator can be used again to get the checkbox by role inside it?
a) page.getByRole('listitem').nth(1) b) page.getByRole('listitem').filter({ hasText: 'ship' }) c) page.getByRole('listitem').first() d) page.getByRole('listitem').last()
basis: KB#2091

### Q-playwright-03
objective: TASK-3 · chapter: 10 · level: K2
stem: Task 3 expects two todo items but only one exists. For how long does the assertion retry with the default settings before the run fails?
a) 5 seconds, the default assertion timeout b) 30 seconds, the default test timeout c) 60 seconds, the default start timeout of a web server d) No limit, the default global timeout
basis: KB#1128

### Q-playwright-04
objective: PW-UI · chapter: 3 · level: K1
stem: Which command opens Playwright UI mode, with its watch mode and time travel view?
a) npx playwright test --debug, which opens the Inspector b) npx playwright test --ui, which opens UI mode c) npx playwright show-report, which opens the HTML report d) npx playwright codegen, which opens the recorder
basis: KB#128

### Q-playwright-05
objective: PW-RETRY · chapter: 3 · level: K2
stem: A team never sets retries and runs the suite from the command line. One test fails once because of a slow page. What happens to that test?
a) It is retried once and reported as flaky if the retry passes b) It is retried twice, as the docs example for CI c) It is retried three times and reported as flaky if one passes d) It runs once only and the failure is final
basis: KB#114

### Q-playwright-06
objective: PW-WORKERS · chapter: 4 · level: K3
stem: A laptop has 8 logical CPU cores and the command line uses the default for --workers. How many workers run in parallel?
a) 6 workers, half of 12 logical cores b) 2 workers, half of 4 logical cores c) 4 workers, half of 8 logical cores d) 8 workers, half of 16 logical cores
basis: KB#116

### Q-playwright-07
objective: PW-TRACE · chapter: 3 · level: K2
stem: Which trace setting records a trace only when a failing test is retried for the first time, which the docs recommend on CI?
a) trace: 'on-first-retry', which records when a test is retried the first time b) trace: 'retain-on-failure', which records every run and keeps failed ones c) trace: 'on-all-retries', which records on each retry d) trace: 'retain-on-first-failure', which keeps the first run if it fails
basis: KB#122

### Q-playwright-08
objective: PW-AUTH · chapter: 4 · level: K2
stem: A setup project logs in and saves the session to playwright/.auth/user.json. What must the browser project declare so its tests start already logged in?
a) A webServer entry, which starts the app before the tests b) forbidOnly, which fails the run when test.only is left in the code c) retries, which sets how often a failed test runs again d) dependencies on the setup project, and storageState set to the saved file
basis: KB#135

### Q-playwright-09
objective: PW-PARALLEL · chapter: 4 · level: K2
stem: Two tests sit in the same file and the config sets nothing about parallelism. How are they run?
a) In parallel in several workers, when fullyParallel is true b) In order, but stopping at the first failure, when the describe mode is serial c) In order in the same worker, unless the file is set to run in parallel d) In parallel in several workers, when the describe mode is parallel
basis: KB#115

### Q-playwright-10
objective: PW-SHARD · chapter: 6 · level: K3
stem: A suite has 120 tests that can run in parallel, and CI runs it as four shards. About how many tests does the job started with --shard=3/4 run?
a) 30 tests, one fourth of the suite b) 40 tests, because one third of the suite goes to each shard c) 3 tests, because 3 is the shard number d) 120 tests, because every shard runs the entire suite
basis: KB#121
