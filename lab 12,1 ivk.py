import random

def generate_number():
    digits = ''.join(str(random.randint(0, 9)) for _ in range(7))
    year = random.randint(2000, 2022)
    return digits + "-" + str(year)

N = int(input("Введіть кількість номерів двигунів: "))

numbers = []

for i in range(N):
    number = generate_number()
    numbers.append(number)

with open("engine_numbers.txt", "w", encoding="utf-8") as file:
    for number in numbers:
        file.write(number + "\n")

unique_numbers = set(numbers)

print("\nУсі номери записано у файл engine_numbers.txt")
print("Кількість згенерованих номерів:", N)
print("Кількість унікальних номерів:", len(unique_numbers))