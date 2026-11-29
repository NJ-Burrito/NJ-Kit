# Rule pack: automation

### R-AUTOMATION-001 · Build a pyramid, not an ice-cream cone
**Rule:** Put many small, fast, isolated tests at the lower levels and only a few complex end-to-end tests at the top.
**When:** Deciding at which level to automate a new check.
**Because:** #989
**Strength:** advisory
**Decay:** evergreen
**Tags:** test-pyramid, automation-strategy, ctfl

### R-AUTOMATION-002 · Estimate cost and benefit before automating
**Rule:** Estimate introduction and maintenance effort and perform a cost-benefit analysis before committing to automation or a tool, because unrealistic expectations and inaccurate estimates are named automation risks.
**When:** A team proposes to start automating or to buy or build an automation tool.
**Because:** #997, #1023
**Strength:** binding
**Decay:** evergreen
**Tags:** roi, test-automation, estimation, planning

### R-AUTOMATION-003 · Automate selectively
**Rule:** Do not set a goal of automating every manual test, because automation cannot cover all manual tests and some quality characteristics have no machine-checkable result.
**When:** Setting automation targets or choosing the next tests to automate.
**Because:** #1047, #997
**Strength:** advisory
**Decay:** evergreen
**Tags:** test-automation, strategy, scope

### R-AUTOMATION-004 · Pilot before you scale
**Rule:** Run a pilot with a fixed scope (languages, tools, test levels, test cases), integrate it with CI/CD early and judge it afterwards before rolling the approach out wider.
**When:** Starting a new automation solution or framework.
**Because:** #1027, #1022
**Strength:** binding
**Decay:** evergreen
**Tags:** pilot, test-automation, ci, rollout

### R-AUTOMATION-005 · Never use fixed sleeps
**Rule:** Replace hard-coded waits with polling or event-based waits that have a timeout: web-first assertions in Playwright, an aliased network wait in Cypress, explicit waits in Selenium.
**When:** A script fails when the page is slow, or you are about to add a sleep.
**Because:** #1029, #126, #271, #385
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** waits, flaky-tests, playwright, cypress, selenium

### R-AUTOMATION-006 · Keep Selenium implicit waits at zero
**Rule:** Leave the Selenium implicit wait at its default of 0 and use explicit waits, because mixing implicit and explicit waits can cause unpredictable wait times.
**When:** Writing or reviewing Selenium WebDriver wait code.
**Because:** #380, #382
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** selenium, waits, flaky-tests

### R-AUTOMATION-007 · Assert with retrying matchers
**Rule:** In Playwright assert with await expect(locator) web-first matchers instead of reading a value once and asserting later, so the assertion retries until the page is ready.
**When:** Writing a Playwright assertion on text, visibility, count or URL.
**Because:** #125, #126
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** playwright, assertions, auto-waiting, flaky-tests

### R-AUTOMATION-008 · One place per page, locators by role first
**Rule:** Keep each page's locators in one page object (or equivalent) and locate by role, label or agreed test id before CSS or XPath, so a UI change is fixed in one place.
**When:** Writing UI tests for a page that more than one test touches.
**Because:** #1035, #408, #124
**Strength:** advisory
**Decay:** volatile, recheck 2027-01-15
**Tags:** page-object, locators, maintainability, playwright, selenium

### R-AUTOMATION-009 · Layer the framework
**Rule:** Keep test definition separate from the adaptation to the system under test, keep SUT-dependent code in one layer and keep the number of layers low.
**When:** Designing or restructuring an automation framework.
**Because:** #1031, #1033
**Strength:** advisory
**Decay:** evergreen
**Tags:** architecture, gtaa, framework, maintainability, ctal-tae

### R-AUTOMATION-010 · Give every test its own state
**Rule:** Keep test isolation on, give each test its own state and data, and share a stored login only within the group of tests that does not change the account.
**When:** Tests pass alone and fail together, or fail in a different order.
**Because:** #281, #136
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** test-isolation, flaky-tests, cypress, playwright

### R-AUTOMATION-011 · Log in once, not in every test
**Rule:** Authenticate once through a setup project (Playwright storageState) or cy.session instead of logging in through the UI before every test.
**When:** A suite needs an authenticated user for many tests.
**Because:** #135, #268
**Strength:** advisory
**Decay:** volatile, recheck 2027-01-15
**Tags:** authentication, performance, playwright, cypress

### R-AUTOMATION-012 · Set retries on purpose and review the flaky list
**Rule:** Set CI retries deliberately (the Playwright docs example uses 2 on CI and 0 locally) and move tests with unreliable results out of the active suite to find the root cause.
**When:** A test fails intermittently or the retry count is about to be raised.
**Because:** #114, #1040
**Strength:** advisory
**Decay:** volatile, recheck 2027-01-15
**Tags:** flaky-tests, retries, playwright, root-cause

### R-AUTOMATION-013 · Report failure causes separately
**Rule:** Classify automated failures by cause (test, system under test, framework, environment) and, when many tests fail at one time, check the SUT logs for an environment outage before logging product defects.
**When:** A run shows a mass failure or a failure with no obvious product cause.
**Because:** #1037, #1039
**Strength:** binding
**Decay:** evergreen
**Tags:** failure-analysis, reporting, environment, ctal-tae

### R-AUTOMATION-014 · Keep secrets out of scripts and the repository
**Rule:** Keep passwords and tokens out of test scripts, exported environments and committed auth state, scan automation code statically, and ignore auth files before the first commit.
**When:** Writing a login helper, committing a storage-state file or exporting a Postman environment.
**Because:** #1043, #940, #958
**Strength:** binding
**Decay:** evergreen
**Tags:** secrets, security, git, ci

### R-AUTOMATION-015 · Parameterise environment data
**Rule:** Store URLs and credentials as configuration beside the testware and avoid hard-coding them, so the same tests run in every environment.
**When:** Moving a suite from local to CI or to a pre-production environment.
**Because:** #1042, #1044
**Strength:** binding
**Decay:** evergreen
**Tags:** configuration, test-data, environments, ctal-tae

### R-AUTOMATION-016 · Run API collections with the Postman CLI
**Rule:** Run Postman collections from the command line with the Postman CLI and do not start new work on Newman, which the docs call no longer maintained and which cannot read the v3 collection format.
**When:** Choosing a command-line runner for a Postman collection in CI.
**Because:** #143, #144, #145
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** postman, newman, api-testing, ci
