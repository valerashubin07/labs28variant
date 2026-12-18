import math

def f(x):
    if x < -5:
        return -((x + 5) ** 2) - 3
    elif -5 <= x < -2:
        return math.sqrt(max(0.0, 2.25 - (x + 3.5) ** 2))
    elif -2 <= x < 1:
        return -math.sqrt(max(0.0, 4 - (x + 1) ** 2))
    elif 1 <= x < 8:
        return math.log2(x) - 1
    else:
        return -2 * x + 18

xb = float(input("Введите Xbeg: "))
xe = float(input("Введите Xend: "))
dx = float(input("Введите Dx: "))

print("+----------+----------+")
print("|    X     |    Y     |")
print("+----------+----------+")
xt = xb
while xt <= xe + 1e-9:
    print(f"| {xt:8.2f} | {f(xt):8.3f} |")
    xt += dx
print("+----------+----------+")
