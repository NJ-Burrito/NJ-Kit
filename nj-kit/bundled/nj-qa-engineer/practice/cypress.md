# Cypress practice bank

Ten original multiple-choice questions for the Cypress page (`knowledge/05-tools/cypress.md`). Questions 1 to 3 test the three Do-it-yourself tasks (`objective: TASK-1` to `TASK-3`); the rest test the concepts of sections 1 to 6. They are not taken from any vendor material. The key and the why-not lines are in `practice/cypress.key.md`.

### Q-cypress-01
objective: TASK-1 · chapter: 10 · level: K3
stem: Task 1 types a new todo and then asserts on the list with cy.get('.todo-list li').should('have.length', 3). The new item renders a moment after Enter. What does Cypress do with that assertion?
a) It retries the query and the assertion until the page load timeout ends b) It retries the query and the assertion until the command timeout ends c) It retries the whole test until the command timeout ends d) It retries the whole test until the page load timeout ends
basis: KB#261

### Q-cypress-02
objective: TASK-2 · chapter: 10 · level: K3
stem: Task 2 ticks "Walk the dog" with cy.contains('.todo-list li', 'Walk the dog').find('.toggle').check(), and the item renders a moment late. With default settings, how long does Cypress keep retrying that query?
a) Up to 60 seconds, the page load timeout b) Up to 5 seconds, the request timeout c) It does not retry, since check() is an action and not a query d) Up to 4 seconds, the default command timeout
basis: KB#261

### Q-cypress-03
objective: TASK-3 · chapter: 10 · level: K3
stem: Task 3 stubs GET requests for comments with status 500. What does cy.intercept do with a static response like that?
a) It answers the matching request itself, so the server is never asked b) It lets the request through and aliases it, so cy.wait can assert on its response c) It lets the request through and edits the response, so the page gets changed data d) It delays the response by a set time, so the page shows its loading state
basis: KB#2088

### Q-cypress-04
objective: CY-RUN · chapter: 2 · level: K1
stem: A CI job must run every spec from the command line, finish with an exit code, and not open a browser window. Which command does that?
a) npx cypress run --headed b) npx cypress open c) npx cypress open --e2e d) npx cypress run
basis: KB#249

### Q-cypress-05
objective: CY-TIMEOUT · chapter: 4 · level: K3
stem: A test chains cy.get('.row').should('have.length', 5) and the rows appear after 6 seconds. With default settings, what is the result?
a) It fails after 4 seconds, the default command timeout b) It passes after 6 seconds, within the default command timeout c) It passes after 6 seconds, within the 60-second page load timeout d) It fails after 60 seconds, the page load timeout
basis: KB#257

### Q-cypress-06
objective: CY-ORIGIN · chapter: 1 · level: K2
stem: A single test visits the site under test and then needs a form on a different domain. What does Cypress require?
a) Wrapping the commands in cy.session(), which restores a saved login b) Wrapping the commands for the second domain in cy.origin() c) Wrapping the commands in cy.within(), which scopes them to one element d) Wrapping the commands in cy.then(), which runs them after the previous command
basis: KB#288

### Q-cypress-07
objective: CY-SESSION · chapter: 4 · level: K2
stem: A suite logs in through the login form in the beforeEach of every test and is slow. What does cy.session offer?
a) It caches the session built by its setup function and discards it after each test b) It records the login steps and restores them in later tests c) It caches the session built by its setup function and restores it in later tests d) It records the login steps and discards them after each test
basis: KB#268

### Q-cypress-08
objective: CY-PARALLEL · chapter: 6 · level: K2
stem: A team runs cypress run --parallel on CI and gets an option error. What is missing, and what does the feature need?
a) The --record flag, since parallel runs are balanced through Cypress Cloud b) The --group flag, since it labels several runs under one name in Cypress Cloud c) The --spec flag, since it picks which spec files a run executes d) The --browser flag, since it picks the browser a run uses
basis: KB#299

### Q-cypress-09
objective: CY-REPORT · chapter: 3 · level: K2
stem: Which reporter does Cypress use if none is set, and which two are built in as extra third-party Mocha reporters?
a) spec by default; junit and mochawesome are built in b) dot by default; junit and teamcity are built in c) dot by default; junit and mochawesome are built in d) spec by default; junit and teamcity are built in
basis: KB#294

### Q-cypress-10
objective: CY-REQUEST · chapter: 4 · level: K2
stem: Why does cy.request work against an API on another domain, where a page script would be blocked?
a) It routes the call through the Cypress Cloud servers, which add the missing headers b) It makes the call from the browser page, so the page's own cookies and origin rules apply c) It runs in Node.js, so CORS does not apply, and it shares cookies with the browser d) It works only on the same domain as the page, so the premise is wrong
basis: KB#273
