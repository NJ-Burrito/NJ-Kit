# Selenium WebDriver — 4.51.0

> **Status:** current — the GitHub release tag `selenium-4.51.0` is marked Latest and was released on 09 Oct [KB#339]; the Python package 4.51.0 was uploaded to PyPI on 2026-10-09 [KB#343]; Apache 2.0 licence [KB#405].
> **Level:** Tool (browser test automation)   ·   **Last checked:** 2026-10-16 against selenium.dev docs, GitHub releases and PyPI; the Python code on this page was run on that date (`samples/RESULTS.md`)

## 1. What it is and when to use it

Selenium WebDriver drives a real browser from code. Your test sends commands (open a page, find an element, click, read text) to a *driver* (ChromeDriver, GeckoDriver, EdgeDriver), which controls the browser. WebDriver is a W3C Recommendation [KB#335], so every major browser implements the same protocol. Bindings exist for Java, Python, C#, JavaScript and Ruby; this page uses Python and Java.

**Use Selenium when** the team already writes Java, C# or Python tests; you have to test on many browser and OS combinations through Selenium Grid; or the company already owns a Selenium estate. Choose Playwright or Cypress for a brand-new JavaScript/TypeScript suite where automatic waiting and tooling matter more than language choice (see those pages).

| | Selenium | Playwright | Cypress |
|---|---|---|---|
| Languages | Java, Python, C#, JS, Ruby | TS/JS (this KB) | JS/TS |
| Waiting | You write waits (see Waits below) | Automatic | Automatic retry |
| Scale-out | Selenium Grid [KB#394] | Built-in sharding | Cypress Cloud parallel |
| Bundled tooling | Little: runner is your choice (pytest, JUnit, TestNG) | Runner, reports, trace | Runner, Studio |

Selenium gives you the browser driver and nothing else: assertions, test running, reporting and data are your choice. That freedom is also the cost.

## 2. Setup

**Version checked:** Selenium 4.51.0; the Python package on PyPI is 4.51.0, uploaded 2026-10-09, and requires Python 3.10 or newer [KB#343]; the GitHub release tag is marked Latest [KB#339].

**Python (Windows).** The official command is `pip install selenium` [KB#352]. In this KB's house style use uv instead:

```bash
uv init selenium-demo && cd selenium-demo
uv add selenium pytest
```

`uv add` installs the same PyPI package, so the official docs apply.

**Java.** Declare the dependency in `pom.xml` for Maven, or a `testImplementation` line in `build.gradle` for Gradle [KB#348]:

```xml
<properties>
  <selenium.version>4.51.0</selenium.version>
</properties>
<dependency>
  <groupId>org.seleniumhq.selenium</groupId>
  <artifactId>selenium-java</artifactId>
  <version>${selenium.version}</version>
</dependency>
```

The minimum Java version for this client release is not stated on the fetched page (not confirmed). The Grid server jar requires Java 11 or higher [KB#397].

**Drivers: Selenium Manager.** Selenium Manager is shipped with every release and acts only as a fallback, when no driver is provided [KB#356]. It manages browsers as well: Chrome from Selenium 4.11.0, Firefox from 4.12.0 and Edge from 4.14.0 [KB#360]. On Windows it can install Edge automatically only with administrator permissions [KB#364]. It caches downloaded drivers in `~/.cache/selenium` [KB#373]. **Corporate note:** Selenium Manager's anonymised usage statistics are on by default; disable them by setting the environment variable `SE_AVOID_STATS=true` [KB#368].

```powershell
setx SE_AVOID_STATS true
```

**CI.** Use a Linux runner with Chrome available, run headless with the Chrome option `--headless=new` [KB#403] (Firefox and Edge headless options were not confirmed from the fetched pages).

## 3. Step-by-step guide

**Goal:** the official "first script" on the Selenium demo form, then the same flow as a pytest test with a proper wait. The official guide describes eight basic components of a script, among them: start a session, navigate, request browser information, establish a waiting strategy, find an element and take an action on it [KB#377].

**Step 1. Run the official first script** (from the Selenium getting-started guide):

```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/web-form.html")

title = driver.title

driver.implicitly_wait(0.5)

text_box = driver.find_element(by=By.NAME, value="my-text")
submit_button = driver.find_element(by=By.CSS_SELECTOR, value="button")

text_box.send_keys("Selenium")
submit_button.click()

message = driver.find_element(by=By.ID, value="message")
text = message.text

driver.quit()
```

`webdriver.Chrome()` starts a session; with no driver on `PATH`, Selenium Manager fetches one [KB#356]. `driver.quit()` ends the session and must always run, or browser processes stay behind.

**Step 2. Turn it into a test.** Create `tests/conftest.py` with the driver fixture, so every test file gets a fresh browser:

```python
import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")   # default headless window is ~780x580: the Submit click is then intercepted
    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()                                        # always runs, even if the test fails
```

The argument `--headless=new` is the Chrome option for headless mode [KB#403]. Then create `tests/test_form.py`:

```python
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_submit_form_shows_message(driver):
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    driver.find_element(By.NAME, "my-text").send_keys("Selenium")
    driver.find_element(By.CSS_SELECTOR, "button").click()

    message = WebDriverWait(driver, timeout=5).until(
        EC.visibility_of_element_located((By.ID, "message"))
    )
    assert message.text == "Received!"
```

Expected Conditions are supported in Java, Python and JavaScript [KB#387]. The expected message text `Received!` is what the demo page showed on the run date; it is not part of the KB, so re-check it if the page changes.

**Step 3. Run it.**

```bash
uv run pytest tests/test_form.py -q
```

**Step 4. Same test in Java (JUnit 5).**

```java
import org.junit.jupiter.api.*;
import org.openqa.selenium.*;
import org.openqa.selenium.chrome.*;
import org.openqa.selenium.support.ui.*;
import java.time.Duration;

class FormTest {
    WebDriver driver;

    @BeforeEach void start() {
        ChromeOptions o = new ChromeOptions();
        o.addArguments("--headless=new");
        o.addArguments("--window-size=1920,1080");   // default headless window is small: the Submit click is intercepted
        driver = new ChromeDriver(o);
    }

    @AfterEach void stop() { driver.quit(); }

    @Test void submitShowsMessage() {
        driver.get("https://www.selenium.dev/selenium/web/web-form.html");
        driver.findElement(By.name("my-text")).sendKeys("Selenium");
        driver.findElement(By.cssSelector("button")).click();
        WebElement msg = new WebDriverWait(driver, Duration.ofSeconds(5))
            .until(ExpectedConditions.visibilityOfElementLocated(By.id("message")));
        Assertions.assertEquals("Received!", msg.getText());
    }
}
```

## 4. Core features with examples

### 4.1 Locators
Selenium supports the locator strategies id, name, class name, CSS selector, link text, partial link text, tag name and xpath [KB#390]. Order of preference: `id`, then a stable `name`, then CSS, then XPath only when you need to walk up the tree. Avoid long absolute XPaths such as `/html/body/div[2]/...`.

```python
driver.get("https://www.selenium.dev/selenium/web/web-form.html")
driver.find_element(By.ID, "my-text-id")
driver.find_element(By.NAME, "my-password")
driver.find_element(By.CSS_SELECTOR, "input[type='checkbox'][name='my-check']")
driver.find_element(By.XPATH, "//label[contains(., 'Textarea')]/textarea")
```

The four lines resolve on the demo form of section 3: an id, a name, a CSS selector and an XPath that walks from a label to its field.

**Relative locators (Selenium 4)** are `above`, `below`, `toLeftOf`, `toRightOf` and `near`; `near` matches elements at most 50px away from the reference locator [KB#392]:

```python
from selenium.webdriver.support.relative_locator import locate_with
email_above_password = locate_with(By.TAG_NAME, "input").above({By.ID: "password"})
password_below_email = locate_with(By.TAG_NAME, "input").below({By.ID: "email"})
email_near_label = locate_with(By.TAG_NAME, "input").near({By.ID: "lbl-email"})
```

Use them when elements have no id or test id but a stable visual relationship; they break on layout changes.

### 4.2 Waits (the number-one source of flaky tests)
The implicit wait default is 0 and, once set, applies to every element-location call for the entire session [KB#380]. An explicit wait polls for a condition until a timeout; by default the Wait class waits for the designated element to exist [KB#385]:

```python
from selenium.webdriver.support.wait import WebDriverWait

wait = WebDriverWait(driver, timeout=2)
wait.until(lambda _ : revealed.is_displayed())
```

**Do not mix implicit and explicit waits:** the docs warn that doing so can cause unpredictable wait times [KB#382]. Pick explicit waits and leave implicit at 0. Never use `time.sleep` as a synchronisation tool.

### 4.3 Page Object Model
The Page Object Model is a design pattern that enhances test maintenance and reduces code duplication by modelling pages as objects [KB#408].

```python
class WebFormPage:
    URL = "https://www.selenium.dev/selenium/web/web-form.html"

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)
        return self

    def fill_text(self, text):
        self.driver.find_element(By.NAME, "my-text").send_keys(text)
        return self

    def submit(self):
        self.driver.find_element(By.CSS_SELECTOR, "button").click()

    def message(self):
        return WebDriverWait(self.driver, timeout=5).until(
            EC.visibility_of_element_located((By.ID, "message"))
        ).text


def test_submit(driver):
    page = WebFormPage(driver).open().fill_text("Selenium")
    page.submit()
    assert page.message() == "Received!"
```

(The imports are those of `tests/test_form.py`.) In this sketch the page object returns the message text, and the test makes the assertion. Rule: page objects hold locators and actions; tests hold assertions.

### 4.4 Selenium Grid
Standalone mode runs the whole Grid in one process and listens on `http://localhost:4444` by default [KB#394]:

```shell
java -jar selenium-server-<version>.jar standalone
```

Hub and Node mode starts a hub with the `hub` subcommand and each node with the `node` subcommand; extra nodes on one machine need distinct `--port` values such as 5555 [KB#395]. The Event Bus ports 4442 and 4443 must be exposed for a Node to register with the Hub [KB#396]:

```shell
java -jar selenium-server-<version>.jar hub
java -jar selenium-server-<version>.jar node
java -jar selenium-server-<version>.jar node --port 5555
```

In Grid, the Router is the entry point: new session requests go to the New Session Queue, and requests for existing sessions are routed to the Node through the Session Map [KB#398]. The Grid server requires Java 11 or higher [KB#397]. To use it, create a `webdriver.Remote(command_executor="http://localhost:4444", options=options)` driver instead of a local one.

### 4.5 Selenium IDE
Selenium IDE is a standalone application that records and plays back a user's actions in the browser, available for Windows, macOS and Linux from GitHub releases [KB#399]. Use it to explore or to hand a bug reproduction to a developer; do not build a suite from recordings.

### 4.6 BiDi and CDP
WebDriver BiDi is the W3C standard bidirectional protocol created by the Selenium project with browser vendors, described as the cross-browser replacement for the Chrome DevTools Protocol [KB#400]. In Python, enable it with `options.enable_bidi = True` [KB#401]. The Chrome DevTools Protocol is not designed for testing and has no stable API, so its functionality depends on the browser version [KB#402]; prefer BiDi for new code.

### 4.7 Headless
Chrome accepts the argument `--headless=new` [KB#403] (see section 3).

## 5. Best practices

1. **Explicit waits only,** implicit at 0 [KB#380][KB#382].
2. **One driver per test (or per worker),** created in a fixture and always quit.
3. **Page Objects** for every page with more than two tests [KB#408].
4. **Agree test ids with developers** (`data-testid`) and locate by them first; fall back to id, name, CSS [KB#390].
5. **Keep tests independent;** create data by API, not by clicking.
6. **Run in parallel** with pytest-xdist or TestNG/JUnit parallel and a Grid when volume needs it [KB#394].
7. **Capture a screenshot and page source on failure** (`driver.save_screenshot`), so a CI failure is diagnosable.
8. **Pin versions** (`selenium==4.51.0` in the lock file) and document the browser version in CI.
9. **Switch off Selenium Manager statistics** in corporate environments [KB#368].
10. **Test what you control.** The selenium.dev demo form is for learning; a third party can change or remove it without warning. Point real suites at your own environment.

## 6. Integration

**CI (GitHub Actions).**

```yaml
name: selenium
on: [push, pull_request]
jobs:
  ui:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v6
      - run: uv sync
      - run: uv run pytest -q --junitxml=results/junit.xml
        env:
          SE_AVOID_STATS: "true"
      - uses: actions/upload-artifact@v7
        if: ${{ !cancelled() }}
        with:
          name: results
          path: results/
```

Action versions follow the action READMEs (see the GitHub Actions page [KB#955]); `astral-sh/setup-uv` is not covered by this KB's sources, so confirm its current version before copying. Hosted Linux runners normally include Chrome, which Selenium Manager can use (not confirmed from the fetched pages).

**Jira / Azure DevOps.** pytest's `--junitxml` output imports to Xray (see the Jira page) and publishes with `PublishTestResults@2` in Azure Pipelines (see the Azure DevOps page).

**Reporting.** JUnit XML plus screenshots on failure; Allure or pytest-html if you want HTML (third-party, not covered here).

## 7. Common pitfalls and how to avoid them

| Pitfall | Why it happens | How to avoid | Early warning sign |
|---|---|---|---|
| `NoSuchElementException` right after click | Element not yet rendered; no wait | Explicit wait on the next element [KB#385] | Passes on re-run |
| Random timeouts after adding `implicitly_wait` | Mixing implicit and explicit waits [KB#382] | Implicit = 0 [KB#380] | Wait times longer than the timeout you set |
| Orphan browser processes | `quit()` missing on failure paths | Fixture with `yield` and `quit()` | Slow CI machine, many chrome.exe |
| Driver/browser mismatch | Manual driver download | Let Selenium Manager handle it [KB#356][KB#360] | `SessionNotCreatedException` |
| Selenium Manager fails behind proxy | It downloads drivers | Provide a driver or configure the proxy; set cache [KB#373] | Timeouts at session start |
| Stats sent from corporate network | Default on [KB#368] | `SE_AVOID_STATS=true` | Firewall alerts |
| Using CDP in new code | Looks convenient | Use BiDi [KB#400][KB#402] | Breaks on browser upgrade |
| `ElementClickInterceptedException` in headless mode | The default headless window is small and another element covers the button | Set `--window-size=1920,1080` | Passes headed, fails headless |
| Brittle XPath/relative locators | Layout dependent | Test ids; CSS [KB#390][KB#392] | Fail after UI restyle |
| Grid node cannot register | Event bus ports blocked [KB#396] | Open 4442/4443 | Node absent from the Grid UI |

## 8. Mentor notes

**Learn first:** run the first script [KB#377], then rewrite it as a pytest test with a fixture and one explicit wait. Understand why `find_element` fails when the page is slow.

**Practise this week:** Day 1 install with uv and run the first script. Day 2 write form tests with the Page Object pattern [KB#408]. Day 3 replace every `sleep` with an explicit wait. Day 4 run headless [KB#403] and take a screenshot on failure. Day 5 start a standalone Grid [KB#394] and point one test at it.

**A mistake juniors make:** adding `implicitly_wait(10)` globally to "fix" flakiness, then adding explicit waits on top [KB#382].

**How to show the skill at work:** convert one painful manual regression path into a test that runs in CI and attaches a screenshot on failure; show the before and after in time per run.

## 9. Illustrative case study

*Illustrative scenario, not a real company.*

**Context.** An insurance back-office app is used on Chrome and Edge; the test team is Java-based.

**Problem.** The 60-step claims flow is tested manually each release (about 2 hours) and breaks on Edge more often than on Chrome.

**What was applied.** The team wrote the flow with Selenium 4 in JUnit 5 and Page Objects [KB#408], explicit waits [KB#382], and ran it on a Selenium Grid with one Chrome and one Edge node [KB#395]. Selenium Manager handled drivers on developer machines [KB#356]; statistics were switched off [KB#368]. JUnit XML was published in CI.

**Measurable outcome (scenario figures).** The regression ran in 14 minutes in parallel on both browsers; two Edge-only defects were found before release.

**Lesson.** Selenium's strength is the browser matrix; the effort is in disciplined waits and page objects.

## 10. Do it yourself

Three tasks against `https://www.selenium.dev/selenium/web/web-form.html`. Work in the project from section 2, with `tests/conftest.py` from section 3 (it provides the `driver` fixture). Each task has one done-test: run the command; it must print what is expected. No steps are given.

### Task 1: Fill the text box and read the confirmation {#task-1}

Write `tests/test_task1.py`: open the form, type "task one" into the text input, press Submit and, using an explicit wait, check that the message reads "Received!" and that the page address now contains `my-text=task+one`.

Done when:

```bash
uv run pytest tests/test_task1.py -q
```

Expected: the last line starts with `1 passed` and the exit code is 0.

### Task 2: Choose from a dropdown {#task-2}

Write `tests/test_task2.py`: open the form, choose "Two" in the dropdown (the `Select` helper class from `selenium.webdriver.support.ui` drives a select element), press Submit and check that the page address contains `my-select=2`. `Select` can choose an option by its visible text with `select_by_visible_text` or by its `value` attribute with `select_by_value` [KB#2077].

Done when:

```bash
uv run pytest tests/test_task2.py -q
```

Expected: the last line starts with `1 passed` and the exit code is 0.

### Task 3: Make a wait time out and read the failure {#task-3}

Write `tests/test_task3.py`: open the form and wait up to 2 seconds for an element with the id `does-not-exist` to become visible. The test must fail, and the failure must name the exception.

Done when:

```bash
uv run pytest tests/test_task3.py -q
```

Expected: the output contains `TimeoutException`, the last line starts with `1 failed` and the exit code is 1.

## 11. Check yourself

Three questions in `practice/selenium.md` test the tasks: Q-selenium-01 (objective TASK-1), Q-selenium-02 (objective TASK-2) and Q-selenium-03 (objective TASK-3). Seven more questions in the same bank cover sections 2 to 4. Answer them closed-book; the key and the reasons are in `practice/selenium.key.md`.

## 12. Sources

1. selenium docs: WebDriver overview — https://www.selenium.dev/documentation/webdriver/ — retrieved 2026-10-15 — [KB#335]
2. selenium GitHub release 4.51.0 — https://github.com/SeleniumHQ/selenium/releases/tag/selenium-4.51.0 — retrieved 2026-10-15 — [KB#339]
3. pypi selenium JSON API — https://pypi.org/pypi/selenium/json — retrieved 2026-10-15 — [KB#343]
4. selenium docs: install library — https://www.selenium.dev/documentation/webdriver/getting_started/install_library/ — retrieved 2026-10-15 — [KB#348][KB#352]
5. selenium docs: Selenium Manager — https://www.selenium.dev/documentation/selenium_manager/ — retrieved 2026-10-15 — [KB#356][KB#360][KB#364][KB#368][KB#373]
6. selenium docs: first script — https://www.selenium.dev/documentation/webdriver/getting_started/first_script/ — retrieved 2026-10-15 — [KB#377]
7. selenium docs: waits — https://www.selenium.dev/documentation/webdriver/waits/ — retrieved 2026-10-15 — [KB#380][KB#382][KB#385][KB#387]
8. selenium docs: locators — https://www.selenium.dev/documentation/webdriver/elements/locators/ — retrieved 2026-10-15 — [KB#390][KB#392]
9. selenium docs: grid getting started — https://www.selenium.dev/documentation/grid/getting_started/ — retrieved 2026-10-15 — [KB#394][KB#395][KB#396][KB#397]
10. selenium docs: grid components — https://www.selenium.dev/documentation/grid/components/ — retrieved 2026-10-15 — [KB#398]
11. selenium docs: IDE — https://www.selenium.dev/documentation/ide/ — retrieved 2026-10-15 — [KB#399]
12. selenium docs: WebDriver BiDi — https://www.selenium.dev/documentation/webdriver/bidi/ — retrieved 2026-10-15 — [KB#400][KB#401]
13. selenium docs: CDP — https://www.selenium.dev/documentation/webdriver/bidi/cdp/ — retrieved 2026-10-15 — [KB#402]
14. selenium docs: Chrome browser options — https://www.selenium.dev/documentation/webdriver/browsers/chrome/ — retrieved 2026-10-15 — [KB#403]
15. selenium docs: about copyright — https://www.selenium.dev/documentation/about/copyright/ — retrieved 2026-10-15 — [KB#405]
16. selenium docs: page object models — https://www.selenium.dev/documentation/test_practices/encouraged/page_object_models/ — retrieved 2026-10-15 — [KB#408]
17. actions/upload-artifact README — https://github.com/actions/upload-artifact — retrieved 2026-10-15 — [KB#955]

Not confirmed: minimum Java version for the 4.51.0 client; Grid "fully distributed" mode; headless options for Firefox and Edge; the full Expected Conditions list. Research checkpoint: `research/selenium.md`.
