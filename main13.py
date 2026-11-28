import random
from vector import VECTOR
v1 = VECTOR("V1",
            random.randint(-10, 10),
            random.randint(-10, 10),
            random.randint(-10, 10),
            random.randint(-10, 10))
v2 = VECTOR("V2",
            random.randint(-10, 10),
            random.randint(-10, 10),
            random.randint(-10, 10),
            random.randint(-10, 10))
print("Перший вектор:")
v1.ShowName()
print("Координати:", v1.x1, v1.y1, v1.x2, v1.y2)
print("Довжина:", round(v1.GetLen(), 2))
print("\nДругий вектор:")
v2.ShowName()
print("Координати:", v2.x1, v2.y1, v2.x2, v2.y2)
print("Довжина:", round(v2.GetLen(), 2))
v3 = v1.Plus(v2)
print("\nРезультат додавання:")
v3.ShowName()
print("Координати:", v3.x1, v3.y1, v3.x2, v3.y2)
print("Довжина:", round(v3.GetLen(), 2))
if v3.x2 < 0 and v3.y2 < 0:
    print("\nВектор знаходиться у III чверті:")
    v3.ShowName()
elif v1.x2 < 0 and v1.y2 < 0:
    print("\nВектор у III чверті:")
    v1.ShowName()
elif v2.x2 < 0 and v2.y2 < 0:
    print("\nВектор у III чверті:")
    v2.ShowName()
else:
    print("\nВекторів у III чверті немає.")