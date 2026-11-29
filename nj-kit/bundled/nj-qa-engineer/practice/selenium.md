# Selenium practice bank

Ten original multiple-choice questions for the Selenium page (`knowledge/05-tools/selenium.md`). Questions 1 to 3 test the three Do-it-yourself tasks (`objective: TASK-1` to `TASK-3`); the rest test the concepts of sections 2 to 4. They are not taken from any vendor material. The key and the why-not lines are in `practice/selenium.key.md`.

### Q-selenium-01
objective: TASK-1 · chapter: 10 · level: K3
stem: Task 1 submits the form and must read the confirmation message. For Selenium to interact with the element with id message, what must be true of it?
a) It must be present on the page, even if it is hidden b) It must be enabled, whether or not it is displayed c) It must be both present and displayed on the page d) It must be displayed, after a click has given it focus
basis: KB#2092

### Q-selenium-02
objective: TASK-2 · chapter: 10 · level: K3
stem: Task 2 must choose the option of the dropdown named my-select by the text it shows on screen, "Two". Which code does it?
a) Select(driver.find_element(By.NAME, "my-select")).select_by_value("2") b) Select(driver.find_element(By.NAME, "my-select")).select_by_visible_text("Two") c) Select(driver.find_element(By.NAME, "my-select")).select_by_index(2) d) Select(driver.find_element(By.NAME, "my-select")).select_by_visible_text("2")
basis: KB#2077

### Q-selenium-03
objective: TASK-3 · chapter: 10 · level: K2
stem: Task 3 uses an explicit wait of 2 seconds for an element that does not exist. Which exception does the run report?
a) TimeoutException, raised when an explicit wait runs out b) NoSuchElementException, raised when an implicit wait runs out c) InvalidSelectorException, raised when a locator in a wait has a wrong syntax d) ElementNotInteractableException, raised when a found element cannot be used
basis: concept: §task-3

### Q-selenium-04
objective: SEL-IMPLICIT · chapter: 4 · level: K1
stem: What is the default value of the implicit wait?
a) 0.5 seconds, the poll interval of an explicit wait b) 30 seconds, the default script timeout c) 300 seconds, the default page load timeout d) 0 seconds, so the element search does not wait
basis: KB#380

### Q-selenium-05
objective: SEL-MIX · chapter: 4 · level: K2
stem: A suite sets implicitly_wait(10) once and also uses WebDriverWait(driver, 5) in many tests. Some waits last longer than anyone set. What does the Selenium documentation say about mixing the two?
a) Mixing the two waits can cause unpredictable wait times b) An explicit wait polls a condition until its timeout c) The implicit wait applies to every element search of the session d) The Wait class by default waits for the element to exist
basis: KB#382

### Q-selenium-06
type: not-stem
objective: SEL-LOCATORS · chapter: 4 · level: K1
stem: Which of these is NOT one of the locator strategies Selenium supports?
a) tag name b) link text c) visible text d) partial link text
basis: KB#390

### Q-selenium-07
objective: SEL-RELATIVE · chapter: 4 · level: K3
stem: A field has no id, but it sits within 20 px of a button whose id is save, in no fixed direction. Which relative locator finds it?
a) locate_with(By.TAG_NAME, "input").above({By.ID: "save"}) b) locate_with(By.TAG_NAME, "input").to_left_of({By.ID: "save"}) c) locate_with(By.TAG_NAME, "input").near({By.ID: "save"}) d) locate_with(By.TAG_NAME, "input").below({By.ID: "save"})
basis: KB#392

### Q-selenium-08
objective: SEL-MANAGER · chapter: 2 · level: K2
stem: A tester starts webdriver.Chrome() with no driver installed on the PATH. What happens?
a) Selenium Grid in Hub and Node mode sends the session to a node b) Selenium Manager fetches a matching driver and the session starts c) A Service object passes the driver path and log options on d) ChromeOptions passes browser arguments and capabilities on
basis: KB#356

### Q-selenium-09
objective: SEL-STATS · chapter: 2 · level: K2
stem: A bank bans software that sends usage statistics. Which setting stops Selenium Manager from sending them?
a) The Chrome argument --headless=new, which also silences the network b) The option enable_bidi set to True, which routes traffic through the browser c) The driver cache folder set to ~/.cache/selenium d) The environment variable SE_AVOID_STATS set to true
basis: KB#368

### Q-selenium-10
objective: SEL-GRID · chapter: 4 · level: K3
stem: A team starts a Selenium Grid in Standalone mode on the build machine and wants a test on the same machine to use it. At which address does the Grid listen by default?
a) http://localhost:4444, the address that tests connect to b) http://localhost:4444/ui, the Grid web interface c) http://localhost:4444/status, the Grid status endpoint d) http://localhost:4444/graphql, the Grid GraphQL endpoint
basis: KB#394
