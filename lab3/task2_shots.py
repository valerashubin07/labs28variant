from random import uniform

r = float(input("Введите радиус R: "))
print("    X       Y     Результат")
print("---------------------------")

for _ in range(10):
    x = uniform(-r, r)
    y = uniform(-r, r)
    in_first = (x >= 0) and (y >= 0) and (x**2 + y**2 <= r**2)
    in_third = (x <= 0) and (y <= 0) and (y >= -x - r)
    res = "Yes" if (in_first or in_third) else "No"
    print(f"{x:7.2f} {y:7.2f}   {res}")
