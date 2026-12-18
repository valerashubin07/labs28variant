x = float(input("Введите координату X: "))
y = float(input("Введите координату Y: "))
r = float(input("Введите радиус R: "))

in_first = (x >= 0) and (y >= 0) and (x**2 + y**2 <= r**2)
in_third = (x <= 0) and (y <= 0) and (y >= -x - r)

if in_first or in_third:
    print(f"Точка ({x:.2f}, {y:.2f}) попадает в область.")
else:
    print(f"Точка ({x:.2f}, {y:.2f}) не попадает в область.")
