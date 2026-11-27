import math
xA = float(input("Введіть xA: "))
yA = float(input("Введіть yA: "))
xB = float(input("Введіть xB: "))
yB = float(input("Введіть yB: "))
xC = float(input("Введіть xC: "))
yC = float(input("Введіть yC: "))
dA = math.sqrt(xA**2 + yA**2)
dB = math.sqrt(xB**2 + yB**2)
dC = math.sqrt(xC**2 + yC**2)
if dA <= dB and dA <= dC:
    print("Точка A найближча до початку координат")
elif dB <= dA and dB <= dC:
    print("Точка B найближча до початку координат")
else:
    print("Точка C найближча до початку координат")
