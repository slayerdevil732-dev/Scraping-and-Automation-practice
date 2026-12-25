from bs4 import BeautifulSoup
import requests

URL="https://www.scrapethissite.com/pages/forms/?page_num=1"
list_of_dictionaries_info=[]

#Use the requests model to extract the content of the page


#Use bs4 to create a soup
max_response=requests.get(URL)
soup_max=BeautifulSoup(max_response.text, "html.parser")
max_limit = int(soup_max.select("li a")[-2].text.strip())


for i in range(2,max_limit+1):
    request = requests.get(URL)
    request.raise_for_status()
    soup = BeautifulSoup(request.text, "html.parser")

    name = soup.select(".name")
    year = soup.select(".year")
    wins = soup.select(".wins")
    losses = soup.select(".losses")
    ot_losses = soup.select(".ot-losses")
    wins_percentage = soup.select('.pct')
    goals_for = soup.select('.gf')
    goals_against = soup.select('.ga')
    plus_minus = soup.select('.diff')


    for n,y,w,l,ot_l,wp,gf,ga,pm in zip(name, year,wins,losses,ot_losses,wins_percentage,goals_for,goals_against,plus_minus):
            team_name=n.text.strip()
            team_year=int(y.text.strip())
            team_wins=int(w.text.strip())
            team_losses=int(l.text.strip())
            if ot_l.text.isspace(): #If it has only spaces inside of it
                team_ot_losses="None"
            else:
                team_ot_losses=int(ot_l.text.strip())


            team_wins_percentage=float(wp.text.strip())
            team_goals_for=int(gf.text.strip())
            team_goals_against=int(ga.text.strip())
            team_plus_minus=int(pm.text.strip())
            list_of_dictionaries_info.append({
                "name": team_name,
                "year": team_year,
                "wins": team_wins,
                "losses": team_losses,
                "ot_losses": team_ot_losses,
                "wins_percentage(%)": team_wins_percentage,
                "goals_for": team_goals_for,
                "goals_against": team_goals_against,
                "plus_minus": team_plus_minus,
            }
            )
    print(list_of_dictionaries_info)
    URL=f"https://www.scrapethissite.com/pages/forms/?page_num={i}"
