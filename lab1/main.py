import math

a = float(input("Введите угол a (в радианах): "))
sin_a = math.sin(a)
cos_a = math.cos(a)

if abs(sin_a) < 1e-12 or abs(cos_a) < 1e-12:
    print("Ошибка: деление на ноль (sin(a) = 0 или cos(a) = 0).")
else:
    tg_a = math.tan(a)
    ctg_a = cos_a / sin_a
    denom = cos_a**2 - ctg_a**2
    if abs(denom) < 1e-12:
        print("Ошибка: знаменатель первой формулы равен нулю.")
    else:
        z1 = (sin_a**2 - tg_a**2) / denom
        z2 = tg_a**6
        print(f"a  = {a:.4f}")
        print(f"z1 = {z1:.6f}")
        print(f"z2 = {z2:.6f}")
