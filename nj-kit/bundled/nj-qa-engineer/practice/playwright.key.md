# Playwright practice bank: key

One line per question: question id, key letter, one-line reason; `why-not:` lines below it name what each wrong option confuses.

Q-playwright-01: d -- a web-first assertion is awaited and retries until the text appears or the assertion times out
  why-not: a = without await the test moves on before the assertion has retried; b = reads the text once and does not retry; c = reads the visibility once and checks no text
Q-playwright-02: b -- locator.filter() locates a specific item in a list, and the filtered locator can be used again to get a role such as a checkbox inside that item
  why-not: a = nth() picks by index, not by the text; c = first() picks by position; d = last() picks by position
Q-playwright-03: a -- the assertion retries for its own 5 second timeout, then fails with the Expected and Received values and exit code 1
  why-not: b = the 30 second test timeout is separate from the 5 second assertion timeout; c = the web server timeout limits how long the app may take to start; d = the global timeout limits the whole run, not one assertion
Q-playwright-04: b -- npx playwright test --ui opens UI mode
  why-not: a = --debug opens the Inspector; c = show-report opens the HTML report; d = codegen records a test as you click
Q-playwright-05: d -- the default is no retries, so a failed test fails the run
  why-not: a = nothing retries unless retries is set; b = two retries is the docs example for CI, not a default; c = no retry count of three is a default
Q-playwright-06: c -- the default is 50 percent of the logical cores, so 8 cores give 4 workers
  why-not: a = that is the default for 12 cores; b = that is the default for 4 cores; d = that is the default for 16 cores
calc: 8*50/100
Q-playwright-07: a -- on-first-retry records only on the first retry of a failed test
  why-not: b = retain-on-failure records every test and keeps the traces of failed ones; c = on-all-retries records every retry, not only the first; d = retain-on-first-failure keeps the trace of the first run only
Q-playwright-08: d -- the browser project depends on the setup project and uses the saved storageState
  why-not: a = webServer starts the application, not a login; b = forbidOnly guards against test.only; c = retries reruns failed tests
Q-playwright-09: c -- tests in one file run in order in the same worker unless fullyParallel or a parallel describe is set
  why-not: a and d = those need fullyParallel or a parallel describe, which this config does not set; b = serial mode must be set, and it is not the default
Q-playwright-10: a -- 120 tests split in four shards gives one fourth, 30 tests, per shard
  why-not: b = one third would need three shards; c = the 3 in 3/4 is the shard number, not a count; d = a shard runs only its own part
calc: 120/4
