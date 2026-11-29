# Azure DevOps practice bank: key

One line per question: question id, key letter, one-line reason; `why-not:` lines below it name what each wrong option confuses.

Q-azure-devops-01: b -- failTaskOnFailedTests defaults to false, so it must be set to true to turn the step red
  why-not: a = mergeTestResults merges several result files and does not fail the step; c = mergeTestResults already defaults to false and fails nothing; d = failTaskOnFailedTests already defaults to false, so the step stays green
Q-azure-devops-02: a -- Query By Wiql returns only work item ids regardless of SELECT
  why-not: b = SELECT fields are ignored by that call; c = the call returns ids only; d = the call returns ids only
Q-azure-devops-03: d -- the test is repeated with a table of values, once per row
  why-not: a = the table in Task 3 holds two rows; b = the table in Task 3 holds two rows; c = the table in Task 3 holds two rows
Q-azure-devops-04: a -- the three suite types of Azure Test Plans
  why-not: b = those are access levels; c = those are process templates; d = those are Azure DevOps services
Q-azure-devops-05: c -- requirement tracking is supported only for test cases linked through a requirement-based suite
  why-not: a = a static suite has no backlog link; b = a query suite is filled by a query and is not the tracked type; d = the access level does not decide tracking
Q-azure-devops-06: c -- Create bug adds the steps and comments automatically
  why-not: a = this stores results and creates no bug; b = this attaches evidence and creates no bug; d = this changes the outcome and creates no bug
Q-azure-devops-07: b -- an implied CI trigger on all branches applies unless disabled, and trigger: none disables it
  why-not: a = the implied trigger covers all branches; c = a push is a CI event, not a pull request; d = a push is a CI event, and the implied trigger covers all branches
Q-azure-devops-08: d -- Basic + Test Plans provides all features in Basic and Azure Test Plans
  why-not: a = this level is not named for test plans; b = Basic alone does not include Test Plans; c = a subscription is not required for this
Q-azure-devops-09: a -- Shared Steps are a separate work item linked to each Test Case, so one fix changes every linked case
  why-not: b = the link makes one edit reach every case; c = parameters vary data and do not hold the steps; d = parameters vary data and do not hold the steps
Q-azure-devops-10: c -- the six formats, with JUnit as the default
  why-not: a = the default is JUnit; b = the list is longer; d = the list is longer and the default is JUnit
