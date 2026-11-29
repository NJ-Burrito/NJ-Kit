# GitHub Actions practice bank

Ten original multiple-choice questions for the Git and GitHub Actions page (`knowledge/05-tools/github-actions.md`). Questions 1 to 3 test the three Do-it-yourself tasks (`objective: TASK-1` to `TASK-3`); the rest test the concepts of sections 3 to 6. They are not taken from any vendor material. The key and the why-not lines are in `practice/github-actions.key.md`.

### Q-github-actions-01
objective: TASK-1 · chapter: 10 · level: K3
stem: Task 1 needs the workflow to start on a push, on pull requests and also by hand from the Actions tab. Which trigger block does that?
a) on: push, pull_request and schedule b) on: push, pull_request and workflow_run c) on: push, pull_request and workflow_dispatch d) on: push, pull_request and release
basis: KB#949

### Q-github-actions-02
objective: TASK-2 · chapter: 10 · level: K3
stem: In Task 2 the summary job must run after unit and e2e, even when one of them failed. Which setting on the summary job does that?
a) needs: [unit, e2e] together with if: ${{ always() }} b) needs: [unit, e2e] together with if: ${{ success() }} c) if: ${{ always() }} alone, with no needs list d) if: ${{ success() }} alone, with no needs list
basis: KB#944

### Q-github-actions-03
objective: TASK-3 · chapter: 10 · level: K2
stem: Task 3 gives the job e2e the line needs: uint, which is a typo. What does needs expect in that line?
a) The names of jobs in the same workflow that must start first b) The names of steps in the same job that must succeed first c) The names of steps in the same job that must start first d) The names of jobs in the same workflow that must succeed first
basis: KB#943

### Q-github-actions-04
objective: GHA-FILE · chapter: 2 · level: K1
stem: Where in a repository must a GitHub Actions workflow file be stored for GitHub to run it?
a) In the .github/actions directory of the repository b) In the .github/workflows directory of the repository c) In a workflows directory at the root of the repository d) In an actions directory at the root of the repository
basis: KB#941

### Q-github-actions-05
objective: GHA-CRON · chapter: 4 · level: K3
stem: A team works in UTC+3 and wants a daily schedule trigger to fire at 09:00 local time, using the default time zone behaviour. Which cron expression does that?
a) 0 6 * * * b) 0 12 * * * c) 0 6 * * 1-5 d) 0 12 * * 1-5
basis: KB#948

### Q-github-actions-06
objective: GHA-SECRETS · chapter: 4 · level: K2
stem: A pull request from a forked repository starts the test workflow, and the login step fails because its password is empty. What is the most likely cause?
a) Environment secrets reach only the jobs that name the environment b) A reusable workflow gets secrets only when its caller passes them c) Secrets, apart from GITHUB_TOKEN, are not passed to a workflow triggered from a fork d) Organisation secrets reach only the repositories chosen in the secret settings
basis: KB#959

### Q-github-actions-07
objective: GHA-MATRIX · chapter: 4 · level: K2
stem: A matrix job has fail-fast set to true. One combination fails while the others are still running. What happens to the running combinations?
a) They are cancelled, since max-parallel is set for the matrix b) They continue, since fail-fast is true for the matrix c) They continue, since max-parallel is set for the matrix d) They are cancelled, since fail-fast is true for the matrix
basis: KB#966

### Q-github-actions-08
objective: GHA-SERVICES · chapter: 4 · level: K2
stem: A job declares a Redis service container under services and runs on a Windows runner. What does the documentation say about this?
a) The job must use a Windows runner, since .NET Framework builds are unsupported on Linux b) The job must use a Linux runner, since service containers are unsupported on Windows c) The job must use a macOS runner, since Xcode builds are unsupported on other systems d) The job must use a self-hosted runner, since a private network is out of reach of hosted ones
basis: KB#946

### Q-github-actions-09
objective: GHA-CONCURRENCY · chapter: 4 · level: K2
stem: A developer pushes three commits in a minute and the workflow uses a concurrency group with cancel-in-progress set to true. What happens to the earlier runs of that group?
a) The earlier runs are cancelled, and the newest run continues b) The earlier runs are cancelled, and the newest run waits in the queue c) The earlier runs continue, and the newest run starts at once d) The earlier runs continue, and the newest run waits in the queue
basis: KB#947

### Q-github-actions-10
objective: GHA-GATE · chapter: 3 · level: K2
stem: The team wants a red test run to stop a pull request from being merged into main. What must be configured?
a) A required review rule on the protected main branch b) A required status check on an unprotected feature branch c) A required status check on the protected main branch d) A required review rule on an unprotected feature branch
basis: KB#962
