import bs4, requests,sys, webbrowser,os,time
from pathlib import Path

url='https://autbor.com/example3.html'
response = requests.get(url)
response.raise_for_status()
# print(response.content)
# print(response.text)
soup=bs4.BeautifulSoup(response.text, 'html.parser')



with open("soup_test", "w") as soup_file:
    example_soup = bs4.BeautifulSoup(response.text, 'html.parser')
    soup_file.write(example_soup.prettify())

# div > span, used when you want a span which is a direct child to the div parent

example_file=open("soup_test","r")

soup_test=bs4.BeautifulSoup(example_file.read(), 'html.parser')
authors=soup_test.select('#author') #id attribute, named author
# print(authors[0].get_text()) #gave me a list needs to access index 0 to gain access to the object methods

# p=soup_test.select('p')
# for para in p:
#     print(para.get_text())
#     print("------------------")

span=soup_test.select('span')[0]
print(span.get('id')) #Returns attribute name stored in id

# searchpypi.py - Opens several search results on pypi.org
# print('Searching...') # Display text while downloading the search results page.
# print(sys.argv)

#Project to download images off the web


#Create a folder to hold all of the images\
xkcd=Path(r"C:\Users\Kwaku Adu Ofori\Desktop\xbcd")
xkcd.mkdir( exist_ok=True)
URL=f"https://xkcd.com/"
max_number=10
min_number=0
#Use for loop to iterate through all pages
while  not URL.endswith("#") and min_number< max_number :

    time.sleep(1.5)



    try:
        response = requests.get(URL, timeout=5)
        response.raise_for_status()

    except Exception as e:
        print(f"There ws an error {e}")

        continue

    #Make the soup object
    soup = bs4.BeautifulSoup(response.text, 'html.parser')
    images = soup.select('div[id="comic"] img[src]')
    preview=soup.select('a[rel="prev"]')

    if len(images)!=0:
        #In each page use bs4 to extract the img url
        particular_image=("https:"+ images[0].get('src'))

        #Use file handling and wb, to write to a particular folder


        try:
                image_response = requests.get(particular_image)
                image_response.raise_for_status()
                                # Gives the last part of a file path
                with open(xkcd / os.path.basename(particular_image), "wb") as file:
                    for chunk in image_response.iter_content(10000):
                            file.write(chunk)
                    print(os.path.basename(particular_image) + f"added successfully")

        except Exception as e:
                print(f"There ws an error {e}")
                continue
        URL = "https://xkcd.com/" + preview[0].get('href')
        min_number += 1



