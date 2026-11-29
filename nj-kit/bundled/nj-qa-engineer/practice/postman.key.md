# Postman practice bank: key

One line per question: question id, key letter, one-line reason; `why-not:` lines below it name what each wrong option confuses.

Q-postman-01: c -- it asserts the status and then the userId, which are the two parts of the task
  why-not: a = checks the status and that the body is an object, never the userId; b = checks the status and the response time, never the userId; d = checks the userId and a property name, never the status
Q-postman-02: d -- the assertion names the expected status code, here 201 for a created resource
  why-not: a = that asserts 204, not 201; b = that asserts 200, not 201; c = that asserts 202, not 201
Q-postman-03: a -- -d / --iteration-data takes a JSON or CSV data file path or URL for iterations
  why-not: b = -n sets the number of runs when used with an iteration data file; c = --env-var takes key=value pairs, not a data file; d = -g takes global variables, a different input
Q-postman-04: b -- Newman is no longer maintained and cannot read the v3 format, and the Postman CLI is the preferred runner
  why-not: a = the v3 format came with Postman v12, so the formats differ; c = Newman cannot read v3, and the Postman CLI is the newer runner, not a wrapper; d = the Postman CLI is the preferred runner, not the legacy one
Q-postman-05: a -- the Postman CLI command is postman collection run with the -r reporter option
  why-not: b = that is the Newman command; c = there is no postman run command with a --junit switch; d = there is no such npx command
Q-postman-06: d -- a collection-level pre-request script runs before every request in the collection
  why-not: a = it is not a once-per-run setup; b = it is not limited to the first request of a folder; c = tests run after a response and pre-request scripts before the request
Q-postman-07: c -- html is a Postman CLI reporter, and the Newman built-ins are cli, json, junit, progress and emojitrain
  why-not: a = junit is built in; b = json is built in; d = progress is built in
Q-postman-08: d -- --bail failure stops the run at the first failure
  why-not: a = --bail folder skips only the rest of the folder and the run goes on; b = --suppress-exit-code keeps the exit code at 0 and does not stop anything; c = the iteration count sets how many times the collection runs
Q-postman-09: c -- the Free plan is one user and cannot create a team
  why-not: a and b = the Free plan has a user limit of one, so no team forms; d = the docs give no viewer-only invitation for the Free plan
Q-postman-10: d -- the --folder option is repeated once for each folder
  why-not: a = a single comma list is not how --folder works, and it adds Reports; b = --skip is not a Newman option here; c = -d takes a data file, not a folder name
