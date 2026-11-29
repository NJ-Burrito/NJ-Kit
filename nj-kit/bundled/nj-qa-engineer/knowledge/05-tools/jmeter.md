# Apache JMeter — 5.6.3

> **Status:** current as stated on the official download page on 2026-10-15: version 5.6.3, requires Java 8+ [KB#167]; the GitHub page for release `rel/v5.6.3` shows v5.6.3 marked Latest and released on 09 Jan (the page text carries no year) [KB#168]. Licence Apache License, Version 2.0 [KB#173]. A newer release was not seen in the sources checked, which is not proof that none exists.
> **Level:** Tool (performance and load testing)   ·   **Last checked:** 2026-10-16 against jmeter.apache.org (entries re-verified with quotes the same day; the plans on this page were run on JMeter 5.6.3 with Java 21)

## 1. What it is and when to use it

Apache JMeter is a Java application that simulates many users sending requests to a server and measures the responses. You build a *test plan* in a GUI (a tree of elements), save it as a `.jmx` file, then run it from the command line for the real load test and generate an HTML report. It speaks HTTP/HTTPS and many other protocols through its samplers.

**Use JMeter when** the team prefers a GUI to build tests, you need many protocols, or the organisation already has JMeter plans and plugins. Use k6 when you want the test as reviewable code in a developer-style workflow (see the k6 page).

| | JMeter | k6 |
|---|---|---|
| Authoring | GUI tree, XML `.jmx` | JavaScript file |
| Runs on | Java [KB#169] | Single Go binary |
| Review in pull requests | Hard (XML) | Easy |
| Protocols | Many | HTTP, WebSocket, gRPC and others |
| Reporting | Built-in HTML dashboard [KB#189] | End-of-test summary, outputs |

An important point of method: JMeter's own docs say *do not run a load test using GUI mode*; CLI mode must be used for load testing and the GUI is for creating the script [KB#190]. A caveat the sources checked did **not** state: whether JMeter executes browser JavaScript. It is a protocol-level tool; if you need real browser rendering, use a browser-based tool (not confirmed in JMeter's docs, so treat this as practitioner knowledge).

## 2. Setup

**Version checked:** 5.6.3 [KB#167]; it is compatible with Java 8 or higher [KB#169]. The docs advise installing the latest Java version supported by JMeter, and a JDK rather than a JRE, because HTTPS recording needs the `keytool` utility from the JDK [KB#170].

**Windows:**

1. Install a JDK and check `java -version`.
2. Download the binary zip from the official download page (`apache-jmeter-5.6.3.zip`), unzip it, e.g. to `C:\tools\apache-jmeter-5.6.3`.
3. Start the GUI with `bin\jmeter.bat`; on Windows, JMeter starts by running `jmeter.bat` from the `bin` folder, in GUI mode by default [KB#172].

```powershell
cd C:\tools\apache-jmeter-5.6.3\bin
.\jmeter.bat
```

**Memory.** By default JMeter runs with a Java heap of 1 GB; the docs say this may not be enough for a test with many threads [KB#171]. Raise it through the heap setting described in the Get Started page (the exact variable name is not in this KB; read the page) before a big run.

**Plugins.** Plugin jars belong in `lib/ext`; utility or dependency jars must not go in `lib/ext`: use `plugin_dependency_paths` or `user.classpath` instead [KB#200]. The Plugins Manager itself was not covered by the sources checked (not confirmed).

**CI.** Use a runner with Java and the unzipped distribution (cache it), then the non-GUI command in section 3.

## 3. Step-by-step guide

**Goal:** a plan that reads a user's posts, reads one post and creates a new post, driven by a CSV file, run in CLI mode with an HTML report. The target is JSONPlaceholder (`https://jsonplaceholder.typicode.com`), a free public fake API for testing; it is shared, so the plan uses 5 threads, and on your own system you use a **test** environment.

**Step 1. Create the plan in the GUI.** Build this tree (right-click > Add):

```
Test Plan
├── HTTP Request Defaults        (Server Name: jsonplaceholder.typicode.com, Protocol: https)
├── HTTP Cookie Manager
├── CSV Data Set Config          (users.csv; variable names: userId,title)
├── HTTP Header Manager          (Content-Type: application/json)
└── Thread Group "Readers"       (Threads: 5, Ramp-up: 10 s, Loop Count: 2)
    ├── HTTP Request "List posts"   GET /posts?userId=${userId}
    │   ├── JSON Extractor          postId  <-  $[0].id
    │   ├── Response Assertion      response code equals 200
    │   └── Duration Assertion      2000 ms
    ├── Constant Timer              1000 ms
    ├── HTTP Request "Read post"    GET /posts/${postId}
    │   └── JSON Assertion          $.id exists
    └── HTTP Request "Create post"  POST /posts  body: {"title":"${title}","body":"load test","userId":${userId}}
        └── JSON Assertion          $.id exists
```

What each element is, from the JMeter component reference:
- **Thread Group** defines a pool of users executing a test case; Number of Threads is the number of users simulated [KB#174]. **Ramp-up period** is how long JMeter takes to start all threads: 10 threads with a 100 s ramp-up start 10 seconds apart [KB#175]. For our 5 threads over 10 s, a new user starts every 10 / 5 = 2 seconds [calc].
- **HTTP Request** sends an HTTP/HTTPS request and can optionally fetch embedded resources [KB#176].
- **HTTP Request Defaults** gives default values (Server Name, etc.) that samplers in scope inherit when their fields are empty [KB#179].
- **HTTP Cookie Manager** stores and sends cookies like a browser; each JMeter thread has its own cookie storage [KB#178].
- **CSV Data Set Config** reads lines from a file and splits them into variables, and handles large numbers of variables [KB#2074].
- **JSON Extractor** extracts data from JSON responses with JSON-PATH syntax and must be a child of an HTTP sampler (or another sampler with responses) [KB#185].
- **Response Assertion** compares pattern strings against fields of the request/response [KB#180]; **JSON Assertion** parses the response as JSON (fails if not JSON), then searches a JsonPath and fails if not found [KB#181]; **Duration Assertion** fails a response that takes longer than the given milliseconds [KB#182].
- **Constant Timer** makes each thread pause the same amount of time between requests [KB#183].

`users.csv` (no header row; the variable names come from the CSV Data Set Config):

```csv
1,qa-one
2,qa-two
3,qa-three
```

**Step 2. Validate with one user.** The Thread Group validation mode runs one thread, one iteration, no timers and no startup delay to quickly validate a plan [KB#199]. Add a *View Results Tree* listener temporarily, run, and check every request, then remove the listener. The sample plan ran with 30 samples (3 requests x 5 threads x 2 loops) and no errors.

**Step 3. Save** as `shop-load.jmx`. Close the GUI.

**Step 4. Run in CLI mode with the report.** The non-GUI command is `jmeter -n -t <test JMX file> -l <test log file>`; CLI mode was previously called Non-GUI mode [KB#188]. Adding `-e -o <output folder>` generates the HTML dashboard after the test [KB#189]:

```powershell
.\jmeter.bat -n -t shop-load.jmx -l run1.jtl -e -o run1-report
```

The output folder must be empty or not exist (a JMeter requirement worth knowing; verify against the Dashboard page for your version). In the sample run the command ended with exit code 0 and the summary line `Err: 0 (0.00%)`; with failing assertions the summary shows a non-zero error count, and a failed sample does not by itself change a build, so a pipeline must read the `.jtl` or the summary (see section 6).

**Step 5. Read the report.** Open `run1-report\index.html`. The APDEX table computes an Application Performance Index per transaction from configurable tolerated and satisfied thresholds (`apdex_satisfied_threshold`, `apdex_tolerated_threshold`) [KB#192]. The Statistics table shows per-transaction metrics including 3 configurable percentiles [KB#193]. Check error percentage, 90th/95th/99th percentile and throughput per transaction.

**Step 6. Parameterise from the command line.** `-J[prop_name]=[value]` defines a local JMeter property; `-D` defines a Java system property and `-G` a property sent to all remote servers [KB#198]:

```powershell
.\jmeter.bat -n -t shop-load.jmx -l run2.jtl -Jthreads=3 -Jrampup=3 -Jloops=1
```

In the plan, set Number of Threads to `${__P(threads,5)}`, Ramp-up to `${__P(rampup,10)}` and Loop Count to `${__P(loops,2)}` (the `__P` property function with a default value; confirm in the functions reference). With those three properties the run above had 9 samples, as 3 threads x 3 requests x 1 loop predicts.

## 4. Core features with examples

### 4.1 Samplers, config elements, controllers
Samplers send requests (HTTP Request [KB#176]). Config elements share settings (HTTP Request Defaults [KB#179], CSV Data Set Config [KB#2074], Cookie Manager [KB#178]). Logic controllers shape flow: Simple Controller, Once Only Controller and Random Controller, among others [KB#187]; the If Controller lets you control whether its children run [KB#186]. Use a Once Only Controller for login when each thread should log in once, not on every loop.

### 4.2 Extractors (correlation)
Dynamic values (a token, an id) must be captured and reused. The Regular Expression Extractor pulls values from a response with a Perl-type regular expression into a variable [KB#184]; the JSON Extractor uses JSON-PATH [KB#185]. Example: extract `$.id` from the create-order response into `orderId`, then `GET /orders/${orderId}`.

### 4.3 Assertions
Assertions make a request count as failed when the response is wrong: Response [KB#180], JSON [KB#181], Duration [KB#182]. A test without assertions only measures how fast errors are returned.

### 4.4 Timers and think time
A Constant Timer pauses each thread the same amount between requests [KB#183]. Real users pause; without a timer, the same threads act like a much larger crowd. Choose think time from analytics, not guesses.

### 4.5 Distributed testing
When one machine cannot generate the load, run a JMeter server on each load node with `bin/jmeter-server` (`jmeter-server.bat` on Windows); only one JMeter server per node unless different RMI ports are used [KB#196]. From the controller:

```bash
jmeter -n -t script.jmx -R server1,server2
```

The `-R` option has the same effect as `-r` with `-Jremote_hosts={serverlist}` [KB#195]. Since JMeter 4.0 the default RMI transport uses SSL, so keys and certificates are needed unless SSL is disabled [KB#197].

### 4.6 The HTML dashboard
Generated with `-e -o` [KB#189]. The `output_dir` property sets the destination for generated HTML pages; its default is `report-output` [KB#194]. APDEX and Statistics tables are described in Step 5 [KB#192][KB#193].

### 4.7 Best-practice settings
Use CLI mode, `jmeter -n -t test.jmx -l test.jtl`, and avoid the View Results Tree and View Results in Table listeners during the load test [KB#191].

## 5. Best practices

1. **Never load test in GUI mode** [KB#190]; build and debug in the GUI, run in CLI.
2. **No heavy listeners during the run** (View Results Tree/Table) [KB#191]; write a `.jtl` and report afterwards.
3. **Add assertions** to every sampler that matters [KB#180][KB#181][KB#182].
4. **Correlate dynamic values** with extractors [KB#184][KB#185] instead of hard-coding.
5. **Use CSV data** for varied users [KB#2074]; do not run 500 threads on one account.
6. **Model think time** [KB#183] and ramp up gradually [KB#175].
7. **Check the load generator:** the 1 GB default heap can be too small [KB#171]; watch CPU on the generator.
8. **Version-control the `.jmx`** and keep a README with the run command and properties [KB#198].
9. **Run a one-thread validation first** [KB#199].
10. **Use a JDK** [KB#170] and keep the same JMeter and Java versions for comparable results.

## 6. Integration

**GitHub Actions.**

```yaml
name: jmeter
on:
  workflow_dispatch:
  schedule:
    - cron: '0 2 * * *'
jobs:
  load:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-java@v5
        with:
          distribution: temurin
          java-version: '21'
      - name: Download JMeter
        run: |
          curl -sL -o jmeter.zip https://dlcdn.apache.org//jmeter/binaries/apache-jmeter-5.6.3.zip
          unzip -q jmeter.zip
      - name: Run plan
        run: apache-jmeter-5.6.3/bin/jmeter -n -t tests/shop-load.jmx -l results/run.jtl -e -o results/report
      - uses: actions/upload-artifact@v7
        if: ${{ !cancelled() }}
        with:
          name: jmeter-report
          path: results/
```

The download URL is the one on the official download page [KB#167]; that mirror path may change when a new version is released, so prefer the archive URL for pinned versions (check the download page). `actions/setup-java` and its version are not covered by this KB's sources: confirm before use. Action majors for checkout and upload-artifact follow the READMEs [KB#955].

**Making the build fail on slow results.** JMeter itself does not fail on percentiles. Either use assertions (a failed assertion marks the sample as failed) [KB#180][KB#182] and parse the `.jtl` for the error rate, or use k6 where thresholds set the exit code (see the k6 page).

**Azure Pipelines.** Same commands in `script:` steps; publish the report folder with `PublishPipelineArtifact@1` (Azure DevOps page).

**Jira.** Attach the dashboard and note the build and environment on the performance ticket.

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| Running the load test in the GUI | Convenience | CLI mode [KB#190] | GUI freezes; skewed timings |
| Heavy listeners during the run | Left from debugging | Remove them [KB#191] | Memory growth, slow generator |
| Out-of-memory with many threads | 1 GB default heap [KB#171] | Raise heap; distribute [KB#196] | `OutOfMemoryError` |
| Hard-coded tokens | No correlation | Extractors [KB#184][KB#185] | 401/403 after the first iteration |
| No assertions | Only HTTP 200 checked, or nothing | Assertions [KB#180][KB#181] | Fast "successful" error pages |
| No think time | Easy to forget | Timers [KB#183] | Unrealistic request rate |
| Report folder errors | Output folder exists and is not empty | Use a new folder per run | `-o` complains |
| Plugin jars in wrong place | Dependency jars in `lib/ext` | Use `plugin_dependency_paths`/`user.classpath` [KB#200] | Class loading errors |
| Distributed run does not start | SSL keys missing [KB#197] | Create keys or disable SSL deliberately | RMI connection errors |

## 8. Mentor notes

**Learn first:** Thread Group (threads, ramp-up, loop count), HTTP Request, one assertion and one extractor. Run one thread and view the results [KB#199].

**Practise this week:** Day 1 install and record a simple GET plan. Day 2 add CSV data and an assertion [KB#2074][KB#180]. Day 3 add login correlation with the JSON Extractor [KB#185]. Day 4 run in CLI with `-e -o` and read the APDEX and percentile tables [KB#189][KB#192][KB#193]. Day 5 parameterise with `-J` [KB#198].

**A mistake juniors make:** reporting averages and the number of users, and nothing about errors or percentiles. Always report error rate and 95th percentile with the scenario.

**How to show the skill at work:** deliver a `.jmx` that any colleague can run with one command, a report, and a one-paragraph reading of the first bottleneck.

## 9. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** A government portal serves 20,000 citizens at the end-of-month deadline; the team uses JMeter for load tests.

**Problem.** In the previous cycle the login page failed at peak, and nobody had tested concurrency.

**What was applied.** A plan with a Thread Group of 500 threads and a 300 s ramp-up [KB#174][KB#175], CSV users [KB#2074], correlation of the session token [KB#185], assertions on response codes and a 2 s Duration Assertion [KB#182], a Constant Timer for think time [KB#183]. Two load nodes ran a distributed test [KB#195][KB#196]; the HTML dashboard was reviewed afterwards [KB#189][KB#193].

**Measurable outcome (scenario figures).** The 95th percentile on login reached 6 s at 300 concurrent users; the cause was an unindexed query. After the fix the same plan showed 1.4 s at 500 users.

**Lesson.** Run the same plan before and after a fix; the report is the evidence.

## 10. Do it yourself

Three tasks against `https://jsonplaceholder.typicode.com`, a free public fake API for testing. Install a JDK and unzip JMeter as in section 2, and put its `bin` folder on your `PATH`. Build each plan in the GUI, save it in an empty folder, then run the done-test from that folder. No steps are given.

### Task 1: One request with an assertion

Build `task1.jmx`: one thread sends `GET /posts/1` once, and a Response Assertion requires the response code `200`.

Done when:

```powershell
jmeter.bat -n -t task1.jmx -l task1.jtl
```

Expected: the last `summary =` line reads `1 in` and `Err:     0 (0.00%)`, and `task1.jtl` holds one row with `200` and `true`.

### Task 2: Five users and the HTML report

Build `task2.jmx`: 5 threads, a 5 second ramp-up and a loop count of 2, each sending `GET /posts?userId=1`, with a Response Assertion for `200` and a JSON Assertion that `$[0].userId` equals `1`. Generate the HTML dashboard into a new folder.

Done when:

```powershell
jmeter.bat -n -t task2.jmx -l task2.jtl -e -o task2-report
```

Expected: the last `summary =` line reads `10 in` and `Err:     0 (0.00%)`, and the folder `task2-report` holds `index.html`.

### Task 3: Make an assertion fail and read it

Build `task3.jmx`: one thread sends `GET /posts/1` once, and a Response Assertion requires the response code `404`. The sample must be marked as failed, and the failure message must say which code was expected.

Done when:

```powershell
jmeter.bat -n -t task3.jmx -l task3.jtl
```

Expected: the last `summary =` line reads `Err:     1 (100.00%)`; the row in `task3.jtl` has `false` in the success column and a failure message that contains `404`. JMeter itself still ends with exit code 0 in this run, so the error count, not the exit code, tells you the plan failed.

## 11. Check yourself

Three questions in `practice/jmeter.md` test the tasks: Q-jmeter-01 (objective TASK-1), Q-jmeter-02 (objective TASK-2) and Q-jmeter-03 (objective TASK-3). Seven more questions in the same bank cover sections 2 to 6. Answer them closed-book; the key and the reasons are in `practice/jmeter.key.md`.

## 12. Sources

1. JMeter download page — https://jmeter.apache.org/download_jmeter.cgi — retrieved 2026-10-15 — [KB#167]
2. Apache JMeter GitHub release rel/v5.6.3 — https://github.com/apache/jmeter/releases/tag/rel/v5.6.3 — retrieved 2026-10-15 — [KB#168]
3. JMeter docs: Get Started — https://jmeter.apache.org/usermanual/get-started.html — retrieved 2026-10-15 — [KB#169][KB#170][KB#171][KB#172][KB#188][KB#190][KB#198][KB#200]
4. Apache JMeter LICENSE (master) — https://raw.githubusercontent.com/apache/jmeter/master/LICENSE — retrieved 2026-10-15 — [KB#173]
5. JMeter docs: Component Reference — https://jmeter.apache.org/usermanual/component_reference.html — retrieved 2026-10-15 — [KB#174][KB#175][KB#176][KB#2074][KB#178][KB#179][KB#180][KB#181][KB#182][KB#183][KB#184][KB#185][KB#186][KB#187][KB#199]
6. JMeter docs: Generating Dashboard — https://jmeter.apache.org/usermanual/generating-dashboard.html — retrieved 2026-10-15 — [KB#189][KB#192][KB#193][KB#194]
7. JMeter docs: Best Practices — https://jmeter.apache.org/usermanual/best-practices.html — retrieved 2026-10-15 — [KB#191]
8. JMeter docs: Remote (Distributed) Testing — https://jmeter.apache.org/usermanual/remote-test.html — retrieved 2026-10-15 — [KB#195][KB#196][KB#197]
9. actions/upload-artifact README — https://github.com/actions/upload-artifact — retrieved 2026-10-15 — [KB#955]

Not confirmed: the Plugins Manager; whether JMeter executes browser JavaScript; the listener catalogue; the Thread Group loop-count field definition; a release newer than 5.6.3. Research checkpoint: `research/jmeter.md`.
