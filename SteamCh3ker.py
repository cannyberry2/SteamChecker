import os
import requests
from colorama import Fore, init

init(autoreset=True)

HEADERS = {"User-Agent": "Mozilla/5.0"}

def clear():
    os.system("clear")

def banner():
    print(Fore.CYAN + """
╔══════════════════════════════════╗
║        STEAM CHECKER v1.2        ║
║      Username + Email Mode       ║
╚══════════════════════════════════╝
""")

# ---------------- USERNAME CHECK ----------------
def check_username(name):
    urls = [
        f"https://steamcommunity.com/id/{name}",
        f"https://steamcommunity.com/profiles/{name}"
    ]

    for url in urls:
        try:
            r = requests.get(url, headers=HEADERS, timeout=10)

            if r.status_code == 200 and "The specified profile could not be found" not in r.text:
                return True
        except:
            pass

    return False


# ---------------- EMAIL CHECK ----------------
def check_email(email):

    # Steam reset request endpoint
    url = "https://help.steampowered.com/en/wizard/HelpWithLoginInfo"

    session = requests.Session()

    try:
        r = session.post(url, data={"accountname": email}, headers=HEADERS, timeout=10)

        text = r.text.lower()

        # Steam responses vary, so we check for patterns
        if "email" in text and ("send" in text or "verification" in text or "code" in text):
            return True

        if "could not find" in text or "no account" in text:
            return False

    except:
        pass

    return None


# ---------------- MENU ----------------
def main():

    while True:
        clear()
        banner()

        print("1 → Check by username / SteamID")
        print("2 → Check by email")
        print("3 → Exit\n")

        choice = input(Fore.YELLOW + "Select option: ").strip()

        if choice == "1":
            target = input("\nEnter username or SteamID: ").strip()
            print(Fore.CYAN + "\nChecking...\n")

            if check_username(target):
                print(Fore.GREEN + "✔ ACCOUNT EXISTS")
            else:
                print(Fore.RED + "✘ ACCOUNT NOT FOUND")

            input("\nPress ENTER...")

        elif choice == "2":
            email = input("\nEnter email: ").strip()
            print(Fore.CYAN + "\nChecking email...\n")

            result = check_email(email)

            if result is True:
                print(Fore.GREEN + "✔ EMAIL LIKELY REGISTERED ON STEAM")
            elif result is False:
                print(Fore.RED + "✘ EMAIL NOT FOUND ON STEAM")
            else:
                print(Fore.YELLOW + "? Could not determine")

            input("\nPress ENTER...")

        elif choice == "3":
            break

        else:
            input("Invalid choice. Press ENTER...")


if __name__ == "__main__":
    main()