from bs4 import BeautifulSoup
import requests

list_of_dictionaries_info=[]

#Use the requests model to extract the content of the page
URL = f"https://www.scrapethissite.com/pages/forms/?page_num=1"



#Use bs4 to create a soup

#Requests get one page
#The URL changes

limit=4
combined=[]
for scrape in range(2, limit+1):
    request = requests.get(URL)
    request.raise_for_status()
    soup = BeautifulSoup(request.text, "html.parser")
    max_number = soup.select("li a")
    limit = int(max_number[-2].text.strip())

    row = soup.select(".team")
    print(len(row),"is tihs")

    for i in range(len(row)-1):
        stripped = row[i].get_text(" ", strip=True)
        combined = stripped.split(" ")
        new_list = [combined[0] + " " + combined[1]]
        combined = combined[2:]
        combined = new_list + combined
        if len(combined) != 9:
            combined.insert(4, " ")
        else:
            combined[4] = int(combined[4])
        team= {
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
        print(team)
    URL=f"https://www.scrapethissite.com/pages/forms/?page_num={scrape}"

print(combined)
print(len(combined))



