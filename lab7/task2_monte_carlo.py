import math
import turtle as tr
from random import uniform

def in_target(x, y, r):
    in_first = (x >= 0) and (y >= 0) and (x**2 + y**2 <= r**2)
    in_third = (x <= 0) and (y <= 0) and (y >= -x - r)
    return in_first or in_third

def main():
    r = 4.0
    ax = [-r - 1, r + 1]
    ay = [-r - 1, r + 1]
    n_max = 10000

    screen = tr.Screen()
    size = int(min(screen.window_width(), screen.window_height()) * 0.8)
    tr.setup(size, size)
    tr.setworldcoordinates(ax[0], ay[0], ax[1], ay[1])
    tr.title("Лаб 7.2 - Метод Монте-Карло (Вариант 28)")
    tr.ht()
    tr.tracer(0, 0)

    hits = 0
    tr.up()
    for _ in range(n_max):
        x = uniform(ax[0], ax[1])
        y = uniform(ay[0], ay[1])
        tr.goto(x, y)
        if in_target(x, y, r):
            tr.dot(3, "green")
            hits += 1
        else:
            tr.dot(2, "#dddddd")

    tr.color("blue")
    tr.width(2)
    tr.up(); tr.goto(ax[0], 0); tr.down(); tr.goto(ax[1], 0)
    tr.up(); tr.goto(0, ay[0]); tr.down(); tr.goto(0, ay[1])

    s_rect = (ax[1] - ax[0]) * (ay[1] - ay[0])
    s_mc = s_rect * hits / n_max
    s_real = (math.pi * r**2) / 4.0 + (r**2) / 2.0
    acc = (s_mc / s_real) * 100.0

    tr.up()
    tr.goto(ax[0] + 0.3, ay[1] - 1.3)
    tr.write(f"N={n_max}, Попаданий={hits}\nS_mc={s_mc:.3f}, S_real={s_real:.3f}\nОценка={acc:.2f}%",
             font=("Arial", 11, "bold"))

    tr.update()
    tr.done()

if __name__ == "__main__":
    main()
