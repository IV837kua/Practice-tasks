import json

students = []

n = int(input("Введіть кількість студентів: "))

for i in range(n):
    surname = input(f"Введіть прізвище {i + 1}-го студента: ")
    grades = list(map(float, input("Введіть оцінки через пробіл: ").split()))
    grade = sum(grades) / len(grades)

    students.append({
        "surname": surname,
        "grade": grade
    })

with open("students.json", "w", encoding="utf-8") as file:
    json.dump(students, file, ensure_ascii=False, indent=4)

print("\nДані успішно збережено у файл students.json")

with open("students.json", "r", encoding="utf-8") as file:
    students = json.load(file)

students.sort(key=lambda x: x["grade"], reverse=True)
count = int(len(students) * 0.4)
if len(students) > 0:
    count = max(1, count)
print("\nСтуденти, які можуть претендувати на стипендію:")
print("-----------------------------------------------")
for student in students[:count]:
    print(f"{student['surname']} — {student['grade']} балів")