# Postman practice bank

Ten original multiple-choice questions for the Postman page (`knowledge/05-tools/postman.md`). Questions 1 to 3 test the three Do-it-yourself tasks (`objective: TASK-1` to `TASK-3`); the rest test the concepts of sections 2 to 6. They are not taken from any vendor material. The key and the why-not lines are in `practice/postman.key.md`.

### Q-postman-01
objective: TASK-1 · chapter: 10 · level: K3
stem: Task 1 reads post 1 and must check both the status and that the post belongs to user 1. Which test script does both?
a) pm.test("ok", function () { pm.response.to.have.status(200); pm.expect(pm.response.json()).to.be.an("object"); }); b) pm.test("ok", function () { pm.response.to.have.status(200); pm.expect(pm.response.responseTime).to.be.below(2000); }); c) pm.test("ok", function () { pm.response.to.have.status(200); pm.expect(pm.response.json().userId).to.equal(1); }); d) pm.test("ok", function () { pm.expect(pm.response.json().userId).to.equal(1); pm.expect(pm.response.json()).to.have.property("title"); });
basis: KB#159

### Q-postman-02
objective: TASK-2 · chapter: 10 · level: K3
stem: Task 2 sends a POST to the practice API, and the test must assert the status 201 that shows the write created a resource. Which line does that?
a) pm.response.to.have.status(204), which asserts no content b) pm.response.to.have.status(200), which asserts a plain success c) pm.response.to.have.status(202), which asserts that the work is queued d) pm.response.to.have.status(201), which asserts that the resource was created
basis: KB#159

### Q-postman-03
objective: TASK-3 · chapter: 10 · level: K3
stem: Task 3 runs a CSV data file through Newman. Which option takes a JSON or CSV data file as the source of the iterations of a run?
a) -d / --iteration-data, which takes the path or URL of the data file b) -n / --iteration-count, which sets how many times the collection runs c) --env-var, which takes a key=value pair d) -g / --globals, which takes a file of global variables
basis: KB#147

### Q-postman-04
objective: PM-NEWMAN-STATUS · chapter: 2 · level: K2
stem: A team saves its collection from a current Postman app, which uses the collection v3 format, and runs it with Newman in CI. What do they find?
a) Newman reads the v3 format, as every Postman version writes the same collection format b) Newman cannot read the v3 format; the Postman CLI is the preferred runner c) Newman reads the v3 format; the Postman CLI is only a thin wrapper around Newman d) Newman cannot read the v3 format; the Postman CLI is the older runner kept for legacy plans
basis: KB#144

### Q-postman-05
objective: PM-CLI-RUN · chapter: 2 · level: K1
stem: Which command runs a collection with the Postman CLI and writes a JUnit file?
a) postman collection run <collection> -r cli,junit b) newman run <collection> -r junit c) postman run <collection> --junit d) npx postman <collection> -o junit
basis: KB#155

### Q-postman-06
objective: PM-PRESCRIPT · chapter: 4 · level: K2
stem: A script that adds a request id header is saved as a pre-request script on the collection. When does it run?
a) Once, before the first request of the run only b) Before the first request of each folder only c) After every response, together with the tests d) Before every request in that collection, folders included
basis: KB#161

### Q-postman-07
type: not-stem
objective: PM-REPORTERS · chapter: 4 · level: K2
stem: Which of these is NOT a built-in Newman reporter?
a) junit b) json c) html d) progress
basis: KB#151

### Q-postman-08
objective: PM-BAIL · chapter: 4 · level: K3
stem: A smoke pack starts with a login request. If login fails, every later request is meaningless. Which Newman option stops the run at the first failure?
a) --bail folder b) --suppress-exit-code c) --iteration-count 1 d) --bail failure
basis: KB#150

### Q-postman-09
objective: PM-PLAN · chapter: 2 · level: K2
stem: A manager asks you to invite two colleagues to a shared workspace on the Free plan. What do the Postman docs say?
a) Yes: the Free plan allows up to three users in a team b) Yes: the Free plan allows two users, without admin roles c) No: the Free plan is one user and cannot create a team d) No: the Free plan lets one user invite viewers only, with no editors
basis: KB#157

### Q-postman-10
objective: PM-FOLDER · chapter: 4 · level: K3
stem: A collection has folders Orders, Customers and Reports. Which command runs only Orders and Customers?
a) newman run c.json --folder "Orders,Customers,Reports" b) newman run c.json --skip "Reports" c) newman run c.json -d "Orders" -d "Customers" d) newman run c.json --folder "Orders" --folder "Customers"
basis: KB#149
