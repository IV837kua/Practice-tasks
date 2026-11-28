import pandas as pd
import random

numbers = [random.randint(1, 20) for _ in range(10)]

used = set()

for i in range(len(numbers)):
    if numbers[i] in used:
        numbers[i] = random.randint(-10, -1)
    used.add(numbers[i])

df = pd.DataFrame()

df[0] = numbers

df[1] = df[0] ** 2
df[2] = df[0] ** 3
df[3] = df[0] ** 4

print("Отриманий масив:")
print(df)

df.to_csv("array.csv", index=False, header=False)

print("Масив успішно збережено у файл array.csv")