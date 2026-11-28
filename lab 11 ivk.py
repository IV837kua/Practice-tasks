import csv

with open("paper.txt", "r", encoding="utf-8") as file:
    text = file.read().lower()

word = input("Введіть слово: ").lower()

frequency = {}

for letter in word:
    if letter.isalpha():
        frequency[letter] = word.count(letter)

with open("frequency.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Літера", "Частота"])

    for letter, count in frequency.items():
        writer.writerow([letter, count])

print("Таблицю частот записано у файл frequency.csv")