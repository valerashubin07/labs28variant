from random import uniform

n = int(input("Введите количество элементов массива N (<= 30):\n "))
n = max(2, min(30, n))

mas = [uniform(-10, 10) for _ in range(n)]
print("Сформированный массив:\n")
print(" ".join(f"{val:7.3f}" for val in mas))

amin = mas[0]
amax = mas[0]
for val in mas:
    if val < amin:
        amin = val
    if val > amax:
        amax = val

print(f"\namin = {amin:.3f}, amax = {amax:.3f}\n")
y = float(input("Введите число y (amin < y < amax):\n "))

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

print(f"1. Произведение элементов с |a_i| > y: {prod:.4f}\n")
print(f"2. Сумма модулей остальных элементов: {sum_abs_other:.4f}\n")
