from bs4 import BeautifulSoup
import requests

URL="https://www.scrapethissite.com/pages/forms/?page_num=11"
list_of_dictionaries_info=[]

#Use the requests model to extract the content of the page
request = requests.get(URL)
request.raise_for_status()


#Use bs4 to create a soup
soup=BeautifulSoup(request.text, "html.parser")

row=soup.select_one(".team")
stripped=row.get_text(" ", strip=True)
combined=stripped.split(" ")
new_list=[combined[0]+" "+combined[1]]
combined=combined[2:]
combined=new_list+combined
if len(combined)!=9:
    combined.insert(4," ")
else:
    combined[4]=int(combined[4])

combined=[
    {
    "name": combined[0],
    "year": combined[1],
    "Wins": float(combined[2]),
    "Losses": float(combined[3]),
    "OT Losses": (combined[4]),
    "Win %": float(combined[5]),
    "Goals For": int(combined[6]),
    "Goals Against": int(combined[7]),
    "+/-": int(combined[8]),
    }
]
print(combined)
# for element in final_list:
#     print(element)

#Find the css selectors that define the table rows

#Now use a loop to extract all of that information per page

    #Store in a list of dictionaries

    #Change URL with the loop as you do so

    #End loop if URL matches with a certain format at its last page



