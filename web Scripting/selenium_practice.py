from selenium import webdriver #Well actual webdriver to access that particular website
from selenium.webdriver.common.by import By #Used in finding elements
from selenium.webdriver.common.keys import Keys  #Uses actual key inputs as on the webpage
import time
browser=webdriver.Chrome()
# browser.get("https://google.com")
# browser.refresh()
# browser.back()
# browser.forward()
# browser.quit()

browser.get("https://autbor.com/example3.html")

# info=browser.find_elements(By.CSS_SELECTOR, 'p[class="slogan"]') #CSS selection here
# link_elem=browser.find_element(By.LINK_TEXT, "This text is a link") #Clicks on a link based on its text
# link_elem.click()

username=browser.find_element(By.ID, "login_user")
username.send_keys("I am the sayian lord KING VEGETA")
password=browser.find_element(By.ID, "login_pass")
password.send_keys("TUNTUNSAHUR") #Sends text to well the input box

password.submit() #Works like clicking the submit button on a form

html_page=browser.find_element(By.TAG_NAME, "html") #Getting access to the whole page
html_page.send_keys(Keys.END) #Jumps to the bottom of the page
time.sleep(2.5)
html_page.send_keys(Keys.HOME) #Jumps to the top of the page

#The combination above is useful, such that as you scroll new info gets revealed
