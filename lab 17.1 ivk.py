import json

Series = []

with open("mas.txt", "r") as file:
    for line in file:
        numbers = list(map(int, line.split()))
        Series.extend(numbers)

Series = list(dict.fromkeys(Series))

with open("result17.json", "w") as file:
    json.dump(Series, file, indent=4, ensure_ascii=False)

print("Масив після видалення повторів:")
print(Series)
print("Результат збережено у файлі result17.json")