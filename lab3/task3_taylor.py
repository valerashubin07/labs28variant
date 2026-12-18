xb = float(input("Введите Xbeg (>-1): "))
xe = float(input("Введите Xend (<1): "))
dx = float(input("Введите Dx: "))
eps = float(input("Введите точность Eps: "))

print("+----------+------------+------+")
print("|    X     |     Y      |  N   |")
print("+----------+------------+------+")

xt = xb
while xt <= xe + 1e-9:
    if abs(xt) >= 1:
        print(f"| {xt:8.2f} | вне ОДЗ    |   -  |")
    else:
        an = 1.0
        s = an
        n = 1
        while True:
            an = an * xt * (n + 3) / n
            s += an
            if abs(an) < eps:
                break
            n += 1
        print(f"| {xt:8.2f} | {s:10.5f} | {n:4d} |")
    xt += dx

print("+----------+------------+------+")
