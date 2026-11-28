import requests 
from bs4 import BeautifulSoup
import json

with open("address.txt", "r", encoding="utf-8") as file:
    addresses = file.read().split(";")

results = {}

for address in addresses:
    address = address.strip()

    if not address:
        continue

    try:
        response = requests.get(address, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        headings = {}
        for i in range(1, 7):
            tag = f"h{i}"
            headings[tag] = len(soup.find_all(tag))
        results[address] = headings
    except requests.RequestException as error:
        results[address] = {"error": str(error)}
with open("result.json", "w", encoding="utf-8") as file:
    json.dump(results, file, ensure_ascii=False, indent=4)
print("Підрахунок завершено! Результати записано у result.json")
