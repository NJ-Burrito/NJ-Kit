# Jira practice bank

Ten original multiple-choice questions for the Jira and test management page (`knowledge/05-tools/jira.md`). Questions 1 to 3 test the three Do-it-yourself tasks (`objective: TASK-1` to `TASK-3`); the rest test the concepts of sections 3 to 6. They are not taken from any vendor material. The key and the why-not lines are in `practice/jira.key.md`.

### Q-jira-01
objective: TASK-1 · chapter: 10 · level: K3
stem: Task 1 asks for work items with priority High. Which JQL clause does that?
a) priority != High b) priority = High c) type = High d) status = High
basis: KB#449

### Q-jira-02
objective: TASK-2 · chapter: 10 · level: K3
stem: Task 2 wants bugs whose fix version is unreleased or empty, and the bug type must apply to both alternatives. Which query makes that grouping explicit?
a) type = Bug AND (fixVersion in unreleasedVersions() AND fixVersion is empty) b) type = Bug OR (fixVersion in unreleasedVersions() OR fixVersion is empty) c) type = Bug OR (fixVersion in unreleasedVersions() AND fixVersion is empty) d) type = Bug AND (fixVersion in unreleasedVersions() OR fixVersion is empty)
basis: KB#693

### Q-jira-03
objective: TASK-3 · chapter: 10 · level: K2
stem: Task 3 posts a screenshot to the attachments endpoint, and the call is blocked. Which two request details does the REST reference require for the attachment call?
a) A multipart/form-data part named file, and the header X-Atlassian-Token: no-check b) A JSON body with fields and update, and the header Content-Type: application/json c) A query string with jql and maxResults, and the header Accept: application/json d) A JSON body with a body field holding the comment text, and the header Content-Type: application/json
basis: KB#453

### Q-jira-04
objective: JIRA-WORKTYPE · chapter: 1 · level: K1
stem: What does a work type, formerly called an issue type, define in Jira Cloud?
a) A kind of work, defined by the permissions it grants b) A kind of access, defined by the fields it captures c) A kind of work, defined by the fields it captures d) A kind of access, defined by the permissions it grants
basis: KB#438

### Q-jira-05
objective: JIRA-WORKFLOW · chapter: 3 · level: K2
stem: In a Jira Cloud workflow, what is a transition?
a) The action that moves a work item from one project to another b) The action that moves a work item from one status to another c) The rule that stops a work item moving from one status to another d) The rule that stops a work item moving from one project to another
basis: KB#441

### Q-jira-06
objective: JIRA-SEARCH · chapter: 4 · level: K2
stem: An old script calls the GET search endpoint of the REST v3 reference, which is marked as currently being removed. Which endpoint does the reference name for the enhanced JQL search?
a) /rest/api/3/search/jql b) /rest/api/3/jql/parse c) /rest/api/3/filter/search d) /rest/api/3/issue/picker
basis: KB#458

### Q-jira-07
objective: JIRA-TOKEN · chapter: 4 · level: K3
stem: An Xray Cloud token was obtained 18 hours ago, and the CI job wants to reuse it for an import. How many hours of validity are left under the documented lifetime?
a) 12 hours, left of a 30-hour lifetime b) 18 hours, left of a 36-hour lifetime c) 6 hours, left of a 24-hour lifetime d) 0 hours, left of a 12-hour lifetime
basis: KB#483

### Q-jira-08
objective: JIRA-RATE · chapter: 5 · level: K3
stem: A script sends one Xray Cloud call per test for 1,200 tests on the Standard licence, which allows 300 requests per 5 minutes. What is the smallest number of 5 minute windows it needs?
a) 12 windows, at 100 calls per window b) 3 windows, at 400 calls per window c) 6 windows, at 200 calls per window d) 4 windows, at 300 calls per window
basis: KB#485

### Q-jira-09
objective: JIRA-PLAN · chapter: 4 · level: K2
stem: A team on Xray Standard wants a Test Plan whose Tests follow a saved filter automatically. What does the Xray documentation say about that?
a) It needs Xray Enterprise, since dynamic plans follow a saved filter b) It needs Xray Enterprise, since static plans list Tests by hand c) It works on Xray Standard, since dynamic plans follow a saved filter d) It works on Xray Standard, since static plans list Tests by hand
basis: KB#479

### Q-jira-10
objective: JIRA-COVERAGE · chapter: 4 · level: K2
stem: In Xray Cloud, what decides the test coverage status of a story?
a) The status of the story itself b) The status of the Tests related to the story c) The priority of the Tests related to the story d) The priority of the story itself
basis: KB#492
