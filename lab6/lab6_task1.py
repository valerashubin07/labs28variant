import math
import os

base = os.path.dirname(os.path.abspath(__file__))
in_path = os.path.join(base, "lab1_in.txt")
out_path = os.path.join(base, "lab1_out.txt")

with open(in_path, "w", encoding="utf-8") as f:
    f.write("# a (в радианах)\n#----------------\n")
    for val in [0.3, 0.5, 0.785398, 1.0, 1.2]:
        f.write(f"{val}\n")

with open(in_path, "r", encoding="utf-8") as fi, \
     open(out_path, "w", encoding="utf-8") as fo:
    fi.readline()
    fi.readline()
    fo.write("+----------+------------+------------+\n")
    fo.write("|    a     |     z1     |     z2     |\n")
    fo.write("+----------+------------+------------+\n")
    for line in fi:
        if not line.strip():
            continue
        a = float(line.strip())
        sin_a = math.sin(a)
        cos_a = math.cos(a)
        if abs(sin_a) < 1e-12 or abs(cos_a) < 1e-12:
            fo.write(f"| {a:8.4f} |   Ошибка ОДЗ (деление на 0)   |\n")
            continue
        tg_a = math.tan(a)
        ctg_a = cos_a / sin_a
        denom = cos_a**2 - ctg_a**2
        if abs(denom) < 1e-12:
            fo.write(f"| {a:8.4f} |   Ошибка (знаменатель = 0)  |\n")
            continue
        z1 = (sin_a**2 - tg_a**2) / denom
        z2 = tg_a**6
        fo.write(f"| {a:8.4f} | {z1:10.6f} | {z2:10.6f} |\n")
    fo.write("+----------+------------+------------+\n")

print("Lab6 Task1 готово -> lab1_out.txt")
