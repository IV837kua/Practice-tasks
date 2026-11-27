import math
x = float(input("Введіть x: "))
if x >= 1:
    f = 7 * math.log(x) + math.log(x, 7)  + math.log10(x)
elif 1 > x > -10.3:
    f = math.sin(x) - math.cos(x + 2 + math.pi / 7)
else:
    f = 2.24 * math.exp(0.5 * x + 0.1) * 2 **(0.3 * x)
print("Значення f(x) =" , f)   
