import pyramid
a = float(input("Введіть сторону нижньої основи: "))
b = float(input("Введіть сторону верхньої основи: "))
h = float(input("Введіть висоту піраміди: "))

V = pyramid.volume(a, b, h)

S = pyramid.surface_area(a, b, h)

print("Об'єм зрізаної піраміди:", round(V, 2))
print("Площа повної поверхні:", round(S, 2))
