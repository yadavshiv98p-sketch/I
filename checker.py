
import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime

URL = "https://psc.gov.np/"

KEYWORDS = [
    "Health Assistant",
    "HA",
    "ANM",
    "Staff Nurse"
]

def load_old():
    try:
        with open("vacancies.json", "r") as f:
            return json.load(f)
    except:
        return []

def save_new(data):
    with open("vacancies.json", "w") as f:
        json.dump(data, f, indent=2)

def check_vacancies():
    response = requests.get(URL, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    text = soup.get_text()

    found = []

    for line in text.split("\n"):
        for key in KEYWORDS:
            if key.lower() in line.lower():
                clean = line.strip()

                if clean and clean not in found:
                    found.append(clean)

    return found

old_data = load_old()
new_data = check_vacancies()

new_items = [x for x in new_data if x not in old_data]

print("\n=== HA Vacancy Checker ===")
print("Time:", datetime.now())

if new_items:
    print("\nNEW VACANCIES FOUND:\n")

    for item in new_items:
        print("-", item)

    save_new(new_data)

else:
    print("\nNo new vacancies today.")
