import math
x = float(input("Введіть x"))
y = float(input("Введіть y"))
U = x * math.log10(y) + 1 / (x ** 2 + y ** 2 + 0.3) - math.exp(6*x - y)
print("Значення U = ", U)

 