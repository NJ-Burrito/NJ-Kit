# Cypress practice bank: key

One line per question: question id, key letter, one-line reason; `why-not:` lines below it name what each wrong option confuses.

Q-cypress-01: b -- commands that query the DOM retry, with their assertions, up to the default command timeout
  why-not: a = the page load timeout applies to cy.visit; c = retrying the whole test is the retries option, after a failure; d = neither the whole test nor the page load timeout applies
Q-cypress-02: d -- a retrying query waits up to defaultCommandTimeout, which is 4000 ms by default
  why-not: a = 60 seconds is the page load timeout; b = 5 seconds is the request timeout; c = the query before the action retries up to the command timeout
Q-cypress-03: a -- a static response answers the matching request, so the server is not asked
  why-not: b = that is spying on a request; c = that is modifying a live response; d = that is the delay option
Q-cypress-04: d -- cypress run runs the tests to completion, headlessly by default
  why-not: a = --headed shows a browser window; b = open starts the interactive app; c = open starts the interactive app, here at the E2E testing step
Q-cypress-05: a -- defaultCommandTimeout is 4000 ms
  why-not: b = 6 seconds exceeds the 4000 ms command timeout; c = the page load timeout applies to cy.visit; d = the page load timeout applies to cy.visit
Q-cypress-06: b -- different origins within one test require cy.origin()
  why-not: a = that caches a login and does not switch origins; c = that scopes commands to an element; d = that sequences commands and does not switch origins
Q-cypress-07: c -- cy.session caches the session that setup created and restores it
  why-not: a = a cached session is restored, not discarded; b = it caches state and does not record steps; d = it caches state and does not record steps
Q-cypress-08: a -- --parallel requires --record
  why-not: b = that labels runs and does not enable parallel; c = that picks files and does not enable parallel; d = that picks the browser and does not enable parallel
Q-cypress-09: d -- spec is the default; junit and teamcity are built in
  why-not: a = mochawesome is an npm package, not built in; b = dot is not the default; c = dot is not the default, and mochawesome is an npm package
Q-cypress-10: c -- cy.request sends the request from Node.js, so CORS does not apply, and shares cookies with the browser
  why-not: a = Cloud is not involved; b = a call from the page would be blocked; d = it works across domains
