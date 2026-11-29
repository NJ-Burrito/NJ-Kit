# GitHub Actions practice bank: key

One line per question: question id, key letter, one-line reason; `why-not:` lines below it name what each wrong option confuses.

Q-github-actions-01: c -- manual starts need the workflow_dispatch event under on
  why-not: a = schedule starts runs by the clock; b = workflow_run starts after another workflow ends; d = release starts when a release is published
Q-github-actions-02: a -- needs orders the jobs and always() lets the job run although a job it depends on did not succeed
  why-not: b = success() skips the job after a failure; c = without needs the job does not wait for unit and e2e; d = without needs the job does not wait, and success() would skip it after a failure
Q-github-actions-03: d -- needs lists jobs of the same workflow that must complete successfully before this job runs
  why-not: a = needs waits for success, not just for a start; b = steps run in order inside a job and need no needs; c = steps run in order inside a job and need no needs
Q-github-actions-04: b -- workflow files must be stored in .github/workflows
  why-not: a = that folder is a convention for action code; c = the root folder is not read; d = the root folder is not read
Q-github-actions-05: a -- scheduled workflows run in UTC by default, and 09:00 minus three hours is 06:00 UTC
  why-not: b = this adds the offset, which is the wrong direction for a zone ahead of UTC; c = this fires on weekdays only, not daily; d = this adds the offset and fires on weekdays only
calc: 9-3
Q-github-actions-06: c -- with the exception of GITHUB_TOKEN, secrets are not passed to the runner when a fork triggers the workflow
  why-not: a = true, but the run here has no environment in question; b = true, but the run here does not call a reusable workflow; d = true, but a fork is not a repository chosen there
Q-github-actions-07: d -- fail-fast true cancels all in-progress jobs in the matrix if any job fails
  why-not: a = max-parallel limits concurrency and cancels nothing; b = fail-fast true cancels the running jobs; c = max-parallel limits concurrency and cancels nothing
Q-github-actions-08: b -- workflows that use service containers must use a Linux runner
  why-not: a = true for .NET Framework, but it does not apply to service containers; c = true for Xcode, but it does not apply to service containers; d = true for private networks, but it does not apply to service containers
Q-github-actions-09: a -- cancel-in-progress true cancels the in-progress run of the same concurrency group
  why-not: b = the newest run is not held back; c = that happens without a concurrency group; d = that is the behaviour with cancel-in-progress false
Q-github-actions-10: c -- required status checks on a protected branch must pass before collaborators can merge into it
  why-not: a = this gates on approvals, not on the test result; b = a rule on a feature branch does not guard main; d = a review on a feature branch does not guard main
