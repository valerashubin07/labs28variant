import os
from random import uniform

base = os.path.dirname(os.path.abspath(__file__))
in_path = os.path.join(base, "lab4_in.txt")
out_path = os.path.join(base, "lab4_out.txt")

with open(in_path, "w", encoding="utf-8") as f:
    arr = [round(uniform(-10, 10), 3) for _ in range(10)]
    f.write("4.5\n")
    f.write(" ".join(map(str, arr)) + "\n")

with open(in_path, "r", encoding="utf-8") as fi:
    y = float(fi.readline().strip())
    mas = [float(x) for x in fi.readline().split()]

prod = 1.0
has_greater = False
sum_abs_other = 0.0
for val in mas:
    if abs(val) > y:
        prod *= val
        has_greater = True
    else:
        sum_abs_other += abs(val)
if not has_greater:
    prod = 0.0

with open(out_path, "w", encoding="utf-8") as fo:
    fo.write("Массив: " + " ".join(f"{x:.3f}" for x in mas) + "\n")
    fo.write(f"Порог y = {y}\n")
    fo.write(f"Произведение (|a_i| > y): {prod:.4f}\n")
    fo.write(f"Сумма модулей остальных: {sum_abs_other:.4f}\n")

print("Lab6 Task4 готово -> lab4_out.txt")
