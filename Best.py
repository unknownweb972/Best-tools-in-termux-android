
import subprocess
import os

URLS = {
    "1": ("Browser in termux", "https://www.google.com"),
    "2": ("GTA in vice city", "https://quenq.com/apps/vice-city/"),
    "3": ("Artin hub", "https://amrica1gd-byte.github.io/artin-film/"),
    "4": ("Windows XP", "https://winxp.si/")
}

def open_chrome(url):
    subprocess.run([
        "am", "start",
        "-a", "android.intent.action.VIEW",
        "-d", url,
        "-p", "com.android.chrome"
    ])

while True:
    os.system("clear")

    print("======================")
    print("      ARTIN HUB")
    print("======================")

    for key, (name, url) in URLS.items():
        print(f"{key} - {name}")

    print("0 - Exit")
    print("======================")

    choice = input("Select: ").strip()

    if choice == "0":
        break

    if choice in URLS:
        name, url = URLS[choice]
        print(f"Opening {name}...")
        open_chrome(url)
        input("Press Enter to return...")
    else:
        print("Invalid choice!")
        input("Press Enter...")
