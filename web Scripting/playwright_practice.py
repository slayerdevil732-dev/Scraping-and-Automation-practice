from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser=playwright.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://autbor.com/example3.html")
    print(page.title())
    browser.close()

#If you want to check this out step by step

playwright=sync_playwright().start() #starts  playwright

browser=playwright.chromium.launch(headless=False, slow_mo=50) #Takes 50 ms between its execution
page=browser.new_page() #Tab created in the browser now
page.goto("https://autbor.com/example3.html")
print(page.title())
browser.close()
playwright.stop() #Stops playwright

#The with, makes it a bit easier in starting up since you don't have to call the start() and stop() methods
#For debugging sake tho, this is better


#NOTES
"""
page.go_back()-->Clicks the Back button
page.go_forward()-->Clicks the Forward button
page.reload()-->Clicks the Refresh/Reload button
page.close()-->Clicks the Close Window button


"""

"""
PLAYWRIGHT: WAITING, CHECKING AND READING ELEMENTS

Auto-waiting
- Actions on a locator (.click(), .inner_text(), ...) wait for the element
  to appear, up to 30 seconds by default, then raise TimeoutError.
- Great for slow JavaScript pages, but a typo in a selector means a 30s wait.
- Shorten it: .click(timeout=3000)  or  page.set_default_timeout(5000)  (milliseconds)

Instant checks (no waiting)
- page.locator(sel).is_visible()  -> True/False right now
- page.query_selector(sel)        -> the element, or None if it isn't there right now
- Handy for testing selectors. But on slow pages they can say False just
  because the element hasn't loaded YET.

When to check vs. just act
- Required elements: don't check, just use them (auto-wait handles it).
  If they might fail, wrap in try/except TimeoutError.
- Optional elements (Next button on the last page, cookie banner): wait for the
  main content first, THEN check with is_visible().

Waiting for content
- page.locator(sel).first.wait_for() only proves THAT element has appeared,
  not that the whole page has finished loading.
- More certainty: wait for the last thing that loads, or
  page.wait_for_load_state("networkidle"), or an expected count.
- Rule of thumb: wait for the specific thing you're about to use.

Locators can match many elements
- quotes = page.locator(".quote")
- quotes.count(), quotes.first, quotes.nth(2), quotes.all() (to loop over them)

Reading elements
- .inner_text()          visible text, as shown on screen (like bs4's get_text())
- .text_content()        all text, including CSS-hidden text
- .inner_html()          the HTML inside the element
- .get_attribute("href") one attribute's value (links, image src)
"""

#FINDING ELEMENTS ON A PAGE
"""
PLAYWRIGHT LOCATORS (each returns a Locator object)

page.get_by_role(role, name=label)
    Elements by their role (button, link, heading, textbox...) and, optionally,
    their label.             e.g. page.get_by_role("button", name="Log in")

page.get_by_text(text)
    Elements whose visible text contains this text.
                             e.g. page.get_by_text("Next")

page.get_by_label(label)
    Form fields linked to a <label> with this text.
                             e.g. page.get_by_label("Email")

page.get_by_placeholder(text)
    <input> / <textarea> elements whose placeholder matches this text.
                             e.g. page.get_by_placeholder("Search")

page.get_by_alt_text(text)
    <img> elements whose alt text matches.
                             e.g. page.get_by_alt_text("Company logo")

page.locator(selector)
    Elements matching a CSS or XPath selector.
                             e.g. page.locator("div.quote > span.text")

Tip: the get_by_... locators find elements the way a USER sees them (text, labels),
so they keep working when class names change. Use page.locator() when you need
precise structure, like scraping repeated items.
"""

#LOCATOR METHODS
"""
PLAYWRIGHT LOCATOR METHODS

Choosing from the matches
    count()        -> how many elements matched (int)
    nth(index)     -> the element at that index (0 = first): nth(3) is the 4th
    first          -> the first match (same as nth(0))     no brackets: it's a property
    last           -> the last match  (5 matches: same as nth(4))
    all()          -> list of Locators, one per match, for looping:
                      for q in page.locator(".quote").all(): print(q.inner_text())

Reading
    inner_text()          -> the visible text,  <b>hello</b>  ->  'hello'
    inner_html()          -> the HTML INSIDE the element, tags included
                             (for a <p> containing <b>hello</b>  ->  '<b>hello</b>')
    get_attribute(name)   -> one attribute's value
                             <a href="https://nostarch.com">  ->  get_attribute("href")

Acting
    click()               -> clicks it (links, buttons, checkboxes)

Checking state (instant True/False)
    is_visible()   -> visible on the page right now?
    is_enabled()   -> can this input/button be used (not greyed out)?
    is_checked()   -> is this checkbox / radio button ticked?

Position
    bounding_box() -> {'x':..., 'y':..., 'width':..., 'height':...}
                      top-left corner position + size on the page
"""

with sync_playwright() as playwright:
    browser=playwright.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://autbor.com/example3.html")
    paragraphs=page.locator("p") #This particular locator uses CSS selectors or XPaths
    print(paragraphs.first.inner_text()) #Gets the text in the first paragraph tag
    print(paragraphs.nth(2).inner_text()) #Gets the third p element, first starts from 0

    for paragraph in paragraphs.all():
        print(paragraph.inner_text())

#Clicking elements

playwright=sync_playwright().start()
browser=playwright.chromium.launch(headless=False, slow_mo=100)
page=browser.new_page()
page.goto("https://autbor.com/example3.html")
page.click('input[type=checkbox]')
checkbox=page.get_by_role('checkbox')
checkbox.check() #Checks the checkbox
checkbox.uncheck() #Unchecks the checkbox
checkbox.set_checked(True) #Checks
checkbox.set_checked(False) #Unchecks

#Sedning info to a form
page.locator('#login_user').fill('DEVILSLAYERRRR')
page.locator('#login_pass').fill('dasasas')
page.locator('input[type=submit]').click() #You gotta click on the submit button before it gets sent, not like selenium which has the submit method doing that for you irrespective of the element the info is typed in
#clear method erases current text inside the field

#SENDING KEYS
page.locator('html').press("End")
page.locator('html').press("Home")
browser.close()
playwright.stop()



