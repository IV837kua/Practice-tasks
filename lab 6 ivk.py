import math
a = float(input("Введіть a: "))
b = float(input("Введіть b: "))
h = float(input("Введіть h: "))
for x in range(0 , int((b - a) / h) + 1):
    x = a + x * h
    if x != 0:
        f = (x**3 + math.log(abs(x))) / (3**x)
        print("x =", x, " f(x) =", f)
    else:
        print("При x = 0, функція не визначена")
