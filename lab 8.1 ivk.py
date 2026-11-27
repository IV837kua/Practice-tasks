import random 
a = int(input("Введіть a: "))
b = int(input("Введіть b: "))
A = [[random.randint(a, b) for j in range(5)] for i in range(4)]
print("Масив A:")
for row in A:
    print(row)
B = [[], []]
for i in range(4):
    for j in range(5):
        if i < 2:
            B[0].append(A[i][j])
        else:
            B[1].append(A[i][j])
print("Масив B:")
for row in B:
    print(row)
    C = []
for j in range(10):
    suma = B[0][j] + B[1][j]
    C.append(suma)
print("Масив C (суми стовпчиків B):")
print(C)
