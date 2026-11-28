import math

def volume(a, b, h):
    S1 = (math.sqrt(3) / 4) * a**2
    S2 = (math.sqrt(3) / 4) * b**2

    V = (h / 3) * (S1 + S2 + math.sqrt(S1 * S2))
    return V

def surface_area(a, b, h):
    S1 = (math.sqrt(3) / 4) * a**2
    S2 = (math.sqrt(3) / 4) * b**2

    l = math.sqrt(h**2 + ((a - b) * math.sqrt(3) / 6)**2)

    Sb = (3 * (a + b) * l) / 2

    S = S1 + S2 + Sb

    return S