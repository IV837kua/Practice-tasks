sites = {}
descriptions = {}
n = int(input("Введіть кількість сайтів: "))
for i in range(1, n + 1):
    sites[i] = input(f"Введіть адресу {i}-го сайту: ")
    descriptions[i] = input(f"Введіть опис {i}-го сайту: ")
print("Список сайтів:")
for i in range(1, n + 1):
    print(sites[i], "–", descriptions[i])
