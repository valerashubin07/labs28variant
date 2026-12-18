import math

x = float(input("Введите значение аргумента x: "))

if x < -5:
    y = -((x + 5) ** 2) - 3
elif -5 <= x < -2:
    y = math.sqrt(max(0.0, 2.25 - (x + 3.5) ** 2))
elif -2 <= x < 1:
    y = -math.sqrt(max(0.0, 4 - (x + 1) ** 2))
elif 1 <= x < 8:
    y = math.log2(x) - 1
else:
    y = -2 * x + 18

print(f"X = {x:.2f}   Y = {y:.4f}")
