countries = {}
with open("America.txt", "r", encoding="utf-8") as file:
    for line in file:
        country, population = line.strip().split("=")
        countries[country.strip()] = int(population.strip())
        max_country = max(countries, key=countries.get)
print("Країна з найбільшим населенням:")
print(max_country, "-", countries[max_country], "осіб")
sorted_countries = sorted(
    countries.items(),
    key=lambda item: item[1],
    reverse=True
)
with open("sorted.txt", "w", encoding="utf-8") as file:
    for country, population in sorted_countries:
        file.write(f"{country} = {population}\n")
print("Дані записано у файл sorted.txt")
