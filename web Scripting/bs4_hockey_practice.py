from bs4 import BeautifulSoup
import requests

URL="https://www.scrapethissite.com/pages/forms/?page_num=1"
list_of_dictionaries_info=[]

#Use the requests model to extract the content of the page
request = requests.get(URL)
request.raise_for_status()


#Use bs4 to create a soup
soup=BeautifulSoup(request.text, "html.parser")

name=soup.select(".name")
year=soup.select(".year")
wins=soup.select(".wins")
losses=soup.select(".losses")
ot_losses=soup.select(".ot-losses")
wins_percentage=soup.select('.pct')
goals_for=soup.select('.gf')
goals_against=soup.select('.ga')
plus_minus=soup.select('.diff')

for n,y,w,l,ot_l,wp,gf,ga,pm in zip(name, year,wins,losses,ot_losses,wins_percentage,goals_for,goals_against,plus_minus):
    team_name=n.text.strip()
    team_year=y.text.strip()
    team_wins=w.text.strip()
    team_losses=l.text.strip()
    if ot_l.text.isspace(): #If it has only spaces inside of it
        team_ot_losses="None"
    else:
        team_ot_losses=ot_l.text.strip()
    print(team_ot_losses)


    team_wins_percentage=wp.text.strip()
    team_goals_for=gf.text.strip()
    team_goals_against=ga.text.strip()
    team_plus_minus=pm.text.strip()
