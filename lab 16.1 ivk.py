import matplotlib.pyplot as plt

cities: dict[str, int] = {}
population = []

with open("cities.txt", "r", encoding="utf-8") as file:
    for line in file:
        city, people = line.strip().split(":")
        cities[city.strip()] = int(people.strip())

plt.barh(list(cities.keys()), list(cities.values()), color="skyblue")

plt.title("Населення міст")
plt.xlabel("Кількість населення")
plt.ylabel("Міста")

plt.tight_layout()
plt.show()