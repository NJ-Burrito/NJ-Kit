# Azure DevOps practice bank

Ten original multiple-choice questions for the Azure DevOps page (`knowledge/05-tools/azure-devops.md`). Questions 1 to 3 test the three Do-it-yourself tasks (`objective: TASK-1` to `TASK-3`); the rest test the concepts of sections 1 to 6. They are not taken from any vendor material. The key and the why-not lines are in `practice/azure-devops.key.md`.

### Q-azure-devops-01
objective: TASK-1 · chapter: 10 · level: K3
stem: Task 1 needs the pipeline step to turn red when a test fails. Which setting does that on PublishTestResults@2?
a) mergeTestResults: true, which merges several result files into one run b) failTaskOnFailedTests: true, which fails the step when a test fails c) mergeTestResults: false, which is already the default and fails nothing d) failTaskOnFailedTests: false, which is already the default, so the step stays green
basis: KB#425

### Q-azure-devops-02
objective: TASK-2 · chapter: 10 · level: K3
stem: Task 2 runs the open-bugs query through the REST Query By Wiql call, and a script then reads the Title field from the response. What does it find?
a) Only work item ids, so a second call fetches the Title b) Only work item ids, so adding Title to SELECT fetches it c) Every field in SELECT, so no second call is needed d) Every field in SELECT, so a second call checks the Title
basis: KB#421

### Q-azure-devops-03
objective: TASK-3 · chapter: 10 · level: K3
stem: Task 3 writes a test case that uses the parameters @Coupon@ and @Discount@ with a table of two rows. How many times is the manual test run from that table?
a) Once, since the table holds a single row of values b) Four times, once for each row of a four-row table c) Three times, once for each row of a three-row table d) Twice, once for each row of the parameter table
basis: KB#2087

### Q-azure-devops-04
objective: AZ-SUITES · chapter: 3 · level: K1
stem: Which three test suite types does Azure Test Plans have?
a) static, requirement-based and query-based b) Basic, Stakeholder and Basic + Test Plans levels c) Agile, Scrum and CMMI d) Boards, Repos and Pipelines
basis: KB#404

### Q-azure-devops-05
objective: AZ-TRACE · chapter: 3 · level: K2
stem: A lead needs a coverage view per user story. Which suite type gives tracking, and why do the other types fall short for this?
a) A static suite, because a manual folder keeps track of its stories without any link b) A query-based suite, because its work item query is run again each time it opens c) A requirement-based suite, since it is linked to a backlog item d) Any suite type, because tracking depends on the access level and not on the suite
basis: KB#407

### Q-azure-devops-06
objective: AZ-RUNNER · chapter: 3 · level: K2
stem: A step fails in Test Runner. What does the tester do to get a bug that already holds the steps and comments?
a) Select Save and close, so the results of the run are stored b) Capture a screenshot on the step, so the evidence is attached to the result c) Comment on the failed step and select Create bug, which adds the steps d) Mark the step as passed, so the run continues to the next step
basis: KB#414

### Q-azure-devops-07
objective: AZ-TRIGGER · chapter: 2 · level: K2
stem: A YAML pipeline has no trigger section. A developer pushes to a feature branch. What happens, and how is it switched off?
a) It runs through the implied CI trigger on the default branch only; trigger: none switches it off b) It runs through the implied CI trigger on all branches; trigger: none switches it off c) It runs through the implied PR trigger on all branches; pr: none switches it off d) It runs through the implied PR trigger on the default branch only; pr: none switches it off
basis: KB#432

### Q-azure-devops-08
objective: AZ-ACCESS · chapter: 2 · level: K2
stem: A new tester cannot create test plans. Which access level should they ask the administrator for, going by the access levels docs?
a) Stakeholder, which gives free limited access to view and follow work b) Basic, which gives access to Boards, Repos and Pipelines c) Visual Studio subscriber, which gives the features of the subscription license d) Basic + Test Plans, which adds Azure Test Plans to the Basic features
basis: KB#416

### Q-azure-devops-09
objective: AZ-SHARED · chapter: 3 · level: K2
stem: The login steps appear in forty test cases and the login page changes. What is the most direct way to update them all at once?
a) Shared Steps, so one edit updates every linked case b) Shared Steps, so each test case still needs its own edit c) Parameters, so one edit updates every linked test case d) Parameters, so each test case still needs its own edit
basis: KB#411

### Q-azure-devops-10
objective: AZ-FORMAT · chapter: 4 · level: K1
stem: Which result formats does PublishTestResults@2 accept, and which is the default?
a) CTest, JUnit, NUnit 2, NUnit 3, TRX and xUnit 2; NUnit 3 is the default b) JUnit, NUnit 3, TRX and xUnit 2; JUnit is the default c) CTest, JUnit, NUnit 2, NUnit 3, TRX and xUnit 2; JUnit is the default d) JUnit, NUnit 3, TRX and xUnit 2; TRX is the default
basis: KB#423
