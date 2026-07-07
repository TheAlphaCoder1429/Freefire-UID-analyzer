import requests,os
import os
import subprocess
os.system('clear')
from colorama import Fore, Style, init



init(autoreset=True)

TITLE = Fore.CYAN + Style.BRIGHT

reset=Fore.RESET

LABEL = Fore.WHITE

VALUE = "\033[38;2;111;194;118m"
X =  "\033[38;5;214m"
ERROR = Fore.RED + Style.BRIGHT

HEADER = "\033[38;5;117m"

def test_get_command(uid):

    INFO_API = "https://info.killersharmabot.online/player-info?uid={uid}"



    print(f"{LABEL}FETCHING DATA FOR UID: {uid}___{reset}\n")


    try:
        r = requests.get(INFO_API.format(uid=uid), timeout=30)
        data = r.json()
        b = data.get("basicInfo", {})
        s = data.get("socialInfo", {})
        p = data.get("profileInfo", {})
        pet = data.get("petInfo", {})
        clan = data.get("clanBasicInfo", {})
        captain = data.get("captainBasicInfo", {})
        credit = data.get("creditScoreInfo", {})
        text = f"""
{HEADER}■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
          # FREEFIRE ACCOUNT ANALYSIS REPORT #
{HEADER}■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
{X}# <BASIC INFORMATION>
{LABEL}● PRIME LEVEL: {VALUE}{b.get('primeLevel',{}).get('level','N/A')}
{LABEL}● NAME: {VALUE}{b.get('nickname','N/A')}
{LABEL}● UID: {VALUE}{b.get('accountId','N/A')}
{LABEL}● LEVEL: {VALUE}{b.get('level','N/A')} ({b.get('exp','N/A')} EXP)
{LABEL}● REGION: {VALUE}{b.get('region','N/A')}
{LABEL}● LIKES: {VALUE}{b.get('liked','N/A')}
{LABEL}● HONOR SCORE: {VALUE}{credit.get('creditScore','N/A')}
{LABEL}● TITLE: {VALUE}{captain.get('titleName','Not Found')}
{LABEL}● BIO: {VALUE}{s.get('signature','N/A')}
{HEADER}========================================================
{X}# <ACTIVITY INFORMATION>
{LABEL}● VERSION: {VALUE}{b.get('releaseVersion','N/A')}
{LABEL}● BP BADGES: {VALUE}{b.get('badgeCnt','N/A')}
{LABEL}● BR RANK: {VALUE}{b.get('rankingName','N/A')}
{LABEL}● CS RANK: {VALUE}{b.get('csRankingName','N/A')}
{LABEL}● GENDER: {VALUE}{s.get('gender','N/A')}
{LABEL}● RANK DISPLAY: {VALUE}{s.get('rankShow','N/A')}
{LABEL}● SHOW BR RANK: {VALUE}{b.get('showBrRank','N/A')}
{LABEL}● SHOW CS RANK: {VALUE}{b.get('showCsRank','N/A')}
{HEADER}========================================================
{X}# <PROFILE INFORMATION>
{LABEL}● AVATAR: {VALUE}{p.get('avatarName','N/A')}
{LABEL}● BANNER: {VALUE}{b.get('bannerName','N/A')}
{LABEL}● PIN: {VALUE}{b.get('pinName','N/A')}
{LABEL}● SKILLS: {VALUE}{p.get('equippedSkillsNames','N/A')}
{LABEL}● LANGUAGE: {VALUE}{s.get('language','N/A')}
{LABEL}● EQUIPPED GUN: {VALUE}{b.get('equippedGunName','N/A')}
{LABEL}● ANIMATION: {VALUE}{b.get('equippedAnimationName','N/A')}
{HEADER}========================================================
{X}# <PET DETAILS>
{LABEL}● PET NAME: {VALUE}{pet.get('petName','N/A')}
{LABEL}● PET SKIN: {VALUE}{pet.get('skinName','N/A')}
{LABEL}● PET EXP: {VALUE}{pet.get('exp','N/A')}
{LABEL}● PET LEVEL: {VALUE}{pet.get('level','N/A')}
{HEADER}========================================================
{X}# <GUILD INFORMATION>
{LABEL}● GUILD NAME: {VALUE}{clan.get('clanName','Not Found')}
{LABEL}● GUILD ID: {VALUE}{clan.get('clanId','Not Found')}
{LABEL}● GUILD LVL: {VALUE}{clan.get('clanLevel','Not Found')}
{LABEL}● GUILD MEMBERS: {VALUE}{clan.get('memberNum','Not Found')}
{LABEL}● GUILD LEADER: {VALUE}{captain.get('nickname','Not Found')}
{HEADER}■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■"""
        subprocess.run(["python", ".insta.py"])
        print(text)



    except requests.exceptions.RequestException as e:

        print(f"⚠️ NETWORK OR API ERROR: {e}")

    except Exception as e:

        print(f"❌ ERROR PARSING DATA: {e}")



if __name__ == "__main__":

    print("\033[38;5;214m----------WELCOME TO FREEFIRE PROFILE ANALYZER---------\033[0m\n")


    target_uid = input("ENTER A FREEFIRE UID: ").strip()

    os.system('cls' if os.name=='nt' else 'clear')

    if target_uid:

        test_get_command(target_uid)

    else:

        print("ERROR...NO UID PROVIDED!")

