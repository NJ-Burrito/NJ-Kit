# Selenium practice bank: key

One line per question: question id, key letter, one-line reason; `why-not:` lines below it name what each wrong option confuses.

Q-selenium-01: c -- an element must be both present and displayed on the page for Selenium to interact with it
  why-not: a = present is not enough, a hidden element cannot be interacted with; b = enabled is not the condition, the element must be present and displayed; d = a click that gives focus is not a condition
Q-selenium-02: b -- the Select helper class chooses an option by its visible text with select_by_visible_text and the text Two
  why-not: a = select_by_value matches the value attribute, which is 2, but the task asks for the shown text; c = select_by_index takes a position, not the shown text; d = the shown text is Two, 2 is the value
Q-selenium-03: a -- the explicit wait polls until its timeout, then raises a TimeoutException, and the failed test makes pytest exit with 1
  why-not: b = NoSuchElementException is what a find_element call raises when it finds nothing after any implicit wait; c = the locator is valid, only the element is missing; d = not interactable is an element that was found but cannot be used
Q-selenium-04: d -- the implicit wait default is 0
  why-not: a = half a second is how often an explicit wait polls; b = 30 seconds is the script timeout; c = 300 seconds is the page load timeout
Q-selenium-05: a -- the docs warn that mixing implicit and explicit waits can cause unpredictable wait times
  why-not: b, c and d = true statements about the explicit wait, the implicit wait and the Wait class, but none of them is the warning about mixing
Q-selenium-06: c -- visible text is not a locator strategy; the strategies are class name, CSS selector, id, link text, name, partial link text, tag name and XPath
  why-not: a = tag name is a strategy; b = link text is a strategy; d = partial link text is a strategy
Q-selenium-07: c -- near matches elements at most 50 px away from the reference in any direction, and 20 px is within it
  why-not: a, b and d = each fixes one direction, and the field has no fixed direction relative to the button
Q-selenium-08: b -- Selenium Manager is a fallback that acts only when no driver is provided, and it fetches one
  why-not: a = a Grid is used only when a remote URL is given; c = a Service object passes settings, it does not find a driver; d = ChromeOptions passes arguments, it does not find a driver
Q-selenium-09: d -- SE_AVOID_STATS set to true disables the anonymised usage statistics
  why-not: a = that argument makes Chrome headless and has nothing to do with statistics; b = that option enables the BiDi protocol; c = the cache folder is where drivers are stored
Q-selenium-10: a -- Standalone mode listens on http://localhost:4444 by default, and tests connect to that address
  why-not: b = /ui is the page for people to watch sessions; c = /status reports the state of the Grid; d = /graphql answers queries about the Grid
