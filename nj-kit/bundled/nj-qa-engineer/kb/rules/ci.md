# Rule pack: ci (pipelines and test results)

### R-CI-001 · Upload reports even when tests fail
**Rule:** Run the report-upload step with if: ${{ !cancelled() }} (or always() on a dependent job) so reports exist on red runs, because a job that needs a failed job is skipped by default.
**When:** Writing a GitHub Actions workflow that publishes a test report or traces.
**Because:** #945, #944, #943
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** github-actions, reports, artifacts, ci

### R-CI-002 · Cancel superseded runs
**Rule:** Set concurrency with cancel-in-progress so a new push cancels the older run of the same workflow.
**When:** A branch gets many pushes and runs queue up.
**Because:** #947
**Strength:** advisory
**Decay:** volatile, recheck 2027-01-15
**Tags:** github-actions, concurrency, cost, ci

### R-CI-003 · Make failing tests fail the build and protect the branch
**Rule:** Make failed tests fail the pipeline (in Azure DevOps set failTaskOnFailedTests to true, because it defaults to false) and require the status check before merging into a protected branch.
**When:** Wiring tests into an Azure DevOps or GitHub pipeline.
**Because:** #425, #962
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** quality-gate, azure-devops, github-actions, branch-protection

### R-CI-004 · Convert scheduled times from UTC
**Rule:** Write GitHub Actions cron schedules in UTC and convert from local time, because scheduled workflows run in UTC by default.
**When:** Adding a nightly or weekly run.
**Because:** #948
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** github-actions, schedule, cron, ci

### R-CI-005 · Do not depend on secrets for fork pull requests
**Rule:** Design jobs that run on fork pull requests to work without secrets, because secrets are not passed to workflows triggered from a fork except GITHUB_TOKEN.
**When:** A suite needs credentials and accepts external contributions.
**Because:** #959
**Strength:** binding
**Decay:** volatile, recheck 2027-01-15
**Tags:** github-actions, secrets, forks, ci

### R-CI-006 · Declare the trigger and match the results pattern to the format
**Rule:** Declare the Azure Pipelines trigger explicitly and set the PublishTestResults file pattern to the result format (for example **/TEST-*.trx for VSTest), because an implied trigger fires on all branches and the default pattern expects TEST-*.xml.
**When:** Adding a YAML pipeline that publishes test results.
**Because:** #432, #424
**Strength:** advisory
**Decay:** volatile, recheck 2027-01-15
**Tags:** azure-devops, pipelines, test-results, ci
