from bs4 import BeautifulSoup
import requests

URL="https://www.scrapethissite.com/pages/forms/?page_num=1"
list_of_dictionaries_info=[]

#Use the requests model to extract the content of the page
request = requests.get(URL)
request.raise_for_status()


#Use bs4 to create a soup
soup=BeautifulSoup(request.text, "html.parser")
print(soup.prettify())

#Find the css selectors that define the table rows

#Now use a loop to extract all of that information per page

    #Store in a list of dictionaries

    #Change URL with the loop as you do so

    #End loop if URL matches with a certain format at its last page



